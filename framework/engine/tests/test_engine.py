"""Offline engine tests: progression, gates, budget, pause / resume. Standard-library unittest only."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from engine.__main__ import init_git
from engine.driver import ClaudeCLIDriver, ManualDriver
from engine.runner import run
from engine.state import State


def make_state(dirpath: Path, budget_max=100) -> State:
    data = {
        "product": "t", "mode": "greenfield", "current_stage": "1-a",
        "budget": {"max_steps": budget_max, "used_steps": 0},
        "activity": {"log": "activity-log.md", "last_entry": None},
        "stages": {
            "0-boot": {"status": "done", "gate": "auto", "outputs": []},
            "1-a": {"status": "pending", "gate": "auto", "agent": "ra", "outputs": ["a.md"]},
            "2-b": {"status": "pending", "gate": "auto", "agent": "rb", "outputs": ["b.md"]},
            "9-rel": {"status": "pending", "gate": "human", "human_gate": "release-preview",
                       "agent": "rel", "outputs": ["rel.md"]},
        },
    }
    p = dirpath / "sdd-state.json"
    p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return State.load(p)


class TestEngine(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.dir = Path(self.d.name)

    def tearDown(self):
        self.d.cleanup()

    def test_pauses_when_output_missing(self):
        st = make_state(self.dir)
        reason = run(st, ManualDriver())
        self.assertEqual(reason, "paused:1-a")           # a.md is missing -> stops at 1-a
        self.assertEqual(st.stages["1-a"]["status"], "in_progress")

    def test_advances_when_output_appears(self):
        st = make_state(self.dir)
        run(st, ManualDriver())                           # stops at 1-a
        (self.dir / "a.md").write_text("x", encoding="utf-8")
        st2 = State.load(self.dir / "sdd-state.json")     # simulate resume: reload from disk
        reason = run(st2, ManualDriver())
        self.assertEqual(st2.stages["1-a"]["status"], "done")
        self.assertEqual(reason, "paused:2-b")            # advances to 2-b, then stops again because b.md is missing

    def test_human_gate_blocks_until_approved(self):
        st = make_state(self.dir)
        for fn in ("a.md", "b.md"):
            (self.dir / fn).write_text("x", encoding="utf-8")
        reason = run(st, ManualDriver())                  # runs up to the human gate at 9-rel
        self.assertEqual(reason, "paused:human-gate")
        # after approval, rel.md must still be produced
        (self.dir / "rel.md").write_text("x", encoding="utf-8")
        st2 = State.load(self.dir / "sdd-state.json")
        reason2 = run(st2, ManualDriver(), approve_release=True)
        self.assertEqual(reason2, "completed")
        self.assertEqual(st2.data["current_stage"], "done")

    def test_budget_exhaustion_pauses(self):
        st = make_state(self.dir, budget_max=0)           # zero budget
        reason = run(st, ManualDriver())
        self.assertEqual(reason, "paused:budget")

    def test_activity_log_written(self):
        st = make_state(self.dir)
        run(st, ManualDriver())
        log = (self.dir / "activity-log.md").read_text(encoding="utf-8")
        self.assertIn("1-a", log)

    def test_resume_is_idempotent_on_state(self):
        # state is saved every step: progress survives a reload
        st = make_state(self.dir)
        (self.dir / "a.md").write_text("x", encoding="utf-8")
        run(st, ManualDriver())
        reloaded = State.load(self.dir / "sdd-state.json")
        self.assertEqual(reloaded.stages["1-a"]["status"], "done")


def fake_claude(result: dict, writes: dict = None, returncode: int = 0, stderr: str = ""):
    """A stand-in for subprocess.run: optionally writes files (as the AI would), returns a JSON result."""
    calls = []

    def runner(cmd, **kwargs):
        calls.append(cmd)
        for path, text in (writes or {}).items():
            Path(path).write_text(text, encoding="utf-8")
        return subprocess.CompletedProcess(cmd, returncode, stdout=json.dumps(result), stderr=stderr)
    runner.calls = calls
    return runner


class TestClaudeCLIDriver(unittest.TestCase):
    """The claude -p driver, tested offline with a fake runner (the real CLI is never called)."""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.dir = Path(self.d.name)

    def tearDown(self):
        self.d.cleanup()

    def test_stage_done_when_ai_writes_output_and_metrics_recorded(self):
        st = make_state(self.dir)
        ok = {"is_error": False, "subtype": "success", "num_turns": 7, "duration_ms": 1200,
              "total_cost_usd": 0.05, "session_id": "s1"}
        runner = fake_claude(ok, writes={self.dir / "a.md": "x"})
        reason = run(st, ClaudeCLIDriver(runner=runner), max_steps=1)
        self.assertEqual(st.stages["1-a"]["status"], "done")
        self.assertEqual(reason, "paused:max-steps")
        rec = json.loads((self.dir / "runs.jsonl").read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual((rec["stage"], rec["role"], rec["num_turns"]), ("1-a", "ra", 7))

    def test_pauses_when_turn_limit_reached(self):
        st = make_state(self.dir)
        runner = fake_claude({"is_error": True, "subtype": "error_max_turns"}, returncode=1)
        reason = run(st, ClaudeCLIDriver(runner=runner))
        self.assertEqual(reason, "paused:1-a")
        log = (self.dir / "activity-log.md").read_text(encoding="utf-8")
        self.assertIn("error_max_turns", log)

    def test_error_keeps_stderr_tail_for_diagnosis(self):
        st = make_state(self.dir)
        runner = fake_claude({"is_error": False, "subtype": "success"}, returncode=1, stderr="hook failed: boom")
        reason = run(st, ClaudeCLIDriver(runner=runner))
        self.assertEqual(reason, "paused:1-a")
        rec = json.loads((self.dir / "runs.jsonl").read_text(encoding="utf-8").splitlines()[0])
        self.assertTrue(rec["is_error"])
        self.assertIn("boom", rec["stderr_tail"])

    def test_command_is_bounded_and_uses_role_prompt(self):
        cmd = ClaudeCLIDriver(max_turns=12).command("test-author", "do it")
        self.assertEqual(cmd[:3], ["claude", "-p", "do it"])
        self.assertIn("--max-turns", cmd)
        self.assertEqual(cmd[cmd.index("--max-turns") + 1], "12")
        self.assertNotIn("--bare", cmd)        # must load CLAUDE.md and hooks
        self.assertIn("--append-system-prompt", cmd)

    def test_engine_save_keeps_fields_written_by_a_role(self):
        # #7: a role writes `stack` into sdd-state.json while the engine holds an older copy
        st = make_state(self.dir)
        path = self.dir / "sdd-state.json"

        def role_sets_stack(cmd, **kwargs):
            data = json.loads(path.read_text(encoding="utf-8"))
            data["stack"] = "python"
            data["stages"]["1-a"]["note"] = "by role"
            path.write_text(json.dumps(data), encoding="utf-8")
            (self.dir / "a.md").write_text("x", encoding="utf-8")
            return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps({"subtype": "success"}), stderr="")
        run(st, ClaudeCLIDriver(runner=role_sets_stack), max_steps=1)
        saved = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(saved["stack"], "python")                 # the role's field survived
        self.assertEqual(saved["stages"]["1-a"]["note"], "by role")
        self.assertEqual(saved["stages"]["1-a"]["status"], "done")   # the engine's fields still win
        self.assertEqual(saved["budget"]["used_steps"], 1)

    def test_pip_install_into_system_python_is_blocked(self):
        # #8: only the product's own .venv may install packages
        cmd = ClaudeCLIDriver().command("implementer", "do it", "products/p")
        denied = cmd[cmd.index("--disallowedTools") + 1]
        for rule in ("Bash(pip *)", "Bash(pip3 *)", "Bash(python -m pip *)", "Bash(python3 -m pip *)"):
            self.assertIn(rule, denied)
        allowed = cmd[cmd.index("--allowedTools") + 1]
        self.assertIn("Bash(products/p/.venv/bin/pip *)", allowed)
        self.assertIn(".venv", ClaudeCLIDriver.task("implementer", "6-implement", "products/p", ["src/"]))

    def test_task_tells_the_role_the_real_time(self):
        task = ClaudeCLIDriver.task("intake", "1-intake", "products/p", ["discovery.md"])
        self.assertIn("date '+%Y-%m-%d %H:%M'", task)
        self.assertIn("Never guess a time", task)


class TestProductGit(unittest.TestCase):
    """#13: a new product is its own git repository from 0-bootstrap."""

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.dir = Path(self.d.name)

    def tearDown(self):
        self.d.cleanup()

    @unittest.skipIf(shutil.which("git") is None, "git not installed")
    def test_new_product_gets_a_repository_and_a_first_commit(self):
        (self.dir / "PROJECT.md").write_text("x", encoding="utf-8")
        ident = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
                 "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
        old = {k: os.environ.get(k) for k in ident}
        os.environ.update(ident)
        try:
            msg = init_git(self.dir)
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
        self.assertTrue((self.dir / ".git").is_dir())
        self.assertIn("first commit", msg)
        log = subprocess.run(["git", "log", "--oneline"], cwd=str(self.dir), capture_output=True, text=True).stdout
        self.assertIn("0-bootstrap", log)


if __name__ == "__main__":
    unittest.main()

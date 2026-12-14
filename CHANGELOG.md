# Changelog

Changes to the **framework itself** (rules, roles, skills, hooks, engine).
Each product keeps its own CHANGELOG inside its folder.

Every entry links the problem that motivated it: the `harness-feedback` issue number, and the run ID where it was found
(see `benchmarks/runs/`). A run can come from a released product or from an **unreleased trial**; the run record says which.

Entry format: `- <what changed> (#<issue>; found in RUN-<date>-<product>)`

## Unreleased

### Added
- Issue template and `harness-feedback` label for recording problems found while building products.
- This CHANGELOG for the framework.
- `benchmarks/` with the first run record, `RUN-2026-11-08-habit-tracker` (unreleased trial).
- Size budget: intake sets a product size (S / M / L) and every stage stays within its caps (`framework/gates/size-budget.md`); exceptions must be justified (#1; found in RUN-2026-11-08-habit-tracker).
- Real timestamps in activity logs: the prompt hook and the headless task give roles the current time, and CLAUDE.md forbids guessing it (#2; found in RUN-2026-11-08-habit-tracker).
- qa-test must write `qa-report.md` (commands, counts, coverage, PASS / FAIL verdict) as a required output of 6-implement; the `claude-cli` driver keeps the tail of stderr in `runs.jsonl` when a call fails (#3; found in RUN-2026-11-08-habit-tracker).
- Feedback loop: the evaluator writes `retrospective.md` (framework findings with evidence, proposals only) as a required output of 8-evaluation; CLAUDE.md and `benchmarks/README.md` describe the triage → issue → fix → CHANGELOG steps (#4; found in RUN-2026-11-08-habit-tracker).
- Assumption checkpoints in conversation mode: after 1-intake and 3-requirements the orchestrator shows the unconfirmed assumptions and continues only after the customer confirms or corrects them; assumptions now carry an ID and a status (#5; found in RUN-2026-11-08-habit-tracker).
- GitHub Pages deployment for static sites: stack-advisor decides `release_target` with a static-site test in 5-architecture; release-manager prepares and runs `framework/templates/deploy/github-pages.yml`, enables Pages, checks the live URL and records it (#10; requested for the next trial run, modelled on the `astrology` product).
- Decision record: in conversation mode the orchestrator records each customer decision (context, options, reason, consequences, affected artifacts) in the product's `decisions.md` as `DEC-nnn`, and the artifacts reference the ID; the evaluator checks that decisions are reflected (#11; requested before the next trial run).
- Version control from 0-bootstrap: `engine new` makes each product folder its own git repository with a first commit and a product `.gitignore`; the orchestrator commits after every hand-back and tags every passed gate; reviewers review the diff since the last gate; release-manager tags and pushes the existing history (#13; found in RUN-2026-11-14-pineapple-sweeper).
- Deeper intake and a post-spec checkpoint: intake asks for a reference product and the customer's delegation policy and, for M / L, walks through the core features; spec-architect classifies derived defaults, and customer-visible ones outside the delegated areas are confirmed at a short checkpoint after 4-spec instead of piling up at the release preview; implementers report visible changes beyond the brief as decision requests (#14; found in RUN-2026-11-14-pineapple-sweeper).
- Design documents for people and AI: a `design-docs` skill (IDs as headings, summary first, index, links instead of copies, size limits per file, required diagrams by size, what not to write and why); requirements gain a user flow and an NFR checklist; the spec gains an index, screen transitions, input item definitions and a message list; 5-architecture adds a system context diagram and `common-policies.md`; `PROJECT.md` becomes a project map with capability cards, kept current at every gate (#24; requested after RUN-2026-11-14-pineapple-sweeper).
- Module map as a lightweight detailed design: `architecture.md` gets a module map (responsibility, public interface, dependencies, implemented FR / SPEC, tests, files, dependency diagram); implementers and refactorers keep it true to the code, and the code-reviewer checks map ⇄ code as built (#25; requested after RUN-2026-11-14-pineapple-sweeper).
- Implementation plan and unit briefs: stack-advisor writes `implementation-plan.md` (units with spec items, scenarios, write set, dependencies and done criteria; a walking skeleton first, then dependency order); in 6-implement the orchestrator writes a short brief per unit in `units/` that links the spec items instead of copying them, and the TDD roles read only the brief and its links (#26; requested after RUN-2026-11-14-pineapple-sweeper).

### Changed
- Test run policy: each TDD step runs only its tier (RED: the new test; GREEN: unit suite + touched scenarios on one engine; REFACTOR: unit suite once), only qa-test runs every layer once at the gate, reviewers and the orchestrator run no suites, and every run reports its wall time; the size budget caps browser engines, test matrices and mutation testing; CI runs the main engine's acceptance scenarios (#12; found in RUN-2026-11-14-pineapple-sweeper).
- The product template's 6-implement now names the TDD relay `test-author+implementer+refactorer+qa-test` and describes the per-unit loop, matching `pipeline.yaml`; the engine runs one pass of each role for now (per-unit loop tracked in #9) (#6; found in RUN-2026-11-08-habit-tracker).
- `claude-cli` driver: installing packages into the system Python is blocked (`--disallowedTools` for `pip`, `python -m pip`, `ensurepip`, `sudo`); roles may install only into the product's own `<product>/.venv` (#8; found in RUN-2026-11-08-habit-tracker).

### Fixed
- The engine no longer erases fields that roles write to `sdd-state.json` (such as `stack`): `save()` re-reads the file and writes back only the fields the engine owns (stage status and gate, `current_stage`, `budget`, `activity`) (#7; found in RUN-2026-11-08-habit-tracker).

## 2026-11-07

### Added
- `claude-cli` driver: runs each role through Claude Code in headless mode (`claude -p`) with a turn limit, a timeout and a fixed tool allow-list, and appends per-call metrics to `<product>/runs.jsonl`.
- Three offline tests for the driver (9 engine tests in total).

## 2026-10-29

### Added
- GitHub Actions CI: lint (pyflakes rules via ruff) and the engine and `todo-cli` tests on Python 3.10 and 3.12.

### Fixed
- Removed unused imports and an unused variable reported by the linter.

## 2026-10-25

### Added
- Initial public release: pipeline, 14 roles, skills, commands, templates, hooks, gates, deterministic engine, and the `todo-cli` sample product.

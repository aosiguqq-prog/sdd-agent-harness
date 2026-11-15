# SDD Agent Harness

[![CI](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml)

**English** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

**A multi-agent harness that turns a product idea into tested, reviewed, released software — through a gated, spec-driven pipeline of specialised AI roles, with the human in control of every decision that matters.**

Instead of asking one AI assistant to "just write the code", the harness splits delivery into stages (intake → BDD scenarios → requirements → specification → architecture → TDD → review → evaluation → release). Each stage is owned by a dedicated sub-agent with a narrow responsibility, explicit inputs and an output contract. Agents never chat with each other: they collaborate through files on a shared *blackboard*, and the line advances only when a stage passes its gate.

Built on native [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) mechanisms (sub-agents, skills, slash commands, hooks, `CLAUDE.md`), with a small dependency-free Python engine for the parts that should not be left to a model.

> **Status: work in progress.** The harness is not a finished product. It is improved in small steps: build a small real product with it, record what went wrong, fix the framework, and check the effect in the next run. See [Feedback loop](#feedback-loop) and [Status and roadmap](#status-and-roadmap).

---

## Built with this harness

| Product | What it is | Evidence |
|---|---|---|
| **[Pineapple Sweeper](https://github.com/aosiguqq-prog/pineapple-sweeper)** · [play online](https://aosiguqq-prog.github.io/pineapple-sweeper/) | A pineapple-themed minesweeper for desktop and phones, in Chinese, English and Japanese (static site on GitHub Pages) | Size M; 689 tests, 98 % statement coverage; acceptance scenarios on Chromium and WebKit; 0 review blockers; 18 customer decisions and 3 change requests recorded with their reasons |
| **[Astrology](https://github.com/aosiguqq-prog/astrology)** · [open](https://aosiguqq-prog.github.io/astrology/) | An offline astrology web app: natal chart, horoscopes, encyclopedia | 136 tests; one change-mode round after the first preview |

[`products/todo-cli`](products/todo-cli/) in this repository is not a product: it is the first end-to-end validation run, kept as a sample of the artifact chain.

Every product repository contains its full artifact chain: requirement profile, Gherkin scenarios, numbered requirements, specs, architecture decisions, tests, review and evaluation reports, decision record and release notes.

## Design philosophy

1. **Start simple, grow through small runs.** Applying a heavy process, many tools and long design documents to a large system from day one makes it hard for a person to follow what the AI is doing, and even harder to tune the harness itself. This harness starts from a plain pipeline and improves it one small product at a time.
2. **The human understands and decides.** The AI does the work inside a stage; a person decides scope, confirms assumptions, settles trade-offs and approves the release. Every decision is written down with its reason.
3. **No one approves their own work.** The role that advances the line, the roles that judge quality and the roles that produce work are always different.
4. **Deterministic where possible.** Rules that must always give the same answer — advancing, gating, budgets, resuming — belong in plain, tested code rather than in a prompt. Today this is the engine that drives headless runs; the model is used only where judgement or creation is needed.
5. **Improve from evidence.** Changes to the framework come from problems observed in real runs, each traced from the run record to an issue, a commit and a changelog entry.

## Problems it addresses (examples)

These are examples found so far, not a complete list: each new problem found through the [feedback loop](#feedback-loop) adds a rule, a gate or a role.

| Problem with "vibe coding" | How the harness addresses it |
|---|---|
| The AI drifts away from what was actually wanted | Every stage produces **human-readable artifacts** (Gherkin, numbered requirements, specs) and must pass a **gate** before the next stage |
| Scope grows far beyond the request | A **size budget** (S / M / L) caps scenarios, requirements and specs; exceptions must be justified |
| The AI fills gaps with silent guesses | In conversation mode, **assumption checkpoints** after intake and requirements let the customer confirm, change or drop each assumption |
| Quality depends on luck | Mandatory **TDD** (separate RED / GREEN / REFACTOR roles) plus **independent QA, code-review and security-review** roles |
| Long sessions pollute the context | Each stage runs in its **own sub-agent** with only the files it needs |
| Nobody can tell why a decision was made | An **activity log** of every step, and a **decision record** (`decisions.md`) with the options and the customer's reason for every decision |
| Unattended runs can burn unlimited tokens | **Step budget, per-run caps, turn limits** and a mandatory **human release gate** |
| Changes later on mean starting over | A **traceability chain** (FR ⇄ scenario ⇄ SPEC ⇄ test) enables impact analysis and scoped re-runs in **change mode** |

## How it works

### The pipeline

```mermaid
flowchart LR
    C([Customer]) -->|idea| I[intake]
    I --> B[gherkin-author] --> R[requirements-engineer] --> S[spec-architect] --> A[stack-advisor]
    A --> T[test-author<br/>RED] --> M[implementer<br/>GREEN] --> F[refactorer<br/>REFACTOR]
    F -->|next unit| T
    F --> Q[qa-test]
    Q --> CR[code-reviewer] & SR[security-reviewer]
    CR & SR --> E[evaluator]
    E --> G{{release preview<br/>human gate}}
    G -->|approved| RM[release-manager]
    O[[orchestrator]] -. dispatches / gates / budget .-> I & B & R & S & A & T & Q & CR & E & RM
```

| Stage | Role(s) | Main artifact | Gate |
|---|---|---|---|
| 1 intake | intake | `discovery.md` (requirement profile, product size) | clarity checklist · **customer confirms assumptions** |
| 2 BDD | gherkin-author | `features/*.feature` | every capability has scenarios, within the size budget |
| 3 requirements | requirements-engineer | `requirements.md` (FR / NFR, traceability) | every requirement traced · **customer confirms assumptions** |
| 4 specification | spec-architect | `spec/*.md` | unambiguous, testable |
| 5 architecture | stack-advisor | `architecture.md` (stack, ADRs, release target) | selection justified |
| 6 implementation | test-author → implementer → refactorer, verified by qa-test | `src/`, `tests/`, `qa-report.md` | all green, coverage met, verdict PASS |
| 7 review | code-reviewer ‖ security-reviewer | `review-report.md` | no blockers |
| 8 evaluation | evaluator | `evaluation-report.md`, `retrospective.md` | goal attainment judged, framework findings listed |
| 9 release | release-manager | `release-notes.md`, `CHANGELOG.md`, published repo / site | **customer previews and approves** |

The orchestrator drives the line: it reads the state, dispatches the next role, checks the gate, and logs every step. It never writes artifacts or judges quality itself.

### Where the human comes in

The line runs on its own between these points (conversation mode):

- **Intake**: the customer answers questions and sets the product size (S / M / L).
- **Assumption checkpoints** after 1-intake and 3-requirements: the unconfirmed assumptions are shown as a short list; the customer confirms, changes or drops each one.
- **Decisions at any stage**: whenever the customer decides something that changes scope, design, technology or release, the orchestrator records it in `decisions.md` (context, options, decision, reason, consequences) and the changed artifacts cite its ID.
- **Pauses** when a safety condition fires: requirements too ambiguous, tests failing repeatedly, a review blocker, the budget exceeded.
- **Release preview**: the only mandatory gate. Nothing is pushed or deployed before the customer approves.

### Two ways to run it

| | Conversation mode (recommended) | Headless mode |
|---|---|---|
| How | Interactive Claude Code session at the repository root | The engine calls each role with `claude -p` (`--driver claude-cli`) |
| Who advances the line | The orchestrator (Claude in the session), following `pipeline.yaml` and updating `sdd-state.json` | The Python engine |
| Human | In the session: checkpoints, decisions, release preview | Only at the release gate; roles record their assumptions instead of asking |
| Guard rails | Claude Code permission prompts and hooks | Turn limit and timeout per role, step budget, a fixed tool allow-list, installs only into the product's own `.venv` |
| Metrics | `activity-log.md`, `decisions.md` | plus `runs.jsonl`: turns, duration and estimated cost per call |

### Main mechanisms

- **Blackboard protocol.** All state lives in the product folder: `sdd-state.json` (stage, gates, mode, stack, release target, budget), the stage artifacts, `activity-log.md` and `decisions.md`. Every role reads only what it needs and writes back its output, so every run can be resumed after a shutdown. The engine writes back only the fields it owns, so it never erases what a role wrote.
- **Declarative pipeline.** Stages, roles, inputs, outputs, checkpoints and gates are declared in [`framework/pipeline/pipeline.yaml`](framework/pipeline/pipeline.yaml).
- **Deterministic engine with pluggable drivers.** [`framework/engine/`](framework/engine/) is a state machine with gates, budget and resume, covered by offline unit tests. It drives headless runs and can create products; in conversation mode the orchestrator advances the line itself, using the same pipeline and state files. Drivers decide who does the work: `manual` (a person or an interactive session), `claude` (Agent SDK) or `claude-cli` (headless Claude Code, works with a Claude subscription).
- **Hooks make soft rules hard.** [`framework/hooks/`](framework/hooks/): a stage and skill check plus the real current time before every request, lint / type checks after every edit, a guard against destructive shell commands, and a progress summary at session start. All hooks fail open.
- **Pluggable stacks.** Requirements and specs are stack-agnostic; from stage 5 on, a stack profile ([`framework/stacks/`](framework/stacks/), e.g. `python`, `web-ts`) defines layout, test tooling, coverage thresholds and build commands.
- **Release targets.** stack-advisor decides the target in stage 5. A static site (files only, no back end, no run-time secret) is deployed to **GitHub Pages** with a ready-made GitHub Actions workflow; anything else is pushed to its own GitHub repository.
- **Change mode.** A change request on an existing product goes through impact analysis over the traceability chain, re-runs only the affected stages, runs regression tests and releases a new version.

## Feedback loop

The framework is improved with the same discipline it applies to products.

```mermaid
flowchart LR
    RUN[run a product] --> RETRO[evaluator writes<br/>retrospective.md]
    RETRO --> TRIAGE{human triage}
    TRIAGE -->|accepted| ISSUE[harness-feedback issue]
    TRIAGE -->|rejected, with reason| X[closed]
    ISSUE --> FIX[commit: fixes #n]
    FIX --> LOG[CHANGELOG entry<br/>+ run record in benchmarks/]
    LOG --> RUN
```

- The evaluator proposes framework findings with evidence, but **never edits the framework**; a person decides.
- Accepted findings become [issues](https://github.com/aosiguqq-prog/sdd-agent-harness/issues?q=label%3Aharness-feedback) labelled `harness-feedback`, each fixed by a commit that closes it and recorded in [`CHANGELOG.md`](CHANGELOG.md) with the run where it was found.
- Run records in [`benchmarks/runs/`](benchmarks/runs/) keep the evidence (metrics, logs, reports), so the next run can be compared with the last.

Example: the headless trial run [`RUN-2026-11-08-habit-tracker`](benchmarks/runs/2026-11-08-habit-tracker/) (11 role calls, 335 turns, 58 minutes, 2 human interventions) produced 8 accepted findings — scope inflation, guessed timestamps, a missing QA verdict, unreviewed assumptions and others — which were fixed as issues #1–#8 and then exercised by the Pineapple Sweeper run.

## Repository layout

```
.
├── CLAUDE.md              # global rules every agent follows (blackboard, autonomy, separation of powers, feedback loop)
├── CHANGELOG.md           # changes to the framework, each linked to its issue and the run where it was found
├── .claude/               # Claude Code wiring: hooks in settings.json; agents / skills / commands link to framework/
├── .github/               # CI (lint + tests) and the harness-feedback issue template
├── framework/             # the reusable core ("the factory")
│   ├── pipeline/          #   pipeline.yaml: stages, roles, gates, checkpoints, modes
│   ├── agents/            #   14 sub-agent role definitions
│   ├── skills/            #   methods: requirement intake, BDD / Gherkin, spec authoring, TDD loop, change management
│   ├── commands/          #   /build and /sdd-* slash commands
│   ├── engine/            #   deterministic runner: state machine, gates, budget, resume, drivers, tests
│   ├── hooks/             #   guard layer (Claude Code hooks)
│   ├── stacks/            #   tech-stack profiles (python, web-ts, template)
│   ├── templates/         #   artifact templates for every stage, the decision record and the GitHub Pages workflow
│   ├── prompts/           #   reusable prompt library
│   └── gates/             #   Definition of Done, size budget
├── products/              # where products are built
│   ├── _template/         #   skeleton for new products
│   └── todo-cli/          #   sample: full artifact chain of one run (other products live in their own repositories)
├── benchmarks/            # run records: evidence and metrics of each run
└── references/            # framework-level decision records and lessons learned
```

## Quick start

Requirements: Python 3.10+ and, for the agent workflow, [Claude Code](https://docs.claude.com/en/docs/claude-code/overview).

**Build a product in conversation mode (recommended)**

```text
claude                                    # open Claude Code at the repository root
> I want to build a web minesweeper game  # or: /build <idea>
```

The orchestrator starts with intake and leads you through the stages, stopping at the checkpoints above. `/sdd-status <product>` shows progress at any time; stage-by-stage commands are `/sdd-new` → `/sdd-bdd` → `/sdd-spec` → `/sdd-implement` → `/sdd-review` → `/sdd-release`.

**Drive the state machine with the engine**

```bash
PYTHONPATH=framework python3 -m engine new habit-tracker --desc "a command-line habit tracker"
PYTHONPATH=framework python3 -m engine run habit-tracker --driver claude-cli   # headless: each role via `claude -p`
PYTHONPATH=framework python3 -m engine status habit-tracker
PYTHONPATH=framework python3 -m engine run habit-tracker --approve-release     # after previewing
```

**Run the tests**

```bash
PYTHONPATH=framework python3 -m unittest engine.tests.test_engine            # engine: 13 tests
cd products/todo-cli && PYTHONPATH=src python3 -m unittest discover -s tests  # sample product: 31 tests
```

## Status and roadmap

- ✅ Pipeline, 14 roles, skills, commands, templates, hooks and gates, usable inside Claude Code
- ✅ Deterministic engine (state machine, gates, budget, resume, activity log) with offline tests and CI
- ✅ Headless driver (`claude -p`) with per-call metrics; first full trial run recorded in `benchmarks/`
- ✅ Feedback loop: retrospective → triage → issue → fix → changelog → run record (11 issues so far)
- ✅ Conversation-mode controls: size budget, assumption checkpoints, decision record
- ✅ Release to GitHub, and to GitHub Pages for static sites
- 🔄 Triage of the Pineapple Sweeper retrospective (e.g. a permission path for the release push, newer GitHub Actions versions in the Pages workflow)
- 🔜 Headless mode: a detailed brief as input, and a per-unit TDD loop inside the engine ([#9](https://github.com/aosiguqq-prog/sdd-agent-harness/issues/9))
- 🔜 A more representative product: a multi-agent investment-research assistant (LangGraph, a custom MCP server over market data, RAG over company filings)

## Author

Yan Sang — [LinkedIn](https://www.linkedin.com/in/yan-sang/)

## License

[MIT](LICENSE)

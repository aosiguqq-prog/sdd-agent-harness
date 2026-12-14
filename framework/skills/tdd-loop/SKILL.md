---
name: tdd-loop
description: Drive implementation with the red-green-refactor loop while keeping traceability to the spec and scenarios. Use when entering implementation, when writing tests first, or when coordinating the test-author / implementer / refactorer roles.
---

# Skill: The TDD Loop

Let tests drive the implementation to secure code quality and conformance to the spec. Three roles run a relay with **strictly separated duties**.

## Rhythm (per implementation unit)
```
RED      test-author: write one failing test → run THAT test → confirm it fails for the right reason
  │
GREEN    implementer: minimal implementation → run the unit tests (+ the touched scenarios) → all pass
  │
REFACTOR refactorer: small refactoring steps → run the unit tests → always green
  │
  └─ unit done? yes → next unit (back to RED); no → continue
```

## Test run policy: what to run, when, and by whom
The suites themselves are usually fast; the cost is in agents re-running everything at every small step. "Run the tests" therefore means **the tier below for your step**, not every suite.

| When | Who | What to run |
|------|-----|-------------|
| RED | test-author | only the new or changed test(s); for a new scenario, only that scenario, on one browser engine |
| GREEN | implementer | the whole **unit / integration** suite (it is fast) + only the acceptance (E2E) scenarios this unit touches, on one engine |
| REFACTOR | refactorer | the unit / integration suite once after the refactoring; not before it, if the implementer's run on the same tree was green |
| Stage gate (end of 6-implement, end of a change request) | **qa-test only** | every layer **once**: static checks, unit + coverage, all acceptance scenarios on every engine the stack names, the NFR suites; re-run only what failed |
| 7-review | reviewers | nothing by default; read the diff and `qa-report.md`; run a specific test only to verify a specific finding |
| CI (push to the product repository) | automatic | the stack's `check` command + the acceptance scenarios on the main engine (see the stack profile) |

Rules:
- **Never re-run a suite on an unchanged tree** that the previous role already ran green; cite its result instead.
- **The orchestrator runs no suites.** It reads the roles' reports. Investigating a bug the customer reports is a qa-test task.
- **A failure that looks environmental** (timeout, browser crash, host asleep): re-run it once before investigating.
- **Report every run** in the hand-off note: the command, the result and the wall time. qa-test records the time per suite in `qa-report.md`.
- Mutation testing, exhaustive layout matrices and exploratory scripts follow the size budget (`framework/gates/size-budget.md`): only when the budget or an NFR calls for them, and time-boxed.

## Iron rules
- **Test first**: no product code without a failing test.
- **Small steps**: advance one behaviour at a time.
- **No role mixing**: the test writer does not implement, the implementer does not change test intent, the refactorer adds no features.
- **Stay green**: no refactoring step may turn the suite red.

## Units: plan, order and brief
- The units come from `implementation-plan.md` (written in 5-architecture, template `framework/templates/05-implementation-plan.md`): each unit names its spec items, scenarios, modules / write set, dependencies and done criteria.
- **Order**: the walking skeleton first (the thinnest path through the whole product), then by dependency; among ready units, core rules > edge cases > integration > periphery. Independent units with disjoint write sets may run in parallel.
- **Unit brief**: when a unit starts, the orchestrator writes `units/<U-nn>.md` (template `framework/templates/06-unit-brief.md`): the IDs and links to read, the acceptance points, the write set and the done criteria. Every role in the loop **reads the brief first and then only the linked items**, not the whole spec.
- **Reference, never copy**: the brief points to the spec; it does not restate it. If the spec is wrong or missing something, stop and get the spec fixed first; then the brief is regenerated.
- When the unit is done, its status in the plan becomes `done`.

## Traceability
- Test names / comments reference FR-xx or the scenario name.
- BDD scenarios serve as **acceptance tests** (end to end), unit tests as **developer tests**; both layers coexist.

## Coverage and gate
- The threshold is defined in `stacks/<profile>/stack.md`.
- Stage-6 gate: all tests green + coverage threshold met + steps for every scenario implemented.

## Connecting to a concrete stack
Test framework, run commands and coverage tool come from the selected `stacks/<profile>/stack.md`; this skill only governs method and rhythm.

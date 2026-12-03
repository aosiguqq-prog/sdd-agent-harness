# QA report · <product>

> Stage 6 gate verdict, written by **qa-test** (independent of the roles that wrote the code).
> The stage is not done until this file exists and its verdict is PASS.

- Date and time: <YYYY-MM-DD HH:MM> (real time, see CLAUDE.md)
- Commands run: <exact test and coverage commands>

## Suites run (once each, at the gate)
| Suite | Command | Result | Wall time |
|-------|---------|--------|-----------|
| Static checks | | | |
| Unit / integration + coverage | | | |
| Acceptance (E2E), engine 1 | | | |
| Acceptance (E2E), engine 2 (if the stack names one) | | | |
| NFR suites (if any) | | | |

## Results
| Item | Value | Threshold | OK? |
|------|-------|-----------|-----|
| Tests run / passed / failed | | all pass | |
| Line coverage | | stack profile | |
| Core branch coverage | | stack profile | |
| BDD scenarios with an acceptance test | x / y | all | |
| Size budget respected (test layers) | | `size-budget.md` | |

## Gaps handed back
- (none) / list each gap and the role it goes back to

## Verdict
**PASS** / **FAIL** — one sentence with the reason.

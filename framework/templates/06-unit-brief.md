# Unit brief · <U-nn> <goal>

> Written by the orchestrator when a unit starts, from `implementation-plan.md`. It tells the TDD roles **where to look**, not what the spec says:
> it lists IDs and links to the spec and quotes only the acceptance points. The spec stays the single source of truth.
> If the spec turns out to be wrong or incomplete, stop: the spec is fixed first (spec-architect), then this brief is regenerated.
> Kept as `units/<U-nn>.md`, as the record of what the roles were given.

- Unit: <U-nn> · Depends on (done): <U-…>
- Goal: <one sentence>

## Read these, and only these
| Item | Link | Why it matters for this unit |
|------|------|------------------------------|
| SPEC-F-03 | [→](../spec/functional.md#spec-f-03-) | |
| S-C1-04 | [→](../features/<file>.feature) | |
| POL-01 | [→](../common-policies.md#pol-01-error-handling) | |
| Module map | [→](../architecture.md#module-map) | modules this unit touches |

## Acceptance points (quoted from the linked items)
- <point> (SPEC-F-03)

## Write set
Only these files and folders may be changed in this unit: <src/…, tests/…>

## Done when
- <tests / scenarios that must pass>
- Test runs follow the tier for each step (`framework/skills/tdd-loop`, test run policy).

# <product-name>

> The project map: the one-page entry point for a person. Kept current by the orchestrator at every gate.
> Created by `python3 -m engine new <product-name>` or `/sdd-new <product-name>` from `products/_template/`.
> Details live in the linked documents; this page only summarises and links (see `framework/skills/design-docs`).

## What it is
<one-line description of what this product does>

- Background / for whom: <why build it, and for whom>
- Size: <S / M / L> · Reference product: <…> · Release target: <github-pages / github-repo>
- Created: <YYYY-MM-DD>

## Where it stands
- Current stage: 1-intake
- Last gate passed: –
- Open items for the customer: –
- Implementation progress: <done units> / <all units> (see implementation-plan.md)

## Capabilities
One card per capability. Status: planned / in progress / done.

| Capability | What the user can do | Scenarios | Screens | Modules | Tests | Decisions | Status |
|------------|----------------------|-----------|---------|---------|-------|-----------|--------|
| C1 <name> | | features/<file>.feature | SPEC-U-01 | <module> | tests/<file> | DEC-001 | planned |

## Documents
| Stage | Document | Path | Status |
|-------|----------|------|--------|
| 1 | Requirement profile | discovery.md | ⬜ |
| 2 | Scenarios | features/*.feature | ⬜ |
| 3 | Requirements (with user flow and NFR checklist) | requirements.md | ⬜ |
| 4 | Specification (start with the index) | spec/README.md | ⬜ |
| 5 | Architecture (with module map) | architecture.md | ⬜ |
| 5 | Common policies | common-policies.md | ⬜ |
| 5 | Implementation plan | implementation-plan.md | ⬜ |
| 6 | Implementation and QA | src/ tests/ qa-report.md | ⬜ |
| 7 | Review | review-report.md | ⬜ |
| 8 | Evaluation | evaluation-report.md | ⬜ |
| 9 | Release | release-notes.md, CHANGELOG.md | ⬜ |
| all | Customer decisions | decisions.md | ⬜ |
| all | Activity log | activity-log.md | ⬜ |

## How to run it
<commands, filled in once there is code>

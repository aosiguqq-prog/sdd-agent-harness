---
description: Stack selection + TDD implementation (stages 5–6). Usage: /sdd-implement <product>
---

# /sdd-implement — stack selection → TDD implementation

1. Delegate stage 5 to **stack-advisor**: select `stacks/<profile>`, produce `architecture.md`, and write the stack back to the state file.
2. Then take the **implementation units** from `implementation-plan.md` in its order (walking skeleton first, then by dependency). For each unit, write its brief `units/<U-nn>.md` and run the TDD loop (`skills/tdd-loop`):
   - **test-author** (RED) → write a failing test and confirm it fails
   - **implementer** (GREEN) → minimal implementation until everything is green
   - **refactorer** (REFACTOR) → improve structure while staying green
   - Repeat until the unit is done, then move to the next unit.
3. **qa-test** verifies the stage-6 gate independently: all tests pass + coverage threshold met + every scenario covered.

Update `sdd-state.json` after each unit. When done, suggest `/sdd-review`.

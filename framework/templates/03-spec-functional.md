# Functional specification · <product>

> One of the stage 4 artifacts. IDs SPEC-F-xx, each mapping to requirements and scenarios.

## Summary
<!-- at most 10 lines -->

## Overview
<one paragraph on what this module / system does>

## Function list
| ID | Function | Requirement | Scenario |
|----|----------|-------------|----------|
| SPEC-F-01 | | FR-001 | |

## Detailed specification

### SPEC-F-01 <function>
- **Source**: FR-001 / <scenario>
- **Trigger**: <who / which event triggers it>
- **Preconditions**:
- **Main flow**:
  1.
  2.
- **Business rules**: <calculation / validation / state-transition rules, precise and unambiguous>
- **Errors and edge cases**: <behaviour on invalid input, extreme values, concurrency>
- **Acceptance / test points**: <what counts as correct>

## State machine
Required when the product has states (size M / L: for every main state machine). Include unexpected entry states: an input already active, an event with no preceding press, cancel / blur.

```mermaid
stateDiagram-v2
  [*] --> <state>
  <state> --> <state>: <event>
```

## Key sequences (size M / L)
The 1–2 most important or hardest flows.

```mermaid
sequenceDiagram
  actor User
  User->>System: <action>
```

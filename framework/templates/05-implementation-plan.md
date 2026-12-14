# Implementation plan · <product>

> Written by stack-advisor at the end of 5-architecture; the orchestrator follows it in 6-implement and keeps the status column current.
> Each unit cites spec items by ID and link; it never copies them (`framework/skills/design-docs`).

## Summary
<!-- at most 10 lines: how many units, the order, which can run in parallel, progress -->

## Approach
- **Walking skeleton first**: U-01 is the thinnest path through the whole product (e.g. "the board shows and one click opens a cell"), so that integration problems show up early. Later units add behaviour on top.
- Then order by dependency; among units that are ready, core rules first, then edge cases, then periphery.
- Units with no dependency between them and disjoint write sets may run in parallel.

## Units
| Unit | Goal (one sentence) | Spec items | Scenarios | Modules / write set | Depends on | Done when | Status |
|------|---------------------|------------|-----------|---------------------|------------|-----------|--------|
| U-01 | Walking skeleton: <…> | [SPEC-F-01](spec/functional.md#spec-f-01-) | S-C1-01 | <module>: src/<path> | – | <tests that must pass> | planned |
| U-02 | | | | | U-01 | | planned |

Status: planned / in progress / done / blocked (with the reason).

## Dependency diagram
```mermaid
flowchart LR
  U01[U-01 skeleton] --> U02[U-02 <…>]
  U01 --> U03[U-03 <…>]
```

## Changes to the plan
<!-- dated lines: what changed and why (a new unit from a change request, a split, a reordering) -->

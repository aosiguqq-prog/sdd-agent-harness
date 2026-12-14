# Architecture and stack selection · <product>

> Stage 5 artifact. Follow `framework/skills/design-docs`.

## Summary
<!-- at most 10 lines -->

## System context
```mermaid
flowchart LR
  User((User)) --> App[<product>]
  App --> Ext[<external service, if any>]
```

## Selected stack
- Profile: `stacks/<profile>`
- Rationale (with reference to the NFRs):

## Release target
- Target: `github-pages` (static site) / `github-repo` (source only)
- Static-site test (all must hold for `github-pages`): output is files only · no own back end · no run-time secret · external APIs work from the browser without a proxy
- For `github-pages`: base path `/<repo>/`, routing (hash routes or `404.html` fallback)

## Candidate comparison
| Candidate | Fit | Ecosystem / familiarity | Risk | Verdict |
|-----------|-----|-------------------------|------|---------|

## Architecture decision records (ADR)
### ADR-001 <decision title>
- Context:
- Decision:
- Trade-offs / rejected alternatives:
- Consequences:

## Modules and directory structure
```
<planned source tree>
```

## Module map
The lightweight replacement for a detailed design document: where everything lives and where its boundaries are.
Written before implementation (the design), kept true to the code afterwards (as built). Reviewers check that it matches the code.

| Module | Responsibility (one sentence) | Public interface | Depends on | Implements | Tests | Files |
|--------|-------------------------------|------------------|------------|------------|-------|-------|
| <module> | | <functions / components other modules may use> | <modules> | FR-001, SPEC-F-01 | tests/<file> | src/<path> |

```mermaid
flowchart TD
  ui[<ui module>] --> core[<core module>]
  ui --> storage[<storage module>]
```

Rules: dependencies point one way (no cycles); a module is used only through its public interface; a new module, a new dependency or a moved responsibility is a change to this map.

## Key sequences (if not in the spec)
<the 1–2 flows that cross several modules; Mermaid sequenceDiagram>

## Test and coverage strategy
- Unit / integration / end-to-end layers:
- Coverage thresholds:
- How BDD scenarios are wired in as acceptance tests:

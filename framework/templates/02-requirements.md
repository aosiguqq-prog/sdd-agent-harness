# Requirements · <product>

> Stage 3 artifact. Every requirement has a unique ID and is traceable and verifiable.
> Follow `framework/skills/design-docs` (IDs as headings or table rows, summary first, links instead of copies).

## Summary
<!-- at most 10 lines: what the product must do, how many FR / NFR, what changed since the last version -->

## User flow (size M / L)
The steps a user goes through from start to finish. Each step cites the FRs it needs.

```mermaid
flowchart LR
  A[<first step>] --> B[<next step>] --> C[<end>]
```

## 1. Functional requirements (FR)

| ID | Requirement | Priority (MoSCoW) | Acceptance criteria | Source scenario |
|----|-------------|-------------------|---------------------|-----------------|
| FR-001 | <The user can …> | Must | <what counts as passing> | <feature / scenario> |
| FR-002 | | Should | | |

## 2. Non-functional requirements (NFR)

| ID | Category | Requirement (measurable) | Acceptance criteria |
|----|----------|--------------------------|---------------------|
| NFR-001 | Performance | <e.g. P95 response < 300 ms> | <how it is measured> |
| NFR-002 | Security | | |
| NFR-003 | Usability | | |

### NFR checklist
Every row gets a requirement ID or "not needed, because …". Nothing is skipped silently.

| Area | Requirement or reason it is not needed |
|------|----------------------------------------|
| Performance | |
| Security | |
| Privacy (personal data) | |
| Availability / offline | |
| Accessibility (keyboard, screen reader, contrast) | |
| Supported devices and browsers | |
| Internationalisation / languages | |
| Maintainability (tests, coverage, lint) | |

## 3. Constraints and assumptions
- Constraints: <technical / compliance / time …>
- Assumptions:

| ID | Assumption | What it decides | Status |
|----|------------|-----------------|--------|
| R-1 | | | unconfirmed / confirmed / changed: … / dropped |

## 4. Traceability matrix (FR ⇄ scenario)

| Requirement | Related scenarios | Notes |
|-------------|-------------------|-------|
| FR-001 | <scenario> | |

## 5. Open questions
- [ ] <points the user needs to confirm>

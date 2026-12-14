# UI / interaction specification · <product>

> IDs SPEC-U-xx and MSG-xx. Omit this volume for projects without a UI.

## Summary
<!-- at most 10 lines -->

## Screen list
| ID | Screen | Requirement / scenario |
|----|--------|------------------------|
| SPEC-U-01 | | |

## Screen transitions
```mermaid
flowchart LR
  S1[SPEC-U-01 <screen>] -->|<action>| S2[SPEC-U-02 <screen>]
```

## Screen specification

### SPEC-U-01 <screen>
- **Target user / entry point**:
- **Layout and main components**:
- **Interaction flow**: <action → feedback>
- **States**: default / loading / empty / error / success
- **Input items** (one row per item):

  | Item | Type | Length / range | Required | Validation | Message on error |
  |------|------|----------------|----------|------------|------------------|
  | | | | | | MSG-01 |

- **Accessibility / responsive requirements**:
- **Test points**:

## Message list
Every text shown to the user for feedback, errors and confirmations. Code and tests refer to these IDs.

| ID | When it is shown | Text | Type (info / warning / error / confirm) |
|----|------------------|------|-----------------------------------------|
| MSG-01 | | | |

## Global conventions
<design system, component library, colours / type sizes, tone of copy>

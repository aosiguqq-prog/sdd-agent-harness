---
name: design-docs
description: How to write the product's requirements, specification and architecture documents so that a person can grasp the product and an AI role can find exactly what it needs - IDs, index, summary first, links instead of copies, size limits, required diagrams, common policies. Use whenever writing or updating requirements.md, spec/, architecture.md, common-policies.md or PROJECT.md.
---

# Skill: Design documents that people can grasp and AI can search

The documents serve two readers:
- **A person** who wants the whole picture quickly and the details only when needed.
- **An AI role** that, at each step, should find and read only the few items its task needs.

Both are served by the same rules: small, structured, linked documents with a short summary on top.

## 1. Structure rules (every design document)
1. **One item = one heading with a unique ID**, e.g. `### SPEC-F-03 Win and loss`. A role finds an item by searching its ID and reads only that section.
2. **Summary first.** Every file starts with `## Summary` (at most 10 lines): what this file decides, which items it holds, and what changed since the previous version.
3. **An index per folder.** `spec/README.md` (template `framework/templates/03-spec-index.md`) lists every item: ID, title, link, source requirement. Read the index first, then jump to items.
4. **Link, never copy.** A fact is written in one place only. Elsewhere, cite its ID with a relative link: `see [SPEC-F-03](functional.md#spec-f-03-win-and-loss)`. A change is then made once.
5. **Fixed templates and headings** from `framework/templates/`, so that "Acceptance", "Errors and edge cases" and the like are always found under the same heading.
6. **Traceability in tables**, not prose: requirement ⇄ scenario ⇄ spec ⇄ module ⇄ test.
7. **Size per file** (see `framework/gates/size-budget.md`, "Document size"). When a file grows past it, split it by topic and link the parts from the index.
8. **Decisions by ID.** Customer decisions are cited as `(DEC-nnn)`, architecture decisions as `(ADR-nnn)`; the reasons stay in `decisions.md` and `architecture.md`.

## 2. Required diagrams
Diagrams are written in Mermaid inside the Markdown (GitHub renders them). Draw the ones the size requires; keep each small enough to read at a glance.

| Diagram | Where | S | M | L |
|---|---|---|---|---|
| User flow: the steps a user goes through from start to finish | `requirements.md` | – | required | required |
| System context: the product's parts and what it connects to | `architecture.md` | required | required | required |
| Screen transitions (products with a UI) | `spec/ui.md` | – | required | required |
| State diagram for each main state machine (game state, order status, …) | `spec/functional.md` | if it has states | required | required |
| Data relations (ER), if the product stores structured data | `spec/data.md` | – | required | required |
| Sequence of the 1–2 most important or hardest flows | `spec/functional.md` or `architecture.md` | – | required | required |
| Module dependencies | `architecture.md` (module map) | – | required | required |

A state diagram covers unexpected entry states too (an input already active, an event with no preceding press, cancel / blur).

## 3. Requirements: user flow and NFR checklist
- `requirements.md` contains the **user flow** diagram (M / L).
- `requirements.md` contains the **NFR checklist** from its template: performance, security, privacy, availability / offline, accessibility (keyboard, screen reader), supported devices and browsers, internationalisation, maintainability. For each one write the requirement, or "not needed, because …". Nothing is skipped silently.

## 4. Specification: screens and messages (products with a UI)
- `spec/ui.md` has a **screen list** and the **screen transition** diagram.
- For every input item: type, length / range, required or not, validation rule, the message shown on error.
- A **message list** (`MSG-nn`): every text the product shows to the user for feedback, errors and confirmations, in one table. Code and tests refer to message IDs; translations follow the same table.

## 5. Common policies (`common-policies.md`, written in 5-architecture)
Rules that every unit's code must follow the same way, so that roles working in separate sessions produce consistent code. Template `framework/templates/04-common-policies.md`. At least: error handling, logging, naming, configuration, dates / numbers / text formatting and i18n, permissions (if any), and how user-visible text is managed. Keep each policy to a few lines with one example.

## 6. What not to write, and why
The traditional detailed design document is replaced by the **module map** in `architecture.md` (template `framework/templates/04-architecture.md`) plus the code and the tests. The module map tells a maintainer where each responsibility lives, what each module offers and depends on, and which requirements and tests belong to it; it is kept true to the code and checked in review. Do not write:
- **Per-function processing details** (input-process-output, flowcharts, pseudo-code): they repeat the code and go stale; the code is the exact description.
- **Method-level specifications** (parameters, return values): they belong in the code's types and doc comments.
- **Unit-test case sheets**: in TDD the tests are the executable specification, named after the requirement IDs.
- **Hand-drawn class diagrams**: generate them from the code when needed.
- **Pixel-level screen layouts**: the running product or a prototype shows them better.
Write a short "why" (an ADR or a code comment) wherever the design intent is not obvious from the code.

## 7. The project map (`PROJECT.md`)
`PROJECT.md` is the one-page entry point for a person: what the product is, where it stands, and a **capability card** per capability (scenarios, screens, modules, tests, decisions, status) with links to the details. The orchestrator keeps it current at every gate. Size: one page for S, at most two for M.

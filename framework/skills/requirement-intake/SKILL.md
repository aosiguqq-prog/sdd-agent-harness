---
name: requirement-intake
description: Method and clarity checklist for clarifying requirements with the customer. Use when a vague product idea needs to be questioned into shape, or to judge whether requirements are clear enough to start. Mainly used by the intake role.
---

# Skill: Requirement Intake and the Clarity Bar

Turn a one-liner or vague idea into structured, buildable requirements — without asking too little or asking the customer to death.

## Questioning principles
- Ask in **rounds of a few questions each**, most important first, until every dimension below is covered. The goal is coverage, not a fixed number of questions: do not move on after one short round if dimensions are still open.
- Attach **a default assumption to every question**; if the customer does not answer, proceed with it (and mark it as an assumption in the output).
- First restate what you already understood, then ask what still needs clarifying — it lowers the customer's effort.
- Accept and parse reference files from the customer (colour schemes, styles, feature notes) and fold them into the profile.

## Question dimensions (covering these is enough)
1. **Who and why**: target users, core pain point, usage context.
2. **App type**: CLI / web / mini-app / desktop …
3. **Feature scope**: must-haves vs explicit exclusions (in / out).
4. **Look and feel** (front-end products): colour theme, style, reference sites or files; otherwise "platform recommends".
5. **Technology preference** (if any): language / framework / back end; otherwise "platform recommends".
6. **Success criteria**: what counts as done (measurable where possible).
7. **Constraints**: platform, time, existing systems, data sources.
8. **Product size**: S / M / L (see `framework/gates/size-budget.md`); recommend one as the default.
9. **Reference product or convention**: "Should it work like <a well-known product>?" (e.g. classic Windows Minesweeper). If yes, every detail the customer does not state follows that reference, so dozens of behaviours are settled by one answer.
10. **Delegation policy**: which areas the customer wants to decide personally (e.g. look, sound, wording, rules of play) and which may be decided by the roles following the reference or common convention. Every later role reads this policy to know when to ask and when to decide.

## Feature walkthrough (size M and L)
After the scope is clear, run one more round over the core capabilities. For each one, ask the few behaviours a user will notice, as concrete situations with a default answer: how it starts, what happens on a normal use, on a mistake or edge case, and how it ends (e.g. "When the player loses, are all the pineapples shown? Default: yes"). Skip details covered by the reference product or delegated by the customer.

## Clarity checklist (all must be met to proceed)
- [ ] Target users and roles are clear
- [ ] App type is decided
- [ ] Feature scope in / out is clear
- [ ] Success criteria are measurable
- [ ] Look-and-feel / technology preferences are recorded (or explicitly delegated to the platform)
- [ ] Key constraints and assumptions are listed
- [ ] Product size is set and the in-scope capabilities fit its cap
- [ ] A reference product / convention is recorded (or "none")
- [ ] The delegation policy is recorded: what the customer decides, what the roles may decide
- [ ] Size M / L: the feature walkthrough round is done

## When to stop asking
- Every box is checked, or
- The customer explicitly says "that's it, start" (record the remaining open items as assumptions / open questions for later stages).

## Output
Write `discovery.md` (requirement profile). Open items go into the "open questions / assumptions" list so the orchestrator can decide whether to come back to them later.

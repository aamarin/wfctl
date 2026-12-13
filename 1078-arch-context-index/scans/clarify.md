# Clarify scan: arch-context-index

## Session 2026-12-13

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1078-arch-context-index/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Deferred |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow** — FR-006 required two lead lines without saying what they say, so the tests for O6 and O14 had no expected text.
  Q: What do the two lead lines say? → A: The text in `design.md`'s level-1 walkthrough.
  Basis: `design.md` level 1, which renders both lines; unattended run, recommended option taken.
  Decided against **B, a marker on each entry instead of lead lines**: it repeats the instruction on every entry, which costs more than the two lines it replaces.
  Decided against **C, one combined lead line above both groups**: it can't say where the full entries end and the index entries start.
- **Domain & Data Model** — FR-004 didn't say in what order entries print within a group.
  Q: In what order do the entries print within each group? → A: In the order the default form prints them.
  Basis: FR-002 and SC-002 compare the two forms; unattended run, recommended option taken.
  Decided against **B, index entries grouped under each context**: a record that governs several contexts would print once per context, and the slug set comparison in SC-002 would need to remove duplicates.

### Outstanding

None.

### Deferred

- **Completion Signals** — SC-003 says agents name the needed records "as often as" with the default output, without a count of tasks or agents. The walkthrough C10 in `test-plan.md` sets that, which is a test design detail for the plan step.

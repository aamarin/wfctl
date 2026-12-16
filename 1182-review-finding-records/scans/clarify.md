# Clarify scan for #1182

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1182-review-finding-records/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Deferred |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — whether a `fixed` finding with no disposition is undecided.
  Q: Does it read as undecided? → A: No, it counts as fixed, with the disposition left out.
  Basis: nobody answered, so the recommendation stands. The reviewer's status says the gap is closed, and reports carry every fixed finding forward, so counting them would grow the undecided total each round.
  Decided against **counting it as undecided**: 1,109 of the 1,565 stored plan findings are fixed, so the count would hide the open ones.
- **Domain & Data Model** — whether a testing finding carried into the plan review is one finding or two.
  Q: One finding or two? → A: Two entries, one per review, never added together.
  Basis: nobody answered, so the recommendation stands. `finding-records-beside-reports` identifies a finding by the reviewer's own ID.
  Decided against **linking PR-050 to TR-022 with `same_as`**: the existing rule links findings within one group, and #1187 and #1198 read that rule.

### Deferred

- **Constraints & Tradeoffs** — the record file's name and location. The maintainer decides it, and the PR body asks. The spec uses the proposal until then.

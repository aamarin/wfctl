# Clarify scan: doctor and accept report a testing policy that isn't shaped like one

## Session 2026-12-04

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/890-doctor-testing-policy-shape/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Functional Scope & Behavior**: the spec didn't say whether `## Open decisions` is part of a policy's shape, and the skill's template carries one.
  Q: Is `## Open decisions` part of a policy's shape? → A: No.
  Basis: section 10 of the `testing-strategy` skill and issue #890 both list only the four sections, and the handoff says to take the rules from the skill rather than add any.
  Decided against **B (require it on every policy)**: the skill would pass a record that doctor then reports, which is the disagreement the design rules out.
  Decided against **C (require it on a repo-wide policy only)**: the same disagreement, for repo-wide records only.
- **Edge Cases & Failure Handling**: the spec didn't say whether the accept refusal applies when an accepted policy is accepted again or its drawing is signed off again.
  Q: Does accept refuse a malformed accepted policy on a re-accept or a redraw? → A: Yes.
  Basis: on both paths a person agrees to the record again, and `accept_blockers` already runs its threat-code checks on them for that reason.
  Decided against **B (proposed records only)**: a person would sign off on a malformed policy again with nothing reporting it.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: the exact wording of each doctor line and refusal belongs to the plan's contract, not the spec.

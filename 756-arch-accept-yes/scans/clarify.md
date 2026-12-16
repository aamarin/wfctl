# Clarify scan: Accept several records with one approval

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /Users/andremarin/Development/wfctl-specs/756-arch-accept-yes/spec.md § Clarifications

The scan found one ambiguity. The user's earlier instruction already settled it, so it wasn't asked again.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling** — FR-003 says a failed check changes nothing, and FR-011 says the result matches accepting the records one at a time. The two disagree when an accepted record, amended or with a changed drawing, is named after the record that supersedes it. One at a time, the first accept would go through and the second would be refused.
  Q: What happens when an accepted record is named after the record that supersedes it? → A: The check refuses the run and nothing is accepted.
  Basis: the user's instruction on 2026-12-15, "Validate all requested records before accepting any". `predecessor_outcome` in `wfctl/arch/_records.py` shows the conflict can be found before any write.
  Decided against **stopping partway and listing the older record as outstanding**: the printed command could never succeed, since the older record stays superseded.
  Decided against **reordering the records so the older one goes first**: the records would be accepted in a different order from the one the user approved.

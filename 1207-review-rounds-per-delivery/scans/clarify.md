# Clarify scan

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1207-review-rounds-per-delivery/spec.md § Clarifications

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

No question met the bar for asking. The maintainer accepted the records and the
design on 2026-12-15, and they settle who authorizes, what each authorization
allows, and when each one ends. Two cases were missing from the spec, and both
follow from those records:

- **Edge Cases & Failure Handling** — the spec didn't say what added rounds do when
  two branches share a delivery.
  Resolved: both branches can use them, and a sign-off ends them only on its own
  branch.
  Basis: `review-rounds-per-delivery.md` has every branch on an issue share the
  open delivery's rounds, and `review-round-window.md` keeps a sign-off in the
  branch's own state folder.
  No options offered — no question was asked.
- **Edge Cases & Failure Handling** — the spec didn't say whether a delivery can
  open while the one before it has rounds left.
  Resolved: it can, and the unused rounds don't carry over.
  Basis: `review-rounds-per-delivery.md` leaves the timing to the maintainer and
  gives each delivery its own budget.
  No options offered — no question was asked.

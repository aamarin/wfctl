# Clarify scans

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/spec.md § Clarifications

All three answers came from the repository under auto-approve. None was put to the maintainer.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model**: the spec said the count starts at the round a reassessment names, but not whether that round counts or what happens to fixes carried over from earlier rounds.
  Q: After a reassessment, which corrections count toward the next one? → A: Corrections in the named round and every later round. A finding already listed as `fixed` earlier adds nothing.
  Basis: `plan-corrections-from-round-records` step 4 says wfctl "counts from that round on", and #1190 says a carried fixed status does not add a correction. The prototype counts a fix applied in the named round.
  Decided against **B, start at the round after the named one**: the reassessment is written before the next fix, so that fix is recorded in the named round and would never count.
  Decided against **C, count every finding listed as `fixed` from the named round on**: the fixes that led to the reassessment are still listed as fixed, so the count would start at two again.
- **Edge Cases & Failure Handling**: the spec didn't say whether a gap in the history from before a reassessment still makes the count unknown.
  Q: Does a review with no saved round from before the named round still make the count unknown? → A: No. Only the named round and later ones have to be complete.
  Basis: `plan-corrections-from-round-records`, Consequences: "Once the maintainer answers, the reassessment names its round, and the count is known from there."
  Decided against **B, stay unknown until every round is recovered**: a round that can't be recovered would send every later fix of that rule back to the maintainer, even after they answered.
- **Edge Cases & Failure Handling**: the spec covered a link to an ID no round lists, but not the ID the agent types.
  Q: What does the count say for a finding ID that no saved round lists? → A: It's unknown, and wfctl names the ID.
  Basis: #1190 says missing history is unknown and not zero. The prototype reports a finding in no saved round as unknown.
  Decided against **B, print zero**: a mistyped ID would look like a rule nobody has corrected, and a third fix could go ahead.
  Decided against **C, treat it as a usage error with exit 2**: `wfctl corrections` uses exit 2 for a mistyped option, and an ID can also be missing because its round was never saved, which the agent can recover.

### Deferred

- **Misc / Placeholders**: the exact line in `plan.md` that names a reassessment's round. The record requires the line, and the plan chooses how it's written, since both `/plan-review` and the count have to read the same form.

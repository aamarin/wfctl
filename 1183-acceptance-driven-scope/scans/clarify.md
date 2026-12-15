## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1183-acceptance-driven-scope/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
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

- **Functional Scope & Behavior** — FR-011 asked for a person and a place, but not whose words count when another session relays them.
  Q: Whose words count as the maintainer's decision on scope? → A: Only the maintainer's own, said in the session or written on the tracker.
  Basis: no answer came, so this is the recommended option. The test plan contract already says that only the named person's words answer an open question, and the proposed record leaves scope to the maintainer.
  Decided against **a relay counts when the row names who relayed it**: #1039's conflict came from a change that was authorized in one session and reached another branch.
  Decided against **any decision with a person and a place**: the place could then be another agent's message.
- **Domain & Data Model** — the spec said a settled edit isn't raised again, without saying for how long.
  Q: Which earlier outcomes keep an edit settled? → A: Every outcome since the scope was last agreed or amended.
  Basis: no answer came, so this is the recommended option. Each of those outcomes was judged against the same agreed text, so it still holds.
  Decided against **only the newest outcome**: putting the issue back to a declined text would ask the maintainer the same question twice.
  Decided against **every outcome ever recorded**: an amendment changes what later edits are compared with, so an older judgment may no longer hold.
- **Edge Cases & Failure Handling** — nothing said how a wrong editorial outcome is corrected.
  Q: What happens when the maintainer disagrees with an editorial outcome? → A: A new outcome for the same text replaces it, and both stay in the list.
  Basis: no answer came, so this is the recommended option. The record has the PR body show editorial edits so the maintainer can disagree, which needs a way to act on it.
  Decided against **editing or deleting the row**: the list would no longer show that the edit was misjudged.

### Deferred

- **Misc / Placeholders** — the command's exact name, options, and output are a draft in design.md. The plan's contracts settle them.

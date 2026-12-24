# Clarify scan

## Session 2026-12-24

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/spec.md § Clarifications

The scan put no question to the maintainer. The agreed scope settles the first two findings, and the third is a routine choice within it.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow** — the spec gave each scenario one result and didn't say which one shows when its checks end differently.
  Q: What does a scenario show when its checks or attempts end differently? → A: The first of fail, known failure, not run, and pass that applies, with every check listed.
  Basis: the agreed scope says to preserve any established failure, and to withhold a pass while a check is unsettled.
  Decided against **putting not run ahead of a known failure**: an unsettled check would hide a failure the runner had already established.
- **Edge Cases & Failure Handling** — the spec didn't cover a repeated run with passes and an unfinished attempt.
  Q: What does it show? → A: Not run, with the counts.
  Basis: constraint 5 of the agreed scope says a session that hits its cap is never a pass.
  Decided against **a pass with a note**: the planned number of attempts didn't finish, so the pass would claim more than the run showed.
- **Edge Cases & Failure Handling** — the spec didn't say what happens once #912, #1207, or #1246 is fixed.
  Q: What happens when a check marked as a known failure passes? → A: It passes, and the runner says that the issue may be fixed.
  Basis: the agreed scope keeps each known failure only until its issue is fixed. The note is the agent's choice.
  Decided against **failing the run until the mark is removed**: one pass doesn't show that the issue is fixed, since agents vary between runs.

### Deferred

- **Non-Functional Quality Attributes** — the cap for each session has no amount. The plan step sets it from the costs #1190 and #1207 measured.

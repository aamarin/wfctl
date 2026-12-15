# Clarify scan: 1104-autocontinue-waits

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1104-autocontinue-waits/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — User Story 1 said "the run goes on from their
  answer", which could mean wfctl starts sending the agent on again by itself.
  Q: After the user replies with an ordinary message, does wfctl go back to sending the agent on by itself? → A: No, only once the user types a pipeline command.
  Basis: the agent derived it. `stop-hook-continues-autonomous-run` (accepted) says an ordinary message keeps the turn with the user. The maintainer asked the agent to settle routine choices itself.
  Decided against **resuming right after a reply**: it changes who owns a turn, which the accepted record settles and #1104 doesn't ask to change.
- **Edge Cases & Failure Handling** — The spec didn't say whether a question is
  recorded on a stop the hook already lets through for another reason.
  Q: Which stops record a question? → A: Every stop under auto-approve.
  Basis: the agent derived it from FR-003 and the first comment on #1104. There, the question came from a session that restarted before the answer. If that stop records nothing, the question is lost.
  Decided against **only the stops the hook would otherwise block**: a question asked in the user's own turn, or just before a restart, would be lost.
- **Interaction & UX Flow** — FR-008 limits the text to one line but didn't say
  which question to show when a message has several.
  Q: When a message has several questions, which one is shown? → A: The last one.
  Basis: the agent derived it from the recorded messages. In 53 of the 54 with a question mark, one is in the last paragraph. Earlier ones are often quoted from a handoff.
  Decided against **the first one**: it's often a quoted question from an earlier session.
  Decided against **all of them**: they don't fit on one 200-character line.

### Outstanding

None.

### Deferred

None.

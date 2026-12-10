# Clarify scan

## Session 2026-12-09

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1107-restart-send-misfire/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Edge Cases & Failure Handling**: the spec didn't say which hold shows when
  the conversation has no session open and also has subagents out.
  Q: Which hold shows first? → A: The no-session hold, and the subagent hold
  applies once the conversation holds the branch.
  Basis: the subagent notice names `/end-session restart`, which `end_cmd` in
  `cli.py` refuses for a conversation with no session open. Answered under
  auto-approve with no person asked.
  Decided against **B (the subagent hold first)**: it tells the user to run a
  command that `wfctl end` would then refuse.
- **Integration & External Dependencies**: the spec didn't say what the PR does
  if no `workmux send` delivery keeps the slash-command menu out.
  Q: What does the PR do? → A: It ships User Stories 1 and 3, references #1107
  instead of closing it, and files the menu gap as a follow-up issue.
  Basis: the #1107 session handoff says to use `Closes #1107` only if all three
  of the issue's questions are answered. Answered under auto-approve with no
  person asked.
  Decided against **A (ship and close #1107)**: it closes the issue with
  question 1 unanswered, which the handoff rules out.
  Decided against **C (hold the PR until a delivery works)**: it delays the
  stall fix, which the handoff ranks first, on a gap that may belong to
  workmux.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: which `workmux send` delivery keeps the menu out
  (`--skill`, `--file`, or another). The plan's research step chooses it
  against a real pane, since the spec states only the outcome.

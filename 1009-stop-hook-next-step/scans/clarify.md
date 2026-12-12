# Clarify scan

## Session 2026-12-08

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 2
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the issue lists an open question and a proposed record waiting on an accept as stops, and the approved design said neither stops an auto-approve run.
  Q: Under auto-approve, does an open question or a proposed record the agent can't accept stop the run? → A: Both stop the run. An open question is one the repository can't answer, such as a clarify question left `Outstanding`. A record the agent can't accept stops the run at the step that holds it.
  Basis: the user chose C in the session.
  Decided against **A** (neither stops the run): the user wants a person to see such records and questions before the run goes on to open a PR.
  Decided against **B** (only the record stops the run): the user treats an unanswerable question the same as an unacceptable record.
- **Constraints & Tradeoffs**: the issue lists a review group that can't run as a stop, and the design covered only the review past its round cap.
  Q: Does a first review group (`"when": "first"`) that can't run report a person's approval? → A: No, it's out of scope and tracked in #1049.
  Basis: the user chose B in the session, since the usual cause is the group's own rate limit, which needs its own answer.
  Decided against **A** (it stops the run like the round cap): a limit that clears by itself may need a wait rather than a sign-off, so it's decided separately.
- **Interaction & UX Flow**: the spec left open whether a plain "continue" hands a turn back to the pipeline.
  Q: Does a plain "continue" typed by the user count as a pipeline command? → A: No. Only a slash command does, and `/speckit.orchestrate` counts as one. The rename to `/wfctl-continue` is left to #597, where a comment records it.
  Basis: the user chose a command over a word in the session, after weighing that a word is a text match that can misread messages such as "don't continue yet".
  Decided against **A** ("continue" on its own counts): a text match decides messages such as "continue, but first explain X" by guesswork.
  Decided against **B** (only the existing slash commands count): it gave the user no short command for picking a run back up, and `/speckit.orchestrate` already does that.
  Decided against **C** (a short list of words counts): it widens the same text match to more words.

### Deferred

- **Non-Functional Quality Attributes**: whether `wfctl status --json` stays under 1 second on a full spec folder. This is a measurement for plan, recorded as an assumption in the spec and the design record.
- **Integration & External Dependencies**: whether the `UserPromptSubmit` input carries the prompt text, and how Claude Code's own continuation cap interacts with the hook's cap of 3. Both are checks against the host for plan, recorded as assumptions.

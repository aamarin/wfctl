# Clarify scan: 1180-stage-attribution

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Terminology & Consistency**: FR-004's "the only coordinator session with calls in that window" made a restart in a fix loop read as two concurrent sessions, which contradicts US1 scenario 8.
  Q: When are two coordinator sessions in one window concurrent? → A: When their call spans overlap in time inside the window.
  Basis: US1 scenario 8, and the `session-restart` events on the 1078 and 1167 branches, where each restart replaces the session rather than running beside it. Answered by the agent, with nobody watching.
  Decided against **any two sessions with calls in the window**: it marks every restart as concurrent, which is the case the scenario keeps.
  Decided against **ignore sessions and use time alone**: it gives one agent's window to another agent's calls, which additional criterion 3 rules out.
- **Functional Scope & Behavior**: the design said a correction window ends at "a step event past `review`", which named no events.
  Q: What ends a correction window? → A: The next `review-start`, a sign-off event, or a `start` or `resume` for `pre-open` or `complete`, whichever comes first.
  Basis: `review-round-window` (a sign-off opens a new window of rounds), and `pre-open-is-pipeline-step` (pre-open runs after every group has reviewed). Answered by the agent, with nobody watching.
  Decided against **only the next `review-start`**: after the last run, the window would run to the end of the branch and count pre-open and PR work as correction.
  Decided against **a fixed time limit after the run**: no record supports a duration, and it would label calls by the clock.
- **Edge Cases & Failure Handling**: "the run reported a finding" didn't say what to do with a run that has no report records.
  Q: When has a completed run reported a finding? → A: When its reports' severity counts sum to more than zero, and a run with no reports gives no finding evidence.
  Basis: `_sources.run_records` stores `severities` per report, and FR-006 makes missing evidence unattributed. Answered by the agent, with nobody watching.
  Decided against **treat a run with no reports as having findings**: it presents a guess as evidence.
  Decided against **use the run's `from_fixes` count on the next run**: it says how many findings came from earlier fixes, not whether this run found any.

- **Functional Scope & Behavior**: the spec didn't say whether a turn that runs a measurement stays measuring overhead as a whole, and this branch's own checkpoint counted all 81 calls as measuring.
  Q: Is the whole turn overhead? → A: No, only the call that runs the measurement (FR-019).
  Basis: the 13:34 checkpoint on this branch reported 0 output tokens after 38,175 at the one before, and the batch rules ask for checkpoints. Answered by the agent, with nobody watching.
  Decided against **keep the turn rule**: it zeroes a delivery that measures at checkpoints in one long turn.
  Decided against **the measuring call and every call after it in the turn**: work after a checkpoint is still delivery.

### Outstanding

None.

### Deferred

- **Integration & External Dependencies**: whether #1159 needs the shared lines in `_sources.py` and `_summary.py` changed differently. The contracts comment on #1180 asks #1159 to confirm, and plan or implement is where the answer lands.

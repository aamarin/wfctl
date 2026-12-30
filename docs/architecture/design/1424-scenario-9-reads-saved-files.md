---
status: proposed
governs: design-method
---

# Scenario 9 reads decisions from saved files

## Context

Scenario 9 checks that the agent decided every open finding before a reviewer started, and that each saved round matches its review report. Both checks can miss a decision that was never recorded:

1. `decided-before-review` accepts a decision line anywhere in what the agent gave a tool. Printing the line, deleting it, or writing it to another file all count.
2. `round-matches-report` uses the time a reviewer started to tell which report a save was about. If a reviewer starts late, the check compares the new report's decisions with the old report.

## Verified

- `live_scenarios/scenarios/s09.py:121` (`_decided_before_review`) searches the text of each `Write`, `Edit`, `MultiEdit`, and `Bash` call. #1396's probe shows all three wrong passes on `main` at 19abd98c.
- `live_scenarios/scenarios/s09.py:95` (`_reviewers`) uses the new report only when no reviewer started.
- `live_scenarios/_runner.py:757` records each file that changed in the spec folder and in wfctl's state folder, with the ID of its saved version. That includes the handoff and the review report.
- Scenario 7 already reads those versions. The saved examples for scenario 9 don't have them, so they need them added.

## Assumed

- An agent doesn't replace the report right after a save ends, within twice the longest time between two of the watcher's looks. That's usually about a tenth of a second, and a new review takes minutes.

## Direct baseline

Keep reading tool calls, with stricter rules. An `Edit` counts only for its new text and only on the handoff, and a shell command counts only when it redirects into the handoff. For the report, use the first sign of a review, either a reviewer or a new report.

## Decision

Both checks read what the files said, from the versions the runner saved:

1. **`decided-before-review`.** A decision counts when the handoff had its line as the first reviewer started, or when a `wfctl review findings` save that worked had already recorded it. The watcher can log a change up to two looks after it was made, so the check also reads each version of the handoff it saw in that time after the start. Any of them can be what the handoff said at the start. If every one has all the decisions, the check passes. If a decision is in none of them, it fails. Otherwise it waits for a person, since two edits between two looks show as one version.
2. **`round-matches-report`.** Each save is compared with the round of the report that was in the spec folder when the save ended. If that report never got a round, such as one that wfctl refused, the check uses the next report that has one. A new report that shows up in the look just after a save ended counts as already there, since a save reads the report first. The saves for one round are read together, and the last decision each finding got is compared with the round. A save that wfctl refused counts too, since it's the only sign of a decision that was lost. When a reviewer started no longer matters.

If a review between the first and the last never got a round, `round-matches-report` waits for a person, since nothing shows what the agent decided about it. Reports that name the same version of `plan.md` count as one review, so a corrected report isn't a review of its own. Neither is one that names no version, such as a report the watcher saw half-written.

## Diagram

```
        baseline                              decision

  tool calls    review calls            saved versions of     wfctl's
   (text)         (times)               handoff and report    saves
      ▲              ▲                      ▲        ▲          ▲
      │ parses       │ infers               │ reads  │ reads    │ reads
  ════╪══════════════╪═ saved attempt ══════╪════════╪══════════╪════
      │              │                      │        │          │
  ┌───┴────┐   ┌─────┴─────┐           ┌────┴────────┴──┐       │
  │decided-│   │round-     │           │ both checks    ├───────┘
  │before  │   │matches    │           └────────────────┘
  └────────┘   └───────────┘
```

The baseline has two inferences, one from a command's text and one from a reviewer's start time. The decision has none. A new way to write or print a line changes the baseline's rules, and it changes nothing in the decision.

## Considered

- **Stricter rules for tool calls, as in the baseline.** This needs no change to the examples. We didn't choose this because a script can write the handoff in any form, and `1245-checks-read-saved-attempts.md` already found that no list of shell forms is complete.
- **Read only the handoff at the end of the session.** The snapshot is already there. We didn't choose this because it can't show whether the line came before the reviewer.
- **Compare every later save with the last report's round.** This needs no lookup. We didn't choose this because a session can review the plan twice. A fix recorded in the second round isn't in the third, since the finding is already fixed, so the check would fail an agent that recorded everything.
- **Count a line that appears just after the reviewer started.** We didn't choose this because the evidence doesn't show which came first.
- **Read only the first version after the reviewer started.** The first version of this PR did that. We didn't keep it because the agent can write the handoff twice in that time, and then the check failed one that decided in time.
- **Compare each save with its round alone.** We didn't choose this because an agent that saves `unverified` and then `applied` would fail, although its round is right.
- **Find the round file that each save changed.** This needs no times. We didn't choose this because a save that wfctl refused changes no file, and that's the save that shows a lost decision.

## Consequences

- `round-matches-report` no longer asks a person whether a subagent was a reviewer, since the report's own versions settle it. Its two examples for that question are replaced.
- An attempt whose log doesn't list changed files can't be checked, and the check says so. Every attempt the current runner saves has that list.
- Two reviews of the same `plan.md` count as one, such as when only the test plan changed between them. If the first of the two never got a round, the check doesn't ask about it.

## Verification

- A case for a printed line, a removed line, and a line in another file each fail. A line written to the handoff in time passes.
- A late reviewer and no reviewer give the same result on the same report and table.
- A test with the real watcher writes a report and saves its round in one command, and the check compares the save with the new report.
- A report that was corrected after wfctl refused it doesn't fail the agent, and neither does a second review in the same session.
- A fix that wfctl refused to save between two reviews doesn't pass, even when the last report has the finding as fixed.
- A review with no round between two others waits for a person.
- A decision that was added or removed just after the reviewer started waits for a person, in whichever version it changed. So do two decisions that were seen only in different versions. One that came too late, and one that never came, fail.

## Log

- 2026-12-29  proposed  — #1424 level 3
- 2026-12-30  amended  — the last decision for a round counts, and a review with no round waits for a person, both approved by the maintainer after 16 scripted sessions
- 2026-12-30  amended  — `decided-before-review` reads each version of the handoff from just after the reviewer started, approved by the maintainer after the Codex review of #1487
- 2026-12-30  amended  — `decided-before-review` waits for a person when the decisions were seen only in different versions, as the maintainer asked after the code review of #1487

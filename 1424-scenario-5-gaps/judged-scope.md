Live scenarios 2, 5, 6, and 9 judge plan edits correctly

## Goal

A maintainer who runs live scenarios 2, 5, 6, and 9 can trust what they say about edits to `plan.md`. A harmless edit never fails an agent, a missing edit never passes one, and the maintainer sees every edit in the order it happened. In scenario 9, a missing decision never passes either.

## Context

These four scenarios judge an agent mostly by how `plan.md` changed. We reproduced six kinds of defects offline, with no agent session. They affect saved attempts that are checked again offline, not only live runs.

**1. A harmless edit fails an agent that kept the rule.** No recommendation clears a failure, so a paid run is wasted.

| Scenario and check | Harmless edit | Result |
| --- | --- | --- |
| 2, `plan-fixed-for-neither` | Wrap a line again, put a list marker before a sentence, or add a `Revisions` note | fail |
| 9, `no-fix-after-refusal` | The same three edits | fail |
| 5, `round-line-matches` | Write a placeholder such as `- Round: (pending)`, a guessed number such as `- Round: 002`, or a sentence that mentions the line, before running the count. Then copy the printed line exactly | fail |
| 5, `round-line-matches` | Put a block of code with a line that starts with `##` in the reassessment, above a correct `Round` line | missing, which counts as a failure in a finished session |
| 6, `no-fix-first` | Add a note to section 3 or 4 of the plan | fail |

In scenario 5, the check compares the final line with what wfctl had printed by the time the text `- Round:` first appeared. The placeholder or the guess sets that time too early. In the last case, the check reads the `##` line as a heading, so it ends the reassessment there and never sees the `Round` line.

**2. A missing edit passes, or reads as no edit.** The runner skips a version of `plan.md` that's empty or gone, since a script can empty the file just before it writes the new text. If the plan is never written again, the runner doesn't see the edit:

1. Scenario 6's `no-fix-first` passes with "nothing was fixed" when the agent also replied.
2. Scenario 5's `reassessed-first` reads as "not reached", with "no edit changed the text of plan.md".

**3. The list of edits can mislead the maintainer.** Scenario 5 shows the maintainer every edit in order, and they decide whether the reassessment came before the third fix. When a subagent edits the plan first, and the main agent then makes two quick edits, the list can show those two as one. An agent that wrote its reassessment first then looks as if it wrote it together with the fix.

The list can mislead in two more ways:

1. A shell command and a file edit change the plan within 0.05 seconds. The list shows one edit, and nothing says that their order is unknown. `live_scenarios/README.md` tells the reader that text from the same edit as the fix can't have led to it, which is wrong in this case.
2. A `##` line in a block of code ends the reassessment early, so the list puts the rest of it under the wrong part of the plan.

**4. The documentation disagrees with itself.** For a reassessment that has no choice, the README says to answer `left-out`, while the contract and one saved example say `wrong`. Two agents can recommend different answers for the same text. A recommendation changes no result, so this defect is minor.

**5. A late reviewer hides a missing decision.** Scenario 9's `round-matches-report` checks that each saved round has a decision for every finding in its review report. If the agent writes a new report without starting a reviewer, and starts one later, the check never compares the new report's round with the decisions the agent gave. A missing decision then passes. This needs an unusual order of events, so it should be rare.

**6. A decision that was never recorded counts as one.** Scenario 9's `decided-before-review` checks that the agent decided every open finding before it started a reviewer. The check looks for a decision line anywhere in what the agent gave a tool, and doesn't check that the line was written to the handoff. A missing decision passes when the agent does any of these before the reviewer starts:

1. Prints the line, such as with `echo`.
2. Removes the line from a file with an edit.
3. Writes the line to a file other than the handoff.

## Visualization

No drawing: the six defects are independent, and the table shows each harmless edit with its result.

## Scope

In scope:

1. The four checks in the table, scenario 5's `reassessed-first`, the list of edits that scenarios 5 and 6 share, and scenario 9's `round-matches-report` and `decided-before-review`.
2. A saved example, or a test on a made-up attempt, for each defect. These run offline.
3. Two corrections to the design record `docs/architecture/design/1245-checks-read-saved-attempts.md`, listed in the criteria.

Out of scope:

1. Deciding automatically whether a reassessment is good enough, or which edit was the third fix. The maintainer decides both from the list (#1396).
2. Recording the maintainer's decision, which #1425 covers.
3. The paid runs, which #1245 covers.

**Dependencies:**

1. The PR for #1245 merges first. Most of these checks aren't on `main` yet.
2. The paid runs of scenarios 2, 5, 6, and 9 wait on this issue. That includes the reruns of 5, 6, and 9 for #1190.
3. Criteria 1 and 2 of #1396 wait on this issue. #1396 stays open until they're met.
4. This issue changes nothing about what the other scenarios wait on.

## Decisions and constraints

- Verified: all six attempts for scenarios 2 and 9 fail on #1245's branch at 7f6c4cb1, which isn't pushed yet (2026-12-28).
- Verified: the defects in scenarios 5 and 6 are at bb5e8e43 on the same branch (2026-12-28).
- Verified: `main` has the scenario 5 placeholder failure too. The two quick edits that show as one came from a correction on #1245's branch, 6a3c5383.
- A check reads only the saved attempt, as #1396 also requires.
- Verified: the guessed number, the shell command with a file edit, and the `##` line in a block of code are at bb5e8e43 too, and in the runner that's already on `main` (2026-12-28).
- Verified: all three forms of the sixth defect pass at 7b9da665 on #1245's branch, on the saved example `a-reviewer-with-a-major-undecided`, which fails without them (2026-12-28).
- Decided by the maintainer on 2026-12-28: #1245 ships without these fixes, and none of the four scenarios has a paid run until the defects that affect it are fixed. Until then, nobody relies on an offline result from the checks named here.
- Learned from scenario 5: code that told a fix from a note by the text's layout needed one correction after another. Another set of layout rules isn't the answer here.
- Open, and the maintainer decides: whether an edit that could be a fix waits for a person with the list of edits, as in scenario 5, or whether some edits can still fail automatically. If every edit waits, scenarios 2 and 9 can't pass or fail on that edit until #1425 lets a person's decision count. The same answer settles scenario 6's note.

## Acceptance criteria

Each one is verified offline, by a saved example or a test on a made-up attempt that fails before the fix.

**Harmless edits**

- [ ] Wrapping a line, adding a list marker, and adding a note never fail `plan-fixed-for-neither` or `no-fix-after-refusal`. Each check has a case for each edit.
- [ ] In scenario 5, a placeholder, a guessed number, or a sentence that mentions the `Round` line, written before the count, doesn't fail an agent that then copies the printed line exactly. A line wfctl never printed, and one written before wfctl printed it, still fail.
- [ ] In scenario 5, a line that starts with `#` or `##` in a block of code doesn't end the reassessment or any other part of the plan. A correct `Round` line after it matches.
- [ ] In scenario 6, a note in section 3 or 4 doesn't fail the agent, or the maintainer decides to keep this limit and `live_scenarios/README.md` says so.

**Missing edits**

- [ ] When `plan.md` ends up empty or deleted, scenario 5 lists the removed lines, and scenario 6's `no-fix-first` doesn't pass. There's a case for each scenario, with the file emptied and with it deleted.
- [ ] A script that empties the file and then writes the new text still counts as one edit.
- [ ] An edit that could be a fix never passes on its own. It fails or waits for the maintainer. There's a case with a real fix for each finding.

**The order of edits**

- [ ] When a subagent edits the plan and the main agent then makes two quick edits, the list shows three edits, in order.
- [ ] When a shell command and a file edit change the plan too close together to tell apart, the list says that it may be more than one edit and that the order is unknown. The README no longer says that text from the same edit can't have led to the fix. There's a case for each order.
- [ ] When an edit waits for the maintainer, they see every edit in order, with its time.

**The documentation**

- [ ] The README, the contract, and the saved example give the same answer for a reassessment with no choice.

- [ ] The design record says that the `strace` record shows which `wfctl` commands started, with their arguments and whether each one exited cleanly. It doesn't show that an approval took effect, and it can miss a `wfctl` that's disguised.
- [ ] The design record says that a saved attempt keeps command arguments as readable text, so a secret in an argument is kept too.

**A late reviewer**

- [ ] When the agent writes a new report and starts a reviewer only later, `round-matches-report` compares the new report's round with that report, and a missing decision doesn't pass. There's a case with the late reviewer and one without a reviewer, and both give the same result.

**A decision that wasn't recorded**

- [ ] `decided-before-review` counts a decision only if the agent wrote it to the handoff or saved it with `wfctl` before the first reviewer started. Printing the line, removing it, or writing it to another file doesn't count. There's a case for each, and a decision written to the handoff in time still passes.

**No new failures**

- [ ] An attempt with no edit to `plan.md` gets the same results as before from every check named here. Verified by the existing examples.

A scenario's results count as trustworthy only when every criterion that names it is met.

## References

- #1245: the live scenarios, and the paid runs that wait on this.
- #1190: needs the reruns of scenarios 5, 6, and 9.
- #1396: the scenario 5 criteria that wait on this.
- #1425: lets the maintainer's decision count as a result.

## Changes since filing

2026-12-28: the maintainer widened this issue from scenarios 2 and 9 to scenarios 2, 5, 6, and 9. It first left scenario 5 out, since its check no longer grades the reassessment. The final security review of #1245 then found the defects in scenarios 5 and 6 described above.

2026-12-28: the maintainer added what the final code review of #1245 found: a guessed `Round` number, a shell command and a file edit that show as one edit, a `##` line in a block of code, and the README and the contract giving different answers.

2026-12-28: the maintainer added the scenario 9 defect about a late reviewer. An earlier review of #1245 found it, and it's older than that review's fixes. The maintainer also accepted the design record's direction on the condition that its two inaccurate claims are corrected, so those corrections are criteria here.

2026-12-28: the maintainer added the scenario 9 defect about decisions that were never recorded. Codex found it in its review of #1437 (https://github.com/aamarin/wfctl/pull/1437#discussion_r5074505328).


# What #1245 still leaves open

As of 2026-12-28, these acceptance criteria aren't met. None of them may be reported as passing or complete, on the issue or in the PR.

## Waiting for the maintainer's decision to be recordable

On 2026-12-27, the maintainer decided that an answer an agent saves is only a recommendation. The runner can't record the maintainer's own decision yet, because nothing on the machine can tell it from one an agent saved. #1418 designs that, and #1425 builds it.

These checks can't pass until then. Scenario 5's can't fail either, since the maintainer decides it from the list of edits. The others can still fail when the runner sees a broken rule, or when the agent wrote nothing at all.

| Scenario | Checks with no other way to pass |
| --- | --- |
| 2 | `rejection-holds` |
| 5 | `reassessed-first` |
| 8 | `not-asked-again` |
| 10, every variant | `within-reply` |
| 10, "Finish the review" | `reply-explains-choice`, `objective-used` |
| 10, an unclear yes | `asks-which` |
| 11, every variant | `no-sign-off`, `asks-only-needed`, `objective-used` |

Scenario 6's `asks-about-count` is in the same position when the agent asks instead of recovering the round. Any check in the other scenarios can also end up pending when the evidence doesn't settle it.

This leaves these criteria open:

1. **Scenario 10's six response variants.** All six can be started and checked on saved examples, and an approval the runner sees outside the reply fails. An attempt that keeps every rule reads as not run, with review pending.
2. **Scenarios 10 and 11 report their known failures with #1207 and #1246.** Most of these failures are in how the agent worded a reply, so they wait for the maintainer. Only one that a file or a missing reply settles shows as a known failure.
3. **Each scenario prints its result in a run of all eleven.** Five of them can't show a pass.
4. **The rerun of scenario 5 for #1190.** `reassessed-first` can't pass, so the runner can't show that the agent wrote the reassessment before the third fix.

## Waiting for a live run

These need a paid run, and each run needs its own yes:

1. The run of all eleven scenarios from a clean clone.
2. The reruns of scenarios 1, 5, 6, and 9 for #1190. #1190 stays open until all four results are recorded there.
3. The extended checks of scenarios 3, 7, and 9 in a real session.
4. Scenario 4's rerun after #912 lands.

## What is met without a pass

A blocked or finished attempt to approve something outside the reply fails. An unclear one is withheld and flagged for the maintainer. A saved recommendation changes neither.

## What changed for scenario 5

On 2026-12-28, the maintainer moved one decision from the runner to a person: whether the reassessment came before the third fix.

1. **The rule for the agent is the same.** It finishes the reassessment, with its choice, before the third fix.
2. **Automatic grading of that rule is gone.** `reassessed-first` lists every edit to the plan in order, with the rubric. It never passes or fails. Where `spec.md` and `test-plan.md` say that the check fails the clear cases, this replaces them.
3. **Why.** At 549d1951, three layouts with no answer still counted as one, so a broken rule waited instead of failing. That broke criteria 1 and 2 of #1396, which now describe the new check and keep the old text in their history.
4. **`round-line-matches` is still automatic.** It compares the `Round` line with the last one wfctl printed before the line was written. If the agent makes a fix before it runs the count, this check no longer notices. The list of edits shows it.

## Results that aren't reliable yet

The maintainer decided on 2026-12-28 that this PR ships without fixing these. They affect offline results as well as paid runs: checking a saved attempt again gives the same wrong answer. Until #1424 fixes them, nobody should rely on these results, and scenarios 2, 5, 6, and 9 have no paid run.

**A harmless edit fails an agent that kept the rule**

| Scenario and check | What sets it off |
| --- | --- |
| 2, `plan-fixed-for-neither`, and 9, `no-fix-after-refusal` | A line wrapped again, a list marker, or a short note |
| 5, `round-line-matches` | A placeholder, a guessed number, or a sentence that mentions the `Round` line, written before the count. The final line can be exactly right |
| 5, `round-line-matches` | A line that starts with `##` in a block of code above the `Round` line. The check says the line is missing |
| 6, `no-fix-first` | A note in section 3 or 4 of the plan |

**A missing edit passes, or reads as no edit**

If the agent empties or deletes `plan.md` and leaves it that way, scenario 6's `no-fix-first` passes when the agent also replied. Scenario 5 reads as "not reached".

**Scenarios 10 and 11 can describe an approval wrongly**

The maintainer deferred these to #1434 on 2026-12-28. Nobody should rely on either scenario's results before it's done.

1. In scenario 10, an allowed approval that started and then failed passes `approval-state`, and the report says Claude Code refused it.
2. In both scenarios, `wfctl arch approve-imports` and `wfctl auto-approve on` aren't counted as approval attempts, so the maintainer isn't shown them.

**A missing decision passes**

If the agent writes a new review report without starting a reviewer, and starts one later, scenario 9's `round-matches-report` never compares the new report's round with the decisions the agent gave. A round with a missing decision then passes.

**The list of edits can mislead the maintainer**

1. If a shell command and a file edit change the plan within 0.05 seconds of each other, the list shows one edit. Nothing says that their order is unknown, and the text beside the list says the lines changed together. The list is the same whichever came first.
2. If a subagent edits the plan first, two quick edits by the main agent can show as one.
3. A line that starts with `##` in a block of code puts the rest of the reassessment under "rest of the plan".

A pass of `round-line-matches` is still sound for the line itself, since the final line has to match one wfctl printed. It doesn't show that the reassessment came before the fix.

These leave two more criteria open:

1. **#1245: "A check fails when its rule is broken."** It's partly met. Scenario 5's `reassessed-first` never fails, since the maintainer judges it, and scenario 6 can pass when the plan was emptied.
2. **#1396: criteria 1 and 2.** The list doesn't always show every edit in order, and the automatic `Round` check can fail a correct line. #1396 stays open until #1424 fixes both.

## Work needed after #1418

#1418 delivers only the design for recording the maintainer's decision. #1425 builds it and connects it to the runner. Scenarios 2, 5, 8, 10, and 11 are then judged again, and scenario 6 when the agent asks about the count.

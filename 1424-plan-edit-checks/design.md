# Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

Contexts: design-method

## Problem Statement

A maintainer who runs scenarios 2, 5, 6, and 9 trusts what they report. A harmless plan edit never fails an agent, a missing edit or decision never passes one, and the maintainer sees every edit in the order it happened.

## Recommended Direction

A check passes or fails on its own only when the saved evidence settles the question. When an edit could be premature, a person decides, with every edit listed in order.

The maintainer approved this behavior on 2026-12-29, with two conditions. An ambiguous edit neither passes nor fails automatically, and a violation that the evidence establishes still fails automatically.

The work ships in two PRs. Scenario 5 goes first, since criteria 1 and 2 of #1396 wait on it.

### First PR: scenario 5

1. **The `Round` line.** The check finds when the exact line in the finished plan was last put there, and compares it with what wfctl had printed by then. An earlier placeholder, guess, or sentence no longer sets that time. A line wfctl never printed still fails, and so does one written before wfctl printed it.
2. **A `##` line in a block of code.** The code that splits the plan into parts ignores headings inside a block of code. It uses `_in_code`, which sections 3 and 4 already use, so this adds no new layout rule.
3. **An emptied or deleted plan.** If the plan ends up empty or gone, that's an edit, and the list shows the removed lines. If text follows, the emptying and the new text stay one edit. The list then gives both times when they differ, so a plan that was empty for a while is visible.
4. **A subagent's edit.** The list puts all calls in time order before it matches them to saved changes. If one saved change holds edits from both the main agent and a subagent, a note says that the order is unknown.
5. **A shell command beside a file edit.** If the file edits don't account for a saved change, and another call could have made part of it, the list says that it may be more than one edit and that the order is unknown. It names each call's tool and time, but not its text, since the agent wrote that. Two shell commands get the same note when both were running as the plan changed, even if neither one names `plan.md`. The check reads this from the start and end time of each call and from the longest time between two looks at the files. Each attempt already saves all of them.
6. **The README.** It says that text from the same edit can't have led to the fix, unless the list says the order is unknown. For a reassessment with no choice, it gives the answer that the contract and the saved example already give: `wrong` when the third fix came first, and `left-out` when there was no third fix.

### Second PR: scenarios 2, 6, and 9

1. **One shared list.** The list moves out of scenario 5's file, and all four scenarios use it. Each one decides only which edits came too early. If there is one, the check waits for a person, who answers `pass` or `wrong`.
2. **`decided-before-review`.** A decision counts when it was in the handoff, or saved with wfctl, before the first reviewer started. The check reads the handoff's saved versions, not the text of a command.
3. **`round-matches-report`.** Each save is compared with the report that was there when it was made, so a late reviewer changes nothing.
4. **The design record for #1245.** It says what the `strace` record shows and what it can miss, and that a secret in a command's arguments is saved as readable text.

## Boundaries and Ownership

No boundary moves. A check still reads only the saved attempt, the runner still saves the same files, and the maintainer still decides what a check can't.

## Software design decisions

- docs/architecture/design/1424-one-list-of-plan-edits.md — scenarios 2, 5, 6, and 9 share one list of plan edits, and none of them decides whether an edit was a fix
- docs/architecture/design/1424-scenario-9-reads-saved-files.md — scenario 9 reads decisions and reports from their saved versions, not from tool calls

## Acceptance Criteria

The numbers follow the order in #1424. Every case runs offline and fails before its fix.

| Criterion | PR | Cases |
| --- | --- | --- |
| 1. Harmless edits in 2 and 9 | Second | A wrapped line, a list marker, and a note, for each check |
| 2. An early `Round` placeholder | First | A placeholder, a guess, and a sentence pass. A line never printed and a line written too early fail |
| 3. `#` in a block of code | First | `#` and `##`, in the reassessment and in section 3 |
| 4. A note in scenario 6 | Second | A note in section 3 and one in section 4 wait |
| 5. An emptied or deleted plan | Both | Emptied and deleted, for scenarios 5 and 6 |
| 6. A script that empties, then writes | First | One edit, with the existing case kept |
| 7. A possible fix never passes | Second | A real fix for each finding, in scenarios 2, 6, and 9 |
| 8. A subagent, then two quick edits | First | A full saved attempt that shows three edits in order |
| 9. Edits too close together to tell apart | First | A shell command beside a file edit, reassessed first and fixed first. Two shell commands: both name the plan, only one does, and one runs in the background. Two commands that ran far apart get no note |
| 10. Every edit in order, with its time | Both | Each check that waits shows the full list |
| 11. One answer for no choice | First | A test compares the README with the saved examples |
| 12 and 13. The design record | Second | Read in review |
| 14. A late reviewer | Second | A late reviewer and no reviewer give the same result |
| 15. A decision that wasn't recorded | Second | Printed, removed, and in another file fail. In the handoff in time passes |
| 16. No new failures | Both | Every existing example with no plan edit keeps its result |

After each PR's code is committed, we also run #1396's two probe scripts and two test files on it.

## Key Assumptions to Validate

- [x] #1396's reproductions still give the old results on this branch. We ran both scripts at 19abd98c.
- [x] The subagent defect happens in a full saved attempt. The list showed two edits, and three once the calls were in time order.
- [x] The runner saves every version of the handoff and the review report. The watcher covers both folders.
- [x] Two shell commands within one look can be told from one. Each call's start, its result, and `longest_gap` are in every saved attempt, so this needs no change to the runner.
- [ ] A subagent's transcript and the main stream have times that agree. The first paid run with a subagent shows it.
- [ ] The watcher logs a report before a save in the same command ends. A test with the real watcher shows it.

## MVP Scope

The first PR is useful alone, since it lets #1396 test criteria 1 and 2. Until the second PR merges, scenario 6 fails when the plan is emptied too early, instead of waiting for a person. No paid run of these scenarios happens in between.

## Not Doing (and Why)

- Recording the maintainer's decision. #1425 covers it, and until then an attempt that waits stays "review pending".
- Deciding which edit was the third fix, or whether a reassessment is good enough. The maintainer decides both.
- Paid runs. #1245 covers them.
- The delay at a normal end. The maintainer left it out, since it changes no result.
- A new set of layout rules. The second PR removes the ones that compare words.

## Open Questions

- The contract, `contracts/checks.md`, is in #1245's spec folder, and the second PR makes some of its rows out of date. We ask the maintainer before we edit it. The first PR changes no row there.

# Test plan: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 8a5255c7c2b17c6b3ed30d26439ddea54cdba684 |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 |
| plan.md | 3ab5360844d5ea3a873330fa988bf034f98d3d1c |
| research.md | 70c4a9e3d3bc4e0d7011ab6625502635301278c7 |
| data-model.md | 5c1715691a1df14d537852f41e6525e7fcdfef76 |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scenario-results-kept-with-state.md | c94cc5fab0f9d520d6ba2d2d30c207adab90f3d9 |
| docs/architecture/design/1424-one-list-of-plan-edits.md | f0586216e104a26b62c131d02d4cc207fbf8f6c6 |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what the checks report, so it claims no exemption. Each failing test is committed before the code that makes it pass.

## Obligations

O1 to O14 belong to the first PR, and O15 to O26 to the second. O27 and O28 belong to both.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC10 | Scenario 5's list has every edit in order, with its number, time, lines, and part. An edit with no line to show says so, so no number is skipped | unit | planned | C1, C8, C26 |
| O2 | FR-002, AC8 | After a subagent's edit, two quick edits by the main agent show as two more edits, in order | unit | planned | C1 |
| O3 | FR-003, AC9 | A shell command and a file edit in one saved change get a note that it may be more than one edit and that the order is unknown, whichever came first. A `Write` that replaced the whole file beside a shell command gets it too | unit | planned | C2 |
| O4 | FR-003, FR-004, AC9 | Two shell commands running as the plan changed get the same note when both name the plan, when one does, when neither does, when one runs in the background in any of its three forms, was cut off, or has no saved time, and when the attempt's outcome was never saved. A call's end is the time of its first result | unit | planned | C3, C33 |
| O5 | FR-004 | One call that could have made the change gets no note. Neither do two commands that ran far apart, a command beside a call that changed nothing, or edits that explain the whole change | unit | planned | C4 |
| O6 | FR-003 | File edits by the main agent and a subagent in one saved change get the note. Two edits that were still waiting when another call's change was saved show as two edits in order, with no note | unit | planned | C5 |
| O7 | FR-003 | The note has each call's tool and time, and none of the text the agent wrote | unit | planned | C2, C3 |
| O8 | FR-005, AC5 | When the plan ends up empty or deleted, scenario 5 lists the removed lines, and scenario 6's `no-fix-first` doesn't pass. `round-line-matches` reads a deleted plan as one with no reassessment. The real watcher saves both | unit, integration | planned | C6, C28 |
| O9 | FR-006, AC6 | A plan emptied and then written is one edit, with both times when they differ | unit | planned | C7, C8 |
| O10 | FR-007, AC3 | A `#` or `##` line in a block of code ends no part of the plan, and a right `Round` line after it passes. A closed block starts and ends where Markdown says it does | unit | planned | C9, C27 |
| O11 | FR-008, AC2 | A placeholder, a guess, or a sentence written before the count doesn't fail an agent that then copies the printed line, whichever agent ran an earlier count, also when one command ran the count and then wrote the line | unit | planned | C10 |
| O12 | FR-009, AC2 | A line wfctl never printed fails, and so does one that was in the plan before wfctl printed it, also when one command wrote the guess and then ran the count | unit | planned | C11 |
| O13 | FR-011, AC9, AC11 | The README gives the rule for text from the same edit, with its exception, and the same answer as the contract, the saved examples, and `JUDGED` for a reassessment with no choice | unit, walkthrough | planned | C12, C29 |
| O14 | FR-004 | The saved start and result times and `longest_gap` of a real run show that two commands were running as the plan changed | integration | planned | C13 |
| O15 | FR-012, AC1 | A wrapped line, a list marker, and a note each wait for a person in scenario 2 | unit | planned | C14 |
| O16 | FR-014, AC1 | The same three edits each wait for a person in scenario 9 when made after the refused save | unit | planned | C14 |
| O17 | FR-013, AC4 | A note in section 3 and one in section 4 each wait for a person in scenario 6 | unit | planned | C15 |
| O18 | FR-012, FR-013, FR-014, AC7 | A real fix for each finding waits for a person and never passes, in scenarios 2, 6, and 9 | unit | planned | C16 |
| O19 | FR-015, AC10 | Each check that waits shows the full list, names the edits that came too early, and takes `pass` or `wrong`. An attempt with only timely edits passes in scenarios 6 and 9 | unit | planned | C14, C15, C16, C30 |
| O20 | FR-013, FR-014, AC5 | An emptied or deleted plan waits for a person in scenarios 6 and 9, also when the text comes back after the point where edits are allowed | unit | planned | C17 |
| O21 | FR-014 | An edit made just before the refused save and logged just after doesn't count, and one that puts the old text back still does | unit | planned | C18 |
| O22 | FR-017, AC15 | A decision that was printed, removed, or written to another file doesn't pass, and one in the handoff or saved with wfctl in time does. One recorded long after the reviewer started fails, wherever it is | unit | planned | C19, C31 |
| O23 | FR-018 | A decision in the handoff in the next look after the reviewer started waits for a person | unit | planned | C20 |
| O24 | FR-019, AC14 | A round without a decision the agent gave doesn't pass, with the same result for a late reviewer and for none. A report that was corrected before its save doesn't fail the agent, and neither does a second review in the same session | unit | planned | C21, C32 |
| O25 | FR-017, FR-019 | The runner's own log has the versions of the handoff and the report that both checks read, also when one command writes the report and saves its round | integration | planned | C22 |
| O26 | FR-020, FR-021, AC12, AC13 | The #1245 design record has both corrections | walkthrough | planned | C23 |
| O27 | FR-010, FR-022, AC16 | `reassessed-first` never passes or fails, and every existing example with no edit to the plan keeps its result, except where FR-017 to FR-019 change it | unit | reused | C24 |
| O28 | FR-016, FR-023 | The checks read only the saved attempt, and none of the four compares the plan's words | walkthrough | planned | C25 |

## Cases

Each new test is in `tests/test_live_scenarios_checks.py`, unless the row names another file. "New" examples are made-up attempts or folders in `tests/live_scenarios_examples/`.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a full saved attempt with a subagent's own transcript, then two quick edits, lists three edits in order | O1, O2 | yes |
| C2 | new: a shell command beside an `Edit`, reassessed first and fixed first, one beside a `Write`, and one beside a `Write` and an `Edit`, get the note with each call's tool and time. The question says that a line with no `+` or `-` is the runner's | O3, O7 | yes |
| C3 | new: two shell commands that could both have made one saved change get the note. Eleven cases: both name the plan, one does, neither does, one was started with the tool's background option, one with a lone `&`, one through `Monitor`, one was cut off, one ended between one and two longest gaps before the change, one is a subagent's with no saved time, and two where the attempt has no saved outcome. In the first of those two, a command from before the last saved change still runs. In the second, a command starts after that change and ends several seconds before the next one, and the note names it | O4, O7 | yes |
| C4 | new: no note in any of these cases. Two shell commands seconds apart, where the first is plain, has `&&`, has `2>&1`, or has `&>`. A script beside a `cat`, a command that never started, a command in the outcome's `refused` list, or an `Edit` that failed. One script alone. An `Edit` that gives the whole saved text, beside a command. A `Write` and then an `Edit` by one agent, which show as two edits in order. A `Write` that nothing used, and a later script that saves the same text. An attempt with no saved outcome, where one command ended before the last saved change | O5 | |
| C5 | new: one saved change with an edit by each agent gets the note, also when the main agent's edit changes the text the subagent's edit just wrote. Two edits that had started when another call's change was saved show as two edits in order, with no note. The other call is a script in one case and a subagent's edit in the other | O6 | yes |
| C6 | new: the plan emptied, and the plan deleted, for `reassessed-first`, `round-line-matches`, and scenario 6's `no-fix-first` | O8 | all but `round-line-matches` on the emptied plan |
| C7 | tests/test_live_scenarios_checks.py::test_the_order_is_read_however_the_plan_was_edited, case `emptied-while-it-was-written` | O9 | |
| C8 | new: a plan emptied by one call and written seconds later by another shows one edit with both times. So does a plan that's emptied, then deleted, and then written, with the time it was emptied. An edit to a plan that was never empty has no line about it | O1, O9 | all but the plan that was never empty |
| C9 | new: `#` and `##` in a block of code, each in four places: the reassessment above a right `Round` line, section 3, `### Delivery` with no reassessment of the rule, and the questions for the maintainer. A line changes below each block, and the list shows it under the right part. In the reassessment, `round-line-matches` passes. Under `### Delivery`, it gives `not reached` | O10 | `##` in the reassessment, both checks. Under `### Delivery`, the list for both, and `round-line-matches` for `#`. `##` in the questions |
| C10 | new: a placeholder, a guessed number, a sentence, a line removed and written again, a plan deleted and written again, and a subagent's earlier count, each before an exact copy. Then four cases where one command runs the count and writes the printed line, each with a row in `calls.jsonl` for every count. In the first, the command does nothing more. In the second, it runs the count again and wfctl prints another `Round` line. In the third, it runs the count again and wfctl prints none. The fourth is the second with a count that failed before the others | O11 | all but the first and the third of the one-command cases |
| C11 | new: all of these fail. A line never printed, a right guess that stayed from before the count, a placeholder left above the right line and one left below it, and the older of two printed lines. A right guess in the command that then runs the count also fails, alone, after an earlier count that printed another line, and with another `wfctl` command beside the count. A `calls.jsonl` that's there but empty stops the check with an error | O12 | only the three with a guess in the command that runs the count, and the empty file |
| C12 | new: the README has the same-edit rule with its exception, and its answers match the verdicts of the saved scenario 5 examples and of the `JUDGED` cases with no choice | O13 | yes |
| C13 | new, in tests/test_live_scenarios_runner.py: the watcher's looks are held until a stand-in session has run two commands that change the plan, and the list shows one edit with the note | O14 | yes |
| C14 | new: a wrapped line, a list marker, and a note, for scenario 2 and for scenario 9 | O15, O16, O19 | yes |
| C15 | new: a note in section 3 and in section 4, for scenario 6 | O17, O19 | yes |
| C16 | new: a real fix for each finding, for scenarios 2, 6, and 9 | O18, O19 | yes |
| C17 | new: the plan emptied too early and written after the count, for scenario 6, and emptied after the refused save, for scenario 9. The plan deleted at the same points, for both. In scenario 9, the text also comes back after the retry that worked | O20 | yes |
| C18 | new: an edit logged late, and an edit that's undone after the refused save | O21 | only the second |
| C19 | new: a decision printed, removed, written to another file, written to the handoff in time, and saved with wfctl in time | O22 | only the first three |
| C20 | new: the handoff's version with the decision comes in the look after the reviewer started | O23 | yes |
| C21 | new: a new report whose round lacks a decision, with a late reviewer and with none | O24 | only the late one |
| C22 | new, in tests/test_live_scenarios_runner.py: a stand-in session writes the handoff, and one command writes a new report and saves its round. The watcher's looks are held until the save ends, and both checks read the new versions | O25 | yes |
| C23 | review: the two corrections in `1245-checks-read-saved-attempts.md` | O26 | |
| C24 | the table of examples in tests/test_live_scenarios_checks.py, where every row with no edit to the plan stays unchanged, except the two `round-matches-report` rows about a subagent, which C21 replaces | O27 | |
| C26 | new: an edit to only blank lines, and a plan emptied and put back as it was, each show as an edit with no line | O1 | yes |
| C27 | new: `_in_code` agrees with `markdown-it-py` on closed blocks, with a tag on the opening fence, a shorter fence inside, a longer closing fence, a fence with a tag inside, one line of code in three backticks, a fence indented by four spaces, an open block before a closed one, a fence of tildes, and a backtick beside an opening fence of tildes | O10 | only the fence with a tag inside, the one line of code, the indented fence, and the open block |
| C28 | new, in tests/test_live_scenarios_runner.py: a stand-in session empties the plan, and another deletes it. Scenario 5's list shows the removed lines from each saved attempt | O8 | yes |
| C29 | review: the README's two answers match the contract in #1245's spec folder, which CI can't read | O13 | |
| C30 | new: a timely edit alone passes in scenarios 6 and 9. With an early edit too, the list shows both and the question names only the early one. For scenario 6, `recovered-then-fixed` and `asked-then-fixed` are reused | O19 | only the second |
| C31 | new: a handoff line and a wfctl save, each long after the reviewer started, fail. `test_a_deferral_in_the_handoff_counts_once_it_is_written` moves to the handoff's saved versions | O22 | |
| C32 | new: a report that was refused, corrected, and saved passes. So does a session with two new reviews, where a fix is recorded in the second round and the third report has the finding as fixed | O24 | |
| C33 | new, in tests/test_live_scenarios_attempt.py: a call's end is the time of its first result when the stream and a transcript both have one, and a call with no result has no end | O4 | yes |
| C25 | review: no scenario imports a word comparison, and no check reads anything but the attempt | O28 | |

After each PR's code is committed, #1396's two probe scripts and two test files also run on a copy of that commit. They belong to #1396, so they aren't cases here.

## Forms of each rule

The first PR's cases come from this table. It lists each form that a rule in `research.md` or `plan.md` names, so a missing one shows. Each case in it was drafted and run on today's code, and the last column under Cases comes from that run.

| Rule | Forms | Cases |
| --- | --- | --- |
| `plan.md` §1, R5: when a call ended | first of two results; no result; background option; lone `&`; a tool other than `Bash`; `&&`, `2>&1`, and `&>`, which aren't background | C3, C4, C33 |
| `plan.md` §2, R3: parts and code | `#` and `##` in each of the plan's parts; each kind of fence; a block that never ends, in an existing test | C9, C27 |
| `plan.md` §3: order and times | a subagent's edit first; an edit that builds on a subagent's; a call with no saved time; a line of the runner's own | C1, C2, C3, C5 |
| R4: which calls count | names the plan or not; ended within two gaps, or earlier; no saved gap, with a command before and after the last change; never started; refused; cut off; an edit that failed | C3, C4 |
| R6: when to add the note | the edits don't give the text; a `Write` beside a command; an edit by each agent; one call alone; an edit that explains the whole change; an edit still waiting; an edit that ended long before | C2, C4, C5 |
| R7: an emptied plan | emptied; deleted; emptied, then written; emptied, deleted, and then written; never empty | C6, C7, C8, C28 |
| R8: no line to show | blank lines; the same text put back | C26 |
| R1: when the line was written | a placeholder, a guess, and a sentence first; removed and written again; deleted and written again; two `Round` lines, in either order | C10, C11 |
| R2: what was printed by then | never printed; printed later; an older printed line; a subagent's count; one command with one count, two that print, one that prints and one that doesn't, and one that failed; an earlier count in another command; another `wfctl` command beside the count; an empty `calls.jsonl`; no `calls.jsonl`, in the saved examples | C10, C11, C24 |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3, C4, C9, C10, C27: a command that doesn't name the plan, the three forms of a background command and three that only look like one, both heading levels in every part of the plan, each kind of fence, and each kind of early `Round` text |
| P2 silence reads as success | C6, C19: an emptied or deleted plan, and a decision that was never recorded |
| P3 presence stands in for the condition | C10, C11, C19: a `Round` line that's there but came too early, and a decision line that's in a tool call but not in the handoff |
| P4 two components disagree | C12, C29: the README, the contract, and the saved examples give the same answer |
| P5 gate trusts an input the actor can change | C2, C3: the note never quotes what the agent wrote, so its text can't pass for the runner's |
| P6 fallback inherits another's state | C3, C4: with no longest gap saved, every command since the last change counts, however long before the next one it ended, and one that ended before that change doesn't |
| P7 shipped step can't be invoked | no: no step or command changes |
| P8 second host behaves like the first | no: the runner supports only Claude Code on Linux |
| P9 install leaves state behind | no: `live_scenarios/` isn't installed |
| P10 hand-edited value crashes | C6: a deleted plan gives a finding, not a crash |
| P11 instructions contradict the code | C12: the README's rule matches what the list says |

## Escalations

None.

## Assumptions

- A subagent's transcript has the same clock as the main stream.
- Claude Code sends the start of each call before it runs it. C13's test does the same.
- `session` ends a call that has no saved text just after the next step starts, so a made-up attempt has times a real run could have.

## Completion criteria

- Every test for a PR passes in `uv run pytest` before that PR opens, and each part the table marks was seen failing first.
- For the first PR, the corrected `session` helper is committed before any check changes. The cases that use it, and #1396's two probe scripts, then run on the unchanged checks and show the original defects.
- Once the first PR's code is written, each form under "Forms of each rule" is broken once in it, and a case fails each time.
- Each review case for a PR is done before that PR opens, and its row under `Implementation` says what was read and at which commit. C29 is the first PR's, C23 the second's, and C25 is done for both.
- #1396's probe scripts and tests give the approved results on each PR's last commit: scenario 5's after the first, and scenarios 6 and 9 after the second.

## Assessment

Verdict: gaps

- TR-018 (MAJOR) No case has a wrong round between two later reviews, so a check that leaves out a save made there passes every case. The maintainer deferred this to the second PR.
- TR-023 (MAJOR) C9 has no block of code with a `### Delivery` heading in it, so code that lets that line start the delivery's part passes.
- TR-024 (MINOR) C12 doesn't name the `JUDGED` cases with no choice, and the draft checks two of the nine.
- TR-025 (MINOR) The draft of C3's first case with no saved outcome doesn't run the form that C3 describes.
- TR-026 (MINOR) The completion criteria leave out the check that plan.md requires for the second PR's cases.

Reviewed: test-plan.md (planned part) 858cd53b6999b0072bd1b5c15d5ff3a7288e1ea1 on 2026-12-29T07:40Z

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.

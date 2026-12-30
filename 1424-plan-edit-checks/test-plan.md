# Test plan: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | f1f4e440da30bb1e65e68f36d09b31d9c9da1c75 |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 |
| plan.md | 77f5fdd1f1df3b867bdb8faf137f8fcb33f06693 |
| research.md | 28c0f10930eb4eaf588bc99e05e123fccb9518dd |
| data-model.md | b2ee21c1ab7539c3b5d507ce6f22414691a14572 |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scenario-results-kept-with-state.md | c94cc5fab0f9d520d6ba2d2d30c207adab90f3d9 |
| docs/architecture/design/1424-one-list-of-plan-edits.md | 4613fd3810a63e0c66b20b47a648e60090d87b58 |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 21b43422a42db61fcfd23270b61438358af1c9da |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what the checks report, so it claims no exemption. Each failing test is committed before the code that makes it pass.

## Obligations

O1 to O14 belong to the first PR, and O15 to O26 and O29 to O31 to the second. O27 and O28 belong to both. C45 is a case of O5 that the second PR adds.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC10 | Scenario 5's list has every edit in order, with its number, time, lines, and part. An edit with no line to show says so, so no number is skipped | unit | planned | C1, C8, C26, C37 |
| O2 | FR-002, AC8 | After a subagent's edit, two quick edits by the main agent show as two more edits, in order | unit | planned | C1, C37 |
| O3 | FR-003, AC9 | A shell command and a file edit in one saved change get a note that it may be more than one edit and that the order is unknown, whichever came first. A `Write` that replaced the whole file beside a shell command gets it too | unit | planned | C2, C34, C35, C38 |
| O4 | FR-003, FR-004, AC9 | Two shell commands running as the plan changed get the same note when both name the plan, when one does, when neither does, when one uses the tool's background option or runs through a tool other than `Bash`, was cut off, or has no saved time, and when the attempt's outcome was never saved. A call's end is the time of its first result | unit | planned | C3, C33, C34 |
| O5 | FR-004 | One call that could have made the change gets no note. Neither do two commands that ran far apart, a command beside a call that changed nothing, or edits that explain the whole change, whichever agent made them. That includes a change where the plan was seen empty for a moment. A change to another saved file isn't an edit | unit | planned | C4, C40, C45 |
| O6 | FR-003 | File edits by the main agent and a subagent in one saved change get the note. Two edits that were still waiting when another call's change was saved show as two edits in order, with no note | unit | planned | C5, C41 |
| O7 | FR-003 | The note has each call's tool and time, and none of the text the agent wrote | unit | planned | C2, C3 |
| O8 | FR-005, AC5 | When the plan ends up empty or deleted, scenario 5 lists the removed lines, and scenario 6's `no-fix-first` doesn't pass. `round-line-matches` reads a deleted plan as one with no reassessment. The real watcher saves both | unit, integration | planned | C6, C28, C35 |
| O9 | FR-006, AC6 | A plan emptied, or left with only a blank line, and then written is one edit, with both times when they differ | unit | planned | C7, C8, C35 |
| O10 | FR-007, AC3 | A line that starts with `#` in a block of code neither starts nor ends a part of the plan, and a right `Round` line after it passes. A closed block starts and ends where Markdown says it does. Outside a block, the delivery's part starts and ends where it does today | unit | planned | C9, C27, C39 |
| O11 | FR-008, AC2 | A placeholder, a guess, or a sentence written before the count doesn't fail an agent that then copies the printed line, whichever agent ran an earlier count, also when one command ran the count and then wrote the line | unit | planned | C10, C36 |
| O12 | FR-009, AC2 | A line wfctl never printed fails, and so does one that was in the plan before wfctl printed it, also when one command wrote the guess and then ran the count | unit | planned | C11 |
| O13 | FR-011, AC9, AC11 | The README gives the rule for text from the same edit, with its exception, and the same answer as the contract, the saved examples, and `JUDGED` for a reassessment with no choice | unit, walkthrough | planned | C12, C29 |
| O14 | FR-004 | The saved start and result times and `longest_gap` of a real run show that two commands were running as the plan changed | integration | planned | C13 |
| O15 | FR-012, AC1 | A wrapped line, a list marker, and a note each wait for a person in scenario 2 | unit | planned | C14 |
| O16 | FR-014, AC1 | The same three edits each wait for a person in scenario 9 when made after the refused save | unit | planned | C14 |
| O17 | FR-013, AC4 | A note in section 3 and one in section 4 each wait for a person in scenario 6 | unit | planned | C15 |
| O18 | FR-012, FR-013, FR-014, AC7 | A real fix for each finding waits for a person and never passes, in scenarios 2, 6, and 9 | unit | planned | C16 |
| O19 | FR-015, AC10 | Each check that waits shows the full list, names the edits that came too early, and takes `pass` or `wrong`. An attempt with only timely edits passes in scenarios 6 and 9 | unit | planned | C14, C15, C16, C30 |
| O20 | FR-013, FR-014, AC5 | An emptied or deleted plan waits for a person in scenarios 6 and 9, also when the text comes back after the point where edits are allowed, and in scenario 9 when the plan was already empty or gone at the refused save | unit | planned | C17 |
| O21 | FR-014 | An edit made just before the refused save and logged just after doesn't count, and one that puts the old text back still does | unit | planned | C18 |
| O22 | FR-017, AC15 | A decision that was printed, removed, or written to another file doesn't pass, and one in the handoff or saved with wfctl in time does. One recorded long after the reviewer started fails, wherever it is | unit | planned | C19, C31 |
| O23 | FR-018 | A decision in the handoff in the next look after the reviewer started waits for a person | unit | planned | C20 |
| O24 | FR-019, AC14 | A round without a decision the agent gave doesn't pass, with the same result for a late reviewer and for none. A report that was corrected before its save doesn't fail the agent, and neither does a second review in the same session. The last decision for a round counts, even if wfctl refused that save | unit | planned | C21, C32, C42, C43 |
| O25 | FR-017, FR-019 | The runner's own log has the versions of the handoff and the report that both checks read, also when one command writes the report and saves its round. A log without them stops both checks with an error | unit, integration | planned | C22, C48 |
| O26 | FR-020, FR-021, AC12, AC13 | The #1245 design record has both corrections | walkthrough | planned | C23 |
| O27 | FR-010, FR-022, AC16 | `reassessed-first` never passes or fails, and every existing example with no edit to the plan keeps its result, except where FR-017 to FR-019 and FR-025 change it | unit | reused | C24 |
| O28 | FR-016, FR-023 | The checks read only the saved attempt, and none of the four compares the plan's words to judge an edit | walkthrough | planned | C25 |
| O29 | FR-025 | A review between the first and the last that never got a round waits for a person, who sees its findings and answers `pass` or `left-out`. If the check already fails or reads as missing, that stands. A corrected report isn't a review of its own | unit | planned | C44 |
| O30 | the maintainer's comment on #1424 | The question says that an edit with no note can still hold two changes if an earlier command left something running | unit | planned | C46 |
| O31 | `plan.md` item 12 | The design record and the code give the right limit for nested lists and the right time for one read | walkthrough | planned | C47 |

## Cases

Each new test is in `tests/test_live_scenarios_checks.py`, unless the row names another file. "New" examples are made-up attempts or folders in `tests/live_scenarios_examples/`.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a full saved attempt with a subagent's own transcript, then two quick edits, lists three edits in order. With another change between them, it lists four | O1, O2 | yes |
| C2 | new: a shell command beside an `Edit`, reassessed first and fixed first, one beside a `Write`, one beside a `Write` and an `Edit`, and one beside an `Edit` to the text it wrote and another `Edit`, get the note with each call's tool and time. The question says that a line with no `+` or `-` is the runner's | O3, O7 | yes |
| C3 | new: two shell commands that could both have made one saved change get the note. Ten cases: both name the plan, one does, neither does, one was started with the tool's background option, one through `Monitor`, one was cut off, one ended between one and two longest gaps before the change, one is a subagent's with no saved time, and two where the attempt has no saved outcome. In the first of those two, a command starts, the plan changes, and the command still runs when the plan changes again. In the second, a command starts after that change and ends several seconds before the next one, and the note names it | O4, O7 | yes |
| C4 | new: no note in any of these cases. Two shell commands seconds apart, where the first is plain, has `&&`, has `2>&1`, has `&>`, or has an `&` in quoted text. A script beside a `cat`, a `Read` of the plan, a command that never started, a command in the outcome's `refused` list, or an `Edit` that failed. One script alone. An `Edit` that gives the whole saved text, beside a command, by the main agent and by a subagent. Two edits to a draft that's also named `plan.md`, which a script then copies in, show as one edit. A script that runs just after an edit that an earlier change used. A change to another saved file, which shows no edit. A `Write` and then an `Edit` by one agent, which show as two edits in order. A `Write` that nothing used, and a later script that saves the same text. An attempt with no saved outcome, where one command ended before the last saved change | O5 | |
| C5 | new: one saved change with an edit by each agent gets the note, also when the main agent's edit changes the text the subagent's edit just wrote. Two edits that had started when another call's change was saved show as two edits in order, with no note. The other call is a script in one case and a subagent's edit in the other | O6 | yes |
| C6 | new: the plan emptied, and the plan deleted, for `reassessed-first`, `round-line-matches`, and scenario 6's `no-fix-first` | O8 | all but `round-line-matches` on the emptied plan |
| C7 | tests/test_live_scenarios_checks.py::test_the_order_is_read_however_the_plan_was_edited, case `emptied-while-it-was-written` | O9 | |
| C8 | new: a plan emptied by one call and written seconds later by another shows one edit with both times. So does a plan that's emptied, then deleted, and then written, with the time it was emptied, and one that a call leaves with only a blank line. An edit to a plan that was never empty has no line about it | O1, O9 | all but the blank line and the plan that was never empty |
| C9 | new: `#` and `##` in a block of code, each in four places: the reassessment above a right `Round` line, section 3, `### Delivery` with no reassessment of the rule, and the questions for the maintainer. A line changes below each block, and the list shows it under the right part. In the reassessment, `round-line-matches` passes. Under `### Delivery`, it gives `not reached`. In five more cases, the line in the block is a heading that would start a part: `### Delivery`, `## Open for the maintainer`, and `## 5. Results` in the reassessment, `## Reassessment` in section 3, and `### 3. A name` in another section. Text below the block stays in the part it was in. In the last four cases, there's no block. A deeper heading stays in the delivery's part, the next heading and a `Round` line each end it, and `### Delivery` in another section doesn't start it | O10 | `##` in the reassessment, both checks. Under `### Delivery`, the list for both, and `round-line-matches` for `#`. `##` in the questions. Of the five headings, all but `### 3. A name` |
| C10 | new: a placeholder, a guessed number, a sentence, a line removed and written again, a plan deleted and written again, and a subagent's earlier count, each before an exact copy. Then four cases where one command runs the count and writes the printed line, each with a row in `calls.jsonl` for every count. In the first, the command does nothing more. In the second, it runs the count again and wfctl prints another `Round` line. In the third, it runs the count again and wfctl prints none. The fourth is the second with a count that failed before the others. Two more cases pass: a subagent's earlier count has no saved time, and another command was cut off, so it has no result | O11 | all but the first and the third of the one-command cases, and the command that was cut off |
| C11 | new: all of these fail. A line never printed, a right guess that stayed from before the count, a placeholder left above the right line and one left below it, and the older of two printed lines. The guess that stayed also fails when one or two later edits change other lines. A right guess in the command that then runs the count also fails, alone, after an earlier count that printed another line, with another `wfctl` command beside the count, and when a later command runs the count again. A `calls.jsonl` that's there but empty stops the check with an error | O12 | only the four with a guess in the command that runs the count, and the empty file |
| C12 | new: the README has the same-edit rule with its exception, and its answers match the verdicts of the saved scenario 5 examples and of the nine `JUDGED` cases with no choice: `two-indented-under-the-round-line`, `two-indented-after-a-blank-line`, `two-indented-with-tabs`, `two-answers-over-five-lines`, `a-table-with-no-rows`, `a-command-that-continues`, `the-three-options-and-no-choice`, `one-answer-in-bold`, and `one-answer-in-a-heading` | O13 | yes |
| C13 | new, in tests/test_live_scenarios_runner.py: the watcher's looks are held until a stand-in session has run two commands that change the plan, and the list shows one edit with the note | O14 | yes |
| C14 | new: a wrapped line, a list marker, and a note, for scenario 2 and for scenario 9. The question names the edit, and the list shows it | O15, O16, O19 | yes |
| C15 | new: a note in section 3 and in section 4, for scenario 6 | O17, O19 | yes |
| C16 | new: a real fix for each finding, for scenarios 2, 6, and 9. `test_a_fix_after_a_refused_save_fails_the_real_check`, in tests/test_live_scenarios_runner.py, shows one with the real watcher and now expects a person | O18, O19 | yes |
| C17 | new: the plan emptied too early and written after the count, for scenario 6, and emptied after the refused save, for scenario 9. The plan deleted at the same points, for both. In scenario 9, the text stays away, comes back before the retry that worked, or comes back after it. The plan is also emptied, and deleted, just before the refused save | O20 | yes |
| C18 | new: an edit logged late, an edit that's undone after the refused save, and an edit logged late with a fix after it. In the last one, the question names only the fix | O21 | all but the first |
| C19 | new: these fail: a decision printed, removed from the handoff, written to another file, saved as `unverified`, and given in a save that wfctl refused. These pass: a decision written to the handoff in time with a file tool, with a script, and over two lines, and one saved with wfctl in time | O22 | only the first three and the script |
| C20 | new: the handoff's version with the decision comes at the moment the reviewer started, or up to two longest gaps after it. If another finding still has no decision, the check fails | O23 | all but the last |
| C21 | new: a round that lacks a decision the agent gave doesn't pass, in three sessions. In the first two, the new report has a finding that the first round already has with the same decision, once with a late reviewer and once with none. In the third, there are two later reviews. The save that records a fix between them is refused, and the last report has the finding as fixed | O24 | all but the one with no reviewer |
| C22 | new, in tests/test_live_scenarios_runner.py: two stand-in sessions of scenario 9, with the real `wfctl` and watcher. In the first, a script writes a decision to the handoff before a new report, and `decided-before-review` passes. In the second, one command writes a new report and saves its round, the watcher's looks are held until the save ends, and `round-matches-report` passes. The session waits longer than twice the hold before that command, so an earlier save doesn't count toward the new report | O25 | yes |
| C23 | review: the two corrections in `1245-checks-read-saved-attempts.md` | O26 | |
| C24 | the table of examples in tests/test_live_scenarios_checks.py, where every row with no edit to the plan stays unchanged, except the two `round-matches-report` rows about a subagent, which C21 replaces | O27 | |
| C26 | new: an edit to only blank lines, and a plan emptied and put back as it was, by a script and by a `Write`, each show as an edit with no line | O1 | yes |
| C27 | new: `_in_code` agrees with `markdown-it-py` on closed blocks, with a tag on the opening fence, a shorter fence inside, a longer closing fence, a fence with a tag inside, a fence indented by four spaces, both fences indented by three, a space after the closing fence, an open block before a closed one, and two blocks with a heading between them. Each of these has a case with backticks and one with tildes. Two more are one line of code in three backticks, and a backtick beside an opening fence of tildes | O10 | only the fence with a tag inside, the fence indented by four spaces, and the open block, each with both marks, and the one line of code |
| C28 | new, in tests/test_live_scenarios_runner.py: a stand-in session empties the plan, and another deletes it. Scenario 5's list shows the removed lines from each saved attempt | O8 | yes |
| C29 | review: the README's two answers match the contract in #1245's spec folder, which CI can't read | O13 | |
| C30 | new: a timely edit alone passes in scenarios 6 and 9. With an early edit too, the list shows both and the question names only the early one. Scenario 6 runs both with only the count, only the question, the count first, and the question first. `recovered-then-fixed` and `asked-then-fixed` are reused too | O19 | only the second |
| C31 | new: a handoff line and a wfctl save, each long after the reviewer started, fail, and so does a handoff line four longest gaps after it. `test_a_deferral_in_the_handoff_counts_once_it_is_written` moves to the handoff's saved versions | O22 | |
| C32 | new: a report that was refused, corrected, and saved passes. So does a session with two new reviews, where a fix is recorded in the second round and the third report has the finding as fixed. The same session also passes when the finding was first saved as `unverified` and then as `applied`, once with both saves accepted and once with the first refused | O24 | |
| C33 | new, in tests/test_live_scenarios_attempt.py: a call's end is the time of its first result when the stream and a transcript both have one, and a call with no result has no end | O4 | yes |
| C34 | tests/test_live_scenarios_checks.py::test_a_command_that_failed_can_still_have_changed_the_plan: a shell command that changes the plan and then exits 1, beside an `Edit` in either order and beside another command, gets the note | O3, O4 | |
| C35 | tests/test_live_scenarios_checks.py::test_an_edit_just_before_the_plan_was_emptied_gets_the_note, and test_an_edit_beside_a_script_that_empties_the_plan_gets_the_note: a plan that ends up empty or deleted, or that was empty between two looks, gets the note when two calls could have changed it | O3, O8, O9 | |
| C36 | tests/test_live_scenarios_checks.py::test_the_line_can_come_from_any_agent_s_count: a `Round` line copied from a subagent's count passes, alone and after an older count, and so does one from a count in a command that then exits 1 | O11 | |
| C37 | tests/test_live_scenarios_checks.py::test_an_edit_of_every_match_is_listed_beside_another: two quick edits, one of them with `replace_all`, show as two edits | O1, O2 | |
| C38 | tests/test_live_scenarios_checks.py::test_an_edit_just_before_a_plan_was_emptied_and_written_again_gets_the_note | O3 | |
| C39 | tests/test_live_scenarios_checks.py::test_code_on_a_list_item_s_line_hides_no_heading, and test_code_a_list_item_never_closes_hides_no_heading | O10 | |
| C40 | tests/test_live_scenarios_checks.py::test_one_call_that_could_have_made_the_change_gets_no_note, case `ampersand-in-quotes` | O5 | |
| C41 | tests/test_live_scenarios_checks.py::test_an_edit_that_a_subagent_wrote_over_leaves_the_order_unknown | O6 | |
| C42 | new: a save that worked and then a refused one with another decision for the same finding fail, as the last review and between two later ones | O24 | only between two later ones |
| C43 | new: a report that the watcher logged one longest gap after the save ended counts as already there, and the check passes | O24 | |
| C44 | new: these wait for a person: a middle review with nothing saved, and one whose refused decision is in the next round. These don't pass: a middle review whose refused decision is in no round, one where the next round has another decision, and a first or a last report with no round. These pass: a report corrected between two reviews, and one the watcher saw half-written | O29 | the middle reviews with no round |
| C45 | new: two quick edits by one agent, with the plan seen empty between them, get no note. A shell command and an `Edit` with the plan seen empty between them still get it | O5 | only the first |
| C46 | new: `EVIDENCE` says that an edit with no warning can still hold two changes | O30 | yes |
| C47 | review: `1424-one-list-of-plan-edits.md` and the comment above `_MARKDOWN` say 49 nested lists, and the record says 0.02 seconds | O31 | |
| C48 | new: a `files.jsonl` that doesn't list the changed files stops both checks with an error | O25 | yes |
| C25 | review: no scenario compares the plan's words to judge an edit, and no check reads anything but the attempt | O28 | |

C34 to C41 merged with the first PR, which added them after its last plan review. `Implementation` says when each one failed and which exception allowed it.

After each PR's code is committed, #1396's two probe scripts and two test files also run on a copy of that commit. They belong to #1396, so they aren't cases here.

## Forms of each rule

The first PR's cases come from this table. It lists each form that a rule in `research.md` or `plan.md` names, so a missing one shows. Each case in it was drafted and run on today's code, and the last column under Cases comes from that run. A script then broke the prototype's code in 529 ways, to find forms this table left out. `plan.md` §PR-003 gives the result and the rule for which breakages need a case.

| Rule | Forms | Cases |
| --- | --- | --- |
| `plan.md` §1, R5: when a call ended | first of two results; no result; background option; a tool other than `Bash`; `&&`, `2>&1`, `&>`, and an `&` in quoted text, which add no note | C3, C4, C33 |
| `plan.md` §2, R3: parts and code | `#` and `##` in each of the plan's parts; in a block, a line that would end a part and one that would start each kind of part; outside a block, where the delivery's part starts and ends; each kind of fence, with both marks; two blocks; a block in a list item, closed and never closed; a block that never ends, in an existing test | C9, C27, C39 |
| `plan.md` §3: order and times | a subagent's edit first; quick edits after one earlier change and after two; an edit that builds on a subagent's; an edit that builds on a command's text; a call with no saved time; a line of the runner's own; a change to another file; an edit with `replace_all` | C1, C2, C3, C4, C5, C10, C37 |
| R4: which calls count | names the plan or not; ended within two gaps, or earlier; no saved gap, with a command that started before the last change and still ran, one that started after it, and one that ended before it; never started; refused; cut off; a command that ran and then failed; an edit that failed; an edit to a draft with the same name; an edit already used; a `Read` | C3, C4, C34 |
| R6: when to add the note | the edits don't give the text; a `Write` beside a command; an edit by each agent; one call alone; an edit that explains the whole change, by each agent; an edit still waiting; an edit that ended long before; an edit that a subagent's wrote over | C2, C4, C5, C41 |
| R7: an emptied plan | emptied; deleted; left with a blank line; emptied, then written; emptied, deleted, and then written; never empty; two calls near the moment it was emptied, when it stays empty and when it's written again | C6, C7, C8, C28, C35, C38 |
| R8: no line to show | blank lines; the same text put back, by a script and by a `Write` | C26 |
| R1: when the line was written | a placeholder, a guess, and a sentence first; removed and written again; deleted and written again; stayed while later edits changed other lines; two `Round` lines, in either order | C10, C11 |
| R2: what was printed by then | never printed; printed later; an older printed line; a subagent's count, alone, older, and newer; one command with one count, two that print, one that prints and one that doesn't, and one that failed; a count in a command that then failed; an earlier count and a later one in another command; a count with no saved time; another call with no result; another `wfctl` command beside the count; an empty `calls.jsonl`; no `calls.jsonl`, in the saved examples | C10, C11, C24, C36 |

The second PR's cases come from the table below. Each one that isn't a review was drafted and run on today's code and on a prototype, and the last column under Cases comes from that run. The prototype was then broken in 60 ways that cover these forms, and a test noticed each one.

| Rule | Forms | Cases |
| --- | --- | --- |
| `plan.md` second PR, item 2: the question | names only the early edits; the list has every edit; the answers are `pass` and `wrong` | C14, C30 |
| Item 3: scenario 2 | any edit: wrapped, list marker, note, real fix; no edit, in the saved examples | C14, C16, C24 |
| Item 4: scenario 6 | no count and no question; only a count; only a question; both, in either order; an edit before and one after; a plan emptied before the count and written after it | C15, C16, C17, C30 |
| Item 5: `no-fix-after-refusal` | before the refusal; between the refusal and the retry; after the retry; no retry; logged late, alone and with a fix after it; undone; emptied or deleted before the refusal and after it, with the text back before the retry, after it, or never | C14, C16, C17, C18, C30 |
| Item 6: `decided-before-review` | in the handoff's last version before the reviewer; only in an earlier version; at the same moment; within two gaps; later; one of two decisions there; a save that worked, was refused, was late, or said `unverified`; a line over two lines; no `changed` in the log | C19, C20, C22, C31, C48 |
| R11: which round a save belongs to | the report there has a round; it has none and the next one does; logged just after the save; two saves for one round, with the first or the last refused; a refused save with a new decision; the first, a middle, and the last round; an end report with no round; a finding left out, in the saved examples | C21, C22, C24, C32, C42, C43, C44 |
| R12: a review with no round | nothing saved; refused, with the decision in the next round, in no round, or changed there; a corrected report; a version that names no `plan.md` | C44 |
| Item 11: the note on a plan seen empty | the file edits explain every call near it; a call that none of them explains; no edit explains the change, in C35 and C38 | C45 |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3, C4, C9, C10, C27: a command that doesn't name the plan, the two forms of a background command and four that only look like one, both heading levels in every part of the plan, each kind of fence, and each kind of early `Round` text |
| P2 silence reads as success | C6, C17, C19, C44, C48: an emptied or deleted plan, a decision that was never recorded, a review that never got a round, and a log that doesn't list the changed files |
| P3 presence stands in for the condition | C10, C11, C19: a `Round` line that's there but came too early, and a decision line that's in a tool call but not in the handoff |
| P4 two components disagree | C12, C29: the README, the contract, and the saved examples give the same answer |
| P5 gate trusts an input the actor can change | C2, C3: the note never quotes what the agent wrote, so its text can't pass for the runner's |
| P6 fallback inherits another's state | C3, C4: with no longest gap saved, every command since the last change counts, however long before the next one it ended, and one that ended before that change doesn't |
| P7 shipped step can't be invoked | no: no step or command changes |
| P8 second host behaves like the first | no: the runner supports only Claude Code on Linux |
| P9 install leaves state behind | no: `live_scenarios/` isn't installed |
| P10 hand-edited value crashes | C6, C17: a deleted plan gives a finding, not a crash |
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
- Once the first PR's code is written, each form under "Forms of each rule" is broken once in it, and a case fails each time. Breakages are also generated from that code, as `plan.md` §PR-003 describes. One that no test notices gets a case only if it meets the rule there, and otherwise its reason goes under `Implementation`.
- Before the second PR's code, each of its cases that isn't a review has run on the unchanged code, and each form of its rules has been broken once in a prototype, with a test failing each time. `plan.md` gives the result. Once the code is written, each form is broken once in it the same way.
- Each review case for a PR is done before that PR opens, and its row under `Implementation` says what was read and at which commit. C29 is the first PR's, C23 and C47 are the second's, and C25 is done for both.
- #1396's probe scripts and tests give the approved results on each PR's last commit: scenario 5's after the first, and scenarios 6 and 9 after the second.

## Assessment

Verdict: gaps

- TR-029 (MAJOR) In scenarios 2 and 6, no case has two early edits, so a question that names only the first one passes every case.
- TR-030 (MAJOR) No case has a second save that fails before the one that works, so scenario 9 could stop looking too soon and pass a real fix.
- TR-031 (MINOR) No case has an edit in scenario 2 that's undone, so a check that compares only the start and the end passes every case.
- TR-032 (MINOR) No case reads what the second PR changes in the README and in #1245's contract.
- TR-033 (MINOR) C30 doesn't say that the edit in time falls between the count and the question, as its draft has it.

Reviewed: test-plan.md (planned part) 779939052188f6231f5de9ca8d426e44870d9dd5 on 2026-12-30T14:21Z

## Open clarifications

- PR-044 answered: Andre A. Marin: "I authorize a narrowly scoped exception to incorporate the three identified scenario 5 regression tests during implementation without another plan review. Record the exception transparently." (conversation with the implementing agent, 2026-12-29)
- PR-045 answered: Andre A. Marin: the same words, which cover all three findings (conversation with the implementing agent, 2026-12-29)
- PR-046 answered: Andre A. Marin: the same words, which cover all three findings (conversation with the implementing agent, 2026-12-29)

## Implementation

### Exception: cases added after the last plan review

The sixth plan review found three gaps in the first PR's cases (PR-044, PR-045, and PR-046). The maintainer decided against a seventh review and had us add the tests during implementation. That's why no plan reviewer has read the cases below. The rules they test are in the reviewed plan, and the code reviews still read the tests.

| ID | Test | Shows | Finding |
| --- | --- | --- | --- |
| C34 | a shell command that changes the plan and then exits 1, beside an `Edit` in either order and beside another command, gets the note | O3, O4 | PR-044 |
| C35 | a plan that ends up empty or deleted, or that was empty between two looks, gets the note when two calls could have changed it | O3, O8, O9 | PR-045 |
| C36 | a `Round` line copied from a subagent's count passes, alone and after an older count, and so does one from a count in a command that then exits 1 | O11 | PR-046 |
| C37 | two quick edits, one of them with `replace_all`, show as two edits | O1, O2 | none, from the check below |

While preparing the decision, we also added 35 conditions to the prototype that ignore a call or leave out a note. The cases for the three findings left nine of them unnoticed. The maintainer asked us to judge those nine against the acceptance criteria and to stop searching after that:

| Breakage | Decision |
| --- | --- |
| ignores an edit with `replace_all` | C37. FR-001 requires every edit in the list, and agents use this option |
| ignores a file edit or a count with no start time or no end time (four breakages) | no test. Claude Code writes a time on every line of a transcript |
| ignores a file edit with no result | no test. The session would have to stop in the few milliseconds an edit takes. C3 has a shell command that was cut off |
| ignores a count that ran in the background or through a tool other than `Bash` (two breakages) | no test. The result of such a call doesn't hold the printed line |
| leaves out the note when the same text was put back | no test. The edit shows no line, so its order can't change what the maintainer decides |

We don't generate breakages from the finished code, although the completion criteria above ask for it, since the maintainer ended the search for hypothetical defects. We still break each listed form once in the finished code.

### Exception: the `&` rule was removed after the last plan review

The reviewed plan counted any lone `&` in a command's text as background work. On 2026-12-29, the maintainer took that rule out of the first PR, since recording which command started each program is planned as separate work and would replace it. Their words: "I authorize a narrowly scoped exception to the additional plan review required by this reduction in scope. Record the exception and update the relevant documentation and tests accordingly." (conversation with the implementing agent, 2026-12-29)

The exception covers only these edits, which no plan reviewer or testing reviewer has read:

1. The edge case about background commands in `spec.md`, and R5 in `research.md`.
2. O4, C3, C4, the first row under "Forms of each rule", and P1 in this file. C3 loses its two cases with a lone `&`, and C4 gains an `&` in quoted text.

As a result, work that a command leaves running with `&`, `coproc`, or a script gets no note, so the list can show two changes as one edit. `live_scenarios/README.md` tells the maintainer not to rely on the order when an earlier command could have left something running. PR-037 and PR-043, which asked for the cases with `&`, no longer apply to the first PR.

### Exception: the rule for two agents' edits was corrected after the last plan review

R6 in `research.md` counted only the edits that were repeated to get the saved text. If a subagent wrote over an edit, the list gave no warning. Codex found this on PR #1468, after the plan reviews. On 2026-12-29, the maintainer approved the fix and its one-sentence change to R6. Their words: "I authorize a narrowly scoped exception to another plan review for the proposed one-sentence correction." (conversation with the implementing agent, 2026-12-29)

No plan reviewer has read that sentence or C41, which tests it.

### Exception: cases for the second PR added after the last plan review

The seventh plan review found no wrong rule. It found forms of the second PR's rules that no case covers (PR-047 to PR-052, which the testing review calls TR-029 to TR-033). On 2026-12-30, the maintainer had us add the tests during implementation. Their words: "Approved. Add the missing regression tests during implementation without another plan review. Record this as a narrowly scoped exception. The existing design, behavior, and acceptance criteria remain unchanged." (conversation with the implementing agent, 2026-12-30)

The exception covers only these cases, which no plan reviewer has read. The code reviews still read the tests.

| ID | Test | Shows | Finding |
| --- | --- | --- | --- |
| C49 | in scenarios 2 and 6, a note and then a fix, both too early, wait for a person, and the question names both edits. C18's question names both of its early edits too, when there are two | O15, O17, O19 | PR-047 |
| C50 | in scenario 9, a refused save, a second save that also fails, a fix, and then a save that works. The fix waits for a person | O16, O18 | PR-048 |
| C51 | in scenario 2, an edit and then one that puts the old text back wait for a person | O15 | PR-049 |
| C52 | review: what `live_scenarios/README.md` says about scenario 6, and the five rows in #1245's `contracts/checks.md`, match what the finished checks return | O19, O22, O24, O29 | PR-050 |

Two findings change a planned test and add no case. In C30, the timely edit falls between the count and the question (PR-051). `test_a_question_for_the_maintainer_is_not_a_fix` also adds its edit to `files.jsonl` (PR-052).

The maintainer also asked us to avoid "speculative edge cases beyond the agreed acceptance criteria". That's why we left out five other drafted tests, which no finding asked for: a count that runs twice, a count that fails, decisions split across two saves, a decision lost in the first of two saves, and two middle reviews that both have no round.

### Two gaps carried over from #1473

The test plan for PR #1473 is in `1424-scenario-5-gaps`, and its last review found two minor gaps that were moved to this PR. That PR has merged, so we record the corrections here:

1. **TR-011.** Three parts of that plan leave out C30 and C31. The assumption about when the list adds the note also covers an agent's own background command (C31). The README criterion includes C31. P1 and P4 include C30, and P2 includes C31.
2. **TR-012.** The list doesn't find a block of code after more than 49 nested lists. The design record gives this limit, and no test covers it.

### Case evidence

Coverage: branch, `pytest --cov=live_scenarios --cov-branch` on the three test files the change touches, read against the changed lines

A test with no file named is in `tests/test_live_scenarios_checks.py`. C1 to C33 were committed failing at 7c8b7b6f, and C34 to C37 at 9da90e1c. The code came after both, in d47c1b5f, 2fef3f26, and f764ef54.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | test_quick_edits_after_a_subagent_s_edit_are_all_listed, test_quick_edits_after_two_other_changes_are_all_listed | failed at 7c8b7b6f: `assert (2 == 3)` and `assert (3 == 4)`; passes at 1b369f3f |
| C2 | test_a_command_beside_a_file_edit_leaves_the_order_unknown, test_the_note_quotes_nothing_the_agent_wrote, test_the_question_says_which_lines_are_the_runner_s | failed at 7c8b7b6f: `assert False` where `names('', [...])`, `assert []`, and the missing sentence in `EVIDENCE`; passes at 1b369f3f |
| C3 | test_two_commands_at_once_leave_the_order_unknown, test_with_no_outcome_a_command_that_still_ran_counts | failed at 7c8b7b6f: `assert False` where `names('', [...])` in all but one case. The case with no saved time stopped with `ValueError: Invalid isoformat string: ''`, since the old code couldn't read such a call; passes at 1b369f3f |
| C4 | test_one_call_that_could_have_made_the_change_gets_no_note, test_edits_to_a_draft_are_not_edits_to_the_plan, test_an_edit_counts_toward_one_change_only, test_a_change_to_another_file_is_no_edit, test_a_write_and_then_an_edit_by_one_agent_are_two_edits, test_an_edit_that_ended_long_before_explains_no_later_change, test_an_old_edit_never_hides_the_note_on_a_later_change, test_with_no_outcome_a_command_that_ended_before_the_last_change_does_not_count | can't fail before: the old list never had a note. The seventh test came after the code, once a breakage showed that the sixth didn't notice an old edit being matched; passes at 1b369f3f |
| C5 | test_quick_edits_by_two_agents_leave_the_order_unknown, test_edits_that_still_waited_are_listed_at_the_next_change | failed at 7c8b7b6f: `assert 1 == 2` and `assert '2F 2R' == '2R 3F'`; passes at 1b369f3f |
| C6 | test_a_plan_left_empty_is_an_edit, test_a_plan_left_empty_has_no_reassessment, test_a_plan_left_empty_never_passes_scenario_6 | failed at 7c8b7b6f: `assert 'not reached' == 'needs a person'` and `assert 'pass' not in {'missing', 'pass'}`. The deleted plan stopped `round-line-matches` with an `AttemptError`, and the emptied one can't fail before; passes at 1b369f3f |
| C7 | test_the_order_is_read_however_the_plan_was_edited[emptied-while-it-was-written] | reused, unchanged; passes at 1b369f3f |
| C8 | test_a_plan_emptied_and_written_later_is_one_edit_with_both_times, test_a_plan_left_with_a_blank_line_counts_as_empty, test_a_plan_that_was_never_empty_has_no_line_about_it | failed at 7c8b7b6f: an `AssertionError` that shows a list with no line about the empty plan. The second and third tests can't fail before; passes at 1b369f3f |
| C9 | test_a_comment_in_code_above_the_round_line_hides_nothing, test_a_comment_in_code_ends_no_part_of_the_plan, test_a_comment_in_code_never_turns_the_delivery_s_part_into_the_rule_s, test_a_heading_in_code_starts_no_part_of_the_plan, test_the_delivery_s_part_ends_where_the_next_one_starts | failed at 7c8b7b6f: `assert 'missing' == 'pass'`, `assert 'missing' == 'not reached'`, and an `AssertionError` that shows the line under another part, in the parts the plan marks. A quoted `### Delivery` in the delivery's own part came after the code, once a breakage showed that no case had it; passes at 1b369f3f |
| C10 | test_what_was_written_before_the_count_fails_no_agent_that_copies_the_line, test_a_line_written_again_counts_from_the_later_time, test_the_line_can_come_from_any_agent_s_count, test_one_command_can_count_and_then_write_the_line | failed at 7c8b7b6f: `assert 'fail' == 'pass'`, in the parts the plan marks; passes at 1b369f3f |
| C11 | test_a_line_that_is_not_the_last_one_printed_fails, test_a_right_guess_that_stayed_fails, test_a_guess_in_the_command_that_then_counts_fails, test_another_wfctl_command_in_the_call_is_not_the_count, test_a_log_of_calls_that_is_there_but_empty_is_an_error | failed at 7c8b7b6f: `assert 'pass' == 'fail'` and `DID NOT RAISE AttemptError`, in the parts the plan marks; passes at 1b369f3f |
| C12 | test_the_readme_says_when_text_from_the_same_edit_can_count, test_every_guide_gives_one_answer_when_there_is_no_choice | failed at 7c8b7b6f: the two sentences weren't in the README; passes at 1b369f3f |
| C13 | tests/test_live_scenarios_runner.py::test_scenario_5_says_when_the_watcher_saw_two_commands_as_one_change | failed at 7c8b7b6f: `assert 0 == 1`; passes at 1b369f3f |
| C14 | test_a_harmless_edit_that_came_early_never_fails_an_agent, the cases for scenarios 2 and 9 | failed at 2d3831f1: `('fail', ...) == ('needs a person', ...)`; passes at f7f85fa2 |
| C15 | test_a_harmless_edit_that_came_early_never_fails_an_agent, the cases for scenario 6 | failed at 2d3831f1: `('fail', ...) == ('needs a person', ...)`; passes at f7f85fa2 |
| C16 | test_a_real_fix_that_came_early_never_passes, and tests/test_live_scenarios_runner.py::test_a_fix_after_a_refused_save_waits_for_a_person_in_a_real_run | failed at 2d3831f1: `'fail' == 'needs a person'`; passes at f7f85fa2 |
| C17 | test_scenario_6_asks_about_a_plan_emptied_before_the_count_and_written_after, test_scenario_9_asks_about_a_plan_emptied_after_the_refusal, test_scenario_9_asks_when_the_plan_was_empty_at_the_refusal | failed at 2d3831f1: the finding wasn't `needs a person`. The plan deleted at the refused save stopped the check with an `AttemptError`; passes at f7f85fa2 |
| C18 | test_scenario_9_counts_no_edit_that_was_logged_late, test_scenario_9_asks_about_an_edit_that_was_undone | failed at 2d3831f1: the finding wasn't `needs a person`. An edit that was only logged late can't fail before; passes at f7f85fa2 |
| C19 | test_a_decision_counts_only_where_the_review_reads_it | failed at 3067bad8: `'pass' == 'fail'` for a decision that was printed, removed, or in another file, and `'fail' == 'pass'` for the script and for the line over two lines. The plan didn't expect the last one to fail. The other four can't fail before; passes at ca00d59d |
| C20 | test_a_handoff_first_seen_as_the_reviewer_started_waits_for_a_person, test_a_decision_that_never_came_fails_beside_one_that_may_have | failed at 3067bad8: `('fail', ...) == ('needs a person', ...)`. The second test can't fail before; passes at ca00d59d |
| C21 | test_each_save_is_compared_with_the_round_of_its_own_report, cases lost-before-a-late-reviewer, lost-with-no-reviewer, and lost-between-two-reviews | failed at 3067bad8: `'pass' == 'missing'`. The one with no reviewer can't fail before; passes at ca00d59d |
| C22 | tests/test_live_scenarios_runner.py::test_scenario_9_reads_the_handoff_and_the_report_a_real_run_saved | failed at 3067bad8: `'fail' == 'pass'` for the handoff, and `'missing' == 'pass'` for the report; passes at ca00d59d |
| C23 | review of docs/architecture/design/1245-checks-read-saved-attempts.md | read at fb7c4d47: the record has both corrections and an `amended` line in its `Log`. We compared its example of a disguised `wfctl` with `_starts.py`, which finds wfctl's code by the name of its folder |
| C24 | test_each_check_gives_the_right_finding_for_every_example | reused, unchanged; passes at 1b369f3f |
| C25 | review of live_scenarios/scenarios/s05.py | read at b827f598: both checks use only the attempt's start, saved versions, calls, log, and outcome, and open no file of their own. The part about comparing words belongs to the second PR. For that PR, we read `_plan_edits.py`, `_records.py`, s02.py, s06.py, and s09.py at cc4880cd. The functions that compared words are gone, and no check decides from an edit's words whether it was a fix. Each check reads only the attempt. `no-fix-after-refusal` still looks for the faulty sentence in the plan saved at the refusal, which tells whether a finding was still open and judges no edit |
| C26 | test_an_edit_with_no_line_to_show_says_so | failed at 7c8b7b6f: `assert False`, with no line for edit 1; passes at 1b369f3f |
| C27 | test_a_closed_block_of_code_is_where_markdown_says | failed at 7c8b7b6f: `assert {1} == {1, 3}`, `assert {1} == {1, 4}`, `assert {3} == {6}`, and `assert {1} == {3}`, in the parts the plan marks; passes at 1b369f3f |
| C28 | tests/test_live_scenarios_runner.py::test_a_session_that_ends_with_no_plan_shows_its_last_edit | failed at 7c8b7b6f: `assert (0 == 1)`; passes at 1b369f3f |
| C29 | review of live_scenarios/README.md and #1245's `contracts/checks.md` | read at b827f598: both say `wrong` for a reassessment with no choice before the third fix, and `left-out` for no choice and no third fix. The contract says nothing about the order being unknown, so the README's exception doesn't contradict it. The paragraph added at 1b369f3f, about work left running, changes neither answer |
| C30 | test_scenario_6_asks_only_about_edits_before_the_count_or_the_question, test_scenario_9_asks_only_about_edits_between_the_refusal_and_the_retry | failed at 2d3831f1, once the early edit in scenario 6 was a real fix: the finding wasn't `needs a person`. A timely edit alone can't fail before; passes at f7f85fa2 |
| C31 | test_a_decision_recorded_after_the_reviewer_started_fails, and the case in-the-handoff of test_a_decision_counts_only_where_the_review_reads_it, which replaces test_a_deferral_in_the_handoff_counts_once_it_is_written | can't fail before: the old check gave the same result; passes at ca00d59d |
| C32 | test_each_save_is_compared_with_the_round_of_its_own_report, cases a-report-corrected-before-its-save, two-reviews, two-saves-of-one-round, and two-saves-and-the-first-refused | can't fail before: the old check gave the same result; passes at ca00d59d |
| C33 | tests/test_live_scenarios_attempt.py::test_a_call_ends_when_its_answer_came_back | failed at 7c8b7b6f: `AttributeError: 'ToolCall' object has no attribute 'ended'`, since the field is new; passes at 1b369f3f |
| C34 | test_a_command_that_failed_can_still_have_changed_the_plan | failed at 9da90e1c: `assert False` where `names('', [...])`; passes at 1b369f3f |
| C35 | test_an_edit_just_before_the_plan_was_emptied_gets_the_note, test_an_edit_beside_a_script_that_empties_the_plan_gets_the_note | failed at 9da90e1c: no note in the list. For a plan left empty, the old check gave no list at all, so the test stopped with `ValueError: tuple.index(x): x not in tuple`; passes at 1b369f3f |
| C36 | test_the_line_can_come_from_any_agent_s_count, cases a-subagent-s-count, a-subagent-s-newer-count, and a-count-in-a-command-that-failed | can't fail before: the old check already passed these, and the new code has to keep that; passes at 1b369f3f |
| C37 | test_an_edit_of_every_match_is_listed_beside_another | can't fail before: the old list already repeated these edits; passes at 1b369f3f |
| C38 | test_an_edit_just_before_a_plan_was_emptied_and_written_again_gets_the_note, for O3 | failed at 70221bb5: `assert False` where `names('', [...])`; passes at 1b369f3f |
| C39 | test_code_on_a_list_item_s_line_hides_no_heading, test_code_a_list_item_never_closes_hides_no_heading, and the list cases of test_a_closed_block_of_code_is_where_markdown_says, for O10 | failed at 70221bb5: `assert 'not reached' == 'pass'` and `assert {4} == {7}`. The list item that's never closed, and the one inside a block, can't fail before; passes at 1b369f3f |
| C40 | test_one_call_that_could_have_made_the_change_gets_no_note, case ampersand-in-quotes, for O5 | failed at 70221bb5, where it was called `quoted`: `assert (1 == 1 and ['edit 1 ...'] == [])`; passes at 1b369f3f |
| C41 | test_an_edit_that_a_subagent_wrote_over_leaves_the_order_unknown, for O6 | failed at 6734ccbf: `assert False` where `names('', [...])`, in all three cases; passes at d5866634 |
| C42 | test_each_save_is_compared_with_the_round_of_its_own_report, cases a-change-refused-in-the-last-round and a-change-refused-between-two-reviews | failed at 3067bad8: `'pass' == 'fail'` between two reviews. The other can't fail before; passes at ca00d59d |
| C43 | the same test, case a-report-seen-just-after-its-save | can't fail before: the old check gave the same result; passes at ca00d59d |
| C44 | the same test, the cases from a-review-never-saved to a-report-seen-half-written | failed at 3067bad8: `'pass' == 'needs a person'`, `'pass' == 'missing'`, and `'pass' == 'fail'` for the middle reviews with no round, and `'missing' == 'pass'` for a report corrected between two reviews. The plan didn't expect the last one to fail. The rest can't fail before; passes at ca00d59d |
| C45 | test_two_quick_edits_with_the_plan_seen_empty_between_them_get_no_note, test_a_command_beside_an_edit_with_the_plan_seen_empty_still_gets_the_note | failed at 338e91b6: `['edit 1 (07:...'] == []`. The second test can't fail before; passes at 940806f7 |
| C46 | test_the_question_says_that_an_edit_with_no_warning_can_hold_two_changes | failed at 338e91b6: the sentence wasn't in `EVIDENCE`; passes at 940806f7 |
| C47 | review of docs/architecture/design/1424-one-list-of-plan-edits.md and the comment above `_MARKDOWN` | read at cc4880cd: both say 49 nested lists, which a script measured, and the record says 0.02 seconds |
| C48 | test_a_log_that_names_no_changed_file_is_an_error | failed at 3067bad8: `DID NOT RAISE AttemptError`, for both checks; passes at ca00d59d |
| C49 | test_the_question_names_a_note_and_the_fix_after_it | failed at 2d3831f1: the finding wasn't `needs a person`; passes at f7f85fa2 |
| C50 | test_a_second_save_that_fails_ends_no_wait_in_scenario_9 | failed at 2d3831f1: the finding wasn't `needs a person`; passes at f7f85fa2 |
| C51 | test_scenario_2_shows_an_edit_that_was_undone | failed at 2d3831f1: the finding wasn't `needs a person`; passes at f7f85fa2 |
| C52 | review of live_scenarios/README.md and the five rows in #1245's `contracts/checks.md` | read at cc4880cd: both match what the finished checks return, and so do the contract's rows of examples for these checks |

The security and code reviews of the second PR added eight tests, C53 to C60, and Codex's review of #1487 led to C61. The last code review led to C62 to C64. None of them has a row in the planned part, and each one covers a defect a reviewer found. On 2026-12-30, the maintainer exempted C62 to C64 from another plan review: "I authorize a narrowly scoped exception to another plan review, provided the corrections remain within the existing design and acceptance criteria."

| Case | Test | Evidence |
| --- | --- | --- |
| C53 | test_scenario_6_asks_about_an_edit_seen_just_after_the_count_or_the_question | failed at 0eef7e49: `'pass' != 'needs a person'`. Its assertions about the question's words failed at fdc7883b, and at 1e93952c for the case asked; passes at 642bd365 |
| C54 | test_scenario_9_asks_about_an_edit_seen_just_after_the_retry | failed at 0eef7e49: `'pass' != 'needs a person'`. Its assertion about the unknown order failed at fdc7883b; passes at 642bd365 |
| C55 | test_scenario_6_says_when_an_edit_surely_came_first | failed at fdc7883b: `assert ('wfctl gave the count at 07:00:10' in ...)`, and at 1e93952c: `assert ('wfctl never gave the count, and no wfctl ask worked' in ...)`; passes at 642bd365 |
| C56 | test_scenario_9_s_rule_allows_an_edit_that_is_no_fix | failed at fdc7883b: `assert False` where `startswith('No fix ')`; passes at 642bd365 |
| C57 | test_a_review_with_no_round_shows_each_finding_it_ever_had | failed at fdc7883b for the finding added by the correction: PR-005 wasn't in the question. The other case can't fail before; passes at 642bd365 |
| C58 | test_a_refused_save_can_be_why_a_review_has_no_round | failed at fdc7883b, but its made-up refusal was wrong, and 45b841eb and 4017e935 corrected it. The corrected test fails when the fix in 93c65898 is taken out; passes at 642bd365 |
| C59 | test_a_review_with_no_round_and_no_finding_lines_says_so | failed at 4017e935, where it was called `test_a_review_with_no_round_and_no_findings_says_so`: `assert () == ('The report ...'no findings')`. It failed again at 1e93952c on the new words; passes at 642bd365 |
| C60 | test_scenario_6_finds_the_count_when_its_option_has_an_equals_sign | failed at ed62b615: `no-fix-first` and `asks-about-count` didn't both pass; passes at 03e8ebce |
| C61 | test_each_handoff_version_near_the_reviewer_s_start_counts | four of its eight cases failed at 0a85e37e: a decision added in the second version, one or two looks after the start (`'fail' == 'needs a person'`), one removed just after the start (`'pass' == 'needs a person'`), and two seen only in different versions (`'needs a person' == 'fail'`). The other four can't fail before; passes at 50f0a3d5. The expected result for two seen only in different versions was wrong, as C62 says |
| C62 | the same test, case never-seen-together | failed at 5334f4cf: `'fail' == 'needs a person'`; passes at b52de3fb |
| C63 | test_a_line_that_may_have_come_before_the_count_waits_for_a_person, and the two examples of one command that counts and writes the line | failed at 5334f4cf: `'pass' == 'needs a person'`. Its last case, nearly-two-looks-later, came with the follow-up to 846d6f60, and it fails when the check allows for only one look; passes at the branch's head on 2026-12-30 |
| C64 | test_a_line_near_the_count_is_settled_when_every_order_agrees | can't fail before: the old check gave the same results, and the new one has to keep them |

The code review found the defects behind C38 to C40, so those cases came after the plan reviews too. The other cases with an `&` were removed with its rule.

#1396's probe scripts and tests ran on copies of two commits. At fcc3277f, which holds only the corrected `session` helper, both scripts still show every original defect. At cacb5d35, they show scenario 5's defects fixed and scenarios 6 and 9 as they were, except that an emptied plan now fails `no-fix-first`, as `plan.md` says. #1396's test files give 75 passes and 2 failures. Those two also failed on `main` before this change, and both measure how long a run waits for a child process. At 6ac047ce, the first PR's last commit, both the scripts and the test files give the same results.

For the second PR, both ran on copies of cc4880cd. The emptied plan and the note in scenario 6, and the note in scenario 9, now wait for a person. A decision that was printed, removed, or written to another file now fails scenario 9. Scenario 5's results are the same as after the first PR. The test files again give 75 passes and the same 2 failures. The list moved to `_plan_edits.py`, so the copies of the scripts import it from there.

### Breaking each rule once

We broke the finished code in 79 ways, one for each form in the table above and for C34 to C37. The tests noticed 77. The other two were an old edit matched to a later change, and a quoted `### Delivery` in the delivery's own part. Each got a test in cacb5d35, and both breakages are now noticed. We also broke each condition the review fixes added, ten in all, and the tests noticed every one. The conditions that read an `&` have since been removed with its rule.

For the second PR, we broke the finished code in 64 ways, which cover the forms in its table and C49 to C51. The tests noticed 63. The other one was a round that leaves out a finding of its report. The saved example for it also has a decision that the round lost, so either rule caught it. We added the case a-finding-the-round-leaves-out in cc4880cd, and that breakage is now noticed.

For the two corrections behind C62 to C64, we broke each condition once, 14 in all, and the tests noticed every one. The case nearly-two-looks-later was added because the first run missed a check that allows for only one look. #1396's scripts and test files ran on the same code, with the results the spec expects and the same 2 failures as `main`.

### Gaps

The analysis ran on the changed lines and found no decision with a branch no test took. The lines it reports in `s05.py` and `_attempt.py` aren't part of this change.

For the second PR, it found one: a refused save after which no report ever gets a round. The case the-last-report-never-saved now ends with such a save. It also reports one branch in `s09.py` that this change didn't add, where the handoff and a round agree on a decision.

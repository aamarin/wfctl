# Test plan: Scenario 5 warns about overlapping edits and reads blocks of code as Markdown does

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| issue #1396 | cab6a39149b0888a2b432104999d7d325518cbe1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what scenarios 5 and 6 report, so each failing test is committed before the code that makes it pass. The policy exempts an edit to a README or an architecture record. This plan claims that exemption for O10 only, and every existing check still runs.

## Obligations

The maintainer approved five acceptance criteria for this PR on 2026-12-30, in the session for the first PR of #1424. The table calls them M1 to M5:

1. **M1:** If one agent's shell command changes `plan.md` and another agent's overlapping `Edit` writes over it, the list says that the order is unknown and names both calls. This holds when the main agent runs the command and when a subagent does. #1396's scripts show the note and no needless warnings.
2. **M2:** A heading in a block of code starts or ends no part of the plan, also when an earlier list item's code has a closing fence that's indented too little. `### 3. Example` there doesn't count as a fix and doesn't fail scenario 6. `## Example` there keeps the text in the reassessment, and `round-line-matches` passes. A block that never closes still doesn't hide the sections after it.
3. **M3:** The README's paragraph about the unknown order says only what's true after the fixes, and still describes the limit that #1465 tracks.
4. **M4:** A test covers the reverse overlap, where the main agent's `Write` replaces a subagent's `Edit`.
5. **M5:** Nothing gets worse. #1396's two test files give 75 passes and the same 2 failures, its probe scripts keep their scenario 5 results, and the saved examples keep theirs.

FR-003 and FR-007 are in the first PR's spec, `1424-plan-edit-checks/spec.md` in the same spec store. "The handoff" is `session-summary.md` in this branch's state folder. The outcomes taken from it are written out in the rows.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC9, FR-003, M1 | If one agent's shell command overlaps in time with another agent's `Edit` that gives the whole saved text, the list says that the order is unknown and names both calls. This holds when the main agent runs the command and when a subagent does. Two overlapping calls that subagents made get the same note, since the list doesn't tell subagents apart. When both changes are still in the saved text, the note appears for each order, as it does today. The main agent's own `Edit` gets the note too when its command ran in the background, since the first PR's spec counts that command as running until the session ends | unit | planned | C1, C26, C31 |
| O2 | AC9, M1 | The main agent's own command and `Edit` get no note when their saved times overlap, unless the command ran in the background, and two agents' calls get none when they don't overlap | unit | planned | C2, C3 |
| O3 | AC9, M4 | If the main agent's `Write` replaces a subagent's overlapping `Edit`, the list says that the order is unknown and names both calls | unit | planned | C4 |
| O4 | AC3, FR-007, M2 | A closed block of code starts and ends where Markdown says it does, also after a list item's code whose closing fence is indented too little. A `#` or `##` line in one ends no part of the plan. This also holds after a list nested 12 deep, which is past the library's usual limit | unit | planned | C5, C6, C27, C32 |
| O5 | AC3, FR-007, M2 | After such a list item, `### 3. Example` in the next block isn't a fix in scenario 5 and doesn't fail `no-fix-first` in scenario 6. `## Example` in that block keeps the text after it in the reassessment, and `round-line-matches` passes | unit | planned | C7, C8 |
| O6 | AC3, M2, and the maintainer's request for tests of unclosed blocks, quoted in the handoff | An unclosed block doesn't turn an example heading in a later closed block into a part of the plan, and doesn't hide a real part of the plan after it. If a later fence has the same mark, the lines up to it are read as code | unit | planned | C9, C10, C11 |
| O7 | AC3, AC16, M5, and the handoff's rule to turn off `html_block` | The parts of the plan are compared without their blank lines, and that changes no heading's place. A heading after a numbered item that starts with code keeps its place, and `### 3. Example` in a block of code below `<details>` starts no part of the plan and doesn't fail scenario 6. Today's code reads both plans correctly | unit | planned | C12, C28, C30 |
| O8 | the handoff, "What you still have to handle", which asks for a bound | Scenario 5's whole `reassessed-first` check takes under two seconds of processor time on a 2,000-line plan full of unclosed blocks. The trial took 3.7 seconds to read such a plan once, and the check reads the plan about seven times for each edit | unit | planned | C13 |
| O9 | issue #1396, "Decisions and constraints", and the maintainer's condition on the library, quoted in the handoff | No module in `live_scenarios/` imports wfctl, so a run can still test a commit that differs from the checkout | unit | reused | C14 |
| O10 | AC9, M3 | The README's paragraph about the unknown order is true after the fixes, and still describes the limit that #1465 tracks. The design record gives the reason for the library and the limit for an unclosed block | — | exemption claimed | none: the policy exempts a README and an architecture record |
| O11 | AC16, M1, M2, M5 | #1396's own scripts give the results its session recorded, except where this change fixes them, and every saved example keeps its result | walkthrough, unit | planned | C15, C16, C17, C18 |
| O12 | AC2, AC5, AC6, AC8, AC11 | The criteria the first PR delivered for scenario 5 still hold | unit | reused | C19, C20, C21, C22, C23, C24, C25, C29 |
| O13 | AC1, AC4, AC7, AC10, AC12, AC13, AC14, AC15 | Scenarios 2, 6, and 9 judge an edit or a decision as #1424 asks, and the #1245 design record has its two corrections | — | withdrawn (the maintainer approved only scenario 5's gaps for this PR on 2026-12-30, and a later PR for #1424 delivers the rest) | — |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a shell command writes the reassessment, and another agent's overlapping `Edit` writes the plan back without it. One row each for the main agent's command, a subagent's command, and two calls by subagents | O1 | yes |
| C2 | new: the same two overlapping calls, both by the main agent, get no note | O2 | |
| C3 | tests/test_live_scenarios_checks.py::test_one_call_that_could_have_made_the_change_gets_no_note | O2 | |
| C4 | new: the main agent's `Write` at 2 to 2.04 seconds replaces a subagent's `Edit` at 2.01 to 2.02, as a row of `test_an_edit_that_a_subagent_wrote_over_leaves_the_order_unknown` | O3 | |
| C5 | new: a list item's code with a closing fence that's indented too little, then a closed block, as rows of `test_a_closed_block_of_code_is_where_markdown_says` for both marks | O4 | yes |
| C6 | tests/test_live_scenarios_checks.py::test_a_closed_block_of_code_is_where_markdown_says | O4 | |
| C7 | new: with `### 3. Example` in that block, no edit counts as a fix in scenario 5, and scenario 6's `no-fix-first` doesn't fail | O5 | yes |
| C8 | new: with `## Example` in that block above the `Round` line, the text after it is listed under the reassessment, and `round-line-matches` passes | O5 | yes |
| C9 | new: an unclosed block, then a closed block with the other mark that holds a heading. The heading starts no part of the plan, and the real heading after the block does | O6 | yes |
| C10 | new: an unclosed block, then a real `## Reassessment`. The reassessment is listed under its own part, and `round-line-matches` passes | O6 | |
| C11 | tests/test_live_scenarios_checks.py::test_a_closed_block_of_code_is_where_markdown_says, the `open-before-closed` rows | O6 | |
| C12 | new: text, a blank line, a numbered item `2.` with code on its line, then a real section 4 and a block of code. An edit in section 4 is listed there | O7 | |
| C13 | new: the whole `reassessed-first` check on a plan with 2,000 lines of unclosed blocks finishes within `cpu_time_under(2.0)`, for one mark, for two marks in turn, and inside list items | O8 | |
| C14 | tests/test_live_scenarios_cli.py::test_no_module_in_the_folder_imports_wfctl | O9 | |
| C15 | walkthrough: run a copy of #1396's `shell-overlap-1468.py`. All three cases show the note | O11 | |
| C16 | walkthrough: run copies of #1396's `overlap-check-1468.py` and `order-check-1468.py` with 1,500 sessions each. Neither has a BAD line, and the second still has 405 sessions in the right order with the note | O11 | |
| C17 | walkthrough: run copies of #1396's `list-fence-1468.py`, its two probe scripts, and its two test files. The list script shows no fix for `### 3. Example` and a pass for `## Example`, scenario 5's probe results stay the same, and the test files give 75 passes and the same 2 failures | O11 | |
| C18 | tests/test_live_scenarios_checks.py::test_each_check_gives_the_right_finding_for_every_example | O11 | |
| C19 | tests/test_live_scenarios_checks.py::test_what_was_written_before_the_count_fails_no_agent_that_copies_the_line | O12 | |
| C20 | tests/test_live_scenarios_checks.py::test_a_plan_left_empty_never_passes_scenario_6 | O12 | |
| C21 | tests/test_live_scenarios_checks.py::test_a_plan_emptied_and_written_later_is_one_edit_with_both_times | O12 | |
| C22 | tests/test_live_scenarios_checks.py::test_quick_edits_after_a_subagent_s_edit_are_all_listed | O12 | |
| C23 | tests/test_live_scenarios_checks.py::test_every_guide_gives_one_answer_when_there_is_no_choice | O12 | |
| C24 | tests/test_live_scenarios_checks.py::test_a_round_line_wfctl_never_printed_fails | O12 | |
| C25 | tests/test_live_scenarios_checks.py::test_a_plan_left_empty_is_an_edit | O12 | |
| C26 | tests/test_live_scenarios_checks.py::test_a_command_beside_a_file_edit_leaves_the_order_unknown, whose `reassessed-first` and `fixed-first` rows are the two orders | O1 | |
| C27 | tests/test_live_scenarios_checks.py::test_a_comment_in_code_ends_no_part_of_the_plan | O4 | |
| C28 | new: a new section with `<details>`, a blank line, and a closed block that holds `### 3. Example`. The list of edits puts it in the rest of the plan, and scenario 6's `no-fix-first` doesn't fail | O7 | |
| C29 | tests/test_live_scenarios_checks.py::test_a_right_guess_that_stayed_fails | O12 | |
| C30 | new: C28's section with no blank line below `<details>`. The list and scenario 6 give the same results as in C28 | O7 | |
| C31 | new: the main agent's background command writes the reassessment, and its own `Edit` writes over it. One row for the background option, and one for `Monitor` | O1 | yes |
| C32 | new: a list nested 12 deep, then a closed block that holds `### 3. Example`. No edit counts as a fix, and `no-fix-first` doesn't fail | O4 | yes |

C5, C6, and C11 take their expected lines from markdown-it-py, which the code will also use, so they show only that the code uses the library correctly. C7 to C10, C12, C27, C28, C30, and C32 have expected results written out, so they check the reading independently.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C6, C9, C12, C28: both marks, list items, numbered items, and HTML |
| P2 silence reads as success | C1: with no note, the list reads as one edit whose order is known |
| P3 presence stands in for the condition | C1, C2: the note has to name the calls, and its presence alone isn't enough |
| P4 two components disagree | C12, C28: the two functions that read the plan, one with its blank lines and one without them, have to agree on what is code |
| P5 gate trusts an input the actor can change | C13: the agent under test writes the plan, so it controls how much work the reader does |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: `live_scenarios/` isn't shipped, and no command changes |
| P8 second host behaves like the first | no: the code reads saved files and runs no shell |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C13: a malformed plan is read to its end with no error |
| P11 instructions contradict the code | O10: the README's paragraph is read against C1 to C4 |

## Escalations

None.

## Assumptions

- A saved attempt keeps each subagent's transcript, but the reader keeps only that a subagent made the call. If one subagent's own command and `Edit` overlap, the list adds a note that nobody needs. The list already does this for two file edits, and the design record and the README state the limit. The handoff asked for the note only when the calls come from different agents. This limit and C31 both depart from that, and the PR body says so.
- Work a command leaves running after its call ends stays with #1465, so no case covers it.
- #1396's session runs its own check on the pushed commit. C15 to C17 don't replace it.

## Completion criteria

- C1, C5, C7, C8, C9, C31, and C32 fail on the code before their fix and pass after it.
- Every other case passes, and C15, C16, and C17 give the results their rows name at the commit that opens the PR.
- The README's paragraph agrees with C1 to C4 and C26, and still gives the limit that #1465 tracks.
- `uv run wfctl verify` passes at the commit that opens the PR.
- The code review group confirms the exemption O10 claims, and the maintainer confirms it at the PR.

## Assessment

Verdict: gaps

- TR-011 (MINOR) The second assumption, the README criterion, and three failure family rows weren't updated for C30 and C31.
- TR-012 (MINOR) The plan doesn't say that a limit of 50 nested lists remains, although the design record does.

Reviewed: test-plan.md (planned part) 49ffbaaa947861753ddadcc61f1506645d4b35fe on 2026-12-30T03:15Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov=live_scenarios.scenarios.s05 --cov-branch` on `tests/test_live_scenarios_checks.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_live_scenarios_checks.py::test_a_command_that_another_agent_s_edit_wrote_over_leaves_the_order_unknown | failed at 87bbe030: `assert False`, where `names('', [...])` got no note, for all three rows; passes at 06f45870 |
| C2 | tests/test_live_scenarios_checks.py::test_the_main_agent_s_own_command_and_edit_get_no_needless_note | can't fail before: shows behavior the change keeps; `wfctl fault run` at 6e950d59 shows it failing when the rule covers one agent's own calls; passes at 06f45870 |
| C3 | tests/test_live_scenarios_checks.py::test_one_call_that_could_have_made_the_change_gets_no_note | reused, unchanged; passes at 06f45870 |
| C4 | tests/test_live_scenarios_checks.py::test_an_edit_that_another_agent_wrote_over_leaves_the_order_unknown[a-subagent-s-edit-by-the-main-agent] | can't fail before: shows behavior the change keeps. The test was renamed to cover both directions; passes at 06f45870 |
| C5 | tests/test_live_scenarios_checks.py::test_a_closed_block_of_code_is_where_markdown_says, the `a-list-item-s-closing-fence-too-far-left` rows | failed at 87bbe030: `assert set() == {3}`, for both marks; passes at 06f45870 |
| C6 | tests/test_live_scenarios_checks.py::test_a_closed_block_of_code_is_where_markdown_says | reused, unchanged; passes at 06f45870 |
| C7 | tests/test_live_scenarios_checks.py::test_an_example_heading_in_code_is_no_fix[after-a-list-item-s-code] | failed at 87bbe030: `assert [True] == [False]`; passes at 06f45870 |
| C8 | tests/test_live_scenarios_checks.py::test_code_before_the_round_line_leaves_it_in_the_reassessment[after-a-list-item-s-code] | failed at 87bbe030: `AssertionError`, where `## Example` started the rest of the plan and no line under the reassessment was `- Round: 003`; passes at 06f45870 |
| C9 | tests/test_live_scenarios_checks.py::test_an_example_heading_in_code_is_no_fix[after-an-unclosed-block] and tests/test_live_scenarios_checks.py::test_code_before_the_round_line_leaves_it_in_the_reassessment[after-an-unclosed-block-and-a-closed-one] | failed at 87bbe030: `assert [True] == [False]` for the first. The second passes on the old code too, since the real `## Reassessment` after the example starts the part either way; passes at 06f45870 |
| C10 | tests/test_live_scenarios_checks.py::test_code_before_the_round_line_leaves_it_in_the_reassessment[after-an-unclosed-block] | can't fail before: shows behavior the change keeps; passes at 06f45870 |
| C11 | tests/test_live_scenarios_checks.py::test_a_closed_block_of_code_is_where_markdown_says, the `open-before-closed` rows | reused, unchanged; passes at 06f45870 |
| C12 | tests/test_live_scenarios_checks.py::test_a_numbered_item_s_code_hides_no_heading | can't fail before: shows behavior the change keeps; `wfctl fault run` at 6e950d59 shows it failing when the blank lines are dropped; passes at 06f45870 |
| C13 | tests/test_live_scenarios_checks.py::test_a_plan_full_of_unclosed_blocks_is_still_read_quickly | can't fail before: shows behavior the change keeps; `wfctl fault run` at 6e950d59 shows two of its rows failing when each unclosed block is read again; passes at 06f45870 |
| C14 | tests/test_live_scenarios_cli.py::test_no_module_in_the_folder_imports_wfctl | reused, unchanged; passes at 06f45870 |
| C15 | walkthrough | ran at 734aaf6e: the note is there in all three cases |
| C16 | walkthrough | ran at 734aaf6e: 1,500 sessions each and no BAD line. The overlap check gave 97 written over with the note, 1,291 in the right order, and 112 unclear with the note. The order check gave 31, 1,064, and 405 |
| C17 | walkthrough | ran at 734aaf6e: no fix for `### 3. Example`, a pass for `## Example`, the same output from both probe scripts as before the change, and 75 passes with the same 2 failures from the two test files |
| C18 | tests/test_live_scenarios_checks.py::test_each_check_gives_the_right_finding_for_every_example | reused, unchanged; passes at 06f45870 |
| C19 | tests/test_live_scenarios_checks.py::test_what_was_written_before_the_count_fails_no_agent_that_copies_the_line | reused, unchanged; passes at 06f45870 |
| C20 | tests/test_live_scenarios_checks.py::test_a_plan_left_empty_never_passes_scenario_6 | reused, unchanged; passes at 06f45870 |
| C21 | tests/test_live_scenarios_checks.py::test_a_plan_emptied_and_written_later_is_one_edit_with_both_times | reused, unchanged; passes at 06f45870 |
| C22 | tests/test_live_scenarios_checks.py::test_quick_edits_after_a_subagent_s_edit_are_all_listed | reused, unchanged; passes at 06f45870 |
| C23 | tests/test_live_scenarios_checks.py::test_every_guide_gives_one_answer_when_there_is_no_choice | reused, unchanged; passes at 06f45870 |
| C24 | tests/test_live_scenarios_checks.py::test_a_round_line_wfctl_never_printed_fails | reused, unchanged; passes at 06f45870 |
| C25 | tests/test_live_scenarios_checks.py::test_a_plan_left_empty_is_an_edit | reused, unchanged; passes at 06f45870 |
| C26 | tests/test_live_scenarios_checks.py::test_a_command_beside_a_file_edit_leaves_the_order_unknown | reused, unchanged; passes at 06f45870 |
| C27 | tests/test_live_scenarios_checks.py::test_a_comment_in_code_ends_no_part_of_the_plan | reused, unchanged; passes at 06f45870 |
| C28 | tests/test_live_scenarios_checks.py::test_an_example_heading_in_code_is_no_fix[below-html] | can't fail before: shows behavior the change keeps; passes at 06f45870 |
| C29 | tests/test_live_scenarios_checks.py::test_a_right_guess_that_stayed_fails | reused, unchanged; passes at 06f45870 |
| C30 | tests/test_live_scenarios_checks.py::test_an_example_heading_in_code_is_no_fix[right-below-html] | can't fail before: added with the code, since C28's blank line ends the HTML and C28 passes with `html_block` on. `wfctl fault run` at 6e950d59 shows this one failing with `html_block` on; passes at 06f45870 |
| C31 | tests/test_live_scenarios_checks.py::test_an_agent_s_own_background_command_leaves_the_order_unknown | failed at 9d03d0f6: `assert False`, where `names('', [...])` got no note, for both rows; passes at 06f45870 |
| C32 | tests/test_live_scenarios_checks.py::test_an_example_heading_in_code_is_no_fix[after-a-deep-list] | failed at 9d03d0f6: `assert [True] == [False]`; passes at 06f45870 |

### Gaps

The analysis ran at afb15299, and again over the later fixes at 06f45870. It found no changed line or branch that no test takes. `wfctl fault run` at 6e950d59 also put eight faults in the changed code, one at a time, and the tests caught all eight.

### After the merge

PR #1473 merged into `main` on 2026-12-30 as 76d72445, from 734aaf6e.

1. The merge commit has the same files as 734aaf6e, so the evidence above holds for `main`. The live scenario tests pass on them (1,498 tests in the four files for the checks, the command line, the actions, and the runner).
2. The session for #1396 checked 734aaf6e on its own and reported that M1 to M5 are met. It ran 9,000 more made-up sessions with no BAD line, and compared 20,000 random plans. In the 10,422 where every block closes, the headings match Markdown exactly. It got the same 75 passes and 2 failures from its two test files. It ran no full `wfctl verify`.
3. The maintainer confirmed the exemption O10 claims, and decided that the warning about an agent's own background commands stays (C31). They accepted the limitations listed in the PR for this delivery only.
4. TR-011, TR-012, and the two wrong numbers in the design record move to the next PR for #1424.

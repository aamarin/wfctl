# Test plan: Correct the evidence procedure for the first evaluation

Route: no-spec
Depth: light

The change rewrites the procedure in `docs/architecture/scans/1304-evaluation.md` for #1305's first evaluation: the developer's own projects that nobody else wrote in and no AI helped with before 2023, in one run. It also changes the script that holds the same rules (`docs/architecture/scans/1371-evidence-rules/evidence_rules.py`), its tests (`tests/test_evidence_rules.py`), and the scan (`docs/architecture/scans/1371-evaluation.md`). The script takes made-up labels and returns results. #1304's draft rules and the corrected ones are two settings of the same script, so each rule can be turned off alone.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | de9ca8bd0c3d7ed2a84b7ebb4c0e5cf5092ac138 |
| narrow-first-version.md | 93a24175307ecaef6026192845a7c6e586b5c40f |
| preparation.md | 752185db94a6aa93947a97b31375ca9a976942b1 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. Documentation is exempt from a new behavioral test, but this plan claims no exemption, since #1371 asks for the check and a later tool can call the script. The failing tests are committed before the corrected rules.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC2, examples 1a and 1b | Everything from the run is deleted when private content is found, and when a permission is withdrawn | unit | planned | C1, C2 |
| O2 | AC4, examples 2a and 2b | A project whose commit names a human coauthor is never read, so neither example counts | unit | planned | C1, C2 |
| O3 | AC9, examples 3a and 3b | A coding claim needs code that shows the choice, so a comment can't stand in for it. Losing either record discards the run | unit | planned | C1, C2 |
| O4 | AC10, examples 4a to 4c | Nothing from the run counts after a permission is withdrawn, whether the source helped the choice or counted against it. Judgment is No before that too, because of the sign of an agent | unit | planned | C1, C2, C16 |
| O5 | AC11, examples 5 to 10 | Each combined example gives the listed judgment, coding, and evidence results | unit | planned | C1 |
| O6 | AC11, the seven statements | Each statement holds for every combination of the labels the test sweeps, over sequences of up to two events. It covers one run, since known limit 24 is about two | unit | planned | C4, C5 |
| O7 | AC12 | The draft's rules give the wrong result for each of the four problems | unit | planned | C2 |
| O8 | AC12 | Turning off any one of the 12 corrected rules makes a check fail | unit | planned | C3 |
| O9 | AC13, finding 3's results table | Every row still gives the report's results, apart from the three that the maintainer agreed to change from Yes to No | unit | planned | C6 |
| O10 | AC13, finding 6's six problems | None of the six comes back. For the ones about permission, the source isn't read | unit | planned | C7 |
| O11 | AC14 | Someone who didn't write the corrections works out every result from the text before seeing the expected ones, records each difference, and adds at least three examples that combine two or more rules. Each finding that would block has the five points the maintainer asked for, and the others are listed apart | walkthrough | planned | C10 |
| O12 | AC17 | The report lists each of known limits 13 to 22 as corrected, kept, or no longer applying, with a reason | walkthrough | planned | C11 |
| O13 | AC18 | The script reads no file, process, or network | unit | planned | C8 |
| O14 | AC19 | The maintainer approves the procedure for the first evaluation in a dated comment that names the commit | walkthrough | planned | C26 |
| O15 | issue #1371, "make the table part of the procedure", and AC5 | The procedure's tables and the script give the same answers: whose work a piece is, what counts, and what ends a run. Anything that says someone else wrote a piece leaves it out | unit | planned | C9, C17 |
| O16 | Procedure, step 7 | Words the developer wrote count for judgment and never for coding | unit | planned | C12 |
| O17 | Procedure, step 1's facts kept without storage | A source without storage stops supporting a choice when the run ends | unit | withdrawn (one permission now covers storage, and a source without it isn't read, which O21 covers) | — |
| O18 | Procedure, example 6 | Words found beside never-permitted content don't count until the developer says they give nothing away | unit | withdrawn (the content now discards the run, which O1 and O5 cover) | — |
| O19 | Known limit 17, examples 4a and 4b | An answer given after seeing a source rests on that source | unit | withdrawn (no answer outlives its source, since any loss discards the run) | — |
| O20 | AC1, "each refused", with step 1's "missing" answer | A label outside the listed values, or one that's left out, is refused with a message naming it, and never read as a permission | unit | planned | C13 |
| O21 | AC1 | Out of every combination of a source's labels, only the developer's own complete projects are read, with permission, with no other person's writing, and with no AI help before 2023 | unit | planned | C14, C20 |
| O22 | AC3 | After a run finishes, only the report and the skill stay. They can't be used until the deletion succeeds, and a failed final deletion discards the run | unit | planned | C18 |
| O23 | AC3 | After a crash, the next start deletes what's left before it reads anything | unit | planned | C19 |
| O24 | Step 3, "or may have" | A commit that names only the developer counts only for the part they name if they can't rule out that another person wrote some of it | unit | withdrawn (a project that another person wrote in, or may have, isn't read, which O21 covers) | — |
| O25 | Step 3, group 3 | Settling a conflict never credits a commit that doesn't name the developer | unit | withdrawn (nobody settles a conflict in the first evaluation, and C15 went with it. O15 covers the result) | — |
| O26 | Step 8, known limit 24 | A new run keeps nothing from the one before, and what that costs is shown | unit | planned | C16 |
| O27 | AC15 and AC16 | The report keeps the first evaluation apart from the skill's long-term goal, and lists the safeguards, what they can't detect, and each risk that's left | walkthrough | planned | C11 |
| O28 | AC18 | The scan lists every input the work used, and none is real history | walkthrough | planned | C11 |
| O29 | Procedure, step 7 | A preference needs one explicit, dated confirmation, and no text still asks for two | walkthrough | planned | C10 |
| O30 | AC6 | Work from the cutoff or later, or with no date, doesn't count. AI help with a project from before the cutoff, or doubt about it, leaves out the project whenever it's found | unit | planned | C1, C20, C21, C22 |
| O31 | AC7 | A choice found not to count after the run deletes the report and the skill. During the run, only that choice is left out | unit | planned | C23 |
| O32 | AC8 | The skill holds only confirmed preferences and descriptions the developer approved for any model. It names no other person, client, or employer, and says nothing private about one or about a project | walkthrough | planned | C10 |
| O33 | Procedure, steps 4, 5, and 7 | A claim covers only what the developer wrote or contributed, and another explanation stops a choice from counting | unit | planned | C24, C25 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: each example 1a to 10, and each added one, gives its listed judgment, coding, and evidence results | O1, O2, O3, O4, O5, O30 | yes |
| C2 | new: under the draft's rules, the listed examples give the wrong result and the controls that didn't change give the right one | O1, O2, O3, O4, O7 | |
| C3 | new: with each corrected rule turned off alone, a check fails | O8 | yes |
| C4 | new: the seven statements hold for every combination, and the sweep holds both choices that count and choices that don't | O6 | yes |
| C5 | new: the sweep can fail when a rule it covers is broken | O6 | |
| C6 | new: finding 3's rows change only where the maintainer agreed | O9 | yes |
| C7 | new: finding 6's six problems, with "not read" asserted for each one about permission | O10 | yes |
| C8 | new: the script imports only modules that do no input or output, and calls no `open`, `exec`, `eval`, or `__import__`. Three samples that break the rule are caught | O13 | |
| C9 | new: the tests read the table of whose work it is and the counting table from the procedure and compare every row with the script. A missing table, an unknown cell, or a combination no row covers fails | O15 | yes |
| C10 | walkthrough: a fresh-context subagent gets the corrected procedure and made-up cases, with no expected results | O11, O29, O32 | |
| C11 | walkthrough: read the report and the scan against the issue's criteria | O12, O27, O28 | |
| C12 | new: the added example where the message shows the choice and the code doesn't | O16 | |
| C13 | new: a misspelled, empty, missing, or wrongly typed label raises an error that names the label | O20 | |
| C14 | new: every combination of a source's labels, compared with the ones that may be read | O21 | yes |
| C16 | new: 4a and 4b count for nothing before the withdrawal. A new run without the source that held the sign has no trace of it | O4, O26 | yes |
| C17 | new: every row of the table of what ends a run, during the run and after it, compared with the script | O15 | yes |
| C18 | new: finishing deletes the evidence and leaves the results, and a failed final deletion discards the run | O22 | yes |
| C19 | new: after a crash, a start is refused until the cleanup is done | O23 | yes |
| C20 | new: a project isn't read when the developer says that AI helped, or isn't sure | O21, O30 | yes |
| C21 | new: AI help found during the run leaves out the whole project, even if the date already leaves out the change with the sign | O30 | yes |
| C22 | new: AI help found after the run deletes its results | O30 | |
| C23 | new: work found not to count after the run deletes its results | O31 | yes |
| C24 | new: a coding claim covers only the developer's piece, and a judgment claim only what they contributed | O33 | |
| C25 | new: a constraint, no alternative, or a choice that isn't independent stops it from counting | O33 | |
| C26 | walkthrough: read the approval on #1371 against the criterion | O14 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9 and C17: the tables' cells are matched exactly, so an unknown cell fails instead of being skipped. C8 checks the import list against samples that break it |
| P2 silence reads as success | C4 and C9: an empty sweep, a missing table, and an uncovered combination each fail |
| P3 presence stands in for the condition | C4: the sweep asserts both kinds of outcome occur, not only that it ran |
| P4 two components disagree | C9 and C17: the tables and the script are compared. C10 checks the rest of the text, which no test can |
| P5 gate trusts an input the actor can change | no: the script is a check on labels and gates nothing |
| P6 fallback inherits another's state | C16: a new run starts from nothing |
| P7 shipped step can't be invoked | no: no step or skill ships |
| P8 second host behaves like the first | no: plain Python with no shell |
| P9 install leaves state behind | no: nothing installs. C18 and C19 check what a run leaves, on labels |
| P10 hand-edited value crashes | C13 |
| P11 instructions contradict the code | C9, C17, and C10 |

## Escalations

- E1  Whether the corrected procedure is approved for the first evaluation. Decides: maintainer. Settled on 2026-12-29: approved at `ba5eee4a`, in https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671. The privacy decision and the test of an agent's session records stay prerequisites for real history.

## Assumptions

- The labels are right. Whether someone can recognize private content or a constraint in a real project is known limits 2 and 5.
- Deleting a run's folder deletes each copy, excerpt, note, and session record in it. The script has one label for all of them, and #1305's rehearsal tests the deletion on files.
- An agent's session records can be kept in the run's folder. Nobody has tested it (known limit 27).
- Step 7's threshold of three, the limit of one restart, and what the skill may say aren't in the script. The independent check covers them in the text.

## Completion criteria

- Each case marked `yes` fails on the draft's rules and passes on the corrected ones.
- Every other test case passes under the rules it names.
- C10 is recorded with every difference. Each run needs the maintainer's approval. A new material defect stops the work and goes to the maintainer.
- The full `wfctl verify` passes, and ruff and mypy pass on the script's folder, which the repository's commands don't cover.
- E1 is answered before the issue closes.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) O20 and C13 don't cover a label the caller leaves out, so a missing permission could read as granted.
- TR-002 (MAJOR) No case checks the copy, excerpts, and notes of a private part one by one, or limit 13's correction.
- TR-003 (MAJOR) No case has a human coauthor beside a sign of an agent, or beside "an agent wrote it", before a loss.
- TR-004 (MAJOR) No case covers a sign whose source expired, and O6 doesn't name the kinds of loss.
- TR-005 (MAJOR) No case covers a settled conflict whose source is then lost.
- TR-006 (MAJOR) Example 6's inputs lack the answer O18 requires, so O5 and O18 disagree.
- TR-007 (MAJOR) C7 doesn't assert "not read", and F6-4 has the same labels as example 1a.
- TR-008 (MAJOR) C10 leaves out the three added examples and doesn't keep the expected results from the checker.
- TR-009 (MAJOR) No case reads the scan's list of inputs, which is AC10's evidence.
- TR-010 (MAJOR) The change to one dated confirmation has no obligation.
- TR-011 (MINOR) Two of C12's examples already pass on the draft rules, and C13 doesn't test a rule.
- TR-012 (MINOR) O6 leaves out the exceptions in known limits 10 and 11.
- TR-013 (MINOR) O20 cites a rule that gives Unknown, not a refusal.
- TR-014 (MINOR) P1 leaves out C8, and nothing shows that C8 can fail.
- TR-015 (MINOR) C3 doesn't list the rules it turns off.

Reviewed: test-plan.md (planned part) 04f876cc1f69069d2688f8928bb284686870d8f7 on 2026-12-28T15:54Z

## Open clarifications

None.

## Implementation

Coverage: `uv run pytest -q tests/test_evidence_rules.py --cov=docs/architecture/scans/1371-evidence-rules --cov-branch --cov-report=term-missing` at ba5eee4a: 183 statements and 60 branches, all covered

### Case evidence

Every test is in `tests/test_evidence_rules.py`. The rules were narrowed four times, on 2026-12-28 and 2026-12-29. Each time, the failing tests were committed before the rules: 08b68c78, 53a7e69f, 46e67bd2, and 8ed67747. Each row names the latest of these commits where the test failed. The failures were replayed on 2026-12-29 from copies of those commits.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | test_each_example_gives_its_listed_result | failed at 46e67bd2: `assert ['evidence held'] == []` on 2a, and also on 2b, 7, 8, and 10. The other listed examples failed at 08b68c78; passes at ba5eee4a |
| C2 | test_the_draft_gets_the_four_reported_problems_wrong | can't fail before: it shows what the draft does; passes at ba5eee4a |
| C3 | test_turning_off_any_one_rule_breaks_something | failed at 8ed67747 for `ai_help_leaves_out_the_project`, and at the three earlier commits for each rule they added; passes at ba5eee4a |
| C4 | test_the_seven_statements_hold_for_every_combination | failed at 8ed67747: a statement's count of broken combinations wasn't 0; passes at ba5eee4a |
| C5 | test_the_sweep_can_fail | can't fail before: it shows that broken rules are caught; passes at ba5eee4a |
| C6 | test_finding_3s_results_change_only_where_the_maintainer_agreed | failed at 53a7e69f on the two rows where an agent wrote the work; passes at ba5eee4a |
| C7 | test_finding_6s_six_problems_stay_fixed | failed at 46e67bd2: `assert 'held' == 'not_read'`; passes at ba5eee4a |
| C8 | test_the_script_reads_nothing | can't fail before: the script never read anything; passes at ba5eee4a |
| C9 | test_the_table_of_whose_work_it_is_matches_the_script and test_the_procedures_counting_table_matches_the_script | failed at 46e67bd2 and 53a7e69f: the procedure's table and the script gave different rows; passes at ba5eee4a |
| C10 | walkthrough: `independent-check-7/`, with the results in `result.md`. The six earlier checks found blocking problems and are in the folders beside it | not rerun, because the maintainer said on 2026-12-29 that this version needs no further independent check, and only two lines of step 8 changed since, at 6baeb683, to match the maintainer's decision that everything supplied is assumed to have reached the model. The check at ba5eee4a covered 56 cases and 15 new ones, and found no broken requirement and no unclear rule that could cause harm. In H8, the checker gave two safe readings, and one is the expected result. Decides: maintainer |
| C11 | walkthrough: the report and `docs/architecture/scans/1371-evaluation.md`, read against the issue's criteria | ran at 6baeb683, against the issue as edited on 2026-12-29: every criterion has a row, preparation, isolation, and deletion name #1305, the three places the issue lists under "What was sent to a model" match it, limits 13 to 22 each have a reason, the safeguards list what they can't detect, five risks are left for the maintainer, and the inputs hold no real history. The agent that wrote the scan did this reading |
| C12 | test_each_example_gives_its_listed_result, for "the message shows it, and the code doesn't" | failed at 08b68c78: it gave coding a Yes; passes at ba5eee4a |
| C13 | test_a_label_the_procedure_doesnt_name_is_refused and test_a_label_left_out_is_refused | failed at 08b68c78: a discarded run could still finish. The refused labels themselves can't fail before; passes at ba5eee4a |
| C14 | test_only_a_complete_permitted_solo_project_is_read | failed at 8ed67747: projects with `helped` and `not_sure` were read; passes at ba5eee4a |
| C16 | test_agent_work_doesnt_count_even_before_the_loss and test_a_new_run_keeps_nothing_from_the_one_before | failed at 53a7e69f: judgment was True on 4a and 4b before the loss; passes at ba5eee4a |
| C17 | test_the_table_of_what_ends_a_run_matches_the_script | failed at 8ed67747: the procedure's table had no row for AI help; passes at ba5eee4a |
| C18 | test_finishing_leaves_only_the_report_and_the_skill and test_a_failed_final_deletion_discards_the_run | failed at 08b68c78 and 53a7e69f, in that order: the evidence was still held after the finish, and a failed deletion didn't discard the run; passes at ba5eee4a |
| C19 | test_after_a_crash_the_next_start_cleans_up_before_it_reads | failed at 08b68c78: the finish left evidence held; passes at ba5eee4a |
| C20 | test_a_project_that_ai_may_have_helped_with_isnt_read | failed at 8ed67747: `assert 'held' == 'not_read'`; passes at ba5eee4a |
| C21 | test_ai_help_found_during_the_run_leaves_out_the_whole_project | failed at 8ed67747 on all three signs; passes at ba5eee4a |
| C22 | test_ai_help_found_after_the_run_ends_its_results | can't fail before: 8ed67747 added the reason, and a finished run already discarded on it. In a copy of ba5eee4a with that behavior removed, it fails with `'finished' == 'discarded'`; passes at ba5eee4a |
| C23 | test_work_found_not_to_count_after_the_run_ends_its_results | failed at 46e67bd2: the run was still `finished` instead of `discarded`; passes at ba5eee4a |
| C24 | test_a_coding_claim_covers_only_the_developers_piece and test_a_judgment_claim_covers_only_what_the_developer_did | can't fail before: shows behavior the change keeps; passes at ba5eee4a |
| C25 | test_another_explanation_stops_a_choice_from_counting | can't fail before: shows behavior the change keeps; passes at ba5eee4a |
| C26 | walkthrough: https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671 | ran at 6baeb683: the comment is dated 2026-12-29, names `ba5eee4a`, and quotes the maintainer's approval from the working session. Two lines of step 8 changed since, as #1371 requires, and nothing else in steps 1 to 8 did |

### Tests added after the reviews

The security and code reviews on 2026-12-29 changed the script after ba5eee4a. These tests have no planned case. Coverage at ed00728d is 204 statements and 72 branches, all covered.

| Test | Evidence |
| --- | --- |
| test_ai_help_found_during_the_run_leaves_out_every_fork and test_a_project_and_its_forks_are_left_out_together | 5 failed with the new label and the old rules, in the working tree before e0ac5d2a; passes at 19e98817 |
| test_a_caller_cant_leave_out_how_a_deletion_went | 4 failed on the script from before ee6778a7; passes at 19e98817 |
| test_an_ai_sign_on_one_change_leaves_out_its_project | 4 failed at 5ad61ee5; passes at 19e98817 |
| test_a_choice_found_wrong_during_the_run_has_to_be_relabelled | failed at 5ad61ee5; passes at 19e98817 |
| test_contributions_that_disagree_are_refused | 2 failed at 5ad61ee5; passes at 19e98817 |
| test_only_true_or_false_says_how_a_deletion_went | 4 failed at 5ad61ee5; passes at 19e98817 |
| test_a_failed_deletion_stops_everything_in_every_order and test_a_failed_deletion_blocks_a_new_run_until_one_works | 19 failed at 6145a90a; passes at ed00728d |
| test_an_ai_sign_on_one_change_leaves_out_its_project, with the clean change in the fork | can't fail before: the rule already worked. 4 fail in a copy that compares the project's ID instead of its family; passes at ed00728d |
| test_a_yes_that_doesnt_say_what_they_contributed_counts_for_nothing, test_a_run_that_is_still_open_blocks_a_new_one, and test_stopping_an_interrupted_run_leaves_its_cleanup_to_the_next_start | can't fail before: they check rules that already worked. Each one fails in a copy with its rule removed; passes at 19e98817 |

e0ac5d2a and ee6778a7 each commit their tests and code together, although the testing policy asks for the failing test first. The later fixes follow the policy. The maintainer accepted those two on 2026-12-29, for these commits only.

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The last code review removed rules one at a time and found five that no test holds, although the script follows each one today. Finding 8 of the scan gives each one an owner, #1305 or #1438.

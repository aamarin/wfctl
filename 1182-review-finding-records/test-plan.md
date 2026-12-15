# Test plan: Review rounds record their findings

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | fb2218b0a4c3766cb6e2188b90b312b1f88479a8 |
| spec.md | adb1511408d3e386cc83c5979a411b639b8cd1fe |
| plan.md | 8530a935599ccec2cafe87c796a2a101af279409 |
| research.md | bbe596a6279d2c9d571a9c9dab426d070a6a83d1 |
| data-model.md | 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d |
| quickstart.md | d0da706a6daee112cdc2cde469eebf2aa5df4151 |
| contracts/round-records.md | 429964464bf963536eba867167b27a551d9ef0ea |
| issue #1182 | 6e83ae24399f34f21b48e073c6d76852c0251120 |
| docs/architecture/finding-records-beside-reports.md | bfa1aa83df44ba69853f61570b8b6918e81b8784 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/design/1182-round-records-follow-report.md | 437c95b544dca7a4c14c29945017ee9e42a4617a |
| docs/architecture/design/1182-undecided-findings-readiness-line.md | bbc2562f29d8e09eb2381a735f30de947cbcc01e |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so each case marked `yes` below is committed failing before its code. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, issue #1182 criterion 1 | Every finding in a plan review report has an entry with its ID, priority, and status, at every priority | integration | planned | C1, C2 |
| O2 | FR-001, FR-012 | The same holds for a testing review report, and `escalated` is accepted there and refused for a plan review | integration | planned | C3, C4 |
| O22 | FR-010, FR-012 | A fix names a commit on the branch or a checked `doc` identity, and each other disposition needs the evidence kind it needs today | integration | planned | C33, C34 |
| O23 | FR-011 | `test-plan.md` is identified by its planned part, for both reviews | integration | planned | C35, C36 |
| O24 | spec edge cases | Recording over a round file that doesn't parse is refused by name and leaves its bytes unchanged | integration | planned | C37 |
| O25 | FR-005, contracts/round-records.md | The command exits 1 with one `✗` line per problem on an unreadable or missing report, and writes nothing | integration | planned | C38 |
| O26 | FR-014, FR-015, research.md R4 | Each pass gets its own round when some rounds are unrecorded | integration | planned | C39 |
| O27 | SC-005 | The shipped reader reads the stored reports, apart from the known exceptions | walkthrough | planned | C40 |
| O28 | FR-020 | The group totals count each ID once as undecided or fixed, by its latest recorded round, in both directions | integration | planned | C41, C45 |
| O29 | FR-011 | A fix to a file no reviewed row names is stored when its identity is current, and refused when it isn't | integration | planned | C43 |
| O30 | plan.md § Measurement, research.md R4 | A readable round wins over a damaged one in the same window | integration | planned | C44 |
| O3 | FR-003, issue #1182 scope | A finding the table leaves out has no disposition and isn't given one | integration | planned | C1, C5 |
| O4 | FR-002 | The command refuses both or neither of a group and `--report`, and `--run` with `--report`; the group form is unchanged | integration | planned | C6, C7 |
| O5 | FR-004 | An unknown ID and a doubled entry are each refused by name, and nothing is written | integration | planned | C8 |
| O6 | FR-005, spec edge cases | Each unreadable report form is refused with its line, and nothing is written | unit | planned | C9, C10, C11 |
| O7 | FR-006 | The same report updates its round, and a changed report starts the next | integration | planned | C12 |
| O8 | FR-007 | A second table keeps the decisions it doesn't mention and replaces the one it does | integration | planned | C13 |
| O9 | FR-008, issue #1182 criterion 2 | A repeated MAJOR links to the latest earlier round and has no disposition, even when the earlier round decided it | integration | planned | C14, C15 |
| O10 | FR-009 | A `same_as` link to an earlier ID, or to one in this round, is stored, and the earlier round wins when both have it. A loop, a self link, a link on a repeated ID, an unknown ID, and the other review's ID are refused | integration | planned | C16 |
| O11 | FR-010, FR-011, issue #1182 criterion 3 | A plan fix stores the plan's new identity under `doc` with no commit | integration | planned | C17 |
| O12 | FR-010, FR-011 | A stale identity, the reviewed identity, a ref with no identity, and a file outside the spec folder are refused; an identity already stored for the finding is kept | integration | planned | C18, C19 |
| O13 | FR-013 | A security finding's summary, ref, rule, and commits are withheld while the trunk hasn't opted in, across linked rounds and re-recording, and a plan fix to one records as `applied` with the kind alone | integration | planned | C20, C21, C42 |
| O14 | FR-014, issue #1182 criterion 4, spec edge cases | Measurement counts a round's findings raised, repeated, fixed, undecided, and by disposition, and still does after the report is overwritten | integration | planned | C22 |
| O15 | FR-015, issue #1182 criterion 4 | An unrecorded round and an unreadable file each read as unavailable, never 0 | integration | planned | C23, C24 |
| O16 | FR-016 | No summary or evidence ref from a round file reaches the published records | integration | planned | C25 |
| O17 | FR-017, issue #1182 criterion 5 | Status names the open MAJORs with no disposition, including while the pass is done, and when the latest round belongs to an earlier report | integration | planned | C26, C27 |
| O18 | FR-018 | The report changes no state, next command, or `attention` | integration | planned | C28 |
| O19 | FR-019, issue #1182 criterion 6 | Following the installed instructions through one round and one revise run records both, on both routes | walkthrough | planned | C29, C30 |
| O20 | spec edge cases | A report with no findings is recorded as 0 findings, which differs from unrecorded | integration | planned | C31 |
| O21 | FR-014 | Code review records still measure as they did | integration | reused | C32 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a plan review report with a BLOCKER, MAJOR, and MINOR, recorded with only the BLOCKER decided, has three entries | O1, O3 | yes |
| C2 | new: reconciling a report with a record that lacks one entry names the missing finding | O1 | yes |
| C3 | new: a testing review report's findings are recorded with the priority and status from their headings | O2 | yes |
| C4 | new: `escalated` is stored for a testing review finding and refused for a plan review one | O2 | yes |
| C5 | new: an empty table leaves every finding with no disposition field | O3 | yes |
| C6 | new: a group with `--report`, neither, and `--run` with `--report` are each refused | O4 | yes |
| C7 | tests/test_findings.py, the existing group tests | O4 | |
| C8 | new: an unknown ID and two entries for one ID are refused, and no file is written | O5 | yes |
| C9 | new: a combined heading, a doubled ID, and a missing priority or status are refused by line | O6 | yes |
| C10 | new: a report with no `## Findings`, one whose review didn't run, and one whose counts disagree are refused | O6 | yes |
| C11 | new: a finding heading in a fenced block isn't a finding, and `Status: fixed in 6c67500` reads as fixed | O6 | yes |
| C12 | new: recording the same report twice leaves one file, and a changed report adds 002 | O7 | yes |
| C13 | new: a second table keeps an earlier decision and replaces the one it names | O8 | yes |
| C14 | new: a MAJOR repeated over three rounds with no decision links to the latest earlier round each time and is undecided in all three | O9 | yes |
| C15 | new: a finding deferred in round 1 is undecided in round 2 | O9 | yes |
| C16 | new: `same_as` links a new ID to an earlier one and to one in the same round, and to the earlier round when both have the ID, and each of the five bad links is refused | O10 | yes |
| C17 | new: a plan edit's identity is stored as evidence with no commit | O11 | yes |
| C18 | new: a stale identity, the reviewed one, a ref with no identity, and a path outside the spec folder (`../`, absolute, and a symlink) are refused | O12 | yes |
| C19 | new: re-recording a round after a later plan edit keeps the stored identity | O12 | yes |
| C20 | new: a security finding's details are refused while the trunk hasn't opted in, including when the branch opts itself in and when the trunk can't be read, and stored once the trunk has | O13 | yes |
| C21 | new: a mark left out of a later table, and a link from a later round, still withhold | O13 | yes |
| C22 | new: measurement counts two recorded rounds by status, repeat, and disposition, with round 1's report overwritten, a `fixed` MAJOR that has no disposition, and a custom group named `testing-review` counted apart | O14 | yes |
| C23 | new: a plan pass and a testing pass with no round file read as unavailable with `not-recorded` | O15 | yes |
| C24 | new: a round file that is empty, truncated, or holds a wrong type, an unknown status, or an unknown disposition reads as unavailable, including after an earlier collection stored it | O15 | yes |
| C25 | new: a summary and an evidence ref are absent from the records file | O16 | yes |
| C26 | new: status names an open MAJOR with no disposition while the pass reads done, and doesn't name a `fixed` one | O17 | yes |
| C27 | new: the line reads unmet with no round file, an unreadable one, or one for an earlier report where the MAJOR was decided; met once decided; and n/a with no report. The unmet reading is the same before the pass is done | O17 | yes |
| C28 | new: the steps, next command, and `attention` are the same with and without an undecided MAJOR | O18 | |
| C29 | new: each instruction file names the command with options the CLI accepts, at both recording points, and its `allowed-tools` grants it | O19 | yes |
| C30 | walkthrough: follow the installed `/plan-review` through one round and one revise run, and the design passes' testing review step, on a fixture feature | O19 | |
| C31 | new: a report with no findings records a file with an empty list, and measures as 0 raised | O20 | yes |
| C32 | tests/test_findings_measure.py, with `test_a_plan_pass_has_no_run_folder_to_read` changed to expect `not-recorded` and the code review tests reused | O21 | |
| C33 | new: `applied` with neither a commit nor `doc`, `applied` with a commit off the branch, and `deferred` with no issue are refused | O22 | yes |
| C34 | new: a fix that names a commit on the branch is stored | O22 | yes |
| C35 | new: a testing review fix stores the planned part's identity after an edit above `Assessment`, and is refused when only `Assessment` changed. The identity equals the one the testing review skill's own command prints | O23 | yes |
| C36 | new: a plan review fix citing an unchanged `test-plan.md` is refused | O23 | yes |
| C37 | new: recording over an empty, a truncated, and a wrongly typed round file is refused by name, with the file unchanged | O24 | yes |
| C38 | new: the command on an unreadable and a missing report exits 1 with a line per problem and leaves no file | O25 | yes |
| C39 | new: an unrecorded pass followed by a recorded one each get their own reading | O26 | yes |
| C40 | walkthrough: run the shipped reader over every stored report and record each refusal | O27 | |
| C41 | new: a MAJOR undecided in round 1 and decided in round 2 adds nothing to the group's undecided total | O28 | yes |
| C43 | new: a fix citing `contracts/cli.md`, which the report doesn't list, is stored with its current identity and refused with a stale one | O29 | yes |
| C44 | new: a damaged round file modified inside a recorded pass's window leaves that pass reading the recorded round | O30 | yes |
| C45 | new: a MAJOR decided in round 1 and carried open with no decision in round 2 counts once as undecided, and one carried `fixed` through rounds 2 and 3 counts once as fixed | O28 | yes |
| C42 | new: while withheld, a plan fix to a security finding is stored as `applied` with kind `doc` and no ref, and a stale identity is still refused | O13 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9, C11, C18 |
| P2 silence reads as success | C5, C10, C23 |
| P3 presence stands in for the condition | C24, C31 |
| P4 two components disagree | C2, C26: the recorder and status read the report with one parser. C35: wfctl and the skill's command give one identity |
| P5 a gate trusts the gated actor's input | C20: a branch that opts itself in still withholds |
| P6 a fallback inherits another's state | C15, C27, C39 |
| P7 a shipped step can't be invoked | C29, C30 |
| P8 second host behaves like the first | no: one Python command, with no shell or host branch |
| P9 install leaves state behind | no: nothing new is installed, only existing files change |
| P10 hand-edited value crashes | C24, C27, C37 |
| P11 instructions contradict the code | C29, C30 |

## Escalations

- E1  The issue leaves the record file's name and location to the maintainer. Decides: maintainer. Held: the plan uses FR-006's path, `findings/<review>/<NNN>.json`, and the PR body asks.

## Assumptions

- Future reviewers write the report forms C40 finds in the stored reports.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was committed failing first.
- The reused tests in C7 and C32 pass, and so do `uv run wfctl verify` and `uv run wfctl doctor`.
- The walkthrough in C30 ran on a tree installed from this branch.

## Assessment

Verdict: gaps

- TR-025 (MINOR) C44 does not say that the damaged file's time is later than the recorded round's.

Reviewed: test-plan.md (planned part) e4054f37a478d4ebb275cf79fe1d38e9efec8cc9 on 2026-12-15T04:20Z

## Open clarifications

- E1 answered: the maintainer: keep `findings/<review>/<round>.json` in the spec folder (in the #1182 session, reviewing PR #1225, 2026-12-15)
- C29 answered: the maintainer: accept the test-order exception for this delivery after a demonstration that the assertion detects the missing permission (in the #1182 session, reviewing PR #1225, 2026-12-15)

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing` on the tests below, read against the changed lines

### Case evidence

A `KeyError` or a missing round file at 9f362b0b or 6b7603c3 means the code recorded or counted nothing, which is the behavior the test expects.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_rounds.py::test_every_finding_has_an_entry_when_only_one_was_decided | failed at 9f362b0b: `AssertionError: assert [] == [('PR-001', '...nor', 'open')]`; passes at 0930a953 |
| C2 | tests/test_rounds.py::test_reconciling_names_the_finding_whose_entry_is_gone | failed at 9f362b0b: `FileNotFoundError: [Errno 2] No such file or directory: '.../findings/plan-review/001.json'`; passes at 0930a953 |
| C3 | tests/test_rounds.py::test_a_testing_report_is_read_from_its_headings | failed at 9f362b0b: `AssertionError: assert [] == [('TR-001', '...or', 'fixed')]`; passes at 0930a953 |
| C4 | tests/test_rounds.py::test_only_a_testing_finding_can_be_escalated | failed at 9f362b0b: `KeyError: 'TR-001'`; passes at 0930a953 |
| C5 | tests/test_rounds.py::test_an_empty_table_gives_no_finding_a_disposition | failed at 9f362b0b: `AssertionError: assert 0 == 3`; passes at 0930a953 |
| C6 | tests/test_rounds.py::test_the_command_records_a_round_and_says_what_is_undecided | failed at 9f362b0b: `AssertionError: Usage: root review findings [OPTIONS] {group}`; passes at 0930a953 |
| C6 | tests/test_rounds.py::test_the_command_takes_a_group_or_a_report | failed at 9f362b0b: `assert (2 == 1)`; passes at 0930a953 |
| C7 | tests/test_findings.py, the existing group tests | reused, unchanged; passes at 0930a953 |
| C8 | tests/test_rounds.py::test_an_unknown_id_and_a_doubled_one_are_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C9 | tests/test_rounds.py::test_a_finding_wfctl_cant_read_is_refused_by_line | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C9 | tests/test_rounds.py::test_a_doubled_id_is_refused_by_line | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C9 | tests/test_rounds.py::test_a_testing_heading_wfctl_cant_read_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C10 | tests/test_rounds.py::test_a_report_that_holds_no_whole_review_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C11 | tests/test_rounds.py::test_a_fenced_heading_is_an_example_and_status_is_its_first_word | failed at 9f362b0b: `AssertionError: assert [] == [Reported(id=...atus='fixed')]`; passes at 0930a953 |
| C12 | tests/test_rounds.py::test_the_report_decides_the_round | failed at 9f362b0b: `FileNotFoundError: [Errno 2] No such file or directory: '.../findings/plan-review/001.json'`; passes at 0930a953 |
| C13 | tests/test_rounds.py::test_a_second_table_keeps_what_it_doesnt_mention | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C14 | tests/test_rounds.py::test_a_finding_repeated_with_no_decision_links_back_every_time | failed at 9f362b0b: `KeyError: 'PR-002'`; passes at 0930a953 |
| C15 | tests/test_rounds.py::test_an_earlier_decision_isnt_carried_into_the_next_round | failed at 9f362b0b: `KeyError: 'PR-002'`; passes at 0930a953 |
| C16 | tests/test_rounds.py::test_same_as_links_to_an_earlier_round_first_and_then_this_one | failed at 9f362b0b: `KeyError: 'PR-008'`; passes at 0930a953 |
| C16 | tests/test_rounds.py::test_a_link_that_cant_hold_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C16 | tests/test_rounds.py::test_a_loop_through_a_kept_decision_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C17 | tests/test_rounds.py::test_a_plan_fix_cites_the_plans_new_identity | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C18 | tests/test_rounds.py::test_a_ref_that_isnt_the_fixed_file_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C19 | tests/test_rounds.py::test_an_identity_already_stored_survives_a_later_plan_edit | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C20 | tests/test_rounds.py::test_a_security_findings_details_are_refused_until_the_trunk_opts_in | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C20 | tests/test_rounds.py::test_an_opted_in_trunk_stores_the_details | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C21 | tests/test_rounds.py::test_a_security_mark_holds_across_tables_and_rounds | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C21 | tests/test_rounds.py::test_a_mark_reaches_a_decision_this_round_already_stored | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C22 | tests/test_rounds_measure.py::test_each_rounds_findings_are_counted_by_what_became_of_them | failed at 6b7603c3: `AssertionError: assert {'availabilit...o-run-folder'} == {'availabilit...inct': 3, ...}`; passes at 0930a953 |
| C22 | tests/test_rounds_measure.py::test_a_security_finding_in_a_round_counts_under_no_slot | failed at 6b7603c3: `AssertionError: assert {'per_run': {...per_slot': {}} == {'per_run': {...per_slot': {}}`; passes at 0930a953 |
| C22 | tests/test_rounds_measure.py::test_the_report_shows_each_round_once_one_is_recorded | failed at 6b7603c3: `AssertionError: assert '\| plan 1 \| unavailable \| unavailable \| unavailable \| unavailable \| not-recorded `; passes at 0930a953 |
| C22 | tests/test_rounds_measure.py::test_a_collection_reads_the_branchs_own_rounds | failed at 6b7603c3: `KeyError: 'plan-review.md'`; passes at 0930a953 |
| C23 | tests/test_rounds_measure.py::test_a_pass_nobody_recorded_is_unavailable | failed at 6b7603c3: `AssertionError: assert {'plan 1': {'...-run-folder'}} == {'plan 1': {'...ot-recorded'}}`; passes at 0930a953 |
| C23 | tests/test_rounds_measure.py::test_the_report_shows_each_round_once_one_is_recorded | failed at 6b7603c3: `AssertionError: assert '\| plan 1 \| unavailable \| unavailable \| unavailable \| unavailable \| not-recorded `; passes at 0930a953 |
| C24 | tests/test_rounds_measure.py::test_a_round_file_that_cant_be_read_is_unavailable | failed at 6b7603c3: `KeyError: 'raised'`; passes at 0930a953 |
| C25 | tests/test_rounds_measure.py::test_a_summary_and_a_ref_never_reach_the_records | failed at 6b7603c3: `assert 'plan-review.md/001/PR-001' in '{"format": "measure-records 2", "skipped": {}}\n{"end": null, "id": "re`; passes at 0930a953 |
| C26 | tests/test_rounds_status.py::test_an_undecided_major_is_named_while_the_pass_reads_done | failed at 6b7603c3: `AssertionError: assert ('missing', '') == ('unmet', '1 ...tion: PR-002')`; passes at 0930a953 |
| C26 | tests/test_status_facts.py and tests/test_report_verbs.py, the tests that list the readiness lines | reused, changed for O17: four lines became five; passes at 0930a953 |
| C27 | tests/test_rounds_status.py::test_the_line_follows_the_report_and_its_round | failed at 6b7603c3: `AssertionError: assert ('missing', '') == ('unmet', '1 ...tion: PR-002')`; passes at 0930a953 |
| C27 | tests/test_rounds_status.py::test_the_line_reads_the_same_before_the_pass_is_done | failed at 6b7603c3: `AssertionError: assert ('missing', '') == ('unmet', '1 ...tion: PR-002')`; passes at 0930a953 |
| C27 | tests/test_rounds_status.py::test_a_branch_with_no_spec_folder_has_nothing_to_decide | failed at 6b7603c3: `AssertionError: assert ('missing', '') == ('n/a', 'no p...eview report')`; passes at 0930a953 |
| C28 | tests/test_rounds_status.py::test_an_undecided_major_holds_nothing | can't fail before: shows behavior the change keeps; passes at 0930a953 |
| C29 | tests/test_rounds_skill.py::test_each_file_names_the_command_with_options_it_takes | failed at 980efa55: `AssertionError: assert set() == {'plan-review...sting-review'}`; passes at 0930a953 |
| C29 | tests/test_rounds_skill.py::test_each_file_says_to_record_at_both_points | failed at 980efa55: `assert 'Once the review finishes' in "--- description: Review the feature's plan.md against its spec and desig`; passes at 0930a953 |
| C29 | tests/test_rounds_skill.py::test_the_recording_command_is_granted | no failure about the behavior before a43cac7c: `TypeError: 'module' object is not callable`, from a wrong import in the test. test_plan_review_skill.py's grant test failed on the same missing grant at 980efa55: `AssertionError: ['Bash(wfctl review findings*)']`; escalated: the grant check for design-passes was never seen failing on its assertion. Decides: maintainer; passes at 0930a953 |
| C29 | tests/test_rounds_skill.py::test_the_revise_mode_points_to_the_recording_step | failed at 980efa55: `assert "## Record each round's findings" in "---\ndescription: Review the feature's plan.md against its spec a`; passes at 0930a953 |
| C29 | tests/test_rounds_skill.py::test_the_method_leaves_recording_to_whoever_invoked_it | failed at 980efa55: `assert 'whoever invoked the review records' in "--- name: plan-review description: 'Review the technical plan `; passes at 0930a953 |
| C30 | walkthrough: the installed `/plan-review` and design passes step 4, on two fixture features | ran at 6b011996: two agents that weren't told recording was under test recorded every round. The `/plan-review` agent recorded both reports after the review, then PR-001 as `applied` with plan.md's new identity in the revise run. The design passes agent recorded round 1, its fix, and round 2 after the reassessment. The files hold every finding the reports did. Not shown: `/plan-review` overwriting a report it had recorded, since no third run happened. The three unclear spots they named were reworded in 777aa005, and the walkthrough wasn't repeated |
| C31 | tests/test_rounds.py::test_a_report_with_no_findings_is_recorded_as_none | failed at 9f362b0b: `FileNotFoundError: [Errno 2] No such file or directory: '.../findings/plan-review/001.json'`; passes at 0930a953 |
| C31 | tests/test_rounds_measure.py::test_a_round_with_no_findings_measures_as_none_raised | failed at 6b7603c3: `KeyError: 'raised'`; passes at 0930a953 |
| C32 | tests/test_findings_measure.py, the code review tests | reused, unchanged; passes at 0930a953 |
| C32 | tests/test_findings_measure.py::test_a_plan_pass_nobody_recorded_is_unavailable | reused, changed for O15: expected reason `no-run-folder` became `not-recorded`; passes at 0930a953 |
| C33 | tests/test_rounds.py::test_a_fix_nobody_can_trace_is_refused | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C34 | tests/test_rounds.py::test_a_fix_can_name_a_commit | failed at 9f362b0b: `KeyError: 'PR-001'`; passes at 0930a953 |
| C35 | tests/test_rounds.py::test_a_test_plan_fix_is_identified_by_its_planned_part | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C36 | tests/test_rounds.py::test_a_plan_review_fix_cant_cite_an_unchanged_test_plan | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C37 | tests/test_rounds.py::test_a_damaged_round_file_is_refused_and_left_alone | failed at 9f362b0b: `FileNotFoundError: [Errno 2] No such file or directory: '.../findings/plan-review/001.json'`; passes at 0930a953 |
| C38 | tests/test_rounds.py::test_the_command_names_every_problem_and_writes_nothing | failed at 9f362b0b: `assert (2 == 1)`; passes at 0930a953 |
| C39 | tests/test_rounds_measure.py::test_a_round_belongs_to_the_pass_before_it_was_recorded | failed at 6b7603c3: `AssertionError: assert {'availabilit...o-run-folder'} == {'availabilit...not-recorded'}`; passes at 0930a953 |
| C40 | walkthrough: the shipped reader over every stored report | ran at 0930a953: 88 of 93 reports read (71 plan reviews, 22 testing reviews). It refused four plan reviews whose own MINOR count is wrong (266, 571, 628, 649), and 814's `### PR-001 to PR-012` heading |
| C41 | tests/test_rounds_measure.py::test_a_finding_decided_in_a_later_round_isnt_undecided_in_the_total | failed at 6b7603c3: `KeyError: 'plan-review.md'`; passes at 0930a953 |
| C42 | tests/test_rounds.py::test_a_plan_fix_to_a_security_finding_stores_only_its_kind | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C43 | tests/test_rounds.py::test_a_fix_to_a_file_no_row_names_needs_only_its_current_identity | failed at 9f362b0b: `Failed: DID NOT RAISE FindingsRefused`; passes at 0930a953 |
| C44 | tests/test_rounds_measure.py::test_a_readable_round_wins_over_a_damaged_one_in_the_same_window | failed at 6b7603c3: `KeyError: 'round'`; passes at 0930a953 |
| C45 | tests/test_rounds_measure.py::test_the_total_counts_a_finding_once_by_its_latest_round | failed at 6b7603c3: `KeyError: 'plan-review.md'`; passes at 0930a953 |
| C46 | tests/test_rounds.py::test_a_damaged_round_file_is_refused_and_left_alone[an edited entry], for O24 | can't fail before: the gap analysis added it after the code was committed; passes at 0930a953 |
| C47 | tests/test_rounds.py::test_a_test_plan_with_no_later_section_is_all_planned, for O23 | can't fail before: the gap analysis added it after the code was committed; passes at 0930a953 |
| C48 | tests/test_rounds.py::test_a_file_name_the_system_cant_look_up_is_refused, for O12 | can't fail before: the gap analysis added it after the code was committed; passes at 0930a953 |
| C49 | tests/test_rounds_skill.py::test_the_table_is_written_where_wfctl_pushes_nothing, for O13 | failed at 894fd272: `assert '<state dir>' not in ...`; added for a security review finding; passes at 96c92805 |
| C50 | tests/test_rounds.py::test_a_plan_report_without_one_readable_count_is_refused, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C50 | tests/test_rounds.py::test_a_plan_report_with_no_summary_is_refused, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C51 | tests/test_rounds.py::test_a_testing_finding_in_another_form_is_refused_by_line, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C51 | tests/test_rounds.py::test_a_finding_below_another_section_is_refused, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C52 | tests/test_rounds.py::test_a_fence_that_never_closes_is_refused, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C52 | tests/test_rounds.py::test_a_fence_line_with_an_info_string_closes_nothing, for O6 | failed at 9861259c: `AssertionError: assert ['TR-001'] == ['TR-001', 'TR-002']`; added for a code review finding; passes at 3dfe7e72 |
| C53 | tests/test_rounds.py::test_a_hyphenated_status_isnt_read_as_its_first_word, for O6 | failed at 9861259c: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 3dfe7e72 |
| C54 | tests/test_rounds.py::test_the_shipped_example_report_can_be_recorded, for O6 | failed at 9861259c: `FindingsRefused: plan-review.md says MAJOR: 2, and lists 1 open` for the plan review example; the testing review example could be read already; added for a code review finding; passes at 92af8c06 |
| C55 | tests/test_rounds.py::test_a_stored_test_plan_fix_survives_the_next_testing_review, for O12 | failed at 9861259c: `FindingsRefused: PR-001: 77ad4b85... is the test-plan.md the review read`; added for a code review finding; passes at 26abbc37 |
| C56 | tests/test_rounds_measure.py::test_a_finding_raised_again_under_a_new_id_counts_once, for O28 | failed at 9861259c: `assert (1, 0, 1) == (1, 0, 0)`; added for a code review finding; passes at 4af7fb0a |
| C57 | tests/test_rounds_measure.py::test_a_fixed_security_finding_isnt_raised_again, for O14 | failed at 9861259c: `AssertionError: assert {'plan-review...view.md/3': 1} == {'plan-review.md/1': 1}`; added for a code review finding; passes at 95b7a6f7 |
| C51 | tests/test_rounds.py::test_a_finding_that_mentions_another_is_still_read, for O6 | can't fail before: shows behavior the fix keeps; passes at 3dfe7e72 |
| C56 | tests/test_rounds_measure.py::test_a_rejected_duplicate_leaves_the_original_undecided, for O28 | can't fail before: shows behavior the fix keeps; passes at 4af7fb0a |
| C4 | tests/test_rounds.py::test_only_a_testing_finding_can_be_escalated, for O2 | changed for a code review finding: it now checks the refusal's wording, and failed at 9861259c; passes at 1baadb3d |
| C58 | tests/test_rounds.py::test_an_identity_stored_unchecked_doesnt_show_a_fix, for O12 | failed at fa295513: `Failed: DID NOT RAISE FindingsRefused`; added for a security review finding; passes at bd420030 |
| C59 | tests/test_rounds.py::test_a_withheld_fix_recorded_again_says_to_leave_it_out, for O12 | failed at fa295513: `AssertionError: assert 'leave PR-001 out of the table' in ...`; added for a security review finding; passes at 97546a38 |
| C60 | tests/test_rounds.py::test_a_finding_wfctl_has_no_entry_for_is_refused_in_any_form, for O6 | failed at 74b2cb86 for six of its eight forms: `Failed: DID NOT RAISE FindingsRefused`; the table row and the plain line were refused already; added for a code review finding; passes at b11524f9 |
| C61 | tests/test_rounds.py::test_a_fixed_plan_finding_in_another_form_is_refused, for O6 | failed at 74b2cb86: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at b11524f9 |
| C51 | tests/test_rounds.py::test_a_finding_that_mentions_another_is_still_read, for O6 | changed for a code review finding: the case with a listed ID and its priority failed at 74b2cb86: `FindingsRefused: testing-review.md line 14`; the other two can't fail before; passes at b11524f9 |
| C62 | tests/test_rounds_measure.py::test_a_damaged_round_doesnt_split_a_finding_in_two, for O28 | failed at 74b2cb86: `assert (0, 1) == (0, 0)`; added for a code review finding; passes at 7c26eb05 |
| C62 | tests/test_rounds_measure.py::test_a_confirmed_finding_counts_once_across_a_damaged_round, for O28 | failed at 74b2cb86: `assert 2 == 1`; added for a code review finding; passes at 7c26eb05 |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran at b11524f9: 92 of 97 reports read, with the same answer as the reader before it on every report |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran again at 3dfe7e72: 91 of 96 reports read. It refused the same five as before and no others |
| C60 | tests/test_rounds.py::test_a_finding_wfctl_has_no_entry_for_is_refused_in_any_form, for O6 | changed for a security review finding: five more forms, which failed at 44631b22: `Failed: DID NOT RAISE FindingsRefused`; passes at 3342713b |
| C51 | tests/test_rounds.py::test_a_finding_that_mentions_another_is_still_read, for O6 | changed for a security review finding: the case naming an ID no heading gives was removed, since such a report is now refused, and a case with a longer word was added; can't fail before; passes at 3342713b |
| C63 | tests/test_rounds_skill.py::test_the_command_says_a_rejections_check_is_pushed, for O13 | failed at ba341f48: `assert 'stays only in the handoff line' not in ...`; added for a security review finding; passes at 8ef77773 |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran at 3342713b: 96 of 101 reports read, the same 96 as the reader before it, and it refused the same five |
| C60 | tests/test_rounds.py::test_a_finding_wfctl_has_no_entry_for_is_refused_in_any_form, for O6 | changed for a code review finding: three more spellings of the ID, which failed at aaeb59c6: `Failed: DID NOT RAISE FindingsRefused`; passes at 843c7a93 |
| C64 | tests/test_rounds.py::test_a_repeats_link_can_name_a_finding_the_report_dropped, for O6 | failed at aaeb59c6: `FindingsRefused: plan-review.md line 20 names PR-001`; added for a code review finding; passes at 843c7a93 |
| C29 | tests/test_rounds_skill.py::test_the_command_says_to_write_the_record_and_the_handoff | can't fail before: added after 7e7fa983 for a code review finding; passes at 8dd03259 |
| C63 | tests/test_rounds_skill.py::test_the_command_says_the_handoff_is_pushed_too, for O13 | failed at 8dd03259: `assert 'in the handoff line, which \`wfctl store state\` pushes' in ...`; added for a code review finding; passes at befeb0a8 |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran at 843c7a93: the same 96 of 101 reports read |
| C29 | tests/test_rounds_skill.py::test_the_recording_command_is_granted, for O19 | `wfctl fault run` at 60275299 removed the permission from each file in turn, and the test's assertion failed both times: F1 removed it from design-passes and failed `[design-passes]`, and F2 removed it from plan-review.md and failed `[plan-review]`. 2 killed, 0 survived |
| C30 | walkthrough: the installed `/plan-review` and design passes step 4, on two fixture features, for O19 | ran again at 60275299, since the wording changed after 6b011996: two agents that weren't told recording was under test recorded every round. The `/plan-review` agent ran it three times. It recorded round 001 of both reports, added its decisions in the revise run, and recorded round 002 after the reviewers overwrote both reports. The design passes agent recorded round 001, its fix, and round 002 after the reassessment. All six round files hold every finding in their reports, repeated findings link to round 001, and a finding nobody decided has no disposition. Every table went to a scratch file outside the pushed folders |
| C65 | tests/test_rounds.py::test_a_test_plan_fix_needs_the_identity_a_review_read and test_a_plan_fix_needs_the_identity_the_review_read, for O12 | failed at 8de21f11: `Failed: DID NOT RAISE FindingsRefused`; added for a PR review finding; passes at 600c7bcd |
| C65 | tests/test_rounds.py::test_a_test_plan_the_review_found_absent_can_be_the_fix, for O12 | can't fail before: shows behavior the fix keeps; passes at 600c7bcd |
| C35, C59 | tests/test_rounds.py::test_a_test_plan_with_no_later_section_is_all_planned and test_a_withheld_fix_recorded_again_says_to_leave_it_out | changed for C65: each fixture now lists the planned part the testing review read; passes at 600c7bcd |
| C67 | tests/test_rounds.py::test_two_recordings_at_once_keep_both_decisions, for O1 | failed at 8de21f11, where the second write dropped the first decision; added for a PR review finding; passes at dbcad7f6 |
| C66 | tests/test_rounds.py::test_a_stored_decision_wfctl_cant_trust_is_refused | failed at 8de21f11 for all four cases; added for a PR review finding; passes at 757af1c9 |
| C24 | tests/test_rounds_measure.py::test_a_round_file_that_cant_be_read_is_unavailable | changed for a PR review finding: a round with no format and one with two entries for a finding, which both failed at 8de21f11 as `measured`; passes at 757af1c9 |
| C68 | tests/test_rounds.py::test_a_status_with_more_than_its_word_isnt_read_as_fixed, for O6 | failed at 8de21f11 for all six cases; added for a PR review finding; passes at 1fe239cb |
| C68 | tests/test_rounds.py::test_a_status_can_still_be_followed_by_words_or_space, for O6 | can't fail before: shows behavior the fix keeps; passes at 1fe239cb |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran at 1fe239cb: 116 of 121 reports read, with the same answer as the patterns before it on every report |
| C69 | tests/test_rounds.py::test_an_earlier_rounds_testing_report_cant_vouch_for_a_test_plan_fix, test_a_plan_review_that_lists_no_test_plan_cant_show_its_fix, and test_a_testing_finding_cant_use_the_plan_reviews_absent_row, for O12 | failed at 9de33868: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding; passes at 8d017a69 |
| C55, C59 | tests/test_rounds.py::test_a_stored_test_plan_fix_survives_the_next_testing_review and test_a_withheld_fix_recorded_again_says_to_leave_it_out | changed for C69: each fixture now lists the test plan the plan review read; passes at 8d017a69 |
| C70 | tests/test_rounds_measure.py::test_a_round_wfctl_cant_have_written_is_refused_by_every_reader | failed at 9de33868 for all 15 cases; added for a code review finding; passes at 1ba67f83 |
| C70 | tests/test_rounds_measure.py::test_every_decision_wfctl_stores_can_be_read_back | can't fail before: shows behavior the fix keeps; passes at 1ba67f83 |
| C71 | tests/test_findings.py::test_two_recordings_at_once_keep_a_security_mark | failed at 9de33868: `KeyError: 'security'`; added for a code review finding; passes at c5fce948 |
| C60 | tests/test_rounds.py::test_a_finding_wfctl_has_no_entry_for_is_refused_in_any_form, for O6 | changed for a code review finding: an en dash and a minus sign in the ID, which failed at 9de33868: `Failed: DID NOT RAISE FindingsRefused`; passes at c86ecafb |
| C40 | walkthrough: the shipped reader over every stored report, for O27 | ran at 39f3eeed: 106 of 111 reports in the spec store read, with the same answer as the pattern before it on every report |
| C72 | tests/test_rounds.py::test_an_earlier_testing_report_and_a_later_assessment_dont_show_a_fix, for O12 and O23 | failed at dfb4cba1; added for the code review finding 8d017a69 left open, and replaces C69's first test; passes at cd2d98f4 |
| C36, C55, C59, C65, C69 | tests/test_rounds.py, the test plan fix tests | changed for C72: each plan review fixture lists `test-plan.md (planned part)`, and C65 covers a report from before that row; passes at cd2d98f4 |
| C73 | tests/test_plan_review_skill.py::test_the_report_lists_the_test_plan_by_its_planned_part, for O23 | failed at dfb4cba1; added for C72; passes at cd2d98f4 |
| C74 | tests/test_rounds.py::test_a_linked_plan_needs_a_change_to_be_the_fix, test_a_linked_test_plan_needs_a_changed_planned_part_to_be_the_fix, and test_a_link_and_its_file_share_the_row_a_report_gives_either, for O12 and O23 | failed at 03fc0c94 in 8 of 10 cases: `Failed: DID NOT RAISE FindingsRefused`; added for a code review finding about a linked `plan.md` or `test-plan.md`; passes at 01dc47a9 |
| C74 | tests/test_rounds.py::test_a_linked_plan_leaves_the_check_on_other_files_alone, for O12 | can't fail before: shows behavior the fix keeps; passes at 01dc47a9 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_rounds.py, `_check_stored`, an entry wfctl wouldn't write | supplemental case C46 |
| G2 | wfctl/_plan_review.py, `planned_part_identity`, a test plan with no later section | supplemental case C47 |
| G3 | wfctl/evidence/_rounds.py, `_document_problems`, a file name whose lookup raises | supplemental case C48 |
| G4 | wfctl/evidence/_rounds.py, `record_round`, a reported finding with no entry | no test: unreachable, since `_entries` writes one entry for each reported finding. C2 tests `missing_entries` directly |
| G5 | wfctl/evidence/_rounds.py, `_report`, a report file that exists and can't be read | no test: the branch only turns the system's error into a refusal, and either way nothing is written |
| G6 | wfctl/evidence/_measure/_sources.py, `_modified`, a round file deleted between listing and reading | no test: needs a race, and the round still reads as unavailable |

# Test plan: Measurements stay private by default

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 2f67fa2c4bfe0552b5859f28ae0061caf01e1201 |
| spec.md | 6891c4653401d80e9fa5d5c68095893767899b91 |
| plan.md | 80d2e46e5a576747667a6ed03e86054c00becca1 |
| research.md | 9476c206e7d67c125b5594030ab2f0a0b33ee9a6 |
| data-model.md | 25c396964e398513820309d0d74365eea500eae2 |
| quickstart.md | 01405949d3b47996fd286e35d3784a4207a9a93e |
| contracts/cli.md | 6814caf5dffc35b845bad5e1787aa59dbbaa56f5 |
| agreed-scope.md | 9d70d1e669d6c8d7b92dff550e3488abec909a8e |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a |
| docs/architecture/removal-preserves-measurement.md | 9e6a24a0e4241cd17f579e518c47ee61d72d7d35 |
| docs/architecture/design/1384-private-sync-reuses-spec-store.md | aaa5fcfc2cb1e98de34ec47c0ca509bd352adf65 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. No exemption is claimed. Each case marked `yes` below is committed failing before the code that makes it pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC2 | A measurement is written only to the private folder | integration | planned | C1, C2 |
| O2 | FR-001, FR-002, AC1 | After a removal by the hook, no remote holds a measurement file, with the label on or off | integration | planned | C3 |
| O3 | FR-001, FR-002, AC1 | After `wfctl cleanup --remove`, no remote holds a measurement file, with the label on or off | integration | planned | C4 |
| O4 | FR-002, AC3 | `store specs` stores the other files, leaves out measurement files, and says how many | integration | planned | C5 |
| O5 | FR-003, AC3 | A store with an unpushed commit that holds a measurement pushes nothing, leaves the commit unchanged, names it, and prints commands that clear it for every branch the commits hold | integration | planned | C6 |
| O6 | FR-004 | A label that can't be read changes neither where a measurement goes nor whether the removal finishes | integration | planned | C7 |
| O7 | FR-004 | The label still turns on measuring during the work, an unlabelled branch isn't measured then, and the label limits the time measured | integration | planned | C8, C9, C42 |
| O8 | FR-005, AC2 | After either removal path, the measurement is readable outside the worktree | integration | planned | C3, C4 |
| O9 | FR-006, AC6 | When the measurement can't be made or saved, the hook stops the removal and prints the reason and the recovery commands, whatever else fails | integration | planned | C10, C11, C45 |
| O10 | FR-006, AC6 | In the same case, `wfctl cleanup` keeps the worktree and prints them | integration | planned | C12 |
| O11 | FR-007, AC2 | `wfctl cleanup` removes a merged worktree whose measurement was saved but not sent | integration | planned | C13 |
| O12 | FR-008, AC7 | The path can be set, shown, and cleared, and is written only to the main checkout's manifest when Git doesn't track it | integration | planned | C14, C38 |
| O13 | FR-008, AC7 | A path in a manifest Git tracks is ignored, and the output says so | integration | planned | C15 |
| O14 | FR-009, AC7 | A path that isn't a checkout's top, has no upstream, leads to the spec store, the state repository, or the code repository, or shares a remote with one of them is refused when set and when read | integration | planned | C16, C17 |
| O15 | FR-010, AC4 | With a path set, the hook and `wfctl cleanup` each push the measurement to the private repository | integration | planned | C18 |
| O16 | SC-004, AC4 | With no path set, the measurement stays on the machine and nothing fails | integration | planned | C3 |
| O17 | FR-010, AC5 | When the sync fails or raises, the removal finishes, untracked files are saved, and the output gives the reason and the command that sends it later | integration | planned | C13, C19, C41 |
| O18 | FR-011, AC5 | A later sync sends every measurement that's missing, including one whose push failed, and a second one adds no commit | integration | planned | C20, C44 |
| O19 | FR-012 | A sync leaves unrelated uncommitted files in the private repository uncommitted | integration | planned | C21 |
| O20 | FR-013, AC8 | The review cost estimate reads the private measurement first, then one in the spec folder | unit | planned | C22, C23 |
| O21 | FR-014, AC8 | The first private measurement keeps every record from the spec folder and leaves that file unchanged | integration | planned | C24 |
| O22 | FR-015 | A leftover measurement file doesn't make the spec folder read as not stored | unit | planned | C25 |
| O23 | US2 scenario 4 | A spec folder inside the worktree doesn't prevent measuring | integration | planned | C26 |
| O24 | measurements-stay-private | `store state` sends no measurement, including an older one in `unsaved/` | integration | planned | C27, C46 |
| O25 | spec edge case | Each sub-issue of an epic keeps its own private measurement | integration | planned | C28 |
| O26 | AC9 | Both records are in force | walkthrough | planned | C29 |
| O27 | spec Clarifications, no spec folder | `wfctl cleanup` saves the measurement of a branch with no spec folder and removes its worktree | integration | planned | C30 |
| O28 | spec Clarifications, no branch | The hook says there's no branch to measure, and the removal finishes | integration | planned | C31 |
| O29 | FR-005, spec edge case | An error elsewhere in the hook doesn't skip the measurement, and a failed one still stops the removal | integration | planned | C32 |
| O30 | FR-001, US1 scenario 1 | An older measurement a removal copies to `unsaved/` stays on this machine | integration | planned | C33 |
| O31 | plan.md, design 1 | A measurement folder that another checkout wrote to isn't sent, and the output names it | integration | planned | C34 |
| O32 | plan.md, design 4 | A printed reason holds no user name or token from a URL | unit | planned | C35 |
| O33 | contracts/cli.md | `wfctl measure` prints why the private folder can't be used and exits 1 | integration | planned | C2 |
| O34 | spec edge case | Two syncs at the same time both finish | integration | planned | C36 |
| O35 | plan.md, design 7 | The cleanup skill describes what the command now does | walkthrough | planned | C37 |
| O36 | data-model.md, sync result | `wfctl store measurements` exits 1 for `refused` and `failed`, and 0 for `unset`, `sent`, and `current` | integration | planned | C17, C20, C39, C40 |
| O37 | plan.md, design 4 | Files the private repository ignores read as not sent | integration | planned | C39 |
| O38 | plan.md, design 5 | After `wfctl cleanup` saved a branch, the hook neither measures nor syncs it again | integration | planned | C43 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: measuring writes the three files to the private folder and none to the spec folder | O1 | yes |
| C2 | new: `wfctl measure` refuses a private folder that a repository could commit, writes nothing, and exits 1 | O1, O33 | yes |
| C3 | new: the removal hook, with the label on and off, leaves every remote without a measurement and the private folder with one | O2, O8, O16 | yes |
| C4 | new: the cleanup, with the label on and off, does the same | O3, O8 | yes |
| C5 | new: `store specs` on a folder with a measurement stores the rest and counts what it left out. The measurement is untracked, tracked with a local edit, in a subfolder, or in another letter case, and `measurement-notes.md` is stored. No commit holds the edit, and it's still on disk | O4 | yes |
| C6 | new: `store specs` refuses to push an unpushed commit that holds a measurement: in this branch's folder or another's, added and then deleted, in another letter case, in a folder with a non-ASCII name, or copied from another file with `diff.renames=copies`. It still pushes a commit that only deletes one, a `measurement-notes.md`, and a merge of an upstream that holds one. The printed commands, run as given, store the specs of a branch with no worktree and keep every file | O5 | yes |
| C7 | new: the hook with a tracker that fails keeps the measurement private and finishes | O6 | yes |
| C8 | tests/test_measure_collect.py::test_each_command_collects_for_a_labelled_issue_and_says_nothing, changed to read the private folder | O7 | yes |
| C9 | tests/test_measure_collect.py::test_a_label_added_after_a_run_by_hand_limits_what_is_measured | O7 | |
| C10 | new: the hook stops when measuring raises, with and without an earlier valid measurement. It prints the recovery commands last, and an untracked file is already in `unsaved/` | O9 | yes |
| C11 | new: the hook stops when the private folder can't be written, when the saved summary is empty, and when it doesn't match its records | O9 | yes |
| C12 | new: the cleanup keeps the worktree in the same cases, with an earlier valid measurement, and prints the command that saves an ignored `save_on_remove` folder ahead of the one that removes the worktree | O10 | yes |
| C13 | new: the cleanup removes a merged worktree when the private push fails, and prints the warning and the command to run later | O11, O17 | yes |
| C14 | new: setting, showing, and clearing the path leaves `git status` unchanged, and a manifest Git tracks makes the command exit 1 with the file unchanged | O12 | yes |
| C15 | new: a path in a tracked manifest is ignored with a message | O13 | yes |
| C16 | new: the setting refuses the spec store, the state repository, the code repository, a link to one, a folder that isn't a checkout's top, and a branch with no upstream. It also refuses a remote that matches one of theirs across HTTPS and SSH, an SSH alias, with and without `.git`, in another letter case, and as a push address alone. It accepts a different repository name under the same owner | O14 | yes |
| C17 | new: `store measurements` refuses a path whose remote changed to the spec store's, or whose branch lost its upstream, after it was set. It exits 1 and doesn't read as sent | O14, O36 | yes |
| C18 | new: with a path set, a removal through the hook and one through the cleanup each put the measurement on the private remote | O15 | yes |
| C19 | new: through the hook and the cleanup, a removal whose private push fails finishes and names the command to run later | O17 | yes |
| C20 | new: with two branches unsent, one named `fix/41-x`, one sync sends both and a second adds no commit | O18, O36 | yes |
| C21 | new: a sync leaves another staged file and another edited file uncommitted | O19 | yes |
| C22 | new: the cost estimate prefers the private measurement over an older one in the spec folder | O20 | yes |
| C23 | tests/test_review_cap_facts.py::test_a_known_cost_comes_from_each_groups_last_measured_round | O20 | |
| C24 | new: the first private measurement holds the spec folder's records after their logs are deleted | O21 | yes |
| C25 | new: a spec folder whose only change is a measurement file reads as stored, untracked or tracked with a local edit | O22 | yes |
| C26 | new: the hook measures a branch whose spec folder is inside the worktree | O23 | yes |
| C27 | new: `store state` after a measurement pushes none of its files | O24 | |
| C28 | new: two sub-issues of one epic each write their own private measurement | O25 | yes |
| C29 | walkthrough: `wfctl arch context` prints both records | O26 | |
| C30 | new: the cleanup removes a merged worktree whose branch has no spec folder, and its measurement is saved | O27 | yes |
| C31 | new: the hook on a detached HEAD prints one line and exits 0 | O28 | yes |
| C32 | new: the hook with a check that raises saves the measurement and exits 0. When the save fails too, it exits 1 and prints the command that saves an untracked file ahead of the one that removes the worktree. When the branch can't be found, it warns and exits 0 | O29 | yes |
| C33 | new: an older measurement in a plain spec folder, in a spec folder inside a worktree with no main checkout, and under a `save_on_remove` folder is in `unsaved/` after the removal, and the state remote doesn't hold it | O30 | yes |
| C34 | new: a sync skips a folder another checkout marked, and one that two checkouts with the same project and branch name both marked, and names it | O31 | yes |
| C35 | new: a failure reason that quotes `https://user:token@host/x` or `https://token@host/x` prints without the login | O32 | yes |
| C36 | new: a sync that finds the store's lock held waits for it, then sends | O34 | yes |
| C37 | walkthrough: run `uv run wfctl install-skills`, then follow the installed cleanup skill in a scratch workspace through a saved, an unsent, and a failed measurement | O35 | |
| C38 | new: a path set from a linked worktree is read back from the main checkout, and the worktree's manifest doesn't change | O12 | yes |
| C39 | new: when the private checkout ignores the records file, the sync fails, names it, and exits 1 | O36, O37 | yes |
| C40 | new: with no path set, `store measurements` prints the setting command and exits 0, and a second sync exits 0 | O36 | yes |
| C41 | new: the hook with a sync that raises, a setting that isn't text, and a refused path exits 0, prints the reason, and saves an untracked file | O17 | yes |
| C42 | tests/test_measure_collect.py::test_nothing_is_collected_for_an_issue_that_never_had_the_label, changed to check the private folder | O7 | |
| C43 | new: with `WFCTL_MEASURED` set to the branch, the hook measures nothing and reaches no private remote | O38 | |
| C44 | new: after a push that failed, with the remote restored, `store measurements` puts the measurement on the remote in one commit, and a second run adds none | O18 | yes |
| C45 | new: the hook with both the measurement and the copy to `unsaved/` failing exits 1 and prints both reasons | O9 | yes |
| C46 | new: `store state` with an older measurement in `unsaved/`, at any depth and in another letter case, commits the other files and leaves it on disk. With one in an unpushed commit, it pushes nothing and names the file | O24 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C6, C16, C35 |
| P2 silence reads as success | C10, C15, C17, C19, C32, C39 |
| P3 presence stands in for the condition | C10, C11 |
| P4 two components disagree on one fact | C22, C25 |
| P5 a gate trusts input the gated actor can change | C15, C17 |
| P6 a fallback inherits another's state | C28, C34 |
| P7 a step the agent can't invoke | no: the change adds a command a user runs, and no pipeline step |
| P8 a second host behaves like the first | no: the change doesn't depend on the agent host or shell |
| P9 an install leaves state across versions | C24, C25, C46 |
| P10 a malformed value crashes code | C11, C41 |
| P11 a skill's instructions contradict the code | C37 |

## Escalations

None.

## Assumptions

- The existing scratch workspaces in `tests/test_cleanup.py` and `tests/test_worktree_remove.py` can take a third remote for the private repository.
- Existing tests that expect a measurement in the spec folder or on its remote change with the decision they check. The implementation records each one.

## Completion criteria

- Every planned case passes, and each one marked `yes` was seen failing first.
- No case uses a real spec store, state repository, or private repository.

## Assessment

Verdict: gaps

- TR-017 (MINOR) No case checks that the hook prints `wfctl store specs --overwrite` ahead of the removal command when the spec folder is inside the worktree and both the hook and the measurement fail.

Reviewed: test-plan.md (planned part) 356d4b56479f88c79c9d394924273909f45d2270 on 2026-12-28T03:05Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov --cov-branch` on the test files below, read against the lines changed since a31e4525

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_measure_private.py::test_measuring_writes_only_to_the_private_folder | failed at 8d0330af: `Left contains 3 more items, first extra item: .../specs/7-measured/measurement-records.jsonl`; passes at d711144a |
| C2 | tests/test_measure_private.py::test_a_private_folder_a_repository_could_commit_is_refused | failed at 8d0330af: `assert 0 == 1`; passes at d711144a |
| C3 | tests/test_worktree_remove.py::test_removal_saves_the_measurement_on_this_machine_and_sends_it_nowhere | failed at d583a0ee: `AssertionError: assert '✓ measured 359-push-specs-to-trunk, saved on this machine' in ...`; passes at d711144a |
| C4 | tests/test_cleanup.py::test_the_cleanup_saves_the_measurement_on_this_machine_and_sends_it_nowhere | failed at d583a0ee: `AssertionError: assert '✓ 41-done: measured 41-done, saved on this machine' in ...`; passes at d711144a |
| C5 | tests/test_spec_store.py::test_a_store_leaves_a_measurement_out_and_says_so, tests/test_spec_store.py::test_a_local_edit_to_a_stored_measurement_stays_on_this_machine | failed at 8d0330af: `AssertionError: assert 'ℹ left out 1 measurement file, which stays private' in ['✓ stored 2 files → ...', '    measurement.json, plan.md']`; passes at d711144a |
| C6 | tests/test_spec_store.py::test_a_store_refuses_to_push_a_commit_that_holds_a_measurement, tests/test_spec_store.py::test_the_printed_commands_clear_every_branchs_held_commit, tests/test_spec_store.py::test_a_commit_that_publishes_no_measurement_is_pushed | failed at 8d0330af: `AssertionError: ✓ stored 1 file → origin/specs-trunk; assert 0 == 1`. The third test shows what the store still pushes, so it passed before the code; passes at d711144a |
| C7 | tests/test_worktree_remove.py::test_removal_saves_the_measurement_on_this_machine_and_sends_it_nowhere[unreadable-label] | failed at d583a0ee: `AssertionError: assert '✓ measured 359-push-specs-to-trunk, saved on this machine' in ...`; passes at d711144a |
| C8 | tests/test_measure_collect.py::test_each_command_collects_for_a_labelled_issue_and_says_nothing | changed for O7: expected the records in the spec folder, became the private folder and no measurement in the spec folder; failed at 8d0330af: `AssertionError: assert set() == {'m1'}`; passes at d711144a |
| C9 | tests/test_measure_collect.py::test_a_label_added_after_a_run_by_hand_limits_what_is_measured | changed for O1: reads `measurement.json` from the private folder instead of the spec folder, and expects the same intervals and totals; passes at d711144a |
| C10 | tests/test_worktree_remove.py::test_a_measurement_that_is_not_saved_keeps_the_worktree[raises-*] | failed at d583a0ee: `AssertionError: ℹ no spec dir for 40-feature ...; assert 0 == 1`; passes at d711144a |
| C11 | tests/test_worktree_remove.py::test_a_measurement_that_is_not_saved_keeps_the_worktree[unwritable-*, empty-*, mismatch-*] | failed at d583a0ee: `AssertionError: ℹ no spec dir for 40-feature ...; assert 0 == 1`; passes at d711144a |
| C12 | tests/test_cleanup.py::test_a_measurement_that_is_not_saved_keeps_that_worktree_and_says_how_to_go_on | failed at d583a0ee: `assert 0 == 1`; passes at d711144a |
| C13 | tests/test_cleanup.py::test_the_cleanup_sends_the_measurement_and_a_failed_push_does_not_keep_the_worktree[push-fails] | failed at 177de1e0: `AssertionError: assert '⚠ 41-done: measured 41-done, saved on this machine but not sent (' in '✓ 41-done: measured 41-done, saved on this machine ...'`; passes at d711144a |
| C14 | tests/test_measure_sync.py::test_the_path_can_be_set_shown_and_cleared, tests/test_measure_sync.py::test_the_path_is_not_saved_in_a_manifest_git_tracks | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C15 | tests/test_measure_sync.py::test_a_path_in_a_manifest_git_tracks_is_ignored | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C16 | tests/test_measure_sync.py::test_a_folder_that_cannot_hold_private_measurements_is_refused, tests/test_measure_sync.py::test_a_second_checkout_of_a_repository_wfctl_already_uses_is_refused, tests/test_measure_sync.py::test_a_remote_that_matches_only_where_it_pushes_is_refused, tests/test_measure_sync.py::test_another_repository_of_the_same_owner_is_accepted | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C17 | tests/test_measure_sync.py::test_a_path_that_stopped_being_private_is_refused_when_it_is_used | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C18 | tests/test_worktree_remove.py::test_a_removal_sends_the_measurement_to_the_private_repository, tests/test_cleanup.py::test_the_cleanup_sends_the_measurement_and_a_failed_push_does_not_keep_the_worktree[sent] | failed at 177de1e0: `AssertionError: assert set() == {'measurement...asurement.md'}`; passes at d711144a |
| C19 | tests/test_worktree_remove.py::test_a_measurement_that_could_not_be_sent_does_not_stop_the_removal[push-fails], tests/test_cleanup.py::test_the_cleanup_sends_the_measurement_and_a_failed_push_does_not_keep_the_worktree[push-fails] | failed at 177de1e0: `AssertionError: assert '⚠ 41-done: measured 41-done, saved on this machine but not sent (' in ...`; passes at d711144a |
| C20 | tests/test_measure_sync.py::test_one_sync_sends_every_branch_and_a_second_adds_nothing | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C21 | tests/test_measure_sync.py::test_a_sync_leaves_the_private_repositorys_other_changes_alone | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C22 | tests/test_measure_private.py::test_the_cost_of_a_round_comes_from_the_private_measurement_first | failed at 523fb22c: `assert 'code: 222 output tokens' in "... code: 111 output tokens, 1 min."`; passes at d711144a |
| C23 | tests/test_review_cap_facts.py::test_a_known_cost_comes_from_each_groups_last_measured_round | reused, unchanged; passes at d711144a |
| C24 | tests/test_measure_private.py::test_the_first_private_measurement_keeps_the_spec_folders_records | failed at 523fb22c: `AssertionError: assert False, where False = is_file() on the private measurement-records.jsonl`; passes at d711144a |
| C25 | tests/test_spec_store.py::test_a_folder_whose_only_change_is_a_measurement_reads_as_stored | failed at 8d0330af: `AssertionError: assert [Unstored(nam...pushed=False)] == []`; passes at d711144a |
| C26 | tests/test_worktree_remove.py::test_a_spec_folder_inside_the_worktree_is_measured_too | failed at d583a0ee: `AssertionError: assert False`; passes at d711144a |
| C27 | tests/test_state_store.py::test_storing_the_state_after_a_measurement_sends_none_of_it | can't fail before: `store state` already sent nothing outside the state folder; passes at d711144a |
| C28 | tests/test_measure_private.py::test_each_sub_issue_of_an_epic_keeps_its_own_measurement | failed at 8d0330af: `AssertionError: assert [PosixPath('/...surement.md')] == []`; passes at d711144a |
| C29 | walkthrough: `wfctl arch context --index` | ran at 9a61a75a: it printed `measurements-stay-private` and `removal-preserves-measurement`, and neither record they supersede |
| C30 | tests/test_cleanup.py::test_a_branch_with_no_spec_folder_is_measured_and_removed | failed at d583a0ee: `AssertionError: ✓ 41-done: measured with `wfctl measure 41-done` ...`; passes at d711144a |
| C31 | tests/test_worktree_remove.py::test_a_worktree_with_no_branch_checked_out_has_nothing_to_measure | failed at d583a0ee: `assert "ℹ no branch checked out, so there's nothing to measure" in "ℹ no spec dir for 9e8c4de ..."`; passes at d711144a |
| C32 | tests/test_worktree_remove.py::test_an_error_elsewhere_in_the_hook_does_not_skip_the_measurement, tests/test_worktree_remove.py::test_an_error_and_a_failed_measurement_print_how_to_save_the_files_first, tests/test_worktree_remove.py::test_a_branch_the_hook_cannot_find_is_reported_as_not_measured | failed at d583a0ee: `assert "⚠ not measured: couldn't find the worktree's branch (git vanished)" in "⚠ worktree-remove failed (git vanished) ..."`; passes at d711144a. On 2026-12-29 the maintainer replaced the last half of this case: a branch that can't be found now stops the removal. C91 covers it, and test_a_branch_the_hook_cannot_find_is_reported_as_not_measured is gone |
| C33 | tests/test_worktree_remove.py::test_an_older_measurement_copied_to_unsaved_stays_on_this_machine | no failure before its code: the test came in d583a0ee, after 60e4be8d had made `store state` leave these files out. C46 shows that rule failing at 8d0330af; escalated: the plan marks this case `yes`, and it passed on its first run. Decides: maintainer; passes at d711144a |
| C34 | tests/test_measure_sync.py::test_a_measurement_another_checkout_wrote_is_not_sent | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C35 | tests/test_measure_sync.py::test_a_printed_reason_leaves_out_the_login_in_an_address | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C36 | tests/test_measure_sync.py::test_a_sync_waits_for_another_store_in_the_same_repository | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a. 4da8cac7 removed this test, since a sync no longer takes the store's lock. C79 covers syncs at once |
| C37 | walkthrough: the installed cleanup skill in a scratch workspace | ran at 9a61a75a, in a scratch workspace whose workmux was a script that ran the real hook. The check that the installed wfctl is current was stubbed, since the branch's source isn't an installed release. A saved measurement was sent and its worktree removed. With the private remote away, the worktree was removed and the output named `wfctl store measurements`, which later sent it. With the private folder blocked, the worktree stayed and the output gave the three commands. No commit on the spec, state, or code remote held a measurement |
| C38 | tests/test_measure_sync.py::test_a_path_set_from_a_worktree_is_saved_in_the_main_checkout | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C39 | tests/test_measure_sync.py::test_a_file_the_private_repository_ignores_reads_as_not_sent | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a. 4da8cac7 replaced this test, since the redesign sends a file the private repository ignores. tests/test_measure_sync.py::test_a_file_the_private_repository_ignores_is_sent_with_the_others covers it |
| C40 | tests/test_measure_sync.py::test_with_no_path_set_the_command_says_how_to_set_one | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F2); passes at d711144a |
| C41 | tests/test_worktree_remove.py::test_a_measurement_that_could_not_be_sent_does_not_stop_the_removal[raises, not-text, refused] | failed at 177de1e0: `AssertionError: ℹ no spec dir for 40-feature ...`; passes at d711144a |
| C42 | tests/test_measure_collect.py::test_nothing_is_collected_for_an_issue_that_never_had_the_label | changed for O7: expected no measurement in the spec folder, became none there or in the private folder; passes at d711144a |
| C43 | tests/test_worktree_remove.py::test_the_hook_does_not_send_what_the_cleanup_already_sent | can't fail before: nothing sent a measurement yet; passes at d711144a |
| C44 | tests/test_measure_sync.py::test_a_measurement_whose_push_failed_is_sent_by_the_next_sync | failed at 177de1e0 on its exit code, because the command didn't exist yet (`AssertionError: Usage: root [OPTIONS] COMMAND`), which says little about the behavior. So `wfctl fault run` removed the behavior at d711144a, and the test failed there too (fault F1); passes at d711144a |
| C45 | tests/test_worktree_remove.py::test_a_measurement_and_an_unsaved_copy_that_both_fail_print_both_reasons | failed at d583a0ee: `AssertionError: assert False`; passes at d711144a |
| C46 | tests/test_state_store.py::test_an_older_measurement_a_removal_saved_stays_on_this_machine, tests/test_state_store.py::test_an_unpushed_commit_that_holds_a_measurement_stops_the_push | failed at 8d0330af: `assert ('stored', 0) == ('reports_held', 1)`; passes at d711144a |
| C47 | tests/test_spec_store.py::test_a_store_that_cannot_list_the_unpushed_commits_pushes_nothing, for O5 | can't fail before: the gap analysis added it after the code was committed; passes at d711144a |
| C48 | tests/test_worktree_remove.py::test_an_earlier_measurement_does_not_pass_for_this_one, for O9 | can't fail before: the gap analysis added it after the code was committed; passes at d711144a |
| C49 | tests/test_measure_sync.py::test_a_folder_that_cannot_hold_private_measurements_is_refused[code-worktree-it's the code repository], for O14 | can't fail before: the gap analysis added it after the code was committed; passes at d711144a |
| C50 | tests/test_worktree_remove.py::test_a_spec_folder_that_cannot_be_looked_up_still_gets_its_command, for O29 | can't fail before: the gap analysis added it after the code was committed; passes at d711144a |
| C51 | tests/test_measure_sync.py::test_a_copy_whose_address_gives_nothing_away_is_refused, for O14 | failed at 56e59edd: `AssertionError: ✓ wrote .../.wf-skills-manifest.json; assert 0 == 1`; added for security review findings security/001/s1/1 and s2/1; passes at ae700b9e |
| C52 | tests/test_measure_sync.py::test_a_second_checkout_of_a_repository_wfctl_already_uses_is_refused[*-azure], tests/test_measure_sync.py::test_another_repository_of_the_same_owner_is_accepted[azure], for O14 | failed at 56e59edd: `assert 0 == 1` on the refused pair and `assert 1 == 0` on the accepted one; added for security/001/s2/2; passes at ae700b9e |
| C53 | tests/test_measure_sync.py::test_a_sync_run_from_another_repositorys_git_hook_writes_nothing, for O19 | failed at 56e59edd: `AssertionError: ✓ sent 1 measurement to the private repository; assert 0 == 1`; added for a note in the security review; passes at ae700b9e |
| C54 | tests/test_spec_store.py::test_an_old_measurement_is_not_sent_to_another_push_address, for O5 | failed at 56e59edd: `AssertionError: ✓ stored 1 file → origin/specs-trunk; assert 0 == 1`; added for security/001/s1/2; passes at ae700b9e |
| C55 | tests/test_spec_store.py::test_a_push_address_that_cannot_be_read_gets_nothing, for O5 | failed at 56e59edd: `AssertionError: assert '359-push-specs-to-trunk/spec.md' not in {...}`; added for security/001/s1/2; passes at ae700b9e |
| C56 | tests/test_measure_sync.py::test_a_measurement_the_user_deletes_there_carries_nothing_else_along, for O19 | failed at fbf8eca9: `AssertionError: assert 'every measurement is already in the private repository' in '✓ sent 1 measurement ...'`; added for code/001/c1/1 and c1/4; passes at b2d39fd5 |
| C57 | tests/test_measure_sync.py::test_a_conflict_in_the_private_repository_says_how_to_clear_it, for O17 | failed at fbf8eca9: `AssertionError: assert 'git -C .../notes merge @{u}' in '✗ measurements not sent (committed 3 files, merge conflicts in measurements/)'`; added for code/001/c2/2; passes at b2d39fd5. 4da8cac7 removed this test, since a sync no longer merges in the clone |
| C58 | tests/test_measure_sync.py::test_a_commit_no_branch_holds_any_more_does_not_count_as_shared, for O14 | failed at fbf8eca9: `AssertionError: ✗ .../notes: it shares commits with the code; assert 1 == 0`; added for code/001/c1/2; passes at b2d39fd5 |
| C59 | tests/test_spec_store.py::test_a_staged_measurement_does_not_block_another_branchs_store, for O4 | failed at fbf8eca9: `AssertionError: assert 'merge_blocked_staged' == 'stored'`; added for code/001/c2/3; passes at b2d39fd5 |
| C60 | tests/test_state_store.py::test_a_measurement_the_store_leaves_out_is_named, for O24 | failed at d22a7de7: `AssertionError: assert '1 measurement file stayed on this machine, since measurements are private:' in '✓ committed 1 file ...'`; added for security/002/s2/1; passes at 2bbd2021 |
| C61 | tests/test_spec_store.py::test_a_deleted_measurement_is_stored_and_blocks_no_other_branch (rm, git-rm, added-then-deleted), for O4 and O5 | failed at b79325ca: `AssertionError: assert 'already_stored' == 'stored'` for rm and git-rm, `assert 'merge_blocked_staged' == 'stored'` for added-then-deleted; added for code/002/c1/1; passes at 23af71df |
| C62 | tests/test_spec_store.py::test_a_push_address_ahead_of_this_machine_is_not_said_to_lack_a_commit, for O5 | failed at b79325ca: `AssertionError: assert "a push address of origin has commits this machine doesn't" in "✗ not pushed: commit 94a03dc holds a measurement ..."`; added for code/002/c2/3; passes at 23af71df |
| C63 | tests/test_measure_sync.py::test_a_send_the_remote_refuses_says_why, for O17 | failed at b79325ca: `AssertionError: assert 'pre-receive hook declined' in '✗ measurements not sent (store failed: To .../notes.git)'`; added for code/002/c1/2; passes at 23af71df |
| C64 | tests/test_measure_sync.py::test_a_file_staged_at_the_top_is_not_called_a_folder, for O19 | failed at b79325ca: `AssertionError: assert 'files staged in draft.md;' in '... files staged in draft.md/; ...'`; added for code/002/c1/4; passes at 23af71df. 4da8cac7 removed this test, since staged files no longer affect a sync |
| C65 | tests/test_measure_sync.py::test_an_empty_private_repository_asks_for_a_first_commit, for O14 | failed at b79325ca: `AssertionError: assert 'it has no commits yet, so make one and push it' in '... its branch has no upstream to push to'`; added for code/002/c2/4; passes at 23af71df |
| C66 | tests/test_worktree_remove.py::test_a_measurement_that_could_not_be_sent_does_not_stop_the_removal[another-checkout], for O17 | failed at b79325ca: `AssertionError: assert ('    run ... to send it' in ...) is ('another-checkout' != 'another-checkout')`; changed for code/002/c1/3; passes at 23af71df |
| C67 | tests/test_spec_store.py::test_untracking_a_stored_measurement_says_the_old_copy_is_still_there, for O4 | failed at fb7ce96e: `AssertionError: assert 'the spec store still has an older copy of measurement.json' in '✓ spec dir already stored ...'`; added for security/003/s1/1; passes at 1b3ea634 |
| C68 | tests/test_spec_store.py::test_an_untracked_and_ignored_measurement_is_never_committed (4 cases), for O4 | failed at f19256f4: `AssertionError: ✗ not pushed: commit 94abe8d holds a measurement; assert 1 == 0` when edited, and `assert 'the spec store still has an older copy ...' in '✓ stored 2 files ...'` when not; added for code/003/c2/1; passes at 8735757b |
| C69 | tests/test_spec_store.py::test_a_moved_measurement_reads_as_not_stored, for O4 and O22 | failed at f19256f4: `AssertionError: assert [] == ['359-push-specs-to-trunk']`; added for code/003/c1/2; passes at 8735757b |
| C70 | tests/test_spec_store.py::test_a_refused_push_gives_one_way_out, for O5 | failed at f19256f4: `AssertionError: assert 'older copy' not in '✗ not pushed ... store again'`; added for code/003/c1/3; passes at 8735757b |
| C71 | tests/test_measure_sync.py::test_a_send_ssh_refuses_says_why (3 cases), for O17 | failed at f19256f4: `AssertionError: assert 'ERROR: Repository not found.' in '✗ measurements not sent (store failed: fatal: Could not read from remote repository.)'`; added for code/003/c1/1; passes at 8735757b |
| C72 | tests/test_measure_sync.py::test_a_file_staged_at_the_top_is_not_called_a_folder[deleted], for O19 | failed at f19256f4: `AssertionError: assert 'files staged in draft.md;' in '... files staged in draft.md/; ...'`; added for code/003/c2/5; passes at 8735757b. 4da8cac7 removed this test, since staged files no longer affect a sync |
| C73 | tests/test_spec_store.py::test_a_staged_measurement_that_is_ignored_does_not_fail_the_store, for O4 | a scratch run of 180 combinations of a file's state failed on this one with `git_failed: The following paths are ignored by one of your .gitignore files`, against the uncommitted fix, so the test was written after that and committed with it; added for the reassessment in 8438c496; passes at 8735757b |
| C74 | tests/test_spec_store.py::test_an_ignored_measurement_stays_out_and_the_rest_is_stored (12 cases), for O4 | the 4 folder-rule cases failed at 04e24148: `AssertionError: ✗ store failed: The following paths are ignored by one of your .gitignore files; assert 1 == 0`; added for code/004/c1/1; passes at a152eed2 |
| C75 | tests/test_measure_sync.py::test_a_conflict_in_a_file_at_the_top_is_not_called_a_folder, for O19 | failed at 8735757b: `AssertionError: assert 'merge conflicts in notes.md;' in '... merge conflicts in notes.md/; ...'`; added for code/004/c2/2; passes at a152eed2. 4da8cac7 removed this test, since conflicts in the clone no longer affect a sync |
| C76 | tests/test_measure_concurrent.py::test_a_measurement_rewritten_while_it_is_sent_arrives_whole, tests/test_measure_concurrent.py::test_two_syncs_leave_the_newer_measurement_whole, tests/test_measure_concurrent.py::test_two_collections_of_one_branch_keep_both_ones_records, for O34 | c84936c2 adds them with the other tests of overlapping work, before the fix in 5a754c7d. Its message says that a private copy could hold one collection's records beside another's summary; added for the Codex comment on the PR; passes at 77b5cb56 |
| C77 | tests/test_measure_concurrent.py::test_files_left_staged_in_the_clone_do_not_count_as_sent, tests/test_measure_concurrent.py::test_a_sync_never_calls_a_measurement_sent_that_is_not, for O18 | failed at dcb13663, as its message says: a branch with no summary, and files left staged, both read as sent; added for security/006; passes at 77b5cb56 |
| C78 | tests/test_measure_concurrent.py::test_a_sync_never_replaces_another_machines_measurement, tests/test_measure_concurrent.py::test_a_slower_collection_keeps_the_findings_a_faster_one_saved, tests/test_measure_concurrent.py::test_a_slower_collection_does_not_put_an_older_verdict_back, for O18 and O34 | failed at b772d0a9, as its message says; added for code/007; passes at 77b5cb56 |
| C79 | tests/test_measure_publish.py::test_the_state_of_the_clone_does_not_change_what_is_sent, tests/test_measure_publish.py::test_the_state_of_the_clone_does_not_let_a_newer_copy_be_replaced, and the other tests 4da8cac7 adds, for O18, O19, and O34 | 52 of the 78 new cases failed at 4da8cac7, before the redesign in 5256e1ae; added for security/008. test_a_push_hook_that_never_ends_does_not_hang_the_sync was added later and never run on the earlier code; passes at 77b5cb56 |
| C80 | tests/test_measure_publish.py::test_a_branch_named_inside_another_does_not_stop_the_sync, tests/test_measure_publish.py::test_a_replaced_commit_in_the_clone_does_not_change_what_is_sent, tests/test_measure_publish.py::test_a_sync_never_waits_on_the_clones_record_of_the_remote, for O18 and O19 | each failed at 542c1ca2; added for security/009; passes at 77b5cb56 |
| C81 | tests/test_measure_publish.py::test_a_download_that_was_cut_off_is_finished_by_the_next_sync, for O18 | failed at 18cb77f8: every sync failed until `git fetch` ran in the clone; added for security/010/s1/1; passes at 77b5cb56 |
| C82 | tests/test_measure_publish.py::test_deleting_a_measurement_as_told_keeps_the_branches_inside_its_folder, for O18 | failed at 18cb77f8: the message named the branch's folder; added for security/010/s1/2. The test runs `git pull` itself, which the message leaves out (#1446); passes at 77b5cb56 |
| C83 | tests/test_spec_store.py::test_a_replaced_commit_still_shows_the_measurement_it_holds (2 cases), tests/test_spec_store.py::test_a_replacement_that_holds_a_measurement_does_not_stop_a_store, for O5 | failed at 98cd4df1: the store published a measurement that a `git replace` hid from the check, and refused a store that would publish none; added for a CodeRabbit comment on the PR; passes at 98c571b3 |
| C84 | tests/test_spec_store.py::test_the_commit_a_store_checks_is_the_one_it_pushes (2 cases), for O5 | failed at 98cd4df1: a commit added after the check was pushed with the rest; added for a CodeRabbit comment on the PR; passes at 98c571b3 |
| C85 | tests/test_spec_store.py::test_a_store_sends_no_tag_that_holds_a_measurement, for O5 | failed at c2931980: `refs/tags/old` reached the remote; added for security/012/s1/1; passes at 98c571b3 |
| C86 | tests/test_worktree_remove.py::test_a_removal_publishes_no_measurement_the_spec_store_holds (2 cases), tests/test_cleanup.py::test_the_cleanup_publishes_no_measurement_the_spec_store_holds (2 cases), for O2, O3, and O5 | added after the fix in 9e7f1a20; all 4 cases failed against the store's code from before it, so both removal paths could publish a measurement; passes at 98c571b3. The tag case is tested only through the store, which both paths call |
| C87 | tests/test_worktree_remove.py::test_removal_saves_the_measurement_on_this_machine_and_sends_it_nowhere, tests/test_cleanup.py::test_the_cleanup_saves_the_measurement_on_this_machine_and_sends_it_nowhere, for O2 and O3 | 2de3e036 makes both look at every branch and tag of the spec, state, and code remotes, and at the code repository's own commits. Both failed when the measurement was sent to the code remote on purpose; passes at 98c571b3 |
| C88 | tests/test_spec_store.py::test_a_rewritten_push_address_is_checked_where_git_sends_to, tests/test_spec_store.py::test_a_measurement_deleted_since_is_not_sent_to_another_push_address, tests/test_spec_store.py::test_nothing_is_pushed_when_git_does_not_say_what_would_go_where (5 cases), for O5 | the rewritten address and all 5 report cases failed at f32ff81f: the store pushed. The deleted measurement passed there already, and guards the check that replaced the old one; added for a CodeRabbit comment on the PR; passes at 1626b38e |
| C89 | tests/test_spec_store.py::test_a_pre_push_hook_runs_only_for_the_push_and_changes_nothing_in_it (2 cases), for O5 | passed at f32ff81f, where no dry run existed. It guards the new dry run, which would run the hook before the check without `--no-verify`; passes at 1626b38e |
| C90 | tests/test_spec_store.py::test_a_grafts_file_does_not_hide_a_measurement, tests/test_spec_store.py::test_a_store_pushes_no_submodule, tests/test_spec_store.py::test_the_command_that_lists_addresses_quotes_the_remotes_name, for O5 | each failed at f32ff81f: only the remote refused the grafted history, a submodule failed the store, and the name was unquoted; passes at 1626b38e |
| C91 | tests/test_worktree_remove.py::test_a_worktree_whose_branch_git_cannot_say_is_kept (5 cases), tests/test_worktree_remove.py::test_only_a_confirmed_answer_from_git_reads_as_no_branch, for O9 | failed at f32ff81f: 4 cases let the removal go ahead, and the fifth stopped it for another reason; added for a CodeRabbit comment on the PR; passes at 1626b38e |
| C92 | tests/test_isolation.py::test_a_test_file_outside_the_suite_cannot_write_to_the_real_private_folder | failed in a copy of 99fd024a: a test file outside `tests/` wrote a measurement under its stand-in home folder; passes at 614b07bb, which also lets a process the suite starts keep its test's folder |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_spec_store.py, the listing of unpushed commits that fails | supplemental case C47 |
| G2 | wfctl/evidence/_measure/_saved.py, records left by an earlier run | supplemental case C48 |
| G3 | wfctl/evidence/_measure/_sync.py, a worktree of the code repository | supplemental case C49 |
| G4 | wfctl/cli.py, a removal that can't look up the spec folder | supplemental case C50 |
| G5 | wfctl/_spec_store.py, a `git reset` or `git add` that fails | no test: both return the `git_failed` result before anything is committed, the path the store's other git failures already test |
| G6 | wfctl/evidence/_measure/_sync.py, a copy that fails partway | no test: it deletes the partial file and raises, and C41 shows that a sync that raises is reported |
| G7 | wfctl/cli.py, the line `measurement-repo` prints when it adds the manifest to `.gitignore` | no test: it only reports what `_ensure_gitignored` did, which has its own tests |
| G8 | wfctl/_review.py, a round cost whose folder can't be found | no test: it reads as an unknown cost, as it did before this change |

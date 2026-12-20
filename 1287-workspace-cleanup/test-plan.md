# Test plan: Workspace cleanup removes merged worktrees after saving their work

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 0685d17c4a5acc646f90517d746beeb42e20fa46 |
| design.md | 0bb05d4572a09287f39efac7167a792bad0f8791 |
| plan.md | e3c26bb9860177558387e38aee8f0ae0adb41cb2 |
| research.md | 1377a96d11bfcd85b5e7cf8e3b1e11ba16743835 |
| data-model.md | 542f81996448931cea9b81094785a9ae12f626a2 |
| quickstart.md | b8865ace6b60ca836129c149951ff0d31f795217 |
| contracts/cleanup-cli.md | 888669facfe8024f94e9f13a97ed9c50a50963dc |
| contracts/worktree-remove-hook.md | c52c87ce7ee4929be1a8fdbdc41f0133ee295999 |
| issue #1287 | 2b6a72045894d40e404a35c033e99bbd47ea2b8c |
| docs/architecture/merged-worktree-read-from-git.md | 73464adeeb970129d9ab36d40f852e5355a2fc36 |
| docs/architecture/removal-hook-measures-branch.md | 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a |
| docs/architecture/design/1287-cleanup-saves-before-removal.md | ae624ed7e881cd06328b28ddffd9104bbd835a2e |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

docs/architecture/testing-policy.md applies. The change alters behavior and edits `wfctl/agents/`, so no exemption applies. Each new behavior commits a failing test before its code, and the skill is exercised after `uv run wfctl install-skills`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002, US1 AS1; issue #1287 AC1 | With one merged and one unmerged worktree, `wfctl cleanup` marks only the merged one "remove" and gives the other a "not merged" reason | integration | planned | C1, C13 |
| O2 | FR-002, US1 AS4 | A branch on the trunk's first-parent line, such as one with no commits, is kept as not merged | integration | planned | C2 |
| O3 | FR-003, US1 AS2 | A merged worktree with commits after the merge is kept, and the reason gives the count | integration | planned | C3 |
| O4 | FR-002, US1 AS3; issue #1287 AC5 | A merged worktree that workmux reports with uncommitted changes, or with an agent `working`, is kept with that reason | integration | planned | C4, C13 |
| O5 | FR-010, US2 AS1, US3 AS1; issue #1287 AC2; plan.md PR-003 | A removal through the hook writes `measurement.json`, whether or not the branch's issue carries the `measure` label, into the spec folder before the spec push, so the pushed commit holds it | integration | planned | C5, C13 |
| O6 | FR-011, US3 AS2 | A failed measurement in the hook prints a warning and the removal goes ahead | integration | planned | C6 |
| O7 | FR-006, US2 AS2, US2 AS3; issue #1287 AC3 | When the measurement or the spec push fails under `--remove`, `workmux remove` never runs for that worktree, the report names the failed command, and the next worktree is still processed | integration | planned | C7, C14 |
| O8 | FR-008, US2 AS4; issue #1287 AC4 | After the last removal, `--remove` runs the state push once and reports whether it pushed, including when the repository is busy | integration | planned | C8, C15 |
| O9 | FR-009, US2 AS5 | `--remove` stops before changing anything, and prints the reinstall command, when the installed wfctl isn't current | unit | planned | C9 |
| O10 | FR-004, US1 AS5 | A failed fetch of the trunk stops the command, and nothing is removed | integration | planned | C10 |
| O11 | FR-005 | The dry run changes nothing: no measurement, no store, and no `workmux remove` | integration | planned | C1 |
| O12 | FR-013, US4 AS1; issue #1287 AC7 | `wfctl install-skills` installs the `wfctl-workspace-cleanup` skill and its command for every agent layer, and neither file names an agent | unit | planned | C11, C12 |
| O13 | FR-012, US4 AS2; issue #1287 AC6 | The skill names only existing commands, and each one exists in `wfctl --help` | unit | planned | C12 |
| O14 | FR-007 | The cleanup never calls `git worktree remove` or passes `--force` to workmux | unit | planned | C1, C7, C23 |
| O15 | FR-001, spec Edge Cases | The main checkout and a worktree with no branch merge, such as `specs-trunk`, are never marked "remove" | integration | planned | C2 |
| O16 | FR-014 | The state push the cleanup runs still leaves review reports out | integration | reused | C16 |
| O18 | FR-015, Clarifications 2026-12-18 | A confirmed handle whose worktree no longer qualifies is kept with its reason, and a handle not passed in is never removed | integration | planned | C18 |
| O19 | FR-016, amended 2026-12-20 | A spec folder with no remote backup, plain or inside the main checkout, keeps its worktree with the reason, and the next one is processed | integration | planned | C19 |
| O20 | FR-012 | With nothing marked "remove", the skill reports it and asks nothing | walkthrough | planned | C22 |
| O21 | removal-hook-measures-branch.md (amended); contracts/worktree-remove-hook.md | With the spec folder inside the worktree, the hook doesn't measure, prints the `ℹ not measured` line naming both commands, and the removal goes on | integration | planned | C20 |
| O22 | plan.md PR-002 | With the spec folder inside the worktree, `--remove` keeps the worktree with "spec folder is inside the worktree" and never runs `workmux remove` for it | integration | planned | C21 |
| O23 | FR-010, US3 AS1; plan.md PR-003 | A plain `workmux remove` through the installed branch build pushes a spec commit holding the branch's `measurement.json`, with no cleanup involved | walkthrough | planned | C24 |
| O24 | contracts/cleanup-cli.md step 3; plan.md PR-004 | A `workmux remove` that exits non-zero or passes 600 s keeps the worktree as not removed, the report names `workmux remove`, and the next handle is still processed | integration | planned | C26 |
| O25 | contracts/cleanup-cli.md step 2 | A handle that isn't a worktree is reported as "no such worktree" and nothing is run for it | integration | planned | C27 |
| O26 | contracts/cleanup-cli.md exit codes | `--remove` exits 0 only when every given handle was removed and the state push didn't fail; the dry run exits 0 when the list printed | integration | planned | C26, C27, C8 |
| O27 | contracts/cleanup-cli.md step 4 | When nothing was removed, `--remove` runs no state push | integration | planned | C27 |
| O28 | SC-004 | Every kept worktree's line has exactly one reason, and the summary counts match the lines | integration | planned | C1, C4 |
| O29 | SC-005 | A plain `workmux remove` takes no more than about 10 seconds longer than on `main`'s build | walkthrough | planned | C24 |
| O17 | spec Edge Cases | Workmux missing from `PATH`, or a malformed list, stops the command with a clear message and removes nothing | integration | planned | C17 |
| O30 | FR-007 | After `workmux remove -k` exits, `--remove` checks that the worktree is gone before deleting the branch, and deletes it only at the commit the merge check passed | integration | planned | C28 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: throwaway repo with `origin`, one merged and one unmerged worktree, fake `workmux` on `PATH` that logs its argv; dry run prints one "remove" and one "keep", and the fake logged only `list` | O1, O11, O14 | yes |
| C2 | new: a branch with no commits, the main checkout, the checkout the command runs from, a `specs-trunk`-style orphan worktree, and a branch that merged `main` into itself and never merged back are all kept; the back-merged one reads "not merged into main" | O2, O15 | yes |
| C3 | new: merged branch with 2 later commits is kept as "2 commits after the merge" | O3 | yes |
| C4 | new: fake `workmux list --json` reports `has_uncommitted_changes` for one merged worktree and `agent_statuses: ["working"]` for another; both kept with their reasons | O4 | yes |
| C5 | new: run `worktree_remove_cmd` on a worktree whose spec folder is in a spec store with an upstream, once with the issue labeled `measure` and once with the label missing; both pushed commits hold `measurement.json` | O5 | yes |
| C6 | new: the hook with `evidence.collect` raising; output has the measure warning and the exit is 0 | O6 | yes |
| C7 | new: `--remove` with two removable worktrees, the first one's spec store upstream unreachable; the fake workmux logs `remove` for the second only, and the report names `wfctl store specs` for the first. A second variant makes the measurement fail instead and checks the report names `wfctl measure` | O7, O14 | yes |
| C8 | new: `--remove` where the state store returns `busy`; the command calls it once after the removals and prints the "not pushed" line. A second variant returns pushed and prints "state pushed" | O8 | yes |
| C9 | new: the installed-wfctl check for each path: in wfctl's repository a `DIRECTORY` install whose files differ from `origin/<trunk>`, one that matches, and one installed from another path; a `VCS` install behind the trunk tip and one at it; an `UNREADABLE` origin; the release check offline; and a non-wfctl repository with an older and the latest version. Only matching files, the tip, and the latest version let `--remove` go on, and every other case stops with its line and remedy | O9 | yes |
| C10 | new: `origin` unreachable; the command exits non-zero, prints the fetch line, and the fake workmux logged nothing | O10 | yes |
| C11 | new or reused: the skill-shipping tests list `wfctl-workspace-cleanup` and its command for the base and `claude` layers | O12 | yes |
| C12 | new: every `wfctl` subcommand named in the skill and its command resolves in the CLI app, and neither file names an agent (`claude`, `.claude/`, `codex`, `copilot`) | O13, O12 | yes |
| C13 | walkthrough W1: throwaway repo with real workmux and the branch build installed: one merged, one unmerged, one merged with an uncommitted edit, one merged with an agent waiting on a tool, and one merged with a later commit; run the skill; the first is removed, each other is kept with its reason, and `git log` on the spec store's remote shows the measurement before the worktree is gone | O1, O3, O4, O5 | |
| C14 | walkthrough: same repo with the spec store's remote unreachable; the worktree stays and the report names the command | O7 | |
| C16 | tests/test_report_sync.py::test_a_report_wfctl_didnt_put_there_stays_out | O16 | |
| C17 | new: no `workmux` on `PATH`, then a fake one printing malformed JSON; both exit non-zero with a message and remove nothing | O17 | yes |
| C18 | new: `--remove` given two handles, one of which gained an uncommitted edit after the listing, plus a third removable worktree not passed in; only the first unchanged handle is removed | O18 | yes |
| C19 | `--remove` on two worktrees whose spec folder is a plain folder, then one inside the main checkout; both stay, each with its reason, and the fake workmux logs no `remove` | O19 | yes |
| C20 | new: hook on a worktree with an in-tree spec folder whose main checkout copy holds an older `measurement.json`; output has the `ℹ not measured` line, exit 0, and the removal isn't stopped | O21 | yes |
| C21 | new: `--remove` on a worktree with an in-tree spec folder; it's kept with the reason, nothing is measured or stored, and the fake workmux logs no `remove` | O22 | yes |
| C22 | walkthrough: every worktree kept; the skill prints the summary and asks nothing | O20 | |
| C23 | new: `--remove` with the module's command runner patched to record every argv; no argv starts with `git worktree remove`, and none contains `--force` | O14 | yes |
| C24 | walkthrough W4: with the branch build installed, `workmux remove` one merged worktree whose issue has no `measure` label by hand; `git log` on the spec store's remote shows the measurement commit, and the removal's time is compared with the same removal under `main`'s build | O23, O29 | |
| C25 | walkthrough W0: `workmux remove` with stdin closed on a merged worktree whose local `main` is behind `origin/main`; the plain form prompts and aborts with exit 0, and `-k` removes without a prompt | Assumptions | |
| C28 | new: the fake exits 0 for `remove -k` but the worktree is still listed, so it's reported not removed and the branch stays; a variant removes it and the branch is deleted; a third moves the branch after the check, so the branch stays and the report says why | O30 | yes |
| C26 | new: the fake workmux exits 1 for the first handle and sleeps past a shortened timeout for the second; both are reported as not removed with `workmux remove` named, a third handle is still removed, and the exit is 1 | O24, O26 | yes |
| C27 | new: `--remove` given only an unknown handle; it prints "no such worktree", runs no step, skips the state push, and exits 1 | O25, O26, O27 | yes |
| C15 | walkthrough: hold the state repository's `index.lock` during a removal; the final state push reports the result | O8 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12: the skill's commands are resolved against the CLI rather than matched as text; C9 compares file contents, not version strings, in wfctl's repository |
| P2 silence reads as success | C7, C8, C10: a failed push, a busy store, and a failed fetch each print a failure line and never read as success; C28: a `workmux remove -k` that exits 0 but leaves the worktree is reported as not removed |
| P3 a presence or count stands in for the condition | C3: the keep reason counts commits after the merge instead of trusting a merged PR; C5 checks the pushed commit holds the file, not that the file exists locally |
| P4 two components compute the same fact and disagree | C1 and C5: the command and the hook both measure, and the command's merge rule is the only one; no second merge check exists in the skill |
| P5 a gate trusts an input the gated actor can change | C18: the worktree's own agent writes the uncommitted-changes and agent-status inputs, so `--remove` checks them again right before each removal |
| P6 a fallback inherits another's state | C2: the orphan `specs-trunk` worktree and the main checkout never reach the merge rule's "remove" path |
| P7 a shipped step can't be invoked | C12 and C13: every command the skill names runs, and the walkthrough runs the skill as an agent would |
| P8 a second host behaves like the first | no: the skill names no agent (`no-hardcoded-agent`), and the command runs the same under any host; C11 checks both layers install |
| P9 install leaves state across versions | C11: installs twice through the existing skill-shipping tests |
| P10 a hand-edited value crashes | C17 |
| P11 instructions contradict the environment | C12 and C13 |

## Escalations

None.

## Assumptions

- `workmux remove -k <handle>` needs no prompt answered when no terminal is attached. C25 (walkthrough W0) confirmed it on 2026-12-18. The plain form prompts, because it compares with the local `main`.
- A fake `workmux` on `PATH` that reads a fixture for `list --json` is close enough to real workmux for the integration cases, since C13 covers the real one.
- `agent_statuses` reads `working` while an agent waits on a tool. C13 checks it with a worktree whose agent is waiting on a tool.

## Completion criteria

- Every `planned` case passes, and every case marked `yes` was seen failing first, committed before its code.
- Every walkthrough case (C13, C14, C15, C22, C24, C25) ran at the final commit and their results are recorded under `Implementation`.
- `wfctl verify` passes at the final commit.

## Assessment

Verdict: gaps

- TR-011 (MINOR) O3 boundaries and two edge cases unshown.
- TR-012 (MINOR) O26 dry-run exit has no case and the busy-store exit is unstated. Decides: maintainer.
- TR-014 (MINOR) Completion criteria say three walkthroughs; the plan has six.
- TR-015 (MINOR) C28's moved-branch variant has no stated exit or report line. Decides: maintainer.
- TR-016 (MINOR) No case asserts `remove -k <handle>` argv, and C13 and C26 don't show the branch's fate.

Reviewed: test-plan.md (planned part) bbac38aca4c19a1008ace42361c5e3367af8cd38 on 2026-12-18T20:55Z

## Open clarifications

None.

## Implementation

W0 (C25), 2026-12-18: both branches were merged into `origin/main` and the local `main` was behind. `workmux remove merged-a < /dev/null` printed "commits not merged into their base", then "Aborted.", and exited 0, so the worktree stayed. `workmux remove -k merged-b < /dev/null` removed the worktree, kept the branch, and exited 0. The maintainer chose `-k` and having the cleanup delete the branch itself.

### Case evidence

Each test was committed failing on its own, with a stub where the code didn't exist yet (`wfctl cleanup` printing nothing, `--remove` doing nothing, `installed_is_current` answering not current with no line, `REMOVE_TIMEOUT` alone). The fixture came first, in 2bbde1e5. Two edits after the failing commit: ecc5764d dropped an unused import from tests/test_cleanup.py, and 39c7fb7a changed C28's summary line from "Removed 1 of 1 worktrees." to the singular the code prints. 3d17cd64 marked C5, C6 and C20 `real_removal_measure`, since the suite now stubs the hook's measurement for every other test.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_cleanup.py::test_the_list_marks_only_the_merged_worktree_and_changes_nothing | failed at 421ba3f6: `AssertionError: assert [] == ['remove  41-done  merged into main at …', …]`; passes at ecc5764d |
| C2 | tests/test_cleanup.py::test_branches_that_merged_nothing_and_checkouts_that_cannot_go_are_kept | failed at 421ba3f6: `AssertionError: assert [] == ['keep    43-empty  not merged into main (no commits of its own yet)', …]`; passes at ecc5764d |
| C3 | tests/test_cleanup.py::test_commits_after_the_merge_keep_the_worktree_and_are_counted (1 and 2 commits) | failed at 421ba3f6: `AssertionError: assert 'keep    46-more  1 commit after the merge' in []`; passes at ecc5764d |
| C4 | tests/test_cleanup.py::test_uncommitted_changes_and_a_working_agent_keep_a_merged_worktree | failed at 421ba3f6: `AssertionError: assert [] == ['keep    47-dirty  uncommitted changes', …]`; passes at ecc5764d |
| C10 | tests/test_cleanup.py::test_an_unreachable_origin_stops_the_list_before_workmux_is_asked | failed at 421ba3f6: `assert 0 == 1`; passes at ecc5764d |
| C17 | tests/test_cleanup.py::test_no_workmux_on_path_stops_with_a_message, tests/test_cleanup.py::test_a_malformed_listing_stops_with_a_message (3 listings) | failed at 421ba3f6: `assert 0 == 1`; passes at ecc5764d |
| C7 | tests/test_cleanup.py::test_a_failed_spec_push_keeps_that_worktree_and_the_next_one_is_still_removed, tests/test_cleanup.py::test_a_failed_measurement_keeps_that_worktree_and_names_wfctl_measure | failed at 11e95576: `assert 0 == 1` (the `--remove` stub exits 0); passes at 39c7fb7a |
| C8 | tests/test_cleanup.py::test_the_state_push_runs_once_after_the_last_removal (busy exits 1, pushed exits 0) | failed at 11e95576: `AssertionError: remove  41-done …` (output was the list) / `assert 0 == 1`; passes at 39c7fb7a |
| C9 | tests/test_currency.py::(10 cases) and tests/test_cleanup.py::test_a_stale_install_stops_the_removal_before_anything_changes | failed at 11e95576: `AssertionError: assert False` where `Currency(current=False, line='', remedy='').current`; `assert "don't match origin/main" in ''`; passes at 39c7fb7a |
| C18 | tests/test_cleanup.py::test_a_handle_that_changed_since_the_list_is_kept_and_no_other_is_removed | failed at 11e95576: `assert 0 == 1`; passes at 39c7fb7a |
| C19 | tests/test_cleanup.py::test_a_spec_folder_with_no_remote_keeps_its_worktree[plain, main-checkout] | replaces the 2026-12-18 test. Both failed before the 2026-12-20 fix with exit 0 and both worktrees removed, and pass after it |
| C21 | tests/test_cleanup.py::test_a_spec_folder_inside_the_worktree_keeps_it_and_nothing_is_saved | failed at 11e95576: `assert 0 == 1`; passes at 39c7fb7a |
| C23 | tests/test_cleanup.py::test_no_command_the_cleanup_runs_removes_a_worktree_with_git_or_force | failed at 11e95576: `AssertionError: … assert False` where `any(argv[:4] == ['workmux', 'remove', '-k', '41-done'] …)`; passes at 39c7fb7a |
| C26 | tests/test_cleanup.py::test_a_failed_or_slow_workmux_keeps_the_worktree_and_the_next_is_removed | failed at 11e95576: `assert 0 == 1`; passes at 39c7fb7a |
| C27 | tests/test_cleanup.py::test_an_unknown_handle_runs_nothing_and_pushes_no_state | failed at 11e95576: `assert 0 == 1`; passes at 39c7fb7a |
| C28 | tests/test_cleanup.py::test_a_removed_worktree_is_measured_and_stored_first_and_its_branch_deleted, tests/test_cleanup.py::test_a_workmux_that_exits_zero_but_leaves_the_worktree_is_not_a_removal, tests/test_cleanup.py::test_a_branch_that_moved_since_the_check_is_kept_after_its_worktree_goes | failed at 11e95576: `AssertionError: assert ['list', '--json'] == ['remove', '-k', '41-done']` / `assert 0 == 1`; passes at 39c7fb7a |
| C5 | tests/test_worktree_remove.py::test_removal_measures_the_branch_and_pushes_the_measurement_with_the_spec_folder (with and without the label) | failed at f1230789: `assert '✓ measured 359-push-specs-to-trunk' in "✓ stored 1 file → …"`; passes at 3d17cd64 |
| C6 | tests/test_worktree_remove.py::test_a_measurement_that_fails_warns_and_the_removal_goes_ahead | failed at f1230789: `assert "⚠ couldn't measure 359-push-specs-to-trunk (no logs to read) — …" in "✓ stored 1 file …"`; passes at 3d17cd64 |
| C20 | tests/test_worktree_remove.py::test_a_spec_folder_inside_the_worktree_is_not_measured_and_the_removal_goes_on | failed at f1230789: `assert 'ℹ not measured: … is inside the worktree — …' in "✓ copied 1 spec file …"`; passes at 3d17cd64 |
| C11 | tests/test_install_skills.py::test_the_cleanup_skill_and_command_reach_every_layer | failed at e4f62024: `AssertionError: assert False` where `(… / 'wfctl-workspace-cleanup' / 'SKILL.md').is_file()` after a successful install; passes at e8cb3091 |
| C12 | tests/test_install_skills.py::test_the_cleanup_skill_names_only_commands_wfctl_has_and_no_agent | failed at e4f62024: `AssertionError: SKILL.md isn't installed`; passes at e8cb3091 |
| C16 | tests/test_report_sync.py::test_a_report_wfctl_didnt_put_there_stays_out | reused, unchanged; the cleanup calls `session.store_state` as the hook does |
| C29 | tests/test_cleanup.py::test_a_listing_entry_with_a_missing_or_wrong_field_stops_with_a_message (4 entries) | can't fail before: supplemental case from the gap analysis, for O17, and `parse_listing` was committed in ecc5764d; passes at 6744234e |
| C30 | tests/test_cleanup.py::test_a_workmux_listing_that_exits_non_zero_stops_with_its_last_line | can't fail before: supplemental case for O17, and `read_listing` was committed in ecc5764d; passes at 6744234e |
| C31 | tests/test_cleanup.py::test_a_workmux_listing_that_hangs_reads_as_never_run | can't fail before: supplemental case for O17, and `read_listing` was committed in ecc5764d; passes at 6744234e |
| C32 | tests/test_cleanup.py::test_a_worktree_with_no_branch_checked_out_is_kept | can't fail before: supplemental case for O15, and `classify` was committed in ecc5764d; passes at 6744234e |
| C33 | tests/test_cleanup.py::test_a_listing_that_fails_on_the_recheck_keeps_every_later_handle | can't fail before: supplemental case for O18, and the recheck was committed in 39c7fb7a; passes at 6744234e |
| C34 | tests/test_cleanup.py::test_a_spec_folder_that_cannot_be_found_keeps_the_worktree | can't fail before: supplemental case for O7, and `_remove_one` was committed in 39c7fb7a; passes at 6744234e |
| C35 | tests/test_cleanup.py::test_a_spec_store_that_raises_keeps_the_worktree | can't fail before: supplemental case for O7, and the `store_specs` step was committed in 39c7fb7a; passes at 6744234e |
| C36 | tests/test_cleanup.py::test_a_state_push_that_raises_is_reported_and_exits_1 | can't fail before: supplemental case for O8 and O26, and the `store_state` step was committed in 39c7fb7a; passes at 6744234e |
| C37 | tests/test_currency.py::test_a_trunk_tree_that_cannot_be_read_stops_the_directory_check, tests/test_currency.py::test_a_git_install_with_no_trunk_tip_to_compare_stops, tests/test_currency.py::test_a_version_that_cannot_be_compared_stops_the_release_check | can't fail before: supplemental case for O9, and `_currency.py` was committed in 39c7fb7a; passes at 6744234e |

The C12 failure is on the installed file being absent, which is what O12 checks, and not on the command names, since no skill file existed before e8cb3091.

Decisions the tests pin that no source stated, for the maintainer to confirm:

1. A busy state store makes `--remove` exit 1, the way `wfctl store state` maps the same outcome (PR-021, TR-012).
2. The checkout the command runs in is kept with "the cleanup runs from this checkout" (PR-009).
3. In wfctl's own repository the file comparison covers `.py` files on both sides, and the remedy pulls the main checkout before reinstalling from it (PR-006).
4. A removal still running after 600 s is reported with its branch left in place, and the loop goes on to the next handle (PR-026).
5. The installed-wfctl check runs after the fetch rather than before it, so a directory install is compared with the trunk as it is on `origin` now. It still runs before workmux is asked anything.

### Gaps

The gap analysis ran on 2026-12-18 at 738fa3bb, which is after the refactor pass. It used branch coverage over the four changed test files (`uv run pytest --cov=wfctl --cov-branch` on tests/test_cleanup.py, tests/test_currency.py, tests/test_install_skills.py and tests/test_worktree_remove.py), read against `git diff -U0` on `wfctl/` from the merge base e91ce57d. C29 - C37 above are the supplemental cases it added. The decisions below still have a branch no test takes:

| Location | Decision | Choice |
| --- | --- | --- |
| wfctl/session/_cleanup.py `_delete_branch`, `_remove_one` | `git update-ref -d` fails while the branch still points at the checked commit, such as on a ref lock, or the branch is already gone when the delete runs | escalated: the worktree is removed by then, and the code reports a failed `git update-ref` with exit 1, or reads a vanished branch as deleted. Neither outcome is stated in `data-model.md` or the contract, and PR-030 is still open. Decides: maintainer |
| wfctl/session/_cleanup.py `_remove_one` | No spec folder resolves for the branch after the measurement | escalated: the code prints "no spec folder ..., nothing to store" and removes the worktree. No source states whether a worktree with no spec folder can go. Decides: maintainer |
| wfctl/install/_currency.py `installed_is_current` | An index install, or any kind other than directory, git or unreadable, in wfctl's own repository | escalated: the code falls through to the release comparison. PR-005 states the rule for a directory install there and for every install elsewhere, but not for an index install there. Decides: maintainer |
| wfctl/session/_cleanup.py `_worktree_paths` | `git worktree list` fails | no test: the command has already resolved the repository root with git, and a failure reads as still listed, so nothing is deleted |
| wfctl/session/_cleanup.py `run_workmux_remove` | workmux is missing when the removal starts | no test: the listing found workmux moments earlier, and the result is the same not-removed path C26 covers |
| wfctl/session/_cleanup.py `_remove_one` | The spec folder lookup raises after it succeeded before the measurement | no test: the first lookup has just succeeded on the same inputs, and the result is the no-spec-folder path above |
| wfctl/session/_cleanup.py `_inside` | `Path.resolve` raises | no test: only an OS error reaches it, and it keeps the worktree |
| wfctl/install/_currency.py `_is_wfctls_repository`, `_python_files`, `_directory`, `_trunk_files` | An unreadable `pyproject.toml`, an installed package with no `.py` files, a failed `git hash-object`, or a trunk file that isn't `.py` | no test: the first falls back to the release check, the next two read as "couldn't tell" like C37, and a non-`.py` trunk file is skipped, which can only make the check stricter |
| wfctl/install/_currency.py `installed_is_current` | Defaults for `version` and `package` | no test: the tests pass both, and the walkthroughs in T032 run the defaults through the installed wfctl |
| wfctl/cli.py `_cleanup_trunk` | `review_trunk` raises | no test: the trunk lookup is the review module's and is tested there, and the command exits 1 before it fetches or lists anything |
| wfctl/cli.py `_latest_release` | The upstream lookup fails or finds no release tag | no test: it reads the network, the tests stub the whole currency check, and C9's offline case covers the None it returns |
| wfctl/cli.py `cleanup_cmd` | Handles without `--remove`, or `--remove` without handles | no test: both refuse with exit 2 before reading the repository, so nothing can change |

### Isolated walkthroughs

These ran on 2026-12-19 in a throwaway repository, not the real environment, and they're kept apart from the automated tests above. The script built its own HOME, XDG folders, a private tmux server, and bare remotes for the repository, the spec store and the state repository. It created every worktree with real `workmux add` (workmux 0.1.286), and the workmux hook ran the `archive-specs` block copied from this repository's `.workmux.yaml`. This branch's build (wfctl 0.34.0 at e537c175) was first on `PATH` in an isolated venv instead of `uv tool install --force .`, since the maintainer asked that the global install stay untouched. The comparison build came from `git archive origin/main` at 3d391ed8 in a second venv. Two runs passed every check: one at 05:19Z with six claims, and one at 05:25Z with eight. A third run on 2026-12-19 at 14:08Z, against the branch's final commit 2aaaec71, passed all eight claims. Its C15 phase also checked that the hook's busy-state warning appears in `wfctl cleanup`'s own output, and it did.

| Case | What ran | Result |
| --- | --- | --- |
| C13 (W1) | `wfctl cleanup`, then `--remove` on the merged worktree, beside an unmerged one, one with an uncommitted edit, one with a commit after its merge, and one whose window reads `working` | PASS: the dry run marked each kept worktree with its reason. `1-merged` was measured, stored, removed with `workmux remove -k`, and its branch deleted. Its `measurement.json` was on the spec remote (commit 9acd31f) before the folder vanished. The fingerprint of each kept worktree (branch tip, status, files, spec folder) didn't change across any phase. |
| C14 (W2) | The spec store's remote set to a missing path, then `--remove 6-store-fails` | PASS: kept with "`wfctl store specs` didn't store the spec folder", exit 1, no measurement on the remote. A failed measurement (`7-measure-fails`, an unreadable records file) was kept the same way and named `wfctl measure`. |
| C15 (W3) | The state repository's `index.lock` held until the hook warned, then `--remove 8-state-busy` | PASS: the hook skipped its state push, and the cleanup's own push afterward printed "committed 1 file in the state dir and pushed it to origin/main". |
| C22 | Both failures undone, `--remove 6-store-fails 7-measure-fails`, then `wfctl cleanup` | PASS: the retry removed both. The list then printed only `keep` lines and "Nothing to remove — 4 worktrees kept." |
| C24 (W4) | `workmux remove -k 9-manual` with no cleanup, and a timed removal under each build | PASS: the hook measured and pushed the measurement before the folder vanished. The removal took about 1.0 s with this branch's build and about 1.6 s with `main`'s, read from the log files' times. The branch's hook also measures the branch, and that added no measurable time. |

A fourth run on 2026-12-19 at 19:22Z used a build of 55b5a186, the commit with the maintainer's and CodeRabbit's fixes, and passed all eight claims. It added four phases: a spec store with no upstream keeps the worktree, the cleanup pushes a branch's own busy state repository, another wfctl first on `PATH` removes nothing, and a spec folder inside the worktree keeps it until the printed commands run.

A fifth run on 2026-12-19 used a build of 4aaea2a and added an epic child phase: the worktree was removed and `40-epic/measurements/16-child/measurement.json` was on the spec remote. All claims passed, and `wfctl verify` passed at 4aaea2a (13280 passed, 1 skipped, 22 expected failures). The new regression tests in tests/test_cleanup.py cover the changes during a removal, which the walkthroughs don't stage. Six of the seven new cases failed before the fix; the unpushed case covers behavior that already worked.

A sixth run on 2026-12-20 used a build of 3c7f426b and added phase 14: two worktrees with a plain spec folder and one with a spec folder inside the main checkout all stayed, each saying no remote holds it. All claims passed, and `wfctl verify` passed at 3c7f426b (13281 passed, 1 skipped, 22 expected failures).

The walkthroughs leave three things unverified:

1. They ran `wfctl cleanup` directly, not the skill through an agent. So asking once, and asking nothing when nothing can go, are checked only by reading `SKILL.md`.
2. The `working` status came from `workmux set-window-status working` with no agent in the pane, rather than from an agent waiting on a tool.
3. When a removal succeeded, `wfctl cleanup` didn't print the hook's output. In C15, the hook's warning about the busy state repository appeared only in the temporary log, even though the cleanup's own push reported the result. Code review run 001 raised the same gap, and the cleanup now prints the hook's `⚠`, `✗` and `ℹ` lines under the removed line (tests/test_cleanup.py::test_a_warning_the_hook_prints_during_a_removal_that_goes_ahead_is_shown). The 14:08Z rerun confirmed the warning now appears under the removed line.

The first real cleanup after merge remains the check in the real environment.

# Test plan: The GitHub tracker backend is built into wfctl

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 88c691ca8a6bd83d55949402d129f54a90e8f86c |
| spec.md | 17ae3e14093e001955ea4307ee8f9e36209323cf |
| plan.md | 73a851103ad0d655fa1d1f9f42e0eadb929f6125 |
| research.md | 873dbef45852459e988397410fdfdd8d68897a7e |
| data-model.md | af37ff726222814bcead7f263fd9992c75f4e8b8 |
| quickstart.md | 1e656f762081f2426e7a2b81b6a0e923025352c4 |
| contracts/cli.md | ced8ba51288f75b7d230c865b8dfb0380efccaab |
| issue #266 | 51a7b3271ebb006204a46ef8e00fda0695abf419 |
| docs/architecture/github-backend-is-built-in.md | 4bd779cc69f753ad5aba25a728efa5c59b9adb99 |
| docs/architecture/design/266-backend-dir-placeholder.md | 1b37fed645346f2dcb00700b40a7df02622e1049 |
| docs/architecture/design/266-github-copies-retired.md | b6e610634aea19cf59aac9eb7837df45ec2bd7ec |
| docs/architecture/deletion-follows-recorded-files.md | a6e185379f41b0e5b462eb91c28a04f6c21522d9 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so it claims no exemption, and each case marked `yes` under `Fails before` is committed failing before the code that makes it pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | github-backend-is-built-in, Decision | A repository whose manifest names `github` and that has no `.agents/trackers/` runs a GitHub verb, and the argv names the script inside the `tracker` package | integration | planned | C1 |
| O2 | github-backend-is-built-in, Decision | A `.agents/trackers/github.json` in the repository is never read; the built-in config's verbs run instead | integration | planned | C2 |
| O3 | github-backend-is-built-in, Decision | A custom backend is still read from `.agents/trackers/<name>.json` | unit | reused | C3 |
| O4 | 266-backend-dir-placeholder, Decision | `{backend_dir}` is filled with the absolute path of the folder the config was read from: the package folder for `github`, `.agents/trackers/` for a custom backend | unit | planned | C4 |
| O5 | 266-backend-dir-placeholder, Decision | A caller parameter named `backend_dir` doesn't replace the backend's folder | unit | planned | C5 |
| O6 | 266-backend-dir-placeholder, Verification | A title containing `{backend_dir}` reaches the argv unchanged | unit | planned | C6 |
| O7 | 266-backend-dir-placeholder, Decision | `validate_config` accepts `{backend_dir}` in every verb, and the shipped GitHub config validates with every script it names present in the package | unit | planned | C7, C8 |
| O8 | github-backend-is-built-in, Decision | Neither `install-skills --tracker github` nor a bare install writes any file under `.agents/trackers/`, and the manifest still records `tracker: github` | integration | planned | C9 |
| O9 | 266-github-copies-retired, Decision step 2 and 3; spec FR-009, SC-003; design.md, What the user sees | An install over a manifest recording GitHub copies that hold an earlier release's bytes deletes them, drops their items, writes no backup, and prints the removal line with the count | integration | planned | C10 |
| O10 | 266-github-copies-retired, Decision step 1; spec FR-009 | A recorded copy that matches no committed version moves to `.wf-skills-backup/`, is recorded as a `retired` backup, and the backup line prints | integration | planned | C11 |
| O25 | 266-github-copies-retired, Verification; data-model.md, Shipped versions | The shipped-versions constant holds exactly the blob ids `git log` reports for each of the six files | unit | planned | C23 |
| O26 | spec FR-008, SC-002, SC-003 | Under `--prune`, the retirement behaves as without it: an edited copy is backed up and recorded, not deleted | integration | planned | C24 |
| O27 | spec FR-006; contracts/cli.md, tracker-check | `wfctl tracker-check github` validates the built-in copy, with no `.agents/trackers/`, and names the package path | integration | planned | C25 |
| O28 | spec FR-012; contracts/cli.md, doctor | On a repository whose tracker isn't `github`, `doctor` prints no unused-copy notice for a `.agents/trackers/github.json` | integration | planned | C13 |
| O11 | 266-github-copies-retired, Decision step 2 | A recorded copy whose item carries a `backup` has that original restored to the path | integration | planned | C12 |
| O12 | 266-github-copies-retired, Decision; deletion-follows-recorded-files | A `github.json` the manifest doesn't record is left on disk by install, and `doctor` prints the unused-copy notice and exits 0 | integration | planned | C13 |
| O13 | 266-github-copies-retired, Decision | The retirement runs without `--prune`, and afterwards `doctor` reports no orphaned or dropped GitHub tracker file | integration | planned | C10, C14 |
| O14 | github-backend-is-built-in, Consequences (amended); spec FR-014; contracts/cli.md; research.md §5 | When the issue is on a board with no column of the requested name, the ⚠ line naming the column and the project reaches the output of `wfctl issue start`, which exits 0; an issue on no board keeps the ℹ line; a closed issue keeps the closed ℹ line | integration | planned | C15, C22, C26, C28 |
| O15 | design.md, Key Assumptions; spec FR-015; research.md §2 | A wheel built from the branch contains every file of `wfctl/tracker/backends/github/`, and each of the five scripts is committed 100755 and ships executable | integration | planned | C16, C27 |
| O23 | contracts/cli.md, install-skills | The first-install prompt reads `wfctl has a GitHub backend built in (via the \`gh\` CLI).`, and no install output names `.agents/trackers/github.json` | integration | planned | C9 |
| O24 | data-model.md, Manifest item rule 3 | A `retired` item is skipped by the gitignore pass, so install adds no `.gitignore` entry for its path | integration | planned | C21 |
| O16 | design.md, Structure | A change to a file of the built-in backend leaves `install.content_hash` unchanged, so `doctor` reports no skills drift for it | unit | planned | C17 |
| O17 | github-backend-is-built-in, Decision | `load_key_pattern` for a repository on `github` returns the built-in config's `key_pattern` with no `.agents/trackers/` present | unit | planned | C1 |
| O18 | spec FR-016 | Every text FR-016 lists describes the built-in backend, names no copied GitHub file, and tells no user to refresh it with `--tracker github` | walkthrough | planned | C18 |
| O19 | design.md, What the user sees; spec US2 scenario 4, SC-004 | A second install after the retirement prints neither line and changes nothing | integration | planned | C14 |
| O20 | spec FR-010, Edge Cases (answered by the user, E1) | A recorded copy that differs from wfctl's and whose item carries a `backup`: install backs the edited copy up beside the earlier backup, then restores the original to the path, and `doctor` reports the restored file as unused | integration | planned | C19 |
| O22 | spec FR-009, Clarifications 2026-12-08 | After cleanup backs up an edited copy, `uninstall-skills` moves it back to its original path; a second install keeps the backup record untouched, and `doctor` doesn't report it | integration | planned | C21 |
| O29 | spec FR-009, Edge Cases; data-model.md rule 5 | When a `retired` record's path is occupied, such as by the original restored in O20, `uninstall-skills` leaves both files and prints the warning naming the backup | integration | planned | C19 |
| O21 | spec Edge Cases; research.md §4 steps 1 - 3 | A recorded GitHub path that is itself a symlink has the link removed and its target kept; one below a symlink is left with the existing warning and its item kept unchanged; one already missing has its item dropped; none of the three is counted as a backup | integration | planned | C20 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: repo on `github` with no `.agents/trackers/`; dispatch `start` captures an argv naming the package's `github-board.sh`, and `load_key_pattern` returns the built-in pattern | O1, O17 | yes |
| C2 | new: repo on `github` with a `.agents/trackers/github.json` whose `view` is `["false"]`; dispatch `view` runs the built-in argv | O2 | yes |
| C3 | tests/test_tracker.py::test_tracker_check_ok | O3 | |
| C4 | new: dispatch through a custom backend whose verb is `["bash", "{backend_dir}/x.sh"]` captures `<repo>/.agents/trackers/x.sh`; the built-in case is covered by C1 | O4 | yes |
| C5 | new: dispatch with `params={"backend_dir": "/tmp/evil"}` still fills the backend's folder | O5 | yes |
| C6 | new: `create` with the title `{backend_dir}` passes the title through literally | O6 | |
| C7 | new: `validate_config` reports no error for `{backend_dir}` in a verb whose `ALLOWED` set doesn't name it | O7 | yes |
| C8 | tests/test_tracker.py::test_shipped_github_config_is_valid_and_its_argv_paths_exist and tests/test_tracker.py::test_every_shipped_tracker_script_is_named_by_a_verb, changed for O7: read the config from the package folder and resolve `{backend_dir}/` tokens instead of `.agents/trackers/` | O7 | yes |
| C9 | tests/test_tracker.py::test_install_tracker_github_copies_config_and_sets_manifest, changed for O8: asserts `.agents/trackers/` stays absent and the manifest names `github`; tests/test_tracker.py::test_install_tracker_github_copies_the_script_its_verbs_invoke and tests/test_install_skills.py::test_a_bare_install_delivers_a_backend_file_the_repo_is_missing are withdrawn with the copy; a new test drives the first-install prompt and asserts `wfctl has a GitHub backend built in` and no `.agents/trackers/github.json` in the output | O8, O23 | yes |
| C10 | new: manifest records the six GitHub files, each written with its bytes from an earlier commit (`git show <first commit>:wfctl/agents/trackers/<f>`); a bare install without `--prune` deletes them, drops the items, writes no backup, and prints `Removed 6 github tracker files` | O9, O13 | yes |
| C11 | new: the recorded `github-board.sh` is edited; install backs it up, records a `retired` item, and prints the backup line | O10 | yes |
| C12 | new: the recorded `github.json` item carries a `backup`; install restores the original to `.agents/trackers/github.json` | O11 | yes |
| C13 | new: an unrecorded `.agents/trackers/github.json`; install keeps it, and `doctor` prints `isn't used` and exits 0; the same file in a repository whose tracker is `jira` gets no notice | O12, O28 | yes |
| C14 | new: after C10's install, a second install prints neither line, and `doctor` lists no `.agents/trackers/` path | O13, O19 | yes |
| C15 | new, in tests/test_github_tracker_scripts.py: `github-board.sh` against a stubbed `gh` returning a board titled `wfctl` whose `Status` options lack "In Progress" prints `⚠ github board: no column "In Progress" on project 'wfctl'` on stdout and exits 0 | O14 | yes |
| C16 | `.github/scripts/check_wheel_contents.py`, extended for O15 to compare `wfctl/tracker/backends` against `git ls-files` with modes; run against a built wheel as its docstring says | O15 | yes |
| C17 | new: `content_hash` of a bundle is unchanged after editing `tracker/backends/github/github.json` | O16 | |
| C18 | walkthrough: `uv run wfctl install-skills`, then `grep -rn -e "trackers/github" -e "--tracker"` over every text FR-016 lists, `uv run wfctl install-skills --help`, and read each hit, and run `uv run wfctl issue start 266` in a worktree with `.agents/trackers/` deleted | O18, O1 | |
| C19 | new: recorded `github.json` edited, its item carrying a `backup`; install leaves the original at the path, the edited copy beside the earlier backup, and `doctor` prints `isn't used`; then `uninstall-skills` leaves both files and prints `exists, so its backup` | O20, O29 | yes |
| C21 | new: after C11's install, run install again and `doctor`, then `uninstall-skills`; the second install and `doctor` leave the `retired` record alone and print nothing about it, `.gitignore` gains no entry for its path, and uninstall restores the edited `github-board.sh` to `.agents/trackers/` | O22, O24 | yes |
| C22 | new, in tests/test_github_tracker_scripts.py: the same stub with the issue on no board prints the existing ℹ line and no ⚠ | O14 | |
| C20 | new: one recorded GitHub path is a symlink to a file outside `.agents/`, one sits below a symlinked directory, and one is missing; install removes the first link and keeps its target, warns about the second and keeps its item in `items` without `orphaned`, drops the third's item, and counts only the first in the removal line; `doctor` then reports nothing for the kept item | O21 | yes |
| C28 | new, in tests/test_github_tracker_scripts.py: `stop --only-from "In Progress"` on a closed issue whose board lacks the column prints the closed ℹ line and no ⚠ | O14 | yes |
| C23 | new: rebuild each file's set from `git log --format= --raw -- wfctl/agents/trackers/<f>` only, ignoring the deleting commit's all-zero id, and compare with the constant; fail, not skip, with a message naming `fetch-depth: 0` when the clone is shallow; CI's `test` job checks out full history | O25 | yes |
| C24 | new: C11's setup run with `install-skills --prune --yes`; the edited copy is backed up and recorded `retired`, exactly as without `--prune` | O26 | yes |
| C25 | new: `wfctl tracker-check github` in a repository with no `.agents/trackers/` exits 0 and names `tracker/backends/github/github.json` | O27 | yes |
| C26 | new: dispatch `start` through a patched built-in folder whose `github-board.sh` stub prints the ⚠ line on stdout and exits 0; `wfctl issue start` output carries the line | O14 | yes |
| C27 | new: `git ls-files -s wfctl/tracker/backends/github/*.sh` reports 100755 for all five scripts | O15 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C6: a title that matches the placeholder pattern must not be rewritten |
| P2 silence reads as success | C15: a board with no such column warns instead of exiting quietly |
| P3 presence stands in for the condition | C13: a `github.json` that exists is not taken as the backend in use |
| P4 two components compute the same fact and disagree | C1: dispatch and `load_key_pattern` both resolve `github` to the package; C14: install and `doctor` agree no GitHub copy is wfctl's |
| P5 a gate trusts an input the gated actor can change | C5: a caller-supplied `backend_dir` can't redirect the script |
| P6 a fallback inherits another's state | C2: a repository's `github.json` isn't picked up as a fallback for the built-in config |
| P7 a shipped step can't be invoked by the agent | C18: `wfctl issue start` runs from the worktree hook with no copied files |
| P8 a second host behaves like the first | C16: the wheel, not the source tree, carries the scripts and their mode |
| P9 install leaves state behind across versions | C10, C11, C12, C14, C21, C24: upgrade from a recorded install holding an earlier release's bytes, then a repeat install, with and without `--prune` |
| P10 a hand-edited value crashes | no: the change reads no new hand-edited value; a malformed custom config keeps today's handling, covered by tests/test_tracker.py::test_tracker_check_reports_a_non_object_document |
| P11 instructions contradict the environment | C18: the skill and the hook comment match the installed tree |

## Escalations

- E1  Answered. No source said what the retirement does when a recorded copy differs from the built-in one and its item also carries a `backup` of an earlier original. The user chose on 2026-12-08, at specify, to back up the edited copy beside the earlier backup and restore the original; spec FR-010 states it, and O20 tests it.

## Assumptions

- The board column lookup in `github-board.sh` can be exercised with a stub `gh` on `PATH`, as other script tests do.
- CI's `wheel` job runs `check_wheel_contents.py`, so C16 fails there before the `graft` line exists; locally it needs the build steps in its docstring.
- Tests that configure a backend named `github` use the `stub_github_backend` fixture (research.md §6), so no case calls the real `gh`.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing first, committed failing where the policy asks.
- The existing tests research.md lists under "Existing tests" are withdrawn or changed as it says, each in the commit that removes what it covered, and the commit says why.
- The `stub_github_backend` fixture patches both the module function and the package re-export, so no stub leaks between tests.
- No escalation is open.
- The three commands in the definition of done are green.

## Assessment

Verdict: gaps

- PR-007: C20's "keeps its item" doesn't say the below-symlink item lands in `items` with no `orphaned` key, so it can pass while `doctor` reports the path as orphaned
- PR-011: C18's grep pattern `trackers/github\|tracker github` misses the `--tracker <name>` passages in `opening-a-change` and `start-session` and the `--tracker` help text that FR-016 lists
- PR-016: C23 rebuilds the shipped-versions set from `git log`, and CI's test job checks out one commit, so the case can't check the constant in CI
- PR-017: C23 also reads `wfctl/tracker/backends/github/` history, so every future backend fix fails it, against data-model's "never grows"
- PR-018: C9 withdraws two named tests, and about ten other `test_install_skills.py` tests that assert the copy, the fill branch or doctor's GitHub scan aren't listed as withdrawn or changed

Reviewed: plan.md 73a851103ad0d655fa1d1f9f42e0eadb929f6125 on 2026-12-08T20:45Z

## Open clarifications

None.

## Implementation

Every `Inputs` row was recomputed before the completion record and matches.

| Case | Test | Result |
| --- | --- | --- |
| C1 | tests/test_tracker.py::test_a_github_repo_with_no_trackers_folder_runs_the_built_in_backend | failed at 1d8db97d, passes at ee526b65 |
| C2 | tests/test_tracker.py::test_a_repos_own_github_json_is_never_read | failed at 1d8db97d, passes at ee526b65 |
| C3 | tests/test_tracker.py::test_tracker_check_ok | reused, passes |
| C4 | tests/test_tracker.py::test_backend_dir_names_a_custom_backends_own_folder | failed at 1d8db97d, passes at ee526b65 |
| C5 | tests/test_tracker.py::test_a_caller_cannot_replace_backend_dir | failed at 1d8db97d, passes at ee526b65 |
| C6 | tests/test_tracker.py::test_a_title_spelling_the_placeholder_reaches_the_command_unchanged | passes; not expected to fail before |
| C7 | tests/test_tracker.py::test_validate_config_accepts_backend_dir_in_any_verb | failed at 1d8db97d, passes at ee526b65 |
| C8 | tests/test_tracker.py::test_shipped_github_config_is_valid_and_its_argv_paths_exist, test_every_shipped_tracker_script_is_named_by_a_verb | failed at 1d8db97d, passes at ee526b65 |
| C9 | tests/test_tracker.py::test_install_tracker_github_records_the_choice_and_copies_nothing, test_first_install_offers_the_built_in_github_backend | failed at 1d8db97d, passes at ee526b65 |
| C10 | tests/test_install_skills.py::test_a_bare_install_removes_the_github_copies_an_older_install_recorded | failed at b4ceaa45, passes at 19ec1222 |
| C11 | tests/test_install_skills.py::test_an_edited_github_copy_is_backed_up_and_recorded_before_it_goes[flags0] | failed at b4ceaa45, passes at 19ec1222 |
| C12 | tests/test_install_skills.py::test_a_github_copy_that_replaced_an_original_puts_the_original_back | failed at b4ceaa45, passes at 19ec1222 |
| C13 | tests/test_install_skills.py::test_an_unrecorded_github_json_is_kept_and_reported_as_unused, test_a_github_json_beside_another_backend_gets_no_notice | the first failed at b4ceaa45, passes at ba4c9033; the jira half passes before, as expected, since no notice existed |
| C14 | tests/test_install_skills.py::test_a_second_install_after_the_cleanup_changes_nothing | failed at b4ceaa45, passes at 19ec1222 |
| C15 | tests/test_github_tracker_scripts.py::test_a_board_without_the_column_warns_on_stdout_and_exits_0, test_an_item_with_no_column_set_says_so_in_the_warning | failed at b4ceaa45, passes at d5698953 |
| C16 | `.github/scripts/check_wheel_contents.py` against a built wheel | failed at 1d8db97d ("git tracks no files under wfctl/tracker/backends"), passes at ee526b65 and at HEAD |
| C17 | tests/test_bundle.py::test_a_change_to_the_built_in_github_backend_leaves_the_bundle_hash_alone | passes; not expected to fail before |
| C18 | walkthrough | see below |
| C19 | tests/test_install_skills.py::test_an_edited_copy_beside_an_earlier_backup_keeps_both_files | failed at b4ceaa45, passes at ba4c9033 |
| C20 | tests/test_install_skills.py::test_a_symlinked_or_missing_github_copy_is_handled_without_a_backup, test_github_copies_below_a_symlink_are_left_and_kept_on_record | failed at b4ceaa45, passes at 19ec1222. Split into two tests, since all six copies share one folder, so one install can't hold a copy below a symlinked folder and a copy that is a symlink |
| C21 | tests/test_install_skills.py::test_uninstall_restores_a_retired_github_copy_and_installs_leave_its_record | failed at b4ceaa45, passes at 19ec1222 |
| C22 | tests/test_github_tracker_scripts.py::test_an_issue_on_no_board_keeps_its_info_line | passes; not expected to fail before |
| C23 | tests/test_install_skills.py::test_the_shipped_versions_hold_every_committed_copy_of_the_github_backend | failed at b4ceaa45 against an empty stub, passes at 19ec1222 |
| C24 | tests/test_install_skills.py::test_an_edited_github_copy_is_backed_up_and_recorded_before_it_goes[flags1] | failed at b4ceaa45, passes at 19ec1222 |
| C25 | tests/test_tracker.py::test_tracker_check_github_validates_the_built_in_copy | failed at 1d8db97d, passes at ee526b65 |
| C26 | tests/test_tracker.py::test_a_board_warning_reaches_the_output_of_wfctl_issue_start | escalated as E2; passed at b4ceaa45, before d5698953 |
| C27 | tests/test_bundle.py::test_every_github_backend_script_is_committed_executable | failed at 1d8db97d, passes at ee526b65 |
| C28 | tests/test_github_tracker_scripts.py::test_stop_checks_closed_and_its_guard_before_it_warns | failed at b4ceaa45, passes at d5698953 |

One case was added outside the plan: tests/test_change_cli.py::test_a_backend_that_declines_fields_is_skipped_and_says_how_to_fix_it now expects the remedy for a built-in backend. It failed at 5384417e and passes at b0eb37b2.

C18 walkthrough, on b0eb37b2:

1. `uv run wfctl install-skills --prune --yes --agent claude` in this worktree removed the six copies an older install recorded, with no backup, since each matched a shipped version. `uv run wfctl doctor` then exited 0.
2. The grep over every text FR-016 lists finds no advice to refresh the GitHub backend with `--tracker github`. The remaining `.agents/trackers` hits describe a custom backend. Accepted records and test fixtures keep their history.
3. `uv run wfctl install-skills --help` says `github` is built into wfctl and updated with it.
4. `uv run wfctl tracker-check github` names `wfctl/tracker/backends/github/github.json`, and `uv run wfctl issue view 266` reads the issue through the built-in backend with no `.agents/trackers/` folder. `wfctl issue start 266` wasn't run, since it writes to the project board; C1 and C26 cover its dispatch.

Gap analysis: branch coverage over the six changed test files, compared with `git diff -U0 9eb9d7da HEAD -- wfctl/`, leaves two changed branches unreached.

1. `cli.py`, the retirement step's `if _BASE_LAYER in items` false branch. It's reached only by an install that writes no base layer. The old copies are recorded under the base layer, so the next base install retires them. No test added.
2. `_tracker.py` `_shown_path`, the `ValueError` branch. It's reached only when the built-in config is missing or invalid, which C8 guards against. No test added.

## Escalations (implementation)

- E2  Open, for the maintainer. C26 is marked `yes` under `Fails before`, but it passed before the board change. It checks that `wfctl issue` passes a verb's stdout through, which was already true, so it guards the path the warning needs and couldn't fail first. The PR body names this entry.

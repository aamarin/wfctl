# Test plan: Run the test suite with pytest-xdist on four workers

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scans/936-evaluation.md | 4634b21c6fc738e6f6b9c0c40477ad1f50497d06 |
| 828-session-verify-durations/spec.md on specs-trunk | 35e0b3a504362dd77965039ab841bb7992ee75ed |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters no wfctl
command, output, or file. It changes test fixtures, a dev dependency, and the
commands that run the tests. No exemption is claimed. The two cases marked
`yes` are committed failing before the change that makes them pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #942, "Why" item 1 | No test deletes or rewrites the shipped `wfctl/contracts/status-payload.json` or `wfctl/_pipeline.py` | integration | planned | C1, C2 |
| O2 | issue #942, "Why" item 2 | A test that a reader stays linear passes on a busy machine, and still fails when the reader takes more than its limit of CPU time | unit | planned | C3, C4 |
| O3 | issue #942, "Why" item 3 | The two missing-bundle tests pass whatever the length of the `bundle` path | integration | planned | C5 |
| O4 | issue #942, "What this issue does" item 1 | Two tests that build a wheel at the same time don't share a build folder | integration | planned | C6 |
| O5 | issue #942, "Also in this issue" item 1 | The `bundle` folder is named from a counter, and its setup doesn't list the temp folder | integration | planned | C7, C11 |
| O6 | issue #942, "Also in this issue" item 2 | Each of the five repositories is built once per process and copied, and a test that changes its copy doesn't change the next test's copy | integration | planned | C8, C11, C16 |
| O7 | issue #942, "Also in this issue" items 2 and 3 | The `repos` worktrees and remote belong to the copy, never the template, in `test_review_gate`, `test_pre_open`, and `test_record_gate` | integration | planned | C9, C11 |
| O8 | issue #942, "What this issue does" item 2 | `wfctl verify` runs the whole suite on four workers, and so does the light list when it selects the whole suite. When the light list selects single files, it runs them on one process, since starting the workers takes longer than it saves | integration | planned | C10, C12 |
| O9 | issue #942, "What this issue does" item 2 | Both CI legs run the suite on four workers, and the 3.13 leg still reports coverage | end-to-end | planned | C13 |
| O10 | issue #942, "What this issue does" item 1 | The whole suite passes on four workers several times in a row, with the same number of tests as a serial run | end-to-end | planned | C11 |
| O12 | SC-004 in the spec for #828, which #920 keeps out of the linear-time tests | Reading and summarizing 200 branch logs takes under 2 seconds of elapsed time, on a busy machine too, and a read slowed by anything other than the machine's load still fails, even when only a process's first read is slow. As on `main`, this covers the read and the summary, not the command's startup | integration | planned | C15 |
| O11 | issue #942, "Done when" | Wall time and user plus system time, before and after, on the same machine, are in the PR body | walkthrough | accepted risk (maintainer, in the agent session on 2026-12-25) | C14 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a check around every test in `tests/test_contract_regenerate.py` that both shipped files keep their inode, modification time, and content | O1 | yes |
| C2 | tests/test_status_contract.py::test_the_command_emits_the_same_version_with_the_shape_file_absent, run against a copy of the package, and asserting the copy is what ran | O1 | |
| C3 | walkthrough: run every test that a reader stays linear, with the machine loaded by more busy processes than it has CPUs, before and after. The ones with a fixed limit are the five `linear_time` tests in `tests/test_review_gate.py` (eight cases) and `test_the_agents_check_stays_fast_on_a_long_paragraph` in `tests/test_arch_records.py`. The ones with a ratio are the tests in `tests/test_sections.py` that call `_growth` | O2 | |
| C4 | walkthrough: a local edit that makes a timed reader quadratic, once for a reader with a fixed limit and once for one with a ratio, and the tests fail | O2 | |
| C5 | walkthrough: tests/test_install_skills.py::test_doctor_errors_on_a_missing_bundle and test_install_skills_errors_on_a_missing_bundle, run over a range of `--basetemp` lengths, before and after | O3 | |
| C6 | tests/test_packaging.py::test_the_shipped_shape_file_is_a_member_of_the_built_wheel, building from a copy, and asserting that the copy starts without `build/` or an `egg-info` folder and that the build wrote `build/` there | O4 | |
| C7 | new: two `bundle` folders in one process get consecutive counter names, and naming one lists no folder | O5 | |
| C8 | new: for each of the five repositories, a change to every file in one copy doesn't appear in the next copy, and making the next copy starts no process | O6 | |
| C9 | new: `git worktree list`, the remote URL, and each worktree's git folder in `repos` all resolve under the test's own `tmp_path` | O7 | |
| C10 | new: `changed_tests.py` passes `-n 4` to pytest when it selects the whole suite, and not when it selects single files | O8 | yes |
| C11 | walkthrough: at least three whole-suite runs in a row on four workers, comparing the pass count with a serial run | O5, O6, O7, O10 | |
| C12 | walkthrough: `wfctl verify` and `wfctl check config` pass with the edited `wfctl.json`, and the test step reports four workers | O8 | |
| C13 | walkthrough: the PR's `test (3.11)` and `test (3.13)` jobs pass on four workers, and the 3.13 coverage total matches a serial run on `main`, or the difference is explained | O9 | |
| C14 | walkthrough: timed serial and parallel runs on this machine, with load recorded | O11 | |
| C15 | tests/test_timings.py::test_200_branch_logs_compute_in_under_two_seconds, measuring elapsed time over up to five tries, each a new process with new logs, run on a quiet machine, on a loaded one, with a delay added to every read, and with a delay added to only the first read of a process | O12 | |
| C16 | new: the `agent_dir`, `storyctl_dir`, and `repos` fixtures start no `git init`, `commit`, or `clone` once their repository is built | O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5: the wrapped output is matched with its line breaks folded, at several path lengths |
| P2 silence reads as success | C11: the pass count is compared with a serial run, so a worker that dropped tests doesn't read as a pass |
| P3 presence stands in for the condition | C1: compares inode, time, and content, since a file restored afterwards still exists |
| P4 two components disagree | C10, C12: `wfctl.json` and `changed_tests.py` both run the whole suite |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | C8, C9: a copy must not reach the template it came from |
| P7 shipped step can't be invoked | C12: the edited verify command runs |
| P8 second host behaves like the first | C13: CI runs it on a different machine and on two Python versions |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: no input is parsed |
| P11 instructions contradict the code | `AGENTS.md` and `README.md` are updated with the command, checked in review |

## Escalations

None.

## Assumptions

- The live scenario tests belong to `1245-live-scenarios`, so this branch
  doesn't edit them. One that isn't safe in parallel goes to the maintainer.
- `faults.command` in `wfctl.json` stays serial, since #942 doesn't ask to
  change it.

## Completion criteria

- Every planned case has its evidence under `Implementation`.
- C13 runs only once the PR is open, so it's the one case still pending when the
  change is handed off.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) 8ed5d90c87bf2ba6bbc17e1f81740c8e6d28a9aa on 2026-12-25T15:09Z

## Open clarifications

- C14 answered: maintainer: "Accept the existing performance measurements. No additional benchmarking is required." The measured commits have to be told apart from the final one, and the load caveats kept (said in the agent session on 2026-12-25). This changed O11's disposition after the review above, and nothing else in the planned part.

## Implementation

Coverage: read by hand. The branch changes no file under `wfctl/`, so a coverage run of that package has no changed line to report. The decisions read are the ones in `.github/scripts/changed_tests.py` and the test fixtures.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_contract_regenerate.py::_shipped_files_are_left_alone, around all six tests | failed at bb764cd1: `AssertionError: this test rewrote a file wfctl ships`, once for each of the six tests; passes at edda4954 |
| C2 | tests/test_status_contract.py::test_the_command_emits_the_same_version_with_the_shape_file_absent | reused, now runs a copy of the package without the file and asserts the copy is what was imported; the expected version is unchanged; passes at edda4954 |
| C3 | walkthrough, every linear-time test with 48 busy processes on 6 CPUs | ran at 4c2dd9a9: all 21 passed, 9 with a fixed limit and 12 with a ratio, with the load running throughout. Before the change, 5 of the 8 `linear_time` cases in `test_review_gate.py` failed under the same load, and the ratio tests passed |
| C4 | walkthrough, a pytest plugin that makes both readers quadratic | ran at 4c2dd9a9: all 8 fixed-limit cases in `test_review_gate.py` failed, and so did all 12 ratio tests in `test_sections.py` |
| C5 | walkthrough, both missing-bundle tests over 23 `--basetemp` lengths | ran at 4c2dd9a9: all 23 passed. The old tests failed at 3 of the same 23 |
| C6 | tests/test_packaging.py::test_the_shipped_shape_file_is_a_member_of_the_built_wheel | reused, now builds from a copy of the tracked files and asserts the copy starts without build output and that `build/` appeared in it (TR-001); passes at edda4954 |
| C7 | tests/test_shared_fixtures.py::test_a_bundle_folder_is_counted_without_listing_the_temp_folder | can't fail before: the function it calls is new. It fails if naming a folder lists any folder (TR-002); passes at edda4954 |
| C8 | tests/test_shared_fixtures.py::test_a_change_to_one_copy_never_reaches_the_next, once for each of the five repositories | can't fail before: the templates are new. It fails if the second copy starts any process (TR-003); passes at edda4954 |
| C16 | tests/test_shared_fixtures.py::test_a_fixture_copies_its_repository_instead_of_building_one, once for each of `agent_dir`, `storyctl_dir`, and `repos` | can't fail before: the templates are new. With `from_template` replaced by one that builds every time, it failed for all three with `started ['git', 'init', ...]` (TR-003); passes at edda4954. `init_git` and `git_repo` are plain functions, which C8 calls directly |
| C15 | tests/test_timings.py::test_200_branch_logs_compute_in_under_two_seconds | corrects this branch's own change to a CPU limit, which CodeRabbit found on PR #1398, and the first correction, whose tries shared one process (TR-007). Ran at 4c2dd9a9: with 48 busy processes on 6 CPUs for the whole run, it passed 10 of 10. With 2.2 s of sleep added to every read it failed, and with the sleep added to only the first read of each process it failed, with all five tries at 2.31 or 2.32 s. Without the retries, 9 of 15 reads under that load went over 2 s, while none used more than 0.18 s of CPU; passes at 4c2dd9a9 |
| C9 | tests/test_shared_fixtures.py::test_the_review_repositories_lead_only_to_their_own_copy | can't fail before: shows behavior the change keeps; passes at edda4954 |
| C10 | tests/test_changed_tests.py::test_the_whole_suite_runs_on_four_workers and test_a_few_test_files_run_without_workers | the first failed at bb764cd1: `assert 'pytest -q' == 'pytest -q -n 4'`; the second passed there, since it shows behavior the change keeps; both pass at edda4954 |
| C11 | walkthrough, whole-suite runs on four workers | ran at 4c2dd9a9: 14690 passed, 1 skipped, and 22 xfailed, the same as at edda4954. Before three tests were added, seven full runs across c22f0c3f, 68f64670, and eeec7fb3 each gave 14687 passed, the same as the serial run. No serial run was repeated at the new count |
| C12 | walkthrough, `wfctl check config` and `wfctl verify` | ran at 4c2dd9a9: `wfctl verify` passed with its test step on four workers. `check config` passed when `wfctl.json` changed, and the file hasn't changed since |
| C13 | walkthrough on the PR's CI jobs | ran at 4c2dd9a9, in PR #1398's CI: `test (3.11)` passed in 11 min 2 s and `test (3.13)` in 15 min 42 s, both on four workers. The 3.13 coverage total is 26,257 statements with 612 missed (98%), the same as the serial run on `main` at 18559df5 (TR-004) |
| C14 | walkthrough, times below | timed at c22f0c3f and eeec7fb3, not at the final commit: 2035.4 s on one worker and 669.6 s on four, against 2666.5 s on one worker before the change. The three commits since change only tests and `AGENTS.md`, and a serial run takes 34 minutes on a quiet machine. The four-worker check at 4c2dd9a9 took 846.7 s, with the machine's other load not recorded. The maintainer accepted these times on 2026-12-25, so no run was repeated at 4c2dd9a9 |

Times on one machine with 6 CPUs (3 cores, 2 threads each). "Overlap" is the
share of samples in which another worktree was also running pytest. The runs with
a high overlap have less reliable wall times than CPU times. None of these runs is
at the final commit, 4c2dd9a9.

| Run | Commit | Wall | User plus system | Overlap |
| --- | --- | --- | --- | --- |
| before, serial | 18559df5 | 2666.5 s | 2623.7 s | 48% |
| after, serial | c22f0c3f | 2135.4 s | 2088.2 s | 38% |
| after, 3 workers | c22f0c3f | 865.8 s | 2573.7 s | 0% |
| after, 4 workers, run 1 | c22f0c3f | 740.7 s | 2852.3 s | 0% |
| after, 4 workers, run 2 | c22f0c3f | 781.1 s | 2724.3 s | 72% |
| after, 4 workers, run 3 | c22f0c3f | 717.0 s | 2529.4 s | 0% |
| after, 6 workers | c22f0c3f | 669.1 s | 3228.6 s | 0% |
| after, 4 workers, run 4 | eeec7fb3 | 669.6 s | 2499.4 s | 0% |
| after, serial, run 2 | eeec7fb3 | 2035.4 s | 1984.1 s | 0% |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | tests/conftest.py, `from_template`, the branch that removes a template whose build failed | no test: a failed build already fails the test that asked for it, and the branch only keeps the next test's error honest |
| G2 | tests/conftest.py, `from_template`, the assertion that refuses a folder already holding a repository | no test: it only guards test setup, and a test that trips it fails with the reason |

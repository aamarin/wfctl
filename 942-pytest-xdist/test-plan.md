# Test plan: Run the test suite with pytest-xdist on four workers

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scans/936-evaluation.md | 4634b21c6fc738e6f6b9c0c40477ad1f50497d06 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters no wfctl
command, output, or file. It changes test fixtures, a dev dependency, and the
commands that run the tests. No exemption is claimed. The two cases marked
`yes` are committed failing before the change that makes them pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #942, "Why" item 1 | No test deletes or rewrites the shipped `wfctl/contracts/status-payload.json` or `wfctl/_pipeline.py` | integration | planned | C1, C2 |
| O2 | issue #942, "Why" item 2 | A linear-time test passes on a busy machine, and still fails when the reader takes more than its limit of CPU time | unit | planned | C3, C4 |
| O3 | issue #942, "Why" item 3 | The two missing-bundle tests pass whatever the length of the `bundle` path | integration | planned | C5 |
| O4 | issue #942, "What this issue does" item 1 | Two tests that build a wheel at the same time don't share a build folder | integration | planned | C6 |
| O5 | issue #942, "Also in this issue" item 1 | The `bundle` folder is named from a counter, and its setup doesn't list the temp folder | integration | planned | C7, C11 |
| O6 | issue #942, "Also in this issue" item 2 | Each of the five repositories is built once per process and copied, and a test that changes its copy doesn't change the next test's copy | integration | planned | C8, C11 |
| O7 | issue #942, "Also in this issue" items 2 and 3 | The `repos` worktrees and remote belong to the copy, never the template, in `test_review_gate`, `test_pre_open`, and `test_record_gate` | integration | planned | C9, C11 |
| O8 | issue #942, "What this issue does" item 2 | `wfctl verify` runs the whole suite on four workers, and so does the light list when it selects the whole suite | integration | planned | C10, C12 |
| O9 | issue #942, "What this issue does" item 2 | Both CI legs run the suite on four workers, and the 3.13 leg still reports coverage | end-to-end | planned | C13 |
| O10 | issue #942, "What this issue does" item 1 | The whole suite passes on four workers several times in a row, with the same number of tests as a serial run | end-to-end | planned | C11 |
| O11 | issue #942, "Done when" | Wall time and user plus system time, before and after, on the same machine, are in the PR body | walkthrough | planned | C14 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a check around every test in `tests/test_contract_regenerate.py` that both shipped files keep their inode, modification time, and content | O1 | yes |
| C2 | tests/test_status_contract.py::test_the_command_emits_the_same_version_with_the_shape_file_absent, run against a copy of the package, and asserting the copy is what ran | O1 | |
| C3 | walkthrough: run every test that times a reader in this process, with the machine loaded by more busy processes than it has CPUs, before and after | O2 | |
| C4 | walkthrough: `wfctl fault run` or a local edit that makes one timed reader quadratic, and its test fails | O2 | |
| C5 | walkthrough: tests/test_install_skills.py::test_doctor_errors_on_a_missing_bundle and test_install_skills_errors_on_a_missing_bundle, run over a range of `--basetemp` lengths, before and after | O3 | |
| C6 | tests/test_packaging.py::test_the_shipped_shape_file_is_a_member_of_the_built_wheel, building from a copy | O4 | |
| C7 | new: two `bundle` folders in one process get consecutive counter names | O5 | |
| C8 | new: a commit and a config change in one copy of each `conftest.py` template don't appear in the next copy | O6 | |
| C9 | new: `git worktree list`, the remote URL, and each worktree's git folder in `repos` all resolve under the test's own `tmp_path` | O7 | |
| C10 | new: `changed_tests.py` passes `-n 4` to pytest when it selects the whole suite, and not when it selects single files | O8 | yes |
| C11 | walkthrough: at least three whole-suite runs in a row on four workers, comparing the pass count with a serial run | O5, O6, O7, O10 | |
| C12 | walkthrough: `wfctl verify` and `wfctl check config` pass with the edited `wfctl.json`, and the test step reports four workers | O8 | |
| C13 | walkthrough: the PR's `test (3.11)` and `test (3.13)` jobs pass on four workers, and the 3.13 summary holds the coverage table | O9 | |
| C14 | walkthrough: timed serial and parallel runs on this machine, with load recorded | O11 | |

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

Verdict: gaps

- TR-001 (MAJOR) C6 passes today, so it doesn't show that the two wheel builds stop sharing a folder.
- TR-002 (MAJOR) No case shows that `bundle` setup stops listing the temp folder.
- TR-003 (MAJOR) No case shows that each repository is built once and then copied.
- TR-004 (MAJOR) C13 checks that a coverage table exists, not that its figure is complete.
- TR-005 (MINOR) C10 checks a single-file outcome that O8 doesn't state.
- TR-006 (MINOR) C3 doesn't name the timed tests, and C4 checks one of the two ways they measure.

Reviewed: test-plan.md (planned part) 4b727c03c1006ba7d33ae9a8aab4883bcf84481d on 2026-12-25T05:12Z

## Open clarifications

None.

## Implementation

Coverage: read by hand. The branch changes no file under `wfctl/`, so a coverage run of that package has no changed line to report. The decisions read are the ones in `.github/scripts/changed_tests.py` and the test fixtures.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_contract_regenerate.py::_shipped_files_are_left_alone, around all six tests | failed at bb764cd1: `AssertionError: this test rewrote a file wfctl ships`, once for each of the six tests; passes at eeec7fb3 |
| C2 | tests/test_status_contract.py::test_the_command_emits_the_same_version_with_the_shape_file_absent | reused, now runs a copy of the package without the file and asserts the copy is what was imported; the expected version is unchanged; passes at eeec7fb3 |
| C3 | walkthrough, every timed test with 48 busy processes on 6 CPUs | ran at eeec7fb3: 5 of the 8 `linear_time` tests in the old `test_review_gate.py` failed. After the change, all 10 fixed-limit tests in `test_review_gate.py`, `test_timings.py`, and `test_arch_records.py` passed, and so did all 12 ratio tests in `test_sections.py`. The old ratio tests also passed |
| C4 | walkthrough, a pytest plugin that makes both readers quadratic | ran at eeec7fb3: all 8 fixed-limit tests in `test_review_gate.py` failed, and so did all 12 ratio tests in `test_sections.py` |
| C5 | walkthrough, both missing-bundle tests over 23 `--basetemp` lengths | ran at eeec7fb3: all 23 passed. The old tests failed at 3 of the same 23 |
| C6 | tests/test_packaging.py::test_the_shipped_shape_file_is_a_member_of_the_built_wheel | reused, now builds from a copy of the tracked files and asserts `build/` appeared in the copy (TR-001); passes at eeec7fb3 |
| C7 | tests/test_shared_fixtures.py::test_a_bundle_folder_is_counted_without_listing_the_temp_folder | can't fail before: the function it calls is new. It fails if naming a folder lists any folder (TR-002); passes at eeec7fb3 |
| C8 | tests/test_shared_fixtures.py::test_a_change_to_one_copy_never_reaches_the_next, once for each of the five repositories | can't fail before: the templates are new. It fails if the second copy starts any process (TR-003); passes at eeec7fb3 |
| C9 | tests/test_shared_fixtures.py::test_the_review_repositories_lead_only_to_their_own_copy | can't fail before: shows behavior the change keeps; passes at eeec7fb3 |
| C10 | tests/test_changed_tests.py::test_the_whole_suite_runs_on_four_workers and test_a_few_test_files_run_without_workers | the first failed at bb764cd1: `assert 'pytest -q' == 'pytest -q -n 4'`; the second passed there, since it shows behavior the change keeps; both pass at eeec7fb3 |
| C11 | walkthrough, whole-suite runs on four workers | ran at eeec7fb3, the last of seven full runs, with earlier ones at c22f0c3f and 68f64670: 14687 passed, 1 skipped, and 22 xfailed each time, the same as the serial run after the change |
| C12 | walkthrough, `wfctl check config` and `wfctl verify` | ran at eeec7fb3: `wfctl verify` passed with its test step on four workers. `check config` passed when `wfctl.json` changed, and the file hasn't changed since |
| C13 | walkthrough on the PR's CI jobs | ran at eeec7fb3, in PR #1398's CI: `test (3.11)` passed in 9 min 45 s and `test (3.13)` in 15 min 41 s, both on four workers. The 3.13 coverage total is 26,257 statements with 612 missed (98%), the same as the serial run on `main` at 18559df5 (TR-004) |
| C14 | walkthrough, times below | ran at eeec7fb3: 2035.4 s on one worker and 669.6 s on four, against 2666.5 s on one worker before the change. The earlier runs at c22f0c3f are in the table below |

Times on one machine with 6 CPUs (3 cores, 2 threads each). "Overlap" is the
share of samples in which another worktree was also running pytest. The "after"
rows ran at c22f0c3f.

| Run | Wall | User plus system | Overlap |
| --- | --- | --- | --- |
| before, serial | 2666.5 s | 2623.7 s | 48% |
| after, serial | 2135.4 s | 2088.2 s | 38% |
| after, 3 workers | 865.8 s | 2573.7 s | 0% |
| after, 4 workers, run 1 | 740.7 s | 2852.3 s | 0% |
| after, 4 workers, run 2 | 781.1 s | 2724.3 s | 72% |
| after, 4 workers, run 3 | 717.0 s | 2529.4 s | 0% |
| after, 6 workers | 669.1 s | 3228.6 s | 0% |
| final commit eeec7fb3, 4 workers | 669.6 s | 2499.4 s | 0% |
| final commit eeec7fb3, serial | 2035.4 s | 1984.1 s | 0% |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | tests/conftest.py, `from_template`, the branch that removes a template whose build failed | no test: a failed build already fails the test that asked for it, and the branch only keeps the next test's error honest |
| G2 | tests/conftest.py, `from_template`, the assertion that refuses a folder already holding a repository | no test: it only guards test setup, and a test that trips it fails with the reason |

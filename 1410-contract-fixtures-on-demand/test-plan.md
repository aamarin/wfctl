# Test plan: Build the contract's sample repositories only for tests that use them

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 6ec41289d33db4b6bc808b7cb2a8adbcb728f73e |
| exceptions/spec.md | fd6198838bdd1e147f60a969741f84085165cd79 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The plan claims no exemption.
Each case marked `yes` is committed failing before the change that makes it
pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1410, AC1 | Importing `tests/conftest.py` starts no process | integration | planned | C1 |
| O2 | issue #1410, AC1 | A run of `tests/test_plan_review_skill.py` alone never calls `fixture_states` | walkthrough | planned | C5 |
| O3 | issue #1410, AC2 | `tests/test_status_contract.py` runs the same tests with the same assertions, and passes alone, with `-n 4`, and in the full suite | walkthrough | planned | C6, C9 |
| O4 | issue #1410, AC3 | The payloads match the ones built before the change, apart from temporary paths and commit IDs | walkthrough | planned | C7 |
| O5 | issue #1410, AC4 | One process that runs every test needing the sample repositories builds them once | integration | planned | C2, C3 |
| O6 | issue #1410, Correctness risks 1 | The build sees neither an environment variable nor a folder that a test's own fixtures changed | integration | planned | C3 |
| O7 | issue #1410, Correctness risks 2 | A test that changes the payloads it was given doesn't change what a later test gets | integration | planned | C4 |
| O8 | issue #1410, Correctness risks 3 | The two test files that use the build, and one that never did, each pass when run on their own | walkthrough | planned | C5, C6 |
| O9 | issue #1410, AC5 | A quick single-file run uses at least 1.5 s less CPU, and a quick `-n 4` selection at least 7 s less, over at least five alternating runs of each version | walkthrough | planned | C8 |
| O10 | issue #1410, AC6 | If #1411 has merged when the PR opens, the PR gives the cutoff timings and a recommendation. Otherwise it says that #1411's PR runs the check | walkthrough | planned | C10 |
| O11 | issue #1410, AC7 | The full `uv run pytest -q -n 4` passes | end-to-end | planned | C9 |
| O12 | the cleanup `tests/test_status_payload_bytes.py` already does for the repository it uses | The sample repositories are gone once the process that built them ends | integration | withdrawn (no source asks for it, TR-001) | — |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a fresh interpreter imports `tests.conftest` with an audit hook that records each process started, and records none | O1 | yes |
| C2 | new: a pytest process runs `tests/test_status_contract.py` and `tests/test_status_payload_bytes.py` in full, with a plugin that counts the calls to `fixture_states` that returned. The count is 1, and every test passes | O5 | yes |
| C3 | new: two tests in one pytest process both ask for the sample repositories, under an automatic fixture that sets `WFCTL_BRANCH` and changes folder. A stand-in for `fixture_states` records what it saw: one call, with neither change | O5, O6 | |
| C4 | new: in the same process as C3, the first test changes its payloads and the second gets the unchanged ones | O7 | |
| C5 | walkthrough: run `tests/test_plan_review_skill.py` alone with C2's counting plugin. It passes, with no call | O2, O8 | |
| C6 | walkthrough: compare the test names and results of both contract files before and after, each file alone and both with `-n 4`, and read the diff of their assertions | O3, O8 | |
| C7 | walkthrough: build the payloads with the old and the new code, replace temporary paths and commit IDs, and compare | O4 | |
| C8 | walkthrough: time one quick file without workers and a quick selection with `-n 4`, alternating the old and new code at least five times, with the machine's load recorded | O9 | |
| C9 | the full suite, through `wfctl verify` | O3, O11 | |
| C10 | walkthrough: check whether #1411 has merged when the PR opens, and run the timings if it has | O10 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: the hook watches `subprocess.Popen`, `os.posix_spawn`, `os.fork`, `os.forkpty`, `os.system`, and `os.exec`, so a build that starts git another way still counts |
| P2 silence reads as success | C1, C2, C3: each one checks that its inner run exited 0 and wrote its record, so a run that stopped early doesn't read as "nothing started" |
| P3 presence stands in for the condition | C2: it counts the builds that finished, since `test_fixture_states_cleans_up_already_built_repos_on_failure` starts one that fails on purpose |
| P4 two components disagree | C7: the tests and `wfctl contract regenerate` still build through `fixture_states` |
| P5 gate trusts an input the actor can change | no: nothing here gates an action |
| P6 fallback inherits another's state | C3: the build would inherit a test's environment if it ran at test scope |
| P7 shipped step can't be invoked | no: no skill or command changes |
| P8 second host behaves like the first | no: only the test suite changes |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: no input is read |
| P11 instructions contradict the code | no: no skill changes. The docstrings that say the build runs at import are rewritten with the code |

## Escalations

None.

## Assumptions

- AC4 is about the sample repositories the tests share. The tests in
  `tests/test_contract_regenerate.py` run `wfctl contract regenerate`, which
  builds and deletes its own set each time, and that command is what they test.
- C3 and C4 have no useful failure on the old code. The fixtures they ask for
  don't exist there, so the error would be a missing name. The old build ran
  before any test, so C3 shows behavior the change keeps. C4 shows the second of
  the two choices risk 2 allows, which is giving each test its own copy.
- The payloads are computed when the repositories are built, so a later write to
  a sample repository on disk can't change them. The one test that runs wfctl
  against a sample repository gets its own copy of the state folder, which is
  the only folder `wfctl status` writes to.

## Completion criteria

- C1 and C2 fail on the code before the change and pass after it.
- C3, C4, C5, C6, C7, and C9 pass.
- C8's figures meet both thresholds and are in the PR.
- C10's answer is in the PR.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) C3 checks the environment the repositories are built in, but not the one the payloads are computed in.
- TR-003 (MAJOR) O8 runs one file that doesn't use the build, so it shows little of the accidental dependency risk.
- TR-004 (MAJOR) O10 and C10 leave out the docstring update, the slowdown under load, and the separate issue AC6 asks for.
- TR-005 (MAJOR) C8 leaves out elapsed time, and the completion criteria don't put C7's result in the PR.
- TR-006 (MINOR) P4 names C7, and C2 is the case that shows it.
- TR-007 (MINOR) O7 and C4 cover the payloads and don't say whether tests still get the reports.

Reviewed: test-plan.md (planned part) 3156e7fecc9fcdb618074651e5f3e62d0ffb3029 on 2026-12-29T20:36Z

## Open clarifications

None.

## Implementation

Coverage: none: the change edits only files under `tests/` and `changes/`, so no line of `wfctl/` changed; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_contract_sample_repositories.py::test_importing_conftest_starts_no_process | failed at 5d0cdccf: `AssertionError: importing conftest started 801 processes`; passes at 85f4d17d |
| C2 | tests/test_contract_sample_repositories.py::test_a_process_that_runs_every_contract_test_builds_the_repositories_once | failed at 5d0cdccf: `AssertionError: assert '2' == '1'`; passes at 85f4d17d |
| C3 | tests/test_contract_sample_repositories.py::test_a_test_changes_neither_the_build_nor_the_next_tests_payloads | can't fail before: the fixture it asks for didn't exist, and the old build ran before any test. It also watches `build_report` and `payload_of`, as TR-002 asks. In a scratch copy it failed when the fixture was built per test and when the payloads were computed per test; passes at 85f4d17d |
| C4 | the same test as C3 | can't fail before, as C3. In a scratch copy it failed when the payloads were shared without a copy; passes at 85f4d17d |
| C5 | walkthrough: `tests/test_plan_review_skill.py` alone with the counting plugin | ran at ee15a228: 117 passed, 0 builds. For TR-003, the build at import also loaded 22 wfctl modules. A scan of 413 test files found none that uses one without importing it, but the scan missed one dependency, which C11 covers. The four files that read `sys.modules` pass alone (64, 105, 918, and 51 tests, at 85f4d17d) |
| C6 | walkthrough: both contract files before and after | ran at ee15a228: the same 16 and 4 test names, all passing, each file alone and both with `-n 4`. The assertions are unchanged, except that the set of state names is read from the payloads instead of the reports, which had the same names |
| C7 | walkthrough: the payloads before and after, the second set read inside a test | ran at 85f4d17d: 7 states each, identical once temporary paths and commit IDs are replaced |
| C8 | walkthrough: eight alternating rounds, load 1.3 - 1.9 | ran at ee15a228, and both targets were missed. One file: CPU 2.34 s to 1.14 s (1.20 s less, target 1.5 s), elapsed 2.30 s to 1.14 s. Three files with `-n 4`: CPU 10.33 s to 3.95 s (6.38 s less, target 7 s), elapsed 3.96 s to 1.51 s. Six rounds at 85f4d17d under load 8 - 14 saved 1.27 s and 6.67 s. The whole build cost 1.12 s of CPU on this machine, against 2.2 s when the issue was written, so no build cost is left to remove. escalated: whether the savings are enough. Decides: maintainer |
| C9 | the full suite, through `wfctl verify` | ran at ee15a228: 16497 passed, 1 skipped, 22 xfailed, and all five commands passed |
| C10 | walkthrough: whether #1411 has merged | ran at ee15a228 on 2026-12-29: #1411 is open and has no PR, so its PR runs the light-run cutoff check |
| C11 | tests/test_contract_sample_repositories.py::test_a_replaced_step_table_reaches_no_later_test | supplemental, shows O8: failed at 3b581602: `1 failed, 2 passed` with `test_context_applies_only_to_the_software_design_pass` failing; passes at ee15a228 |
| C12 | tests/test_contract_sample_repositories.py::test_settings_in_the_developers_shell_reach_no_inner_run | supplemental, shows O3 and O5: failed at 8507f55a: `assert 5 == 0`, `1 deselected`. It also failed with only one of the two settings fixed; passes at d7c752c4 |

### Gaps

The analysis ran again after the last fix, over the lines it changed. Three
other tests in `tests/test_status_payload_bytes.py` still get an exported
`WFCTL_REPO_ROOT`, as they did before this change (#1472).

| Decision | Choice |
| --- | --- |
| `_live_payload` deletes its repository in a `finally` (ee15a228) | no test: it only cleans up after a test helper, and the change claims the testing policy's exemption for a change with no runtime or agent-facing effect. An empty temp folder held no `contract-live-*` folder after `tests/test_status_contract.py` ran |

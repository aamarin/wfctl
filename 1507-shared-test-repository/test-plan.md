# Test plan: Keep the shared small repository out of any one test's folder

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | a6ed6946a54ed8357fb513295c1145eebb243393 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change fixes a bug in the
test suite, so it commits a failing test that reproduces the bug before the
fix. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The issue's two tests pass when pytest runs them in the issue's order in one process | integration | planned | C1 |
| O2 | AC2 | In a new process, `build_small` is first called while `tempfile` points at a test's own folder. After that folder is deleted, the next `build_small` call still copies the repository | integration | planned | C2 |
| O3 | AC3 | Two `build_small` calls in one process build the repository once | integration | planned | C2 |
| O4 | AC3 | Once that process ends, its temporary folder is empty | integration | planned | C2 |
| O5 | testing-policy.md, Rules | The test that reproduces the bug fails before the fix | integration | planned | C2 |
| O6 | agreed-scope.md, Goal (no failures that a contributor's change didn't cause) | When a build fails partway, the next `build_small` call raises the build's own error, and never copies the files that were left or fails because of them | unit | planned | C3 |
| O7 | agreed-scope.md, Scope 2 | The runner and CLI tests, which share the helper, pass alone and together on four workers | integration | reused | C4 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_live_scenarios_runner.py::test_a_check_that_breaks_never_stops_the_run, then tests/test_live_scenarios_runner.py::test_a_stop_before_a_session_starts_none, in one command | O1 | yes |
| C2 | new, in tests/test_shared_fixtures.py: a new Python process with its own `TMPDIR` redirects `tempfile`, calls `build_small`, deletes the redirected folder, and calls `build_small` again. The test asserts that the process succeeds, that it built once, and that its `TMPDIR` is empty after it exits | O2, O3, O4, O5 | yes |
| C3 | new, in tests/test_shared_fixtures.py: a build that writes a file and then raises is tried twice, and both calls raise the build's error | O6 | |
| C4 | tests/test_live_scenarios_runner.py and tests/test_live_scenarios_cli.py, each alone without workers, then both with `-n 4` | O7 | |

C2 runs in a new process because the repository is built once per process. In
pytest's own process an earlier test may already have built it, and the bug
would then stay hidden. The redirected call comes first because that's the only
order that fails. If a test without the redirect builds the repository first,
nothing fails today.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: nothing matches text |
| P2 silence reads as success | C2: the test reads the process's exit code and the build count it prints, so a process that stops early fails the test |
| P3 presence stands in for the condition | C3: a folder left by a failed build exists but isn't a finished repository |
| P4 two components disagree | no: one helper builds the repository, and every caller copies from it |
| P5 gate trusts an input the actor can change | no: no gate |
| P6 fallback inherits another's state | C2: the repository was inheriting the folder of the first test that used it |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: only test code changes |
| P9 install leaves state behind | C2: the process leaves nothing in its temporary folder |
| P10 hand-edited value crashes | no: no value is read from a file |
| P11 instructions contradict the code | no: no skill changes |

## Escalations

None.

## Assumptions

- No other shared test helper has this problem. Every use of `tempfile`,
  `functools.cache`, and a session or module fixture under `tests/` was read on
  2027-01-01. The others use pytest's session folders, create their folder at
  import, or aren't shared between tests.

## Completion criteria

- C1 and C2 fail before the fix and pass after it.
- C3 and C4 pass.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) C3 doesn't say that it calls `build_small` or starts with nothing built, so it can depend on test order or miss O6.
- TR-002 (MINOR) O6's cited source doesn't state its outcome, which is behavior the change keeps.
- TR-003 (MINOR) C2's empty `TMPDIR` check also passes when the shared folder is somewhere else.
- TR-004 (MINOR) No case checks that a pytest run, with or without workers, leaves no shared folder behind.
- TR-005 (MINOR) The completion criteria leave out `wfctl verify` and committing C2 before the fix.

Reviewed: test-plan.md (planned part) ec32b31fe1c8d34eff9f6aeacd1b2bc153f11b01 on 2027-01-01T06:37Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=tests --cov-branch` on `tests/test_shared_fixtures.py` and the runner tests that use another install, read against the changed lines of `tests/live_scenarios_support.py`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_live_scenarios_runner.py::test_a_check_that_breaks_never_stops_the_run, then tests/test_live_scenarios_runner.py::test_a_stop_before_a_session_starts_none | reused, unchanged; failed before b121fe67, run at a8e2bb4f: `FileNotFoundError: [Errno 2] No such file or directory: '.../test_a_check_that_breaks_never0/temporary/small-8s1qz89t/attempt'`. That error is the bug the issue reports. C2 shows the same failure as an assertion; passes at 2a8a67bd |
| C2 | tests/test_shared_fixtures.py::test_the_small_repository_outlives_the_test_that_first_needed_it | failed at 9c519946: `AssertionError: ... FileNotFoundError: ... 'first/small-k6qo95by/attempt'`, `assert 1 == 0` on the process's exit code; passes at 2a8a67bd. It also checks that the process's own `TMPDIR` holds one shared folder before the process ends, and none after |
| C3 | tests/test_shared_fixtures.py::test_a_small_repository_that_fails_to_build_is_never_copied | can't fail before: each failed call already raised the build's own error, and the change keeps that. It calls `build_small` with an empty shared folder, so no earlier test's build can hide the failure; passes at 2a8a67bd |
| C4 | tests/test_live_scenarios_runner.py (327 tests) and tests/test_live_scenarios_cli.py (34 tests) | reused, unchanged; each passes alone at 2a8a67bd, and both pass together with `-n 4` at b121fe67. Each run had its own `TMPDIR` and left no shared folder in it |
| C5 | tests/test_shared_fixtures.py::test_the_small_repository_is_never_copied_into_a_folder_in_use, for O6 | failed before 2a8a67bd: `Failed: DID NOT RAISE <class 'AssertionError'>`; a code review found that the move dropped this check; passes at 2a8a67bd |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. `build_small`
has one branch, and tests take both sides. C5 takes the refusal.

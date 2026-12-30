# Test plan: Delete each passing test's temp files as the test ends

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 626efa9b356e948b497e3cb0f209c8a66dc3de49 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

`pyproject.toml` and `AGENTS.md` have no row, since the change edits both.

## Policy

`docs/architecture/testing-policy.md` applies. The change alters how the test
suite runs and what agents are told, so it claims no exemption. It commits a
failing test before the setting.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | agreed-scope.md, AC1 | After a run under this repository's `pyproject.toml` with one passing and one failing test, the failing test's files remain and the passing test's files don't | integration | planned | C1 |
| O2 | agreed-scope.md, Accepted exception | Under the same settings, the files of a test whose setup or teardown raises an error don't remain | integration | planned | C1 |
| O3 | agreed-scope.md, AC2 and Decisions | With `-o tmp_path_retention_policy=all`, every test's files remain, including those of a setup error and a teardown error | integration | planned | C2, C3 |
| O4 | agreed-scope.md, AC2 | `AGENTS.md` says how to keep every test's files for one run, and says that setup and teardown errors need it. Following it as written keeps those files | walkthrough | planned | C3 |
| O5 | agreed-scope.md, AC3 | The PR body records the loss of files after setup and teardown errors as the maintainer's accepted exception | walkthrough | planned | C4 |
| O6 | agreed-scope.md, AC4 | The PR body gives the cleanup time and the total time as separate results and says whether another test run overlapped, or says the total saving is unmeasured | walkthrough | planned | C4 |
| O7 | agreed-scope.md, AC5 | The diff adds no cleanup code, background job, or worktree-specific folder, and no existing pytest folder was deleted by hand | walkthrough | planned | C5 |
| O8 | agreed-scope.md, AC6; testing-policy.md, Rules | The full `wfctl verify` passes on the PR's newest commit | end-to-end | planned | C6 |
| O9 | testing-policy.md, Rules | The test for the new setting is committed failing before the setting | integration | planned | C1 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: an inner pytest run under this repository's `pyproject.toml`, holding a passing test, a failing test, a setup error, and a teardown error, leaves only the failing test's files | O1, O2, O9 | yes |
| C2 | new: the same inner run with `-o tmp_path_retention_policy=all` leaves all four tests' files | O3 | |
| C3 | walkthrough: follow the `AGENTS.md` text as written on a throwaway test file with a setup error and a teardown error, and find both tests' files. Do it for each form the text gives, and through `wfctl verify` if the text says it works there | O3, O4 | |
| C4 | review: read the PR body against the run records | O5, O6 | |
| C5 | review: read the diff against `main`, and the commands this session ran | O7 | |
| C6 | review: read the recorded result of the full `wfctl verify` on the final commit | O8 | |

C2 passes before the change, since pytest keeps everything by default. It
guards the way back once the setting is on.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: no check reads text |
| P2 silence reads as success | C1: each inner test writes a file, and C1 asserts the inner run's outcome counts, so an inner run that collected nothing fails the test |
| P3 presence stands in for the condition | C1 and C2: both compare the exact set of tests whose written file remains, not a count of folders |
| P4 two components disagree | C1: it reads the repository's own `pyproject.toml` instead of a copy of the setting |
| P5 gate trusts an input the actor can change | no: nothing is gated |
| P6 fallback inherits another's state | C1: `PYTEST_ADDOPTS` is dropped from the inner run, so someone running the suite with the documented override doesn't change C1's result |
| P7 shipped step can't be invoked | C3: it runs the documented command as written |
| P8 second host behaves like the first | no: the setting is pytest's own and the documented command has no shell-specific syntax |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: pytest validates the value, and C1 fails if the value is wrong |
| P11 instructions contradict the code | C3: it compares what `AGENTS.md` says with what the run leaves |

## Escalations

None.

## Assumptions

- The inner run passes `--basetemp`, so pytest doesn't delete the run's own
  folder after a fully passing run. The issue gives that behavior as measured
  by #1475, and it belongs to pytest, so no case repeats it.
- Parallel workers apply the setting the same way. #1475 ran the whole suite
  with the setting on four workers, and C3 uses workers for one of its runs.

## Completion criteria

- C1 fails on an assertion about the remaining files before the setting is
  added, and passes after it.
- C2 passes, and C3 to C6 have a recorded result.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) C3 doesn't say where its test file goes or run without the override, so it can pass with an override that does nothing.
- TR-002 (MAJOR) O6 lets the PR body leave out the cleanup time by saying the total saving is unmeasured.
- TR-003 (MINOR) The completion criteria accept any recorded result for C3 to C6, including a failed one.
- TR-004 (MINOR) Assumptions says C3 uses workers for one run, and C3's row doesn't.

Reviewed: test-plan.md (planned part) ceb99f3dc9bbfb7ec3203d1477ee9694609d340f on 2026-12-30T14:17Z

## Open clarifications

None.

## Implementation

Coverage: none: the change edits no Python code outside `tests/`, so the decisions were read from the diff.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_temp_file_retention.py::test_a_run_keeps_only_the_files_of_a_test_whose_body_failed | failed at e6beaadd: `AssertionError: assert {'failed', 'p...ardown_error'} == {'failed'}`, with `passed`, `setup_error`, and `teardown_error` as the extra items; passes at 425ff0e2 |
| C2 | tests/test_temp_file_retention.py::test_the_documented_override_keeps_every_tests_files | can't fail before: pytest keeps every file by default, and the case guards the override once the setting is on; passes at 425ff0e2 |
| C3 | walkthrough: a throwaway test file in `tests/` with a setup error and a teardown error, since removed | ran at 425ff0e2, on the working tree just before that commit and with the same contents: each run named its own folder with `PYTEST_DEBUG_TEMPROOT`. With no override, neither test's file was left. Both files were left with the documented command, and with `PYTEST_ADDOPTS` on two workers. The text doesn't name `wfctl verify`. `wfctl/_verify.py:451` starts each command with the environment it was given |
| C4 | review: the PR body against the run records | read at 425ff0e2: the body records the maintainer's accepted exception, gives the cleanup time and the total time separately, says another suite overlapped the full run, and says the total saving is unmeasured. Its figures match #1475's evaluation and the recorded run |
| C5 | review: the diff against `main` and this session's commands | read at 425ff0e2: one setting, its comment, a passage in `AGENTS.md`, two tests, and a release note. No existing pytest folder was deleted by hand. The only one removed was from a stopped run of this session's own, in its scratch folder |
| C6 | review: the recorded result of the full `wfctl verify` | read at 425ff0e2: 5 of 5 commands passed, with 16,756 tests passed, 1 skipped, and 22 expected failures in 1,408 s. The run used its own temp folder and left one empty folder and a link in it. Another worktree's suite overlapped the whole run |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The change adds one setting, and C1 and C2 cover both of its outcomes.

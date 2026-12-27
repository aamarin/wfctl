# Test plan: Run light-run selections of more than one test file on four workers

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 835b24547d907f2c0a86bd90ab726857b0f94891 |
| measurements.md | 833fffc7fe931121e84370324684ecffc1aebb0a |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 |
| .workmux/PROMPT-1402-four-worker-light-runs.md | 994b9120cda3c35cd9755cf68567ceb33a8727a9 |

`measurements.md` holds the timings, the rule that turns them into a size, and
the result. The last row is the handoff this worktree started from. It holds seven
requirements the maintainer added on 2026-12-26, after the issue was written.
The rows below cite them as "maintainer 2026-12-26, item N".

## Policy

`docs/architecture/testing-policy.md` applies. The change alters the command
the light run starts, so its failing test is committed before the code, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC2 | A selection of two test files, the smallest above the size, runs pytest with `-n 4` | integration | planned | C1 |
| O2 | AC2 | A selection of one test file runs pytest without `-n` | integration | reused | C2 |
| O3 | agreed-scope.md, Out of scope | The whole suite still runs with `-n 4` and no file list | integration | reused | C3 |
| O4 | maintainer 2026-12-26, item 5 | The command with `-n 4` still names every selected file, and the files each change selects stay the same | integration | planned | C1, C5 |
| O5 | maintainer 2026-12-26, item 5 | A failing test in a selection that runs on four workers still fails the script and is named in its output | integration | planned | C4 |
| O6 | AC1; maintainer 2026-12-26, items 2 - 4 | The change records one worker against four for small, medium, and large selections, on a quiet machine and beside two other test runs, with elapsed time, CPU time, memory, spread, and whether both ran the same tests with the same results | walkthrough | planned | C6 |
| O9 | AC2; maintainer 2026-12-26, item 2 | The size in the script is the one the rule in measurements.md, *Choosing the size*, gives. The rule takes the size that saves the most time over past light runs and breaks a near tie by the fewest runs losing over 5 seconds, and it gives two files | walkthrough | planned | C1, C2, C6 |
| O7 | AC3 | The measurements show whether four workers save time short of the whole suite, which decides whether the code changes | walkthrough | planned | C6 |
| O8 | handoff, Definition of done | `wfctl verify --light` runs one worker on a branch that selects one test file, and four on a branch that selects two | walkthrough | planned | C7 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a change that selects exactly two test files runs `pytest -q -n 4` with both files | O1, O4, O9 | yes |
| C2 | tests/test_changed_tests.py::test_a_few_test_files_run_without_workers | O2, O9 | |
| C3 | tests/test_changed_tests.py::test_the_whole_suite_runs_on_four_workers | O3 | |
| C4 | new: with the real pytest, two selected files run on four workers, one test fails, and the script exits 1 and names it | O5 | |
| C5 | tests/test_changed_tests.py::test_a_module_change_selects_the_tests_named_for_it | O4 | |
| C6 | walkthrough: time real past selections on one worker and on four, in alternating order, and compare the tests run and their results. The selections include quick ones just above the size and a slow single file, where the file count picks the slower choice. The two runs beside a contended timing use one worker each, then four each. Then apply the rule and compare its size with the script's | O6, O7, O9 | |
| C7 | walkthrough: run `wfctl verify --light` on two scratch branches, one selecting one file and one selecting two, and read the pytest command each one starts | O8 | |

C1, C2, and C7 test at two files and at one because the rule gives two. If a
later measurement changes the size, all three move with it.

C2 changes one selected file, so it already tests the largest selection below
the size. Its name says "a few", which stops being true, so the change renames
it and keeps what it expects.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the script counts the files it selected and matches no text |
| P2 silence reads as success | C4: a failure on a worker has to reach the script's exit code |
| P3 presence stands in for the condition | no: the file count is the size the issue lets the work choose, and C6 checks how well it stands in for time |
| P4 two components disagree | C1, C3: the worker count is written once in the script, and both paths use it |
| P7 shipped step can't be invoked | C7: runs the light list through wfctl, the way the agent does |
| P5 gate trusts an input the actor can change | no: nothing here is a gate |
| P6 fallback inherits another's state | no: no fallback, and nothing is saved between runs |
| P8 second host behaves like the first | no: the script runs the same under each host |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the script reads no hand-edited value |
| P11 instructions contradict the code | no test: the script's docstring and `AGENTS.md` change in the same commit as the code, and the code review reads both |

## Escalations

None.

## Assumptions

- The number of selected files is a usable stand-in for time. Over 163 past
  selections it tracks test time as closely as the number of tests or the size
  of the files does (correlation 0.76 - 0.78 for all three).
- The machine timed is the one light runs use: 6 cores, shared by several
  worktrees. CI doesn't run this script.

## Completion criteria

- C1 fails on the code before the change and passes after it.
- C2 - C5 pass.
- The size in the script matches the one the rule in measurements.md gives.
- C6's table is in the PR body, and includes the cases where four workers are
  slower.
- C7 ran at the final commit of the script.

## Assessment

Verdict: gaps

- TR-003 (MAJOR) No obligation covers the report to the maintainer before PR approval, including runs that get slower under contention.
- TR-005 (MINOR) C5 covers one selection rule, while O4 covers all of them.
- TR-006 (MINOR) C4 doesn't say it checks that four workers ran.
- TR-007 (MINOR) The completion criteria leave out C7's expected result and the policy's checks.
- TR-008 (MAJOR) The rule is applied only to timings taken alone, and it favors a larger size when light runs overlap.
- TR-009 (MINOR) O9 leaves out the condition that rules out one file, so the rule as O9 words it gives one file.
- TR-010 (MINOR) The P3 and O6 rows don't match what C6 and measurements.md now cover.

Reviewed: test-plan.md (planned part) 4fa25208b778e09a4139928314a70feef1b9a3c5 on 2026-12-27T00:32Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=.github/scripts --cov-branch tests/test_changed_tests.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_changed_tests.py::test_two_test_files_run_on_four_workers | failed at 1a9afe98: `AssertionError: assert 'pytest -q te...ht_records.py' == 'pytest -q -n...ht_records.py'`; passes at a7a4be59 |
| C2 | tests/test_changed_tests.py::test_one_test_file_runs_without_workers | reused, renamed from `test_a_few_test_files_run_without_workers` with its expectation unchanged; passes at a7a4be59 |
| C3 | tests/test_changed_tests.py::test_the_whole_suite_runs_on_four_workers | reused, unchanged; passes at a7a4be59 |
| C4 | tests/test_changed_tests.py::test_a_failure_on_a_worker_fails_the_script | failed at 1a9afe98: `AssertionError: assert 'ran on gw' in '... ran on None ...'`. The plan left `Fails before` blank, but the test also checks that a worker ran it, so it fails before the change; passes at a7a4be59 |
| C5 | tests/test_changed_tests.py::test_a_module_change_selects_the_tests_named_for_it | reused, unchanged, along with every other `--dry-run` test in the file; passes at a7a4be59 |
| C6 | walkthrough: timings and the rule for the size | timed at a7a4be59, and not repeated for the two later commits, which change only docstrings and `AGENTS.md`. The maintainer ruled on 2026-12-27 in the agent session: "Do not run additional performance benchmarks for #1402 unless a material implementation change invalidates the existing evidence." No such change was made. Decides: maintainer. At a7a4be59, four selections were timed again on one worker and on four, with the same tests and results as before. The full set of 322 runs over 15 selections was timed at bcf5da09, before the change, by starting the same pytest commands directly, with no failure and no difference in results. The rule gives two files, which matches `_FILES_FOR_WORKERS`. `measurements.md` holds the first set, and `measurements-overlap.md` holds the check with overlapping runs, two slow runs with their likely cause, and the repeat. `measurements-before-after.md` holds the final benchmark at one, three, five, and eight worktrees: 880 runs, with no failure and no difference in results. After the plan was reviewed, `measurements.md` gained a note that points to it, so its identity differs from the one under `Inputs` |
| C7 | walkthrough: `wfctl verify --light` just below and just above the size | ran at 67f224b7: one selected file started `python -m pytest -q tests/test_changed_tests.py`. Two, with a temporary commit that touched one more test file and was removed right after, started `python -m pytest -q -n 4 tests/test_changed_tests.py tests/test_release_note_check.py`. Both passed 5 of 5. An earlier run of the same check at 1c1ea453 took 163 s for the two files, right after a full run of the suite, and 6 s at 67f224b7. The likely cause is pytest deleting the full run's temporary folders, which #943 covers |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.

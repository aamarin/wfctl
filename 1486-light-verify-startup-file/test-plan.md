# Test plan: Light verify runs the whole suite when `tests/__init__.py` changes

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 03910ec7098376bc8c10e5ae3f43e9016bb8df4a |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what this
repository's test selector picks, so its failing tests are committed before the
fix. No exemption is claimed. The docstring and the design record have nothing
to run, so the plan reads them instead.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | A branch that changes only `tests/__init__.py` selects the whole suite | integration | planned | C1, C7 |
| O2 | AC2 | The whole suite is still selected when the branch also changes a file with matching tests, or a file with none | integration | planned | C4, C5 |
| O3 | AC3 | Modifying, adding, or deleting `tests/__init__.py` selects the whole suite | integration | planned | C1, C2, C3 |
| O4 | AC4 | The three existing whole-suite files and ordinary selection behave as they do today, shown by the existing tests with no edit to them | integration | reused | C6 |
| O5 | AC5, testing-policy.md Rules | The new tests fail on the script before the fix and pass after it, and the PR gives both results | integration | planned | C1, C2, C3, C4, C5, C9 |
| O6 | AC6 | The script's docstring and rule 4 of the design record both list `tests/__init__.py` among the files that select the whole suite | walkthrough | planned | C8 |
| O7 | AC7 | The PR says whether the repeated inspection found any other shared startup file the script leaves out, with evidence and a recommendation for each | walkthrough | planned | C9 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: modifying `tests/__init__.py` alone selects the whole suite | O1, O3, O5 | yes |
| C2 | new: adding `tests/__init__.py` alone selects the whole suite | O3, O5 | yes |
| C3 | new: deleting `tests/__init__.py` alone selects the whole suite | O3, O5 | yes |
| C4 | new: modifying `tests/__init__.py` and `wfctl/_verify.py`, which has matching tests, selects the whole suite | O2, O5 | yes |
| C5 | new: modifying `tests/__init__.py` and `README.md`, which has none, selects the whole suite | O2, O5 | yes |
| C6 | every test in tests/test_changed_tests.py at 69602266, unchanged, including `test_a_change_that_can_reach_any_test_selects_the_whole_suite` and `test_a_package_init_selects_nothing_by_name` | O4 | |
| C7 | walkthrough: in a scratch clone, commit a change to `tests/__init__.py` alone, run the script with `--dry-run`, and read `whole suite`. Run the script from before the fix on the same commit and read `no tests match the change` | O1 | |
| C8 | walkthrough: read the script's docstring and rule 4 of docs/architecture/design/935-light-list-matches-test-names.md, and compare both lists with `_WHOLE_SUITE_FILES` | O6 | |
| C9 | walkthrough: read the PR body for the inspection's result, its evidence, a recommendation for each file, and the failing and passing test results | O5, O7 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2, C3: git lists an added and a deleted path as well as a modified one. C6: `wfctl/evidence/__init__.py` is the near miss that must keep selecting nothing. A rename is out of the issue's scope |
| P2 silence reads as success | C1: this is the bug, where a light run that ran no tests passed |
| P3 presence stands in for the condition | no: the script compares paths and doesn't check that the file exists |
| P4 two components disagree | C8: the docstring and the record repeat the list the script holds |
| P5 gate trusts an input the actor can change | no: the full verify before the PR is the gate, and it doesn't read this selection |
| P6 fallback inherits another's state | no: the script keeps no state |
| P7 shipped step can't be invoked | no: the command in `verify_light` doesn't change, and C7 runs the script |
| P8 second host behaves like the first | no: the script runs the same way under any agent host |
| P9 install leaves state behind | no: the script isn't installed into any project |
| P10 hand-edited value crashes | no: the script reads no edited value |
| P11 instructions contradict the code | C8 |

## Escalations

None.

## Assumptions

- `--dry-run` prints the same selection a real run passes to pytest. The
  existing `test_the_whole_suite_runs_on_four_workers` runs the command for a
  whole-suite selection, and the new file reaches that same path.

## Completion criteria

- C1 to C5 fail on an assertion before the fix and pass after it.
- C6 passes, and the diff changes no line of an existing test.
- C7, C8, and C9 each have a row in `Implementation` saying what they showed.

## Assessment

Verdict: gaps

- TR-001 (MINOR) C1, C2, C4, and C5 don't say whether `main` holds `tests/__init__.py`, so a modify case could add the file instead.
- TR-002 (MINOR) C7 names no base, and in a clone of this local repository the default base selects the whole suite even without the fix.

Reviewed: test-plan.md (planned part) 56acdc8ba402aa014f27c76f8a345cd7ade7061e on 2026-12-31T02:21Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=.github/scripts --cov-branch --cov-report=term-missing tests/test_changed_tests.py`, read against the changed lines

C1, C3, C4, and C5 start with `tests/__init__.py` on `main`, from the
`scratch_with_test_init` fixture, and C2 starts without it (TR-001). C7 names
its base, `--base HEAD~1` (TR-002).

C1 to C6 also pass at 61c741e2, which changes one docstring in the test file.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_changed_tests.py::test_a_modified_test_init_selects_the_whole_suite[alone] | failed at aa58fb34: `AssertionError: assert ['no tests match the change'] == ['whole suite']`; passes at fa52759e |
| C2 | tests/test_changed_tests.py::test_an_added_test_init_selects_the_whole_suite | failed at aa58fb34: `AssertionError: assert ['no tests match the change'] == ['whole suite']`; passes at fa52759e |
| C3 | tests/test_changed_tests.py::test_a_deleted_test_init_selects_the_whole_suite | failed at aa58fb34: `AssertionError: assert ['no tests match the change'] == ['whole suite']`; passes at fa52759e |
| C4 | tests/test_changed_tests.py::test_a_modified_test_init_selects_the_whole_suite[with-a-file-that-has-tests] | failed at aa58fb34: `AssertionError: assert ['tests/test_...t_records.py'] == ['whole suite']`; passes at fa52759e |
| C5 | tests/test_changed_tests.py::test_a_modified_test_init_selects_the_whole_suite[with-a-file-that-has-none] | failed at aa58fb34: `AssertionError: assert ['no tests match the change'] == ['whole suite']`; passes at fa52759e |
| C6 | the 24 existing tests in tests/test_changed_tests.py | reused, unchanged: the diff removes no line from the file; passes at fa52759e |
| C7 | walkthrough: scratch clone with one commit changing only `tests/__init__.py` | ran at fa52759e: the fixed script printed `whole suite`, and the script from 69602266 printed `no tests match the change` and exited 0 on the same commit |
| C8 | walkthrough: docstring and rule 4 against `_WHOLE_SUITE_FILES` | ran at fa52759e: both name `tests/__init__.py`, `tests/conftest.py`, `pyproject.toml`, and `uv.lock`, the same four files as the set |
| C9 | walkthrough: read the PR body, drafted for the final commit | ran at 61c741e2: the body gives the inspection's result for each file with its evidence and a recommendation, and the failing and passing test results |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The fix
adds one entry to a set, and the `if` that reads the set runs both ways in the
tests above.

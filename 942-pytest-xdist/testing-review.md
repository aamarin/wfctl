# Testing review: Run the test suite with pytest-xdist on four workers

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 4b727c03c1006ba7d33ae9a8aab4883bcf84481d | test plan |
| agreed-scope.md | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 | requirements |
| issue #942 | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/scans/936-evaluation.md | 4634b21c6fc738e6f6b9c0c40477ad1f50497d06 | measurements the issue cites |
| exceptions/spec.md | 632e76d066d9cd62f58c85c47c23a47db518453e | reason for no spec |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: the cross-references; requirement and risk coverage; expected outcomes; the walkthrough rule; failure families P1, P2, P3, P4, and P7; completion criteria

## Findings

### TR-001 · MAJOR · open

- About: O4, C6
- Evidence: test-plan.md § Obligations O4 says two tests that build a wheel at
  the same time "don't share a build folder", and test-plan.md § Cases C6 only
  reruns the existing packaging test "building from a copy". That test asserts
  one thing about the build, that the shape file is in the wheel, which holds
  wherever the build ran. The second test that builds a wheel is
  tests/test_live_scenarios_cli.py::test_the_built_wheel_has_no_live_scenarios_file.
  It builds with `cwd=REPO_ROOT`, and the plan's Assumptions say this branch
  doesn't edit it.
- Why it matters: C6 passes today, before any change, so it can't show that the
  folder is no longer shared. The other test also keeps writing its build
  output into the repository, so a copy that takes in that output could fail
  when a file disappears partway through the copy.
- Response: have C6 also assert that the build ran outside the repository, and
  that the copy leaves out `build/` and `*.egg-info`.

### TR-002 · MAJOR · open

- About: O5, C7
- Evidence: test-plan.md § Obligations O5 says the setup "doesn't list the temp
  folder". test-plan.md § Cases C7 checks only that two folders get consecutive
  names, and C11 only that the suite passes. Issue #942 gives the listing as
  the reason setup grows from 3.4 ms to 14 ms over a run.
- Why it matters: `mktemp("bundle")` already gives consecutive names, so C7
  passes with the fixture unchanged and the slowdown still there.
- Response: have C7 also assert that `bundle` setup never calls
  `tmp_path_factory.mktemp` or lists the base temp folder.

### TR-003 · MAJOR · open

- About: O6, C8
- Evidence: test-plan.md § Obligations O6 says each of the five repositories "is
  built once per process and copied". test-plan.md § Cases C8 and C9 check only
  that copies are separate, and C11 only that the suite passes.
- Why it matters: a fixture that still builds a new repository for every test
  passes all three cases, since separate builds are separate too. C14 times the
  whole change, so it wouldn't show which of the five was missed.
- Response: have C8 and C9 also assert that a second use of each of the five
  runs no `git init` or `git commit` to build the repository.

### TR-004 · MAJOR · open

- About: O9, C13, P3
- Evidence: test-plan.md § Cases C13 passes when "the 3.13 summary holds the
  coverage table". testing-policy.md § Rules says coverage is "reported so a
  drop is visible", and pyproject.toml sets `patch = ["subprocess"]` so that
  coverage includes the processes tests start.
- Why it matters: a table that lost the data from a worker or a subprocess is
  still a table. The check would pass on a wrong figure, and it runs only once
  the PR is open.
- Response: have C13 compare the 3.13 total with a recent serial run on
  `main` and explain any difference.

### TR-005 · MINOR · open

- About: O8, C10
- Evidence: test-plan.md § Cases C10 asserts that `-n 4` is not passed "when it
  selects single files", and test-plan.md § Obligations O8 doesn't state that
  outcome.
- Why it matters: a reader can't tell whether the serial light run is intended,
  though the test would hold the code to it.
- Response: add the single-file outcome to O8, with its reason.

### TR-006 · MINOR · open

- About: O2, C3, C4
- Evidence: test-plan.md § Cases C3 covers "every test that times a reader in
  this process" without naming them, and C4 slows down one. The tests time
  readers in two ways: a fixed limit, in tests/test_review_gate.py (five
  tests), tests/test_arch_records.py, and tests/test_timings.py, and a ratio of
  two sizes, in `_growth` in tests/test_sections.py.
- Why it matters: a timed test left out of C3 wouldn't be noticed, and C4 shows
  that only one of the two ways still catches a quadratic reader.
- Response: list the timed tests in C3, and run C4 once for each way the change
  edits.

## Disagreements

None.

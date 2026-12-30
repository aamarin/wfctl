# Testing review: Delete each passing test's temp files as the test ends

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ceb99f3dc9bbfb7ec3203d1477ee9694609d340f | test plan |
| agreed-scope.md | 626efa9b356e948b497e3cb0f209c8a66dc3de49 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | 42243c3f201c96bb16d94259f24eaa960308e9e2 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O9; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MAJOR · open

- About: C3, O4, P7
- Evidence: test-plan.md § Cases C3 says to follow the `AGENTS.md` text "on a
  throwaway test file" and "find both tests' files". It doesn't say where that
  file goes, and it has no run without the override to compare with. pytest
  takes its settings from the test file's folder and the folders above it, so
  a file outside the repository never reads this repository's
  `pyproject.toml`. Its files then stay because pytest's default keeps
  everything. In a small trial on pytest 9.1.1, started from a project with
  the setting on, a test file outside the project kept all its files even
  with the override misspelled. The same file inside the project lost them.
- Why it matters: C3 is the only case for O4, and the only one that runs the
  documented text. It could pass with an override that does nothing, so AC2
  would read as shown when it wasn't.
- Response: say in C3 that the throwaway file sits where the run reads this
  repository's `pyproject.toml`, such as in `tests/`, and is removed
  afterwards. Run it first without the override and record that the setup and
  teardown errors' files are gone, then with each documented form and record
  that they remain.

### TR-002 · MAJOR · open

- About: O6, C4
- Evidence: test-plan.md § Obligations O6 says the PR body "gives the cleanup
  time and the total time as separate results and says whether another test
  run overlapped, or says the total saving is unmeasured". As written, the
  last part replaces everything before it. AC4 in agreed-scope.md allows that
  statement only "If no comparison could run on a quiet machine", and it's
  about the total alone.
- Why it matters: C4 would pass a PR body that says only "the total saving is
  unmeasured", with no cleanup time and no reason the comparison didn't run.
- Response: reword O6 so the cleanup time is always reported, and only the
  total can be given as unmeasured, when no comparison could run on a quiet
  machine.

### TR-003 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria says "C3 to C6 have a recorded
  result". A result that shows the opposite of the obligation is still a
  recorded result, such as a failed `wfctl verify` for C6.
- Why it matters: the criterion can be met while O3 to O8 aren't.
- Response: say each recorded result has to show the expected outcome of the
  obligations its case names.

### TR-004 · MINOR · open

- About: C3, Assumptions
- Evidence: test-plan.md § Assumptions says "C3 uses workers for one of its
  runs", and C3's row in § Cases doesn't mention workers.
- Why it matters: someone running C3 from its row would leave out the run the
  assumption relies on, and the suite's usual command uses four workers.
- Response: add the run with workers to C3's row.

## Disagreements

None.

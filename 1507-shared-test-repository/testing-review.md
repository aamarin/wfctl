# Testing review: Keep the shared small repository out of any one test's folder

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ec32b31fe1c8d34eff9f6aeacd1b2bc153f11b01 | test plan |
| agreed-scope.md | a6ed6946a54ed8357fb513295c1145eebb243393 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | f92d11b1b209340c5835cf5386dc7a161c3cdf03 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O7; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria
- Also read, because the caller asked for it: `tests/live_scenarios_support.py`, `from_template` and `_TEMPLATES` in `tests/conftest.py`, `tests/test_shared_fixtures.py`, and the `temporary` fixture

## Findings

### TR-001 · MAJOR · open

- About: O6, C3, P3
- Evidence: test-plan.md § Obligations O6 is about "the next `build_small`
  call". test-plan.md § Cases C3 says "a build that writes a file and then
  raises is tried twice", and doesn't say that the test calls `build_small` or
  that it starts with nothing built. The plan explains that C2 needs a new
  process because "in pytest's own process an earlier test may already have
  built it", but it says nothing like that for C3. `build_small` in
  `tests/live_scenarios_support.py` copies the repository without building it
  once the process has one.
- Why it matters: if C3 runs in pytest's own process after another test built
  the repository, the failing build never runs. C3 then fails because of test
  order, which is the kind of failure this change removes. If C3 calls
  `from_template` with a made-up build instead, it passes without showing what
  `build_small` does. A fix that creates the folder at import and builds into
  it directly could then leave files behind, and the second call would raise
  `FileExistsError` instead of the build's error.
- Response: have C3 call `build_small` with a failing `_build`, starting with
  nothing built. Say how it gets that state, such as a new process like C2's or
  an empty shared folder for that one test.

### TR-002 · MINOR · open

- About: O6
- Evidence: test-plan.md § Obligations O6 cites "agreed-scope.md, Goal (no
  failures that a contributor's change didn't cause)". The Goal says only that
  a contributor "no longer sees dozens of failures that their change didn't
  cause". It doesn't mention a failed build or which error the next call raises.
- Why it matters: a reader who checks the source can't find the outcome there.
  The outcome holds because today each failed call builds in a new folder and
  raises the build's own error, and the fix has to keep that.
- Response: say in O6's `Source` that this is behavior the change keeps, and
  name `_small()` in `tests/live_scenarios_support.py` as where it is today.

### TR-003 · MINOR · open

- About: O4, C2
- Evidence: test-plan.md § Cases C2 asserts that the process's "`TMPDIR` is
  empty after it exits". It doesn't assert that the shared folder was in that
  `TMPDIR` while the process ran.
- Why it matters: the assertion also passes when the shared folder is somewhere
  else and is left behind. AC3 says the folder "is removed when the process
  ends".
- Response: have C2 also check, before the process exits, that the shared
  folder is inside its `TMPDIR`.

### TR-004 · MINOR · open

- About: O4, O7, C4
- Evidence: test-plan.md § Cases shows O4 only through C2, which is a plain
  Python process. C4 runs the real tests with and without workers, but doesn't
  check what those runs leave behind. On 2027-01-01, `/tmp` held 560 `small-*`
  folders. About 500 came from the #1432 worktree, and the rest from about 15
  others. What left them there is unknown.
- Why it matters: cleanup in a pytest worker is never observed. Listing `/tmp`
  before and after a run can't show it either, since other worktrees add
  folders there during the run.
- Response: give C4's runs a `TMPDIR` of their own, and check that no shared
  folder is left in it when they end.

### TR-005 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria lists only C1 - C4.
  testing-policy.md § Rules says every change passes the five commands in
  `wfctl.json`'s `verify` list, and that a bug's failing test is committed
  before the code that makes it pass.
- Why it matters: all the criteria could be met with no full verification run,
  and with C2 committed in the same commit as the fix.
- Response: add a passing `wfctl verify`, and C2 committed failing before the
  fix.

## Disagreements

None.

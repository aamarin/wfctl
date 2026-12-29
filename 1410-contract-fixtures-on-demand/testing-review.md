# Testing review: Build the contract's sample repositories only for tests that use them

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 3156e7fecc9fcdb618074651e5f3e62d0ffb3029 | test plan |
| agreed-scope.md | 6ec41289d33db4b6bc808b7cb2a8adbcb728f73e | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | fd6198838bdd1e147f60a969741f84085165cd79 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 85859a9463a0313ac938b7c8753bfba4745aa09e after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O12; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · BLOCKER · fixed

- About: O12, C2
- Evidence: in the earlier plan, test-plan.md § Obligations O12 said "The
  sample repositories are gone once the process that built them ends", and C2
  checked it. No source asks for that cleanup. The test O12 cites deletes only
  the `blocked` repository, and agreed-scope.md doesn't mention cleanup.
- Why it matters: C2 would have failed a change that meets every acceptance
  criterion but leaves the folders behind, as the suite does today.
- Response: O12 now reads "withdrawn (no source asks for it, TR-001)" with no
  case, and C2 and the P9 row no longer mention leftover folders. C2 still
  shows O5, and it still fails on the old code, which builds the repositories
  twice in that run.
- Decides: maintainer. The withdrawal leaves nothing to answer.

### TR-002 · MAJOR · open

- About: O6, C3
- Evidence: test-plan.md § Cases C3 replaces `fixture_states` with a stand-in
  that "records what it saw", so it checks only the step that builds the
  repositories. agreed-scope.md risk 1 is about the result: a changed
  environment "could change the payload it records". `build_report` and
  `payload_of` compute the payload after `fixture_states` returns, and they
  read the environment too. I kept one set of repositories and computed the
  payloads again. `WFCTL_BRANCH=other` changed `current`, `next_command`,
  `steps`, and `attention` in the `blocked` payload, and `WFCTL_ARCH_DIR`
  changed the `quiet` and `nested` payloads. test-plan.md § Assumptions says
  the payloads are computed when the repositories are built, but no case shows
  it.
- Why it matters: a change that builds the repositories once but computes the
  payloads inside each test passes C3 and C4 with a payload that carries the
  test's environment. C7 catches this only if it reads the payloads through
  the fixture inside a test, and it doesn't say so.
- Response: have C3 also record the environment and folder that `build_report`
  sees, with a stand-in that returns at least one repository so the step runs.

### TR-003 · MAJOR · open

- About: O8, C5
- Evidence: test-plan.md § Obligations O8 covers "The two test files that use
  the build, and one that never did". agreed-scope.md risk 3 is that "Another
  test could depend on the build by accident, such as on a module it
  imports", and "Running test files on their own would show it." Today,
  importing `tests/conftest.py` loads at least 19 wfctl modules that it doesn't
  load without the build, such as `wfctl._verify`, `wfctl._review_gate`, and
  `wfctl.evidence._fault_copy`.
- Why it matters: the risk is about the files that aren't supposed to use the
  build, and the plan runs one of them. The full suite in C9 can't show it,
  since pytest imports every test file before the first test runs. A file that
  passes only because the build imported a module would fail the next time
  someone runs it alone.
- Response: widen O8, and add a walkthrough that runs each test file on its
  own, or each file that names one of those modules, and lists the ones it
  ran.

### TR-004 · MAJOR · open

- About: O10, C10
- Evidence: test-plan.md § Obligations O10 says "the PR gives the cutoff
  timings and a recommendation". If #1411 has merged, agreed-scope.md AC6 also
  says "The same PR updates the timings in that script's docstring, and says
  how much slower a quick two- or three-file selection gets while other
  worktrees run tests", and that a cutoff change "gets its own issue".
- Why it matters: if #1411 merges first, C10 passes with the docstring in
  `.github/scripts/changed_tests.py` still giving the old timings. If #1411
  hasn't merged when the PR opens, this gap has no effect.
- Response: add the docstring update, the slowdown under load, and the
  separate issue to O10 and C10.

### TR-005 · MAJOR · open

- About: C7, C8, Completion criteria
- Evidence: test-plan.md § Obligations O9 and § Cases C8 name CPU and the
  machine's load, but not elapsed time. agreed-scope.md AC5 asks for "CPU and
  elapsed times in the PR", and the scope marks the 2 s of elapsed time as
  assumed. AC3 asks for "putting the result in the PR", and test-plan.md §
  Completion criteria asks only that C7 passes.
- Why it matters: both cases could pass while the PR leaves out the elapsed
  times and the payload comparison, and nothing would check the elapsed time
  assumption.
- Response: add elapsed time to C8, and add C7's result and both times to the
  completion criteria as evidence the PR carries.

### TR-006 · MINOR · open

- About: P4
- Evidence: test-plan.md § Failure families P4 names C7 for "the tests and
  `wfctl contract regenerate` still build through `fixture_states`". C7
  compares payloads, so a separate copy of the builder in `tests/` would pass
  it. C2 counts calls to `fixture_states` and expects 1, so C2 shows that the
  tests still use it.
- Why it matters: a reader looking for the case behind that constraint finds
  one that doesn't show it.
- Response: name C2 in the P4 row, beside C7 or in place of it.

### TR-007 · MINOR · open

- About: O7, C4
- Evidence: test-plan.md § Obligations O7 and § Cases C4 cover "payloads".
  agreed-scope.md risk 2 says "The tests share one set of reports", and
  `tests/test_status_contract.py` imports both `CONTRACT_FIXTURES`, which
  holds the reports, and `CONTRACT_FIXTURE_PAYLOADS`. The plan doesn't say
  whether a test can still get the reports.
- Why it matters: if the new fixture also gives tests the reports, no case
  shows that one test can't change them for the next. The only test that reads
  them today uses their names alone.
- Response: say in O7 whether tests still get the reports, and if they do,
  have C4 change one too.

## Disagreements

AC4 says "Each process builds the repositories at most once", and the plan's
first assumption leaves out `tests/test_contract_regenerate.py`, whose tests
build a set on each run of the command. Read literally, AC4 includes them. This
isn't a finding, since the scope names the command as a separate caller of
`fixture_states` and the plan states its reading openly.

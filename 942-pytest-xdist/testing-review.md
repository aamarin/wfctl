# Testing review: Run the test suite with pytest-xdist on four workers

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 8ed5d90c87bf2ba6bbc17e1f81740c8e6d28a9aa | test plan |
| agreed-scope.md | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 | requirements |
| issue #942 | 3f53bce44f3dd5fc5473cdec43f0b776acb87f99 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/scans/936-evaluation.md | 4634b21c6fc738e6f6b9c0c40477ad1f50497d06 | measurements the issue cites |
| exceptions/spec.md | 632e76d066d9cd62f58c85c47c23a47db518453e | reason for no spec |
| 828-session-verify-durations/spec.md on specs-trunk | 35e0b3a504362dd77965039ab841bb7992ee75ed | source of SC-004 |
| issue #828 | cb3db73145548df2125d879783944e1132eb32c1 | issue O12 cites |
| issue #920 | 202e14520924bc22e898458c9c07122ffaa3dbe1 | issue O12 cites |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 1f637a184674d0cd333d120206517797dac5bb0f
- Context: fresh
- Rubric: TR-007 only, with O12, C15, and the Inputs row added for it. TR-001 to TR-006 are carried forward from the review of 1f637a184674d0cd333d120206517797dac5bb0f and weren't checked again

## Findings

### TR-001 · MAJOR · fixed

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
- Response: C6 now asserts that the copy starts without `build/` or an
  `egg-info` folder and that the build wrote `build/` there, and
  tests/test_packaging.py does both. I sent the build to another folder, and it
  failed with `the build ran somewhere else`. I put a `build/` folder in the
  copy, and it failed on the first assertion. The copy takes only the files
  `git ls-files` lists, so the other test's build output can't enter it.

### TR-002 · MAJOR · fixed

- About: O5, C7
- Evidence: test-plan.md § Obligations O5 says the setup "doesn't list the temp
  folder". test-plan.md § Cases C7 checks only that two folders get consecutive
  names, and C11 only that the suite passes. Issue #942 gives the listing as
  the reason setup grows from 3.4 ms to 14 ms over a run.
- Why it matters: `mktemp("bundle")` already gives consecutive names, so C7
  passes with the fixture unchanged and the slowdown still there.
- Response: C7 now says naming a folder lists no folder, and
  test_a_bundle_folder_is_counted_without_listing_the_temp_folder shows it. I
  made the fixture take its name from pytest's numbered folder, as `mktemp`
  does, and the test failed because the counter hadn't moved. I made the naming
  function list the temp folder, and it failed with `listed`.

### TR-003 · MAJOR · fixed

- About: O6, C8
- Evidence: test-plan.md § Obligations O6 says each of the five repositories "is
  built once per process and copied". test-plan.md § Cases C8 and C9 check only
  that copies are separate, and C11 only that the suite passes.
- Why it matters: a fixture that still builds a new repository for every test
  passes all three cases, since separate builds are separate too. C14 times the
  whole change, so it wouldn't show which of the five was missed.
- Response: C8 now says the next copy starts no process, and C16 covers
  the three fixtures C8 doesn't call directly. I replaced `from_template` with a
  version that builds every time. C8 failed for `init_git` and `git_repo`, and
  C16 failed for `agent_dir`, `storyctl_dir`, and `repos`, each on a
  `git init`. tests/test_pre_open.py and tests/test_record_gate.py use the same
  `repos` fixture.

### TR-004 · MAJOR · fixed

- About: O9, C13, P3
- Evidence: test-plan.md § Cases C13 passes when "the 3.13 summary holds the
  coverage table". testing-policy.md § Rules says coverage is "reported so a
  drop is visible", and pyproject.toml sets `patch = ["subprocess"]` so that
  coverage includes the processes tests start.
- Why it matters: a table that lost the data from a worker or a subprocess is
  still a table. The check would pass on a wrong figure, and it runs only once
  the PR is open.
- Response: C13 now compares the 3.13 total with a serial run on `main`.
  I read both logs. PR #1398's job 160113644183, on four workers at eeec7fb3,
  and `main`'s job 159819405929, serial at 18559df5, both print
  `TOTAL 26257 612 98%`. The 99 per-file rows are the same too, so no worker's
  data was lost. The two later commits, 85faa956 and edda4954, change only
  tests and `AGENTS.md`, and had no CI run yet.

### TR-005 · MINOR · fixed

- About: O8, C10
- Evidence: test-plan.md § Cases C10 asserts that `-n 4` is not passed "when it
  selects single files", and test-plan.md § Obligations O8 doesn't state that
  outcome.
- Why it matters: a reader can't tell whether the serial light run is intended,
  though the test would hold the code to it.
- Response: O8 now states that single files run on one process, with the
  reason. tests/test_changed_tests.py checks both commands in full,
  `pytest -q -n 4` and `pytest -q tests/test_other.py`, and both pass.

### TR-006 · MINOR · fixed

- About: O2, C3, C4
- Evidence: test-plan.md § Cases C3 covers "every test that times a reader in
  this process" without naming them, and C4 slows down one. The tests time
  readers in two ways: a fixed limit, in tests/test_review_gate.py (five
  tests), tests/test_arch_records.py, and tests/test_timings.py, and a ratio of
  two sizes, in `_growth` in tests/test_sections.py.
- Why it matters: a timed test left out of C3 wouldn't be noticed, and C4 shows
  that only one of the two ways still catches a quadratic reader.
- Response: C3 now names the tests with a fixed limit and the ones with a
  ratio, and C4 covers one reader of each way. The list matches the code: nine
  cases use `cpu_time_under` and twelve use `_growth`, and all 21 pass. With a
  quadratic delay added, test_many_names_with_no_accept_are_read_in_linear_time
  failed at 3.87 s against 2 s and
  test_the_agents_check_stays_fast_on_a_long_paragraph at 2.57 s against 1 s.
  `_growth` returned 16.0 against its limit of 8, and 4.1 for the real reader.

### TR-007 · MAJOR · fixed

- About: O12, C15
- Evidence: test-plan.md § Obligations O12 says "a read slowed by anything other
  than the machine's load still fails", and test-plan.md § Cases C15 measures
  "over up to five tries" in one process. SC-004, in the spec for #828, says
  "`wfctl timings` over a project with 200 branches prints in under 2 seconds",
  and each `wfctl timings` run is a new process. I added 2.5 s to the first read
  only, and C15's test passed, since its second try was fast. The version on
  `main`, with one try, failed on the same delay when run alone. With the whole
  file run in one process, both versions passed, since an earlier test had
  already used up the slow read.
- Why it matters: a cost paid once per process, such as a slow import on first
  use, reaches every user of the command, and the retries hide it. A delay on
  every read is still caught: with 2.5 s added to each, all five tries failed.
- Response: C15 now runs each try in a new process and includes a delay on only
  the first read. Commit 4c2dd9a9 changes the test to match. I added 2.5 s to
  the first read of each process, and the test failed with all five tries at
  2.68 or 2.69 s. The five reads had five different process ids, and each was
  its process's first. With 2.5 s added to every read, it failed at 2.67 to
  2.69 s. With no delay, it passed on the first try. The timer starts after the
  imports, and O12 now says it doesn't cover the command's startup.

## Disagreements

- SC-004 covers the whole `wfctl timings` command, and O12 covers only reading
  and summarizing, as the test on `main` already did. O12 now says so. It also
  names the spec for #828 as SC-004's source, and the Inputs table lists that
  spec with the right identity.

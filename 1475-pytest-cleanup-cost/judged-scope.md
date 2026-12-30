Measure what pytest's temp folder cleanup costs test runs

## Goal

The maintainer knows what causes the long, unpredictable delays in this repository's test runs, how much time they cost, and whether a fix is justified. The delays affect anyone running tests, and people and agents working in several worktrees most of all, since a run can inherit cleanup work from an earlier one.

## Context

A test run can stall while pytest deletes temp folders that earlier runs left behind. By default, every worktree on a machine shares one folder, `/tmp/pytest-of-<user>`, so the leftovers can come from a different worktree.

For example, `tests/test_changed_tests.py::test_a_failure_on_a_worker_fails_the_script` starts its own small pytest run with two test files:

| How the test ran | Temp folder | Time |
| --- | --- | --- |
| In a full suite run | shared | 778 s |
| In another full suite run, at the same time | shared | 812 s |
| Alone | shared | stopped by a limit at 400 s |
| Alone, three times | empty | about 1 s each time |

These were measured on 2026-12-30 with `main` at 6b2d8414, on a busy machine.

We don't know how often this happens, how much time it costs across all test runs, or which fix is right. It may also have skewed earlier test timings, including the ones used to choose the light run's cutoff in #1402.

**Existing evidence:**

1. #936 timed the deletion of one full run's folder, about 300,000 entries, at 15 s (`docs/architecture/scans/936-evaluation.md`, finding 1). The delays above are about 50 times longer, and we can't explain the difference yet.
2. #943 proposes a separate temp folder for each worktree. A comment there reports 64 tests taking 163 s right after a full run in the same worktree, and 5 - 6 s later. A folder for each worktree wouldn't fix that case, since both runs used the same worktree.

**Baseline:** we have no measurement of what cleanup costs normal test runs. Building one is part of this work.

## Visualization

No drawing: the table above shows the delay, and this issue has to establish the cause before anyone can draw it.

## Scope

This issue asks for research and a recommendation. It doesn't approve code changes or new issues until the findings are reviewed.

In scope:

- What performs the cleanup, when it runs, and why it takes so long.
- What the cleanup costs full and light test runs.
- A comparison of the possible fixes, including making no change.

Out of scope:

- Implementing a fix. If one is justified, the maintainer decides whether it gets its own issue or goes into #943.
- Making the tests themselves faster, which #669 covers.
- Reusing Git lookups within a command, which #1411 covers. The maintainer recommends doing this investigation before #1411.

Dependencies: none. #943 should wait for these findings, since they show whether its fix is the right one.

## Decisions and constraints

- Verified: pytest registers the cleanup when it creates a run's temp folder, and runs it when that session ends (`_pytest/tmpdir.py` and `_pytest/pathlib.py` in pytest 9.1.1, read 2026-12-30). #943 describes it as running when a session starts.
- Verified: besides old numbered folders, `cleanup_numbered_dir` tries to delete every `garbage-*` folder it finds, including one that another run left partly deleted (`_pytest/pathlib.py`, read 2026-12-30).
- Verified: when we interrupted the slow test, its inner pytest run was in `cleanup_numbered_dir`, deleting a `garbage-*` folder (traceback, 2026-12-30). This shows what that one run was doing, not how much of the delay comes from cleanup.
- Verified: this repository doesn't set a temp folder or a retention option in `pyproject.toml`, `wfctl.json`, `tests/conftest.py`, or the CI workflows (read 2026-12-30).
- Assumed: cleanup causes the whole difference between the shared folder and the empty one. An empty folder also changes other things, such as how many entries pytest has to list. If the test is still slow with the same leftovers and cleanup turned off, this is wrong.
- Assumed: runs that finish together slow each other down by working on the same leftovers. If three runs finish as fast as one against the same leftovers, this is wrong.

Any fix the findings recommend has to meet these requirements:

1. Tests stay isolated from each other.
2. The files needed to diagnose a failed test are kept.
3. No run deletes files that another active run is using.
4. Disk use stays bounded.
5. The total cleanup cost goes down, instead of moving to another run or a background job.

The experiments use their own temp folders and never delete another run's files. The published findings contain controlled measurements only, with no personal usage history or machine-specific details.

Effort limit: one session, with at most four full suite runs. At the limit, the scan reports what is known and marks the remaining questions as deferred.

Deliverable: an evaluation scan at `docs/architecture/scans/<this issue>-evaluation.md`. The maintainer reviews it and decides whether a fix goes ahead.

## Acceptance criteria

- [ ] The scan names the code that performs the expensive cleanup, when it runs, and what makes it slow. Verified by a profile or trace of a slow run.
- [ ] The scan says how much each of these contributes: pytest, its plugins, wfctl's test fixtures, the filesystem, the repositories that tests leave behind, and overlapping runs. Verified by a measurement or a cited source for each one, or a line saying it's unknown.
- [ ] A controlled experiment shows whether cleanup causes the delay. It uses the same test and the same leftover files, and changes only whether cleanup runs. Verified by at least five alternating runs of each version, with the commands and results in the scan.
- [ ] The scan says how often cleanup delays full runs and light runs, and by how much. Verified by timing the cleanup in a stated sample of each, with the sample size and the share of runs delayed by more than 10 s.
- [ ] The scan reports the elapsed time, CPU time, and filesystem activity of the cleanup, separately from the tests. Verified by a table covering one full run and one light run.
- [ ] The scan shows whether other worktrees or pytest workers make cleanup slower. Verified by timings with one and three worktrees, and with one and four workers.
- [ ] The scan compares a temp folder for each worktree, a temp folder for each run, pytest's retention settings, pytest's other cleanup options, creating fewer temp files, and any other supported option the research finds. Verified by a table with each option's measured effect and its result against the five requirements above, with untested options marked.
- [ ] The scan says whether pytest's existing settings are enough without custom code. Verified by a run with the best settings against the same leftover files.
- [ ] The scan says whether cleanup could have changed the timings behind the light run's cutoff in #1402. Verified by checking how those timings were taken.
- [ ] The scan recommends one fix or no change, and says what should happen to #943. It gives the time saved, the cost, and the options it rejected. Verified by the maintainer's review.

## References

- [pytest's documentation on where temp folders go and how long they're kept](https://docs.pytest.org/en/stable/how-to/tmp_path.html#temporary-directory-location-and-retention) covers the existing settings.
- #942 made the suite safe to run on four workers, which is how the two suite runs above were done.

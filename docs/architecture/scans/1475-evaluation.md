# Evaluation scan for #1475

A full test run leaves about 1.4 million files and folders behind, and a later run has to delete them before it can finish. That deletion took 143 s in a controlled full run, and it causes the stalls. We recommend one line in `pyproject.toml`, `tmp_path_retention_policy = "failed"`, which makes each run delete its own passing tests' files as it goes. Issue #943, a separate temp folder for each worktree, should be superseded, since it doesn't reduce the work and makes simultaneous cleanups slower.

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. The coverage rows are the issue's ten acceptance criteria, which were fixed before any measurement. Nothing here changes the test suite. The maintainer decides whether the fix goes ahead.

## Session 2026-12-30

- Verdict: satisfied
- Scope: pytest 9.1.1 and `pytest-xdist` 3.9.0 on Python 3.13, with this branch at 76d72445. The work used two of the four allowed full runs. Every experiment used its own temp folder.
- Load: the machine was shared. No other test run overlapped with finding 1, where the load average was 5 - 8, or finding 4, where it fell from 26 to 8 after the test files were copied. Another worktree's full run overlapped with most of the second full run (load 7 - 16) and all the light runs (load 10 - 11), so their total times aren't clean. A timing plugin measured the cleanup separately from the tests.
- Detail: this branch ran no pipeline step, so the results are in this file. The maintainer keeps the raw data and scripts privately.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| 1 | The code that performs the cleanup, when it runs, and what makes it slow | Resolved (findings 1 and 2) |
| 2 | How much pytest, its plugins, the fixtures, the filesystem, leftover repositories, and overlapping runs contribute | Resolved (findings 2, 3, and 4) |
| 3 | Whether cleanup causes the delay, with the same test and leftovers | Resolved (finding 1) |
| 4 | How often cleanup delays full and light runs, and by how much | Resolved for the stated samples (finding 5). The full-run sample is small |
| 5 | Elapsed time, CPU time, and filesystem activity of the cleanup, for one full and one light run | Resolved (finding 5) |
| 6 | One and three worktrees, and one and four workers | Resolved (finding 4) |
| 7 | The possible fixes against the five requirements | Resolved (finding 7), with untested options marked |
| 8 | Whether pytest's existing settings are enough | Resolved: yes, with one limit on setup and teardown errors (finding 6) |
| 9 | Whether cleanup changed the timings behind #1402's cutoff | Resolved: no evidence that it did (finding 8) |
| 10 | A recommendation, and what should happen to #943 | Resolved (finding 9) |

### Findings

#### 1. Cleanup causes the delay

The same test ran against the same 96,351 leftover entries, and only the cleanup was turned on or off. The runs alternated over five rounds. "Cached" means the leftovers were still in memory, and "uncached" means they had to be read from disk.

| Cleanup | Runs | Whole test run, median (range) | Cleanup alone, median (range) |
| --- | --- | --- | --- |
| Off | 10 | 1.5 s (1.4 - 1.7) | none |
| On, leftovers cached | 5 | 4.4 s (4.1 - 4.6) | 2.7 s (2.6 - 3.1) |
| On, leftovers uncached | 5 | 14.3 s (14.1 - 15.1) | 12.8 s (12.6 - 13.6) |

The runs with cleanup off had the same leftovers in the folder and stayed fast, so having the files there costs nothing. Deleting them accounts for the difference.

The test is `tests/test_changed_tests.py::test_a_failure_on_a_worker_fails_the_script`, the one that took 13 minutes. Each run used this command, with a small plugin that either ran pytest's `cleanup_numbered_dir` function or skipped it:

```bash
PYTEST_DEBUG_TEMPROOT=<own folder> python -m pytest -q -p no:cacheprovider \
  tests/test_changed_tests.py::test_a_failure_on_a_worker_fails_the_script
```

The function that does the work is `cleanup_numbered_dir` in `_pytest/pathlib.py`. `pytest_sessionfinish` in `_pytest/tmpdir.py` calls it after the last test, so the time counts toward the run's reported total. One process deletes the files one at a time.

This test shows the stall most often because it starts a pytest run of its own. That inner run finishes early in the suite, so it's usually the first to find an old folder ready to delete.

#### 2. The gap between 15 seconds and 13 minutes

Three factors multiply each other:

1. **The suite leaves far more behind.** #936 measured about 300,000 entries for each full run. One now leaves 1,412,127, or 4.7 times as many. The suite grew from 6,067 to about 16,700 tests.
2. **Old leftovers have to be read from disk.** Uncached entries took 133 microseconds each to delete in finding 1, against 28 cached. About 10 of the 13 seconds were spent waiting for the disk.
3. **Cleanups compete for the disk.** Three at once, each on its own folder, took 2.6 times as long as one (finding 4).

One full run's folder took 143 s to delete during another full run. Two or three such folders, with other suites using the disk, would reach 13 minutes. That last step is an estimate. The 778 s and 812 s runs weren't traced, and we don't know how many entries they deleted.

The stall can also come at the end of a run, after the last test, since that's when the outer pytest run does its own cleanup. We didn't time that case with a full run's folder.

#### 3. Git repositories make up two-thirds of the leftovers

| What one full run leaves | Entries | Share |
| --- | --- | --- |
| Git objects | 323,556 | 23% |
| Git's sample hooks, copied into every new repository | 287,670 | 20% |
| Other files inside `.git` | 320,053 | 23% |
| The `bundle` fixture, built for every test | 117,046 | 8% |
| Files the tests write, and wfctl's state folders | 363,802 | 26% |

The other possible contributors:

- **pytest** performs the whole deletion, in one process.
- **`pytest-xdist`** adds nothing measurable. Its workers don't clean up old folders (finding 4).
- **Interrupted runs** leave their folder locked, and pytest keeps a locked folder for three days. The folder is then deleted by whichever run finishes next, so the cost arrives days later.
- **Many entries directly in `/tmp`** don't matter. Creating and deleting a folder took 59 microseconds beside tens of thousands of other entries and 56 in an empty folder.

#### 4. Sharing a folder isn't what makes cleanup slow

These runs used 48,129 uncached entries for each folder, over three rounds.

| Runs at the same time | Cleanup for each run, median (range) |
| --- | --- |
| One | 5.9 s (5.6 - 6.8) |
| Three, sharing one folder and one set of leftovers | 5.6 s (5.1 - 7.1) |
| Three, each with its own folder and leftovers | 15.5 s (14.1 - 17.4) |
| One, with four workers | 5.6 s (5.4 - 7.3) |

The issue assumed that runs finishing together slow each other down on the same leftovers. They don't, but all three wait for the same deletion, so one folder's cost is paid three times. Each run deleted about a third of the files and found the rest already gone.

Separate folders remove that shared wait. However, when their cleanups overlap, they compete for the disk, and each one took 2.6 times as long.

#### 5. Only what a full run leaves behind is expensive

| | One full run | One light run |
| --- | --- | --- |
| Leftovers it deleted | a full run's folder | a folder of 96,347 entries |
| Total elapsed time | 1,006 s | 32.4 s |
| Cleanup, elapsed | 142.5 s | 14.8 s |
| Cleanup, CPU | 46.9 s | 3.5 s |
| Cleanup, waiting for the disk | 93.8 s | 11.3 s |
| Entries deleted | 1,418,174 | 96,347 |
| Read from disk | 1,314 MB | 62 MB |

In the full run, the inner run of the test in finding 1 paid for the cleanup. It held one of the four workers for 143 s while the other three kept running tests, so the full run grew by less than that. A light run, or a full run that cleans up at its end, waits the whole time.

**Light runs.** The sample was 16 runs of 8 past selections, from 3 to 16 test files, on four workers in two folders. Each folder started with one large leftover. Two of the 16 runs (13%) were delayed by more than 10 s, by 12.3 s and 14.8 s, and those are the two that inherited the large folder. The other 14 spent 0.6 s or less on cleanup, including the ones deleting another light run's files.

**Full runs.** The sample was two runs. One started with an empty folder and had nothing to delete. The other was delayed by 143 s.

These shares depend on how many large folders the sample started with, so they don't predict everyday use. What carries over is the rule behind them: each full run's folder has to be deleted once, and at least one later run waits for it. That run can be a light run that would otherwise take a few seconds.

#### 6. pytest's own setting is enough

With `tmp_path_retention_policy` set to `failed`, pytest deletes each test's temp folder as soon as the test passes. The setting ran on the full suite, against the first full run's leftovers, and every selected test passed. Two tests ran separately with the same setting and also passed, since they start pytest in an environment that can't load the timing plugin.

| | Default | `failed` |
| --- | --- | --- |
| Entries left when the tests finish | 1,412,127 | about 138,000 |
| Entries left after a passing run ends | 1,412,127 | none in its own folder |
| Time to delete one run's files | 143 s, paid by a later run | 29 s across four workers, then 12 s at the end |

Across four workers, that's about 19 s of waiting for the run that made the files, instead of about 143 s for a later one. The files are still in memory when each test ends, and four workers share the work, so the total cost falls instead of moving.

The setting has three limits:

1. It keeps the files of a test whose body fails. It deletes them when the setup or the teardown raises an error instead, so those failures have to be run again with the default setting to see their files.
2. It doesn't speed up the deletion of folders that already exist. Runs keep paying for those until they're gone, and so do runs beside a branch that doesn't have the setting yet.
3. A run that is killed still leaves a locked folder for three days, but a much smaller one. In a small test, it held only the files of the test that was running.

#### 7. The options compared

The five requirements are: tests stay isolated (1), files from failed tests are kept (2), no run deletes an active run's files (3), disk use stays bounded (4), and the total cost goes down (5).

| Option | Measured effect | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| **Retention policy `failed`** | 143 s becomes about 19 s for each full run | Yes | Yes, except setup and teardown errors | Yes | Yes | Yes |
| No change | 143 s for each full run's folder, more when cleanups overlap | Yes | Yes | Yes | Three runs, plus interrupted ones for three days | No |
| A folder for each worktree (#943) | Overlapping cleanups took 2.6 times as long | Yes | Yes | Yes | Three runs for each worktree, so it grows with worktrees | No |
| A folder for each run, using `--basetemp` | Untested. pytest never deletes a folder with a unique name | Yes | Yes | Yes | No, unless we write our own cleanup | No, it moves to that cleanup |
| Retention count of 1 | An active run's files were safe. The cost is untested, but each full run's folder is still deleted later | Yes | Only the newest run | Yes | Yes | No |
| Retention count of 0, or policy `none` | A second run deleted an active run's files | No | No | **No** | Yes | Untested |
| Fewer files: no sample hooks (an empty `GIT_TEMPLATE_DIR`) | 25% fewer entries in two git-heavy test files, which still passed | Yes | Yes | Yes | Yes | Partly |
| Newer pytest | Untested. A fix for overlapping cleanups merged for 9.2.1, which isn't released | Yes | Yes | Yes | Same as today | Partly |
| A temp folder in memory | Untested. Three kept full runs would need several gigabytes | Yes | Until a restart | Yes | Bounded by memory | Untested |
| Deleting in the background | Untested. The same disk work competes with the next run | Yes | Yes | Needs our own locking | Yes | No, it moves |

#### 8. The light run's cutoff still stands

#1402 chose two test files as the point where a light run uses four workers. Its timings came from two benchmarks:

1. **The final benchmark was isolated.** It gave each worktree its own temp folder with `PYTEST_DEBUG_TEMPROOT` and emptied it before each batch. No full run's leftovers could reach it, and each version ran the same selections, so any cleanup of its own files applied to both.
2. **The first timings used the shared folder.** One of them looks like a cleanup: a selection that normally takes 4 s took 36.6 s, with 13 s of extra CPU time and 19 s of waiting. That run was already reported as an outlier, and the medians don't depend on it. In every other one-worker run taken alone, elapsed time matched CPU time to within a second, so nothing was waiting for the disk.

The benchmarks give no reason to change the cutoff. The past run times in the logs, which #1402 used to estimate total savings, can include cleanup, so that estimate is less certain than the cutoff.

#### 9. Recommendation: one pytest setting, and supersede #943

Add this line to `[tool.pytest.ini_options]` in `pyproject.toml`:

```toml
tmp_path_retention_policy = "failed"
```

- **Saves:** about two minutes of cleanup for each full run in these measurements, and more when cleanups overlap. The run that waits can be a light run. It also removes most of the unpredictability, since a light run no longer inherits a full run's files.
- **Costs:** one line and a full verification run. There's no custom code to maintain, and removing the line undoes it.
- **Risk:** low. Losing the files after a setup or teardown error is the only diagnostic loss we found.

**#943 should be superseded.** Its premise was that one worktree pays for another's cleanup. The larger cost is that so many files are kept at all, and separate folders keep more of them.

We didn't choose removing git's sample hooks because it saves 25% where the setting saves 90%. It could still be added later. Upgrading pytest once 9.2.1 is out is worth doing on its own, since it stops overlapping runs from waiting for the same deletion.

### Measured, estimated, assumed, and unresolved

| Kind | Statement |
| --- | --- |
| Measured | Cleanup causes the delay: 1.5 s without it, and 14.3 s with it, on the same test and leftovers |
| Measured | One full run leaves 1.41 million entries, and deleting them took 143 s |
| Measured | `failed` leaves 90% fewer entries when the tests finish and passes the full suite |
| Measured | Three overlapping cleanups in separate folders take 2.6 times as long as one |
| Estimated | The 13-minute stalls were two or three full runs' folders, deleted from a busy disk |
| Estimated | About two minutes of cleanup saved for each full run. The wait is shorter when a full run's inner test pays for it, since the other workers keep going |
| Assumed | Setup and teardown errors are rare enough that running the test again is acceptable |
| Unresolved | How long a full run takes with the setting on a quiet machine, start to finish. The smallest test is one full run each way with nothing else running |
| Unresolved | How long cleanup takes with several full-size folders and other suites using the disk. A traced run of the test in finding 1 against three of them would settle it |

### Follow-ups

None are filed, since #1475 asks for a decision first. If the maintainer approves the setting, it can go into its own issue or replace the proposal in #943.

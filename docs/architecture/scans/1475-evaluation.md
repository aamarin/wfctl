# Evaluation scan for #1475

A full test run leaves about 1.4 million files and folders behind, and a later run has to delete them before it can finish. That deletion took 143 s in a controlled full run. It caused the delay in every controlled test, and it's the likely cause of the 13-minute stalls. We recommend one line in `pyproject.toml`, `tmp_path_retention_policy = "failed"`, which makes each run delete its own passing tests' files as it goes. Issue #943, a separate temp folder for each worktree, should be superseded, since it doesn't reduce the number of files to delete.

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. The coverage rows are the issue's ten acceptance criteria, which were fixed before any measurement. Nothing here changes the test suite. The maintainer decides whether the fix goes ahead.

## Session 2026-12-30

- Verdict: satisfied
- Scope: pytest 9.1.1 and `pytest-xdist` 3.9.0 on Python 3.13, with this branch at 76d72445. The work used two of the four allowed full runs. Every experiment used its own temp folder. The first full run had two failures, both in tests that start pytest in an environment that can't load the timing plugin. They pass without the plugin.
- Load: the machine was shared. No other test run overlapped with finding 1, where the load average was 5 - 8, or finding 4, where it fell from 26 to 8 after the test files were copied. Another worktree's full run overlapped with most of the second full run (load 7 - 18), including about the last 40 s of its 143 s cleanup. It also overlapped with all the light runs (load 10 - 11), which ran two at a time beside the test of git's sample hooks. Their total times aren't clean, so a timing plugin measured the cleanup separately from the tests.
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
| 8 | Whether pytest's existing settings are enough | Resolved: yes, with the five limits in finding 6 |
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

Three factors add up:

1. **The suite leaves far more behind.** #936 measured about 300,000 entries for each full run. One now leaves 1,412,127, or 4.7 times as many. The suite grew from 6,067 to about 16,700 tests.
2. **Old leftovers have to be read from disk.** Uncached entries took 133 microseconds each to delete in finding 1, against 28 cached. About 10 of the 13 seconds were spent waiting for the disk.
3. **The disk has a limit.** Deleting three folders at once went at about the same rate in total as deleting one, roughly 7,000 - 9,400 entries a second in finding 4. Other suites using the disk leave less of that for the cleanup.

One full run's folder took 143 s to delete during another full run. Two or three such folders, with other suites using the disk, could reach 13 minutes. That last step is an estimate. The 778 s and 812 s runs weren't traced, and we don't know how many entries they deleted.

The stall can also come at the end of a run, after the last test, since that's when the outer pytest run does its own cleanup. We didn't time that case with a full run's folder.

#### 3. Git repositories make up two-thirds of the leftovers

| What one full run leaves | Entries | Share |
| --- | --- | --- |
| Git objects | 323,556 | 23% |
| Git's sample hooks, copied into every new repository | 287,670 | 20% |
| Other files inside `.git` | 320,053 | 23% |
| The `bundle` fixture, built for every test | 117,046 | 8% |
| Files the tests write, and wfctl's state folders | 363,802 | 26% |

The count leaves out the links pytest makes to its newest folders, which is probably why the deletion in finding 5 removed 0.4% more.

The other possible contributors:

- **pytest** performs the whole deletion, in one process.
- **`pytest-xdist`** adds nothing measurable. Its workers don't clean up old folders (finding 4).
- **Interrupted runs** leave their folder locked, and pytest keeps a locked folder for three days. The folder is then deleted by whichever run finishes next, so the cost arrives days later.
- **Many entries directly in `/tmp`** don't matter. Creating and deleting a folder took 59 microseconds beside tens of thousands of other entries and 56 in an empty folder.

#### 4. Sharing a folder isn't what makes cleanup slow

These runs used 48,129 uncached entries for each folder, over three rounds. They all ran from one worktree, with a temp folder standing in for each worktree, since pytest's cleanup looks only at the temp folder.

| Runs at the same time | Cleanup for each run, median (range) |
| --- | --- |
| One | 5.9 s (5.6 - 6.8) |
| Three, sharing one folder and one set of leftovers | 5.6 s (5.1 - 7.1) |
| Three, each with its own folder and leftovers | 15.5 s (14.1 - 17.4) |
| One, with four workers | 5.6 s (5.4 - 7.3) |

The issue assumed that runs finishing together slow each other down on the same leftovers. They don't, but all three wait for the same deletion, so one folder's cost is paid three times. Each run deleted about a third of the files and found the rest already gone.

Separate folders don't make the work smaller. The three folders held three times as many files as the shared one, and the cleanups took 2.6 times as long, so each file cost about the same. We didn't test a shared folder that holds three old runs, but it has the same number of files to delete.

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
| Entries left when the tests finish | 1,412,127 | about 138,000, counted in the run's last minute |
| Entries left after a passing run ends | 1,412,127 | none in its own folder |
| Time to delete one run's files | 143 s, paid by a later run | 29 s across four workers, then 12 s at the end |

Across four workers, that's about 19 s of waiting for the run that made the files, instead of about 143 s for a later one. The files are still in memory when each test ends, and four workers share the work, so the total cost falls instead of moving.

The setting has five limits:

1. It keeps the files of a test whose body fails. It deletes them when the setup or the teardown raises an error instead, so those failures have to be run again with the default setting to see their files.
2. It doesn't speed up the deletion of folders that already exist. Runs keep paying for those until they're gone, and so do runs beside a branch that doesn't have the setting yet.
3. A full run with any failure keeps everything that's left when its tests finish, since pytest deletes the run's own folder only when every test passes. That's about 138,000 entries, mostly from the `bundle` fixture, whose files aren't in the tests' own temp folders. At the rates measured here, a later run would take about 14 - 21 s to delete them.
4. A run that is killed leaves a locked folder for three days. It holds the `bundle` files made so far and the files of the tests that were running, so a full run killed near its end would leave about as much as a failed one.
5. It doesn't stop another worktree's runs from deleting a failed run's files. A full run creates two folders, its own and one for the pytest run that the test in finding 1 starts. As a result, the next full run deletes a failed full run's files, with or without the setting. Our second full run did this to the first one. The setting helps only when the later runs are light, pass, and run one at a time: in a small test, the files were still there after eight of those, against three by default.

#### 7. The options compared

The five requirements are: tests stay isolated (1), files from failed tests are kept (2), no run deletes an active run's files (3), disk use stays bounded (4), and the total cost goes down (5).

| Option | Measured effect | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| **Retention policy `failed`** | 143 s becomes about 19 s for each full run | Yes | Yes, except setup and teardown errors. Other worktrees can still delete them, as they can today | Yes | Yes | Yes |
| No change | 143 s for each full run's folder, more when cleanups overlap | Yes | Yes | Yes | Three runs, plus interrupted ones for three days | No |
| A folder for each worktree (#943) | The same number of files to delete, at the same cost for each file | Yes | Yes, and other worktrees can't delete them | Yes | Three runs for each worktree, so it grows with worktrees | No |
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
2. **The first timings used the shared folder, and two of them look like a cleanup.** One selection that normally takes 4 s took 36.6 s on one worker, with 13 s of extra CPU time and 19 s of waiting. Another, with two test files, took 105 s on four workers. Two files is the size of the cutoff, so that run matters more, but 12 repeats of it took 6 - 8 s. #1402 had already reported both as outliers with cleanup as the likely cause, and the medians don't depend on them. In 67 of the other 68 one-worker runs taken alone, elapsed time was at most a second above CPU time. The last one was 4 s above, on a run of 133 s, so none of them shows a long wait for the disk.

The benchmarks give no reason to change the cutoff. The past run times in the logs, which #1402 used to estimate total savings, can include cleanup, so that estimate is less certain than the cutoff.

#### 9. Recommendation: one pytest setting, and supersede #943

Add this line to `[tool.pytest.ini_options]` in `pyproject.toml`:

```toml
tmp_path_retention_policy = "failed"
```

- **Saves:** about two minutes of cleanup for each full run in these measurements, and more when cleanups overlap. The run that waits can be a light run. It also removes most of the unpredictability. Once every branch has the setting, a light run inherits a full run's files only when that run failed or was killed, and then about a tenth as many.
- **Costs:** one line and a full verification run. There's no custom code to maintain, and removing the line undoes it.
- **Risk:** low. Losing the files after a setup or teardown error is the only diagnostic loss we found.

**#943 should be superseded.** It gives two reasons for separate folders:

1. **One worktree pays for another's cleanup.** The larger cost is that so many files are kept at all, and separate folders keep more of them. The setting removes about 90% of them.
2. **A worktree can lose its last failed run's files to another worktree's runs.** The setting doesn't fix this (limit 5 in finding 6), and a separate folder does.

We still recommend superseding it, since stalls are the problem #1475 set out to solve, and #943 names no case of lost files. If keeping those files matters to the maintainer, #943 can be narrowed to that reason instead. With the setting on, separate folders would hold few files, so they'd cost little.

We didn't choose removing git's sample hooks because the hooks are 20% of what a full run leaves, and the setting removes about 90%. It could still be added later. Upgrading pytest once 9.2.1 is out is worth doing on its own, since it stops overlapping runs from waiting for the same deletion.

### Measured, estimated, assumed, and unresolved

| Kind | Statement |
| --- | --- |
| Measured | Cleanup causes the delay: 1.5 s without it, and 14.3 s with it, on the same test and leftovers |
| Measured | One full run leaves 1.41 million entries, and deleting them took 143 s |
| Measured | `failed` leaves about 90% fewer entries when the tests finish and passes the full suite |
| Measured | Three separate folders hold three times the files, and deleting them at once takes 2.6 times as long |
| Measured | The next full run deletes a failed full run's files, with or without `failed` |
| Estimated | The 13-minute stalls were two or three full runs' folders, deleted from a busy disk |
| Estimated | About two minutes of cleanup saved for each full run. The wait is shorter when a full run's inner test pays for it, since the other workers keep going |
| Estimated | A failed full run costs a later run about 14 - 21 s with the setting on |
| Assumed | Setup and teardown errors are rare enough that running the test again is acceptable |
| Unresolved | How long a full run takes with the setting on a quiet machine, start to finish. The smallest test is one full run each way with nothing else running |
| Unresolved | How long cleanup takes with several full-size folders and other suites using the disk. A traced run of the test in finding 1 against three of them would settle it |

### Follow-ups

None are filed, since #1475 asks for a decision first. If the maintainer approves the setting, it can go into its own issue or replace the proposal in #943.

# Light-run selections on one worker and on four

> **Updated on 2026-12-27.** `measurements-before-after.md` holds the final
> before-and-after results and replaces the savings estimates here. The 35% and
> 26% below assume that no light run overlaps another. The estimate is now 19 - 29%
> of all light-run time. Two files is supported by the evidence, not proven best.

Four workers start to save time at about 7 seconds of one-worker time, and
large selections finish in about half the time. The size chosen is two test
files. When three light runs overlap and all use four workers, small selections
get slower and large ones still finish sooner.

## How it was measured

- **Machine.** 6 cores and 32 GB, shared by several worktrees, on 2026-12-26.
- **Selections.** 14 are what the script would pick for a past merged PR, and
  one is the live scenario tests. The files were picked to cover one file up to
  24, and 3 seconds up to 8 minutes.
- **Order.** Each repeat switched which worker count ran first.
- **Alone.** No other run of mine was going. Another worktree's light run used
  about one core for most of these timings, so the machine was never idle.
- **Overlapping.** I kept two other selections running in a loop beside the
  timed one (7 files and 3 files), first on one worker each and then on four.
  Three repeats of each.
- Times are the median, with the fastest and slowest in parentheses. Memory is
  the peak for the run and everything it started.

## Results alone

| Files | Tests | Runs of each | One worker, s | Four workers, s | Change, s | CPU one / four, s | Memory one / four, MB |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 155 | 5 | 2.8 (2.6 - 3.4) | 5.8 (5.1 - 7.8) | +2.9 | 3 / 15 | 51 / 203 |
| 1 | 103 | 6 | 4.2 (2.9 - 36.6) | 5.8 (4.9 - 6.9) | +1.6 | 4 / 15 | 53 / 187 |
| 4 | 234 | 5 | 4.8 (4.4 - 5.8) | 6.5 (5.9 - 7.7) | +1.8 | 5 / 18 | 57 / 204 |
| 1 | 40 | 6 | 6.2 (4.4 - 9.3) | 6.6 (5.6 - 7.3) | +0.4 | 6 / 17 | 52 / 185 |
| 1 | 27 | 5 | 8.0 (7.8 - 11.7) | 7.1 (7.0 - 10.3) | -0.9 | 8 / 20 | 58 / 207 |
| 2 | 199 | 5 | 8.1 (7.6 - 10.0) | 7.5 (7.0 - 9.4) | -0.6 | 8 / 22 | 71 / 214 |
| 3 | 141 | 5 | 8.9 (8.6 - 11.4) | 7.7 (7.5 - 10.0) | -1.3 | 9 / 22 | 67 / 221 |
| 2 | 199 | 4 | 20.0 (19.4 - 25.1) | 11.4 (10.8 - 14.2) | -8.5 | 19 / 37 | 100 / 248 |
| 4 | 258 | 4 | 22.1 (21.7 - 27.4) | 12.3 (11.5 - 15.1) | -9.7 | 22 / 41 | 66 / 229 |
| 1 | 6 | 4 | 23.5 (23.1 - 29.2) | 13.6 (13.0 - 17.8) | -9.9 | 24 / 39 | 70 / 258 |
| 3 | 329 | 4 | 53.2 (49.2 - 59.7) | 26.4 (24.9 - 31.4) | -26.8 | 54 / 79 | 75 / 232 |
| 7 | 324 | 4 | 55.5 (50.8 - 61.4) | 29.6 (27.6 - 31.8) | -25.9 | 56 / 79 | 226 / 393 |
| 15 | 678 | 3 | 114.5 (114.0 - 138.1) | 47.1 (46.1 - 52.3) | -67.3 | 115 / 168 | 69 / 237 |
| 7 | 468 | 3 | 244.6 (242.2 - 293.6) | 100.9 (99.6 - 114.9) | -143.6 | 245 / 375 | 119 / 324 |
| 24 | 2301 | 2 | 490.4 (462.6 - 518.2) | 240.0 (181.2 - 298.9) | -250.3 | 501 / 625 | 122 / 344 |

- **Startup.** Four workers add 2 - 3 seconds to the quickest selections, along
  with about 12 seconds of CPU time and 145 MB of memory.
- **Total cost.** Large selections use 25 - 55% more CPU time on four workers.
- **Outlier.** The 36.6 s run was the first timing of the session. I kept it,
  and it's why that row's range is wide.

## Results with two other runs going

| Files | Tests | All three on one worker, s | Only this one on four, s | Only the other two on four, s | All three on four, s |
| --- | --- | --- | --- | --- | --- |
| 2 | 199 | 8.9 (8.7 - 9.6) | 8.3 (8.2 - 10.0) | 19.9 (10.9 - 21.9) | 11.8 (10.4 - 20.2) |
| 3 | 141 | 9.5 (9.5 - 9.7) | 9.3 (9.1 - 9.6) | 18.6 (16.3 - 20.2) | 18.7 (15.5 - 20.0) |
| 4 | 258 | 24.5 (24.5 - 25.0) | 14.3 (14.3 - 15.4) | 39.3 (39.3 - 44.1) | 22.4 (21.8 - 24.5) |
| 1 | 6 | 26.4 (25.8 - 26.4) | 16.0 (15.8 - 16.4) | 43.8 (41.4 - 45.2) | 27.2 (25.1 - 31.3) |
| 7 | 324 | 54.6 (54.4 - 55.0) | 31.7 (31.5 - 32.7) | 94.2 (91.0 - 98.0) | 49.1 (47.8 - 52.7) |
| 15 | 678 | 121.1 (121.0 - 123.2) | 52.3 (51.5 - 53.1) | 207.3 (205.0 - 212.7) | 84.5 (80.5 - 91.9) |

If all three runs move from one worker to four, the smallest two selections get
slower, the next two stay about the same, and the largest two finish sooner.
Most of that slowdown comes from the other two runs using more of the machine.
Keeping the timed run on one worker didn't help it, as the last two columns
show. The other two runs never stopped in this test. Real ones on four workers
finish sooner, so they'd overlap less.

## Failures

None. Each selection ran the same tests with the same results in every run, on
one worker and on four. That covers 101 four-worker runs, plus one run of the
whole suite (14,713 tests).

## Choosing the size

**Measure.** The size has to be known before pytest starts, without saved
timings. Number of files, number of tests, and file size in KB track test time
about equally well over 163 past selections (correlation 0.76 - 0.78). Number
of files is the simplest, so the script uses it.

**Rule.** Take the size that saves the most time over past light runs. If sizes
are within 1 percentage point, take the one with the fewest runs that lose more
than 5 seconds compared with the better choice for that run. A selection below
the size has to exist, since the issue asks for one.

The model is fitted to every row of the first table but the last: a selection that takes `t` seconds on
one worker takes 4.4 + 0.39 × `t` on four. It's applied to the 610 past light
runs that picked part of the suite, and to the selections of the 163 merged PRs
that would pick part of it.

| Smallest selection on four workers | Light runs: time saved | Light runs losing over 5 s | Merged PRs: time saved | Merged PRs losing over 5 s |
| --- | --- | --- | --- | --- |
| 1 file | 58.2% | 0 of 610 | 56.8% | 0 of 163 |
| **2 files** | 58.0% | 10 of 610 | 57.0% | 2 of 163 |
| 3 files | 57.9% | 22 of 610 | 56.5% | 8 of 163 |
| 4 files | 58.0% | 24 of 610 | 55.2% | 18 of 163 |
| 5 files | 57.9% | 30 of 610 | 54.4% | 26 of 163 |
| 6 files | 57.8% | 42 of 610 | 53.7% | 31 of 163 |

The rule gives two files. One file means every selection uses four workers, so
no selection is below the size.

**What two files gets wrong.** A slow single file stays on one worker. The one
timed here gives up about 10 seconds, and the longest past run like it would
have given up about 31. In the other direction, 85 of the 610 past runs would
have been slower than today, by at most 4 seconds.

## Against the earlier estimate

Both columns are the share of all light-run test time saved, including runs that
picked the whole suite, which already use four workers.

| | All 805 past light runs | The 262 better-logged ones |
| --- | --- | --- |
| Earlier estimate | 28% | 21% |
| Earlier estimate, weaker speedup | 23% | 17% |
| From these measurements, run alone | 35% | 26% |
| From these measurements, if three light runs always overlapped | 19% | 14% |

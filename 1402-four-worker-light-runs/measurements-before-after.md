# Before and after: light runs on one worker and on four

Light runs that pick two or more test files now finish a batch of work 27 - 59%
sooner at one and three worktrees, and 17 - 32% sooner at five. At eight, the
batch takes 2 - 11% longer. The maintainer approved keeping the cutoff at two
files on 2026-12-27, after reading these results. The evidence supports that
cutoff but doesn't prove it's the best one.

This file replaces the estimates in `measurements.md` and
`measurements-overlap.md` wherever they disagree. "Before" is `main`'s script at
bcf5da09, and "after" is this branch's at a7a4be59.

Four kinds of result appear below, and they aren't interchangeable:

1. **Batch completion time** is how long a fixed list of runs takes to finish.
   Measured.
2. **Time per run** is how long one light run takes, which is what an agent waits
   for. Measured.
3. **CPU time** is the work the machine does. Measured.
4. **Savings over past runs** apply the measurements to logged history. Estimated.

## How it was measured

- **Machine.** 6 virtual CPUs and 32 GB, shared with other sessions, on
  2026-12-27.
- **Work.** 16 selections from past light runs, from 3 to 30 test files, chosen
  to match the sizes of the 610 past runs that picked part of the suite. The
  worktrees take the next selection from one shared list. The list has 16 runs,
  or 32 at eight worktrees.
- **Order.** Three passes, with the order of the versions changed between passes.
- **Clean or disturbed.** A batch is disturbed when other sessions used more than
  1.5 CPUs on average during it. I set that rule after 7 batches. Each disturbed
  before or after batch at one, three, or five worktrees ran once more, and both
  results are below.
- **Shortened.** The maintainer approved dropping a fourth pass and the remaining
  cutoff batches, since they wouldn't change the decision.

## Batch completion time

Seconds to finish the list, with the change in parentheses.

| Worktrees | Pass | Before | After, clean | After, disturbed |
| --- | --- | --- | --- | --- |
| 1 | 1 | 2,244 | 994 (-56%), rerun | 1,655 (-26%) |
| 1 | 2 | 1,978 | 814 (-59%) | |
| 1 | 3 | 2,062 | 994 (-52%), rerun | 1,075 (-48%) |
| 3 | 1 | 938 | 643 (-31%) | |
| 3 | 2 | 926 | 618 (-33%) | |
| 3 | 3 | 1,066 | 781 (-27%), rerun | 901 (-15%) |
| 5 | 1 | 999 disturbed, 922 rerun | 761 (-17%), rerun | 888 (-11%) |
| 5 | 2 | 879 | 598 (-32%) | |
| 5 | 3 | 783 | 608 (-22%) | |
| 8 | 1 | 1,197 | 1,220 (+2%) | |
| 8 | 2 | 1,129 | 1,222 (+8%) | |
| 8 | 3 | 1,083 | 1,198 (+11%) | |

At five worktrees in pass 1, the clean figure compares the two reruns, and the
disturbed one compares the two originals.

Runs finished per hour, from the median clean batch:

| Worktrees | Before | After |
| --- | --- | --- |
| 1 | 28 | 58 |
| 3 | 61 | 90 |
| 5 | 66 | 95 |
| 8 | 102 | 94 |

## Time per run

Clean batches only, in seconds.

| Worktrees | Runs of each | Median, before / after | p95, before / after | Mean, before / after |
| --- | --- | --- | --- | --- |
| 1 | 48 | 44 / 26 | 601 / 218 | 131 / 58 |
| 3 | 48 | 55 / 48 | 720 / 371 | 161 / 116 |
| 5 | 48 | 65 / 79 | 695 / 501 | 174 / 167 |
| 8 | 96 | 84 / 126 | 1,056 / 1,086 | 236 / 278 |

- **Five worktrees help the batch more than the run.** The longest runs finish
  much sooner, so the batch does too. The median run takes 14 seconds longer.
- **Small selections pay first.** The two 3-file selections go from 10 to 17
  seconds at three worktrees, from 11 to 26 at five, and from 15 to 44 at eight.
  Alone, they stay at about 8.
- **At eight worktrees, every size pays.** All 16 selections have a slower median,
  from under 1 second for a 19-file one to about 180 seconds for a 10-file one.

Disturbed batches, which show the change beside other sessions' work:

| Worktrees | Version | Runs | Median | p95 | Mean |
| --- | --- | --- | --- | --- | --- |
| 1 | after | 32 | 37 | 348 | 85 |
| 3 | after | 16 | 70 | 615 | 155 |
| 5 | before | 16 | 105 | 999 | 239 |
| 5 | after | 16 | 100 | 889 | 236 |

## CPU time and memory

| Worktrees | More CPU time after, clean pairs | Peak memory, before / after |
| --- | --- | --- |
| 1 | 34%, 35%, 46% | 0.4 / 0.8 GB |
| 3 | 29%, 29%, 45% | 0.7 / 1.3 GB |
| 5 | 23%, 25%, 34% | 0.8 / 1.9 GB |
| 8 | 18%, 19%, 19% | 1.2 / 2.8 GB |

CPU is what runs out. With the change, a quiet machine gets about as much done per
second at three worktrees as at eight, so more worktrees only share it. The
maintainer accepted the extra CPU time and the slowdown at eight worktrees.

## Verification quality

All 880 counted runs passed. Each selection ran the same tests with the same
results in every run, on both versions, and every run started pytest with the
files it was given.

## Cutoff

**At one worktree,** the times of each selection on one and four workers give the
result for any cutoff:

| Cutoff, files | Completion, clean pass | Completion, disturbed pass | CPU time, clean pass |
| --- | --- | --- | --- |
| **2** | -59% | -26% | +35% |
| 5 | -59% | -26% | +33% |
| 10 | -54% | -26% | +29% |
| 20 | -24% | -9% | +11% |

**At more worktrees,** I ran the other cutoffs as whole batches. Each figure is
the change in completion time against "before" in the same pass, and "d" marks
a comparison with a disturbed batch.

| Cutoff, files | 3 worktrees | 5 worktrees | 8 worktrees |
| --- | --- | --- | --- |
| **2** | -31%, -33% | -11% d, -32% | +8%, +11% |
| 5 | -11%, -32% | -21% d, -21% | not run |
| 10 | -30%, -38% | -12% d, -18% | -1%, +5% |
| 20 | -14%, -30% | -30% d, -14% | +1%, +95% d |

- **These batches can't separate 2, 5, and 10.** Cutoffs of 2 and 5 run the same
  command for 14 of the 16 selections, yet their finish times differed by up to
  188 seconds.
- **A cutoff of 5 didn't clearly protect small selections.** At three worktrees,
  the 3-file selections took 18 and 13 seconds with a cutoff of 5, against 17 and
  15 with 2. The slowdown comes from the other runs using the machine.
- **A cutoff of 20 is gentler but gives up most of the gain.** It uses less CPU
  time and slows small selections less, and it saves less than half as much at
  one worktree, where most light-run time is.

Two files stays because it gets the full gain at one worktree, and nothing
measured did clearly better at three or five.

## How often runs overlap

Share of the time a light run was going, by how many verifies ran at once. This
counts the 896 light and 443 full verifies logged from 2026-12-02 to 2026-12-27.

| Verifies at once | Share of light-run time |
| --- | --- |
| 1 | 57.6% |
| 2 | 31.9% |
| 3 | 7.4% |
| 4 | 1.5% |
| 5 or 6 | 1.6% |
| 7 or more | none |

The logs leave out tests run with pytest directly and logs already deleted, so
real overlap is somewhat higher. I didn't measure six or seven worktrees, so the
point where the change starts to cost time is somewhere from six to eight.

## Estimated and measured savings

| | Original estimate | Measured | Difference |
| --- | --- | --- | --- |
| Runs that pick part of the suite, alone | 58% less time | 52 - 59% less per run | -6 to +1 points |
| The same runs, three at once | about 31% less time | 25 - 31% less per run | -6 to 0 points |

The next table covers every past light run, including the ones that pick the
whole suite and already used four workers. Both columns are estimates.

| | Original estimate | Estimate from this benchmark | Difference |
| --- | --- | --- | --- |
| All past light runs | 35% if alone, 19% if three always overlap | 19 - 29% | 16 to 6 points below the first figure, 0 to 10 above the second |

- **Why it's lower than 35%.** The first figure assumed no run overlaps another.
  The new range weights each result by the overlap table above.
- **How the range is made.** Runs that pick part of the suite take 48% less time
  each from the clean pairs and 31% less from the disturbed ones. Two and four at
  once weren't measured, so they're read off a straight line. The result is
  multiplied by the 0.6 share that the original model gave those runs.
- **Confidence.** High that the change helps at one and three worktrees, since
  every pair agrees. Moderate at five, where the batch gains and the median run
  doesn't. Low for the savings over past runs, since that uses one day's timings,
  16 selections, and incomplete logs.

## Limits

- Three of the clean pairs at one and three worktrees compare a rerun with a
  "before" batch from hours earlier.
- The overlapping runs are all light runs. In practice, many are full verifies on
  four workers, which use more of the machine.
- Three pairs for each number of worktrees show the direction, not a precise
  figure.

## After #1410 and #1411

#1410 makes four workers cheaper to start, which favors a low cutoff. #1411 makes
tests that call Git often shorter, which slightly favors a higher one. Neither
should change the result much, since moving the cutoff from 2 to 5 changes the
estimated total by less than 1 point.

Once both land, time a 1-file, two 3-file, and a 5-file selection on one and four
workers, at one and three worktrees, five times each. Raise the cutoff to 5 if the
3-file selections lose more than 5 seconds at one worktree. Drop the cutoff if the
1-file selection gains.

## What the evidence cost

| | |
| --- | --- |
| Elapsed time | 15.2 hours |
| Batches running | 12.6 hours |
| Waiting for a quiet machine | 2.1 hours |
| CPU time | 45.8 CPU-hours |
| Batches | 48, including 3 trial batches left out of the results |

It needed no extra spending. The earlier timings in the other two files aren't
included.

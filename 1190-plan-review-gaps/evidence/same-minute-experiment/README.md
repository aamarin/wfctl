# Missed review in the same minute, 2026-12-16

At 352f2f80, `wfctl corrections --plan` can print a known count, including zero, when a review after the starting round was never saved. This breaks FR-004.

`repro.py` saves and counts through the wfctl CLI in throwaway repositories, with only the save's clock set. `real_clock.py` repeats the first case with no clock change. `enumerate.py` plays every history of 2 to 5 reviews on a minute grid through the counting function. `proposed.diff` is a trial correction that was run in a scratch copy and isn't in the branch.

| Generated histories | Cases | At 352f2f80 | With the trial correction |
| --- | --- | --- | --- |
| A review after the starting round wasn't saved, and the count reads as known | 9,376 | 1,080 | 0 |
| Every review was saved, and the count reads as unknown | 2,504 | 1,884 | 1,884 |
| Only an earlier review wasn't saved, and the count reads as unknown | 6,176 | 3,696 | 4,664 |

The grid puts reviews 0 or 1 minute apart, so these shares don't show how often each case happens. The second row is #1228's false alarms, which the trial doesn't change.

The correction was made on the branch at e8bcec9b, in a slightly different form that adds no second reason beside a lost round. It gives the same three numbers. `results-proposed.txt` is from the trial.

Of the existing tests for the count, 112 pass with the trial and 6 fail. Four of the six expect a known count when an earlier review is missing or has no readable time, and two list the exact reasons and now get one more.

# Two files is still the right size when light runs overlap

> **Updated on 2026-12-27.** `measurements-before-after.md` holds the final
> before-and-after results and replaces the savings estimates here. Its overlap
> table also counts full verifies. Two files is supported by the evidence, not proven best.

Any size from one to six files saves about the same total time, whether a light
run is alone or beside two others. Two files comes out best when the run is
alone or beside runs on one worker. Four files is slightly better when the
others already use four workers. The size stays at two.

The testing review asked for this check (TR-008), since `measurements.md` chose
the size from runs timed alone. I timed the three quickest selections beside
two other runs, six repeats each, and added six repeats for the next two.
This table replaces the second table in `measurements.md`.

| Files | Tests | All three on one worker, s | Only this one on four, s | Only the other two on four, s | All three on four, s |
| --- | --- | --- | --- | --- | --- |
| 2 | 155 | 3.8 (3.7 - 7.6) | 8.2 (7.7 - 9.6) | 8.6 (8.2 - 9.1) | 17.5 (16.7 - 21.8) |
| 1 | 103 | 3.6 (3.4 - 4.3) | 7.7 (7.4 - 9.2) | 5.1 (3.9 - 7.1) | 9.8 (9.3 - 11.2) |
| 4 | 234 | 6.5 (6.1 - 7.1) | 9.5 (9.1 - 10.4) | 14.0 (8.3 - 16.8) | 17.4 (13.5 - 21.7) |
| 2 | 199 | 10.6 (8.7 - 11.9) | 10.8 (8.2 - 12.2) | 19.3 (10.9 - 23.2) | 16.1 (10.4 - 22.1) |
| 3 | 141 | 11.8 (9.5 - 13.8) | 12.5 (9.1 - 14.1) | 20.2 (16.3 - 28.5) | 18.7 (15.5 - 30.6) |
| 4 | 258 | 24.5 (24.5 - 25.0) | 14.3 (14.3 - 15.4) | 39.3 (39.3 - 44.1) | 22.4 (21.8 - 24.5) |
| 1 | 6 | 26.4 (25.8 - 26.4) | 16.0 (15.8 - 16.4) | 43.8 (41.4 - 45.2) | 27.2 (25.1 - 31.3) |
| 7 | 324 | 54.6 (54.4 - 55.0) | 31.7 (31.5 - 32.7) | 94.2 (91.0 - 98.0) | 49.1 (47.8 - 52.7) |
| 15 | 678 | 121.1 (121.0 - 123.2) | 52.3 (51.5 - 53.1) | 207.3 (205.0 - 212.7) | 84.5 (80.5 - 91.9) |

## What it shows

- **The quickest selections lose the most.** Two quick files take 8.6 s on one
  worker and 17.5 s on four, when both other runs use four. Alone, the same pair
  goes from 2.8 s to 5.8 s.
- **Selections of 20 seconds and up still gain.** They finish in 41 - 62% of
  the one-worker time in every column pair.
- **If all three runs move to four workers together,** every selection under
  about 12 seconds gets slower than when all three used one. The ones around
  25 seconds end up level, and longer ones finish sooner.

## Sizes compared with the other two runs held fixed

This applies each pair of columns to the same 610 past light runs. Between two
measured selections, the time is read off a straight line. "Losing" counts the
runs that take over 5 seconds longer than their better choice.

| Smallest selection on four workers | Alone: saved, losing | Others on one worker: saved, losing | Others on four workers: saved, losing |
| --- | --- | --- | --- |
| 1 file | 57.1%, 0 | 54.5%, 0 | 57.1%, 47 |
| **2 files** | 56.9%, 10 | 54.4%, 10 | 57.0%, 54 |
| 3 files | 56.8%, 23 | 54.3%, 22 | 56.9%, 52 |
| 4 files | 56.8%, 25 | 54.4%, 24 | 57.0%, 35 |
| 5 files | 56.8%, 32 | 54.4%, 30 | 56.9%, 45 |
| 6 files | 56.6%, 45 | 54.3%, 42 | 56.8%, 53 |
| 8 files | 49.4%, 100 | 47.3%, 96 | 49.5%, 112 |

The other two runs never stopped during these timings, so they overlap more
than real light runs do.

## Two unusually slow runs

One selection took 36.6 s on one worker, against about 4 s normally, and another
took 105 s on four workers, against about 6 s. The second came up when I repeated
eight timings at the changed commit, and 12 more tries of it took 6 - 8 s.

The likely cause is pytest's own cleanup, which affects one worker as much as
four. pytest keeps the temporary folders of its last three runs, and a later run
deletes the oldest before it exits. Both slow runs came soon after a run of the
whole suite. To test this, I ran a tenth of the suite in a separate temporary
folder, which left 248,000 files. The quick run that deleted them took 9.7 s on
one worker, and the same run took 2.4 s before and after. This change doesn't
affect that cleanup.

## Repeated at the changed commit

| Files | Tests | One worker, s | Four workers, s |
| --- | --- | --- | --- |
| 2 | 199 | 24.1 | 14.0 |
| 7 | 324 | 58.9 | 32.9 |
| 15 | 678 | 133.0 | 49.4 |

The fourth selection repeated is the 105 s run above, which took 3.4 s on one
worker.

## Failures

None in any of the 322 timed runs, 161 of them on four workers. Each selection
ran the same tests with the same results every time.

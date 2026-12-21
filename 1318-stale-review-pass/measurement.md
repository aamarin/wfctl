# Measurement: 1318-stale-review-pass

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | unavailable | new commits |
| code 4 | unavailable | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | unavailable | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 1 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | unavailable | completed |
| code 3 | 2 warning, 1 nit | unavailable | completed |
| code 4 | 2 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
| security 2 | 1 low | 0 | completed |
| security 3 | none | unavailable | completed |
| security 4 | 1 low | unavailable | completed |
| plan 1 | 1 blocker, 6 major, 4 minor | 0 | unsatisfied |
| plan 2 | 3 major, 6 minor | unavailable | satisfied |
| plan 3 | 1 major, 6 minor | unavailable | satisfied |
| plan 4 | 1 major, 9 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 11 | 0 | 0 | 4 | 7 applied |
| plan 2 | 9 | 4 | 7 | 6 | 3 applied |
| plan 3 | 7 | 6 | 10 | 6 | 1 applied |
| plan 4 | 10 | 6 | 11 | 9 | 1 deferred |
| testing 1 | 10 | 0 | 0 | 3 | 7 applied |
| testing 2 | 7 | 3 | 7 | 4 | 3 applied |
| testing 3 | 5 | 4 | 10 | 4 | 1 applied |
| testing 4 | 8 | 4 | 11 | 7 | 1 deferred |

- Verify runs: 9, of which 9 passed
- Sign-offs: 2
- PR: 1,336

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 16,529 | 3m 48s |
| code 2 | 8,720 | 3m 04s |
| code 3 | 10,054 | 2m 24s |
| code 4 | 5,220 | 1m 36s |
| security 1 | 11,781 | 2m 34s |
| security 2 | 5,383 | 1m 47s |
| security 3 | 4,729 | 1m 38s |
| security 4 | 9,683 | 2m 11s |
| plan 1 | 15,540 | unavailable |
| plan 2 | 14,837 | unavailable |
| plan 3 | 13,564 | unavailable |
| plan 4 | 13,957 | unavailable |
| testing 1 | 16,275 | unavailable |
| testing 2 | 12,156 | unavailable |
| testing 3 | 14,259 | unavailable |
| testing 4 | 21,364 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,170 | partial |
| tokens.cache_write | 4,618,990 | partial |
| tokens.cache_read | 160,929,176 | partial |
| tokens.output | 687,661 | partial |
| calls | 1,049 | partial |
| agent_time | 10,008 | partial |
| agent_effort | 12,907 | partial |
| uncertain_effort | 69 | partial |
| measuring_time | 5 | partial |
| waiting_time | 141,524 | partial |
| prompts | 95 | partial |
| compactions | 2 | partial |
| review_time | 1,142 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-19T20:29:29Z | measured |
| session_end | 2026-12-20T07:30:05Z | measured |
| pr_opened | 1,336 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 84 | 26842 | — | — | 812 |
| planning | 159 | 128458 | 0 | 128458 | 1343 |
| verification | 51 | 43008 | 0 | 43008 | 736 |
| review | 224 | 209723 | 194051 | 15672 | 2917 |
| correction | 531 | 279630 | 0 | 279630 | 6595 |

- Attributed: 96% of output tokens (28% recorded, 68% inferred)
- Unattributed: no-evidence-after-review 22,559, no-step-event 181, pass-findings-not-recorded 4,102
- Usage collection: partial (unreadable-lines)

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 181 | 5 |
| planning | 819 | 564994 | 8836 |
| review | 228 | 122486 | 3562 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1039-plan-review-convergence

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 3 warning, 1 nit | 0 | completed |
| code 2 | 1 warning | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| plan 1 | 4 blocker, 14 major, 8 minor | 4 | unsatisfied |
| plan 2 | 16 major, 11 minor | 3 | satisfied |
| plan 3 | 6 major, 6 minor | 6 | satisfied |
| plan 4 | 1 blocker, 6 major, 9 minor | 3 | unsatisfied |
| plan 5 | 1 blocker, 1 major, 3 minor | unavailable | unsatisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | finished |

- Verify runs: 6, of which 6 passed
- Sign-offs: 3
- PR: 1,195

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 12,331 | 4m 25s |
| code 2 | 10,470 | 2m 46s |
| security 1 | 5,873 | 1m 26s |
| security 2 | 3,709 | 1m 20s |
| plan 1 | 37,685 | unavailable |
| plan 2 | 23,738 | unavailable |
| plan 3 | 34,235 | unavailable |
| plan 4 | 40,468 | unavailable |
| plan 5 | 42,264 | unavailable |
| testing 1 | 23,526 | unavailable |
| testing 2 | 14,979 | unavailable |
| testing 3 | 20,990 | unavailable |
| testing 4 | 24,476 | unavailable |
| testing 5 | 15,944 | unavailable |
| testing 6 | 15,969 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,868 | measured |
| tokens.cache_write | 4,104,404 | measured |
| tokens.cache_read | 134,766,472 | measured |
| tokens.output | 712,364 | measured |
| calls | 911 | measured |
| agent_time | 8,230 | measured |
| measuring_time | 4,906 | measured |
| waiting_time | 24,331 | measured |
| prompts | 65 | measured |
| compactions | 0 | measured |
| review_time | 597 | measured |
| restarts | 7 | measured |
| session_start | 2026-12-14T12:33:28Z | measured |
| session_end | 2026-12-14T23:17:43Z | measured |
| pr_opened | 1,195 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 251 | 169257 | 3883 |
| verification | 59 | 39825 | 737 |
| review | 418 | 367052 | 5686 |
| implementation | 162 | 114886 | 1869 |
| correction | 21 | 21344 | 140 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

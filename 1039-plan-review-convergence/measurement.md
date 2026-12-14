# Measurement: 1039-plan-review-convergence

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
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

- Verify runs: 1, of which 1 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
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
| tokens.input | 1,374 | measured |
| tokens.cache_write | 3,093,351 | measured |
| tokens.cache_read | 102,381,463 | measured |
| tokens.output | 579,829 | measured |
| calls | 672 | measured |
| agent_time | 6,013 | measured |
| measuring_time | 4,906 | measured |
| waiting_time | 10,751 | measured |
| prompts | 48 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 5 | measured |
| session_start | 2026-12-14T12:33:28Z | measured |
| session_end | 2026-12-14T18:35:40Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 251 | 169257 | 3883 |
| verification | 30 | 22321 | 387 |
| review | 243 | 278305 | 3644 |
| implementation | 148 | 109946 | 1809 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1159-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| security 1 | first | first |
| security 2 | correction | last run unfinished |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | changed-input | changed input |
| plan 5 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| security 1 | 3 medium, 2 low | 0 | replaced by a later run |
| security 2 | 2 low | unavailable | completed |
| plan 1 | 1 blocker, 18 major, 12 minor | 3 | unsatisfied |
| plan 2 | 2 blocker, 16 major, 17 minor | 4 | unsatisfied |
| plan 3 | 3 major, 7 minor | 1 | satisfied |
| plan 4 | 2 blocker, 2 major, 10 minor | 0 | unsatisfied |
| plan 5 | 2 major, 10 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |

- Verify runs: 2, of which 2 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| security 1 | 56,515 | unavailable |
| security 2 | 35,691 | 4m 44s |
| plan 1 | 47,732 | unavailable |
| plan 2 | 47,683 | unavailable |
| plan 3 | 34,328 | unavailable |
| plan 4 | 18,288 | unavailable |
| plan 5 | 13,450 | unavailable |
| testing 1 | 24,629 | unavailable |
| testing 2 | 25,043 | unavailable |
| testing 3 | 18,721 | unavailable |
| testing 4 | 14,981 | unavailable |
| testing 5 | 8,965 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,796 | measured |
| tokens.cache_write | 3,663,952 | measured |
| tokens.cache_read | 121,610,158 | measured |
| tokens.output | 693,085 | measured |
| calls | 864 | measured |
| agent_time | 10,068 | measured |
| measuring_time | 2,513 | measured |
| waiting_time | 6,598 | measured |
| prompts | 64 | measured |
| compactions | 1 | measured |
| review_time | 284 | partial |
| restarts | 7 | measured |
| session_start | 2026-12-14T12:33:26Z | measured |
| session_end | 2026-12-14T17:55:10Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 410 | 253944 | 7675 |
| verification | 21 | 22429 | 245 |
| review | 389 | 393646 | 4933 |
| implementation | 40 | 17900 | 987 |
| correction | 4 | 5166 | 32 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

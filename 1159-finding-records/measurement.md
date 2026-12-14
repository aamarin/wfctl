# Measurement: 1159-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | asked | after a sign-off |
| security 1 | first | first |
| security 2 | correction | last run unfinished |
| security 3 | asked | after a sign-off |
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
| code 1 | 1 blocker, 3 warning, 3 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | 1 | completed |
| code 3 | 1 nit | unavailable | completed |
| security 1 | 3 medium, 2 low | 0 | replaced by a later run |
| security 2 | 2 low | 0 | completed |
| security 3 | none | unavailable | completed |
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

- Verify runs: 6, of which 6 passed
- Sign-offs: 1
- PR: 1,193

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 47,175 | 5m 40s |
| code 2 | 25,872 | 3m 49s |
| code 3 | unavailable | 3m 17s |
| security 1 | 56,515 | unavailable |
| security 2 | 35,691 | 4m 44s |
| security 3 | unavailable | 3m 11s |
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
| tokens.input | 2,146 | measured |
| tokens.cache_write | 4,585,392 | measured |
| tokens.cache_read | 153,034,398 | measured |
| tokens.output | 838,867 | measured |
| calls | 1,035 | measured |
| agent_time | 11,954 | measured |
| measuring_time | 2,538 | measured |
| waiting_time | 12,817 | measured |
| prompts | 75 | measured |
| compactions | 1 | measured |
| review_time | 1,241 | partial |
| restarts | 7 | measured |
| session_start | 2026-12-14T12:33:26Z | measured |
| session_end | 2026-12-14T17:55:10Z | measured |
| pr_opened | 1,193 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 410 | 253944 | 7675 |
| verification | 45 | 40585 | 475 |
| review | 511 | 498935 | 6956 |
| implementation | 40 | 17900 | 987 |
| correction | 29 | 27503 | 281 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

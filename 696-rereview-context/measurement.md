# Measurement: 696-rereview-context

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | correction | after a sign-off |
| code 6 | correction | new commits |
| code 7 | correction | new commits |
| code 8 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | after a sign-off |
| security 6 | correction | new commits |
| security 7 | correction | new commits |
| security 8 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | changed-input | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 4 nit, 1 blocker | 0 | completed |
| code 2 | 7 nit, 2 warning | 0 | completed |
| code 3 | 1 warning, 2 nit | 0 | completed |
| code 4 | 1 warning | unavailable | completed |
| code 5 | 2 nit | unavailable | completed |
| code 6 | 1 nit | unavailable | completed |
| code 7 | 3 nit | 0 | completed |
| code 8 | none | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 medium | 0 | completed |
| security 3 | 1 medium | 1 | completed |
| security 4 | none | unavailable | completed |
| security 5 | none | unavailable | completed |
| security 6 | none | unavailable | completed |
| security 7 | 1 low | 0 | completed |
| security 8 | none | unavailable | completed |
| plan 1 | 1 blocker, 7 major, 9 minor | 1 | unsatisfied |
| plan 2 | 7 major, 10 minor | 2 | satisfied |
| plan 3 | 6 major, 11 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |

- Verify runs: 12, of which 11 passed
- Sign-offs: 3
- PR: 1,185

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 18,385 | 8m 50s |
| code 2 | 19,097 | 4m 23s |
| code 3 | 12,317 | 2m 58s |
| code 4 | 6,329 | 2m 31s |
| code 5 | 16,666 | 2m 29s |
| code 6 | 8,153 | 2m 04s |
| code 7 | 13,493 | 2m 23s |
| code 8 | 5,472 | 1m 03s |
| security 1 | 11,100 | 3m 43s |
| security 2 | 10,259 | 3m 48s |
| security 3 | 8,736 | 3m 08s |
| security 4 | 8,726 | 2m 59s |
| security 5 | 9,416 | 1m 19s |
| security 6 | 5,156 | 0m 45s |
| security 7 | 13,650 | 1m 54s |
| security 8 | 5,400 | 0m 49s |
| plan 1 | 33,530 | unavailable |
| plan 2 | 19,554 | unavailable |
| plan 3 | 18,729 | unavailable |
| testing 1 | 26,133 | unavailable |
| testing 2 | 12,093 | unavailable |
| testing 3 | 15,857 | unavailable |
| testing 4 | 20,314 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,420 | measured |
| tokens.cache_write | 5,261,138 | measured |
| tokens.cache_read | 186,289,489 | measured |
| tokens.output | 769,745 | measured |
| calls | 1,175 | measured |
| agent_time | 12,916 | measured |
| measuring_time | 863 | measured |
| waiting_time | 27,338 | measured |
| prompts | 67 | measured |
| compactions | 2 | measured |
| review_time | 2,706 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-14T12:33:24Z | measured |
| session_end | 2026-12-14T23:11:01Z | measured |
| pr_opened | 1,185 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 123 | 86400 | 2555 |
| review | 827 | 479798 | 10455 |
| implementation | 80 | 40188 | 1025 |
| verification | 97 | 102981 | 2066 |
| correction | 48 | 60378 | 743 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

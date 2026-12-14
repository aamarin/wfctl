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
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | after a sign-off |
| security 6 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | changed-input | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 4 nit, 1 blocker | 0 | completed |
| code 2 | 7 nit, 2 warning | 0 | completed |
| code 3 | 1 warning, 2 nit | 0 | completed |
| code 4 | 1 warning | unavailable | completed |
| code 5 | 2 nit | unavailable | completed |
| code 6 | 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 medium | 0 | completed |
| security 3 | 1 medium | 1 | completed |
| security 4 | none | unavailable | completed |
| security 5 | none | unavailable | completed |
| security 6 | none | unavailable | completed |
| plan 1 | 1 blocker, 7 major, 9 minor | 1 | unsatisfied |
| plan 2 | 7 major, 10 minor | 2 | satisfied |
| plan 3 | 6 major, 11 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |

- Verify runs: 8, of which 7 passed
- Sign-offs: 1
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
| security 1 | 11,100 | 3m 43s |
| security 2 | 10,259 | 3m 48s |
| security 3 | 8,736 | 3m 08s |
| security 4 | 8,726 | 2m 59s |
| security 5 | 9,416 | 1m 19s |
| security 6 | 5,156 | 0m 45s |
| plan 1 | 33,530 | unavailable |
| plan 2 | 19,554 | unavailable |
| plan 3 | 18,729 | unavailable |
| testing 1 | 26,133 | unavailable |
| testing 2 | 12,093 | unavailable |
| testing 3 | 15,857 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,950 | measured |
| tokens.cache_write | 3,871,599 | measured |
| tokens.cache_read | 151,867,325 | measured |
| tokens.output | 604,658 | measured |
| calls | 948 | measured |
| agent_time | 10,497 | measured |
| measuring_time | 856 | measured |
| waiting_time | 8,637 | measured |
| prompts | 39 | measured |
| compactions | 2 | measured |
| review_time | 2,337 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-14T12:33:24Z | measured |
| session_end | 2026-12-14T18:36:04Z | measured |
| pr_opened | 1,185 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 123 | 86400 | 2555 |
| review | 641 | 369993 | 8763 |
| implementation | 80 | 40188 | 1025 |
| verification | 73 | 70239 | 1320 |
| correction | 31 | 37838 | 445 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

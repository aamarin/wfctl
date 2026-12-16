# Measurement: 1167-shared-correction-method

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | last run unfinished |
| code 3 | correction | last run unfinished |
| code 4 | correction | last run unfinished |
| code 5 | unavailable | after a sign-off |
| code 6 | unavailable | last run unfinished |
| code 7 | unavailable | last run unfinished |
| code 8 | unavailable | last run unfinished |
| code 9 | unavailable | after a sign-off |
| code 10 | correction | new commits |
| code 11 | correction | new commits |
| code 12 | correction | new commits |
| code 13 | changed-input | after a sign-off |
| code 14 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | unavailable | after a sign-off |
| security 6 | unavailable | last run unfinished |
| security 7 | unavailable | last run unfinished |
| security 8 | unavailable | last run unfinished |
| security 9 | unavailable | after a sign-off |
| security 10 | correction | new commits |
| security 11 | correction | new commits |
| security 12 | correction | new commits |
| security 13 | changed-input | after a sign-off |
| security 14 | changed-input | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | last run unfinished |
| plan 6 | unavailable | last run unfinished |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |
| testing 7 | unavailable | unavailable |
| testing 8 | unavailable | last run unfinished |
| testing 9 | unavailable | last run unfinished |
| testing 10 | unavailable | last run unfinished |
| testing 11 | unavailable | last run unfinished |
| testing 12 | unavailable | last run unfinished |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 8 warning, 6 nit | 2 | replaced by a later run |
| code 2 | 7 warning, 8 nit | 0 | replaced by a later run |
| code 3 | 8 warning, 5 nit | 2 | replaced by a later run |
| code 4 | 8 warning, 9 nit | unavailable | signed off by a person |
| code 5 | 11 warning, 10 nit, 2 blocker | unavailable | replaced by a later run |
| code 6 | 5 warning, 7 nit | unavailable | replaced by a later run |
| code 7 | 8 nit, 2 warning, 1 blocker | unavailable | replaced by a later run |
| code 8 | 5 warning, 14 nit, 1 blocker | unavailable | signed off by a person |
| code 9 | 4 blocker, 5 warning, 9 nit | 0 | completed |
| code 10 | 5 warning, 4 nit | 8 | completed |
| code 11 | 5 blocker, 4 warning, 2 nit | 5 | completed |
| code 12 | 2 warning, 5 nit | unavailable | completed |
| code 13 | 3 warning, 6 nit | 4 | completed |
| code 14 | 2 warning, 3 nit, 4 blocker | unavailable | completed |
| security 1 | 2 medium, 1 low, 2 high | unavailable | completed |
| security 2 | 2 low | 1 | completed |
| security 3 | 2 low | 3 | completed |
| security 4 | none | unavailable | signed off by a person |
| security 5 | none | unavailable | replaced by a later run |
| security 6 | none | unavailable | replaced by a later run |
| security 7 | none | unavailable | replaced by a later run |
| security 8 | none | unavailable | signed off by a person |
| security 9 | 3 medium, 1 low | 2 | completed |
| security 10 | 1 low, 2 medium | 1 | completed |
| security 11 | none | 0 | completed |
| security 12 | none | unavailable | completed |
| security 13 | none | unavailable | completed |
| security 14 | 1 blocker | unavailable | completed |
| plan 1 | 5 blocker, 15 major, 7 minor | 2 | unsatisfied |
| plan 2 | 2 major, 4 minor | 0 | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |
| plan 4 | unavailable | unavailable | unrecorded |
| plan 5 | unavailable | unavailable | unrecorded |
| plan 6 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | finished |
| testing 7 | unavailable | unavailable | unrecorded |
| testing 8 | unavailable | unavailable | unrecorded |
| testing 9 | unavailable | unavailable | unrecorded |
| testing 10 | unavailable | unavailable | unrecorded |
| testing 11 | unavailable | unavailable | unrecorded |
| testing 12 | unavailable | unavailable | finished |

- Verify runs: 30, of which 29 passed
- Sign-offs: 5
- PR: 1,174

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 36,382 | unavailable |
| code 2 | 42,860 | unavailable |
| code 3 | 29,139 | unavailable |
| code 4 | 49,711 | unavailable |
| code 5 | 56,738 | unavailable |
| code 6 | 17,434 | unavailable |
| code 7 | 31,071 | unavailable |
| code 8 | 43,756 | unavailable |
| code 9 | 53,121 | 7m 01s |
| code 10 | 29,069 | 5m 03s |
| code 11 | 29,632 | 5m 17s |
| code 12 | 32,565 | 7m 24s |
| code 13 | 10,580 | 5m 09s |
| code 14 | 21,652 | 3m 57s |
| security 1 | 27,439 | 2m 33s |
| security 2 | 17,388 | 1m 42s |
| security 3 | 16,776 | 3m 15s |
| security 4 | 16,632 | unavailable |
| security 5 | 25,595 | unavailable |
| security 6 | 24,688 | unavailable |
| security 7 | 18,319 | unavailable |
| security 8 | 31,169 | unavailable |
| security 9 | 35,541 | 6m 19s |
| security 10 | 22,060 | 3m 15s |
| security 11 | 14,731 | 7m 46s |
| security 12 | 13,150 | 2m 41s |
| security 13 | 18,360 | 3m 54s |
| security 14 | 11,256 | 2m 59s |
| plan 1 | 40,108 | unavailable |
| plan 2 | 51,961 | unavailable |
| plan 3 | 51,961 | unavailable |
| plan 4 | 22,718 | unavailable |
| plan 5 | 27,312 | unavailable |
| plan 6 | 24,954 | unavailable |
| testing 1 | 27,950 | unavailable |
| testing 2 | 39,598 | unavailable |
| testing 3 | 39,598 | unavailable |
| testing 4 | 39,598 | unavailable |
| testing 5 | 39,598 | unavailable |
| testing 6 | 39,598 | unavailable |
| testing 7 | 10,445 | unavailable |
| testing 8 | 22,792 | unavailable |
| testing 9 | 24,177 | unavailable |
| testing 10 | 22,174 | unavailable |
| testing 11 | 22,718 | unavailable |
| testing 12 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 6,986 | measured |
| tokens.cache_write | 14,199,003 | measured |
| tokens.cache_read | 508,257,120 | measured |
| tokens.output | 2,309,025 | measured |
| calls | 3,437 | measured |
| agent_time | 27,776 | measured |
| measuring_time | 0 | measured |
| waiting_time | 31,330 | measured |
| prompts | 137 | measured |
| compactions | 7 | measured |
| review_time | 4,095 | partial |
| restarts | 5 | measured |
| session_start | 2026-12-13T19:54:22Z | measured |
| session_end | 2026-12-14T13:20:30Z | measured |
| pr_opened | 1,174 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unattributed | 2 | 139 | 6 |
| planning | 147 | 126579 | 2683 |
| verification | 265 | 219812 | 3245 |
| review | 2661 | 1624371 | 35383 |
| implementation | 76 | 54940 | 861 |
| correction | 286 | 283184 | 3637 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

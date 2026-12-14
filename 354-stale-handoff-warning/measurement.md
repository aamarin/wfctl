# Measurement: 354-stale-handoff-warning

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | unavailable | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | unavailable | first |
| security 2 | unavailable | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |
| testing 7 | unavailable | unavailable |
| testing 8 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 nit, 2 warning | unavailable | completed |
| code 2 | 2 warning, 5 nit | 0 | completed |
| code 3 | 3 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | 0 | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 5 major, 8 minor | 0 | satisfied |
| plan 2 | none | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | finished |
| testing 7 | unavailable | unavailable | finished |
| testing 8 | unavailable | unavailable | unrecorded |

- Verify runs: 5, of which 5 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 18,389 | 3m 25s |
| code 2 | 20,126 | 5m 35s |
| code 3 | 11,482 | 2m 17s |
| security 1 | 6,318 | 2m 45s |
| security 2 | 7,888 | 2m 28s |
| security 3 | 8,661 | 1m 50s |
| security 4 | 8,634 | 1m 36s |
| plan 1 | 38,129 | unavailable |
| plan 2 | 38,129 | unavailable |
| testing 1 | 28,906 | unavailable |
| testing 2 | 28,906 | unavailable |
| testing 3 | 28,906 | unavailable |
| testing 4 | 24,220 | unavailable |
| testing 5 | 24,220 | unavailable |
| testing 6 | 24,220 | unavailable |
| testing 7 | 7,048 | unavailable |
| testing 8 | 7,048 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,232 | measured |
| tokens.cache_write | 2,672,455 | measured |
| tokens.cache_read | 78,668,547 | measured |
| tokens.output | 346,999 | measured |
| calls | 591 | measured |
| agent_time | 6,231 | measured |
| measuring_time | 4 | measured |
| waiting_time | 46,639 | measured |
| prompts | 30 | measured |
| compactions | 1 | measured |
| review_time | 1,196 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-13T19:54:25Z | measured |
| session_end | 2026-12-14T08:25:54Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unattributed | 2 | 140 | 6 |
| planning | 121 | 82676 | 1956 |
| verification | 30 | 18748 | 470 |
| review | 399 | 216898 | 6021 |
| implementation | 8 | 4596 | 73 |
| correction | 31 | 23941 | 417 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

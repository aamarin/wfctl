# Measurement: 696-rereview-context

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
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
| security 1 | none | 0 | completed |
| security 2 | 1 medium | 0 | completed |
| security 3 | 1 medium | 1 | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 1 blocker, 7 major, 9 minor | 1 | unsatisfied |
| plan 2 | 7 major, 10 minor | 2 | satisfied |
| plan 3 | 6 major, 11 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |

- Verify runs: 6, of which 5 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 18,385 | 8m 50s |
| code 2 | 19,097 | 4m 23s |
| code 3 | 12,317 | 2m 58s |
| code 4 | 6,329 | 2m 31s |
| security 1 | 11,100 | 3m 43s |
| security 2 | 10,259 | 3m 48s |
| security 3 | 8,736 | 3m 08s |
| security 4 | 8,726 | 2m 59s |
| plan 1 | 33,530 | unavailable |
| plan 2 | 19,554 | unavailable |
| plan 3 | 18,729 | unavailable |
| testing 1 | 26,133 | unavailable |
| testing 2 | 12,093 | unavailable |
| testing 3 | 15,857 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,742 | measured |
| tokens.cache_write | 3,346,215 | measured |
| tokens.cache_read | 137,114,520 | measured |
| tokens.output | 531,983 | measured |
| calls | 848 | measured |
| agent_time | 9,405 | measured |
| measuring_time | 856 | measured |
| waiting_time | 6,588 | measured |
| prompts | 35 | measured |
| compactions | 2 | measured |
| review_time | 1,940 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-14T12:33:24Z | measured |
| session_end | 2026-12-14T17:11:33Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 123 | 86400 | 2555 |
| review | 550 | 306932 | 7590 |
| implementation | 80 | 40188 | 1025 |
| verification | 66 | 65321 | 1163 |
| correction | 29 | 33142 | 429 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

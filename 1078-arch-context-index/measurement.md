# Measurement: 1078-arch-context-index

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | unavailable | first |
| code 2 | unavailable | new commits |
| code 3 | unavailable | new commits |
| code 4 | unavailable | new commits |
| security 1 | unavailable | first |
| security 2 | unavailable | new commits |
| security 3 | unavailable | new commits |
| security 4 | unavailable | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 3 nit | unavailable | completed |
| code 2 | 6 nit, 1 warning | unavailable | completed |
| code 3 | 5 nit, 1 warning, 1 blocker | unavailable | completed |
| code 4 | 2 warning, 6 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 1 blocker, 6 major, 4 minor | 1 | unsatisfied |
| plan 2 | 6 major, 3 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |

- Verify runs: 7, of which 7 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 17,599 | 3m 10s |
| code 2 | 16,398 | 3m 19s |
| code 3 | 16,527 | 2m 47s |
| code 4 | 16,237 | 2m 52s |
| security 1 | 13,379 | 3m 00s |
| security 2 | 7,828 | 2m 46s |
| security 3 | 8,650 | 1m 56s |
| security 4 | 9,581 | 2m 14s |
| plan 1 | 17,547 | unavailable |
| plan 2 | 12,637 | unavailable |
| testing 1 | 11,887 | unavailable |
| testing 2 | 8,902 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,374 | measured |
| tokens.cache_write | 2,742,673 | measured |
| tokens.cache_read | 107,646,358 | measured |
| tokens.output | 344,344 | measured |
| calls | 668 | measured |
| agent_time | 4,514 | measured |
| measuring_time | 5 | measured |
| waiting_time | 51,244 | measured |
| prompts | 34 | measured |
| compactions | 2 | measured |
| review_time | 1,324 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-13T19:54:32Z | measured |
| session_end | 2026-12-13T21:13:44Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unattributed | 2 | 175 | 10 |
| planning | 130 | 70535 | 1393 |
| verification | 37 | 24128 | 286 |
| review | 407 | 194525 | 3889 |
| implementation | 70 | 35077 | 606 |
| correction | 22 | 19904 | 196 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

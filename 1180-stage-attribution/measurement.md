# Measurement: 1180-stage-attribution

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 2 blocker, 3 warning, 4 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
| plan 1 | 2 blocker, 12 major, 11 minor | 1 | unsatisfied |
| plan 2 | 1 blocker, 13 major, 11 minor | 4 | unsatisfied |
| plan 3 | 1 blocker, 3 major, 3 minor | unavailable | unsatisfied |
| plan 4 | 2 major, 4 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 36,916 | 7m 47s |
| security 1 | 12,560 | 3m 04s |
| plan 1 | 27,552 | unavailable |
| plan 2 | 16,570 | unavailable |
| plan 3 | 25,982 | unavailable |
| plan 4 | 19,194 | unavailable |
| testing 1 | 17,842 | unavailable |
| testing 2 | 7,056 | unavailable |
| testing 3 | 21,631 | unavailable |
| testing 4 | 20,271 | unavailable |
| testing 5 | 10,157 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 528 | measured |
| tokens.cache_write | 1,367,470 | measured |
| tokens.cache_read | 26,713,199 | measured |
| tokens.output | 224,406 | measured |
| calls | 264 | measured |
| agent_time | 461 | measured |
| measuring_time | 6,650 | measured |
| waiting_time | 1,518 | measured |
| prompts | 8 | measured |
| compactions | 2 | measured |
| review_time | 651 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-14T13:05:02Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| review | 261 | 222593 | 3944 |
| verification | 3 | 1813 | 70 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1159-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 1 blocker, 18 major, 12 minor | 3 | unsatisfied |
| plan 2 | 2 blocker, 16 major, 17 minor | 4 | unsatisfied |
| plan 3 | 3 major, 7 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |

- Verify runs: 0, of which 0 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | 47,732 | unavailable |
| plan 2 | 47,683 | unavailable |
| plan 3 | 34,328 | unavailable |
| testing 1 | 24,629 | unavailable |
| testing 2 | 25,043 | unavailable |
| testing 3 | 18,721 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,022 | measured |
| tokens.cache_write | 1,755,683 | measured |
| tokens.cache_read | 76,264,181 | measured |
| tokens.output | 401,053 | measured |
| calls | 495 | measured |
| agent_time | 6,539 | measured |
| measuring_time | 531 | measured |
| waiting_time | 5,189 | measured |
| prompts | 32 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-14T12:33:26Z | measured |
| session_end | 2026-12-14T15:57:58Z | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 296 | 198505 | 6274 |
| verification | 7 | 4412 | 120 |
| review | 192 | 198136 | 2568 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

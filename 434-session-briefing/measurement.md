# Measurement: 434-session-briefing

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | changed-input | changed input |
| plan 5 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | last run unfinished |
| testing 6 | unavailable | unavailable |
| testing 7 | unavailable | last run unfinished |
| testing 8 | unavailable | unavailable |
| testing 9 | unavailable | last run unfinished |
| testing 10 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 4 warning, 2 nit | 0 | completed |
| code 2 | 2 warning, 3 nit | 3 | completed |
| code 3 | 5 nit | unavailable | completed |
| security 1 | 1 medium, 1 low | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| plan 1 | 2 blocker, 14 major, 9 minor | 1 | unsatisfied |
| plan 2 | 1 blocker, 14 major, 10 minor | 3 | unsatisfied |
| plan 3 | 14 major, 13 minor | unavailable | satisfied |
| plan 4 | 15 major, 15 minor | 8 | satisfied |
| plan 5 | 1 blocker, 13 major, 9 minor | unavailable | unsatisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | unrecorded |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | unrecorded |
| testing 7 | unavailable | unavailable | finished |
| testing 8 | unavailable | unavailable | unrecorded |
| testing 9 | unavailable | unavailable | finished |
| testing 10 | unavailable | unavailable | finished |

- Verify runs: 9, of which 8 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 17,755 | 3m 08s |
| code 2 | 12,080 | 2m 38s |
| code 3 | 10,160 | 2m 11s |
| security 1 | 11,843 | 2m 11s |
| security 2 | 6,732 | 1m 48s |
| security 3 | 9,294 | 2m 46s |
| plan 1 | 36,113 | unavailable |
| plan 2 | 14,784 | unavailable |
| plan 3 | 25,185 | unavailable |
| plan 4 | 34,289 | unavailable |
| plan 5 | 55,061 | unavailable |
| testing 1 | 35,859 | unavailable |
| testing 2 | 35,859 | unavailable |
| testing 3 | 8,509 | unavailable |
| testing 4 | 8,509 | unavailable |
| testing 5 | 9,478 | unavailable |
| testing 6 | 31,086 | unavailable |
| testing 7 | unavailable | unavailable |
| testing 8 | 51,351 | unavailable |
| testing 9 | 55,756 | unavailable |
| testing 10 | 44,392 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,214 | measured |
| tokens.cache_write | 6,131,689 | measured |
| tokens.cache_read | 172,950,186 | measured |
| tokens.output | 1,158,719 | measured |
| calls | 1,068 | measured |
| agent_time | 13,613 | measured |
| agent_effort | 18,420 | partial |
| uncertain_effort | 2,029 | measured |
| measuring_time | 239 | measured |
| waiting_time | 65,770 | measured |
| prompts | 54 | measured |
| compactions | 3 | measured |
| review_time | 882 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-14T12:33:44Z | measured |
| session_end | 2026-12-15T10:53:32Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 58 | 44394 | — | — | 2111 |
| planning | 402 | 308085 | 0 | 308085 | 5465 |
| verification | 63 | 107173 | 0 | 107173 | 992 |
| review | 346 | 492784 | 469727 | 23057 | 4541 |
| correction | 130 | 124848 | 0 | 124848 | 3345 |
| implementation | 69 | 81435 | 0 | 81435 | 1431 |

- Attributed: 96% of output tokens (41% recorded, 56% inferred)
- Unattributed: no-step-event 947, pass-findings-not-recorded 43,447
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 7 | 947 | 28 |
| planning | 846 | 866968 | 13963 |
| implementation | 215 | 290804 | 3894 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1182-review-finding-records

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

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 8 warning, 10 nit | unavailable | completed |
| code 2 | 8 warning, 3 nit | unavailable | completed |
| code 3 | 8 warning, 9 nit | unavailable | completed |
| security 1 | 1 medium | unavailable | completed |
| security 2 | 5 low | unavailable | completed |
| security 3 | 3 low | unavailable | completed |
| plan 1 | 4 blocker, 13 major, 10 minor | 4 | unsatisfied |
| plan 2 | 3 major, 3 minor | unavailable | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | 1 | 0 | 33 | 0 | 1 applied |

- Verify runs: 11, of which 10 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 53s |
| code 2 | unavailable | 2m 36s |
| code 3 | unavailable | 3m 23s |
| security 1 | unavailable | 2m 14s |
| security 2 | unavailable | 2m 32s |
| security 3 | unavailable | 2m 47s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,206 | measured |
| tokens.cache_write | 5,975,716 | measured |
| tokens.cache_read | 83,403,172 | measured |
| tokens.output | 679,584 | measured |
| calls | 591 | measured |
| agent_time | 5,092 | measured |
| agent_effort | 9,018 | partial |
| uncertain_effort | 346 | measured |
| measuring_time | 0 | measured |
| waiting_time | 27,508 | measured |
| prompts | 60 | measured |
| compactions | 4 | measured |
| review_time | 1,045 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:25Z | measured |
| session_end | 2026-12-15T15:39:23Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 5 | 1568 | — | — | 20 |
| planning | 27 | 44698 | 0 | 44698 | 776 |
| review | 323 | 350096 | 0 | 350096 | 3976 |
| correction | 214 | 263170 | 0 | 263170 | 3588 |
| implementation | 22 | 20052 | 0 | 20052 | 379 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-evidence-after-review 1,202, no-step-event 366
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 366 | 3 |
| planning | 178 | 263083 | 4006 |
| implementation | 274 | 293377 | 3335 |
| review | 137 | 122758 | 1395 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

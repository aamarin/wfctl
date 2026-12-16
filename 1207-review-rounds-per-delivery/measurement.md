# Measurement: 1207-review-rounds-per-delivery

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
| security 5 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 6 warning, 9 nit | unavailable | completed |
| code 2 | 4 warning, 3 nit | 0 | completed |
| code 3 | 7 warning, 3 nit | unavailable | completed |
| code 4 | 2 nit, 1 warning | unavailable | completed |
| security 1 | 1 medium | 0 | completed |
| security 2 | 2 medium | 2 | completed |
| security 3 | 1 medium, 2 low | unavailable | completed |
| security 4 | 3 low | 1 | completed |
| security 5 | none | unavailable | completed |
| plan 1 | 4 blocker, 10 major, 7 minor | 3 | unsatisfied |
| plan 2 | 1 blocker, 7 major, 4 minor | 0 | unsatisfied |
| plan 3 | 5 major, 2 minor | 4 | satisfied |
| plan 4 | 3 major, 3 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | 6 | 0 | 40 | 3 | 3 applied |

- Verify runs: 13, of which 12 passed
- Sign-offs: 0
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-16T00:06:57Z | 1 | 1 | review the merge of main and the older-review scan fix | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 8m 22s |
| code 2 | unavailable | 5m 14s |
| code 3 | unavailable | 5m 57s |
| code 4 | unavailable | 7m 00s |
| security 1 | unavailable | 7m 26s |
| security 2 | unavailable | 6m 53s |
| security 3 | unavailable | 7m 27s |
| security 4 | unavailable | 11m 03s |
| security 5 | unavailable | 6m 37s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,884 | measured |
| tokens.cache_write | 9,227,309 | measured |
| tokens.cache_read | 160,803,018 | measured |
| tokens.output | 1,195,572 | measured |
| calls | 906 | measured |
| agent_time | 19,624 | measured |
| agent_effort | 26,687 | partial |
| uncertain_effort | 1,252 | measured |
| measuring_time | 0 | measured |
| waiting_time | 22,324 | measured |
| prompts | 94 | measured |
| compactions | 9 | measured |
| review_time | 3,959 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-15T11:05:19Z | measured |
| session_end | 2026-12-15T18:37:56Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 20 | 6651 | — | — | 91 |
| planning | 94 | 121351 | 0 | 121351 | 1520 |
| review | 395 | 531260 | 0 | 531260 | 7625 |
| correction | 275 | 329507 | 0 | 329507 | 10418 |
| implementation | 122 | 206803 | 0 | 206803 | 6610 |

- Attributed: 99% of output tokens (0% recorded, 99% inferred)
- Unattributed: no-activity-evidence 5,825, no-evidence-after-review 303, no-step-event 523
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 523 | 5 |
| planning | 275 | 405558 | 4225 |
| implementation | 329 | 428902 | 12338 |
| review | 300 | 360589 | 9696 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

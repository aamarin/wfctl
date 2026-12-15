# Measurement: 1207-review-rounds-per-delivery

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 4 blocker, 10 major, 7 minor | 3 | unsatisfied |
| plan 2 | 1 blocker, 7 major, 4 minor | 0 | unsatisfied |
| plan 3 | 5 major, 2 minor | unavailable | satisfied |

- Verify runs: 0, of which 0 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 522 | measured |
| tokens.cache_write | 2,781,032 | measured |
| tokens.cache_read | 43,602,462 | measured |
| tokens.output | 370,756 | measured |
| calls | 244 | measured |
| agent_time | 2,659 | measured |
| agent_effort | 4,027 | partial |
| uncertain_effort | 11 | measured |
| measuring_time | 0 | measured |
| waiting_time | 4,636 | measured |
| prompts | 29 | measured |
| compactions | 2 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T11:05:19Z | measured |
| session_end | 2026-12-15T13:42:33Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 523 | — | — | 5 |
| planning | 84 | 108729 | 0 | 108729 | 1417 |
| review | 71 | 151907 | 0 | 151907 | 1278 |
| correction | 87 | 109597 | 0 | 109597 | 1218 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 523
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 523 | 5 |
| planning | 242 | 370233 | 3913 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

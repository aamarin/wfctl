# Measurement: 1207-review-rounds-per-delivery

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 4 blocker, 10 major, 7 minor | 3 | unsatisfied |
| plan 2 | 1 blocker, 7 major, 4 minor | 0 | unsatisfied |
| plan 3 | 5 major, 2 minor | 4 | satisfied |
| plan 4 | 3 major, 3 minor | unavailable | satisfied |

- Verify runs: 3, of which 2 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 898 | measured |
| tokens.cache_write | 4,536,041 | measured |
| tokens.cache_read | 80,651,098 | measured |
| tokens.output | 649,641 | measured |
| calls | 421 | measured |
| agent_time | 9,650 | measured |
| agent_effort | 11,364 | partial |
| uncertain_effort | 11 | measured |
| measuring_time | 0 | measured |
| waiting_time | 6,277 | measured |
| prompts | 38 | measured |
| compactions | 5 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T11:05:19Z | measured |
| session_end | 2026-12-15T16:53:01Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 6 | 2821 | — | — | 42 |
| planning | 94 | 121351 | 0 | 121351 | 1520 |
| review | 100 | 189420 | 0 | 189420 | 1610 |
| correction | 110 | 132300 | 0 | 132300 | 1427 |
| implementation | 111 | 203749 | 0 | 203749 | 6573 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-activity-evidence 2,298, no-step-event 523
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 523 | 5 |
| planning | 275 | 405558 | 4225 |
| implementation | 140 | 241262 | 6905 |
| review | 4 | 2298 | 37 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

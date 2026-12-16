# Measurement: 1212-isolate-shared-state

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 1 blocker, 18 major, 16 minor | unavailable | unsatisfied |
| plan 2 | 4 major, 5 minor | unavailable | satisfied |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 712 | measured |
| tokens.cache_write | 3,899,433 | measured |
| tokens.cache_read | 73,456,963 | measured |
| tokens.output | 539,974 | measured |
| calls | 337 | measured |
| agent_time | 8,792 | measured |
| agent_effort | 9,820 | partial |
| uncertain_effort | 4 | measured |
| measuring_time | 0 | measured |
| waiting_time | 8,214 | measured |
| prompts | 23 | measured |
| compactions | 7 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T11:06:09Z | measured |
| session_end | 2026-12-15T16:43:24Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 509 | — | — | 5 |
| planning | 112 | 175981 | 0 | 175981 | 2616 |
| review | 62 | 116902 | 0 | 116902 | 998 |
| correction | 29 | 46819 | 0 | 46819 | 807 |
| implementation | 132 | 199763 | 0 | 199763 | 5225 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 509
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 509 | 5 |
| planning | 203 | 339702 | 4421 |
| implementation | 132 | 199763 | 5225 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

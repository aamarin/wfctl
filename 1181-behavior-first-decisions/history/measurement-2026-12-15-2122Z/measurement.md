# Measurement: 1181-behavior-first-decisions

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | asked | changed input |
| plan 5 | asked | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 3 blocker, 13 major, 4 minor | unavailable | unsatisfied |
| plan 2 | 15 major, 6 minor | 7 | satisfied |
| plan 3 | 8 major, 5 minor | 7 | satisfied |
| plan 4 | 1 blocker, 6 major, 4 minor | unavailable | unsatisfied |
| plan 5 | 6 major, 5 minor | unavailable | satisfied |

- Verify runs: 1, of which 0 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 886 | measured |
| tokens.cache_write | 4,098,578 | measured |
| tokens.cache_read | 67,737,905 | measured |
| tokens.output | 536,090 | measured |
| calls | 420 | measured |
| agent_time | 3,336 | measured |
| agent_effort | 5,353 | partial |
| uncertain_effort | 1,476 | measured |
| measuring_time | 0 | measured |
| waiting_time | 17,452 | measured |
| prompts | 58 | measured |
| compactions | 3 | measured |
| review_time | 0 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-15T14:57:03Z | measured |
| session_end | 2026-12-15T18:15:08Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 485 | — | — | 5 |
| planning | 115 | 121107 | 0 | 121107 | 1505 |
| review | 154 | 238683 | 0 | 238683 | 1946 |
| correction | 115 | 157781 | 0 | 157781 | 1481 |
| implementation | 34 | 18034 | 0 | 18034 | 207 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 485
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 485 | 5 |
| planning | 384 | 517571 | 4932 |
| implementation | 34 | 18034 | 207 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1104-autocontinue-waits

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 1 blocker, 10 major, 10 minor | 0 | unsatisfied |
| plan 2 | 2 major | 1 | satisfied |
| plan 3 | none | unavailable | satisfied |

- Verify runs: 3, of which 2 passed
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
| tokens.input | 426 | measured |
| tokens.cache_write | 2,081,296 | measured |
| tokens.cache_read | 39,617,007 | measured |
| tokens.output | 255,814 | measured |
| calls | 196 | measured |
| agent_time | 2,529 | measured |
| agent_effort | 3,265 | partial |
| uncertain_effort | 150 | measured |
| measuring_time | 0 | measured |
| waiting_time | 5,678 | measured |
| prompts | 13 | measured |
| compactions | 3 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T12:55:12Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 575 | — | — | 5 |
| planning | 94 | 107049 | 0 | 107049 | 1093 |
| review | 46 | 68965 | 0 | 68965 | 603 |
| correction | 10 | 14311 | 0 | 14311 | 118 |
| implementation | 44 | 64914 | 0 | 64914 | 1353 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 575
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 575 | 5 |
| planning | 150 | 190325 | 1814 |
| implementation | 44 | 64914 | 1353 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

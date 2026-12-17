# Measurement: 1212-isolate-shared-state

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | changed-input | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 2 blocker, 5 nit | unavailable | completed |
| code 2 | 2 warning, 1 nit | 1 | completed |
| code 3 | 4 warning | unavailable | completed |
| code 4 | 2 nit | unavailable | completed |
| security 1 | 2 medium, 3 low | unavailable | completed |
| security 2 | 4 low | 2 | completed |
| security 3 | 2 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 1 blocker, 18 major, 16 minor | unavailable | unsatisfied |
| plan 2 | 4 major, 5 minor | unavailable | satisfied |

- Verify runs: 19, of which 16 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 10m 51s |
| code 2 | unavailable | 10m 11s |
| code 3 | unavailable | 6m 05s |
| code 4 | unavailable | 3m 30s |
| security 1 | 22,810 | 6m 59s |
| security 2 | unavailable | 9m 46s |
| security 3 | unavailable | 4m 50s |
| security 4 | unavailable | 6m 13s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,198 | measured |
| tokens.cache_write | 10,619,617 | measured |
| tokens.cache_read | 185,862,848 | measured |
| tokens.output | 1,288,950 | measured |
| calls | 1,064 | measured |
| agent_time | 39,699 | measured |
| agent_effort | 45,719 | partial |
| uncertain_effort | 910 | measured |
| measuring_time | 0 | measured |
| waiting_time | 131,694 | measured |
| prompts | 118 | measured |
| compactions | 10 | measured |
| review_time | 3,505 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-15T11:06:09Z | measured |
| session_end | 2026-12-17T14:05:18Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 32 | 14906 | — | — | 2181 |
| planning | 112 | 175981 | 0 | 175981 | 2616 |
| review | 349 | 432925 | 22810 | 410115 | 6084 |
| correction | 331 | 359081 | 0 | 359081 | 23996 |
| implementation | 240 | 306057 | 0 | 306057 | 10314 |

- Attributed: 99% of output tokens (2% recorded, 97% inferred)
- Unattributed: no-evidence-after-review 14,397, no-step-event 509
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 509 | 5 |
| planning | 203 | 339702 | 4421 |
| implementation | 859 | 948739 | 40765 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

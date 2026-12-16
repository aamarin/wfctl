# Measurement: 1219-ports-and-adapters

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | changed-input | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 2 nit | 0 | completed |
| code 2 | 1 warning | unavailable | completed |
| security 1 | none | unavailable | completed |
| security 2 | none | unavailable | completed |
| plan 1 | 2 blocker, 3 major, 7 minor | 0 | unsatisfied |
| plan 2 | 4 minor | unavailable | satisfied |
| plan 3 | none | unavailable | satisfied |

- Verify runs: 4, of which 4 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 1m 39s |
| code 2 | unavailable | 1m 09s |
| security 1 | unavailable | 0m 53s |
| security 2 | unavailable | 1m 03s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 616 | measured |
| tokens.cache_write | 2,830,167 | measured |
| tokens.cache_read | 38,456,735 | measured |
| tokens.output | 288,706 | measured |
| calls | 292 | measured |
| agent_time | 2,400 | measured |
| agent_effort | 3,598 | partial |
| uncertain_effort | 35 | measured |
| measuring_time | 0 | measured |
| waiting_time | 31,333 | measured |
| prompts | 33 | measured |
| compactions | 1 | measured |
| review_time | 284 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-15T11:22:42Z | measured |
| session_end | 2026-12-15T16:01:03Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 15 | 5433 | — | — | 54 |
| planning | 103 | 113058 | 0 | 113058 | 1551 |
| review | 121 | 132796 | 0 | 132796 | 1146 |
| correction | 37 | 31012 | 0 | 31012 | 642 |
| implementation | 16 | 6407 | 0 | 6407 | 67 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-evidence-after-review 5,079, no-step-event 354
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 354 | 3 |
| planning | 188 | 218593 | 2805 |
| implementation | 93 | 65760 | 614 |
| complete | 9 | 3999 | 38 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

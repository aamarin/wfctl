# Measurement: 1181-behavior-first-decisions

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | asked | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | asked | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | asked | changed input |
| plan 5 | asked | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 5 nit | 0 | completed |
| code 2 | 1 nit | unavailable | completed |
| code 3 | 2 warning, 2 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| plan 1 | 3 blocker, 13 major, 4 minor | unavailable | unsatisfied |
| plan 2 | 15 major, 6 minor | 7 | satisfied |
| plan 3 | 8 major, 5 minor | 7 | satisfied |
| plan 4 | 1 blocker, 6 major, 4 minor | unavailable | unsatisfied |
| plan 5 | 6 major, 5 minor | unavailable | satisfied |

- Verify runs: 15, of which 12 passed
- Sign-offs: 1
- PR: 1,257

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 15s |
| code 2 | unavailable | 2m 56s |
| code 3 | unavailable | 5m 07s |
| security 1 | unavailable | 3m 19s |
| security 2 | unavailable | 2m 53s |
| security 3 | unavailable | 4m 07s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,872 | measured |
| tokens.cache_write | 7,702,326 | measured |
| tokens.cache_read | 156,865,767 | measured |
| tokens.output | 1,016,521 | measured |
| calls | 906 | measured |
| agent_time | 22,617 | measured |
| agent_effort | 25,827 | partial |
| uncertain_effort | 1,476 | measured |
| measuring_time | 0 | measured |
| waiting_time | 62,893 | measured |
| prompts | 112 | measured |
| compactions | 7 | measured |
| review_time | 1,297 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-15T14:57:03Z | measured |
| session_end | 2026-12-16T14:08:14Z | measured |
| pr_opened | 1,257 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 31 | 25552 | — | — | 2429 |
| planning | 115 | 121107 | 0 | 121107 | 1505 |
| review | 231 | 299068 | 0 | 299068 | 3900 |
| correction | 245 | 276242 | 0 | 276242 | 8015 |
| implementation | 284 | 294552 | 0 | 294552 | 9528 |

- Attributed: 97% of output tokens (0% recorded, 97% inferred)
- Unattributed: conflicting-evidence 25,067, no-step-event 485
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 485 | 5 |
| planning | 384 | 517571 | 4932 |
| implementation | 520 | 498465 | 20440 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

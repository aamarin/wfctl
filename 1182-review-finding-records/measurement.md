# Measurement: 1182-review-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | asked | after a sign-off |
| code 5 | correction | new commits |
| code 6 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | asked | after a sign-off |
| security 5 | correction | new commits |
| security 6 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 8 warning, 10 nit | unavailable | completed |
| code 2 | 8 warning, 3 nit | unavailable | completed |
| code 3 | 8 warning, 9 nit | unavailable | completed |
| code 4 | 13 warning, 6 nit | unavailable | completed |
| code 5 | 1 warning, 7 nit | unavailable | completed |
| code 6 | 3 nit | unavailable | completed |
| security 1 | 1 medium | unavailable | completed |
| security 2 | 5 low | unavailable | completed |
| security 3 | 3 low | unavailable | completed |
| security 4 | 2 low | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| security 6 | 3 low | unavailable | completed |
| plan 1 | 4 blocker, 13 major, 10 minor | 4 | unsatisfied |
| plan 2 | 3 major, 3 minor | unavailable | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | 1 | 0 | 33 | 0 | 1 applied |

- Verify runs: 18, of which 17 passed
- Sign-offs: 1
- PR: 1,225

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 53s |
| code 2 | unavailable | 2m 36s |
| code 3 | unavailable | 3m 23s |
| code 4 | unavailable | 3m 47s |
| code 5 | unavailable | 3m 52s |
| code 6 | unavailable | 3m 34s |
| security 1 | unavailable | 2m 14s |
| security 2 | unavailable | 2m 32s |
| security 3 | unavailable | 2m 47s |
| security 4 | unavailable | 4m 19s |
| security 5 | unavailable | 2m 47s |
| security 6 | unavailable | 2m 59s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,400 | measured |
| tokens.cache_write | 11,087,256 | measured |
| tokens.cache_read | 164,948,023 | measured |
| tokens.output | 1,235,301 | measured |
| calls | 1,174 | measured |
| agent_time | 12,521 | measured |
| agent_effort | 19,664 | partial |
| uncertain_effort | 564 | measured |
| measuring_time | 0 | measured |
| waiting_time | 37,901 | measured |
| prompts | 103 | measured |
| compactions | 5 | measured |
| review_time | 2,323 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-15T03:48:25Z | measured |
| session_end | 2026-12-15T21:05:00Z | measured |
| pr_opened | 1,225 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 190 | 161862 | — | — | 2369 |
| planning | 27 | 44698 | 0 | 44698 | 776 |
| review | 626 | 628927 | 0 | 628927 | 7686 |
| correction | 309 | 379762 | 0 | 379762 | 7901 |
| implementation | 22 | 20052 | 0 | 20052 | 379 |

- Attributed: 87% of output tokens (0% recorded, 87% inferred)
- Unattributed: no-evidence-after-review 161,496, no-step-event 366
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 366 | 3 |
| planning | 178 | 263083 | 4006 |
| implementation | 429 | 438589 | 6036 |
| review | 441 | 406629 | 6814 |
| complete | 124 | 126634 | 2252 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

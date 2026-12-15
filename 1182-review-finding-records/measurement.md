# Measurement: 1182-review-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | asked | after a sign-off |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | asked | after a sign-off |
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
| security 1 | 1 medium | unavailable | completed |
| security 2 | 5 low | unavailable | completed |
| security 3 | 3 low | unavailable | completed |
| security 4 | 2 low | unavailable | completed |
| plan 1 | 4 blocker, 13 major, 10 minor | 4 | unsatisfied |
| plan 2 | 3 major, 3 minor | unavailable | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | 1 | 0 | 33 | 0 | 1 applied |

- Verify runs: 14, of which 13 passed
- Sign-offs: 1
- PR: 1,225

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 53s |
| code 2 | unavailable | 2m 36s |
| code 3 | unavailable | 3m 23s |
| code 4 | unavailable | 3m 47s |
| security 1 | unavailable | 2m 14s |
| security 2 | unavailable | 2m 32s |
| security 3 | unavailable | 2m 47s |
| security 4 | unavailable | 4m 19s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,842 | measured |
| tokens.cache_write | 8,444,226 | measured |
| tokens.cache_read | 125,421,745 | measured |
| tokens.output | 957,278 | measured |
| calls | 899 | measured |
| agent_time | 8,226 | measured |
| agent_effort | 13,799 | partial |
| uncertain_effort | 423 | measured |
| measuring_time | 0 | measured |
| waiting_time | 35,016 | measured |
| prompts | 76 | measured |
| compactions | 5 | measured |
| review_time | 1,531 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-15T03:48:25Z | measured |
| session_end | 2026-12-15T18:32:48Z | measured |
| pr_opened | 1,225 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 153 | 125908 | — | — | 1934 |
| planning | 27 | 44698 | 0 | 44698 | 776 |
| review | 463 | 465805 | 0 | 465805 | 5588 |
| correction | 234 | 300815 | 0 | 300815 | 4694 |
| implementation | 22 | 20052 | 0 | 20052 | 379 |

- Attributed: 87% of output tokens (0% recorded, 87% inferred)
- Unattributed: no-evidence-after-review 125,542, no-step-event 366
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 366 | 3 |
| planning | 178 | 263083 | 4006 |
| implementation | 421 | 433124 | 5974 |
| review | 298 | 260705 | 3388 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

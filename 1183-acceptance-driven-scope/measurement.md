# Measurement: 1183-acceptance-driven-scope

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
| security 4 | changed-input | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |
| plan 6 | unavailable | changed input |
| plan 7 | unavailable | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 3 warning, 1 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | 1 | completed |
| code 3 | 2 nit | unavailable | completed |
| code 4 | 1 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | 1 low | 0 | completed |
| security 3 | none | 0 | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 5 blocker, 16 major, 3 minor | 8 | unsatisfied |
| plan 2 | 7 major, 3 minor | 8 | satisfied |
| plan 3 | 5 major, 6 minor | 7 | satisfied |
| plan 4 | 1 major, 4 minor | 2 | satisfied |
| plan 5 | 2 major, 2 minor | 2 | satisfied |
| plan 6 | 1 major, 5 minor | unavailable | satisfied |
| plan 7 | 7 major, 7 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 5 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 6 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 7 | 14 | 0 | 54 | 12 | 2 applied |
| testing 1 | 9 | 0 | 51 | 0 | 9 applied |
| testing 2 | 1 | 0 | 60 | 1 | none |

- Verify runs: 23, of which 18 passed
- Sign-offs: 2
- PR: 1,297

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 19,408 | 12m 40s |
| code 2 | 12,058 | 2m 34s |
| code 3 | 8,219 | 1m 49s |
| code 4 | 3,601 | 2m 21s |
| security 1 | 15,938 | 3m 00s |
| security 2 | 8,985 | 2m 03s |
| security 3 | 5,652 | 1m 13s |
| security 4 | 3,417 | 2m 20s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |
| plan 6 | unavailable | unavailable |
| plan 7 | unavailable | unavailable |
| testing 1 | 26,838 | unavailable |
| testing 2 | 20,549 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 5,912 | measured |
| tokens.cache_write | 19,155,832 | measured |
| tokens.cache_read | 455,532,099 | measured |
| tokens.output | 2,624,253 | measured |
| calls | 2,873 | measured |
| agent_time | 37,758 | measured |
| agent_effort | 43,879 | partial |
| uncertain_effort | 177 | measured |
| measuring_time | 147 | measured |
| waiting_time | 159,320 | measured |
| prompts | 314 | measured |
| compactions | 14 | measured |
| review_time | 1,680 | measured |
| restarts | 31 | measured |
| session_start | 2026-12-15T14:56:52Z | measured |
| session_end | 2026-12-18T15:22:46Z | measured |
| pr_opened | 1,297 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 535 | — | — | 5 |
| planning | 250 | 342633 | 0 | 342633 | 5303 |
| review | 372 | 505711 | 124665 | 381046 | 6014 |
| correction | 130 | 125797 | 0 | 125797 | 2841 |
| implementation | 2042 | 1551604 | 0 | 1551604 | 26363 |
| verification | 77 | 97973 | 0 | 97973 | 1960 |

- Attributed: 100% of output tokens (5% recorded, 95% inferred)
- Unattributed: no-step-event 535
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 535 | 5 |
| planning | 536 | 755687 | 10609 |
| implementation | 2197 | 1768390 | 30005 |
| review | 138 | 99641 | 1867 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

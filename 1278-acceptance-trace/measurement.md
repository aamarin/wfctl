# Measurement: 1278-acceptance-trace

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | changed-input | new commits |
| code 5 | correction | after a sign-off |
| code 6 | changed-input | new commits |
| code 7 | changed-input | new commits |
| code 8 | correction | new commits |
| code 9 | changed-input | after a sign-off |
| code 10 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | after a sign-off |
| security 6 | changed-input | new commits |
| security 7 | changed-input | new commits |
| security 8 | correction | new commits |
| security 9 | changed-input | after a sign-off |
| security 10 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | unavailable | unavailable |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 5 nit | unavailable | completed |
| code 2 | 1 warning, 3 nit | unavailable | completed |
| code 3 | 1 nit | unavailable | completed |
| code 4 | 1 nit | unavailable | completed |
| code 5 | 1 warning, 4 nit | unavailable | completed |
| code 6 | 2 nit | unavailable | completed |
| code 7 | none | unavailable | completed |
| code 8 | 1 warning, 5 nit | unavailable | completed |
| code 9 | 3 warning, 3 nit | 3 | completed |
| code 10 | 1 warning | unavailable | completed |
| security 1 | 4 low | unavailable | completed |
| security 2 | 2 low | unavailable | completed |
| security 3 | 1 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| security 6 | none | unavailable | completed |
| security 7 | none | unavailable | completed |
| security 8 | none | unavailable | completed |
| security 9 | none | 0 | completed |
| security 10 | none | unavailable | completed |
| plan 1 | 3 blocker, 7 major, 7 minor | 3 | unsatisfied |
| plan 2 | 1 blocker, 1 major, 9 minor | 2 | unsatisfied |
| plan 3 | 1 major, 10 minor | unavailable | satisfied |
| plan 4 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 17 | 0 | 0 | 8 | 9 applied |
| plan 2 | 11 | 7 | 10 | 9 | 2 applied |
| plan 3 | 11 | 9 | 12 | 11 | none |
| plan 4 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 1 | 12 | 0 | 0 | 5 | 7 applied |
| testing 2 | 7 | 4 | 8 | 6 | 1 applied |
| testing 3 | 8 | 6 | 9 | 8 | none |

- Verify runs: 15, of which 13 passed
- Sign-offs: 2
- PR: 1,311

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-20T00:46:26Z | 1 | 1 | review the three fixes after 81405f2d | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 16,596 | 2m 03s |
| code 2 | 10,655 | 1m 23s |
| code 3 | 9,502 | 2m 13s |
| code 4 | 6,179 | 1m 35s |
| code 5 | 13,216 | 2m 13s |
| code 6 | 10,544 | 1m 43s |
| code 7 | 3,869 | 2m 20s |
| code 8 | 15,053 | 2m 36s |
| code 9 | 14,393 | 1m 48s |
| code 10 | 9,516 | 1m 30s |
| security 1 | 12,502 | 1m 40s |
| security 2 | 9,904 | 1m 24s |
| security 3 | 6,403 | 0m 54s |
| security 4 | 4,758 | 0m 44s |
| security 5 | 8,743 | 1m 22s |
| security 6 | 3,890 | 0m 54s |
| security 7 | 2,637 | 0m 25s |
| security 8 | 5,734 | 0m 52s |
| security 9 | 9,641 | 1m 16s |
| security 10 | 4,222 | 0m 42s |
| plan 1 | 21,816 | unavailable |
| plan 2 | 19,811 | unavailable |
| plan 3 | 12,541 | unavailable |
| plan 4 | 26,908 | unavailable |
| testing 1 | 17,384 | unavailable |
| testing 2 | 17,268 | unavailable |
| testing 3 | 14,084 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 3,030 | partial |
| tokens.cache_write | 7,847,371 | partial |
| tokens.cache_read | 215,405,588 | partial |
| tokens.output | 1,049,287 | partial |
| calls | 1,467 | partial |
| agent_time | 17,656 | partial |
| agent_effort | 20,585 | partial |
| uncertain_effort | 24 | partial |
| measuring_time | 97 | partial |
| waiting_time | 129,040 | partial |
| prompts | 112 | partial |
| compactions | 2 | partial |
| review_time | 1,777 | measured |
| restarts | 13 | measured |
| session_start | 2026-12-18T01:59:10Z | measured |
| session_end | 2026-12-20T02:24:49Z | measured |
| pr_opened | 1,311 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 395 | 238398 | — | — | 3725 |
| planning | 213 | 139579 | 0 | 139579 | 2019 |
| verification | 128 | 140901 | 0 | 140901 | 1360 |
| review | 375 | 345571 | 307769 | 37802 | 3823 |
| correction | 281 | 151355 | 0 | 151355 | 8513 |
| implementation | 75 | 33483 | 0 | 33483 | 418 |

- Attributed: 77% of output tokens (29% recorded, 48% inferred)
- Unattributed: conflicting-evidence 63,525, no-evidence-after-review 171,774, no-step-event 358, pass-findings-not-recorded 2,741
- Usage collection: partial (unreadable-lines)

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 358 | 4 |
| planning | 403 | 296568 | 4199 |
| implementation | 658 | 462982 | 11823 |
| review | 160 | 98618 | 1206 |
| complete | 244 | 190761 | 2626 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

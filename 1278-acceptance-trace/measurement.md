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
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | after a sign-off |
| security 6 | changed-input | new commits |
| security 7 | changed-input | new commits |
| security 8 | correction | new commits |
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
| security 1 | 4 low | unavailable | completed |
| security 2 | 2 low | unavailable | completed |
| security 3 | 1 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| security 6 | none | unavailable | completed |
| security 7 | none | unavailable | completed |
| security 8 | none | unavailable | completed |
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

- Verify runs: 11, of which 9 passed
- Sign-offs: 2
- PR: 1,311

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
| security 1 | 12,502 | 1m 40s |
| security 2 | 9,904 | 1m 24s |
| security 3 | 6,403 | 0m 54s |
| security 4 | 4,758 | 0m 44s |
| security 5 | 8,743 | 1m 22s |
| security 6 | 3,890 | 0m 54s |
| security 7 | 2,637 | 0m 25s |
| security 8 | 5,734 | 0m 52s |
| plan 1 | 21,816 | unavailable |
| plan 2 | 19,811 | unavailable |
| plan 3 | 12,541 | unavailable |
| plan 4 | 26,908 | unavailable |
| testing 1 | 17,384 | unavailable |
| testing 2 | 17,268 | unavailable |
| testing 3 | 14,084 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,260 | measured |
| tokens.cache_write | 5,888,714 | measured |
| tokens.cache_read | 160,328,278 | measured |
| tokens.output | 797,139 | measured |
| calls | 1,094 | measured |
| agent_time | 15,458 | measured |
| agent_effort | 17,783 | partial |
| uncertain_effort | 24 | measured |
| measuring_time | 97 | measured |
| waiting_time | 107,822 | measured |
| prompts | 73 | measured |
| compactions | 2 | measured |
| review_time | 1,461 | measured |
| restarts | 9 | measured |
| session_start | 2026-12-18T01:59:10Z | measured |
| session_end | 2026-12-19T17:08:02Z | measured |
| pr_opened | 1,311 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 167 | 89824 | — | — | 2149 |
| planning | 213 | 139579 | 0 | 139579 | 2019 |
| verification | 100 | 108754 | 0 | 108754 | 1150 |
| review | 320 | 301602 | 269997 | 31605 | 3305 |
| correction | 263 | 141813 | 0 | 141813 | 8395 |
| implementation | 31 | 15567 | 0 | 15567 | 221 |

- Attributed: 89% of output tokens (34% recorded, 55% inferred)
- Unattributed: no-evidence-after-review 86,725, no-step-event 358, pass-findings-not-recorded 2,741
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 358 | 4 |
| planning | 403 | 296568 | 4199 |
| implementation | 400 | 304759 | 10140 |
| review | 147 | 91258 | 1105 |
| complete | 142 | 104196 | 1791 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1121-keep-review-commits

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | changed-input | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | changed-input | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | asked | changed input |
| plan 5 | asked | changed input |
| plan 6 | correction | changed input |
| plan 7 | correction | changed input |
| plan 8 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 6 warning, 4 nit | 2 | completed |
| code 2 | 1 warning, 4 nit | unavailable | completed |
| code 3 | 2 warning, 3 nit | unavailable | completed |
| code 4 | 3 nit | 0 | completed |
| code 5 | 1 warning, 1 nit | unavailable | completed |
| security 1 | 2 medium, 3 low | 0 | completed |
| security 2 | 2 medium, 3 low | unavailable | completed |
| security 3 | none | 0 | completed |
| security 4 | none | 0 | completed |
| security 5 | none | unavailable | completed |
| plan 1 | 2 blocker, 7 major, 5 minor | unavailable | unsatisfied |
| plan 2 | 2 blocker, 3 major, 7 minor | unavailable | unsatisfied |
| plan 3 | 4 major, 11 minor | unavailable | satisfied |
| plan 4 | 2 major, 11 minor | 4 | satisfied |
| plan 5 | 2 major, 17 minor | unavailable | satisfied |
| plan 6 | 1 major, 10 minor | unavailable | satisfied |
| plan 7 | 2 major, 5 minor | unavailable | satisfied |
| plan 8 | 1 major, 9 minor | unavailable | satisfied |

- Verify runs: 13, of which 12 passed
- Sign-offs: 1
- PR: 1,274

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-17T14:30:43Z | 1 | 1 | One targeted round for the PR 1274 comment fixes | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 5m 53s |
| code 2 | unavailable | 9m 56s |
| code 3 | unavailable | 5m 30s |
| code 4 | unavailable | 3m 34s |
| code 5 | unavailable | 3m 47s |
| security 1 | unavailable | 4m 00s |
| security 2 | unavailable | 3m 02s |
| security 3 | unavailable | 3m 01s |
| security 4 | unavailable | 4m 15s |
| security 5 | unavailable | 3m 05s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |
| plan 6 | unavailable | unavailable |
| plan 7 | unavailable | unavailable |
| plan 8 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,148 | measured |
| tokens.cache_write | 10,358,142 | measured |
| tokens.cache_read | 154,890,977 | measured |
| tokens.output | 1,418,571 | measured |
| calls | 1,030 | measured |
| agent_time | 18,903 | measured |
| agent_effort | 26,696 | partial |
| uncertain_effort | 903 | measured |
| measuring_time | 0 | measured |
| waiting_time | 160,203 | measured |
| prompts | 114 | measured |
| compactions | 6 | measured |
| review_time | 2,763 | measured |
| restarts | 8 | measured |
| session_start | 2026-12-15T14:57:07Z | measured |
| session_end | 2026-12-17T17:11:44Z | measured |
| pr_opened | 1,274 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 58 | 49977 | — | — | 3872 |
| planning | 150 | 186040 | 0 | 186040 | 2664 |
| review | 450 | 690572 | 0 | 690572 | 7061 |
| correction | 323 | 392608 | 0 | 392608 | 9564 |
| implementation | 49 | 99374 | 0 | 99374 | 3040 |

- Attributed: 96% of output tokens (0% recorded, 96% inferred)
- Unattributed: no-activity-evidence 4,266, no-evidence-after-review 45,222, no-step-event 489
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 489 | 5 |
| planning | 456 | 799226 | 10494 |
| implementation | 143 | 179148 | 4399 |
| review | 397 | 398859 | 8533 |
| complete | 32 | 40849 | 2770 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

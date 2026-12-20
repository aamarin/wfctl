# Measurement: 1287-workspace-cleanup

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | changed-input | after a sign-off |
| code 6 | changed-input | new commits |
| code 7 | correction | new commits |
| security 1 | first | first |
| security 2 | changed-input | new commits |
| security 3 | changed-input | new commits |
| security 4 | changed-input | new commits |
| security 5 | changed-input | after a sign-off |
| security 6 | correction | new commits |
| security 7 | unavailable | new commits |
| security 8 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | changed-input | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 2 warning, 1 nit | 0 | completed |
| code 2 | 1 nit | 0 | completed |
| code 3 | 1 nit | 0 | completed |
| code 4 | 1 nit | unavailable | completed |
| code 5 | 2 nit | unavailable | completed |
| code 6 | 1 warning, 1 nit | unavailable | completed |
| code 7 | 1 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| security 6 | none | unavailable | completed |
| security 7 | none | unavailable | completed |
| security 8 | 1 low | unavailable | completed |
| plan 1 | 2 blocker, 13 major, 5 minor | 2 | unsatisfied |
| plan 2 | 10 minor | 1 | satisfied |
| plan 3 | 1 major, 10 minor | 0 | satisfied |
| plan 4 | 10 minor | 0 | satisfied |
| plan 5 | 15 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 20 | 0 | 0 | 5 | 15 applied |
| plan 2 | 10 | 4 | 16 | 10 | none |
| plan 3 | 11 | 10 | 16 | 10 | 1 applied |
| plan 4 | 10 | 10 | 17 | 10 | none |
| plan 5 | 15 | 10 | 17 | 15 | none |

- Verify runs: 9, of which 8 passed
- Sign-offs: 5
- PR: 1,317

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-19T18:36:11Z | 1 | 2 | cleanup removal behavior changed after the last review | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 6m 57s |
| code 2 | unavailable | 2m 44s |
| code 3 | unavailable | 1m 43s |
| code 4 | unavailable | 1m 03s |
| code 5 | unavailable | 2m 53s |
| code 6 | unavailable | 4m 59s |
| code 7 | unavailable | 2m 14s |
| security 1 | unavailable | 2m 07s |
| security 2 | unavailable | 1m 04s |
| security 3 | unavailable | 1m 08s |
| security 4 | unavailable | 0m 52s |
| security 5 | unavailable | 1m 17s |
| security 6 | unavailable | 30m 10s |
| security 7 | unavailable | 0m 56s |
| security 8 | unavailable | 1m 17s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,318 | measured |
| tokens.cache_write | 7,194,037 | measured |
| tokens.cache_read | 166,084,864 | measured |
| tokens.output | 938,513 | measured |
| calls | 1,129 | measured |
| agent_time | 57,198 | measured |
| agent_effort | 63,467 | partial |
| uncertain_effort | 11,539 | measured |
| measuring_time | 3 | measured |
| waiting_time | 148,740 | measured |
| prompts | 97 | measured |
| compactions | 2 | measured |
| review_time | 3,684 | measured |
| restarts | 7 | measured |
| session_start | 2026-12-18T02:13:38Z | measured |
| session_end | 2026-12-20T01:53:57Z | measured |
| pr_opened | 1,317 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 283 | 178782 | — | — | 40405 |
| planning | 87 | 86336 | 0 | 86336 | 1201 |
| review | 360 | 307517 | 0 | 307517 | 5947 |
| correction | 108 | 76012 | 0 | 76012 | 6383 |
| implementation | 288 | 288260 | 0 | 288260 | 8364 |
| verification | 3 | 1606 | 0 | 1606 | 622 |

- Attributed: 81% of output tokens (0% recorded, 81% inferred)
- Unattributed: no-evidence-after-review 178,437, no-step-event 345
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 345 | 4 |
| planning | 199 | 224959 | 3228 |
| implementation | 757 | 621105 | 28420 |
| complete | 90 | 69364 | 3542 |
| review | 81 | 22740 | 27728 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

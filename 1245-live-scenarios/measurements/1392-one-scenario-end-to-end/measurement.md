# Measurement: 1392-one-scenario-end-to-end

Unknown ownership: 3 review passes and 10 rounds in the shared spec folder have no evidence tying them to this branch, and the confirmed figures leave them out. Counting them, reviews would be 11 instead of 8, and findings 180 instead of 44. Their token use is unknown.

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | unavailable | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | unavailable | new commits |
| plan 1 (unknown ownership) | unknown | unknown |
| plan 2 (unknown ownership) | unknown | unknown |
| plan 3 (unknown ownership) | unknown | unknown |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 4 blocker, 13 warning, 3 nit | 0 | completed |
| code 2 | 9 warning, 5 nit | 0 | completed |
| code 3 | 9 warning, 2 nit | unavailable | completed |
| code 4 | 3 warning, 4 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | 3 low | 1 | completed |
| security 3 | 4 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 (unknown ownership) | unknown | unknown | unknown |
| plan 2 (unknown ownership) | unknown | unknown | unknown |
| plan 3 (unknown ownership) | unknown | unknown | unknown |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan-review 1 (unknown ownership) | 28 | 0 | 0 | 4 | 24 applied |
| plan-review 2 (unknown ownership) | 25 | 4 | 0 (+24 unknown) | 4 | 21 applied |
| plan-review 3 (unknown ownership) | 16 | 4 | 0 (+45 unknown) | 4 | 12 applied |
| testing-review 1 (unknown ownership) | 17 | 0 | 0 | 2 | 15 applied |
| testing-review 2 (unknown ownership) | 16 | 2 | 0 (+15 unknown) | 2 | 14 applied |
| testing-review 3 (unknown ownership) | 10 | 2 | 0 (+29 unknown) | 2 | 8 applied |
| testing-review 4 (unknown ownership) | 13 | 2 | 0 (+37 unknown) | 0 | 13 applied |
| testing-review 5 (unknown ownership) | 19 | 0 | 0 (+50 unknown) | 0 | 19 applied |
| testing-review 6 (unknown ownership) | 6 | 0 | 0 (+69 unknown) | 0 | 6 applied |
| testing-review 7 (unknown ownership) | 0 | 0 | 0 (+75 unknown) | 0 | none |

- Verify runs: 4, of which 4 passed
- Sign-offs: 1
- PR: 1,395

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 53s |
| code 2 | unavailable | 8m 01s |
| code 3 | unavailable | 4m 39s |
| code 4 | unavailable | 4m 41s |
| security 1 | unavailable | 3m 05s |
| security 2 | unavailable | 3m 20s |
| security 3 | unavailable | 3m 58s |
| security 4 | unavailable | 4m 35s |
| plan 1 (unknown ownership) | unavailable | unavailable |
| plan 2 (unknown ownership) | unavailable | unavailable |
| plan 3 (unknown ownership) | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 986 | measured |
| tokens.cache_write | 5,577,034 | measured |
| tokens.cache_read | 85,982,849 | measured |
| tokens.output | 727,034 | measured |
| calls | 483 | measured |
| agent_time | 17,490 | measured |
| agent_effort | 20,720 | partial |
| uncertain_effort | 190 | measured |
| measuring_time | 0 | measured |
| waiting_time | 5,401 | measured |
| prompts | 23 | measured |
| compactions | 5 | measured |
| review_time | 2,172 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-24T16:27:54Z | measured |
| session_end | 2026-12-24T22:35:13Z | measured |
| pr_opened | 1,395 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 68 | 58168 | — | — | 3765 |
| planning | 140 | 317982 | 0 | 317982 | 9680 |
| review | 226 | 267605 | 0 | 267605 | 4830 |
| correction | 49 | 83279 | 0 | 83279 | 2219 |

- Attributed: 92% of output tokens (0% recorded, 92% inferred)
- Unattributed: conflicting-evidence 57,363, no-evidence-after-review 483, no-step-event 322
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 322 | 4 |
| planning | 356 | 614783 | 15883 |
| implementation | 125 | 111929 | 4607 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

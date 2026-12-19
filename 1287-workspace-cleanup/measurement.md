# Measurement: 1287-workspace-cleanup

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | changed-input | after a sign-off |
| security 1 | first | first |
| security 2 | changed-input | new commits |
| security 3 | changed-input | new commits |
| security 4 | changed-input | new commits |
| security 5 | changed-input | after a sign-off |
| security 6 | correction | new commits |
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
| security 1 | none | unavailable | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| security 6 | none | unavailable | completed |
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

- Verify runs: 6, of which 5 passed
- Sign-offs: 2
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
| security 1 | unavailable | 2m 07s |
| security 2 | unavailable | 1m 04s |
| security 3 | unavailable | 1m 08s |
| security 4 | unavailable | 0m 52s |
| security 5 | unavailable | 1m 17s |
| security 6 | unavailable | 30m 10s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,846 | measured |
| tokens.cache_write | 5,673,007 | measured |
| tokens.cache_read | 130,920,349 | measured |
| tokens.output | 793,879 | measured |
| calls | 898 | measured |
| agent_time | 17,963 | measured |
| agent_effort | 23,760 | partial |
| uncertain_effort | 11,539 | measured |
| measuring_time | 0 | measured |
| waiting_time | 123,576 | measured |
| prompts | 64 | measured |
| compactions | 2 | measured |
| review_time | 3,118 | measured |
| restarts | 5 | measured |
| session_start | 2026-12-18T02:13:38Z | measured |
| session_end | 2026-12-19T19:12:14Z | measured |
| pr_opened | 1,317 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 149 | 105287 | — | — | 7289 |
| planning | 87 | 86336 | 0 | 86336 | 1201 |
| review | 304 | 262466 | 0 | 262466 | 4889 |
| correction | 70 | 51530 | 0 | 51530 | 1584 |
| implementation | 288 | 288260 | 0 | 288260 | 8364 |

- Attributed: 87% of output tokens (0% recorded, 87% inferred)
- Unattributed: no-evidence-after-review 104,942, no-step-event 345
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 345 | 4 |
| planning | 199 | 224959 | 3228 |
| implementation | 697 | 568575 | 20095 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

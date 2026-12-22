# Measurement: 1298-finding-judgment

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | unavailable | changed input |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | last run unfinished |
| plan 6 | changed-input | last run unfinished |
| plan 7 | unavailable | changed input |
| plan 8 | unavailable | unavailable |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | last run unfinished |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |
| testing 7 | unavailable | last run unfinished |
| testing 8 | unavailable | unavailable |
| testing 9 | unavailable | unavailable |
| testing 10 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 1 nit | unavailable | completed |
| code 2 | 4 warning, 4 nit | 3 | completed |
| code 3 | 4 warning, 4 nit | unavailable | signed off by a person |
| security 1 | 4 medium, 4 low | unavailable | completed |
| security 2 | 3 low, 2 medium | 2 | completed |
| security 3 | 3 low | unavailable | signed off by a person |
| plan 1 | 2 blocker, 9 major, 5 minor | 7 | unsatisfied |
| plan 2 | 5 major, 7 minor | 2 | satisfied |
| plan 3 | 3 major, 5 minor | unavailable | satisfied |
| plan 4 | unavailable | unavailable | unrecorded |
| plan 5 | unavailable | unavailable | unrecorded |
| plan 6 | 1 blocker, 14 major, 6 minor | 3 | unsatisfied |
| plan 7 | 7 major, 9 minor | unavailable | satisfied |
| plan 8 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | unrecorded |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | unrecorded |
| testing 7 | unavailable | unavailable | finished |
| testing 8 | unavailable | unavailable | finished |
| testing 9 | unavailable | unavailable | finished |
| testing 10 | unavailable | unavailable | unrecorded |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 16 | 0 | 0 | 5 | 9 applied, 2 rejected |
| plan 2 | 12 | 5 | 11 | 7 | 1 rejected, 4 applied |
| plan 3 | 8 | 4 | 19 | 2 | 1 rejected, 5 applied |
| plan 4 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 5 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 6 | 21 | 1 | 26 | 2 | 1 rejected, 18 applied |
| plan 7 | 16 | 4 | 43 | 8 | 1 rejected, 7 applied |
| plan 8 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 1 | 9 | 0 | 0 | 3 | 5 applied, 1 rejected |
| testing 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 3 | 8 | 3 | 6 | 5 | 3 applied |
| testing 4 | 6 | 3 | 11 | 2 | 4 applied |
| testing 5 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 6 | 4 | 2 | 15 | 2 | 2 applied |
| testing 7 | 2 | 0 | 19 | 0 | 2 applied |
| testing 8 | 8 | 0 | 21 | 1 | 7 applied |
| testing 9 | 10 | 1 | 28 | 4 | 6 applied |
| testing 10 | unavailable | unavailable | unavailable | unavailable | not-recorded |

- Verify runs: 11, of which 11 passed
- Sign-offs: 4
- PR: 1,375

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 26,443 | 8m 20s |
| code 2 | 47,690 | 8m 58s |
| code 3 | 95,127 | unavailable |
| security 1 | 61,777 | 10m 39s |
| security 2 | 47,932 | 7m 50s |
| security 3 | 35,382 | unavailable |
| plan 1 | 21,932 | unavailable |
| plan 2 | 25,098 | unavailable |
| plan 3 | 30,616 | unavailable |
| plan 4 | 13,119 | unavailable |
| plan 5 | 6,994 | unavailable |
| plan 6 | 59,941 | unavailable |
| plan 7 | 48,286 | unavailable |
| plan 8 | 23,548 | unavailable |
| testing 1 | 21,691 | unavailable |
| testing 2 | 15,340 | unavailable |
| testing 3 | counted in testing 2 | unavailable |
| testing 4 | 17,404 | unavailable |
| testing 5 | 27,266 | unavailable |
| testing 6 | counted in testing 5 | unavailable |
| testing 7 | 35,445 | unavailable |
| testing 8 | 35,256 | unavailable |
| testing 9 | 33,781 | unavailable |
| testing 10 | 30,051 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 8,808 | measured |
| tokens.cache_write | 13,114,898 | measured |
| tokens.cache_read | 667,540,965 | measured |
| tokens.output | 2,515,569 | measured |
| calls | 4,338 | measured |
| agent_time | 36,796 | measured |
| agent_effort | 54,187 | partial |
| uncertain_effort | 1,785 | measured |
| measuring_time | 31 | measured |
| waiting_time | 138,243 | measured |
| prompts | 180 | measured |
| compactions | 2 | measured |
| review_time | 2,147 | partial |
| restarts | 22 | measured |
| session_start | 2026-12-20T15:48:56Z | measured |
| session_end | 2026-12-22T19:19:01Z | measured |
| pr_opened | 1,375 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 586 | 284100 | — | — | 8448 |
| planning | 439 | 224978 | 0 | 224978 | 3376 |
| verification | 323 | 203274 | 0 | 203274 | 7031 |
| correction | 771 | 403970 | 0 | 403970 | 7657 |
| review | 1122 | 806400 | 760119 | 46281 | 13474 |
| implementation | 1097 | 592847 | 0 | 592847 | 12069 |

- Attributed: 89% of output tokens (30% recorded, 58% inferred)
- Unattributed: no-evidence-after-review 131,360, no-step-event 171, pass-findings-not-recorded 125,479, run-never-completed 27,090
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 171 | 7 |
| planning | 1489 | 1027534 | 16789 |
| implementation | 2750 | 1437504 | 33714 |
| complete | 76 | 42216 | 833 |
| pre-open | 21 | 8144 | 712 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

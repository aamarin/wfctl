# Measurement: 1038-delivery-measurements

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | last run unfinished |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | changed-input | last run unfinished |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | unavailable | changed input |
| plan 4 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 5 nit | unavailable | replaced by a later run |
| code 2 | 4 warning, 1 nit | unavailable | completed |
| code 3 | 3 nit | unavailable | completed |
| code 4 | 3 nit | unavailable | signed off by a person |
| security 1 | none | unavailable | replaced by a later run |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | signed off by a person |
| plan 1 | 13 major, 10 minor | 3 | satisfied |
| plan 2 | 5 major, 13 minor | 4 | satisfied |
| plan 3 | 1 blocker, 3 major, 13 minor | unavailable | unsatisfied |
| plan 4 | 12 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 23 | 0 | 0 | 10 | 13 applied |
| plan 2 | 18 | 10 | 13 | 13 | 5 applied |
| plan 3 | 17 | 11 | 20 | 10 | 7 applied |
| plan 4 | 12 | 10 | 27 | 12 | none |
| testing 1 | 7 | 0 | 0 | 7 | none |
| testing 2 | 14 | 2 | 5 | 5 | 9 applied |
| testing 3 | 10 | 5 | 14 | 6 | 4 applied |
| testing 4 | 10 | 5 | 19 | 5 | 5 applied |
| testing 5 | 6 | 5 | 24 | 6 | none |

- Verify runs: 15, of which 14 passed
- Sign-offs: 2
- PR: 1,350

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T15:53:17Z | 1 | 1 | test plan edits after round 003 need an independent check | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 38,837 | unavailable |
| code 2 | 40,088 | 9m 51s |
| code 3 | 22,103 | 3m 33s |
| code 4 | 9,775 | unavailable |
| security 1 | 12,072 | unavailable |
| security 2 | 10,981 | 3m 15s |
| security 3 | 7,878 | 2m 27s |
| security 4 | 5,447 | unavailable |
| plan 1 | 34,254 | unavailable |
| plan 2 | 29,224 | unavailable |
| plan 3 | 28,493 | unavailable |
| plan 4 | 26,496 | unavailable |
| testing 1 | 18,281 | unavailable |
| testing 2 | 27,493 | unavailable |
| testing 3 | 20,000 | unavailable |
| testing 4 | 20,442 | unavailable |
| testing 5 | 19,406 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 3,692 | measured |
| tokens.cache_write | 6,132,464 | measured |
| tokens.cache_read | 253,051,612 | measured |
| tokens.output | 1,109,579 | measured |
| calls | 1,812 | measured |
| agent_time | 16,011 | measured |
| agent_effort | 24,249 | partial |
| uncertain_effort | 424 | measured |
| measuring_time | 15 | measured |
| waiting_time | 91,826 | measured |
| prompts | 82 | measured |
| compactions | 1 | measured |
| review_time | 1,146 | partial |
| restarts | 7 | measured |
| session_start | 2026-12-20T15:49:09Z | measured |
| session_end | 2026-12-21T19:10:30Z | measured |
| pr_opened | 1,350 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 243 | 122214 | — | — | 2884 |
| planning | 279 | 170903 | 0 | 170903 | 2203 |
| review | 647 | 428923 | 371270 | 57653 | 5060 |
| verification | 102 | 64844 | 0 | 64844 | 1375 |
| implementation | 412 | 240368 | 0 | 240368 | 9798 |
| correction | 129 | 82327 | 0 | 82327 | 2053 |

- Attributed: 89% of output tokens (33% recorded, 56% inferred)
- Unattributed: no-evidence-after-review 22,014, no-step-event 140, pass-findings-not-recorded 29,638, run-never-completed 70,422
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 140 | 6 |
| planning | 603 | 458855 | 7027 |
| implementation | 856 | 478389 | 13802 |
| review | 351 | 172195 | 2538 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

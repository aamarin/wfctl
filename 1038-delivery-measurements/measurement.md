# Measurement: 1038-delivery-measurements

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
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

- Verify runs: 10, of which 9 passed
- Sign-offs: 1
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T15:53:17Z | 1 | 1 | test plan edits after round 003 need an independent check | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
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
| tokens.input | 2,278 | measured |
| tokens.cache_write | 3,939,297 | measured |
| tokens.cache_read | 168,589,094 | measured |
| tokens.output | 776,429 | measured |
| calls | 1,109 | measured |
| agent_time | 12,805 | measured |
| agent_effort | 18,555 | partial |
| uncertain_effort | 7 | measured |
| measuring_time | 2 | measured |
| waiting_time | 81,217 | measured |
| prompts | 50 | measured |
| compactions | 1 | measured |
| review_time | 0 | measured |
| restarts | 5 | measured |
| session_start | 2026-12-20T15:49:09Z | measured |
| session_end | 2026-12-21T17:04:50Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 38 | 29778 | — | — | 1208 |
| planning | 279 | 170903 | 0 | 170903 | 2203 |
| review | 220 | 224089 | 224089 | 0 | 2083 |
| verification | 75 | 46314 | 0 | 46314 | 1144 |
| implementation | 393 | 235920 | 0 | 235920 | 9703 |
| correction | 104 | 69425 | 0 | 69425 | 1665 |

- Attributed: 96% of output tokens (29% recorded, 67% inferred)
- Unattributed: no-step-event 140, pass-findings-not-recorded 29,638
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 140 | 6 |
| planning | 603 | 458855 | 7027 |
| implementation | 504 | 317434 | 10973 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

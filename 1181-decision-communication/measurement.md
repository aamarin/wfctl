# Measurement: 1181-decision-communication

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
| plan 4 | asked | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | last run unfinished |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 1 warning, 2 nit | 0 | completed |
| code 2 | 3 warning, 1 nit | 0 | completed |
| code 3 | 1 warning, 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| plan 1 | 4 blocker, 5 major, 3 minor | 2 | unsatisfied |
| plan 2 | 8 major, 13 minor | 1 | satisfied |
| plan 3 | 3 major, 20 minor | unavailable | satisfied |
| plan 4 | 1 major, 3 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | unrecorded |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | unrecorded |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 12 | 0 | 0 | 3 | 9 applied |
| plan 2 | 21 | 3 | 9 | 13 | 8 applied |
| plan 3 | 23 | 13 | 17 | 0 | 23 applied |
| plan 4 | 4 | 0 | 40 | 3 | 1 deferred |
| testing 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 2 | 5 | 0 | 0 | 1 | 4 applied |
| testing 3 | 13 | 1 | 4 | 13 | none |
| testing 4 | 12 | 7 | 10 | 0 | 12 applied |
| testing 5 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 6 | 2 | 0 | 22 | 2 | none |

- Verify runs: 5, of which 5 passed
- Sign-offs: 2
- PR: 1,343

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T06:51:29Z | 1 | 1 | Independently verify that the corrected skill inventory and detection rules reliably identify skills requiring the shared communication standard. | prompt |
| 2026-12-21T13:16:02Z | 1 | 1 | Verify the corrected skill classifications and wrapped-line detection. Assess whether the recurring classification gaps indicate a systemic weakness in the detection approach. Avoid further iterations for immaterial refinements. | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 13,508 | 3m 10s |
| code 2 | 9,741 | 3m 02s |
| code 3 | 10,280 | 2m 16s |
| security 1 | 5,790 | 1m 43s |
| security 2 | 3,219 | 1m 30s |
| security 3 | 2,810 | 1m 01s |
| plan 1 | 18,307 | unavailable |
| plan 2 | 36,457 | unavailable |
| plan 3 | 58,705 | unavailable |
| plan 4 | 24,657 | unavailable |
| testing 1 | 25,067 | unavailable |
| testing 2 | 8,672 | unavailable |
| testing 3 | 23,751 | unavailable |
| testing 4 | 21,501 | unavailable |
| testing 5 | 22,848 | unavailable |
| testing 6 | 22,848 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 3,128 | measured |
| tokens.cache_write | 4,904,998 | measured |
| tokens.cache_read | 229,961,162 | measured |
| tokens.output | 1,048,163 | measured |
| calls | 1,527 | measured |
| agent_time | 16,450 | measured |
| agent_effort | 20,037 | partial |
| uncertain_effort | 103 | measured |
| measuring_time | 0 | measured |
| waiting_time | 64,756 | measured |
| prompts | 90 | measured |
| compactions | 1 | measured |
| review_time | 762 | measured |
| restarts | 10 | measured |
| session_start | 2026-12-20T15:49:06Z | measured |
| session_end | 2026-12-21T13:54:50Z | measured |
| pr_opened | 1,343 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 122 | 59765 | — | — | 2536 |
| planning | 384 | 229794 | 0 | 229794 | 4886 |
| review | 293 | 294782 | 285313 | 9469 | 3456 |
| verification | 53 | 58681 | 0 | 58681 | 780 |
| correction | 448 | 242564 | 0 | 242564 | 4529 |
| implementation | 227 | 162577 | 0 | 162577 | 3114 |

- Attributed: 94% of output tokens (27% recorded, 67% inferred)
- Unattributed: no-activity-evidence 205, no-evidence-after-review 51,357, no-step-event 183, pass-findings-not-recorded 8,020
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 183 | 8 |
| planning | 928 | 655764 | 10576 |
| implementation | 290 | 240477 | 3784 |
| review | 230 | 121745 | 3243 |
| pre-open | 77 | 29994 | 1690 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

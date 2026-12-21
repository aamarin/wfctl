# Measurement: 1181-decision-communication

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | after a sign-off |
| code 5 | correction | new commits |
| code 6 | correction | new commits |
| code 7 | unavailable | new commits |
| code 8 | unavailable | new commits |
| code 9 | correction | new commits |
| code 10 | changed-input | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | after a sign-off |
| security 5 | changed-input | new commits |
| security 6 | changed-input | new commits |
| security 7 | unavailable | new commits |
| security 8 | unavailable | new commits |
| security 9 | correction | new commits |
| security 10 | changed-input | new commits |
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
| code 4 | 2 warning, 2 nit | 0 | completed |
| code 5 | 1 nit | 0 | completed |
| code 6 | none | unavailable | completed |
| code 7 | 1 nit | unavailable | completed |
| code 8 | none | unavailable | completed |
| code 9 | 2 nit | unavailable | completed |
| code 10 | 2 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | none | unavailable | completed |
| security 6 | none | unavailable | completed |
| security 7 | 1 low | unavailable | completed |
| security 8 | none | unavailable | completed |
| security 9 | none | unavailable | completed |
| security 10 | none | unavailable | completed |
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

- Verify runs: 16, of which 16 passed
- Sign-offs: 2
- PR: 1,343

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T06:51:29Z | 1 | 1 | Independently verify that the corrected skill inventory and detection rules reliably identify skills requiring the shared communication standard. | prompt |
| 2026-12-21T13:16:02Z | 1 | 1 | Verify the corrected skill classifications and wrapped-line detection. Assess whether the recurring classification gaps indicate a systemic weakness in the detection approach. Avoid further iterations for immaterial refinements. | prompt |
| 2026-12-21T17:02:50Z | 1 | 1 | fix ambiguous guide pointer in analyze | prompt |
| 2026-12-21T18:57:21Z | 1 | 1 | review the four CodeRabbit fixes on PR #1343 | terminal |
| 2026-12-21T22:08:39Z | 1 | 1 | review the six guide links and corrected claims | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 13,508 | 3m 10s |
| code 2 | 9,741 | 3m 02s |
| code 3 | 10,280 | 2m 16s |
| code 4 | 12,318 | 3m 01s |
| code 5 | 5,535 | 1m 29s |
| code 6 | 3,326 | 1m 01s |
| code 7 | 4,225 | 1m 34s |
| code 8 | 3,270 | 1m 14s |
| code 9 | 13,056 | 3m 34s |
| code 10 | 4,990 | 2m 00s |
| security 1 | 5,790 | 1m 43s |
| security 2 | 3,219 | 1m 30s |
| security 3 | 2,810 | 1m 01s |
| security 4 | 4,592 | 1m 33s |
| security 5 | 2,541 | 1m 01s |
| security 6 | 2,289 | 0m 53s |
| security 7 | 3,391 | 1m 27s |
| security 8 | 2,482 | 0m 58s |
| security 9 | 4,907 | 1m 32s |
| security 10 | 2,421 | 1m 25s |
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
| tokens.input | 5,114 | measured |
| tokens.cache_write | 7,875,051 | measured |
| tokens.cache_read | 375,547,888 | measured |
| tokens.output | 1,585,378 | measured |
| calls | 2,513 | measured |
| agent_time | 24,516 | measured |
| agent_effort | 30,207 | partial |
| uncertain_effort | 170 | measured |
| measuring_time | 37 | measured |
| waiting_time | 82,537 | measured |
| prompts | 134 | measured |
| compactions | 1 | measured |
| review_time | 2,124 | measured |
| restarts | 15 | measured |
| session_start | 2026-12-20T15:49:06Z | measured |
| session_end | 2026-12-21T22:12:52Z | measured |
| pr_opened | 1,343 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 551 | 303775 | — | — | 5974 |
| planning | 384 | 229794 | 0 | 229794 | 4886 |
| review | 513 | 405524 | 354656 | 50868 | 5593 |
| verification | 137 | 123206 | 0 | 123206 | 1550 |
| correction | 701 | 360502 | 0 | 360502 | 7861 |
| implementation | 227 | 162577 | 0 | 162577 | 3114 |

- Attributed: 81% of output tokens (22% recorded, 58% inferred)
- Unattributed: no-activity-evidence 205, no-evidence-after-review 295,367, no-step-event 183, pass-findings-not-recorded 8,020
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 183 | 8 |
| planning | 928 | 655764 | 10576 |
| implementation | 1074 | 638936 | 11605 |
| review | 230 | 121745 | 3243 |
| pre-open | 153 | 82445 | 2322 |
| complete | 126 | 86305 | 1224 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

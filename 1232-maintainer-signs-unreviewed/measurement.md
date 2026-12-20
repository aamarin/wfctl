# Measurement: 1232-maintainer-signs-unreviewed

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | after a sign-off |
| code 4 | correction | last run unfinished |
| code 5 | changed-input | new commits |
| code 6 | correction | new commits |
| code 7 | changed-input | new commits |
| code 8 | correction | new commits |
| code 9 | changed-input | new commits |
| code 10 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | after a sign-off |
| security 4 | correction | new commits |
| security 5 | correction | new commits |
| security 6 | correction | new commits |
| security 7 | changed-input | new commits |
| security 8 | correction | new commits |
| security 9 | changed-input | new commits |
| security 10 | correction | new commits |
| security 11 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | changed-input | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 4 nit | 0 | completed |
| code 2 | 3 nit | unavailable | completed |
| code 3 | 2 warning, 1 nit | 1 | replaced by a later run |
| code 4 | 3 nit | unavailable | completed |
| code 5 | 3 warning, 4 nit | 1 | completed |
| code 6 | 1 warning, 1 nit | unavailable | completed |
| code 7 | 2 nit | 1 | completed |
| code 8 | 1 nit | unavailable | completed |
| code 9 | 2 warning, 1 nit | 1 | completed |
| code 10 | 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 low | unavailable | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | 1 medium | 1 | completed |
| security 5 | none | 1 | completed |
| security 6 | none | unavailable | completed |
| security 7 | none | unavailable | completed |
| security 8 | none | unavailable | completed |
| security 9 | 1 low | unavailable | completed |
| security 10 | 1 low | 1 | completed |
| security 11 | 1 low | unavailable | completed |
| plan 1 | 1 blocker, 4 major, 9 minor | 1 | unsatisfied |
| plan 2 | 2 minor | 0 | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 14 | 0 | 0 | 1 | 13 applied |
| plan 2 | 2 | 1 | 13 | 2 | none |
| plan 3 | 1 | 1 | 14 | 1 | none |

- Verify runs: 18, of which 15 passed
- Sign-offs: 4
- PR: 1,309

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-19T16:55:20Z | 1 | 2 | Review the corrective pass and the record acceptances | prompt |
| 2026-12-19T23:57:31Z | 1 | 2 | Fix the cap message | terminal |
| 2026-12-20T01:13:16Z | 1 | 1 | Security check of the last fix | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 5m 38s |
| code 2 | unavailable | 3m 30s |
| code 3 | unavailable | unavailable |
| code 4 | unavailable | 1m 26s |
| code 5 | unavailable | 11m 10s |
| code 6 | unavailable | 1m 26s |
| code 7 | unavailable | 5m 08s |
| code 8 | unavailable | 2m 48s |
| code 9 | unavailable | 3m 19s |
| code 10 | unavailable | 1m 40s |
| security 1 | unavailable | 3m 17s |
| security 2 | unavailable | 2m 29s |
| security 3 | unavailable | 1m 11s |
| security 4 | unavailable | 1m 34s |
| security 5 | unavailable | 0m 44s |
| security 6 | unavailable | 0m 32s |
| security 7 | unavailable | 1m 11s |
| security 8 | unavailable | 0m 44s |
| security 9 | unavailable | 1m 41s |
| security 10 | unavailable | 2m 15s |
| security 11 | unavailable | 1m 27s |
| plan 1 | unavailable | unavailable |
| plan 2 | 22,161 | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,600 | partial |
| tokens.cache_write | 7,965,589 | partial |
| tokens.cache_read | 193,817,930 | partial |
| tokens.output | 872,477 | partial |
| calls | 1,265 | partial |
| agent_time | 47,746 | partial |
| agent_effort | 55,992 | partial |
| uncertain_effort | 546 | partial |
| measuring_time | 15 | partial |
| waiting_time | 137,699 | partial |
| prompts | 83 | partial |
| compactions | 2 | partial |
| review_time | 3,190 | partial |
| restarts | 8 | measured |
| session_start | 2026-12-18T01:59:15Z | measured |
| session_end | 2026-12-20T04:40:15Z | measured |
| pr_opened | 1,309 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 324 | 162589 | — | — | 13673 |
| planning | 114 | 95681 | 0 | 95681 | 1104 |
| review | 407 | 296371 | 22161 | 274210 | 5683 |
| correction | 200 | 148704 | 0 | 148704 | 23209 |
| implementation | 214 | 166195 | 0 | 166195 | 11528 |
| verification | 6 | 2937 | 0 | 2937 | 178 |

- Attributed: 81% of output tokens (3% recorded, 79% inferred)
- Unattributed: no-activity-evidence 868, no-evidence-after-review 155,797, no-step-event 322, run-never-completed 5,602
- Usage collection: partial (unreadable-lines)

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 322 | 4 |
| planning | 205 | 184781 | 2470 |
| implementation | 312 | 206493 | 19312 |
| review | 261 | 168079 | 9064 |
| pre-open | 108 | 78935 | 6182 |
| complete | 377 | 233867 | 18343 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

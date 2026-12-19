# Measurement: 1232-maintainer-signs-unreviewed

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | after a sign-off |
| code 4 | correction | last run unfinished |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | after a sign-off |
| security 4 | correction | new commits |
| security 5 | correction | new commits |
| security 6 | correction | new commits |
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
| security 1 | none | 0 | completed |
| security 2 | 1 low | unavailable | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | 1 medium | 1 | completed |
| security 5 | none | 1 | completed |
| security 6 | none | unavailable | completed |
| plan 1 | 1 blocker, 4 major, 9 minor | 1 | unsatisfied |
| plan 2 | 2 minor | 0 | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 14 | 0 | 0 | 1 | 13 applied |
| plan 2 | 2 | 1 | 13 | 2 | none |
| plan 3 | 1 | 1 | 14 | 1 | none |

- Verify runs: 8, of which 7 passed
- Sign-offs: 2
- PR: 1,309

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 5m 38s |
| code 2 | unavailable | 3m 30s |
| code 3 | unavailable | unavailable |
| code 4 | unavailable | 1m 26s |
| security 1 | unavailable | 3m 17s |
| security 2 | unavailable | 2m 29s |
| security 3 | unavailable | 1m 11s |
| security 4 | unavailable | 1m 34s |
| security 5 | unavailable | 0m 44s |
| security 6 | unavailable | 0m 32s |
| plan 1 | unavailable | unavailable |
| plan 2 | 22,161 | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,522 | measured |
| tokens.cache_write | 4,710,974 | measured |
| tokens.cache_read | 113,868,712 | measured |
| tokens.output | 533,437 | measured |
| calls | 734 | measured |
| agent_time | 18,505 | measured |
| agent_effort | 25,708 | partial |
| uncertain_effort | 546 | measured |
| measuring_time | 0 | measured |
| waiting_time | 79,382 | measured |
| prompts | 46 | measured |
| compactions | 1 | measured |
| review_time | 1,221 | partial |
| restarts | 4 | measured |
| session_start | 2026-12-18T01:59:15Z | measured |
| session_end | 2026-12-19T03:51:40Z | measured |
| pr_opened | 1,309 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 125 | 58734 | — | — | 6679 |
| planning | 114 | 95681 | 0 | 95681 | 1104 |
| review | 231 | 174499 | 22161 | 152338 | 2817 |
| correction | 50 | 38328 | 0 | 38328 | 3217 |
| implementation | 214 | 166195 | 0 | 166195 | 11528 |

- Attributed: 89% of output tokens (4% recorded, 85% inferred)
- Unattributed: no-activity-evidence 868, no-evidence-after-review 51,942, no-step-event 322, run-never-completed 5,602
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 322 | 4 |
| planning | 205 | 184781 | 2470 |
| implementation | 236 | 176173 | 13629 |
| review | 135 | 84659 | 7379 |
| pre-open | 45 | 21695 | 239 |
| complete | 111 | 65807 | 1624 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

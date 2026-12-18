# Measurement: 1232-maintainer-signs-unreviewed

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | changed-input | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 4 nit | 0 | completed |
| code 2 | 3 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 low | unavailable | completed |
| plan 1 | 1 blocker, 4 major, 9 minor | 1 | unsatisfied |
| plan 2 | 2 minor | 0 | satisfied |
| plan 3 | 1 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 14 | 0 | 0 | 1 | 13 applied |
| plan 2 | 2 | 1 | 13 | 2 | none |
| plan 3 | 1 | 1 | 14 | 1 | none |

- Verify runs: 7, of which 6 passed
- Sign-offs: 2
- PR: 1,309

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 5m 38s |
| code 2 | unavailable | 3m 30s |
| security 1 | unavailable | 3m 17s |
| security 2 | unavailable | 2m 29s |
| plan 1 | unavailable | unavailable |
| plan 2 | 22,161 | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,294 | measured |
| tokens.cache_write | 3,787,658 | measured |
| tokens.cache_read | 102,561,820 | measured |
| tokens.output | 463,150 | measured |
| calls | 621 | measured |
| agent_time | 17,133 | measured |
| agent_effort | 24,038 | partial |
| uncertain_effort | 546 | measured |
| measuring_time | 0 | measured |
| waiting_time | 61,712 | measured |
| prompts | 35 | measured |
| compactions | 1 | measured |
| review_time | 894 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-18T01:59:15Z | measured |
| session_end | 2026-12-18T23:04:27Z | measured |
| pr_opened | 1,309 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 88 | 36020 | — | — | 5689 |
| planning | 114 | 95681 | 0 | 95681 | 1104 |
| review | 159 | 129290 | 22161 | 107129 | 2249 |
| correction | 46 | 35964 | 0 | 35964 | 3157 |
| implementation | 214 | 166195 | 0 | 166195 | 11528 |

- Attributed: 92% of output tokens (5% recorded, 87% inferred)
- Unattributed: no-activity-evidence 868, no-evidence-after-review 34,830, no-step-event 322
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 322 | 4 |
| planning | 205 | 184781 | 2470 |
| implementation | 236 | 176173 | 13629 |
| review | 135 | 84659 | 7379 |
| pre-open | 30 | 14185 | 168 |
| complete | 13 | 3030 | 77 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

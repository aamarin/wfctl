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
| code 5 | 3 warning, 4 nit | 1 | completed |
| code 6 | 1 warning, 1 nit | unavailable | completed |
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

- Verify runs: 10, of which 9 passed
- Sign-offs: 2
- PR: 1,309

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 5m 38s |
| code 2 | unavailable | 3m 30s |
| code 3 | unavailable | unavailable |
| code 4 | unavailable | 1m 26s |
| code 5 | unavailable | 11m 10s |
| code 6 | unavailable | 1m 26s |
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
| tokens.input | 1,692 | measured |
| tokens.cache_write | 5,293,115 | measured |
| tokens.cache_read | 131,412,743 | measured |
| tokens.output | 606,175 | measured |
| calls | 819 | measured |
| agent_time | 27,091 | measured |
| agent_effort | 34,520 | partial |
| uncertain_effort | 546 | measured |
| measuring_time | 0 | measured |
| waiting_time | 105,139 | measured |
| prompts | 47 | measured |
| compactions | 1 | measured |
| review_time | 1,977 | partial |
| restarts | 4 | measured |
| session_start | 2026-12-18T01:59:15Z | measured |
| session_end | 2026-12-19T03:51:40Z | measured |
| pr_opened | 1,309 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 125 | 58734 | — | — | 6679 |
| planning | 114 | 95681 | 0 | 95681 | 1104 |
| review | 268 | 204397 | 22161 | 182236 | 3786 |
| correction | 98 | 81168 | 0 | 81168 | 11016 |
| implementation | 214 | 166195 | 0 | 166195 | 11528 |

- Attributed: 90% of output tokens (4% recorded, 87% inferred)
- Unattributed: no-activity-evidence 868, no-evidence-after-review 51,942, no-step-event 322, run-never-completed 5,602
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 322 | 4 |
| planning | 205 | 184781 | 2470 |
| implementation | 236 | 176173 | 13629 |
| review | 135 | 84659 | 7379 |
| pre-open | 45 | 21695 | 239 |
| complete | 196 | 138545 | 10392 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

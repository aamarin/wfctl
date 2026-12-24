# Measurement: 1370-one-verify-per-worktree

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | last run unfinished |
| code 4 | correction | after a sign-off |
| code 5 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | last run unfinished |
| security 4 | correction | last run unfinished |
| security 5 | correction | after a sign-off |
| security 6 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 2 nit, 1 blocker | 0 | completed |
| code 2 | 3 warning, 7 nit | 1 | replaced by a later run |
| code 3 | 7 nit, 1 warning | 0 | signed off by a person |
| code 4 | 2 blocker, 3 warning, 3 nit | 1 | completed |
| code 5 | 3 nit, 1 blocker | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 low | 1 | replaced by a later run |
| security 3 | none | 0 | replaced by a later run |
| security 4 | none | 0 | signed off by a person |
| security 5 | 1 medium | 1 | completed |
| security 6 | none | unavailable | completed |
| plan 1 | 7 major, 4 minor | 0 | satisfied |
| plan 2 | 3 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 11 | 0 | 0 | 0 | 11 applied |
| plan 2 | 3 | 0 | 11 | 3 | none |

- Verify runs: 14, of which 14 passed
- Sign-offs: 1
- PR: 1,383

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 36s |
| code 2 | unavailable | unavailable |
| code 3 | unavailable | unavailable |
| code 4 | unavailable | 3m 42s |
| code 5 | unavailable | 4m 04s |
| security 1 | unavailable | 3m 40s |
| security 2 | unavailable | unavailable |
| security 3 | unavailable | unavailable |
| security 4 | unavailable | unavailable |
| security 5 | unavailable | 3m 31s |
| security 6 | unavailable | 2m 57s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,806 | measured |
| tokens.cache_write | 8,300,647 | measured |
| tokens.cache_read | 114,802,288 | measured |
| tokens.output | 825,440 | measured |
| calls | 877 | measured |
| agent_time | 14,942 | measured |
| agent_effort | 22,779 | partial |
| uncertain_effort | 26 | measured |
| measuring_time | 0 | measured |
| waiting_time | 122,390 | measured |
| prompts | 97 | measured |
| compactions | 6 | measured |
| review_time | 1,290 | partial |
| restarts | 7 | measured |
| session_start | 2026-12-22T22:40:07Z | measured |
| session_end | 2026-12-24T11:56:14Z | measured |
| pr_opened | 1,383 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 228 | 175182 | — | — | 9768 |
| planning | 58 | 80445 | 0 | 80445 | 708 |
| review | 367 | 355448 | 0 | 355448 | 4919 |
| correction | 162 | 147439 | 0 | 147439 | 1933 |
| implementation | 62 | 66926 | 0 | 66926 | 5032 |

- Attributed: 79% of output tokens (0% recorded, 79% inferred)
- Unattributed: concurrent-sessions 8,816, no-evidence-after-review 105,686, no-step-event 786, run-never-completed 59,894
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 786 | 7 |
| planning | 187 | 234169 | 2061 |
| implementation | 373 | 301094 | 14238 |
| review | 95 | 78925 | 1298 |
| pre-open | 68 | 50361 | 847 |
| complete | 152 | 160105 | 3909 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

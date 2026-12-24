# Measurement: 1370-one-verify-per-worktree

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | last run unfinished |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | last run unfinished |
| security 4 | correction | last run unfinished |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 2 nit, 1 blocker | 0 | completed |
| code 2 | 3 warning, 7 nit | 1 | replaced by a later run |
| code 3 | 7 nit, 1 warning | unavailable | signed off by a person |
| security 1 | none | 0 | completed |
| security 2 | 1 low | 1 | replaced by a later run |
| security 3 | none | 0 | replaced by a later run |
| security 4 | none | unavailable | signed off by a person |
| plan 1 | 7 major, 4 minor | 0 | satisfied |
| plan 2 | 3 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 11 | 0 | 0 | 0 | 11 applied |
| plan 2 | 3 | 0 | 11 | 3 | none |

- Verify runs: 8, of which 8 passed
- Sign-offs: 1
- PR: 1,383

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 36s |
| code 2 | unavailable | unavailable |
| code 3 | unavailable | unavailable |
| security 1 | unavailable | 3m 40s |
| security 2 | unavailable | unavailable |
| security 3 | unavailable | unavailable |
| security 4 | unavailable | unavailable |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,352 | measured |
| tokens.cache_write | 6,440,771 | measured |
| tokens.cache_read | 81,714,918 | measured |
| tokens.output | 616,200 | measured |
| calls | 653 | measured |
| agent_time | 11,647 | measured |
| agent_effort | 18,146 | partial |
| uncertain_effort | 26 | measured |
| measuring_time | 0 | measured |
| waiting_time | 98,103 | measured |
| prompts | 68 | measured |
| compactions | 4 | measured |
| review_time | 436 | partial |
| restarts | 5 | measured |
| session_start | 2026-12-22T22:40:07Z | measured |
| session_end | 2026-12-24T04:02:38Z | measured |
| pr_opened | 1,383 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 180 | 123966 | — | — | 8469 |
| planning | 58 | 80445 | 0 | 80445 | 708 |
| review | 260 | 257684 | 0 | 257684 | 2625 |
| correction | 93 | 87179 | 0 | 87179 | 1004 |
| implementation | 62 | 66926 | 0 | 66926 | 5032 |

- Attributed: 80% of output tokens (0% recorded, 80% inferred)
- Unattributed: concurrent-sessions 8,816, no-evidence-after-review 54,470, no-step-event 786, run-never-completed 59,894
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 786 | 7 |
| planning | 187 | 234169 | 2061 |
| implementation | 319 | 267324 | 13803 |
| review | 95 | 78925 | 1298 |
| pre-open | 50 | 34996 | 669 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

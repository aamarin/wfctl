# Measurement: 1190-plan-review-gaps

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | correction | after a sign-off |
| code 6 | asked | new commits |
| code 7 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | unavailable | after a sign-off |
| security 6 | unavailable | new commits |
| security 7 | unavailable | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 6 warning, 5 nit | 0 | completed |
| code 2 | 3 warning, 1 nit | 2 | completed |
| code 3 | 1 warning, 4 nit | 5 | completed |
| code 4 | 1 warning, 3 nit | unavailable | completed |
| code 5 | 4 warning, 3 nit | unavailable | completed |
| code 6 | 3 warning, 2 nit | unavailable | completed |
| code 7 | 2 warning, 3 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | 1 low | unavailable | completed |
| security 5 | 1 medium, 2 low | unavailable | completed |
| security 6 | 1 low | unavailable | completed |
| security 7 | 1 low | unavailable | completed |
| plan 1 | 3 blocker, 15 major, 4 minor | 0 | unsatisfied |
| plan 2 | 8 major, 4 minor | unavailable | satisfied |
| plan 3 | 1 blocker, 6 major, 4 minor | 2 | unsatisfied |
| plan 4 | 1 minor | unavailable | satisfied |
| plan 5 | 2 major, 4 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | 1 | 0 | 48 | 0 | 1 applied |
| plan 5 | 6 | 0 | 52 | 0 | 6 applied |

- Verify runs: 16, of which 12 passed
- Sign-offs: 4
- PR: 1,258

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 4m 30s |
| code 2 | unavailable | 3m 01s |
| code 3 | unavailable | 2m 33s |
| code 4 | unavailable | 1m 47s |
| code 5 | unavailable | 4m 16s |
| code 6 | unavailable | 3m 42s |
| code 7 | unavailable | 2m 56s |
| security 1 | unavailable | 2m 05s |
| security 2 | unavailable | 1m 25s |
| security 3 | unavailable | 1m 46s |
| security 4 | unavailable | 2m 21s |
| security 5 | unavailable | 8m 35s |
| security 6 | unavailable | 2m 27s |
| security 7 | unavailable | 1m 56s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,198 | measured |
| tokens.cache_write | 10,648,879 | measured |
| tokens.cache_read | 193,728,169 | measured |
| tokens.output | 1,526,817 | measured |
| calls | 1,064 | measured |
| agent_time | 28,763 | measured |
| agent_effort | 33,784 | partial |
| uncertain_effort | 258 | measured |
| measuring_time | 0 | measured |
| waiting_time | 70,081 | measured |
| prompts | 117 | measured |
| compactions | 13 | measured |
| review_time | 2,600 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-15T14:57:11Z | measured |
| session_end | 2026-12-16T17:28:25Z | measured |
| pr_opened | 1,258 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 66 | 72331 | — | — | 4043 |
| planning | 144 | 160648 | 0 | 160648 | 2593 |
| review | 354 | 537571 | 0 | 537571 | 6284 |
| correction | 311 | 453482 | 0 | 453482 | 14166 |
| implementation | 189 | 302785 | 0 | 302785 | 6200 |

- Attributed: 95% of output tokens (0% recorded, 95% inferred)
- Unattributed: no-evidence-after-review 71,817, no-step-event 514
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 514 | 3 |
| planning | 546 | 799956 | 13643 |
| implementation | 397 | 591219 | 14331 |
| review | 43 | 32937 | 2729 |
| complete | 76 | 102191 | 2580 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1096-business-centric-ddd

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 7 warning, 5 nit | 0 | completed |
| code 2 | 4 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| plan 1 | 1 blocker, 11 major, 7 minor | 3 | unsatisfied |
| plan 2 | 1 major, 2 minor | unavailable | satisfied |

- Verify runs: 6, of which 6 passed
- Sign-offs: 0
- PR: 1,213

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 2m 25s |
| code 2 | unavailable | 1m 47s |
| security 1 | unavailable | 1m 01s |
| security 2 | unavailable | 1m 21s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 680 | measured |
| tokens.cache_write | 2,910,637 | measured |
| tokens.cache_read | 44,554,122 | measured |
| tokens.output | 270,255 | measured |
| calls | 331 | measured |
| agent_time | 3,063 | measured |
| agent_effort | 4,801 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 29,996 | measured |
| prompts | 22 | measured |
| compactions | 1 | measured |
| review_time | 394 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-15T03:57:08Z | measured |
| session_end | 2026-12-15T05:30:42Z | measured |
| pr_opened | 1,213 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 48 | 18459 | — | — | 192 |
| planning | 27 | 35227 | 0 | 35227 | 691 |
| review | 140 | 112701 | 0 | 112701 | 1594 |
| correction | 59 | 47029 | 0 | 47029 | 1405 |
| implementation | 57 | 56839 | 0 | 56839 | 760 |

- Attributed: 93% of output tokens (0% recorded, 93% inferred)
- Unattributed: no-evidence-after-review 18,109, no-step-event 350
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 350 | 3 |
| planning | 63 | 89468 | 1664 |
| implementation | 212 | 160265 | 2051 |
| review | 9 | 2089 | 745 |
| pre-open | 5 | 783 | 11 |
| complete | 40 | 17300 | 168 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1304-history-selection

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | asked | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 4 warning, 3 nit | 2 | completed |
| code 2 | 3 blocker, 7 warning, 3 nit | 1 | completed |
| code 3 | 9 blocker, 4 warning, 2 nit | unavailable | completed |
| security 1 | 7 medium, 6 low | unavailable | completed |
| security 2 | 5 medium, 6 low | unavailable | completed |
| security 3 | 7 medium, 5 low | 3 | completed |
| security 4 | 5 medium, 10 low | 1 | completed |
| security 5 | 3 medium, 8 low | unavailable | completed |

- Verify runs: 8, of which 8 passed
- Sign-offs: 0
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-22T14:21:20Z | 1 | 1 | one more security round on the final corrections | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 10,672 | 2m 02s |
| code 2 | 37,718 | 3m 50s |
| code 3 | 37,605 | 3m 08s |
| security 1 | 25,273 | 3m 43s |
| security 2 | 25,528 | 2m 43s |
| security 3 | 28,102 | 2m 27s |
| security 4 | 42,399 | 4m 00s |
| security 5 | 38,242 | 3m 51s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,676 | measured |
| tokens.cache_write | 7,830,917 | measured |
| tokens.cache_read | 124,251,970 | measured |
| tokens.output | 1,137,896 | measured |
| calls | 812 | measured |
| agent_time | 7,318 | measured |
| agent_effort | 10,916 | partial |
| uncertain_effort | 578 | measured |
| measuring_time | 199 | measured |
| waiting_time | 43,846 | measured |
| prompts | 97 | measured |
| compactions | 3 | measured |
| review_time | 1,544 | measured |
| restarts | 14 | measured |
| session_start | 2026-12-21T22:56:17Z | measured |
| session_end | 2026-12-22T14:20:02Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 192 | — | — | 3 |
| planning | 443 | 559527 | 0 | 559527 | 5758 |
| verification | 41 | 57489 | 0 | 57489 | 625 |
| implementation | 12 | 8569 | 0 | 8569 | 93 |
| review | 185 | 293697 | 245539 | 48158 | 2223 |
| correction | 129 | 218422 | 0 | 218422 | 1843 |

- Attributed: 100% of output tokens (22% recorded, 78% inferred)
- Unattributed: no-step-event 192
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 192 | 3 |
| planning | 461 | 592114 | 6134 |
| implementation | 349 | 545590 | 4408 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

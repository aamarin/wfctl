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

- Verify runs: 10, of which 10 passed
- Sign-offs: 1
- PR: 1,372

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
| tokens.input | 1,902 | measured |
| tokens.cache_write | 8,691,343 | measured |
| tokens.cache_read | 142,933,373 | measured |
| tokens.output | 1,241,786 | measured |
| calls | 920 | measured |
| agent_time | 8,863 | measured |
| agent_effort | 12,460 | partial |
| uncertain_effort | 578 | measured |
| measuring_time | 211 | measured |
| waiting_time | 47,439 | measured |
| prompts | 119 | measured |
| compactions | 3 | measured |
| review_time | 1,544 | measured |
| restarts | 17 | measured |
| session_start | 2026-12-21T22:56:17Z | measured |
| session_end | 2026-12-22T15:40:22Z | measured |
| pr_opened | 1,372 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 22 | 6715 | — | — | 122 |
| planning | 443 | 559527 | 0 | 559527 | 5758 |
| verification | 57 | 84421 | 0 | 84421 | 1304 |
| implementation | 12 | 8569 | 0 | 8569 | 93 |
| review | 185 | 293697 | 245539 | 48158 | 2223 |
| correction | 201 | 288857 | 0 | 288857 | 2533 |

- Attributed: 99% of output tokens (20% recorded, 80% inferred)
- Unattributed: no-evidence-after-review 6,523, no-step-event 192
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 192 | 3 |
| planning | 461 | 592114 | 6134 |
| implementation | 431 | 639823 | 5738 |
| review | 26 | 9657 | 158 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

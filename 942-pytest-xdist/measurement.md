# Measurement: 942-pytest-xdist

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | asked | after a sign-off |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | asked | after a sign-off |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 4 nit | 0 | completed |
| code 2 | 1 warning | 0 | completed |
| code 3 | none | unavailable | completed |
| code 4 | 1 nit | unavailable | completed |
| code 5 | 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | none | unavailable | completed |

- Verify runs: 6, of which 6 passed
- Sign-offs: 1
- PR: 1,398

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-25T15:47:48Z | 1 | 1 | Review 4c2dd9a9, the 200-log test fix | terminal |
| 2026-12-25T15:51:00Z | 1 | 1 | Review 4c2dd9a9, the 200-log test fix | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 9m 17s |
| code 2 | unavailable | 10m 20s |
| code 3 | unavailable | 3m 00s |
| code 4 | unavailable | 3m 20s |
| code 5 | unavailable | 1m 51s |
| security 1 | unavailable | 5m 22s |
| security 2 | unavailable | 1m 04s |
| security 3 | unavailable | 0m 59s |
| security 4 | unavailable | 1m 58s |
| security 5 | unavailable | 1m 54s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 858 | measured |
| tokens.cache_write | 4,062,987 | measured |
| tokens.cache_read | 63,543,236 | measured |
| tokens.output | 359,795 | measured |
| calls | 424 | measured |
| agent_time | 15,199 | measured |
| agent_effort | 20,085 | partial |
| uncertain_effort | 378 | measured |
| measuring_time | 0 | measured |
| waiting_time | 12,524 | measured |
| prompts | 43 | measured |
| compactions | 2 | measured |
| review_time | 2,345 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-25T05:08:49Z | measured |
| session_end | 2026-12-25T15:44:22Z | measured |
| pr_opened | 1,398 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 93 | 59900 | — | — | 2239 |
| planning | 48 | 61920 | 0 | 61920 | 6538 |
| review | 230 | 194234 | 0 | 194234 | 5557 |
| correction | 53 | 43741 | 0 | 43741 | 5554 |

- Attributed: 83% of output tokens (0% recorded, 83% inferred)
- Unattributed: no-evidence-after-review 59,181, no-step-event 719
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 719 | 8 |
| planning | 200 | 190053 | 11680 |
| implementation | 56 | 31503 | 399 |
| complete | 109 | 95140 | 7240 |
| review | 56 | 42380 | 561 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

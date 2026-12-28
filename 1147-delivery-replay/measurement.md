# Measurement: 1147-delivery-replay

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 7 warning, 5 nit | 0 | completed |
| code 2 | 3 warning, 5 nit | 2 | completed |
| code 3 | 5 nit | unavailable | completed |
| security 1 | 1 medium, 4 low | 0 | completed |
| security 2 | 2 low | 0 | completed |
| security 3 | none | unavailable | completed |

- Verify runs: 7, of which 7 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 13s |
| code 2 | unavailable | 1m 43s |
| code 3 | unavailable | 1m 47s |
| security 1 | unavailable | 1m 53s |
| security 2 | unavailable | 1m 29s |
| security 3 | unavailable | 1m 42s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 446 | measured |
| tokens.cache_write | 2,276,817 | measured |
| tokens.cache_read | 32,773,337 | measured |
| tokens.output | 224,492 | measured |
| calls | 218 | measured |
| agent_time | 1,989 | measured |
| agent_effort | 2,764 | partial |
| uncertain_effort | 159 | measured |
| measuring_time | 0 | measured |
| waiting_time | 5,600 | measured |
| prompts | 23 | measured |
| compactions | 2 | measured |
| review_time | 707 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-27T22:55:01Z | measured |
| session_end | 2026-12-28T00:25:10Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 478 | — | — | 7 |
| planning | 54 | 65255 | 0 | 65255 | 1171 |
| implementation | 5 | 3397 | 0 | 3397 | 49 |
| review | 124 | 111267 | 0 | 111267 | 1027 |
| correction | 33 | 44095 | 0 | 44095 | 411 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 478
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 478 | 7 |
| planning | 54 | 65255 | 1171 |
| implementation | 162 | 158759 | 1487 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

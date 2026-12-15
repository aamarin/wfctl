# Measurement: 1199-verify-dirty-flag

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 1 nit | unavailable | completed |
| security 1 | 1 low | unavailable | completed |

- Verify runs: 2, of which 2 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 1m 56s |
| security 1 | unavailable | 1m 38s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 186 | measured |
| tokens.cache_write | 700,780 | measured |
| tokens.cache_read | 9,648,811 | measured |
| tokens.output | 64,079 | measured |
| calls | 89 | measured |
| agent_time | 784 | measured |
| agent_effort | 1,024 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 1,810 | measured |
| prompts | 19 | measured |
| compactions | 0 | measured |
| review_time | 214 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:24Z | measured |
| session_end | 2026-12-15T04:04:11Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 10 | 2390 | — | — | 19 |
| planning | 28 | 27056 | 0 | 27056 | 562 |
| review | 35 | 28260 | 0 | 28260 | 282 |
| implementation | 11 | 2704 | 0 | 2704 | 35 |
| correction | 5 | 3669 | 0 | 3669 | 80 |

- Attributed: 96% of output tokens (0% recorded, 96% inferred)
- Unattributed: no-activity-evidence 1,804, no-step-event 586
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 586 | 5 |
| planning | 38 | 35520 | 630 |
| implementation | 11 | 2704 | 35 |
| review | 38 | 25269 | 308 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

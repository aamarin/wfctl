# Measurement: 1199-verify-dirty-flag

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 1 nit | 0 | completed |
| code 2 | 1 warning | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | 1 low | unavailable | completed |

- Verify runs: 4, of which 4 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 1m 56s |
| code 2 | unavailable | 1m 35s |
| security 1 | unavailable | 1m 38s |
| security 2 | unavailable | 1m 25s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 264 | measured |
| tokens.cache_write | 1,154,511 | measured |
| tokens.cache_read | 14,367,484 | measured |
| tokens.output | 99,291 | measured |
| calls | 128 | measured |
| agent_time | 1,210 | measured |
| agent_effort | 1,582 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 22,425 | measured |
| prompts | 24 | measured |
| compactions | 0 | measured |
| review_time | 394 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:24Z | measured |
| session_end | 2026-12-15T04:04:11Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 10 | 2390 | — | — | 19 |
| planning | 28 | 27056 | 0 | 27056 | 562 |
| review | 59 | 48333 | 0 | 48333 | 512 |
| implementation | 11 | 2704 | 0 | 2704 | 35 |
| correction | 20 | 18808 | 0 | 18808 | 392 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-activity-evidence 1,804, no-step-event 586
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 586 | 5 |
| planning | 38 | 35520 | 630 |
| implementation | 11 | 2704 | 35 |
| review | 77 | 60481 | 850 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

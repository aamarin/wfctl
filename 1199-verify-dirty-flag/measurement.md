# Measurement: 1199-verify-dirty-flag

## Why each verification ran

No review ran.

## What it accomplished

No review ran.

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 78 | measured |
| tokens.cache_write | 367,309 | measured |
| tokens.cache_read | 5,257,866 | measured |
| tokens.output | 33,602 | measured |
| calls | 38 | measured |
| agent_time | 554 | measured |
| agent_effort | 627 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 390 | measured |
| prompts | 5 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:24Z | measured |
| session_end | 2026-12-15T04:04:11Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 586 | — | — | 5 |
| planning | 26 | 24552 | 0 | 24552 | 533 |
| review | 10 | 8464 | 0 | 8464 | 68 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-step-event 586
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 586 | 5 |
| planning | 36 | 33016 | 601 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

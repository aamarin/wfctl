# Measurement: 1183-acceptance-driven-scope

## Why each verification ran

No review ran.

## What it accomplished

No review ran.

- Verify runs: 0, of which 0 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 62 | measured |
| tokens.cache_write | 241,610 | measured |
| tokens.cache_read | 4,250,456 | measured |
| tokens.output | 28,077 | measured |
| calls | 29 | measured |
| agent_time | 274 | measured |
| agent_effort | 274 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 0 | measured |
| prompts | 1 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T14:56:52Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 535 | — | — | 5 |
| planning | 27 | 27542 | 0 | 27542 | 254 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-step-event 535
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 535 | 5 |
| planning | 27 | 27542 | 254 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

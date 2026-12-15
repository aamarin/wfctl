# Measurement: 1181-behavior-first-decisions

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
| tokens.input | 50 | measured |
| tokens.cache_write | 228,470 | measured |
| tokens.cache_read | 3,265,091 | measured |
| tokens.output | 27,357 | measured |
| calls | 23 | measured |
| agent_time | 243 | measured |
| agent_effort | 243 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 0 | measured |
| prompts | 1 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T14:57:03Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 485 | — | — | 5 |
| planning | 21 | 26872 | 0 | 26872 | 225 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-step-event 485
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 485 | 5 |
| planning | 21 | 26872 | 225 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

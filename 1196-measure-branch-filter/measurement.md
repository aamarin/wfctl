# Measurement: 1196-measure-branch-filter

## Why each verification ran

No review ran.

## What it accomplished

No review ran.

- Verify runs: 2, of which 2 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 96 | measured |
| tokens.cache_write | 407,292 | measured |
| tokens.cache_read | 7,529,335 | measured |
| tokens.output | 43,466 | measured |
| calls | 48 | measured |
| agent_time | 1,191 | measured |
| agent_effort | 1,302 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 1,497 | measured |
| prompts | 3 | measured |
| compactions | 0 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:21Z | measured |
| session_end | 2026-12-15T04:33:04Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 479 | — | — | 5 |
| planning | 32 | 29550 | 0 | 29550 | 1170 |
| review | 14 | 13437 | 0 | 13437 | 104 |

- Attributed: 99% of output tokens (0% recorded, 99% inferred)
- Unattributed: no-step-event 479
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 479 | 5 |
| planning | 46 | 42987 | 1274 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

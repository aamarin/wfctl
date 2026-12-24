# Measurement: 1245-live-scenarios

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
| tokens.input | 346 | measured |
| tokens.cache_write | 1,446,086 | measured |
| tokens.cache_read | 25,483,366 | measured |
| tokens.output | 138,458 | measured |
| calls | 162 | measured |
| agent_time | 1,930 | measured |
| agent_effort | 1,930 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 39,366 | measured |
| prompts | 37 | measured |
| compactions | 1 | measured |
| review_time | 0 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-23T16:20:28Z | measured |
| session_end | 2026-12-24T04:14:02Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 861 | — | — | 8 |
| planning | 160 | 137597 | 0 | 137597 | 1841 |

- Attributed: 99% of output tokens (0% recorded, 99% inferred)
- Unattributed: no-step-event 861
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 861 | 8 |
| planning | 160 | 137597 | 1841 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

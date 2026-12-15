# Measurement: 1196-measure-branch-filter

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 2 nit | unavailable | completed |
| security 1 | none | unavailable | completed |

- Verify runs: 3, of which 3 passed
- Sign-offs: 0
- PR: 1,204

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 2m 19s |
| security 1 | unavailable | 0m 37s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 224 | measured |
| tokens.cache_write | 858,959 | measured |
| tokens.cache_read | 13,640,897 | measured |
| tokens.output | 72,415 | measured |
| calls | 109 | measured |
| agent_time | 1,465 | measured |
| agent_effort | 1,719 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 22,656 | measured |
| prompts | 23 | measured |
| compactions | 0 | measured |
| review_time | 176 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:48:21Z | measured |
| session_end | 2026-12-15T04:33:04Z | measured |
| pr_opened | 1,204 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 5 | 1295 | — | — | 15 |
| planning | 35 | 32055 | 0 | 32055 | 1193 |
| review | 32 | 22845 | 0 | 22845 | 266 |
| implementation | 14 | 2261 | 0 | 2261 | 25 |
| correction | 23 | 13959 | 0 | 13959 | 167 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-evidence-after-review 816, no-step-event 479
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 479 | 5 |
| planning | 49 | 45492 | 1297 |
| implementation | 58 | 26444 | 364 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

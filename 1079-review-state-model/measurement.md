# Measurement: 1079-verification-guided-design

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
| code 1 | 2 warning, 4 nit | 0 | completed |
| code 2 | 4 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |

- Verify runs: 3, of which 3 passed
- Sign-offs: 1
- PR: 1,218

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 2m 29s |
| code 2 | unavailable | 1m 39s |
| security 1 | unavailable | 6m 00s |
| security 2 | 4,034 | 0m 49s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 610 | measured |
| tokens.cache_write | 2,098,853 | measured |
| tokens.cache_read | 32,972,252 | measured |
| tokens.output | 287,692 | measured |
| calls | 301 | measured |
| agent_time | 2,919 | measured |
| agent_effort | 4,712 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 30,135 | measured |
| prompts | 16 | measured |
| compactions | 1 | measured |
| review_time | 657 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-15T03:57:11Z | measured |
| session_end | 2026-12-15T04:14:05Z | measured |
| pr_opened | 1,218 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 32 | 33466 | — | — | 419 |
| implementation | 149 | 160678 | 0 | 160678 | 1542 |
| review | 88 | 69668 | 4034 | 65634 | 1649 |
| correction | 32 | 23880 | 0 | 23880 | 960 |

- Attributed: 88% of output tokens (1% recorded, 87% inferred)
- Unattributed: no-activity-evidence 32,722, no-evidence-after-review 337, no-step-event 407
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 407 | 4 |
| implementation | 149 | 160678 | 1542 |
| review | 150 | 126607 | 3024 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

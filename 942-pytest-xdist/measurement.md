# Measurement: 942-pytest-xdist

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
| code 1 | 4 nit | 0 | completed |
| code 2 | 1 warning | 0 | completed |
| code 3 | none | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |

- Verify runs: 3, of which 3 passed
- Sign-offs: 0
- PR: 1,398

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 9m 17s |
| code 2 | unavailable | 10m 20s |
| code 3 | unavailable | 3m 00s |
| security 1 | unavailable | 5m 22s |
| security 2 | unavailable | 1m 04s |
| security 3 | unavailable | 0m 59s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 512 | measured |
| tokens.cache_write | 2,593,518 | measured |
| tokens.cache_read | 40,603,253 | measured |
| tokens.output | 218,299 | measured |
| calls | 252 | measured |
| agent_time | 9,955 | measured |
| agent_effort | 12,123 | partial |
| uncertain_effort | 368 | measured |
| measuring_time | 0 | measured |
| waiting_time | 10,819 | measured |
| prompts | 29 | measured |
| compactions | 1 | measured |
| review_time | 1,802 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-25T05:08:49Z | measured |
| session_end | 2026-12-25T09:41:51Z | measured |
| pr_opened | 1,398 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 64 | 37396 | — | — | 1466 |
| planning | 48 | 61920 | 0 | 61920 | 6538 |
| review | 133 | 114608 | 0 | 114608 | 2509 |
| correction | 7 | 4375 | 0 | 4375 | 1494 |

- Attributed: 83% of output tokens (0% recorded, 83% inferred)
- Unattributed: no-evidence-after-review 36,677, no-step-event 719
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 719 | 8 |
| planning | 200 | 190053 | 11680 |
| implementation | 49 | 27527 | 319 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 942-pytest-xdist

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 4 nit | 0 | completed |
| code 2 | 1 warning | 0 | completed |
| code 3 | none | unavailable | completed |
| code 4 | 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |

- Verify runs: 6, of which 6 passed
- Sign-offs: 0
- PR: 1,398

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 9m 17s |
| code 2 | unavailable | 10m 20s |
| code 3 | unavailable | 3m 00s |
| code 4 | unavailable | 3m 20s |
| security 1 | unavailable | 5m 22s |
| security 2 | unavailable | 1m 04s |
| security 3 | unavailable | 0m 59s |
| security 4 | unavailable | 1m 58s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 730 | measured |
| tokens.cache_write | 3,534,244 | measured |
| tokens.cache_read | 56,340,563 | measured |
| tokens.output | 311,874 | measured |
| calls | 361 | measured |
| agent_time | 14,860 | measured |
| agent_effort | 19,429 | partial |
| uncertain_effort | 368 | measured |
| measuring_time | 0 | measured |
| waiting_time | 11,836 | measured |
| prompts | 33 | measured |
| compactions | 1 | measured |
| review_time | 2,120 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-25T05:08:49Z | measured |
| session_end | 2026-12-25T13:39:09Z | measured |
| pr_opened | 1,398 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 87 | 57239 | — | — | 2207 |
| planning | 48 | 61920 | 0 | 61920 | 6538 |
| review | 196 | 169399 | 0 | 169399 | 5206 |
| correction | 30 | 23316 | 0 | 23316 | 5308 |

- Attributed: 82% of output tokens (0% recorded, 82% inferred)
- Unattributed: no-evidence-after-review 56,520, no-step-event 719
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 719 | 8 |
| planning | 200 | 190053 | 11680 |
| implementation | 56 | 31503 | 399 |
| complete | 102 | 89599 | 7172 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

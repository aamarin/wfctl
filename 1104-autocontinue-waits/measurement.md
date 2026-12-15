# Measurement: 1104-autocontinue-waits

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | asked | new commits |
| code 4 | asked | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | asked | new commits |
| security 4 | asked | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 5 nit | 0 | completed |
| code 2 | 2 warning, 3 nit | 1 | completed |
| code 3 | 6 warning, 6 nit | unavailable | completed |
| code 4 | 2 warning, 5 nit | unavailable | completed |
| security 1 | 2 low | 0 | completed |
| security 2 | 1 low | 1 | completed |
| security 3 | 2 medium, 2 low | unavailable | completed |
| security 4 | 3 low | unavailable | completed |
| plan 1 | 1 blocker, 10 major, 10 minor | 0 | unsatisfied |
| plan 2 | 2 major | 1 | satisfied |
| plan 3 | none | unavailable | satisfied |

- Verify runs: 14, of which 11 passed
- Sign-offs: 1
- PR: 1,235

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 4m 54s |
| code 2 | unavailable | 4m 34s |
| code 3 | unavailable | 3m 35s |
| code 4 | unavailable | 4m 22s |
| security 1 | unavailable | 3m 04s |
| security 2 | unavailable | 3m 10s |
| security 3 | unavailable | 2m 55s |
| security 4 | unavailable | 3m 12s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,254 | measured |
| tokens.cache_write | 5,490,179 | measured |
| tokens.cache_read | 104,420,711 | measured |
| tokens.output | 717,487 | measured |
| calls | 602 | measured |
| agent_time | 10,977 | measured |
| agent_effort | 14,514 | partial |
| uncertain_effort | 187 | measured |
| measuring_time | 0 | measured |
| waiting_time | 18,659 | measured |
| prompts | 61 | measured |
| compactions | 5 | measured |
| review_time | 1,786 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-15T12:55:12Z | measured |
| session_end | 2026-12-15T18:40:53Z | measured |
| pr_opened | 1,235 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 51 | 54129 | — | — | 1008 |
| planning | 94 | 107049 | 0 | 107049 | 1093 |
| review | 238 | 328098 | 0 | 328098 | 4537 |
| correction | 162 | 158122 | 0 | 158122 | 6191 |
| implementation | 57 | 70089 | 0 | 70089 | 1411 |

- Attributed: 92% of output tokens (0% recorded, 92% inferred)
- Unattributed: no-evidence-after-review 53,554, no-step-event 575
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 575 | 5 |
| planning | 150 | 190325 | 1814 |
| implementation | 450 | 526587 | 12421 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

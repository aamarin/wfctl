# Measurement: 1400-discovery-guide

Left out: 4 review passes and 8 rounds recorded in the shared spec folder before this branch's first record.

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
| code 1 | 5 warning, 6 nit | 3 | completed |
| code 2 | 2 warning, 8 nit | 1 | completed |
| code 3 | 4 warning, 2 nit | 5 | completed |
| code 4 | 5 nit | unavailable | completed |
| security 1 | 2 medium, 5 low | 0 | completed |
| security 2 | 3 low | 0 | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | none | unavailable | completed |

- Verify runs: 5, of which 5 passed
- Sign-offs: 0
- PR: 1,409

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 19s |
| code 2 | unavailable | 2m 51s |
| code 3 | unavailable | 2m 52s |
| code 4 | unavailable | 2m 52s |
| security 1 | unavailable | 2m 55s |
| security 2 | unavailable | 2m 20s |
| security 3 | unavailable | 2m 22s |
| security 4 | unavailable | 1m 40s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 490 | measured |
| tokens.cache_write | 2,582,557 | measured |
| tokens.cache_read | 33,921,514 | measured |
| tokens.output | 293,053 | measured |
| calls | 240 | measured |
| agent_time | 1,487 | measured |
| agent_effort | 3,415 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 5 | measured |
| prompts | 1 | measured |
| compactions | 2 | measured |
| review_time | 1,271 | measured |
| restarts | 0 | measured |
| pr_opened | 1,409 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 5 | 5917 | — | — | 0 |
| review | 191 | 232123 | 0 | 232123 | 2137 |
| correction | 44 | 55013 | 0 | 55013 | 1188 |

- Attributed: 98% of output tokens (0% recorded, 98% inferred)
- Unattributed: no-step-event 5,917
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 240 | 293053 | 3325 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_start: not-recorded
- session_end: not-recorded
- context_split: not-attributable
- active_effort: not-recorded

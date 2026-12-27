# Measurement: 1400-discovery-guide

Left out: 4 review passes and 8 rounds recorded in the shared spec folder before this branch's first record.

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 6 nit | 3 | completed |
| code 2 | 2 warning, 8 nit | 1 | completed |
| code 3 | 4 warning, 2 nit | 5 | completed |
| code 4 | 5 nit | 0 | completed |
| code 5 | 2 warning, 1 nit | unavailable | completed |
| security 1 | 2 medium, 5 low | 0 | completed |
| security 2 | 3 low | 0 | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | none | 0 | completed |
| security 5 | 1 medium, 1 low | unavailable | completed |

- Verify runs: 8, of which 8 passed
- Sign-offs: 2
- PR: 1,409

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-27T04:33:44Z | 1 | 1 | Correct retention verification and clarify discovery guide limitations | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 19s |
| code 2 | unavailable | 2m 51s |
| code 3 | unavailable | 2m 52s |
| code 4 | unavailable | 2m 52s |
| code 5 | unavailable | 2m 48s |
| security 1 | unavailable | 2m 55s |
| security 2 | unavailable | 2m 20s |
| security 3 | unavailable | 2m 22s |
| security 4 | unavailable | 1m 40s |
| security 5 | unavailable | 2m 27s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 734 | measured |
| tokens.cache_write | 4,043,008 | measured |
| tokens.cache_read | 57,661,743 | measured |
| tokens.output | 420,381 | measured |
| calls | 361 | measured |
| agent_time | 8,050 | measured |
| agent_effort | 10,394 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 35,121 | measured |
| prompts | 15 | measured |
| compactions | 4 | measured |
| review_time | 1,586 | measured |
| restarts | 0 | measured |
| pr_opened | 1,409 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 36 | 37789 | — | — | 1257 |
| review | 234 | 277726 | 0 | 277726 | 2847 |
| correction | 91 | 104866 | 0 | 104866 | 6145 |

- Attributed: 91% of output tokens (0% recorded, 91% inferred)
- Unattributed: no-step-event 37,789
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 361 | 420381 | 10249 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_start: not-recorded
- session_end: not-recorded
- context_split: not-attributable
- active_effort: not-recorded

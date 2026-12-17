# Measurement: 1212-isolate-shared-state

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | changed-input | new commits |
| code 5 | changed-input | after a sign-off |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | changed-input | after a sign-off |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 2 blocker, 5 nit | unavailable | completed |
| code 2 | 2 warning, 1 nit | 1 | completed |
| code 3 | 4 warning | unavailable | completed |
| code 4 | 2 nit | unavailable | completed |
| code 5 | 4 nit | unavailable | completed |
| security 1 | 2 medium, 3 low | unavailable | completed |
| security 2 | 4 low | 2 | completed |
| security 3 | 2 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| security 5 | 1 low | unavailable | completed |
| plan 1 | 1 blocker, 18 major, 16 minor | unavailable | unsatisfied |
| plan 2 | 4 major, 5 minor | unavailable | satisfied |

- Verify runs: 20, of which 17 passed
- Sign-offs: 1
- PR: 1,276

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-17T16:54:06Z | 1 | 1 | review the acceptance fixes | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 10m 51s |
| code 2 | unavailable | 10m 11s |
| code 3 | unavailable | 6m 05s |
| code 4 | unavailable | 3m 30s |
| code 5 | unavailable | 7m 18s |
| security 1 | 22,810 | 6m 59s |
| security 2 | unavailable | 9m 46s |
| security 3 | unavailable | 4m 50s |
| security 4 | unavailable | 6m 13s |
| security 5 | unavailable | 2m 44s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,516 | measured |
| tokens.cache_write | 11,474,397 | measured |
| tokens.cache_read | 204,927,187 | measured |
| tokens.output | 1,410,194 | measured |
| calls | 1,219 | measured |
| agent_time | 46,951 | measured |
| agent_effort | 53,525 | partial |
| uncertain_effort | 1,192 | measured |
| measuring_time | 0 | measured |
| waiting_time | 134,634 | measured |
| prompts | 133 | measured |
| compactions | 10 | measured |
| review_time | 4,107 | measured |
| restarts | 8 | measured |
| session_start | 2026-12-15T11:06:09Z | measured |
| session_end | 2026-12-17T16:49:46Z | measured |
| pr_opened | 1,276 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 107 | 70853 | — | — | 9301 |
| planning | 112 | 175981 | 0 | 175981 | 2616 |
| review | 418 | 493976 | 22810 | 471166 | 6656 |
| correction | 334 | 360357 | 0 | 360357 | 24013 |
| implementation | 248 | 309027 | 0 | 309027 | 10340 |

- Attributed: 95% of output tokens (2% recorded, 93% inferred)
- Unattributed: no-evidence-after-review 70,344, no-step-event 509
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 509 | 5 |
| planning | 203 | 339702 | 4421 |
| implementation | 949 | 1018784 | 41512 |
| complete | 65 | 51199 | 6988 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

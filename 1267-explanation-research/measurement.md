# Measurement: 1267-explanation-research

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | changed-input | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 4 nit | 0 | completed |
| code 2 | 1 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |

- Verify runs: 2, of which 2 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 21,879 | 7m 23s |
| code 2 | 8,150 | 2m 22s |
| security 1 | 5,165 | 1m 40s |
| security 2 | 2,651 | 1m 01s |
| security 3 | 2,614 | 1m 02s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 464 | measured |
| tokens.cache_write | 721,128 | measured |
| tokens.cache_read | 38,764,323 | measured |
| tokens.output | 157,061 | measured |
| calls | 231 | measured |
| agent_time | 3,102 | measured |
| agent_effort | 3,764 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 15 | measured |
| waiting_time | 2,220 | measured |
| prompts | 11 | measured |
| compactions | 1 | measured |
| review_time | 808 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-18T23:25:55Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 3 | 293 | — | — | 56 |
| planning | 110 | 92177 | 0 | 92177 | 2046 |
| verification | 8 | 4720 | 0 | 4720 | 63 |
| review | 91 | 52518 | 40459 | 12059 | 1334 |
| correction | 19 | 7353 | 0 | 7353 | 155 |

- Attributed: 100% of output tokens (26% recorded, 74% inferred)
- Unattributed: no-evidence-after-review 164, no-step-event 129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 129 | 7 |
| planning | 229 | 156932 | 3647 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

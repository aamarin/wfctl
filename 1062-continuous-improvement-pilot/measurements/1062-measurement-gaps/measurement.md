# Measurement: 1062-measurement-gaps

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
| code 1 | 11 warning, 9 nit | 1 | completed |
| code 2 | 4 warning, 4 nit | 4 | completed |
| code 3 | 3 nit | 1 | completed |
| code 4 | none | unavailable | signed off by a person |
| security 1 | 2 low | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | 0 | completed |
| security 4 | none | unavailable | completed |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| testing-review 1 | 0 | 0 | 0 | 0 | none |

- Verify runs: 7, of which 7 passed
- Sign-offs: 1
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-24T00:11:56Z | 2 | opened | review the December evaluation for #1062 | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 44s |
| code 2 | unavailable | 3m 44s |
| code 3 | unavailable | 4m 11s |
| code 4 | unavailable | unavailable |
| security 1 | unavailable | 1m 56s |
| security 2 | unavailable | 1m 54s |
| security 3 | unavailable | 1m 18s |
| security 4 | unavailable | 1m 24s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 958 | measured |
| tokens.cache_write | 4,314,612 | measured |
| tokens.cache_read | 67,540,368 | measured |
| tokens.output | 426,415 | measured |
| calls | 471 | measured |
| agent_time | 6,148 | measured |
| agent_effort | 8,209 | partial |
| uncertain_effort | 3 | measured |
| measuring_time | 0 | measured |
| waiting_time | 37,830 | measured |
| prompts | 27 | measured |
| compactions | 3 | measured |
| review_time | 1,091 | partial |
| restarts | 2 | measured |
| session_start | 2026-12-23T15:29:05Z | measured |
| session_end | 2026-12-24T00:13:41Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 39 | 18216 | — | — | 525 |
| implementation | 159 | 196214 | 0 | 196214 | 2206 |
| review | 237 | 166470 | 0 | 166470 | 2678 |
| correction | 36 | 45515 | 0 | 45515 | 2569 |

- Attributed: 96% of output tokens (0% recorded, 96% inferred)
- Unattributed: no-evidence-after-review 3,281, no-step-event 989, run-never-completed 13,946
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 989 | 9 |
| implementation | 188 | 213467 | 2370 |
| review | 281 | 211959 | 5599 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

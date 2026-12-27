# Measurement: 1402-four-worker-light-runs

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
| code 1 | 1 warning, 3 nit | 0 | completed |
| code 2 | 2 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 low | unavailable | completed |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| testing-review 1 | 7 | 0 | 0 | 7 | none |
| testing-review 2 | 7 | 4 | 0 (+3 unknown) | 7 | none |

- Verify runs: 8, of which 8 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 2m 26s |
| code 2 | unavailable | 2m 24s |
| security 1 | unavailable | 1m 39s |
| security 2 | unavailable | 1m 10s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 550 | measured |
| tokens.cache_write | 2,688,799 | measured |
| tokens.cache_read | 45,035,557 | measured |
| tokens.output | 327,425 | measured |
| calls | 270 | measured |
| agent_time | 19,965 | measured |
| agent_effort | 20,760 | partial |
| uncertain_effort | 80 | measured |
| measuring_time | 0 | measured |
| waiting_time | 24,422 | measured |
| prompts | 30 | measured |
| compactions | 4 | measured |
| review_time | 459 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-26T21:34:50Z | measured |
| session_end | 2026-12-27T01:32:15Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 3 | 998 | — | — | 16 |
| planning | 56 | 64001 | 0 | 64001 | 14238 |
| review | 89 | 99388 | 0 | 99388 | 963 |
| implementation | 85 | 131644 | 0 | 131644 | 3454 |
| correction | 37 | 31394 | 0 | 31394 | 1959 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-evidence-after-review 258, no-step-event 740
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 740 | 8 |
| planning | 72 | 92046 | 14577 |
| implementation | 196 | 234639 | 6045 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

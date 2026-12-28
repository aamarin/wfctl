# Measurement: 986-test-helper-blind-spot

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
| code 1 | 1 warning, 7 nit | 0 | completed |
| code 2 | none | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |

- Verify runs: 2, of which 2 passed
- Sign-offs: 0
- PR: 1,422

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 3m 23s |
| code 2 | unavailable | 1m 42s |
| security 1 | unavailable | 1m 18s |
| security 2 | unavailable | 0m 53s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 514 | measured |
| tokens.cache_write | 2,560,907 | measured |
| tokens.cache_read | 37,021,809 | measured |
| tokens.output | 247,769 | measured |
| calls | 251 | measured |
| agent_time | 5,285 | measured |
| agent_effort | 5,863 | partial |
| uncertain_effort | 121 | measured |
| measuring_time | 0 | measured |
| waiting_time | 34,171 | measured |
| prompts | 30 | measured |
| compactions | 4 | measured |
| review_time | 436 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-27T22:55:09Z | measured |
| session_end | 2026-12-28T02:53:24Z | measured |
| pr_opened | 1,422 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 71 | 49299 | — | — | 2080 |
| planning | 92 | 125978 | 0 | 125978 | 2980 |
| review | 84 | 69254 | 0 | 69254 | 656 |
| correction | 4 | 3238 | 0 | 3238 | 37 |

- Attributed: 80% of output tokens (0% recorded, 80% inferred)
- Unattributed: no-evidence-after-review 48,600, no-step-event 699
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 699 | 8 |
| planning | 193 | 207839 | 3776 |
| implementation | 56 | 39231 | 1969 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

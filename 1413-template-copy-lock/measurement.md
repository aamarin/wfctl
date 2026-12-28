# Measurement: 1413-template-copy-lock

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
| code 1 | 2 warning | 0 | completed |
| code 2 | 2 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | 1 low | unavailable | completed |

- Verify runs: 3, of which 3 passed
- Sign-offs: 0
- PR: 1,417

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 27m 21s |
| code 2 | unavailable | 12m 33s |
| security 1 | unavailable | 1m 28s |
| security 2 | unavailable | 2m 07s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 388 | measured |
| tokens.cache_write | 1,667,280 | measured |
| tokens.cache_read | 24,927,707 | measured |
| tokens.output | 163,084 | measured |
| calls | 191 | measured |
| agent_time | 3,698 | measured |
| agent_effort | 6,761 | partial |
| uncertain_effort | 260 | measured |
| measuring_time | 0 | measured |
| waiting_time | 19,012 | measured |
| prompts | 10 | measured |
| compactions | 1 | measured |
| review_time | 2,609 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-27T18:00:55Z | measured |
| session_end | 2026-12-27T18:23:31Z | measured |
| pr_opened | 1,417 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 3 | 778 | — | — | 9 |
| planning | 17 | 19910 | 0 | 19910 | 307 |
| review | 147 | 131209 | 0 | 131209 | 4380 |
| correction | 24 | 11187 | 0 | 11187 | 1978 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 778
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 778 | 9 |
| planning | 106 | 100603 | 2433 |
| implementation | 82 | 61703 | 4232 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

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
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 27m 21s |
| code 2 | unavailable | 12m 33s |
| security 1 | unavailable | 1m 28s |
| security 2 | unavailable | 2m 07s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 354 | measured |
| tokens.cache_write | 1,570,222 | measured |
| tokens.cache_read | 21,959,557 | measured |
| tokens.output | 155,942 | measured |
| calls | 174 | measured |
| agent_time | 2,612 | measured |
| agent_effort | 5,675 | partial |
| uncertain_effort | 260 | measured |
| measuring_time | 0 | measured |
| waiting_time | 340 | measured |
| prompts | 7 | measured |
| compactions | 0 | measured |
| review_time | 2,609 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-27T18:00:55Z | measured |
| session_end | 2026-12-27T18:23:31Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 3 | 778 | — | — | 9 |
| planning | 17 | 19910 | 0 | 19910 | 307 |
| review | 147 | 131209 | 0 | 131209 | 4380 |
| correction | 7 | 4045 | 0 | 4045 | 899 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 778
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 778 | 9 |
| planning | 106 | 100603 | 2433 |
| implementation | 65 | 54561 | 3153 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1152-speed-test-ratio

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| testing 1 | unavailable | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 warning, 2 nit | 0 | completed |
| code 2 | 2 nit | 0 | completed |
| code 3 | 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| testing 1 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| testing 1 | 6 | 0 | 0 | 6 | none |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 11,776 | 2m 33s |
| code 2 | 8,377 | 3m 42s |
| code 3 | 5,927 | 1m 39s |
| security 1 | 5,394 | 1m 43s |
| security 2 | 1,177 | 1m 33s |
| security 3 | 1,074 | 1m 23s |
| testing 1 | 17,723 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 478 | measured |
| tokens.cache_write | 795,457 | measured |
| tokens.cache_read | 36,485,932 | measured |
| tokens.output | 122,062 | measured |
| calls | 238 | measured |
| agent_time | 5,434 | measured |
| agent_effort | 5,994 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 0 | measured |
| prompts | 1 | measured |
| compactions | 0 | measured |
| review_time | 753 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-19T18:19:41Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 52 | 19792 | — | — | 1671 |
| planning | 45 | 22027 | 0 | 22027 | 543 |
| review | 105 | 67285 | 51448 | 15837 | 1084 |
| verification | 10 | 4502 | 0 | 4502 | 548 |
| correction | 26 | 8456 | 0 | 8456 | 2035 |

- Attributed: 84% of output tokens (42% recorded, 42% inferred)
- Unattributed: no-evidence-after-review 574, no-step-event 231, pass-findings-not-recorded 18,987
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 231 | 5 |
| planning | 236 | 121831 | 5876 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

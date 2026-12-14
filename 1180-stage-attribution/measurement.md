# Measurement: 1180-stage-attribution

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 2 blocker, 12 major, 11 minor | 1 | unsatisfied |
| plan 2 | 1 blocker, 13 major, 11 minor | 4 | unsatisfied |
| plan 3 | 1 blocker, 3 major, 3 minor | unavailable | unsatisfied |
| plan 4 | 2 major, 4 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | 27,552 | unavailable |
| plan 2 | 16,570 | unavailable |
| plan 3 | 25,982 | unavailable |
| plan 4 | 19,194 | unavailable |
| testing 1 | 17,842 | unavailable |
| testing 2 | 7,056 | unavailable |
| testing 3 | 21,631 | unavailable |
| testing 4 | 20,271 | unavailable |
| testing 5 | 10,157 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 908 | measured |
| tokens.cache_write | 1,828,119 | measured |
| tokens.cache_read | 80,547,273 | measured |
| tokens.output | 395,014 | measured |
| calls | 439 | measured |
| agent_time | 6,397 | measured |
| measuring_time | 100 | measured |
| waiting_time | 1,518 | measured |
| prompts | 4 | measured |
| compactions | 2 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-14T13:05:02Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 3 | 450 | — | — | 15 |
| planning | 242 | 195229 | 0 | 195229 | 5732 |
| verification | 35 | 33080 | 0 | 33080 | 515 |
| review | 159 | 166255 | 166255 | 0 | 2576 |

- Attributed: 100% of output tokens (42% recorded, 58% inferred)
- Unattributed: no-step-event 450
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 450 | 15 |
| planning | 436 | 394564 | 8823 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

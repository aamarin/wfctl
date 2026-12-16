# Measurement: 1121-keep-review-commits

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | asked | changed input |
| plan 5 | asked | changed input |
| plan 6 | correction | changed input |
| plan 7 | correction | changed input |
| plan 8 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 2 blocker, 7 major, 5 minor | unavailable | unsatisfied |
| plan 2 | 2 blocker, 3 major, 7 minor | unavailable | unsatisfied |
| plan 3 | 4 major, 11 minor | unavailable | satisfied |
| plan 4 | 2 major, 11 minor | 4 | satisfied |
| plan 5 | 2 major, 17 minor | unavailable | satisfied |
| plan 6 | 1 major, 10 minor | unavailable | satisfied |
| plan 7 | 2 major, 5 minor | unavailable | satisfied |
| plan 8 | 1 major, 9 minor | unavailable | satisfied |

- Verify runs: 1, of which 0 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |
| plan 6 | unavailable | unavailable |
| plan 7 | unavailable | unavailable |
| plan 8 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,056 | measured |
| tokens.cache_write | 5,190,162 | measured |
| tokens.cache_read | 81,568,877 | measured |
| tokens.output | 893,654 | measured |
| calls | 496 | measured |
| agent_time | 8,600 | measured |
| agent_effort | 12,883 | partial |
| uncertain_effort | 117 | measured |
| measuring_time | 0 | measured |
| waiting_time | 9,236 | measured |
| prompts | 42 | measured |
| compactions | 5 | measured |
| review_time | 0 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-15T14:57:07Z | measured |
| session_end | 2026-12-15T18:54:17Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 489 | — | — | 5 |
| planning | 150 | 186040 | 0 | 186040 | 2664 |
| review | 166 | 386332 | 0 | 386332 | 3341 |
| correction | 140 | 226854 | 0 | 226854 | 4489 |
| implementation | 38 | 93939 | 0 | 93939 | 2143 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 489
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 489 | 5 |
| planning | 456 | 799226 | 10494 |
| implementation | 38 | 93939 | 2143 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

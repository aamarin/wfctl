# Measurement: 1190-plan-review-gaps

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
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 6 warning, 5 nit | 0 | completed |
| code 2 | 3 warning, 1 nit | 2 | completed |
| code 3 | 1 warning, 4 nit | 5 | completed |
| code 4 | 1 warning, 3 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | 1 low | unavailable | completed |
| plan 1 | 3 blocker, 15 major, 4 minor | 0 | unsatisfied |
| plan 2 | 8 major, 4 minor | unavailable | satisfied |
| plan 3 | 1 blocker, 6 major, 4 minor | 2 | unsatisfied |
| plan 4 | 1 minor | unavailable | satisfied |
| plan 5 | 2 major, 4 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | 1 | 0 | 48 | 0 | 1 applied |
| plan 5 | 6 | 0 | 52 | 0 | 6 applied |

- Verify runs: 11, of which 7 passed
- Sign-offs: 2
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 4m 30s |
| code 2 | unavailable | 3m 01s |
| code 3 | unavailable | 2m 33s |
| code 4 | unavailable | 1m 47s |
| security 1 | unavailable | 2m 05s |
| security 2 | unavailable | 1m 25s |
| security 3 | unavailable | 1m 46s |
| security 4 | unavailable | 2m 21s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,622 | measured |
| tokens.cache_write | 8,024,132 | measured |
| tokens.cache_read | 141,116,941 | measured |
| tokens.output | 1,172,195 | measured |
| calls | 782 | measured |
| agent_time | 17,875 | measured |
| agent_effort | 21,891 | partial |
| uncertain_effort | 258 | measured |
| measuring_time | 0 | measured |
| waiting_time | 58,334 | measured |
| prompts | 96 | measured |
| compactions | 10 | measured |
| review_time | 1,168 | measured |
| restarts | 2 | measured |
| session_start | 2026-12-15T14:57:11Z | measured |
| session_end | 2026-12-16T12:27:20Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 20 | 15652 | — | — | 1159 |
| planning | 144 | 160648 | 0 | 160648 | 2593 |
| review | 240 | 415348 | 0 | 415348 | 4182 |
| correction | 189 | 277762 | 0 | 277762 | 7386 |
| implementation | 189 | 302785 | 0 | 302785 | 6200 |

- Attributed: 99% of output tokens (0% recorded, 99% inferred)
- Unattributed: no-evidence-after-review 15,138, no-step-event 514
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 514 | 3 |
| planning | 546 | 799956 | 13643 |
| implementation | 209 | 352438 | 6643 |
| review | 25 | 19287 | 1231 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

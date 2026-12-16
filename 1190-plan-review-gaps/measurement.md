# Measurement: 1190-plan-review-gaps

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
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

- Verify runs: 3, of which 0 passed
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

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 950 | measured |
| tokens.cache_write | 4,783,580 | measured |
| tokens.cache_read | 80,905,609 | measured |
| tokens.output | 733,158 | measured |
| calls | 451 | measured |
| agent_time | 8,680 | measured |
| agent_effort | 11,750 | partial |
| uncertain_effort | 217 | measured |
| measuring_time | 0 | measured |
| waiting_time | 24,187 | measured |
| prompts | 52 | measured |
| compactions | 6 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T14:57:11Z | measured |
| session_end | 2026-12-15T20:20:44Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 514 | — | — | 3 |
| planning | 130 | 153556 | 0 | 153556 | 1463 |
| review | 130 | 301149 | 0 | 301149 | 3012 |
| correction | 121 | 187671 | 0 | 187671 | 5711 |
| implementation | 68 | 90268 | 0 | 90268 | 1345 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 514
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 514 | 3 |
| planning | 361 | 592723 | 9743 |
| implementation | 88 | 139921 | 1788 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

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

- Verify runs: 7, of which 3 passed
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
| tokens.input | 1,190 | measured |
| tokens.cache_write | 5,880,381 | measured |
| tokens.cache_read | 107,851,323 | measured |
| tokens.output | 943,855 | measured |
| calls | 568 | measured |
| agent_time | 12,758 | measured |
| agent_effort | 15,828 | partial |
| uncertain_effort | 217 | measured |
| measuring_time | 0 | measured |
| waiting_time | 29,435 | measured |
| prompts | 69 | measured |
| compactions | 9 | measured |
| review_time | 0 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T14:57:11Z | measured |
| session_end | 2026-12-16T03:22:15Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 514 | — | — | 3 |
| planning | 130 | 153556 | 0 | 153556 | 1463 |
| review | 130 | 301149 | 0 | 301149 | 3012 |
| correction | 121 | 187671 | 0 | 187671 | 5711 |
| implementation | 185 | 300965 | 0 | 300965 | 5370 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 514
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 514 | 3 |
| planning | 361 | 592723 | 9743 |
| implementation | 205 | 350618 | 5813 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

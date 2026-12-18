# Measurement: 1183-acceptance-driven-scope

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |
| plan 6 | unavailable | changed input |
| plan 7 | unavailable | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 5 blocker, 16 major, 3 minor | 8 | unsatisfied |
| plan 2 | 7 major, 3 minor | 8 | satisfied |
| plan 3 | 5 major, 6 minor | 7 | satisfied |
| plan 4 | 1 major, 4 minor | 2 | satisfied |
| plan 5 | 2 major, 2 minor | 2 | satisfied |
| plan 6 | 1 major, 5 minor | unavailable | satisfied |
| plan 7 | 7 major, 7 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 5 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 6 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 7 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 1 | 9 | 0 | 51 | 0 | 9 applied |
| testing 2 | 1 | 0 | 60 | 1 | none |

- Verify runs: 16, of which 12 passed
- Sign-offs: 2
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
| testing 1 | 26,838 | unavailable |
| testing 2 | 20,549 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 4,930 | measured |
| tokens.cache_write | 16,344,800 | measured |
| tokens.cache_read | 384,553,255 | measured |
| tokens.output | 2,281,926 | measured |
| calls | 2,396 | measured |
| agent_time | 32,710 | measured |
| agent_effort | 37,402 | partial |
| uncertain_effort | 58 | measured |
| measuring_time | 105 | measured |
| waiting_time | 148,975 | measured |
| prompts | 263 | measured |
| compactions | 14 | measured |
| review_time | 0 | measured |
| restarts | 24 | measured |
| session_start | 2026-12-15T14:56:52Z | measured |
| session_end | 2026-12-18T10:57:39Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 535 | — | — | 5 |
| planning | 250 | 342633 | 0 | 342633 | 5303 |
| review | 267 | 413064 | 47387 | 365677 | 3825 |
| correction | 69 | 91812 | 0 | 91812 | 2225 |
| implementation | 1762 | 1370827 | 0 | 1370827 | 24119 |
| verification | 46 | 63055 | 0 | 63055 | 775 |

- Attributed: 100% of output tokens (2% recorded, 98% inferred)
- Unattributed: no-step-event 535
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 535 | 5 |
| planning | 536 | 755687 | 10609 |
| implementation | 1858 | 1525704 | 25638 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

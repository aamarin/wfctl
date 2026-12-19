# Measurement: 434-briefing-length

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 7 major, 3 minor | 1 | satisfied |
| plan 2 | 3 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | unrecorded |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 10 | 0 | 0 | 3 | 6 applied, 1 rejected |
| plan 2 | 3 | 1 | 9 | 3 | none |
| testing 1 | 5 | 0 | 0 | 1 | 3 applied, 1 rejected |
| testing 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| testing 3 | 1 | 1 | 4 | 1 | none |

- Verify runs: 2, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | 41,263 | unavailable |
| plan 2 | 41,263 | unavailable |
| testing 1 | 16,285 | unavailable |
| testing 2 | 16,285 | unavailable |
| testing 3 | 16,285 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,164 | measured |
| tokens.cache_write | 1,617,695 | measured |
| tokens.cache_read | 94,109,263 | measured |
| tokens.output | 391,496 | measured |
| calls | 564 | measured |
| agent_time | 6,097 | measured |
| agent_effort | 7,528 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 9,171 | measured |
| prompts | 22 | measured |
| compactions | 1 | measured |
| review_time | 0 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-18T21:14:11Z | measured |
| session_end | 2026-12-19T02:13:52Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 6 | 2300 | — | — | 162 |
| planning | 107 | 68098 | 0 | 68098 | 850 |
| verification | 35 | 22925 | 0 | 22925 | 408 |
| review | 52 | 57548 | 57548 | 0 | 1409 |
| correction | 43 | 28342 | 0 | 28342 | 674 |
| implementation | 321 | 212283 | 0 | 212283 | 3750 |

- Attributed: 99% of output tokens (15% recorded, 85% inferred)
- Unattributed: no-step-event 171, pass-findings-not-recorded 2,129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 171 | 6 |
| planning | 207 | 156291 | 3093 |
| implementation | 355 | 235034 | 4154 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

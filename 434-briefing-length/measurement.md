# Measurement: 434-briefing-length

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 4 nit | unavailable | completed |
| security 1 | none | unavailable | completed |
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

- Verify runs: 11, of which 7 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 15,695 | 4m 26s |
| security 1 | 5,886 | 1m 53s |
| plan 1 | 41,263 | unavailable |
| plan 2 | 41,263 | unavailable |
| testing 1 | 16,285 | unavailable |
| testing 2 | 16,285 | unavailable |
| testing 3 | 16,285 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,554 | measured |
| tokens.cache_write | 2,360,306 | measured |
| tokens.cache_read | 123,882,147 | measured |
| tokens.output | 510,878 | measured |
| calls | 757 | measured |
| agent_time | 8,397 | measured |
| agent_effort | 10,168 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 45,441 | measured |
| prompts | 27 | measured |
| compactions | 1 | measured |
| review_time | 379 | measured |
| restarts | 4 | measured |
| session_start | 2026-12-18T21:14:11Z | measured |
| session_end | 2026-12-19T02:13:52Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 8 | 2599 | — | — | 171 |
| planning | 107 | 68098 | 0 | 68098 | 850 |
| verification | 53 | 39857 | 0 | 39857 | 673 |
| review | 103 | 81879 | 79129 | 2750 | 1856 |
| correction | 43 | 28342 | 0 | 28342 | 674 |
| implementation | 443 | 290103 | 0 | 290103 | 5574 |

- Attributed: 99% of output tokens (15% recorded, 84% inferred)
- Unattributed: no-evidence-after-review 299, no-step-event 171, pass-findings-not-recorded 2,129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 171 | 6 |
| planning | 207 | 156291 | 3093 |
| implementation | 548 | 354416 | 6699 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

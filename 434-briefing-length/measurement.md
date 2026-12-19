# Measurement: 434-briefing-length

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | unavailable | after a sign-off |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 4 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | signed off by a person |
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

- Verify runs: 18, of which 13 passed
- Sign-offs: 3
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-19T14:09:04Z | 1 | 1 | One targeted round on 30389fb and f5e298d, the PR-line fix that the full-verify gate also reads | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 15,695 | 4m 26s |
| code 2 | 11,339 | 3m 58s |
| security 1 | 5,886 | 1m 53s |
| security 2 | 7,143 | 2m 33s |
| security 3 | unavailable | unavailable |
| plan 1 | 41,263 | unavailable |
| plan 2 | 41,263 | unavailable |
| testing 1 | 16,285 | unavailable |
| testing 2 | 16,285 | unavailable |
| testing 3 | 16,285 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,026 | measured |
| tokens.cache_write | 3,438,808 | measured |
| tokens.cache_read | 159,492,396 | measured |
| tokens.output | 629,340 | measured |
| calls | 989 | measured |
| agent_time | 11,023 | measured |
| agent_effort | 13,133 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 5 | measured |
| waiting_time | 70,907 | measured |
| prompts | 59 | measured |
| compactions | 1 | measured |
| review_time | 770 | partial |
| restarts | 6 | measured |
| session_start | 2026-12-18T21:14:11Z | measured |
| session_end | 2026-12-19T16:52:54Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 92 | 33288 | — | — | 954 |
| planning | 107 | 68098 | 0 | 68098 | 850 |
| verification | 74 | 56846 | 0 | 56846 | 860 |
| review | 137 | 104507 | 97611 | 6896 | 2569 |
| correction | 108 | 66110 | 0 | 66110 | 1629 |
| implementation | 471 | 300491 | 0 | 300491 | 5789 |

- Attributed: 95% of output tokens (16% recorded, 79% inferred)
- Unattributed: conflicting-evidence 6,555, no-evidence-after-review 21,150, no-step-event 171, pass-findings-not-recorded 2,129, run-never-completed 3,283
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 171 | 6 |
| planning | 207 | 156291 | 3093 |
| implementation | 780 | 472878 | 9552 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

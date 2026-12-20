# Measurement: 1329-hidden-outstanding-work

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 nit | 0 | completed |
| code 2 | none | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| testing 1 | 6 | 0 | 0 | 5 | 1 applied |
| testing 2 | 5 | 5 | 1 | 1 | 4 applied |

- Verify runs: 3, of which 3 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 11,285 | 4m 30s |
| code 2 | 3,475 | 1m 38s |
| security 1 | 4,552 | 1m 45s |
| security 2 | 2,804 | 1m 21s |
| testing 1 | 19,241 | unavailable |
| testing 2 | 9,530 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 532 | measured |
| tokens.cache_write | 901,413 | measured |
| tokens.cache_read | 31,298,682 | measured |
| tokens.output | 122,956 | measured |
| calls | 260 | measured |
| agent_time | 2,162 | measured |
| agent_effort | 2,979 | partial |
| uncertain_effort | 4 | measured |
| measuring_time | 10 | measured |
| waiting_time | 24,892 | measured |
| prompts | 13 | measured |
| compactions | 0 | measured |
| review_time | 554 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-20T04:36:13Z | measured |
| session_end | 2026-12-20T05:36:13Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 97 | 29412 | — | — | 1042 |
| planning | 35 | 18838 | 0 | 18838 | 267 |
| review | 104 | 57827 | 50887 | 6940 | 1216 |
| verification | 15 | 13694 | 0 | 13694 | 257 |
| correction | 9 | 3185 | 0 | 3185 | 65 |

- Attributed: 76% of output tokens (41% recorded, 35% inferred)
- Unattributed: no-evidence-after-review 21,272, no-step-event 145, pass-findings-not-recorded 7,995
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 145 | 8 |
| planning | 192 | 107228 | 2412 |
| implementation | 66 | 15583 | 427 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1367-testing-review-before-code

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
| security 4 | unavailable | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |
| plan 6 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 6 warning, 9 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | 1 | completed |
| code 3 | 2 warning, 3 nit | unavailable | completed |
| code 4 | 3 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | 1 low | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 | 1 blocker, 7 major, 7 minor | 0 | unsatisfied |
| plan 2 | 5 major, 9 minor | 5 | satisfied |
| plan 3 | 2 major, 12 minor | 5 | satisfied |
| plan 4 | 2 major, 12 minor | 5 | satisfied |
| plan 5 | 1 major, 6 minor | 4 | satisfied |
| plan 6 | 5 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 15 | 0 | 0 | 7 | 8 applied |
| plan 2 | 14 | 7 | 8 | 9 | 5 applied |
| plan 3 | 14 | 9 | 13 | 12 | 2 applied |
| plan 4 | 14 | 9 | 18 | 1 | 13 applied |
| plan 5 | 7 | 1 | 31 | 6 | 1 applied |
| plan 6 | 5 | 1 | 37 | 5 | none |

- Verify runs: 8, of which 7 passed
- Sign-offs: 1
- PR: 1,430

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 6m 24s |
| code 2 | unavailable | 3m 08s |
| code 3 | unavailable | 2m 03s |
| code 4 | unavailable | 2m 52s |
| security 1 | unavailable | 2m 36s |
| security 2 | unavailable | 1m 20s |
| security 3 | unavailable | 1m 35s |
| security 4 | unavailable | 2m 31s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |
| plan 6 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,446 | measured |
| tokens.cache_write | 7,775,480 | measured |
| tokens.cache_read | 113,129,625 | measured |
| tokens.output | 841,214 | measured |
| calls | 695 | measured |
| agent_time | 9,511 | measured |
| agent_effort | 13,010 | partial |
| uncertain_effort | 494 | measured |
| measuring_time | 0 | measured |
| waiting_time | 23,797 | measured |
| prompts | 52 | measured |
| compactions | 6 | measured |
| review_time | 1,349 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-28T01:05:01Z | measured |
| session_end | 2026-12-28T11:49:52Z | measured |
| pr_opened | 1,430 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 47 | 49783 | — | — | 799 |
| planning | 101 | 144345 | 0 | 144345 | 1405 |
| correction | 162 | 194484 | 0 | 194484 | 5806 |
| review | 335 | 386508 | 0 | 386508 | 3428 |
| implementation | 50 | 66094 | 0 | 66094 | 1245 |

- Attributed: 94% of output tokens (0% recorded, 94% inferred)
- Unattributed: conflicting-evidence 30,165, no-evidence-after-review 19,005, no-step-event 613
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 613 | 7 |
| planning | 322 | 482498 | 4440 |
| implementation | 346 | 335723 | 7916 |
| review | 25 | 22380 | 320 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

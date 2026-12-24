# Measurement: 1346-engineering-judgment

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | last run unfinished |
| code 3 | correction | last run unfinished |
| security 1 | first | first |
| security 2 | correction | last run unfinished |
| security 3 | correction | last run unfinished |
| security 4 | correction | last run unfinished |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | unavailable | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 9 warning, 5 nit | 3 | replaced by a later run |
| code 2 | 1 blocker, 11 warning, 4 nit | 3 | replaced by a later run |
| code 3 | 4 warning, 11 nit | unavailable | open at the cutoff |
| security 1 | 2 medium, 3 low | 1 | replaced by a later run |
| security 2 | 3 low | 3 | replaced by a later run |
| security 3 | 4 low, 1 medium | 3 | replaced by a later run |
| security 4 | 3 low, 1 medium | unavailable | open at the cutoff |
| plan 1 | 3 blocker, 12 major, 3 minor | 0 | unsatisfied |
| plan 2 | 7 major, 4 minor | 5 | satisfied |
| plan 3 | 9 major, 9 minor | 15 | satisfied |
| plan 4 | 2 major, 2 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 18 | 0 | 0 | 0 | 18 applied |
| plan 2 | 11 | 0 | 18 | 0 | 11 applied |
| plan 3 | 18 | 0 | 29 | 9 | 9 applied |
| plan 4 | 4 | 0 | 47 | 2 | 2 applied |

- Verify runs: 12, of which 12 passed
- Sign-offs: 1
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | unavailable |
| code 2 | unavailable | unavailable |
| code 3 | unavailable | unavailable |
| security 1 | unavailable | unavailable |
| security 2 | unavailable | unavailable |
| security 3 | unavailable | unavailable |
| security 4 | unavailable | unavailable |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,592 | measured |
| tokens.cache_write | 9,007,202 | measured |
| tokens.cache_read | 123,974,488 | measured |
| tokens.output | 1,046,910 | measured |
| calls | 774 | measured |
| agent_time | 8,786 | measured |
| agent_effort | 12,874 | partial |
| uncertain_effort | 317 | measured |
| measuring_time | 0 | measured |
| waiting_time | 49,642 | measured |
| prompts | 72 | measured |
| compactions | 7 | measured |
| restarts | 5 | measured |
| session_start | 2026-12-23T16:20:21Z | measured |
| session_end | 2026-12-24T04:36:35Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 176 | 233167 | — | — | 4328 |
| planning | 111 | 157363 | 0 | 157363 | 1324 |
| review | 337 | 452198 | 0 | 452198 | 3942 |
| correction | 123 | 156463 | 0 | 156463 | 1520 |
| implementation | 27 | 47719 | 0 | 47719 | 1399 |

- Attributed: 78% of output tokens (0% recorded, 78% inferred)
- Unattributed: no-evidence-after-review 135,969, no-step-event 646, run-never-completed 96,552
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 646 | 6 |
| planning | 354 | 520136 | 4556 |
| implementation | 418 | 526128 | 7951 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- review_time: never-completed
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

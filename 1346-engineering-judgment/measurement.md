# Measurement: 1346-engineering-judgment

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | last run unfinished |
| code 3 | correction | last run unfinished |
| code 4 | correction | last run unfinished |
| code 5 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | last run unfinished |
| security 3 | correction | last run unfinished |
| security 4 | correction | last run unfinished |
| security 5 | correction | last run unfinished |
| security 6 | changed-input | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | unavailable | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 9 warning, 5 nit | 3 | replaced by a later run |
| code 2 | 1 blocker, 11 warning, 4 nit | 3 | replaced by a later run |
| code 3 | 4 warning, 11 nit | unavailable | replaced by a later run |
| code 4 | 5 warning, 4 nit | 4 | completed |
| code 5 | 3 nit | unavailable | completed |
| security 1 | 2 medium, 3 low | 1 | replaced by a later run |
| security 2 | 3 low | 3 | replaced by a later run |
| security 3 | 4 low, 1 medium | 3 | replaced by a later run |
| security 4 | 3 low, 1 medium | 3 | replaced by a later run |
| security 5 | 1 low | unavailable | completed |
| security 6 | none | unavailable | completed |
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

- Verify runs: 20, of which 19 passed
- Sign-offs: 4
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-24T14:34:52Z | 1 | 1 | Security hasn't reviewed the fixes since its last round | prompt |
| 2026-12-24T15:10:36Z | 1 | 1 | Review the reworked ask-or-fix order | prompt |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | unavailable |
| code 2 | unavailable | unavailable |
| code 3 | unavailable | unavailable |
| code 4 | unavailable | 3m 32s |
| code 5 | unavailable | 1m 50s |
| security 1 | unavailable | unavailable |
| security 2 | unavailable | unavailable |
| security 3 | unavailable | unavailable |
| security 4 | unavailable | unavailable |
| security 5 | unavailable | 2m 29s |
| security 6 | unavailable | 3m 09s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,440 | measured |
| tokens.cache_write | 12,198,727 | measured |
| tokens.cache_read | 194,182,080 | measured |
| tokens.output | 1,409,840 | measured |
| calls | 1,189 | measured |
| agent_time | 17,335 | measured |
| agent_effort | 22,198 | partial |
| uncertain_effort | 347 | measured |
| measuring_time | 0 | measured |
| waiting_time | 64,651 | measured |
| prompts | 138 | measured |
| compactions | 10 | measured |
| review_time | 660 | partial |
| restarts | 9 | measured |
| session_start | 2026-12-23T16:20:21Z | measured |
| session_end | 2026-12-24T16:46:58Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 414 | 445049 | — | — | 10968 |
| planning | 111 | 157363 | 0 | 157363 | 1324 |
| review | 443 | 544741 | 0 | 544741 | 5242 |
| correction | 194 | 214968 | 0 | 214968 | 2697 |
| implementation | 27 | 47719 | 0 | 47719 | 1399 |

- Attributed: 68% of output tokens (0% recorded, 68% inferred)
- Unattributed: no-evidence-after-review 347,851, no-step-event 646, run-never-completed 96,552
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 646 | 6 |
| planning | 437 | 602659 | 6709 |
| implementation | 621 | 703364 | 11226 |
| review | 129 | 103171 | 3689 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

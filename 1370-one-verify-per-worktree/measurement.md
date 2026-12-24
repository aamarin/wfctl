# Measurement: 1370-one-verify-per-worktree

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| plan 1 | first | first |
| plan 2 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| plan 1 | 7 major, 4 minor | 0 | satisfied |
| plan 2 | 3 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | 11 | 0 | 0 | 0 | 11 applied |
| plan 2 | 3 | 0 | 11 | 3 | none |

- Verify runs: 0, of which 0 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 326 | measured |
| tokens.cache_write | 2,107,602 | measured |
| tokens.cache_read | 20,924,478 | measured |
| tokens.output | 206,486 | measured |
| calls | 153 | measured |
| agent_time | 1,044 | measured |
| agent_effort | 1,878 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 58,724 | measured |
| prompts | 19 | measured |
| compactions | 2 | measured |
| review_time | 0 | measured |
| restarts | 1 | measured |
| session_start | 2026-12-22T22:40:07Z | measured |
| session_end | 2026-12-23T15:24:11Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 2 | 786 | — | — | 7 |
| planning | 50 | 74625 | 0 | 74625 | 660 |
| review | 61 | 92502 | 0 | 92502 | 808 |
| correction | 40 | 38573 | 0 | 38573 | 329 |

- Attributed: 100% of output tokens (0% recorded, 100% inferred)
- Unattributed: no-step-event 786
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 786 | 7 |
| planning | 151 | 205700 | 1797 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

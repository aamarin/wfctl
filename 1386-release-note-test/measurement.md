# Measurement: 1386-release-note-test

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |
| security 2 | other | last run unfinished |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | none | unavailable | completed |
| security 1 | none | unavailable | replaced by a later run |
| security 2 | none | unavailable | completed |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: 1,387

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 2m 18s |
| security 1 | unavailable | unavailable |
| security 2 | unavailable | 0m 37s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 170 | measured |
| tokens.cache_write | 774,537 | measured |
| tokens.cache_read | 9,465,057 | measured |
| tokens.output | 49,516 | measured |
| calls | 82 | measured |
| agent_time | 422 | measured |
| agent_effort | 587 | partial |
| uncertain_effort | 77 | measured |
| measuring_time | 0 | measured |
| waiting_time | 776 | measured |
| prompts | 10 | measured |
| compactions | 0 | measured |
| review_time | 175 | partial |
| restarts | 1 | measured |
| session_start | 2026-12-24T12:28:49Z | measured |
| session_end | 2026-12-24T12:48:27Z | measured |
| pr_opened | 1,387 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 33 | 14130 | — | — | 227 |
| planning | 15 | 10322 | 0 | 10322 | 120 |
| review | 34 | 25064 | 0 | 25064 | 203 |

- Attributed: 71% of output tokens (0% recorded, 71% inferred)
- Unattributed: no-evidence-after-review 10,081, no-step-event 678, run-never-completed 3,371
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 678 | 7 |
| planning | 66 | 42791 | 428 |
| implementation | 14 | 6047 | 115 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

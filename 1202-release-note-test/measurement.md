# Measurement: 1202-release-note-test

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| security 1 | first | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | none | unavailable | completed |
| security 1 | none | unavailable | completed |

- Verify runs: 1, of which 1 passed
- Sign-offs: 0
- PR: unavailable

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 0m 52s |
| security 1 | unavailable | 0m 32s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 72 | measured |
| tokens.cache_write | 280,081 | measured |
| tokens.cache_read | 3,646,153 | measured |
| tokens.output | 18,012 | measured |
| calls | 35 | measured |
| agent_time | 1,769 | measured |
| agent_effort | 1,813 | measured |
| uncertain_effort | 0 | measured |
| measuring_time | 0 | measured |
| waiting_time | 37,488 | measured |
| prompts | 3 | measured |
| compactions | 0 | measured |
| review_time | 84 | measured |
| restarts | 0 | measured |
| session_start | 2026-12-15T03:34:21Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 14 | 3043 | — | — | 1643 |
| planning | 8 | 6301 | 0 | 6301 | 61 |
| review | 13 | 8668 | 0 | 8668 | 93 |

- Attributed: 83% of output tokens (0% recorded, 83% inferred)
- Unattributed: no-evidence-after-review 2,579, no-step-event 464
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 464 | 4 |
| planning | 33 | 17548 | 1793 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

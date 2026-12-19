# Measurement: 1267-explanation-research

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | changed-input | new commits |
| code 4 | unavailable | last run unfinished |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | changed-input | new commits |
| security 4 | changed-input | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 3 warning, 4 nit | 0 | completed |
| code 2 | 1 nit | unavailable | completed |
| code 3 | none | unavailable | replaced by a later run |
| code 4 | 3 warning, 1 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |

- Verify runs: 3, of which 3 passed
- Sign-offs: 1
- PR: 1,312

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 21,879 | 7m 23s |
| code 2 | 8,150 | 2m 22s |
| code 3 | unavailable | unavailable |
| code 4 | 11,735 | 4m 34s |
| security 1 | 5,165 | 1m 40s |
| security 2 | 2,651 | 1m 01s |
| security 3 | 2,614 | 1m 02s |
| security 4 | 4,123 | 1m 42s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 730 | measured |
| tokens.cache_write | 1,446,957 | measured |
| tokens.cache_read | 59,830,467 | measured |
| tokens.output | 233,911 | measured |
| calls | 362 | measured |
| agent_time | 4,192 | measured |
| agent_effort | 5,033 | partial |
| uncertain_effort | 1 | measured |
| measuring_time | 19 | measured |
| waiting_time | 53,106 | measured |
| prompts | 30 | measured |
| compactions | 2 | measured |
| review_time | 1,184 | partial |
| restarts | 0 | measured |
| session_start | 2026-12-18T23:25:55Z | measured |
| pr_opened | 1,312 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 52 | 21152 | — | — | 432 |
| planning | 110 | 92177 | 0 | 92177 | 2046 |
| verification | 17 | 14111 | 0 | 14111 | 154 |
| review | 133 | 77138 | 56317 | 20821 | 1754 |
| correction | 50 | 29333 | 0 | 29333 | 472 |

- Attributed: 91% of output tokens (24% recorded, 67% inferred)
- Unattributed: no-evidence-after-review 21,023, no-step-event 129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 129 | 7 |
| planning | 360 | 233782 | 4851 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- session_end: not-recorded
- context_split: not-attributable
- active_effort: not-recorded

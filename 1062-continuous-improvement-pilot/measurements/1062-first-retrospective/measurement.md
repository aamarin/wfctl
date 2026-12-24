# Measurement: 1062-first-retrospective

Left out: 0 review passes and 1 round recorded in the shared spec folder before this branch's first record.

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | other | last run unfinished |
| security 3 | correction | new commits |
| security 4 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 9 warning, 7 nit | 0 | completed |
| code 2 | 1 warning, 3 nit | 0 | completed |
| code 3 | 3 warning, 2 nit | 0 | completed |
| code 4 | 2 nit | unavailable | completed |
| security 1 | none | unavailable | replaced by a later run |
| security 2 | none | 0 | completed |
| security 3 | none | 0 | completed |
| security 4 | none | unavailable | completed |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| testing-review 2 | 0 | 0 | 0 | 0 | none |

- Verify runs: 5, of which 5 passed
- Sign-offs: 1
- PR: unavailable

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-24T12:05:44Z | 3 | opened | The first retrospective is #1062's second PR | terminal |
| 2026-12-24T12:38:52Z | 3 | 1 | Security review of the last correction | terminal |
| 2026-12-24T12:39:05Z | 4 | opened | More review of the first retrospective | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 4m 24s |
| code 2 | unavailable | 3m 02s |
| code 3 | unavailable | 2m 34s |
| code 4 | unavailable | 2m 06s |
| security 1 | unavailable | unavailable |
| security 2 | unavailable | 3m 08s |
| security 3 | unavailable | 1m 51s |
| security 4 | unavailable | 2m 00s |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 654 | measured |
| tokens.cache_write | 3,402,884 | measured |
| tokens.cache_read | 45,137,538 | measured |
| tokens.output | 320,155 | measured |
| calls | 322 | measured |
| agent_time | 4,782 | measured |
| agent_effort | 6,353 | partial |
| uncertain_effort | 137 | measured |
| measuring_time | 0 | measured |
| waiting_time | 392 | measured |
| prompts | 29 | measured |
| compactions | 2 | measured |
| review_time | 1,145 | partial |
| restarts | 1 | measured |
| session_start | 2026-12-24T11:57:31Z | measured |
| session_end | 2026-12-24T13:27:39Z | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 52 | 35458 | — | — | 3629 |
| implementation | 46 | 52612 | 0 | 52612 | 548 |
| review | 200 | 202190 | 0 | 202190 | 1730 |
| correction | 24 | 29895 | 0 | 29895 | 298 |

- Attributed: 89% of output tokens (0% recorded, 89% inferred)
- Unattributed: no-evidence-after-review 28,127, no-step-event 918, run-never-completed 6,413
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 918 | 8 |
| implementation | 276 | 287600 | 2591 |
| review | 27 | 20744 | 2928 |
| complete | 17 | 10893 | 678 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- pr_opened: no-open-pr-found
- context_split: not-attributable
- active_effort: not-recorded

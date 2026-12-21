# Measurement: 1267-communication-architecture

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
| plan 1 | unavailable | first |
| testing 1 | unavailable | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 1 nit | 0 | completed |
| code 2 | 1 nit | unavailable | completed |
| code 3 | none | unavailable | replaced by a later run |
| code 4 | 1 nit, 3 warning | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | unrecorded |

- Verify runs: 8, of which 8 passed
- Sign-offs: 2
- PR: 1,312

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T22:14:35Z | 1 | 1 | One independent review of the seven #1267 scan commits after the 822da279 rewrite. Docs only, but the scan is public and makes many factual claims. | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 35,451 | 3m 42s |
| code 2 | 8,150 | 2m 22s |
| code 3 | unavailable | unavailable |
| code 4 | 11,735 | 4m 34s |
| security 1 | 11,422 | unavailable |
| security 2 | 2,651 | 1m 01s |
| security 3 | 2,614 | 1m 02s |
| security 4 | 4,123 | 1m 42s |
| plan 1 | 6,582 | unavailable |
| testing 1 | 9,982 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 3,648 | measured |
| tokens.cache_write | 5,546,056 | measured |
| tokens.cache_read | 276,650,876 | measured |
| tokens.output | 1,247,287 | measured |
| calls | 1,799 | measured |
| agent_time | 16,093 | measured |
| agent_effort | 18,076 | partial |
| uncertain_effort | 127 | measured |
| measuring_time | 26 | measured |
| waiting_time | 167,781 | measured |
| prompts | 216 | measured |
| compactions | 3 | measured |
| review_time | 863 | partial |
| restarts | 6 | measured |
| session_start | 2026-12-18T23:25:55Z | measured |
| session_end | 2026-12-21T18:44:56Z | measured |
| pr_opened | 1,312 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 1378 | 965176 | — | — | 12355 |
| planning | 110 | 92177 | 0 | 92177 | 2046 |
| verification | 41 | 42555 | 0 | 42555 | 388 |
| review | 208 | 110670 | 92710 | 17960 | 1851 |
| correction | 62 | 36709 | 0 | 36709 | 553 |

- Attributed: 23% of output tokens (7% recorded, 15% inferred)
- Unattributed: no-evidence-after-review 965,047, no-step-event 129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 129 | 7 |
| planning | 377 | 239138 | 4931 |
| implementation | 1420 | 1008020 | 12255 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

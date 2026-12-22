# Measurement: 1267-communication-architecture

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | changed-input | after a sign-off |
| code 3 | correction | new commits |
| code 4 | unavailable | new commits |
| security 1 | first | first |
| security 2 | changed-input | after a sign-off |
| security 3 | changed-input | new commits |
| security 4 | changed-input | new commits |
| plan 1 | unavailable | first |
| testing 1 | unavailable | first |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 5 warning, 1 nit | 0 | completed |
| code 2 | 2 warning, 1 nit | 0 | completed |
| code 3 | none | unavailable | completed |
| code 4 | 1 nit, 3 warning | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | 1 low | unavailable | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | completed |
| plan 1 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | unrecorded |

- Verify runs: 9, of which 9 passed
- Sign-offs: 3
- PR: 1,356

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-21T22:14:35Z | 1 | 1 | One independent review of the seven #1267 scan commits after the 822da279 rewrite. Docs only, but the scan is public and makes many factual claims. | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 35,451 | 3m 42s |
| code 2 | 19,818 | 3m 27s |
| code 3 | 4,986 | 1m 48s |
| code 4 | 11,735 | 4m 34s |
| security 1 | 11,422 | unavailable |
| security 2 | 10,437 | unavailable |
| security 3 | 2,614 | 1m 02s |
| security 4 | 4,123 | 1m 42s |
| plan 1 | 6,582 | unavailable |
| testing 1 | 9,982 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 4,444 | measured |
| tokens.cache_write | 6,701,128 | measured |
| tokens.cache_read | 331,199,254 | measured |
| tokens.output | 1,443,377 | measured |
| calls | 2,191 | measured |
| agent_time | 18,990 | measured |
| agent_effort | 21,558 | partial |
| uncertain_effort | 127 | measured |
| measuring_time | 39 | measured |
| waiting_time | 171,222 | measured |
| prompts | 236 | measured |
| compactions | 3 | measured |
| review_time | 975 | partial |
| restarts | 9 | measured |
| session_start | 2026-12-18T23:25:55Z | measured |
| session_end | 2026-12-22T01:05:25Z | measured |
| pr_opened | 1,356 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 1723 | 1135119 | — | — | 15206 |
| planning | 110 | 92177 | 0 | 92177 | 2046 |
| verification | 52 | 53969 | 0 | 53969 | 502 |
| review | 272 | 138010 | 117150 | 20860 | 2431 |
| correction | 34 | 24102 | 0 | 24102 | 297 |

- Attributed: 21% of output tokens (8% recorded, 13% inferred)
- Unattributed: no-evidence-after-review 1,134,990, no-step-event 129
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 129 | 7 |
| planning | 377 | 239138 | 4931 |
| implementation | 1581 | 1088865 | 13449 |
| complete | 155 | 76951 | 1440 |
| review | 76 | 38294 | 655 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

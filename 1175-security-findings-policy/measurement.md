# Measurement: 1175-security-findings-policy

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | unavailable | after a sign-off |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | correction | after a sign-off |
| security 6 | correction | new commits |
| security 7 | correction | new commits |
| security 8 | correction | new commits |
| security 9 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | changed-input | changed input |
| plan 6 | correction | changed input |
| plan 7 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 10 warning, 7 nit, 1 blocker | unavailable | completed |
| code 2 | 7 warning, 4 nit, 1 blocker | unavailable | completed |
| code 3 | 5 warning, 5 nit | unavailable | completed |
| code 4 | 4 warning, 7 nit | unavailable | completed |
| security 1 | 2 medium, 2 low | unavailable | completed |
| security 2 | 2 medium, 2 low | unavailable | completed |
| security 3 | 1 medium | unavailable | completed |
| security 4 | 2 low | unavailable | completed |
| security 5 | 2 medium, 2 low | 1 | completed |
| security 6 | 6 low | unavailable | completed |
| security 7 | 5 low | unavailable | completed |
| security 8 | 5 low | unavailable | completed |
| security 9 | 2 low | unavailable | completed |
| plan 1 | 4 blocker, 14 major, 7 minor | unavailable | unsatisfied |
| plan 2 | 2 blocker, 5 major, 17 minor | 6 | unsatisfied |
| plan 3 | 1 blocker, 4 major, 14 minor | 5 | unsatisfied |
| plan 4 | 1 blocker, 9 major, 10 minor | unavailable | unsatisfied |
| plan 5 | 1 major, 4 minor | 2 | satisfied |
| plan 6 | 2 minor | 2 | satisfied |
| plan 7 | 2 minor | unavailable | satisfied |

- Verify runs: 22, of which 18 passed
- Sign-offs: 5
- PR: 1,263

### More review

| Approved | Delivery | Rounds added | Reason | How |
| --- | --- | --- | --- | --- |
| 2026-12-16T16:21:39Z | 1 | 1 | Review the final #1175 changes and the merge with main | terminal |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 7m 17s |
| code 2 | unavailable | 6m 06s |
| code 3 | unavailable | 4m 10s |
| code 4 | unavailable | 8m 30s |
| security 1 | unavailable | 4m 16s |
| security 2 | unavailable | 4m 40s |
| security 3 | unavailable | 4m 16s |
| security 4 | unavailable | 4m 32s |
| security 5 | unavailable | 5m 32s |
| security 6 | unavailable | 7m 23s |
| security 7 | unavailable | 8m 08s |
| security 8 | unavailable | 9m 07s |
| security 9 | unavailable | 11m 30s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |
| plan 6 | unavailable | unavailable |
| plan 7 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 3,926 | measured |
| tokens.cache_write | 19,536,134 | measured |
| tokens.cache_read | 351,767,911 | measured |
| tokens.output | 2,693,601 | measured |
| calls | 1,916 | measured |
| agent_time | 55,908 | measured |
| agent_effort | 74,534 | partial |
| uncertain_effort | 4,311 | measured |
| measuring_time | 0 | measured |
| waiting_time | 73,267 | measured |
| prompts | 187 | measured |
| compactions | 19 | measured |
| review_time | 5,127 | measured |
| restarts | 6 | measured |
| session_start | 2026-12-15T12:55:15Z | measured |
| session_end | 2026-12-17T03:35:48Z | measured |
| pr_opened | 1,263 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 386 | 427698 | — | — | 25607 |
| planning | 202 | 277656 | 0 | 277656 | 2993 |
| correction | 383 | 566944 | 0 | 566944 | 14755 |
| review | 734 | 1100658 | 0 | 1100658 | 20235 |
| implementation | 211 | 320645 | 0 | 320645 | 10045 |

- Attributed: 84% of output tokens (0% recorded, 84% inferred)
- Unattributed: conflicting-evidence 300,467, no-evidence-after-review 126,767, no-step-event 464
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 464 | 5 |
| planning | 438 | 701055 | 6344 |
| implementation | 1410 | 1949296 | 63580 |
| complete | 66 | 42786 | 3706 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1039-plan-review-convergence

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | after a sign-off |
| code 4 | correction | last run unfinished |
| code 5 | correction | new commits |
| code 6 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | after a sign-off |
| security 4 | correction | new commits |
| security 5 | correction | new commits |
| security 6 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |
| plan 6 | unavailable | unavailable |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |
| testing 7 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 3 warning, 1 nit | 0 | completed |
| code 2 | 1 warning | unavailable | completed |
| code 3 | none | unavailable | replaced by a later run |
| code 4 | 1 blocker, 4 warning, 1 nit | 2 | completed |
| code 5 | 5 warning, 3 nit | unavailable | completed |
| code 6 | 2 warning, 6 nit | unavailable | completed |
| security 1 | none | 0 | completed |
| security 2 | none | unavailable | completed |
| security 3 | 1 medium, 1 low | 1 | completed |
| security 4 | 2 low | 2 | completed |
| security 5 | 2 low | unavailable | completed |
| security 6 | 1 low | unavailable | completed |
| plan 1 | 4 blocker, 14 major, 8 minor | 4 | unsatisfied |
| plan 2 | 16 major, 11 minor | 3 | satisfied |
| plan 3 | 6 major, 6 minor | 6 | satisfied |
| plan 4 | 1 blocker, 6 major, 9 minor | 3 | unsatisfied |
| plan 5 | 1 blocker, 1 major, 3 minor | unavailable | unsatisfied |
| plan 6 | unavailable | unavailable | unrecorded |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | finished |
| testing 7 | unavailable | unavailable | unrecorded |

- Verify runs: 14, of which 14 passed
- Sign-offs: 4
- PR: 1,195

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 12,331 | 4m 25s |
| code 2 | 10,470 | 2m 46s |
| code 3 | unavailable | unavailable |
| code 4 | 16,080 | 3m 02s |
| code 5 | unavailable | 2m 37s |
| code 6 | 8,594 | 2m 03s |
| security 1 | 5,873 | 1m 26s |
| security 2 | 3,709 | 1m 20s |
| security 3 | 9,749 | 1m 45s |
| security 4 | 9,058 | 2m 03s |
| security 5 | 10,906 | 2m 33s |
| security 6 | 12,625 | 2m 26s |
| plan 1 | 37,685 | unavailable |
| plan 2 | 23,738 | unavailable |
| plan 3 | 34,235 | unavailable |
| plan 4 | 40,468 | unavailable |
| plan 5 | 42,264 | unavailable |
| plan 6 | 14,437 | unavailable |
| testing 1 | 23,526 | unavailable |
| testing 2 | 14,979 | unavailable |
| testing 3 | 20,990 | unavailable |
| testing 4 | 24,476 | unavailable |
| testing 5 | 15,944 | unavailable |
| testing 6 | 15,969 | unavailable |
| testing 7 | 14,437 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,970 | measured |
| tokens.cache_write | 7,077,927 | measured |
| tokens.cache_read | 221,522,384 | measured |
| tokens.output | 1,183,237 | measured |
| calls | 1,444 | measured |
| agent_time | 18,510 | measured |
| agent_effort | 23,687 | partial |
| uncertain_effort | 90 | measured |
| measuring_time | 174 | measured |
| waiting_time | 69,324 | measured |
| prompts | 107 | measured |
| compactions | 0 | measured |
| review_time | 1,586 | partial |
| restarts | 11 | measured |
| session_start | 2026-12-14T12:33:28Z | measured |
| session_end | 2026-12-15T14:22:05Z | measured |
| pr_opened | 1,195 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 319 | 184159 | — | — | 6852 |
| planning | 323 | 239571 | 0 | 239571 | 3405 |
| verification | 88 | 78547 | 0 | 78547 | 1173 |
| review | 412 | 439675 | 408106 | 31569 | 5749 |
| correction | 159 | 143189 | 0 | 143189 | 4081 |
| implementation | 143 | 98096 | 0 | 98096 | 1741 |

- Attributed: 84% of output tokens (34% recorded, 50% inferred)
- Unattributed: no-activity-evidence 821, no-evidence-after-review 165,925, no-step-event 429, pass-findings-not-recorded 16,451, run-never-completed 533
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 3 | 429 | 17 |
| planning | 692 | 630409 | 12123 |
| implementation | 459 | 296088 | 7184 |
| review | 245 | 214248 | 3213 |
| complete | 45 | 42063 | 464 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

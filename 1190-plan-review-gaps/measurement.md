# Measurement: 1190-plan-review-gaps

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | new commits |
| code 4 | correction | new commits |
| code 5 | correction | after a sign-off |
| code 6 | asked | new commits |
| code 7 | correction | new commits |
| code 8 | asked | after a sign-off |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| security 5 | unavailable | after a sign-off |
| security 6 | unavailable | new commits |
| security 7 | unavailable | new commits |
| security 8 | asked | after a sign-off |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | correction | changed input |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 6 warning, 5 nit | 0 | completed |
| code 2 | 3 warning, 1 nit | 2 | completed |
| code 3 | 1 warning, 4 nit | 5 | completed |
| code 4 | 1 warning, 3 nit | unavailable | completed |
| code 5 | 4 warning, 3 nit | unavailable | completed |
| code 6 | 3 warning, 2 nit | unavailable | completed |
| code 7 | 2 warning, 3 nit | unavailable | completed |
| code 8 | 2 warning, 4 nit | unavailable | completed |
| security 1 | 1 low | 0 | completed |
| security 2 | none | 0 | completed |
| security 3 | 1 low | 1 | completed |
| security 4 | 1 low | unavailable | completed |
| security 5 | 1 medium, 2 low | unavailable | completed |
| security 6 | 1 low | unavailable | completed |
| security 7 | 1 low | unavailable | completed |
| security 8 | 1 low | unavailable | completed |
| plan 1 | 3 blocker, 15 major, 4 minor | 0 | unsatisfied |
| plan 2 | 8 major, 4 minor | unavailable | satisfied |
| plan 3 | 1 blocker, 6 major, 4 minor | 2 | unsatisfied |
| plan 4 | 1 minor | unavailable | satisfied |
| plan 5 | 2 major, 4 minor | unavailable | satisfied |

## Review rounds

| Round | Raised | Repeated | Fixed | Undecided | Decisions |
| --- | --- | --- | --- | --- | --- |
| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 2 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 3 | unavailable | unavailable | unavailable | unavailable | not-recorded |
| plan 4 | 1 | 0 | 48 | 0 | 1 applied |
| plan 5 | 6 | 0 | 52 | 0 | 6 applied |

- Verify runs: 18, of which 14 passed
- Sign-offs: 4
- PR: 1,258

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | unavailable | 4m 30s |
| code 2 | unavailable | 3m 01s |
| code 3 | unavailable | 2m 33s |
| code 4 | unavailable | 1m 47s |
| code 5 | unavailable | 4m 16s |
| code 6 | unavailable | 3m 42s |
| code 7 | unavailable | 2m 56s |
| code 8 | unavailable | 3m 43s |
| security 1 | unavailable | 2m 05s |
| security 2 | unavailable | 1m 25s |
| security 3 | unavailable | 1m 46s |
| security 4 | unavailable | 2m 21s |
| security 5 | unavailable | 8m 35s |
| security 6 | unavailable | 2m 27s |
| security 7 | unavailable | 1m 56s |
| security 8 | unavailable | 2m 58s |
| plan 1 | unavailable | unavailable |
| plan 2 | unavailable | unavailable |
| plan 3 | unavailable | unavailable |
| plan 4 | unavailable | unavailable |
| plan 5 | unavailable | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,502 | measured |
| tokens.cache_write | 12,060,216 | measured |
| tokens.cache_read | 218,829,644 | measured |
| tokens.output | 1,677,294 | measured |
| calls | 1,211 | measured |
| agent_time | 32,216 | measured |
| agent_effort | 37,534 | partial |
| uncertain_effort | 319 | measured |
| measuring_time | 0 | measured |
| waiting_time | 84,101 | measured |
| prompts | 141 | measured |
| compactions | 14 | measured |
| review_time | 3,001 | measured |
| restarts | 3 | measured |
| session_start | 2026-12-15T14:57:11Z | measured |
| session_end | 2026-12-17T01:53:16Z | measured |
| pr_opened | 1,258 | measured |

| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |
| --- | --- | --- | --- | --- | --- |
| unattributed | 146 | 159059 | — | — | 6339 |
| planning | 144 | 160648 | 0 | 160648 | 2593 |
| review | 388 | 572312 | 0 | 572312 | 6616 |
| correction | 344 | 482490 | 0 | 482490 | 15212 |
| implementation | 189 | 302785 | 0 | 302785 | 6200 |

- Attributed: 91% of output tokens (0% recorded, 91% inferred)
- Unattributed: no-evidence-after-review 158,545, no-step-event 514
- Usage collection: measured

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| unknown | 2 | 514 | 3 |
| planning | 546 | 799956 | 13643 |
| implementation | 487 | 670543 | 15936 |
| review | 43 | 32937 | 2729 |
| complete | 133 | 173344 | 4649 |

A recorded stage comes from a record that names the call, such as a review report. An inferred one comes from a rule reading flags and timing. Position is the pipeline step, and stage is what the call was doing. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

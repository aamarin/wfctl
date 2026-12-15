# Measurement: 1180-stage-attribution

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | correction | last run unfinished |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | new commits |
| security 3 | correction | new commits |
| security 4 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | correction | changed input |
| plan 5 | changed-input | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |
| testing 6 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 2 blocker, 3 warning, 4 nit | 0 | completed |
| code 2 | 4 nit, 2 warning | 0 | replaced by a later run |
| code 3 | 4 nit, 1 blocker | unavailable | completed |
| code 4 | 4 warning, 6 nit, 1 blocker | unavailable | signed off by a person |
| security 1 | none | unavailable | completed |
| security 2 | none | 0 | completed |
| security 3 | none | unavailable | completed |
| security 4 | none | unavailable | signed off by a person |
| plan 1 | 2 blocker, 12 major, 11 minor | 1 | unsatisfied |
| plan 2 | 1 blocker, 13 major, 11 minor | 4 | unsatisfied |
| plan 3 | 1 blocker, 3 major, 3 minor | unavailable | unsatisfied |
| plan 4 | 2 major, 4 minor | unavailable | satisfied |
| plan 5 | 3 major, 6 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |
| testing 6 | unavailable | unavailable | finished |

- Verify runs: 13, of which 13 passed
- Sign-offs: 4
- PR: 1,188

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 36,916 | 7m 47s |
| code 2 | 15,047 | unavailable |
| code 3 | 22,892 | 4m 05s |
| code 4 | 41,522 | unavailable |
| security 1 | 12,560 | 3m 04s |
| security 2 | 3,924 | 3m 16s |
| security 3 | 6,148 | 2m 23s |
| security 4 | 7,905 | unavailable |
| plan 1 | 27,552 | unavailable |
| plan 2 | 16,570 | unavailable |
| plan 3 | 25,982 | unavailable |
| plan 4 | 19,194 | unavailable |
| plan 5 | 37,326 | unavailable |
| testing 1 | 17,842 | unavailable |
| testing 2 | 7,056 | unavailable |
| testing 3 | 21,631 | unavailable |
| testing 4 | 20,271 | unavailable |
| testing 5 | 10,157 | unavailable |
| testing 6 | 26,521 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 1,928 | measured |
| tokens.cache_write | 4,299,926 | measured |
| tokens.cache_read | 122,927,773 | measured |
| tokens.output | 638,160 | measured |
| calls | 949 | measured |
| agent_time | 5,340 | measured |
| measuring_time | 6,800 | measured |
| waiting_time | 28,844 | measured |
| prompts | 72 | measured |
| compactions | 3 | measured |
| review_time | 1,235 | partial |
| restarts | 4 | measured |
| session_start | 2026-12-14T13:05:02Z | measured |
| session_end | 2026-12-14T21:55:08Z | measured |
| pr_opened | 1,188 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| review | 849 | 536446 | 10289 |
| verification | 62 | 57466 | 648 |
| correction | 38 | 44248 | 432 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Measurement: 1159-finding-records

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first |
| code 2 | correction | new commits |
| code 3 | asked | after a sign-off |
| code 4 | correction | new commits |
| security 1 | first | first |
| security 2 | correction | last run unfinished |
| security 3 | asked | after a sign-off |
| security 4 | correction | new commits |
| plan 1 | first | first |
| plan 2 | correction | changed input |
| plan 3 | correction | changed input |
| plan 4 | changed-input | changed input |
| plan 5 | correction | changed input |
| testing 1 | unavailable | first |
| testing 2 | unavailable | unavailable |
| testing 3 | unavailable | unavailable |
| testing 4 | unavailable | unavailable |
| testing 5 | unavailable | unavailable |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 blocker, 3 warning, 3 nit | 0 | completed |
| code 2 | 1 warning, 1 nit | 1 | completed |
| code 3 | 1 nit | 0 | completed |
| code 4 | 2 warning, 1 nit | unavailable | completed |
| security 1 | 3 medium, 2 low | 0 | replaced by a later run |
| security 2 | 2 low | 0 | completed |
| security 3 | none | 0 | completed |
| security 4 | 1 low | unavailable | completed |
| plan 1 | 1 blocker, 18 major, 12 minor | 3 | unsatisfied |
| plan 2 | 2 blocker, 16 major, 17 minor | 4 | unsatisfied |
| plan 3 | 3 major, 7 minor | 1 | satisfied |
| plan 4 | 2 blocker, 2 major, 10 minor | 0 | unsatisfied |
| plan 5 | 2 major, 10 minor | unavailable | satisfied |
| testing 1 | unavailable | unavailable | finished |
| testing 2 | unavailable | unavailable | finished |
| testing 3 | unavailable | unavailable | finished |
| testing 4 | unavailable | unavailable | finished |
| testing 5 | unavailable | unavailable | finished |

- Verify runs: 10, of which 10 passed
- Sign-offs: 2
- PR: 1,193

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 47,175 | 5m 40s |
| code 2 | 25,872 | 3m 49s |
| code 3 | unavailable | 3m 17s |
| code 4 | unavailable | 5m 46s |
| security 1 | 56,515 | unavailable |
| security 2 | 35,691 | 4m 44s |
| security 3 | unavailable | 3m 11s |
| security 4 | unavailable | 5m 41s |
| plan 1 | 47,732 | unavailable |
| plan 2 | 47,683 | unavailable |
| plan 3 | 34,328 | unavailable |
| plan 4 | 18,288 | unavailable |
| plan 5 | 13,450 | unavailable |
| testing 1 | 24,629 | unavailable |
| testing 2 | 25,043 | unavailable |
| testing 3 | 18,721 | unavailable |
| testing 4 | 14,981 | unavailable |
| testing 5 | 8,965 | unavailable |

| Figure | Value | How far to trust it |
| --- | --- | --- |
| tokens.input | 2,486 | measured |
| tokens.cache_write | 5,179,212 | measured |
| tokens.cache_read | 190,910,391 | measured |
| tokens.output | 928,634 | measured |
| calls | 1,204 | measured |
| agent_time | 13,884 | measured |
| measuring_time | 2,644 | measured |
| waiting_time | 28,488 | measured |
| prompts | 105 | measured |
| compactions | 2 | measured |
| review_time | 1,928 | partial |
| restarts | 7 | measured |
| session_start | 2026-12-14T12:33:26Z | measured |
| session_end | 2026-12-14T17:55:10Z | measured |
| pr_opened | 1,193 | measured |

| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 410 | 253944 | 7675 |
| verification | 72 | 57207 | 1163 |
| review | 636 | 557958 | 8266 |
| implementation | 40 | 17900 | 987 |
| correction | 46 | 41625 | 413 |

Stages are assigned by rules, and nobody recorded them. Waiting time includes reading, so it's an upper bound on the person's effort.

## Unavailable

- context_split: not-attributable
- active_effort: not-recorded

# Stop hook timing (C49)

20 runs of `wfctl hook auto-continue` after one warm-up, on this worktree's own state
with auto-approve on. Each run let the stop through.

| When | Median | Lowest | Highest |
| --- | --- | --- | --- |
| Before the change, at dfc5e7ad | 56.7 ms | 54.6 ms | 66.1 ms |

The second timing runs both versions in one test repository with a branch ID and
auto-approve on, 40 runs each, taking turns. This worktree's own grant was saved
without a branch ID, so the new version stops before the ID lookup here and a
timing on it would miss the added cost.

| Version | Median | Lowest | Highest |
| --- | --- | --- | --- |
| dfc5e7ad, before the change | 58.7 ms | 55.5 ms | 69.9 ms |
| a6c3ecdf, after the change | 59.6 ms | 55.9 ms | 76.9 ms |

The median rose by 0.9 ms, under the limit of 20 ms.

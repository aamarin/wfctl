# Subagent usage for the R1-A runs

The harness reported these figures when each subagent finished. Tokens count all tokens the subagent used, input and output together.

| Run | Date | Tokens | Tool calls | Duration (ms) |
| --- | --- | --- | --- | --- |
| Plan-first method, phases 1 - 3 | 2026-12-09, 15:33Z - 15:46Z | 250,326 | 115 | about 798,000 (13.3 min) |
| Current method (`current-method/`) | 2026-12-09, 17:01Z - 17:06Z | 168,247 | 86 | 292,189 |
| Blind grader (`blind-score.md`) | 2026-12-09, 17:06Z - 17:07Z | 82,332 | 15 | 60,726 |

The plan-first figures were recorded in the scan at `11f878c6` when that run finished. The harness doesn't split them by phase.

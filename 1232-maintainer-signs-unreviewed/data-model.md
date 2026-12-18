# Data model: Only the maintainer signs off on unreviewed commits

The change adds no entity. It removes two from what wfctl reads.

| Entity | Where | Before | After |
| --- | --- | --- | --- |
| Agent sign-off file | `reviews/agent-sign-off.json` in the branch's state folder | Written by `wfctl review agent-sign-off`, read as covering commits up to its sha | Not written, read, deleted, or reported |
| Agent sign-off note | `signed off by auto-approve` line in `refs/notes/wfctl-review` | Counted by the guard and the `review` check after a recount | Not written or counted. A commit only this note covers is unreviewed |
| Person sign-off note | `signed off by a person` line | Accepts commits | Unchanged, and the only way to accept unreviewed commits |
| `review-agent-sign-off` event | the branch's event log | Written by the command | Not written. `wfctl measure` still reports old ones |

## HeadCoverage

Removed fields: `agent_may_sign`, `agent_sign_off_open`, `agent_sign_off_unreadable`. Added: `rounds_left_first`, true when no capped group's last completed run reports a blocker, none reached the cap on older wfctl rounds, and every capped group's rounds ran on this branch under its current name. Every other field keeps its meaning.

## Review step states under auto-approve

| Coverage | Assessment |
| --- | --- |
| Nothing pending | `done` |
| Pending, nothing capped | `in_progress`, no reason, the agent runs the next group |
| Some groups capped, another owing group has rounds left, `rounds_left_first` true | `in_progress`, no reason, note names the groups with rounds left |
| Some groups capped, another owing group has rounds left, `rounds_left_first` false (such as a blocker in a capped group's last round) | the capped assessment below, so `attention` is set |
| The first group capped, whatever else owes | the capped assessment, with the first group's own sign-off as the remedy |
| Cap of 0 | the capped assessment: "review.rounds is 0, so a person has to sign off" |
| Every owing group capped | `in_progress`, capped reason, remedy with the three choices, approval `wfctl review sign-off`, so `attention` is set |

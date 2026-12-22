# Contract: a decided `wfctl scope save`

A save is decided when it gives any of `--by`, `--where`, or `--reason`. A decided save also needs `--issue-text`, with the id `wfctl scope check` printed before the agent or the maintainer read the issue.

| Invocation | Result |
| --- | --- |
| `wfctl scope save --by maintainer --where "PR #9" --reason "agreed" --issue-text <id>` with the issue unchanged | saves, exit 0 |
| the same with no `--issue-text` | `✗ scope: --issue-text is missing or empty`, exit 1, nothing written |
| the same with `--issue-text ""` or `--issue-text "   "` | same refusal |
| the same with `--issue-text "<id>"` | `✗ scope: --issue-text is a placeholder: <id>`, exit 1, nothing written |
| `wfctl scope save --by maintainer` with no `--where`, `--reason`, or `--issue-text` | `✗ scope: --issue-text, --where, --reason are missing or empty`, exit 1, nothing written |
| the same with `--issue-text <id>` and the issue edited since | `✗ scope: issue #<n> no longer has the text you read`, exit 1, nothing written |
| `wfctl scope save --issue-text <id>` with no decision options | unchanged: a first save |

The refusal comes from `save_scope`, so it applies to every caller of the function, not only the command line. It adds `--issue-text` to the options `_decision_problem` checks, the way `record_scope` already does, so the messages match that command's.

Today's code already refuses an empty, blank, or `<id>` `--issue-text`, as `issue #<n> no longer has the text you read`, and a single decision option as incomplete. Only a decided save with no `--issue-text` succeeds today. A test of this contract therefore asserts each message, not only the exit code.

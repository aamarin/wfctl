# Contract: `wfctl hook auto-continue`

The command a managed `Stop` entry in `.claude/settings.json` runs when the agent tries to end its turn.

## Installed entry

```json
{ "hooks": [ { "type": "command", "command": "wfctl hook auto-continue 2>/dev/null || true" } ] }
```

It's its own entry under `Stop`, beside `wfctl hook session-restart`, and only the `claude` layer gets it. `_entry.py` dispatches it without loading `wfctl.cli`, the same way it dispatches `session-restart`.

## Input

JSON on stdin, from Claude Code. The hook reads these fields and ignores the rest:

| Field | Use |
| --- | --- |
| `session_id` | whose `prompt` and `auto-continue` events to read |
| `cwd` | where to find the repository root |
| `transcript_path` | the context size, for the restart threshold |
| `background_tasks` | whether subagents are still running |

## Decision, in order

The first check that holds decides. Every "let through" exits 0.

1. stdin is a terminal: print a usage line, let through.
2. The input isn't JSON, `session_id` or `cwd` is missing, or a field above has the wrong type: let through. If `cwd` is a string and auto-approve is on for that repository, print `{"systemMessage": "Stopped: the auto-continue hook couldn't read its input from Claude Code."}`. A missing `transcript_path` or `background_tasks` isn't malformed. Each one falls back instead: a missing `transcript_path` skips step 5, and a missing `background_tasks` falls back to research R2's transcript read.
3. Auto-approve is off for the branch: let through, with no status run.
4. `background_tasks` is a non-empty list: let through.
5. The context is at or above `threshold()` from `wfctl/session/_restart.py`, and the threshold isn't 0: let through.
6. The newest `prompt` event for the session is missing or `user`: let through.
7. `wfctl status --json` fails, times out, or prints something that isn't a JSON object: let through, printing `{"systemMessage": "Stopped: the auto-continue hook couldn't read wfctl status (<cause>)."}`, where the cause is `timed out after 10 seconds`, `exited <code>`, or `printed something that isn't JSON`.
8. The payload's `auto_approve` is `false`, since a person turned it off after step 3: let through.
9. The payload's `session_holder` is `other`: let through, printing `{"systemMessage": "Stopped: another conversation holds this branch."}`. The orchestrate skill refuses to run in that state, so a block would only repeat the refusal. The hook reads the holder from status rather than comparing `session_id`, because Claude Code's hook payload carries a different id from the `CLAUDE_CODE_SESSION_ID` that `wfctl start` records.
10. `next_command` is null: let through.
11. `attention` isn't null: let through, printing `{"systemMessage": "Stopped: <kind> at <step>: <detail>"}`.
12. The 3 newest sends for the session since its newest `prompt` event carry this payload's digest: let through, printing `{"systemMessage": "Stopped: sent back 3 times and the pipeline didn't move from <current>."}`.
13. Otherwise: append an `auto-continue` event, and print `{"decision": "block", "reason": "Auto-approve is on and nothing on the stop list holds. Run <next_command> now."}`.

Any exception in steps 2 - 13 lets the stop through. If step 3 has already read auto-approve as on, the hook prints `{"systemMessage": "Stopped: the auto-continue hook failed (<exception type>)."}`, and a failure to print it is ignored.

Step 12 compares the digest the data model defines, which leaves each step's reason text out. A run that commits a fix and fails verify again names a new commit in that text, and it still counts as not moving. The digest does include each step's `progress`, so a run that finishes a task, a review run, or a plan review counts as moving.

## Output

Nothing, or one JSON object on stdout, as above. The exit code is always 0.

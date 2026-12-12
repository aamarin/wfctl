# Contract: `wfctl hook user-prompt`, prompt events

`wfctl hook user-prompt` already runs on every `UserPromptSubmit` and prints each installed skill's digest. This change adds one thing it does first: it records whether the prompt was a pipeline command.

## Input

JSON on stdin, from Claude Code. The hook reads `session_id`, `cwd`, and `prompt`. Until now it read no stdin, so an empty stdin, a terminal, or input that isn't JSON writes no event and changes nothing else it does.

## Classification

1. Strip the prompt and take its first whitespace-separated word.
2. The word is a pipeline command when it equals an entry in `pipeline_commands(repo_root)`, or equals one after each `.` in the entry's name part becomes `-`, so `/speckit-plan` matches `/speckit.plan`.
3. A pipeline command writes `kind: "pipeline"`. Anything else, a plain "continue" included, writes `kind: "user"`.

`pipeline_commands(repo_root)` holds every step and pass command in the pipeline table, every declared pass command in `wfctl.json`, `/start-session`, and `/speckit.orchestrate`.

## Output

The event goes to the branch's event log, and nothing is printed for it. The digest output is unchanged. A failure while recording the event writes nothing and doesn't stop the digests, and the hook exits 0 as before.

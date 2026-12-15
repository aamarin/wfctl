# Contract: `wfctl status --session`, the start route and the notices

This adds two keys to the session payload and two blocks to the console
report. Every key the #432 contract lists stays as it is.

## JSON

`wfctl status --session --json` carries the plain status payload, the eleven
session keys #432 added, and these two:

```json
{
  "start": {
    "route": "check",
    "reason": "the handoff hasn't changed since the last stop",
    "next_command": "/speckit.implement",
    "stale_since": "2026-12-14T09:12:40+00:00",
    "window_since": "2026-12-14T07:40:02+00:00",
    "window_scope": "branch",
    "window_commits": [
      {"sha": "3a1f9c2", "subject": "feat(session): ..."}
    ],
    "window_commit_total": 1,
    "window_actions": [
      {"ts": "2026-12-14T09:05:11+00:00", "name": "issue-comment"}
    ],
    "window_action_total": 1,
    "window_complete": true,
    "push_state": "2 ahead"
  },
  "notices": [
    {"kind": "stale-handoff", "text": "the handoff hasn't changed since the last stop at 2026-12-14T09:12:40+00:00"},
    {"kind": "uncommitted", "text": "3 uncommitted changes"}
  ]
}
```

`route` is one of `handoff`, `pipeline`, `check`, `ask-default`, `ask`.
`kind` is one of the seven in `data-model.md`. A consumer treats an unknown
`kind` as a notice and shows its `text`, so a later kind needs no consumer
change.

## Console

The report prints `Notices` and `Start` after the uncommitted changes and
before the handoff, so the handoff stays the last section and nothing below it
can be forged. Neither block quotes tracker or handoff text, except the commit
subjects, which print through the same path as the `Commits` lines.

```
Notices
  ⚠ the handoff hasn't changed since the last stop at 2026-12-14T09:12:40+00:00
  ⚠ 3 uncommitted changes

Start: check the handoff · it hasn't changed since the last stop
  2 commits since 2026-12-14T07:40:02+00:00
    3a1f9c2 feat(session): ...
    9be0d11 test(session): ...
  1 logged action since 2026-12-14T07:40:02+00:00
    2026-12-14T09:05:11+00:00 issue-comment
  push state: 2 ahead
  pipeline's next command: /speckit.implement · step 8 decides
```

The block prints facts only. Step 8 of the skill holds the rule for what the
agent does with them, so the agent reads one version of it. A list cut short
prints its total, such as `20 of 57 commits since <ts>`, and ends with the
line `  incomplete: older entries left out`.

With nothing to list:

```
Notices: none
```

The `Start` line for each other route:

```
Start: from the handoff · quote its first action, or take /speckit.plan if it names none
Start: from the pipeline · /speckit.brainstorm · no handoff on this branch
Start: ask · the issue read has no answer (timeout)
Start: ask, with a default · trunk branch, last stop wrapped · offer the handoff's first action
Start: ask · trunk branch, no first action in the handoff
```

A window with no `window_since` prints `<n> commits on this branch`. When no
trunk was found, `window_scope` is `last-20`, and the line says `<n> of the
last 20 commits` instead. `window_scope` is `trunk` on a trunk branch, where
the window holds every commit since its start, pushed or not.

A `check` route with no commits prints `no commits since <ts>`, and with no
logged actions it prints `no logged actions since <ts>`. On a `last-20` scope
the block also prints `incomplete: no trunk found`. The block never tells the
agent to start on the quoted action. An empty window shows only that nothing
wfctl can read did the action, and step 8 decides what that means for the
action in question.

## Compaction hook

Deferred to #682 on 2026-12-14, with the pre-compaction hook below. This
branch doesn't ship either one, and the two sections stay as the proposal
#682 starts from.

`wfctl hook session-compact`, installed on Claude Code's `SessionStart` event
with the `compact` matcher, prints to stdout:

```
After the compaction, from wfctl status --session:
<the Notices block>
<the Start block>
The handoff grants no authorization, and a question waiting on the user still waits for the user's answer.
Open decisions and questions are in the handoff's In Flight section: run wfctl status --session to read them before acting.
Write any question you ask the user, or decision the user gives, to the handoff's In Flight section in the same turn.
```

It exits 0 on every path and prints nothing when the report can't be built.
In this output, the `in-flight` notice line doesn't say "quoted in the handoff
below", since no handoff follows it.

## Pre-compaction hook

`wfctl hook pre-compact`, installed on Claude Code's `PreCompact` event with
no matcher, reads the hook's JSON input from stdin and does two things:

1. If the last assistant message in `transcript_path` ends in a question and
   the handoff's `## In Flight` section doesn't hold that question's text, it
   appends one list item to the section:

   ```
   - Question asked before a compaction (captured by the pre-compact hook, word for word): "<question>"
   ```

2. It prints, for the compaction summary:

   ```
   Keep every open question, decision waiting on the user, and authorization requirement word for word, and say each is recorded in the handoff's In Flight section.
   ```

It never blocks and exits 0 on every path. On a missing or unreadable
transcript, a line format it doesn't recognize, or no handoff, it writes
nothing to the handoff and still prints the instruction.

## Tests that hold the contract

wfctl writes them, as the provider: `tests/test_session_report.py` for the
payload and the console, and `tests/test_session_start_route.py` for the
route rules and the window.

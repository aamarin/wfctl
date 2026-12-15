# Contract: the question hold

## `wfctl hook auto-continue`

Reads one more optional field from the Stop input, `last_assistant_message`. It
exits 0 on every input. Under auto-approve:

| The stop | Writes | Prints |
|---|---|---|
| Asks a question with none open, in a turn a pipeline command started | `question` | `Stopped: approval at <step>: waiting for a reply: "<text>"` |
| Asks a question with none open, in the user's turn, with subagents running, or past the restart threshold | `question` | nothing |
| Asks a different or reworded question while one is open | `question` | nothing |
| Asks nothing, or repeats or quotes the open question, while one is open | nothing | nothing |
| Asks nothing, with none open | as today | as today |

If a host refusal or another hold ranks above the question, the hook prints that
hold instead.

With auto-approve off, it writes and prints nothing.

## `wfctl hook user-prompt`

Adds `reply` and `branch` to the `prompt` event. Its output doesn't change.

## `wfctl status --json`

The version stays 1.5, and no key is added. While a question is open under
auto-approve:

```json
{"attention": {"kind": "approval", "step": "review",
               "detail": "waiting for a reply: \"Should I push `7-farewell`?\""}}
```

The order is: a host refusal, the step's own approval, a record the agent can't
accept, an outstanding clarify row, the open question, a manual pass, a stall.

## `wfctl status`

Prints `waiting for a reply: "<text>"` on its own line above `next:`. The
`--session` form prints it too.

## `wfctl log`

Prints each event's fields as plain text, so markup in a question has no effect.

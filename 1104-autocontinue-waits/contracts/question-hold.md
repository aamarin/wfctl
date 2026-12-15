# Contract: the question hold

## `wfctl hook auto-continue`

Reads one more optional field from the Stop input, `last_assistant_message`. It
exits 0 on every input. Under auto-approve:

| The stop | Writes | Prints |
|---|---|---|
| Asks a question with none open, in a turn a pipeline command started | `question` | `Stopped: approval at <step>: waiting for a reply: "<text>"` |
| Asks a question with none open, in the user's turn, with subagents running, or past the restart threshold | `question` | nothing |
| Asks a different, reworded, or longer question while one from a message is open | `question` | nothing |
| Asks nothing, or repeats all or part of the open question with nothing added, while one from a message is open | nothing | nothing |
| Says anything while a question from `wfctl ask` is open and already shown | nothing | nothing |
| Is the first one after `wfctl ask` that can print it, whatever it asks | `question`, with the recorded text | `Stopped: approval at <step>: waiting for a reply: "<text>"` |
| Asks nothing, with none open | as today | as today |

If a host refusal or another hold ranks above the question, the hook prints that
hold instead.

With auto-approve off, it writes and prints nothing.

## `wfctl ask --from <file>`

| When | Writes | Prints | Exit |
|---|---|---|---|
| Auto-approve is on | `question`, unless `wfctl ask` already recorded the same one | `✓ waiting for a reply: "<text>"` | 0 |
| Auto-approve is off | nothing | that nothing was recorded | 0 |
| The question is empty or over 200 characters, the file can't be read, or no prompt hook has logged a reply field on the branch | nothing | an error | 1 |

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

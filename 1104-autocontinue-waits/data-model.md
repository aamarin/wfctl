# Data Model: An unanswered question stops an unattended run

Both records are lines in the branch's `events.jsonl`.

## `question` event (new)

Written by the auto-continue hook and by `wfctl ask`, only under auto-approve.

| Field | Type | Meaning |
|---|---|---|
| `ts` | string | When it was written, set by `append_event` |
| `event` | string | `question` |
| `session` | string | The session that asked |
| `branch` | string | The branch it was asked on |
| `text` | string | The question: one line, 1 to 200 characters, all printable |
| `shown` | boolean | Present only on a question from `wfctl ask`. False until a stop prints the question, which writes it again with true. Starts true when a message had already asked the same question |

## `prompt` event (two new fields)

Written by the prompt hook. `session` and `kind` don't change.

| Field | Type | Meaning |
|---|---|---|
| `reply` | boolean | False for `/start-session`, `/end-session`, and a subagent's report. True for anything else |
| `branch` | string | The branch it was typed on |

## States

| State | Entered when | Left when |
|---|---|---|
| No open question | the log has no `question` for the branch, or a reply follows the newest one | a `question` is written |
| Open | a `question` is written | a `prompt` with `reply: true` on the same branch is written |

A second question while one is open replaces the text that's shown, except that a
question in a message never replaces one from `wfctl ask`. One reply closes both.
A message that repeats all or part of the open question, with nothing added,
writes nothing.

An event with a missing or different `branch`, a `text` that isn't a string, or a
`reply` that isn't `true` changes nothing.

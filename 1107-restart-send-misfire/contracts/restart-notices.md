# Contract: what the restart hook shows and sends

The hook prints at most one JSON object to stdout per reply end,
`{"systemMessage": "<notice>"}`, and exits 0 on every path. Claude Code shows the
notice under `Stop hook feedback:`.

## Notices this change adds or changes

| Decision | Notice, exactly |
| --- | --- |
| `hold-session` (new) | `session restart held: this conversation has no wfctl session open on this branch — context not cleared; run /start-session to take it over, then /end-session restart and /clear` |
| `hold` (changed) | `session restart held: /end-session restart recorded no stop — context not cleared; run /end-session restart then /clear yourself` |

Every other notice is unchanged.

## What the worker sends

| Decision | Texts, in order |
| --- | --- |
| `end` | `/end-session restart` |
| `clear` | `/clear`, then `/start-session` |
| every other kind | nothing |

The texts don't change. How each one reaches the pane through `workmux send`
is chosen by walkthrough C8 (`research.md` R3), and the worker's `workmux`
arguments are the only part of this contract that change with it. Each send
still writes one `session-restart-send` event with `text` and `exit`.

## `wfctl end`

Unchanged output and exit codes. It refuses with `_NO_SESSION` for `none` and
with `_HELD_ELSEWHERE` for `other`, both with exit 1, and it decides whether to
refuse by calling `end_refuses`.

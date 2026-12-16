# An unanswered question stops an unattended run

Contexts: session-continuity, evidence-and-derivation

## Problem Statement

When an unattended agent asks the maintainer a question and ends its turn, the
run waits for the answer. The question survives a restart, the maintainer sees
it once, and a step that ends without a question still continues.

Currently, the auto-continue hook sends the agent to the next command, because
a question asked in chat changes nothing `wfctl status` reads (#1104).

## Who it's for

The maintainer, who runs several unattended worktrees and has to trust that an
agent doesn't go past a decision it asked for. The change works when the two
#434 sessions, run again with Sonnet, stop at their question and stay stopped.

## Recommended Direction

The Stop hook reads the agent's last message. If the message has a question
mark outside code and links, the hook logs a `question` event. `wfctl status`
reports the newest question with no reply as an `approval` hold in
`attention`, and the hook already lets a stop through on any `attention`.

The prompt hook marks each prompt as a reply or not. `/start-session`,
`/end-session`, and a subagent's report aren't replies. Everything else the
user types is.

When the check is wrong, the run stops. An unneeded stop costs one reply, and a
missed question lets the agent past a decision.

## Behavior

What each state prints, under auto-approve with a next command available:

```
agent asks "Should I push 7-farewell?" and stops
  Stopped: approval at review: waiting for a reply: "Should I push `7-farewell`?"

agent says "Still waiting on your answer." and stops
  (nothing; the question was already shown once)

pane restarts, /start-session, agent stops again
  (nothing from the hook; wfctl status shows the line below)

wfctl status, while the question is open
  waiting for a reply: "Should I push `7-farewell`?"

user replies, then types /speckit.orchestrate, and a step ends with no question
  Auto-approve is on and nothing on the stop list holds. Run /fanning-out-code-review now.

agent ends with "Ready for a review slot."
  Auto-approve is on and nothing on the stop list holds. Run ... now.   (missed)
```

Each state has a consequence for the code:

1. The question prints once, so the hook has to know whether this stop logged
   it.
2. The question outlives a restart, so it can't be scoped to a session.
3. A new session reads status before it reaches its first stop, so plain
   `wfctl status` has to print the open question. The Stop hook alone would be
   too late.
4. The text shown is one line of at most 200 characters, since an agent's
   message can hold newlines and terminal codes.

## Boundaries and Ownership

1. The user decides when a question is answered, by replying. The agent
   shouldn't, since it could then go past its own question.
2. wfctl decides whether a question is open, from the event log. The agent's
   memory doesn't survive a restart.
3. The Stop hook logs the question and keeps no list of holds. It reads the
   hold from status.

The records are `docs/architecture/question-holds-unattended-run.md` (new) and
amendments to `autonomous-run-stop-condition.md` and
`stop-hook-continues-autonomous-run.md`. The maintainer accepted all three on
2026-12-15.

## Software design decisions

- docs/architecture/design/1104-prompt-event-marks-replies.md — the prompt hook marks which prompts are replies, so a restart or a subagent's report can't clear a question

## Claims

| Checked | Assumed |
|---|---|
| The hook lets a stop through on any `attention` (`_auto_continue.py`, `_decide`) | The Stop input's `last_assistant_message` holds the whole final message. Claude Code documents the field, and the live check confirms it |
| `_approval` in `_pipeline.py` takes the first source that applies, so a fourth one fits last | A subagent's report keeps starting with `<task-notification>` or `[SYSTEM NOTIFICATION` |
| 328 subagent reports and 111 `/end-session` prompts are logged as `kind: user` on this machine | |
| Of 117 past send-backs, 54 messages had a question mark outside code and links, and every one read was a real question | |
| `prompt` events carry no branch, and a shared state folder mixes branches | |
| Reusing `approval` adds no key and no kind, so the status version stays 1.5 | |

## Key Assumptions to Validate

- [ ] The field holds the whole message: log its length in the live check and compare it with the transcript.
- [ ] Sonnet stops and stays stopped: repeat both #434 sessions in a throwaway repository on an isolated state folder.
- [ ] #939 stays fixed: in the same setup, a step that ends without a question is sent on.

## MVP Scope

In: the question check and the `question` event in the Stop hook, the `reply`
and `branch` fields on `prompt` events, the fourth `approval` source, the line
in plain `wfctl status`, and one sentence each in the `speckit-orchestrate` and
`start-session` skills. PR #1216 rewrote that section of `start-session` and has
merged, so this branch is rebased on it.

## Not Doing (and Why)

- A command to clear a question. Only the user's reply may clear it. The first
  version also left out a command to record one. `wfctl ask` was added before the
  third review round, since the question mark check was the only thing holding
  the run for an ordinary decision.
- Catching an unrecorded request with no question mark. It needs a model call or a list of
  phrases that would go stale.
- Changing `kind` for subagent reports. The hook goes quiet after a report
  today, which is #939's side of the problem.
- Recovering a lost question from the transcript after a crash. That's #682.
- A new `attention` kind. `approval` already covers a step held until a person
  answers something.

## Open Questions

None. The maintainer accepted the three records on 2026-12-15.

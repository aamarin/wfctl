# The session restart runs the command it sends, or says why it can't

Contexts: session-continuity

## Mode

Written under `auto_approve: true`. The user saw the level-1 proposal in chat
before auto-approve came on and hadn't answered when it did. The agent answered
each gate below, along with the basis for each answer, and the user approves them
at the PR.

## Problem Statement

When the session restart fires, the pane runs exactly `/end-session restart`. If
the restart can't finish, the user sees why and what to type.

Two failures on `881-testing-replay` on 2026-12-09 break this today:

1. The hook typed `/end-session restart`, and the pane ran `/start-session
   restart` before it, in the same turn. The event log records one send and one
   prompt. The issue guesses that Claude Code's slash-command menu completed the
   first keystrokes, which is still unconfirmed.
2. The conversation that crossed the threshold didn't hold the branch, so `wfctl
   end` refused. No stop was recorded, and the hook held with the pane full. It
   printed one line, "session restart held: /end-session recorded no stop —
   context not cleared", which gives neither the cause nor the next step.

## Who this is for, and what success looks like

The user who runs agents unattended in workmux panes and comes back to them
later. Success has three parts:

1. A restart the conversation can finish runs `/end-session restart`, then
   `/clear` and `/start-session`, and nothing else.
2. A restart the conversation can't finish never starts, and the pane says why
   and what to type.
3. A restart that stalls for any other reason says what to type.

Basis: the issue's three questions and the 881 event log.

## Behavior (level 1)

Each state shows the line the pane prints, judged in that state.

```
1. Over the threshold, and this conversation holds the branch (or holder unknown)
   sends /end-session restart, delivered so the slash-command menu can't change it
   prints nothing                                                    true

2. Over the threshold, and `wfctl end` would refuse this conversation
   sends nothing
   session restart held: this conversation has no wfctl session open on this
   branch — context not cleared; run /start-session to take it over, then
   /end-session restart and /clear                                   true

3. /end-session restart sent, and no stop recorded after it
   session restart held: /end-session restart recorded no stop — context not
   cleared; run /end-session restart then /clear yourself            true
```

State 2 says "has no wfctl session open" rather than "another conversation holds
this branch". That's because `wfctl end` also refuses a conversation that ended
its own session, and a branch nobody started. The first wording would be false
in both cases.

State 3 is today's notice with the next step added. Both commands are named for
the reason the `hold-children` notice names both. A hand-typed `/end-session
restart` records a stop but no planned end, so the hook never sends the clear
afterward.

Each state has a consequence at level 3:

1. State 1 changes how the sender in `_restart_send.py` delivers its text.
2. State 2 needs the holder relation inside `decide`, plus a new decision kind.
3. State 3 changes one string in `message`.

Question 2, whether the hook should check that the pane ran the command it sent,
is answered no. The hook already checks for a recorded stop after the end send
and for a cleared session after `/clear`. A misfire that skips the end lands in
state 3. A check after the fact can't undo a `/start-session` that already ran,
so only a delivery that the menu can't change (state 1) prevents the harm.

## Boundaries and Ownership (level 2)

No boundary moves (`wfctl arch none --context session-continuity`, recorded).

- `wfctl end` keeps the authority to refuse an end. The hook asks the same
  question before it starts the restart and never takes the branch over.
- The event log stores the holder relation, and `evidence.session_open_for`
  computes it. The hook reads it, and computes nothing new.
- Sends still go through `workmux send`. The hook doesn't drive tmux directly
  (`a-client-attaches-to-a-runtime-it-never-owns.md`).

## Structure (level 3)

| checked | assumed |
|---|---|
| `end_cmd` refuses `"none"` and `"other"`, and passes `"self"` and `"unknown"` (`cli.py`) | The `Stop` hook's environment carries `CLAUDE_CODE_SESSION_ID` (fails safe to `"unknown"`) |
| `decide` begins a restart on one branch, where `find_children` already runs (`_restart.py`) | A forked conversation gets its own session ID (the 881 log shows one) |
| `_restart_send.py` sends each text as `workmux send <handle> <text>` | The menu completion caused the 881 misfire |
| `workmux send` has `--skill NAME`, which invokes a skill "in the agent's own syntax", and `--wait` | One of `--skill`, `--file`, or a cleared input keeps the menu from changing the text |
| The 881 log: one `session-restart-send`, then one `prompt` event | `/clear` sent by the same path is also exposed to the menu |
| HOLD already prints a `systemMessage` once per planned end | |

### Software design decisions

- docs/architecture/design/1107-restart-checks-end-refusal-first.md — the restart checks whether `wfctl end` would refuse before it begins, through one predicate `end_cmd` shares

The delivery mechanism for state 1 isn't chosen yet. It has to be tried
against a real Claude Code pane first, because no test can show what the input
box does with typed keys. The plan's research step chooses it, and a second
level-3 record captures it if more than one option works.

## Variations considered

- **Take the branch over automatically, then end.** Set aside because it changes
  who may end a branch, which is the maintainer's decision.
- **Verify the pane ran the right command, and retry.** Set aside because a retry
  types into a pane a person may be using (the rule in `decide`), and the
  existing stop check already catches the miss.
- **Let `/end-session restart` record the refusal for the hook to read.** Set
  aside in the record above, because it still spends the turn.
- **Send `/end-session restart` through workmux's `--skill end-session`.**
  Kept as a candidate for state 1, pending the pane test.
- **Clear the input box before typing.** Kept as a candidate if workmux exposes
  a way. Driving tmux directly is out.

## Key Assumptions to Validate

- [ ] The slash-command menu changes typed text. Test: in a scratch tmux pane
      running Claude Code, `workmux send` `/end-session restart` with a
      `/start-session` command installed, and record what ran.
- [ ] The chosen delivery runs exactly the sent command. Same test, using the
      candidate mechanism, repeated 5 times.
- [ ] The hook's environment carries `CLAUDE_CODE_SESSION_ID`. Test: a scratch
      pane with a low `WFCTL_RESTART_THRESHOLD` in a conversation that didn't
      start the branch shows state 2.

## MVP Scope

In scope:

1. State 2: the holder check, the shared predicate, the `hold-session` kind, and
   its notice.
2. State 3: the reworded `hold` notice.
3. State 1: a delivery the menu can't change, for all three texts the sender
   types.

Out of scope: anything that ends or takes over a branch for the user.

## Not Doing (and Why)

- No restart partway through a review round. That's #682.
- No restart on Codex and Copilot panes. That's #386.
- No automatic takeover of a branch held by another conversation, because it's
  an authority change for the maintainer.
- No check of what the pane ran, as explained under Behavior.

## Open Questions

- Which delivery keeps the menu out: `--skill`, `--file`, or something else
  workmux offers. The plan's research step answers this against a real pane. If
  none works inside workmux, the gap goes to workmux as an upstream issue, and
  #1107 closes with states 2 and 3 only.

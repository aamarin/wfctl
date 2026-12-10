---
status: proposed
governs: session-continuity
---

# The restart checks whether `wfctl end` would refuse before it begins

## Context

If the conversation that fills its context doesn't hold the branch, the restart
stalls and the pane stays full. The restart runs in three steps:

1. Over the threshold, the restart hook types `/end-session restart` into the
   pane.
2. That turn runs `wfctl end --continued`, which records a stop.
3. Once a stop is recorded, the hook sends `/clear` and `/start-session`.

`wfctl end` refuses when this conversation has no session open on the branch. In
that case no stop is recorded at step 2, and the hook holds at step 3 with
`/clear` unsent.

This happened on `881-testing-replay` on 2026-12-09. The conversation that
crossed the threshold had never run `wfctl start`, and another conversation held
the branch. As a result, `wfctl end` refused with "No wfctl session for this
conversation", and the hook held until a person noticed. The hook could have
predicted the refusal before it sent anything, since the facts `wfctl end` reads
were already in the event log.

The refusal protects ownership, and this decision doesn't change it. `wfctl end`
still decides who may end a session. The hook asks the same question first, so
it doesn't start a sequence that can't finish. `wfctl-performs-the-session-restart.md`
gives wfctl the whole sequence without saying where a precondition goes, and
`425-the-hold-sits-before-the-handoff.md` already places a hold before the
handoff rather than before the clear.

## Verified

- `wfctl/cli.py` `end_cmd`: prints `_NO_SESSION` and exits 1 when
  `evidence.session_started` is false, and prints `_HELD_ELSEWHERE` and exits 1
  when `report.session_holder == "other"`. `"self"` and `"unknown"` pass.
- `wfctl/evidence/_events.py` `session_open_for`: returns `"none"` before any
  `start`, and `"unknown"` when the caller or the recorded holder has no
  identity. It returns `"other"` both for a different holder and for this
  conversation after its own `end`.
- `wfctl/cli.py` `_caller_identity`: `wfctl end` reads its identity as
  `presented_identity(os.environ.get("WFCTL_SESSION_ID"), os.environ)`, which
  falls back to `CLAUDE_CODE_SESSION_ID` when `WFCTL_AGENT` is `claude`.
- `wfctl/session/_restart.py` `decide`: the branch that begins a restart runs
  only when this session has no `end` decision yet. The children check from #425
  already sits there, as a callable that runs only on that branch.
- The 881 event log: a `start` at 16:56:35Z recorded `1cc60da9…`. Session
  `707738c3…` sent prompts from 18:11:09Z, was decided `end` at 18:59:31Z and
  `hold` at 19:00:01Z, and recorded no `start` until 19:34:25Z.

## Assumed

- **The `Stop` hook's environment carries the same `CLAUDE_CODE_SESSION_ID` as
  the agent's Bash commands.** If it doesn't, the hook reads `"unknown"`, which
  passes, and the restart runs as it does today. A wrong bet loses the new hold,
  not a restart. A hook that finds no identity while the agent's `wfctl start`
  records one would disprove it.
- **The identity the hook sees is the one the agent's commands see.** If the
  hook saw an identity that was present but different, such as a stale
  `WFCTL_SESSION_ID` exported in the shell that launched Claude Code, it would
  read `"other"` and hold where `wfctl end` would pass. The fail-safe claim in
  the first bet covers only a missing identity, not a stale one. The C9
  walkthrough in a real pane is what checks this.
- **A forked or resumed conversation gets its own session ID.** The 881 log
  shows one, since `707738c3…` differs from the `1cc60da9…` that started. If a
  host kept the ID across a fork, the hook would read `"self"`, and the restart
  would run as it does today.

## Direct baseline

Leave `decide` as it is and reword the `hold` message. The hook still sends
`/end-session restart`, `wfctl end` refuses, and the next reply end holds and
prints a clearer line. The change is one string, with no new input to `decide`.

## Decision

`decide` takes a third callable, `find_holder`, which runs only on the branch
that would begin a restart, the same way `find_children` does. If it returns a
holder relation that `wfctl end` refuses, `decide` returns a new kind,
`hold-session`. The hook sends nothing and prints one notice.

One predicate in `wfctl.session` lists the relations `wfctl end` refuses.
`end_cmd` and the hook both call it, so they can't disagree about what refuses.

The hook computes the relation the same way `wfctl end` will: `session_open_for`
on the state folder, with `presented_identity(WFCTL_SESSION_ID, environ)`. It
doesn't use the hook payload's `session_id`, since that isn't what `wfctl end`
compares.

## Diagram

```
          baseline                              decision

stable    ┌──────────────────┐                  ┌──────────────────┐
          │ session_open_for │                  │ session_open_for │
          └──────────────────┘                  └──────────────────┘
                 ▲ reads                          ▲ reads     ▲ reads
          ┌──────┴───┐                      ┌─────┴────┐ ┌────┴─────────┐
          │ end_cmd  │ rule inline          │ end_cmd  │ │ restart hook │
          └──────────┘                      └────┬─────┘ └────┬─────────┘
                                                 │ calls      │ calls
                                                 ▼            ▼
                                            ┌──────────────────────────┐
                                            │ end-refuses predicate    │ (new)
                                            └──────────────────────────┘
════ wfctl.session package boundary (in force) ═══════════════════════════
volatile  ┌──────────────┐                  ┌──────────────┐
          │ restart hook │─ sends ─► end    │ decide       │ hold-session (new)
          │ reads nothing│   refuses later  └──────────────┘
          └──────────────┘
```

The decision adds one dependency, from the hook to the holder relation `wfctl
end` already reads, and one shared predicate. It's built to absorb a change to
what `wfctl end` refuses, such as a new holder state. In the baseline, that
change edits `end_cmd`'s inline rule, and the hook keeps sending into a refusal
it can't predict. In the decision, it edits the predicate, and both callers
follow. Copying the rule into the hook would make that two edits that have to
stay in step.

## Considered

- **The baseline, a clearer `hold` message only.** We didn't choose this
  because it still spends a turn of a full context on a handoff `wfctl end`
  won't save. It also can't say why it held, only that no stop was recorded.
- **Have `/end-session restart` record the refusal as an event for the hook to
  read.** This is sound, and it keeps `wfctl end` as the only caller that asks.
  We didn't choose it because it still types the command and spends the turn,
  and the event lands only if the agent follows the skill after a refusal. That
  step didn't go cleanly in the 881 run.
- **Run `wfctl status --json`, as the auto-continue hook does.** It gives the
  same answer. We didn't choose it because `_restart.py` keeps its imports to
  the standard library, `core`, and `evidence`, so a reply end never loads the
  CLI. `session_open_for` is already in `evidence`.
- **Check `holder == "other"` inline in the hook.** This is the cheapest
  option. We didn't choose it because `wfctl end` also refuses `"none"`, and a
  second copy of the rule drifts.
- **Take the branch over automatically, then end.** We ruled this out. Who may
  end or take over a branch is the maintainer's decision, and the fix shouldn't
  route around the refusal.

## Consequences

- A conversation that doesn't hold the branch never gets `/end-session restart`
  typed into it. Instead, it shows one notice saying it has no session open, and
  naming `/start-session` as the user's way out. Once the user runs it, the
  next reply end begins the restart, and the hook types `/end-session restart`
  and `/clear` itself.
- An unattended run in that conversation still stops. It now says why, but
  nothing resumes it. That's the cost of leaving ownership with the user.
- The notice prints once per session, like `hold`. If a conversation takes the
  branch over and later loses it again, it isn't told a second time, because
  `decide` finds the earlier `hold-session` and returns nothing.
- The `hold` after a restart already under way asks the same question. Its
  notice tells the user to run `/end-session restart`, and if another
  conversation took the branch over after the hook sent that command, `wfctl
  end` would refuse it. So that notice then names `/start-session` first. The
  event still reads `hold`, so the notice still prints once.
- If subagents held the restart, their notice tells the user to run
  `/end-session restart` and then `/clear`. The user's own stop makes the
  holder read `other`, so the ownership check would print the `hold-session`
  notice and send them back to `/start-session` when only `/clear` is left. The
  hook stays quiet there instead. It still prints the notice when a `start`
  comes between the subagents' hold and the stop, since that means another
  conversation took the branch over.
- If the pane has no workmux handle, the hook prints the skip notice instead
  of `hold-session`. Without a pane the restart can't go ahead, and the
  `/start-session` the notice names would take the branch from the
  conversation holding it for nothing.

## Verification

- `decide` tests for each of `"none"`, `"other"`, `"self"`, and `"unknown"` on
  the branch that begins a restart, with `hold-session` exactly for the two
  `wfctl end` refuses, and no decision on the next reply end after
  `hold-session`.
- A test that `end_cmd` refuses exactly the relations the predicate lists.
- `check_imports.py` passes with no new baseline line.

## Log

- 2026-12-09  proposed  — #1107: the restart started a sequence `wfctl end` was
  always going to refuse, and then stalled

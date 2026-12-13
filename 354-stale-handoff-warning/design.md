# The next session says when the handoff wasn't refreshed

Contexts: session-continuity

## Mode

This design ran under auto-approve. Each gate's answer and its basis is written
here, and the user approves at the PR. On 2026-12-13 the user turned on
auto-approve before answering the one open question, which was where the
warning goes. The answer below, and its reasons, are the agent's.

## Problem Statement

When a session ends without refreshing its handoff, the next session says so
before it acts on the handoff.

## Behavior (level 1)

Every session after a branch's first one finds a handoff from the last session
when it runs `wfctl end`. That's normal, since `/end-session` runs `end` at
step 3 and the agent rewrites the handoff at step 4. So `wfctl end` keeps its
current output, and the existing `⚠ kept` line stays as it is.

The new line comes from `wfctl start`, in the next session. Start-session's
step 7 already reports every `⚠` that `wfctl start` prints, so the warning
reaches the user without any change to the start-session skill.

The reachable states, as `wfctl start` reads them, and what each prints:

1. The last stop kept an existing handoff, and the handoff hasn't changed
   since. This is the case #354 is about.

   ```
     ⚠ the handoff hasn't changed since the last stop at 2026-12-13T19:54:25Z, so it may be from before that session.
   ```

   This is true in every way the state is reached: a bare `wfctl end`, a
   skipped step 4, or a run cut off before step 4. It says "may" because a
   session that rewrote the handoff before running `wfctl end` reaches the
   same state, and that handoff is current. It doesn't say who wrote the
   file, since #239 showed that can't be known.

2. The last stop kept a handoff, and the handoff changed after it. No new line,
   since the handoff is current.

3. The last stop kept a handoff, and only the restart's
   `## Recorded After This Summary Was Written` section was added after it.
   This prints the line from state 1, because the restart's note isn't a
   refresh.

4. The last stop wrote the scaffold, and nobody filled it in. No new line. The
   existing In Flight warning prints, and the scaffold's empty
   `Next Session TODO` makes start-session ask instead of acting. A second
   line would repeat what those two already say.

5. No `end` event on the branch, as on a fresh worktree carrying a
   `worktree-handoff` file. No new line, since no session has stopped.

6. The last `end` event has no hash, because an older wfctl wrote it. No new
   line, since the state is unknown.

7. The handoff is missing or can't be read. No new line, and `start` goes on.

8. `wfctl start` runs again in the same session, as start-session does on
   every handoff. The line repeats until the handoff changes, which is still
   true each time.

Level-3 consequences of these states:

- `end` has to record what the file held when it stopped (states 1 - 3), and
  whether `end` wrote the file itself (state 4).
- The comparison has to leave out the restart's appended section (state 3).
- A missing field has to read as unknown, not as stale (state 6).

## Recommended Direction

`wfctl end` adds two fields to its event: `summary_sha256`, a hash of the
handoff as `end` leaves it, and `summary_written`. `wfctl start` reads the
branch's last `end` event and prints the state 1 line when `end` kept the file
and the hash still matches. The check sits beside the existing In Flight check,
`_report_unfilled_in_flight`, which runs in `start` for the same reason: only a
reader that runs after step 4 can see what step 4 did.

The question asked the user to choose between three places for the warning:
the next session's report, a self-check at the end of `/end-session`, or both.
We chose the next session alone, for two reasons.

1. The next session catches all three ways the handoff goes stale. The
   self-check runs only when the skill reaches its last step, so it misses a
   bare `wfctl end` and a cut-off run.
2. The self-check needs a new command to run the comparison, and #1155 asks
   us not to add a command only to replace prose.

## Boundaries and Ownership

- The handoff's hash at the stop: `wfctl end` computes it, because it's the
  only code running at the stop. The next session can't rebuild what the file
  held then, since previous versions aren't kept.
- Whether the handoff was refreshed: `wfctl start` computes it from the hash
  and the current file. The agent shouldn't judge this, since it would be
  checking its own handoff.
- No boundary moves, which `wfctl arch none --context session-continuity`
  records. Both the event log and the start check already belong to session
  continuity.

## Software design decisions

- docs/architecture/design/354-end-records-the-handoff-hash.md — the end event records a hash of the handoff, and `wfctl start` compares the file against it

## Key Assumptions to Validate

- [ ] A refresh at step 4 always changes the file's bytes. To test it, run a
      real `/end-session` and compare hashes.
- [ ] Only the restart appends to the handoff after `end`. To test it, grep
      for writers of `session-summary.md` again during plan.
- [ ] Start-session reports the `⚠` lines from `wfctl start` without a skill
      change. To test it, read its step 7 and run `/start-session` over a
      stale handoff.

## MVP Scope

In scope:

1. The two new fields on the `end` event.
2. The check and its warning line in `wfctl start`.
3. Leaving out the restart's appended section when hashing.
4. Tests for states 1 - 8, and a release note.

Out of scope: everything in the next section.

## Not Doing (and Why)

- Changing start-session's routing so a stale handoff isn't quoted as a first
  action. That edits the start-session skill, which #1078 is editing in a
  sibling worktree, and #434 owns the briefing. After this change, the agent
  reports the warning and still acts on the quoted line. A follow-up issue
  covers the routing.
- Holding the restart until the handoff is refreshed. #354's follow-up says
  restart behavior doesn't change until a design for it is accepted.
- A self-check at the end of `/end-session`. The reasons are under
  Recommended Direction.
- Comparing modification times. The restart's amend makes a stale handoff look
  refreshed. The design record covers this.
- Changing the `⚠ kept` line in `wfctl end`. It's still true, and step 3 of
  `/end-session` explains it.

Variations set aside without the user, as auto-approve requires:

- Warning in `wfctl end` (the issue's proposal). It fires on almost every
  session, as Behavior explains.
- Refusing to start over a stale handoff. #354 says to warn rather than
  refuse.
- A `wfctl handoff` command that validates and saves the handoff, as #354's
  follow-up sketches. That changes how the handoff is written and who can
  write it, which is #1155's wider work, not this first piece.

## Open Questions

None block the spec. The routing follow-up is the next piece of the work.

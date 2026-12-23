---
status: proposed
diagram: data-flow
governs: evidence-and-derivation, session-continuity
---

# wfctl runs one verify at a time in a worktree

## Decision

`wfctl verify` takes a lock in the worktree's own git folder before it runs
anything, and refuses the run if the lock is held. A light run and a full run
use the same lock, so either one blocks the other. The commands wfctl starts
hold the lock too. If wfctl is killed while its tests keep running, the lock
stays held until they end.

A refused run exits 1. It writes no verify record and logs no event, because it
checked nothing.

## Boundary

![wfctl reads the lock to tell whether a verify is still running, and never the handoff](drawings/one-verify-per-worktree-data-flow.svg)

A solid arrow is a call the sender waits on. The red edge is the claim wfctl
doesn't act on.

## Context

When a session restarts, its background commands keep running, but the new
session can't see them. The old session writes the handoff before the result
arrives, so handoffs have said that a verify's result "is lost with this context"
or that it "needs a fresh run". The new session then starts the same verify
again.

The event logs on this machine, read on 2026-12-23, hold 20 pairs of verify runs
that overlapped on the same branch and commit, for about 376 minutes of overlap.
They show the overlap but not its cause. A full run takes 17 to 38 minutes here,
and two runs at once also slow each other down.

## Direct baseline

Change only the `/end-session restart` instructions, so the handoff says the
command may still be running and to check `wfctl status` first. This needs no
lock. It still depends on one agent writing that line and the next one following
it, and nothing stops the second run when either of them doesn't.

## Owns truth

wfctl answers "is a verify still running in this worktree?". The operating system
drops the lock once every process holding it has ended, so wfctl has no saved
state to clean up after a crash.

The agent can't answer it. A restarted session has no list of the commands the
last session started, and the handoff was written before they finished.

## Considered

- Keep the lock in the branch's state folder, beside `verify.json`. We didn't
  choose this because the folder follows the branch. If the worktree switches
  branches during a run, a second verify would find a different lock and start.
- Save the process ID in a file. We didn't choose this because a killed run
  leaves its ID behind, and someone then has to clear it.
- Let wfctl alone hold the lock. We tested this by killing the process that held
  the lock. Its child kept running with the lock free, so a second verify could
  start beside the first one's tests.
- Wait for the first run to finish. We didn't choose this because a waiting
  command looks stuck to an agent, which might stop it and start again.

## Consequences

- Two worktrees never block each other, since each has its own git folder.
- The refusal names the commit, the start time, and the full path of the record
  the first run will write, which stays correct if the branch changes.
- If wfctl was killed, the refusal says that no result is coming, and to wait for
  the tests to end or stop them.
- If a killed run's tests left a background service running, the lock stays held
  until that service stops. A run that ends normally releases the lock itself, so
  a leftover service doesn't hold it.
- If wfctl can't create the lock file, it prints a warning and runs the verify
  without it. The lock saves time, and a verify that can't run would block the PR.
- A command in the `verify` list that runs `wfctl verify` in the same worktree is
  refused, so that run fails.
- The `/end-session restart` instructions still change, so the next session checks
  `wfctl status` before it starts a verify.

## Log

- 2026-12-23  proposed    — #1370, brainstorm level 2

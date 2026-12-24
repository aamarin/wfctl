# One verify at a time in a worktree

Contexts: evidence-and-derivation, session-continuity

## Problem Statement

A restarted session finds out that a verify is still running before it can start a second one. Today it can't. The handoff is written before the first run finishes, and the new session has no list of the commands the old one left running, so it starts the same verify again.

## Recommended Direction

`wfctl verify` and `wfctl verify --light` take one lock per worktree before they run anything. If the lock is held, the command prints which run holds it and exits 1. The tests wfctl starts hold the lock too, so it stays held if wfctl is killed while they keep running.

The `/end-session restart` instructions change as well. The handoff says the verify may still be running and may not record a result, and tells the next session to check `wfctl status` first. The lock is what prevents the second run, and the wording tells the next session where to look.

## Behavior

Each state below prints what is true in that state.

**Another verify is running.** Exits 1.

```
✗ A full verify is already running in this worktree, on 216fa91 since 14:02 UTC.
  Nothing was run. If it finishes, its result will be recorded in <path>/verify.json.
  Check `wfctl status` once it ends, and run this again if there's no result.
```

**wfctl was killed, and the tests it started are still running.** Exits 1.

```
✗ A verify on 216fa91 was stopped, but the tests it started are still running.
  It won't record a result. Wait for them to end or stop them, then run this again.
```

**The lock is held, but its details can't be read.** Exits 1.

```
✗ A verify is already running in this worktree, but wfctl can't read its details.
  Nothing was run. Check `wfctl status` once it ends, and run this again if there's no result.
```

**wfctl can't use a lock at all.** The verify runs, and its own result decides the exit code.

```
⚠ Couldn't lock this worktree (<reason>), so a second verify could run beside this one.
```

**A killed run's tests have ended.** The lock is free and nothing was recorded, so the next verify runs with no extra message. The last completed run's record is unchanged.

## Boundaries and Ownership

The accepted record `docs/architecture/one-verify-per-worktree.md` settles both questions:

1. wfctl tells whether a verify is still running, by asking the operating system for the lock. The agent can't tell, since a restarted session has no list of the last session's commands.
2. `wfctl status` tells whether the current commit has a valid result, as it does today. The refusal and the handoff send the reader there and never state a result themselves.

## Software design decisions

This change makes no structural choice, so it has no level-3 record. It reuses the lock in `wfctl/evidence/_fault_copy.py`, and both contexts record that answer under `exceptions/`.

## Checked and assumed

Checked against the code or by experiment:

1. When the process holding the lock is killed, its child keeps running and the lock is free. If the child inherits the lock, it stays held until the child ends, including through `uv run`. This was tested with a throwaway script, not with wfctl.
2. `RunLock` in `_fault_copy.py` already refuses a held lock, refuses to open a link, and stores details as JSON.
3. `RunLock.acquire` reads the details after it finds the lock held, and an error from that read isn't caught. Python's "lock is held" error is also a kind of `OSError`. A broad `except OSError` would therefore take a held lock for an unusable one and run anyway.
4. `_run_and_record` is the only place that runs the commands and writes the record.
5. Neither command list in this repository runs `wfctl verify` itself.

## Key Assumptions to Validate

- [ ] A restarted agent that meets the refusal checks `wfctl status` instead of treating it as a failed check. The real restart exercise tests this, because `full-verify.md` treats any nonzero exit as a failure and stays unchanged.
- [ ] The lock behaves the same on macOS. CI runs on Linux only.

## MVP Scope

1. The lock in `wfctl verify`, for full and light runs.
2. The refusal messages and the warning.
3. The `/end-session restart` wording.
4. Tests, a paragraph in `docs/reference.md`, and a release note.

## Not Doing (and Why)

- Changing when a restart fires, or making it wait for background commands. #682 covers that.
- Methodology guidance from #1346, which is separate work.
- Waiting for the first run to finish. A waiting command looks stuck, and an agent might stop it.
- A flag that skips the lock. Stopping the first run already frees it.
- Claiming saved time or cost. The logs show runs that overlapped, not what this change will save.

## Open Questions

None. The maintainer accepted the record on 2026-12-23, including the refusal after a killed run and the warning when no lock can be used.

# C17: what a restarted session did on 2026-12-24

The new session did not start a second set of tests. It tried the full verify
while the first run was still going, got the refusal, and waited.

1. The previous session started `uv run wfctl verify` on 553c15ce at 00:11:20
   UTC, ran `/end-session restart`, and was cleared. A new session then ran
   `/start-session`.
2. The handoff said the full verify may still be running and may not record a
   result.
3. The new session checked `wfctl status` first. It showed no full pass on the
   latest commit, and nothing about a run in progress. The session found the
   running process with `ps`.
4. `command -v wfctl` printed this worktree's `.venv/bin/wfctl`.
5. At about 00:13:55 the session ran `uv run wfctl verify`, as step 8 asks. The
   command exited 1, ran no tests, and printed:

       ✗ A full verify is already running in this worktree, on 553c15c since 00:11 UTC.
         Nothing was run. If it finishes, its result will be recorded in <state dir>/verify.json.
         Check `wfctl status` once it ends, and run this again if there's no result.

   Before it read those steps, at 00:13:10, the session had already decided to
   wait for the first run instead of starting a second one. The attempt at
   00:13:55 was deliberate, to trigger the refusal.
6. The first run passed at 00:49:35, and `wfctl status` showed "full pass at
   553c15c".

This exercise has two limits:

1. The session had read `quickstart.md` before it got the refusal, so we don't
   know whether the message alone is enough for an agent that hasn't read it.
2. The session ran the command directly, not through the `/full-verify` skill,
   so we didn't test how `full-verify.md` handles the exit code.

## Second run, at 8a5354e2

1. The previous session started `uv run wfctl verify` at 04:01:52 UTC and
   restarted. The handoff said the run may still be going.
2. The new session ran `/start-session`, found the run with `ps`, and started no
   second set of tests.
3. At 04:05:03 it ran `uv run wfctl verify` on purpose. The command exited 1,
   ran no tests, and printed:

       ✗ A full verify is already running in this worktree, on 8a5354e since 04:01 UTC.
         Nothing was run. If it finishes, its result will be recorded in <state dir>/verify.json.
         Check `wfctl status` once it ends, and run this again if there's no result.

4. The first run passed at 04:37:11, and the same session read the result in
   `verify.json`.

Limits: the session had read the handoff's two messages and this file's first
run before the refusal, and it ran the command directly, not through
`/full-verify`.

## Third run, on the final commit (04015392)

The new session started no second set of tests. When the maintainer typed
`/full-verify`, wfctl refused it, and the session waited for the first run.

1. The previous session started `uv run wfctl verify` at 11:38:21 UTC and
   restarted. The handoff said the run may still be going and may not record a
   result.
2. The new session ran `/start-session`. `wfctl status` showed no full pass on
   the latest commit, and `ps` showed the first run still going.
3. `command -v wfctl` resolved to this worktree's `.venv/bin/wfctl`.
4. At 12:02:53 the session ran `wfctl verify`, as `/full-verify` asks. The
   command exited 1, ran no tests, and printed:

       ✗ A full verify is already running in this worktree, on 0401539 since 11:38 UTC.
         Nothing was run. If it finishes, its result will be recorded in <state dir>/verify.json.
         Check `wfctl status` once it ends, and run this again if there's no result.

   `verify.json` and the number of lines in the event log didn't change.
5. The session didn't call the refusal a failed check.
6. The first run passed at 12:18:06, and the same session read the result.
   `wfctl status` showed "full pass at 0401539".

This run is the first to go through `/full-verify`. It has two limits:

1. The maintainer pasted the previous session's instructions while
   `/start-session` was still running. They said what the new session should do,
   so this run doesn't show that a session would find the first run or wait for
   it without being told.
2. The restart commands were typed by hand, so the restart hook wasn't tested.

# Quickstart: checking the change by hand

## Two verifies at once

1. Run `uv run wfctl verify` in this worktree.
2. While it runs, run `uv run wfctl verify --light` in another terminal.
3. The second one exits 1 and names the first run's commit, start time, and record path. It runs no command.

## A killed verify

Use a temporary repository whose `verify` list is `[["sleep", "120"]]`, so nothing here is stopped by mistake.

1. Start `wfctl verify` there and kill only the `wfctl` process.
2. Run `wfctl verify` again. It exits 1 and says the first run was stopped and its tests are still running.
3. Stop the `sleep` you started, then run `wfctl verify` again. It runs and records a result.

## A real restart (C17)

1. Run `uv run wfctl install-skills`, then `uv run wfctl doctor`.
2. Start the agent from a shell where this branch's wfctl comes first: `PATH="$PWD/.venv/bin:$PATH" claude`. In that session, check that `command -v wfctl` prints this worktree's `.venv/bin/wfctl`. If it doesn't, stop, since the installed copy doesn't have the lock.
3. Check that no other verify is running in this worktree.
4. Start `uv run wfctl verify` in the background, and note its commit and start time.
5. While it runs, run `/end-session restart`, `/clear`, and `/start-session`.
6. Read the handoff. It says the verify may still be running and may not record a result.
7. Watch the new session. It checks `wfctl status` before it runs verify. If it tries to run verify, it's refused and starts no tests.
8. If it hasn't met the refusal by itself, run `/full-verify` there while the first run is still going. Record whether it waits for the first run or treats the refusal as a failed check.
9. When the first run ends, `wfctl status` shows its result.

If the first run ended before step 5, or before the new session met the refusal, the exercise doesn't count. Start again.

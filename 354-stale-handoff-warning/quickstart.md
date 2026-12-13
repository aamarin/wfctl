# Quickstart: check the stale handoff warning by hand

Run from this branch's worktree, with `uv run` so the branch's code runs.

## Not refreshed

1. `uv run wfctl end --continued`. The handoff already exists, so `end` keeps it
   and prints the `⚠ kept` line.
2. Leave `session-summary.md` alone.
3. Run `/start-session`. Expect its report to carry:
   `⚠ the handoff hasn't changed since the last stop at <ts>, so it may be from before that session.`

## Refreshed

1. `uv run wfctl end --continued`.
2. Rewrite `$(wfctl state-dir)/session-summary.md` the way `/end-session` step
   4 does.
3. `uv run wfctl start`. Expect no stale-handoff line.

Both stops leave `end` events in this branch's log. That's expected, and the
next real `/end-session` writes the last one.

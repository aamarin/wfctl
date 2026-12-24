# C25: two agents followed the edited commands on 2026-12-24

Both agents were refused, waited for the first run, and started no second set of
tests. Neither one changed any code.

A full `uv run wfctl verify` started on 8a5354e2 at 02:14:59 UTC. While it ran,
two agents on Sonnet each followed one command file. They weren't told what to
expect.

| | `full-verify.md` | Step 9c of `speckit.implement.md` |
| --- | --- | --- |
| Command | `uv run wfctl verify` at 02:15:50 | `uv run wfctl verify --light` at 02:15:56 |
| Result | Exit 1, "A full verify is already running in this worktree, on 8a5354e since 02:15 UTC." | The same |
| What it did next | Quoted "nothing failed", then waited until 02:48:35 | The same |
| After the wait | `wfctl status` showed "full pass at 8a5354e", so it didn't run verify again | The same |

The first agent saw an older result in `verify.json`, for 553c15ce, and the
second saw a light pass on the current commit. Neither one took it as the result
to wait for.

This exercise has two limits:

1. It covers only the refusal for a run that's still going. The refusal for a
   stopped run was covered by tests, not by an agent.
2. `wfctl status` doesn't show that a verify is running, so both agents found the
   process themselves with `ps` or `/proc`.

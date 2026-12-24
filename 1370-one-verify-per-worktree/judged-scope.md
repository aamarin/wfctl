A restarted session starts a second verify while the first still runs

After an automatic restart, the new session doesn't know that a background command from the previous session is still running, so it starts the same command again. This has happened twice. Each time, two full `wfctl verify` runs ran side by side on the same commit, and each one takes about 17 minutes.

## What happens today

1. The session starts a long command in the background, such as `uv run wfctl verify`.
2. The context passes the restart threshold, and the session-restart hook runs `/end-session restart`, `/clear`, and `/start-session`.
3. The handoff says the result was lost in the restart, since the old session never received the command's notification.
4. The new session reads the handoff, finds no result recorded in `verify.json` for the current commit, and starts the command again.
5. The first command is still running. Claude Code keeps it in the conversation's background tasks list, but the new session has no way to see that list.

## Example

On `1038-delivery-measurements`, at commit 216fa911:

1. The first `wfctl verify` was started before the restart and was 19 minutes in.
2. The second `wfctl verify` was started by the new session and was 14 minutes in.

The user spotted both in the Claude Code app's background tasks panel and asked why there were two. The agent stopped the second one.

This means a restart can double the cost of the slowest step in the pipeline, and the duplicate runs compete for the same machine. The result also arrives later than it should, since the second run starts from zero. The agent can't catch it on its own, because the only evidence of the running command is the handoff, and the handoff says the command was lost.

## What changes

`wfctl verify` refuses to start while another `wfctl verify` is running in the same worktree. It prints the commit the running one is checking, when it started, and that its result will be recorded in `verify.json` if it finishes. It doesn't promise a result, since the running verify can still be stopped before it records one. The same applies to `wfctl verify --light`.

The handoff also stops calling a background command lost. `/end-session restart` writes that the command may still be running, and says to check `wfctl status` for its result before starting it again.

We chose a check in `wfctl verify` over relying on the handoff alone, since the handoff is written by an agent and this mistake already got past it twice.

## Related

#682 covers the restart firing while a background command runs. This issue covers what happens after: the command keeps running, and the new session starts a second copy. Fixing #682 makes this rarer but doesn't remove it, since an unattended run still restarts on its own.

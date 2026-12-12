# Quickstart: check the restart by hand

These steps exercise the change in a real pane. They're walkthroughs C8 and C9
in `test-plan.md`.

## Setup

1. Create a scratch git repository with a workmux worktree for a test issue, so
   `workmux send <handle>` reaches it.
2. Install the branch's skills there with `uv run wfctl install-skills --agent
   claude` from this worktree, so `/start-session` and `/end-session` exist.
3. Start Claude Code in that pane with `WFCTL_RESTART_THRESHOLD=20000`, a value
   a few turns cross.

## C8: the pane runs what was sent

1. Run `/start-session` in the pane, then chat until the hook decides `end`.
2. Read what the pane ran: the transcript's user turn, and the `prompt` event in
   `$(wfctl state-dir)/events.jsonl`.
3. Repeat 5 times with each delivery `research.md` R3 lists, and record each
   result in `test-plan.md` under `Implementation`.

## C9: a conversation without a session gets the notice

1. Run `/start-session` in a second Claude Code conversation on the same
   branch, so the first conversation no longer holds it.
2. Chat in the first conversation until it crosses the threshold.
3. Confirm the pane shows the `hold-session` notice from
   `contracts/restart-notices.md`, and that `events.jsonl` has a
   `session-restart` event with `decision: hold-session` and no
   `session-restart-send` after it.

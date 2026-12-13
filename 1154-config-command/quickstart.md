# Walkthroughs

Both need the branch installed (using `uv tool install --force` from the worktree), and `install-skills` run.

## Scopes (SC-002)

In a clone with a main checkout and two linked worktrees, and a second, unrelated clone:

1. In one linked worktree, run `wfctl config review code -m sonnet` and approve it.
2. Run `wfctl config review --show-origin` in all four. The three from one clone show `clone`, and the other shows `wfctl.json`.
3. In the second linked worktree, run `wfctl config review code -m opus -b`. Only that branch shows `opus`.
4. Run `wfctl config review --unset -b` there, then `wfctl config review --unset`. All four show the committed panel.

## Requested model (FR-011)

1. Set `wfctl config review code -m sonnet`.
2. Run a real review of a small change.
3. Read each reviewer's log and check that it ran on Sonnet.
4. Remove the override.

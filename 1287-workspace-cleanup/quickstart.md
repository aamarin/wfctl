# Quickstart: walkthroughs for #1287

Run these after the code is done. They need real workmux and the branch's wfctl installed as the bare `wfctl`, since the hook calls it.

## Setup

1. `uv tool install --force .` from the worktree.
2. Make a throwaway repository with an `origin` (a bare repository), a spec store with its own bare remote, and a state repository with its own bare remote. Add a `.workmux.yaml` with this repository's `pre_remove` hook.
3. `workmux add` three worktrees: `1-merged`, `2-unmerged`, `3-dirty`. Commit in each, merge `1-merged` and `3-dirty` into `main` with `--no-ff`, push, and leave an uncommitted edit in `3-dirty`.

## W0: does `workmux remove` prompt? (first, before code)

Run `workmux remove 2-unmerged < /dev/null` on a scratch worktree. Done 2026-12-18: the plain form prompts and aborts with exit 0, and `workmux remove -k` removes without one.

## W1: one merged, one unmerged, one dirty (C13)

1. Run `/wfctl-workspace-cleanup` from `main`.
2. The list shows `1-merged` as remove, `2-unmerged` as "not merged", and `3-dirty` as "uncommitted changes".
3. Approve. `1-merged` is gone, and `git log` on the spec store's remote shows a commit holding `1-merged/measurement.json`.
4. Add a fourth merged worktree with nothing to remove from the list, and check the skill says so and asks nothing (O20).

## W2: unreachable spec store (C14)

Point the spec store's remote at a path that doesn't exist, merge a worktree, and run the cleanup. The worktree stays, and the report names `wfctl store specs`.

## W3: held state lock (C15)

Create `.git/index.lock` in the state repository, start the cleanup, and delete the lock once the hook has warned that the state push was skipped. The final line reports the state push.

## Afterwards

Reinstall from `main`: `uv tool install --force /home/pfms/wfctl`.

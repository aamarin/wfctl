# Quickstart: check the feature by hand

Use a throwaway folder and a throwaway state folder for all of it. Never run it against a real worktree.

1. Make a bare remote, a clone with `main` pushed, and a linked worktree on `40-feature`.
2. Set `XDG_STATE_HOME` to an empty throwaway folder, and leave `WFCTL_STATE_DIR` unset. The state folder and the private folder are both under it.
3. Commit in the worktree, and write `reviews/code/runs/001/run.json` in the state folder with that commit as `head`.
4. Run `git reset --hard origin/main` in the worktree, so the branch drops the commit.
5. Run `uv run wfctl hook worktree-remove <worktree> 40-feature`. It prints that 1 commit was kept and exits 0.
6. Clone the remote into a new folder. `git cat-file -e <sha>` fails there.
7. Run the two restore commands from `docs/reference.md`. `git rev-parse HEAD` prints the same SHA.
8. For the timing check (SC-005), clone this repository into the throwaway folder, give the branch 9 dropped commits, and time step 5 with and without their run records.

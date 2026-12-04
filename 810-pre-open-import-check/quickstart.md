# Quickstart: try the import checks in pre-open

From a worktree of this repository, with the change installed through
`uv run`:

1. Add a module under `wfctl/evidence/` that imports `wfctl.session._restart`
   (a module inside another context's package), commit it, and run `uv run
   wfctl pre-open`. It prints `✗ to fix` with the import check's output, and
   exits 1.
2. Revert that commit. Add an empty `wfctl/_new.py`, add `_new.py evidence`
   to `.github/scripts/check_imports.baseline`, commit both, and run `uv run wfctl
   pre-open`. It prints the addition under `⚠ needs a person`, and exits 1
   with auto-approve off.
3. Turn auto-approve on and run it again. It exits 0 and says the problem goes
   in the PR body. `uv run wfctl status` shows `pre-open` done.
4. Revert that commit, and run it again. It prints `✓ pre-open: nothing found`.
5. Time each run with `time uv run wfctl pre-open`, and compare it against
   the same command on `main`. The difference is under 2 seconds (SC-004).

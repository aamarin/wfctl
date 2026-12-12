# Quickstart: checking the built-in GitHub backend by hand

Run these from the `266-tracker-file-refresh` worktree, with `uv run` so the branch's code runs.

1. Reinstall from the branch, then look at what changed:
   ```bash
   uv run wfctl install-skills --prune --yes --agent claude
   ls .agents/trackers/ 2>/dev/null    # empty or missing
   ```
   The install prints the removal line once. A second run prints nothing about trackers.
2. Run a GitHub verb with no copy on disk:
   ```bash
   uv run wfctl issue view 266
   uv run wfctl tracker-check github
   ```
3. Check `doctor` with an unrecorded copy:
   ```bash
   echo '{}' > .agents/trackers/github.json
   uv run wfctl doctor            # ℹ … isn't used; exit 0
   rm .agents/trackers/github.json
   ```
4. Build the wheel and run the contents check, as its docstring says.

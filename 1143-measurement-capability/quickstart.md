# Quickstart: validating delivery measurement

1. `uv run wfctl verify` passes.
2. `uv run wfctl install-skills`, `uv run wfctl doctor`, and `uv run wfctl check config` are clean.
3. Add the `measure` label to an issue, work in its worktree, and run `uv run wfctl measure`. The spec folder holds `measurement.json`, `measurement-records.jsonl`, and `measurement.md`.
4. Run it again. The totals and the records that were already there are unchanged.
5. Run the current script, `docs/architecture/scans/1062-measure.py`, over the same range with `--recover`, compare its totals with the command's, and explain any difference.
6. Start a review with `--reason first`, finish it, and check that the run shows the reason.
7. Run `/plan-review` and check that its scan section has a `Reason` line.

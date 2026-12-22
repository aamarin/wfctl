# Quickstart: one review round with the new report

1. The panel reports three findings. The agent opens each cited file, decides each one, and fixes the first.
2. It writes the table: an `applied` row for the fix, a `deferred` row with `material` `no`, `requirement`, and `decides` `agent`, and an `unverified` row with `decides` `maintainer` and a `decision`. A code review group that doesn't run `testing-review` can't record `escalated`, so the maintainer row uses `unverified`.
3. It runs `wfctl review findings code --file table.json`. A row missing a field is refused, and the agent fixes the table.
4. It reports to the maintainer: the maintainer's finding first, with the problem, what it causes, the recommendation, what a yes covers, and the question. Then a table of the other two, and one line naming the checks it ran and the ones it left alone.
5. When the maintainer asks about the deferred finding, the agent gives its investigation from the record and the run.

Verify with `uv run pytest -q tests/test_findings.py tests/test_rounds.py tests/test_scope.py`, then `uv run wfctl install-skills` and a read of step 8 and `references/finding-judgment.md` on the installed tree.

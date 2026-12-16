# Quickstart: checking stage attribution

1. Run the tests:

   ```bash
   uv run pytest -q tests/test_measure_activity.py tests/test_measure_summary.py tests/test_measure_claude.py tests/test_measure_records.py
   uv run ruff check wfctl/ tests/
   uv run mypy
   ```

2. Measure this branch, and check that the delivery isn't zero and the attribution line is there:

   ```bash
   uv run wfctl measure
   ```

3. Reclassify the three comparison branches from their records files alone, under `classify 3`, and compare each stage with the `classify 2` summary already stored beside it. Run it from the repository root with `uv run python`, reading the files read-only, and write the result to `comparison.md` in this spec folder. For each branch, record:

   1. Each stage's calls and output tokens under both versions.
   2. The unattributed share and its reasons.
   3. A hand-checked sample of ten coordinator calls around two `review-complete` events, with the label each version gave and what the transcript shows, where the log still exists.

4. Read the comparison for any drop in review tokens described as a saving. It's a change in attribution only.

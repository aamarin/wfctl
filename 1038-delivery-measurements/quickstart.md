# Quickstart

1. Save a testing review round with `uv run wfctl review findings --report testing-review --file <table>`, then check that the branch's `events.jsonl` (in the folder `wfctl state-dir` prints) ends with a `review-round` line.
2. Run `uv run wfctl measure`, then read `measurement.json`: `schema` is 2, every review has `kind` and `ownership`, and the `ownership` block is there with `shared: false` on a branch with its own folder.
3. For a shared folder, run the C13 and C18 tests, which build two siblings in one epic folder: `uv run pytest -q tests/test_measure_collect.py -k shared`.
4. Run the full bar: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, then `uv run wfctl verify`.

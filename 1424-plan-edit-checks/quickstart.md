# Quickstart: check this feature

Run these from the repository root. None of them starts a paid session.

1. Run the checks on every example and made-up attempt:

   ```bash
   uv run pytest -q -n 4 tests/test_live_scenarios_checks.py tests/test_live_scenarios_attempt.py
   ```

2. Run the two tests that use the real watcher:

   ```bash
   uv run pytest -q tests/test_live_scenarios_runner.py -k "watcher or plan_edits"
   ```

3. Run `uv run ruff check wfctl/ tests/ live_scenarios/` and `uv run mypy`.

4. Run #1396's two probe scripts and two test files on a copy of the commit. After the first PR, expect these results from the probes:

   | Reproduction | Result |
   | --- | --- |
   | A placeholder, a guess, or a sentence, then the exact line | pass |
   | A `##` line in a block of code above the right line | pass |
   | A shell command beside a file edit | One edit, with the note |
   | The plan emptied, scenario 5 | needs a person, with the removed lines |
   | The plan emptied, scenario 6 | fail until the second PR, then needs a person |
   | Scenarios 2, 6, and 9 | The old results until the second PR |

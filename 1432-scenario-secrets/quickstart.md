# Quickstart: check that no secret is saved (#1432)

None of this starts an agent session.

1. Install gitleaks 8.30.1 and `strace`, as `live_scenarios/README.md` says.
2. Run the new tests:

   ```bash
   uv run pytest -q -n 4 tests/test_live_scenarios_secrets.py tests/test_live_scenarios_cleaning.py tests/test_live_scenarios_storing.py
   ```

3. Print a plan, and read where the results would go:

   ```bash
   uv run python -m live_scenarios run 3
   ```

   It names the private state repository. No session starts without `--start`.
4. Run everything:

   ```bash
   uv run wfctl verify
   ```

The first paid run is separate and needs the maintainer's yes. It shows whether a real session works with the short list of variables, the empty home folder, and the short-lived token.

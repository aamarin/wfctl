# Quickstart: check that evidence stays here (#1432)

None of this starts an agent session.

1. Install `strace`, as `live_scenarios/README.md` says.
2. Run the new tests:

   ```bash
   uv run pytest -q -n 4 tests/test_live_scenarios_record.py tests/test_live_scenarios_sending.py tests/test_live_scenarios_storing.py
   ```

3. Print a plan, and read where evidence stays and where the record goes:

   ```bash
   uv run python -m live_scenarios run 3
   ```

4. Run everything:

   ```bash
   uv run wfctl verify
   ```

The first live run is separate and needs the maintainer's yes. It shows whether a real session works with the short list of variables, the empty home folder, and the short-lived token.

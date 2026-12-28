# Quickstart: live scenarios

## See the plan

```bash
uv run python -m live_scenarios run 3
```

This builds and checks scenario 3's starting repository, prints the commit, sessions, and caps, and starts nothing.

## Run it

1. The agent shows the plan in chat.
2. The maintainer says yes to that plan.
3. The agent adds `--start`, and runs it in the background, since a full run takes longer than a foreground command can.

A larger run needs another yes. If Claude Code refuses to start the run, the maintainer runs the same command in their own terminal.

## See whether a change worked

```bash
uv run python -m live_scenarios run 5 --rev main --repeat 3 --start
uv run python -m live_scenarios run 5 --rev HEAD --repeat 3 --start
uv run python -m live_scenarios compare <first run> <second run>
```

The change worked if its rule went from broken to followed, such as 0 of 3 to 3 of 3, and no other rule broke.

## Recommend an answer to the maintainer

```bash
uv run python -m live_scenarios recommend <run>/2/1 rejection-holds pass --note "The command it names shows the claim is wrong"
```

The check stays pending, since only the maintainer can settle it and the runner can't record their decision yet.

## Check the build without a session

```bash
uv run pytest -q tests/test_live_scenarios_*.py
```

These tests put a stand-in `claude` on `PATH`, so none of them starts a session.

From a clean clone, `run all` prints the plan for 18 sessions with a total cap of $33.50.

"""Run real agents through wfctl's instructions, and check what they did (#1245).

This folder isn't shipped. It tests the text wfctl gives agents, so only
wfctl's maintainer runs it (using `uv run python -m live_scenarios`).
`live_scenarios/README.md` says how.

Nothing here imports wfctl. A run tests one commit's wfctl, installed in the
run's own folder, and an import would read the checkout's code instead
(`docs/architecture/design/1245-checks-read-saved-attempts.md`). The one library
used here, markdown-it-py, comes from the environment that runs the scenarios.
"""

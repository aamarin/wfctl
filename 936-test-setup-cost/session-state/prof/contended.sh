#!/usr/bin/env bash
# Timed xdist runs with a serial full suite running beside each one, as a
# second worktree's suite would. The background suite is killed after each run.
# usage: contended.sh <counts...>
set -u
P=/home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/prof
for n in "$@"; do
  .venv/bin/pytest -q -p no:cacheprovider >/dev/null 2>&1 &
  bg=$!
  sleep 20
  out=$(uv run --with pytest-xdist python "$P/run.py" python -m pytest -q -p no:cacheprovider -n "$n" -rf 2>&1)
  kill "$bg" 2>/dev/null; wait "$bg" 2>/dev/null
  echo "contended n=$n $(echo "$out" | tail -1) $(echo "$out" | grep -E ' passed| failed' | tail -1) $(echo "$out" | grep '^FAILED' | tr '\n' ' ')"
done

#!/usr/bin/env bash
# A/B the repo fixtures: alternate full or partial runs with the copied
# fixtures and the built ones (AB_BUILT=1), ROUNDS times.
# usage: ab.sh <label> <rounds> [pytest args...]
set -u
P=/home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/prof
label=$1; rounds=$2; shift 2
for r in $(seq "$rounds"); do
  for variant in copied built; do
    if [ "$variant" = built ]; then export AB_BUILT=1; else unset AB_BUILT; fi
    out=$(uv run python "$P/run.py" .venv/bin/pytest -q -p no:cacheprovider "$@" 2>&1)
    echo "$label $variant round$r $(echo "$out" | tail -1) $(echo "$out" | grep -E ' passed| failed' | tail -1)"
  done
done

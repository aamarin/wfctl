#!/usr/bin/env bash
# Full runs at each worker count, copied fixtures, through run.py.
# Waits up to 10 min for the 1-min load to drop under 1.5 before each run.
# usage: xdist.sh <label> <counts...>   (0 = no xdist)
set -u
P=/home/vscode/.local/state/wfctl/wfctl/936-test-setup-cost/prof
label=$1; shift
for n in "$@"; do
  for _ in $(seq 60); do
    awk '{exit !($1 < 1.5)}' /proc/loadavg && break; sleep 10
  done
  if [ "$n" = 0 ]; then args=(); else args=(-n "$n"); fi
  out=$(uv run --with pytest-xdist python "$P/run.py" python -m pytest -q -p no:cacheprovider "${args[@]}" 2>&1)
  echo "$label n=$n $(echo "$out" | tail -1) $(echo "$out" | grep -E ' passed| failed' | tail -1)"
done

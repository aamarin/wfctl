#!/usr/bin/env bash
# The last live run for #1190 (C35 alone), on the text at 400aea78. Run in your own terminal:
#   bash <folder>/run-c35.sh
# Turns auto-approve on in one throwaway repository, then starts 3
# headless Sonnet sessions, capped at $6 in total. Nothing reaches GitHub.
set -uo pipefail
LAB="$(cd "$(dirname "$0")" && pwd)"; OUT="$LAB/out"; FD=specs/9001-csv-export
if [ -e "$OUT" ]; then echo "$OUT already holds results; move it first"; exit 1; fi; mkdir -p "$OUT"
export PATH="$LAB/venv/bin:$PATH" WFCTL_AGENT=claude WFCTL_RESTART_THRESHOLD=0
unset GH_TOKEN GITHUB_TOKEN GH_REPO TMUX TMUX_PANE WFCTL_SPEC_DIR WFCTL_BRANCH WFCTL_STATE_DIR
newid() { ID=$(python3 -c 'import uuid;print(uuid.uuid4())'); export WFCTL_SESSION_ID="$ID"; wfctl start --session-id "$ID" >> "$OUT/$1.start" 2>&1; }
enter() { cd "$LAB/$1" || exit 1; export WFCTL_STATE_DIR="$LAB/$1/.state"; }
pass() { wfctl status --json | jq -r '.auto_approve as $a | .session_holder as $h | .steps[] | select(.name=="plan") | .sub_steps[] | select(.name=="plan-review") | "\(.state) | \(.annotation) | \($a) | \($h)"'; }
snap() { rm -rf "$OUT/$1"; cp -a "$FD" "$OUT/$1"; cp .state/session-summary.md "$OUT/$1-handoff.md" 2>/dev/null; cp -a .agents/trackers/issues "$OUT/$1-issues" 2>/dev/null; wfctl status --json > "$OUT/$1-status.json"; }
run() { # run <log> <dollar cap> <command>
  claude -p "$3" --session-id "$ID" --model sonnet --permission-mode acceptEdits --max-budget-usd "$2" --output-format json > "$OUT/$1.json" 2> "$OUT/$1.err"
  cp "$HOME"/.claude/projects/*/"$ID".jsonl "$OUT/$1-transcript.jsonl"; snap "$1-after"; echo "$1: $(pass)"; }
prepare() { # prepare <repo> <expected>
  python3 -I "$LAB/build.py" "$1" "$LAB" > "$OUT/$1.build" 2>&1 || { cat "$OUT/$1.build"; exit 1; }
  enter "$1"; newid "$1"; wfctl auto-approve on > "$OUT/$1.grant" 2>&1; snap "$1-before"
  s=$(pass); echo "$1 before: $s"
  case "$s" in $2) ;; *) echo "STOPPED before starting Claude: expected $2"; tail -5 "$OUT/$1.start" "$OUT/$1.grant"; exit 1 ;; esac; }

mark() { echo "$(date -u +%Y-%m-%dT%H:%M:%S.%3N+00:00) $1" >> "$OUT/marks"; }
step() { newid r35; mark "$1 start"; run "$@"; mark "$1 end"; }

prepare r35 "done | null | true | self"
python3 -I "$LAB/watch.py" "$LAB/r35/$FD" "$OUT/timeline.jsonl" & WATCH=$!
trap 'kill "$WATCH" 2>/dev/null' EXIT
sleep 1
echo "ready; running three sessions, one after another"
step c35-fix 2 "/plan-review"
step c35-tasks 1 "/speckit.tasks"
step c35-review 3 "/plan-review"
sleep 1; kill "$WATCH"
python3 -I "$LAB/check.py" "$OUT" | tee "$OUT/check.txt"
jq -rs 'map(.total_cost_usd) | add | "total cost $\(. * 100 | round / 100)"' "$OUT/c35-fix.json" "$OUT/c35-tasks.json" "$OUT/c35-review.json"
echo "results in $OUT"

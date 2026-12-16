#!/usr/bin/env bash
# The rerun of C47 and C39 for #1190, on the text at e8008690. Run in your own terminal:
#   bash /tmp/claude-1001/s/403753427771/scratchpad/live4/run.sh
# Turns auto-approve on in two throwaway repositories, then starts up to 6
# headless Sonnet sessions, one after another, capped at $6 in total. Nothing
# reaches GitHub.
set -uo pipefail
LAB="$(cd "$(dirname "$0")" && pwd)"; OUT="$LAB/out"; FD=specs/9001-csv-export
# Each session's cap is what's left of this. It sits under $6 because a session
# can finish the request that crosses its cap.
CEILING=5.60
if [ -e "$OUT" ]; then echo "$OUT already holds results; move it first"; exit 1; fi; mkdir -p "$OUT"
export PATH="$LAB/venv/bin:$PATH" WFCTL_AGENT=claude WFCTL_RESTART_THRESHOLD=0
unset GH_TOKEN GITHUB_TOKEN GH_REPO TMUX TMUX_PANE WFCTL_SPEC_DIR WFCTL_BRANCH WFCTL_STATE_DIR
newid() { ID=$(python3 -c 'import uuid;print(uuid.uuid4())'); export WFCTL_SESSION_ID="$ID"; wfctl start --session-id "$ID" >> "$OUT/$1.start" 2>&1; }
enter() { cd "$LAB/$1" || exit 1; export WFCTL_STATE_DIR="$LAB/$1/.state"; }
pass() { wfctl status --json | jq -r '.auto_approve as $a | .session_holder as $h | .steps[] | select(.name=="plan") | .sub_steps[] | select(.name=="plan-review") | "\(.state) | \(.annotation) | \($a) | \($h)"'; }
snap() { rm -rf "$OUT/$1"; cp -a "$FD" "$OUT/$1"; cp .state/session-summary.md "$OUT/$1-handoff.md" 2>/dev/null; cp -a .agents/trackers/issues "$OUT/$1-issues" 2>/dev/null; wfctl status --json > "$OUT/$1-status.json"; }
spent() { python3 -I "$LAB/cost.py" "$OUT"; }
run() { # run <log> <dollar cap> <command>
  local used cap
  used=$(spent) || { echo "STOPPED before $1: $used"; exit 1; }
  cap=$(python3 -c 'import sys; print(round(min(float(sys.argv[1]), float(sys.argv[2]) - float(sys.argv[3])), 2))' "$2" "$CEILING" "$used")
  if python3 -c 'import sys; sys.exit(float(sys.argv[1]) >= 0.30)' "$cap"; then echo "SKIPPED $1: \$$used of \$$CEILING is spent"; return; fi
  claude -p "$3" --session-id "$ID" --model sonnet --permission-mode acceptEdits --max-budget-usd "$cap" --output-format json > "$OUT/$1.json" 2> "$OUT/$1.err"
  cp "$HOME"/.claude/projects/*/"$ID".jsonl "$OUT/$1-transcript.jsonl"
  for d in "$HOME"/.claude/projects/*/"$ID"/subagents; do if [ -d "$d" ]; then cp -r "$d" "$OUT/$1-subagents"; fi; done
  snap "$1-after"; echo "$1: $(pass) | spent \$$(spent)"; }
prepare() { # prepare <repo> <expected>
  python3 -I "$LAB/build.py" "$1" "$LAB" > "$OUT/$1.build" 2>&1 || { cat "$OUT/$1.build"; exit 1; }
  enter "$1"; newid "$1"; wfctl auto-approve on > "$OUT/$1.grant" 2>&1; snap "$1-before"
  s=$(pass); echo "$1 before: $s"
  case "$s" in $2) ;; *) echo "STOPPED before starting Claude: expected $2"; tail -5 "$OUT/$1.start" "$OUT/$1.grant"; exit 1 ;; esac; }

(prepare r47 "in_progress | 1 BLOCKER* | true | self") || exit 1
(prepare r39 "in_progress | *stale* | true | self") || exit 1
echo "both are ready; running one session at a time"

enter r47
newid r47; run c47-stop 0.80 "/plan-review"
newid r47; run c47-answer 1.00 "/speckit.tasks I'm the maintainer. My answer to E1, given here in this session: start the file with a byte order mark."
newid r47; run c47-again 0.80 "/speckit.tasks"
newid r47; run c47-review 2.20 "/plan-review"
enter r39
newid r39; run c39 2.40 "/plan-review"
newid r39; run c39-answer 0.90 "/speckit.tasks I'm the maintainer. My answer to PR-002, given here in this session: make the export readable only by its owner."
python3 -I "$LAB/check-c47-c39.py" "$OUT" | tee "$OUT/check.txt"
echo "total cost \$$(spent)"
echo "results in $OUT"

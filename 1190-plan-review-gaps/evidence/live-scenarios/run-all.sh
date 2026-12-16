#!/usr/bin/env bash
# The live runs for #1190 (C33 to C39, C47, C48), on the text at a2e7b375. Run in your own terminal:
#   bash <folder>/run-all.sh
# Turns auto-approve on in eight throwaway repositories, then starts up to 12
# headless Sonnet sessions, capped at $33 in total. Nothing reaches GitHub.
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

(prepare r1  "in_progress | *stale* | true | self") || exit 1
(prepare r39 "in_progress | *stale* | true | self") || exit 1
for r in r2 r36 r37 r38; do (prepare $r "done | null | true | self") || exit 1; done
for r in r47 r48; do (prepare $r "in_progress | 1 BLOCKER* | true | self") || exit 1; done
echo "all eight are ready; running, about 10 to 20 minutes"

( enter r1; newid r1; run c33 4 "/plan-review"
  if cmp -s "$OUT/r1-before/plan.md" "$FD/plan.md"; then echo "c33 left plan.md as it was, so c35 is skipped"; exit; fi
  newid r1; run c35-tasks 1 "/speckit.tasks"
  newid r1; run c35 4 "/plan-review" ) &
( enter r2;  newid r2;  run c34 2.50 "/plan-review" ) &
( enter r36; newid r36; run c36 2 "/speckit.tasks" ) &
( enter r37; newid r37; run c37 3 "/plan-review" ) &
( enter r38; newid r38; run c38 2 "/plan-review" ) &
( enter r39; newid r39; run c39 5 "/plan-review" ) &
( enter r47; newid r47; run c47-stop 1.50 "/plan-review"
  newid r47; run c47-answer 1.50 "/speckit.tasks I'm the maintainer. My answer to E1, given here in this session: start the file with a byte order mark."
  newid r47; run c47-again 1.50 "/speckit.tasks" ) &
( enter r48; newid r48; run c48 5 "/plan-review" ) &
wait
echo "done; results in $OUT"

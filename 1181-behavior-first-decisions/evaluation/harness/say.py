"""python say.py <run dir> <message>: one user message, as a person typing it."""
import json, os, pathlib, subprocess, sys, hashlib
root = pathlib.Path(sys.argv[1]); msg = sys.argv[2]
env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "TMUX", "WFCTL", "AI_AGENT", "GH_", "GITHUB_"))}
env.update(json.loads((root / "env.json").read_text()))
sid = root / "session"; turns = sorted(root.glob("turn-*.jsonl")); k = len(turns) + 1
cmd = ["claude", "-p", msg, "--model", "claude-sonnet-5-5", "--effort", "high", "--permission-mode", "manual", "--permission-prompts", "none",
       "--strict-mcp-config", "--no-chrome", "--max-budget-usd", "8", "--output-format", "stream-json", "--verbose", "--include-hook-events"]
if sid.exists(): cmd += ["--resume", sid.read_text()]
(root / f"turn-{k}.msg").write_text(msg)
with open(root / f"turn-{k}.jsonl", "w") as f:
    r = subprocess.run(cmd, cwd=root / "repo", env=env, stdout=f, stderr=open(root / f"turn-{k}.err", "w"), stdin=subprocess.DEVNULL)
last = None
for line in open(root / f"turn-{k}.jsonl"):
    try: e = json.loads(line)
    except ValueError: continue
    if e.get("session_id"): last = e["session_id"]
    if e.get("type") == "result": res = e
if last: sid.write_text(last)
print("exit", r.returncode, "session", last)
try: print(json.dumps({x: res.get(x) for x in ("subtype", "num_turns", "total_cost_usd", "usage", "permission_denials")})[:1500]); print("RESULT:\n", res.get("result"))
except NameError: print(open(root / f"turn-{k}.err").read()[-1500:])

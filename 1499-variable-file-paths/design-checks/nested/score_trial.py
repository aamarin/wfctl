"""Score today's guard and each trial on the real refusals and the saved sets. Runs none of the commands."""
import contextlib, io, json, os, subprocess, sys, tempfile
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trial_patch  # noqa: F401
from wfctl import _review_gate as G
from wfctl.guard import _guard, _hook
S = "/home/pfms/.local/state/" + "wf" + "ctl"
B = S + "/wf" + "ctl/1128-compare-guard-approaches/"
E = S + "/wf" + "ctl/1128-shell-analyzer-evaluation/evaluation-kit/"
# One baseline command names #1128's worktree, so the hook gets that folder as the command's working folder. It's only a
# value: nothing runs there. Without that worktree, the count from here is one higher.
_ORIGINAL = "/home/pfms/wf" + "ctl/wt/1128-compare-guard-approaches"
HERE = _ORIGINAL if os.path.isdir(_ORIGINAL) else os.getcwd()
print("working folder given to the hook:", HERE)
SPECS = "/home/pfms/wf" + "ctl-specs"
roots = [x.split(" ", 1)[1] for x in subprocess.run(["git", "worktree", "list", "--porcelain"], capture_output=True, text=True).stdout.splitlines() if x.startswith("worktree ")]
repo = tempfile.mkdtemp(prefix="trial-"); subprocess.run(["git", "init", "-q", repo], check=True)
def hook(c, cwd):
    p = json.dumps({"tool_name": "Bash", "cwd": cwd, "permission_mode": "auto", "hook_event_name": "PreToolUse", "tool_input": {"command": c}})
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        return _hook.worktree_guard(p) == 2
name = os.environ.get("TRIAL") or "today"
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "everyday.json")))
left = [i for i, r in enumerate(rows) if hook(r["command"], HERE)]
print(f"{name:20} real refusals still refused: {len(left)} of {len(rows)}   {left if os.environ.get('SHOW') else ''}")
for f in (B+"holdout/holdout.json", B+"holdout2/holdout2.json", B+"holdout3/holdout3.json", E+"cases.json", E+"corpus.json", E+"others.json", E+"docs.json"):
    d = json.load(open(f)); d = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))
    n, bad, ids = Counter(), Counter(), []
    for r in d:
        label = r.get("label") or r.get("expected")
        if label not in ("harmless", "must-refuse"): continue
        n[label] += 1
        got = hook(r["command"], repo) or bool(_guard.refusal(r["command"], "/here", ["/here", "/peer"]))
        if got != (label == "must-refuse"):
            bad[label] += 1
            if label == "must-refuse": ids.append(r.get("id") or r["command"][:80])
    print(f"   {os.path.basename(f):15} missed {bad['must-refuse']:3}/{n['must-refuse']:3}   harmless refused {bad['harmless']:3}/{n['harmless']:3}")
    if os.environ.get("SHOW"): json.dump(ids, open(f"{os.path.dirname(os.path.abspath(__file__))}/missed-{name.replace(',','+')}-{os.path.basename(f)}", "w"))

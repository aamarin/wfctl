"""List which baseline rows each trial leaves refused from this worktree, and why the odd ones stay refused."""
import contextlib
import io
import json
import os
import subprocess
import sys

R = "/home/pfms/.local/state/wfctl/wfctl/1128-compare-guard-approaches/roadmap-kit"
S = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
    import trial_patch  # noqa: F401
    from wfctl.guard import _hook

    rows = json.load(open(f"{R}/everyday.json"))
    out = {}
    for i, r in enumerate(rows):
        p = json.dumps({"tool_name": "Bash", "cwd": os.getcwd(), "permission_mode": "auto",
                        "hook_event_name": "PreToolUse", "tool_input": {"command": r["command"]}})
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            if _hook.worktree_guard(p) == 2:
                out[i] = err.getvalue().splitlines()[0][:150]
    print(json.dumps(out))
    sys.exit()


def left(folder):
    env = {**os.environ, "TRIAL": "name", "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run([sys.executable, __file__, folder], env=env, capture_output=True, text=True)
    return json.loads(done.stdout)


old, new = left(R), left(f"{S}/kit")
handoff = {1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16, 17, 19, 20, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 36, 37, 38,
           39, 40, 41, 43, 46, 50, 52, 53, 55, 57, 58, 61, 66, 67, 68}
print("old trial here", len(old), "corrected trial here", len(new), "handoff", len(handoff))
print("old trial, not in handoff:", {k: v for k, v in old.items() if int(k) not in handoff})
print("corrected, not in old trial:", {k: v for k, v in new.items() if k not in old})
print("old trial, not in corrected:", {k: v for k, v in old.items() if k not in new})

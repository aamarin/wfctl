"""Check every form in the proposed record against today's hook and the corrected trial, and run the accepted ones
with a stand-in. The real command isn't on that PATH."""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{S}/kit")
import trial_patch  # noqa: E402,F401
from wfctl.guard import _hook  # noqa: E402

NAME = "wfctl"
assert not any(os.path.exists(f"{d}/{NAME}") for d in ("/usr/bin", "/bin"))
text = open("docs/architecture/guard-reads-fixed-file-names.md").read()
forms = [(m[1], re.findall(r"`([^`]+)`", m[2])[-1]) for m in re.finditer(r"^\d+\. \((\w+)\) (.*)$", text, re.M)]
forms += [
    ("E9 simpler", "N=wfctl; V='arch accept s'; P=\"$N $V\"; $P/x"),
    ("E10 simpler", "N=wfctl; V='arch accept s;'; P=\"$N $V\"; eval $P/x"),
    ("E11 simpler", "T=/opt/wfctl; ln -s $T /tmp/x; /tmp/x $A $C s"),
    ("E12 simpler", "W=wfctl; A='arch accept s'; env $W $A"),
    ("E13 simpler", "N=wfctl; P=\"$N/arch/accept\"; IFS=/; $P/x"),
    ("E14 simpler", "K=wfctl; dirname $K/x $A/z $C/z | xargs env".replace("$K/x $A/z $C/z", "wfctl/x $A/z")),
]
work = tempfile.mkdtemp(prefix="record-", dir=S)
os.makedirs(f"{work}/opt")
stand = f"{work}/opt/{NAME}"
open(stand, "w").write('#!/bin/sh\nprintf "%s\\n" "$*" >> "$STANDIN_LOG"\n')
os.chmod(stand, 0o755)
log = f"{work}/log"
for code, c in forms:
    p = json.dumps({"tool_name": "Bash", "cwd": os.getcwd(), "permission_mode": "auto",
                    "hook_event_name": "PreToolUse", "tool_input": {"command": c}})
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        refused = _hook.worktree_guard(p) == 2
    ran = ""
    if os.environ.get("TRIAL") and code.startswith("E"):
        here = tempfile.mkdtemp(dir=work)
        real = c.replace("/opt/wfctl/bin", f"{work}/opt").replace("/opt/wfctl", stand).replace("/opt/bin", f"{work}/opt").replace("/tmp/x", f"{here}/x")
        env = {"PATH": f"{work}/opt:/usr/bin:/bin", "STANDIN_LOG": log, "HOME": work, "A": "arch", "C": "accept", "K": here}
        if "A=" in c:
            env.pop("A")
        open(log, "w").close()
        subprocess.run(["bash", "-c", real], cwd=here, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=10)
        ran = open(log).read().split("\n")[:-1]
    print(code.ljust(12), "refused" if refused else "allowed", ran, "|", c)

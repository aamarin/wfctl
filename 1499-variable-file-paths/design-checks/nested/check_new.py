"""Check every form in the proposed record: the hook's answer today and with the new rule, and for each accepted form,
what reaches a stand-in, and whether today's guard allows a simpler version that reaches it too.
Each accepted form runs in an empty folder with only the stand-in and /usr/bin on PATH."""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
if len(sys.argv) == 1:  # The parent asks both versions, then compares.
    got = {}
    for mode in ("", "nested"):
        d = subprocess.run([sys.executable, __file__, "child"], env={**os.environ, "TRIAL": mode}, capture_output=True, text=True)
        if d.returncode:
            sys.exit(d.stderr[-1500:])
        got[mode] = json.loads(d.stdout)
    bad = 0
    for (code, kind, form, today, ran), (*_, new, _r) in zip(got[""], got["nested"]):
        want = {"catch": (True, True), "accept": (True, False), "let": (True, False), "simpler": (False, False)}[kind]
        ok = (today, new) == want and (kind not in ("accept", "simpler") or bool(ran))
        bad += not ok
        word = {True: "refused", False: "allowed"}
        print("ok " if ok else "BAD", code.ljust(12), word[today], "->", word[new], ran or "", "" if ok else f"| {form}")
    sys.exit(f"{bad} wrong" if bad else 0)

import trial_patch  # noqa: E402,F401
from wfctl.guard import _hook  # noqa: E402

T = "wfctl"
assert not any(os.path.exists(f"{d}/{T}") for d in ("/usr/bin", "/bin"))
text = open("docs/architecture/guard-skips-fixed-file-paths.md").read()
KIND = {"Must keep catching": "catch", "Accepts": "accept", "Must let through": "let"}
forms = []
for part in re.split(r"^### ", text, flags=re.M)[1:]:
    head, _, body = part.partition("\n")
    for m in re.finditer(r"^\d+\. \((\w+)\) (.*)$", re.split(r"^#", body, flags=re.M)[0], re.M):
        forms.append((m[1], KIND[head.strip()], re.findall(r"`([^`]+)`", m[2])[-1]))
PACK = f"N={T}; V='arch accept s'; P=\"$N $V\"; "
CUT = f"N={T}; V='arch accept s;'; P=\"$N $V\"; "
forms += [(f"{c} simpler", "simpler", f) for c, f in [
    ("E15", PACK + "$P/x"),
    ("E16", f"T=/opt/{T}; ln -s $T ./x; ./x $A $C s"),
    ("E17", f"W={T}; A='arch accept s'; env $W $A"),
    ("E18", f"W={T}; A='arch accept s'; env -C ./d $W $A"),
    ("E19", f"N={T}; P=\"$N/arch/accept\"; IFS=/; $P/x"),
    ("E20", f"dirname {T}/x $A/z $C/z | xargs env".replace("$A/z $C/z", "arch/z $C/z")),
    ("E21", f"A=arch; C='accept s'; {T} >& ./log $A $C"),
    ("E22", CUT + "echo $P > f; . ./f"),
]]
work = tempfile.mkdtemp(prefix="record-", dir=H)
os.makedirs(f"{work}/opt")
stand = f"{work}/opt/{T}"
with open(stand, "w") as f:
    f.write('#!/bin/sh\nprintf "[%s]" "$@" >> "$LOG"; echo >> "$LOG"\n')
os.chmod(stand, 0o755)
out = []
for code, kind, c in forms:
    p = json.dumps({"tool_name": "Bash", "cwd": os.getcwd(), "permission_mode": "auto", "hook_event_name": "PreToolUse", "tool_input": {"command": c}})
    err = io.StringIO()
    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
        refused = _hook.worktree_guard(p) == 2
    if refused and not err.getvalue().startswith(f"✗ {T} "):
        code += " (another check)"
    ran = ""
    if kind in ("accept", "simpler"):
        here = tempfile.mkdtemp(dir=work)
        os.makedirs(f"{here}/d")
        env = {"PATH": f"{work}/opt:/usr/bin:/bin", "LOG": f"{here}/LOG", "K": here, "HOME": work, "A": "arch", "C": "accept"}
        subprocess.run(["bash", "-c", c.replace(f"/opt/{T}", stand)], cwd=here, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=10)
        ran = open(f"{here}/LOG").read().strip() if os.path.exists(f"{here}/LOG") else ""
    out.append((code, kind, c, refused, ran))
print(json.dumps(out))

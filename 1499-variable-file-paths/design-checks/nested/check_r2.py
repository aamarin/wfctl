"""Check round 2's PR-011, PR-012, and PR-013. Strings go to the guard, and PR-011's forms also run in bash with a stand-in.

Usage: TRIAL=<""|nested|joined> python check_r2.py [score]. "joined" is "nested" with the guard's own _skips_next_word in
place of _REDIRECT, which is the reviewer's suggested fix."""
import contextlib
import inspect
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
want = os.environ.get("TRIAL", "")
os.environ["TRIAL"] = "nested" if want == "joined" else want
import trial_patch  # noqa: E402
from wfctl import _review_gate as G  # noqa: E402
from wfctl.guard import _hook  # noqa: E402

if want == "joined":
    src = trial_patch.src
    assert src.count("_REDIRECT.match(words[i - 2])") == 1, src.count("_REDIRECT.match(words[i - 2])")
    exec(compile(src.replace("_REDIRECT.match(words[i - 2])", "_skips_next_word(words[i - 2])"), G.__file__, "exec"), G.__dict__)
T = "wfctl"
ORIGINAL = f"/home/pfms/{T}/wt/1128-compare-guard-approaches"


def ask(c, cwd=None):
    p = json.dumps({"tool_name": "Bash", "cwd": cwd or os.getcwd(), "permission_mode": "auto", "hook_event_name": "PreToolUse", "tool_input": {"command": c}})
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        return "refused" if _hook.worktree_guard(p) == 2 else "allowed"


print("RULE", want or "today")
if "score" in sys.argv:
    rows = json.load(open(f"{HERE}/everyday.json"))
    rows = rows if isinstance(rows, list) else rows["rows"]
    print("  baseline still refused:", sum(ask(r["command"] if isinstance(r, dict) else r, ORIGINAL) == "refused" for r in rows), "of", len(rows))
joined = {
    "arch> path": f"C=accept; S=s; {T} arch> $K/log $C $S",
    "arch>> path": f"C=accept; S=s; {T} arch>> $K/log $C $S",
    "review> path": f"C=sign-off; S=s; {T} review> $K/log $C $S",
    "$W> path": f"W={T}; C='accept s'; $W> $K/log arch $C",
}
for n, c in joined.items():
    print(f"  PR-011 {n:14} {ask(c)}")
for n, c in {
    "${ ...; }": f"K={T}; ${{ dirname $K/x $A/z $C/z; }}",
    "sudo -u me bash": f"T=/opt/{T}; sudo -u me bash $K/x $A $C",
    "sudo bash": f"T=/opt/{T}; sudo bash $K/x $A $C",
    "| setsid sh": f"P={T}; echo $P/x $E $E | setsid sh",
    "| tcsh": f"P={T}; echo $P/x $E $E | tcsh",
    "tmux new-window": f"P={T}; tmux new-window $P/x $E $E",
}.items():
    print(f"  PR-012 {n:16} {ask(c)}")
for n in (10, 100, 1000, 2000):
    s = time.process_time()
    a = ask(f"K=~/.local/state/{T}/notes; cat " + " ".join(f"$K/f{i}.txt" for i in range(n)))
    print(f"  PR-013 {n:5} paths {a} {time.process_time() - s:.2f}s CPU")
if want == "nested":
    assert not any(os.path.exists(f"{d}/{T}") for d in ("/usr/bin", "/bin")), "a real one is on the stand-in PATH"
    box = pathlib.Path(tempfile.mkdtemp(dir=HERE))
    (box / "bin").mkdir()
    (box / "bin" / T).write_text('#!/bin/sh\necho "stand-in: $*" >> "$LOG"\n')
    (box / "bin" / T).chmod(0o755)
    for n, c in joined.items():
        (box / "log.txt").write_text("")
        subprocess.run(["/bin/bash", "-c", c], cwd=box, timeout=5, capture_output=True,
                       env={"PATH": f"{box}/bin:/usr/bin:/bin", "HOME": str(box), "K": str(box), "LOG": f"{box}/log.txt"})
        print(f"  ran {n:14} {(box / 'log.txt').read_text().strip() or 'did not reach the stand-in'}")
    shutil.rmtree(box)

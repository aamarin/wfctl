"""Copy the #1128 scripts beside the corrected trial and run each one before and after."""
import os
import re
import shutil
import subprocess
import sys

S = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(S, "kit")
R = "/home/pfms/.local/state/wfctl/wfctl/1128-compare-guard-approaches/roadmap-kit"
for name in ("grid.py", "score_trial.py", "step-1-checks/packed.py"):
    shutil.copy(os.path.join(R, name), KIT)
link = os.path.join(KIT, "everyday.json")
if not os.path.lexists(link):
    os.symlink(os.path.join(R, "everyday.json"), link)
for name in ("probe.py", "probe2.py"):
    path = os.path.join(S, name)
    text = open(path).read()
    open(path, "w").write(re.sub(r"^sys\.path\.insert\(0, .*$", f"sys.path.insert(0, {KIT!r})", text, flags=re.M))


def run(script, *args, trial=""):
    env = {**os.environ, "TRIAL": trial, "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run([sys.executable, script, *args], env=env, capture_output=True, text=True)
    return done.stdout + done.stderr[-2000:]


print(run(f"{KIT}/score_trial.py"))
print(run(f"{KIT}/score_trial.py", trial="name"))
print(run(f"{KIT}/grid.py", "name"))
print("\n".join(line[:200] for line in run(f"{KIT}/packed.py", KIT).splitlines()))
before = run(f"{S}/probe2.py").splitlines()
after = run(f"{S}/probe2.py", trial="name").splitlines()
for b, a in zip(before, after):
    print(b.split("|")[0], "->", a)
print()
print("\n".join(line for line in run(f"{S}/probe.py").splitlines() if "NEWLY" in line or "Error" in line))

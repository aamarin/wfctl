"""Compare today's guard with both versions on the generated commands, the 70 refusals, the saved sets, and speed.
At most four jobs run at a time."""
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(HERE)
shutil.copy(f"{S}/reconcile/score_trial.py", f"{HERE}/score_trial.py")
if not os.path.exists(f"{HERE}/everyday.json"):
    os.symlink(f"{S}/everyday.json", f"{HERE}/everyday.json")


def run(job):
    trial, args = job
    env = {**os.environ, "TRIAL": trial, "SHOW": "", "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run([sys.executable, *args], env=env, capture_output=True, text=True, timeout=400)
    return done.stdout if not done.returncode else f"FAILED {done.stderr[-900:]}"


modes = ["", "earlier", "text"]
jobs = [(m, [f"{HERE}/{name}", *extra]) for name, extra in (("score_trial.py", []), ("compare.py", [])) for m in modes]
jobs += [("earlier", [f"{S}/recheck/speed.py", HERE])]
with ThreadPoolExecutor(4) as pool:
    done = list(pool.map(run, jobs))
for m, text in zip(modes, done[:3]):
    print(f"## {m or 'today'}\n{text}")
if any(t.startswith("FAILED") for t in done[3:6]):
    sys.exit("\n".join(done[3:6])[:2000])
today, earlier, text = (json.loads(t) for t in done[3:6])
has = re.compile(r"\$\(|`|<\(")
print("generated", len(today), "| refused today", sum(today.values()))
for name, got in (("earlier", earlier), ("text", text)):
    lost = [c for c in today if today[c] and not got[c]]
    inside = [c for c in lost if has.search(c)]
    print(f"{name}: newly allowed {len(lost)}, of which hold a substitution {len(inside)}")
    for c in inside[:6]:
        print("    ", repr(c))
print("speed earlier:", done[6])

for m in modes:
    env = {**os.environ, "TRIAL": m, "PYTHONDONTWRITEBYTECODE": "1"}
    print(m or "today", subprocess.run([sys.executable, f"{HERE}/left.py"], env=env, capture_output=True, text=True).stdout.strip())

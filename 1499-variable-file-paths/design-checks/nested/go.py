"""Run the probe, the baseline, the saved sets, and speed for each version, at most four at a time."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

H = os.path.dirname(os.path.abspath(__file__))
MODES = ["", "strict", "nested"]


def run(job):
    mode, args = job
    env = {**os.environ, "TRIAL": mode, "SHOW": "", "PYTHONDONTWRITEBYTECODE": "1"}
    t = time.time()
    try:
        d = subprocess.run([sys.executable, *args], env=env, capture_output=True, text=True, timeout=100)
    except subprocess.TimeoutExpired:
        return "TIMED OUT"
    return (d.stdout if not d.returncode else "FAILED " + d.stderr[-900:]) + f"\n[{time.time() - t:.0f}s]"


jobs = [(m, [f"{H}/{f}"]) for f in ("probe_new.py", "left.py", "score_trial.py", "residual.py") for m in MODES]
with ThreadPoolExecutor(4) as pool:
    out = dict(zip([(m, j[0].rsplit("/", 1)[1]) for m, j in jobs], pool.map(run, jobs)))
probes = {}
for m in MODES:
    text = out.pop((m, "probe_new.py"))
    if text[0] != "[":
        sys.exit(text)
    probes[m] = json.loads(text.rsplit("\n[", 1)[0])
print("form".ljust(36), "today strict nested | simpler form today")
for t, s, n in zip(*(probes[m] for m in MODES)):
    w = lambda x: "refuse" if x else "ALLOW "
    flag = "  <-- newly allowed" if t[1] and not s[1] else ""
    print(t[0].ljust(36), w(t[1]), w(s[1]), w(n[1]), "|", w(t[2]) if t[4] else "none", flag)
for (m, f), text in out.items():
    print(f"## {f} {m or 'today'}\n{text.strip()}")

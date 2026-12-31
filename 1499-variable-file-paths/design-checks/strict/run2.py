"""Score each version on the saved sets and the baseline, then list what it newly allows among redirects, pipes, and
nested scripts. At most four jobs at a time."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__))
MODES = ["", "flag", "text", "redirect", "strict", "nested"]
def run(job):
    m, f = job
    d = subprocess.run([sys.executable, f"{H}/{f}"], env={**os.environ, "TRIAL": m, "SHOW": "", "PYTHONDONTWRITEBYTECODE": "1"}, capture_output=True, text=True, timeout=400)
    return d.stdout if not d.returncode else "FAILED " + d.stderr[-900:]
with ThreadPoolExecutor(4) as pool:
    for (m, f), t in zip([(m, f) for f in ("score_trial.py", "left.py", "forms.py") for m in MODES], pool.map(run, [(m, f) for f in ("score_trial.py", "left.py", "forms.py") for m in MODES])):
        print(f"## {f} {m or 'today'}\n{t.strip()}")

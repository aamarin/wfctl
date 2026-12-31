"""Confirm the `nested` version: the general claim, the generated commands, the baseline and saved sets, and speed."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

H = os.path.dirname(os.path.abspath(__file__))
JOBS = [
    ("invariant", "", ["invariant.py", "nested"]),
    ("exposure", "", ["exposure.py", "nested"]),
    ("score", "nested", ["score_trial.py"]),
    ("speed", "nested", ["speed.py", H]),
]


def run(job):
    name, trial, args = job
    env = {**os.environ, "TRIAL": trial, "SHOW": "", "PYTHONDONTWRITEBYTECODE": "1"}
    d = subprocess.run([sys.executable, f"{H}/{args[0]}", *args[1:]], env=env, capture_output=True, text=True, timeout=110)
    return f"== {name}\n{d.stdout if not d.returncode else 'FAILED ' + d.stderr[-900:]}"


with ThreadPoolExecutor(4) as pool:
    print("\n".join(pool.map(run, JOBS)))

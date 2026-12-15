"""Runs /start-session and the task on both sides of every situation, four sessions at a time."""
import concurrent.futures, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fixtures import EV, S
def one(job):
    n, side = job
    root = EV / "runs" / str(n) / f"{side}-1"
    for k, msg in enumerate(("/start-session", S[n]["prompt"]), 1):
        if (root / f"turn-{k}.jsonl").exists(): return f"{n}{side}: turn {k} exists, stopped"
        r = subprocess.run([sys.executable, str(EV / "say.py"), str(root), msg], text=True, capture_output=True)
        (root / f"turn-{k}.out").write_text(r.stdout + r.stderr)
        if r.returncode or not r.stdout.startswith("exit 0"): return f"{n}{side}: turn {k} failed"
    return f"{n}{side}: done"
order = [(n, s) for n in (1, 2, 5, 10, 3, 4, 6, 7, 8, 9) for s in "ab"]
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for line in pool.map(one, order): print(line, flush=True)

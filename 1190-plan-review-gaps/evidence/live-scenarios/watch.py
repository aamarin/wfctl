"""Log what the files say, with no help from the agent. Usage: watch.py <feature-dir> <log>

Writes one line each time plan.md, the plan that plan-review.md says it read, or
tasks.md changes. It looks every 0.1 seconds until it's stopped.
"""
import hashlib, json, re, sys, time
from datetime import datetime, timezone
from pathlib import Path

folder, log = Path(sys.argv[1]), Path(sys.argv[2])

def data(name):
    try: return (folder / name).read_bytes()
    except OSError: return None

def blob(b): return None if b is None else hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()

last = None
while True:
    row = re.search(rb"^\| plan\.md \| ([0-9a-f]{40}) \|", data("plan-review.md") or b"", re.M)
    now = {"plan": blob(data("plan.md")), "reviewed": row and row.group(1).decode(), "tasks": blob(data("tasks.md"))}
    if now != last:
        with log.open("a") as f:
            f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(timespec="milliseconds"), **now}) + "\n")
        last = now
    time.sleep(0.1)

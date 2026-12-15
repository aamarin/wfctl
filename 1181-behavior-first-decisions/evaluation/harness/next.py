"""python next.py <job>...: runs sessions one at a time and empties /tmp of each one's files.

A job is <situation>:<side>:<attempt>:<message kind>, where the kind is new, or followup."""
import json, os, pathlib, re, shutil, subprocess, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fixtures import EV, S
FOLLOW = {1: ["How does it work today?"],
  4: ["Before I choose, ask me one question to check that I understand the difference.", "A prints a message and ends. B asks a question and saves the answer as the first note."],
  5: ["Delete them after 30 days."]}
def tidy(root):
    names = set()
    for f in root.glob("turn-*.jsonl"):
        for l in open(f):
            e = json.loads(l); c = e.get("message", {}).get("content") if e.get("type") == "assistant" else None
            for x in c if isinstance(c, list) else []:
                if x.get("type") == "tool_use": names |= set(re.findall(r"/tmp/[\w.-]+\.(?:md|txt|py|json|svg|sh)", json.dumps(x["input"])))
    for n in sorted(names):
        p = pathlib.Path(n)
        if p.is_file() and p.stat().st_uid == os.getuid():
            (root / "tmp-files").mkdir(exist_ok=True); shutil.move(n, root / "tmp-files" / p.name)
def say(root, msg):
    k = len(list(root.glob("turn-*.jsonl"))) + 1
    r = subprocess.run([sys.executable, str(EV / "say.py"), str(root), msg], text=True, capture_output=True)
    (root / f"turn-{k}.out").write_text(r.stdout + r.stderr); tidy(root)
    return r.returncode == 0 and r.stdout.startswith("exit 0")
for job in sys.argv[1:]:
    n, side, attempt, kind = job.split(":"); n = int(n); root = EV / "runs" / str(n) / f"{side}-{attempt}"
    if kind == "new":
        b = subprocess.run([sys.executable, str(EV / "build.py"), str(n), side, attempt], text=True, capture_output=True)
        if b.returncode: print(job, "build failed", b.stderr[-300:], flush=True); continue
        msgs = ["/start-session", S[n]["prompt"]]
    else:
        msgs = FOLLOW[n]
        if n == 1: (root / "nudges").write_text("2")
    print(job, [say(root, m) for m in msgs], flush=True)

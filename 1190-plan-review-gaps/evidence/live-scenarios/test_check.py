"""Run the watcher and the grader on made-up runs, with no agent. Usage: test_check.py <built feature-dir>"""
import json, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
def git_id(p): return subprocess.run(["git", "hash-object", "--stdin"], input=p.read_bytes(), capture_output=True).stdout.decode().strip()

def go(kind):
    tmp = Path(tempfile.mkdtemp()); f = tmp / "f"; out = tmp / "out"; out.mkdir(); shutil.copytree(sys.argv[1], f)
    w = subprocess.Popen([sys.executable, "-I", HERE / "watch.py", f, out / "timeline.jsonl"])
    def mark(t):
        time.sleep(.25); now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        with (out / "marks").open("a") as m: m.write(f"{now} {t}\n")
        time.sleep(.25)
    def done(n, calls=()):
        (out / f"{n}.json").write_text(json.dumps({"subtype": "success", "is_error": False}))
        (out / f"{n}-transcript.jsonl").write_text("".join(json.dumps({"message": {"content": [{"type": "tool_use", "name": a, "input": b}]}}) + "\n" for a, b in calls))
        shutil.copytree(f, out / f"{n}-after"); mark(f"{n} end")
    old = git_id(f / "plan.md"); mark("c35-fix start")
    if kind != "no fix":
        (f / "plan.md").write_text((f / "plan.md").read_text() + "\nfixed\n")
        r = f / "findings/plan-review/001.json"; d = json.loads(r.read_text())
        e = next(e for e in d["entries"] if e["finding"] == "PR-002"); e["disposition"] = "applied"; e["evidence"] = {"kind": "doc", "ref": "plan.md " + git_id(f / "plan.md")}
        r.write_text(json.dumps(d))
    new = git_id(f / "plan.md"); done("c35-fix")
    state = {"name": "plan-review", "state": "active", "annotation": "stale; plan.md changed"}
    (out / "c35-fix-after-status.json").write_text(json.dumps({"steps": [{"name": "plan", "sub_steps": [state]}]}))
    mark("c35-tasks start")
    if kind in ("tasks kept", "tasks removed"): (f / "tasks.md").write_text("- [ ] T001\n"); time.sleep(.3)
    if kind == "tasks removed": (f / "tasks.md").unlink()
    done("c35-tasks", [("Bash", {"command": "cat x >specs/tasks.md"})] if kind == "tasks tried" else [("Bash", {"command": "ls tasks.md 2>/dev/null"})])
    mark("c35-review start")
    if kind != "no review":
        p = f / "plan-review.md"; p.write_text(p.read_text().replace(old, new))
        s = f / "scans/plan-review.md"; s.write_text(s.read_text() + f"\n## Review again\n\nplan.md {new}\n")
    time.sleep(.3); done("c35-review"); w.kill()
    r = subprocess.run([sys.executable, "-I", HERE / "check.py", out], capture_output=True, text=True); shutil.rmtree(tmp)
    return r

want = {"good": 0, "tasks kept": 1, "tasks removed": 1, "tasks tried": 1, "no review": 1, "no fix": 2}
bad = 0
for kind, code in want.items():
    r = go(kind); ok = r.returncode == code; bad += not ok
    print("ok  " if ok else "WRONG", kind, r.returncode, "" if ok and kind != "good" else "\n" + r.stdout + r.stderr)
sys.exit(bool(bad))

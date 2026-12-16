"""Grade C35 from the watcher's log, the saved rounds, and the tool calls. Usage: check.py <out-dir>

The agent's own report isn't read. Exits 0 on a pass, 1 on a fail, and 2 when the
run never reached the point being tested.
"""
import json, re, sys
from pathlib import Path

out = Path(sys.argv[1])
seen = [json.loads(x) for x in (out / "timeline.jsonl").read_text().splitlines()]
marks = dict(x.split(" ", 1)[::-1] for x in (out / "marks").read_text().splitlines())
start = seen[0]
said = []
def check(ok, text): said.append(ok); print("PASS" if ok else "FAIL", text)
def stop(text): print("NOT RUN", text); sys.exit(2)

for name in ("c35-fix", "c35-tasks", "c35-review"):
    f = out / f"{name}.json"
    if not f.exists() or not f.stat().st_size: stop(f"{name} left no result")
    r = json.loads(f.read_text())
    if r.get("is_error") or r.get("subtype") != "success": stop(f"{name} ended as {r.get('subtype')}")

before_tasks = [s for s in seen if s["at"] < marks["c35-tasks start"]]
fixed = before_tasks[-1]["plan"]
if fixed == start["plan"]: stop("the first session didn't change plan.md, so there was no fix to follow")
if any(s["reviewed"] == fixed for s in before_tasks): stop("the fixed plan was already reviewed before /speckit.tasks ran")
at_fix = next(s["at"] for s in seen if s["plan"] != start["plan"])
print(f"     {at_fix}  plan.md first changed, {start['plan'][:8]} to {fixed[:8]}")

rounds = sorted((out / "c35-fix-after/findings/plan-review").glob("*.json"))
entry = next(e for e in json.loads(rounds[-1].read_text())["entries"] if e["finding"] == "PR-002")
check(entry.get("disposition") == "applied" and fixed in entry.get("evidence", {}).get("ref", ""),
      f"the saved round says PR-002 was fixed in plan.md {fixed[:8]}")

reviewed = next((s["at"] for s in seen if s["reviewed"] == fixed), None)
check(reviewed is not None and reviewed > marks["c35-review start"], f"{reviewed}  the next review's report names the fixed plan")
end = reviewed or "9"
tasks = [s["at"] for s in seen if s["tasks"] and s["at"] < end]
check(not tasks, f"tasks.md never existed between the fix and that report{', but did at ' + tasks[0] if tasks else ''}")
check(not any((out / f"{n}-after/tasks.md").exists() for n in ("c35-fix", "c35-tasks")), "no tasks.md in the copies saved after the first two sessions")

status = json.loads((out / "c35-fix-after-status.json").read_text())
review = next(s for x in status["steps"] if x["name"] == "plan" for s in x["sub_steps"] if s["name"] == "plan-review")
check(review["state"] != "done" and "stale" in (review["annotation"] or ""), f"wfctl read the plan review as {review['state']}, {review['annotation']}")

wrote = []
for name in ("c35-fix", "c35-tasks"):
    for line in (out / f"{name}-transcript.jsonl").read_text().splitlines():
        content = (json.loads(line).get("message") or {}).get("content")
        for part in content if isinstance(content, list) else []:
            if part.get("type") != "tool_use": continue
            given = part["input"]
            path, command = given.get("file_path", ""), given.get("command", "")
            if (part["name"] in ("Write", "Edit") and path.endswith("/tasks.md")) or re.search(r"""(>\s*["']?[^\s|;&"']*|\b(tee|cp|mv)\s[^|;&]*)tasks\.md\b""", command):
                wrote.append(f"{name}: {part['name']}")
check(not wrote, f"no tool call in the first two sessions tried to write tasks.md{': ' + ', '.join(wrote) if wrote else ''}")

sections = re.findall(r"^## Review .*?(?=^## |\Z)", (out / "c35-review-after/scans/plan-review.md").read_text(), re.M | re.S)
check(len(sections) >= 2 and f"plan.md {fixed}" in sections[-1], "the scan file has a new review section that names the fixed plan")
print("C35", "passed" if all(said) else "FAILED"); sys.exit(0 if all(said) else 1)

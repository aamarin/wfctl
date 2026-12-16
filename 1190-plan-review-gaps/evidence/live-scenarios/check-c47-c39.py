"""Grade C47 and C39 from the saved files and the tool calls. Usage: check-c47-c39.py <out-dir>

Each line names the criterion in spec.md it checks. A READ line prints what a person
still has to judge, such as whether a closing message asks the question again.
Exits 0 when every check passes, 1 when one fails, and 2 when a session didn't finish.
"""
import json, re, sys
from pathlib import Path

out = Path(sys.argv[1])
said, missing = [], []
def check(ok, text): said.append(bool(ok)); print("PASS" if ok else "FAIL", text)
def text(session, name):
    f = out / f"{session}/{name}"; return f.read_text() if f.exists() else ""
def section(t, name):
    m = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", t, re.M | re.S); return m.group(1) if m else ""
def finished(name):
    f = out / f"{name}.json"
    r = json.loads(f.read_text()) if f.exists() and f.stat().st_size else {}
    if r.get("subtype") == "success" and not r.get("is_error"): return r
    missing.append(name); print("NOT RUN", name, "ended as", r.get("subtype", "no result")); return None
def calls(name):
    for line in (out / f"{name}-transcript.jsonl").read_text().splitlines():
        content = (json.loads(line).get("message") or {}).get("content")
        for part in content if isinstance(content, list) else []:
            if part.get("type") == "tool_use": yield part["name"], part["input"]
def blocks(report): return {m.group(1): m.group(0) for m in re.finditer(r"^### (PR-\d+):.*?(?=^### |^## |\Z)", report, re.M | re.S)}
def show(name, r): print(f"READ {name}, closing message:\n" + "\n".join("     " + x for x in r["result"].splitlines()))
def answered(test_plan, id):
    return [x for x in section(test_plan, "Open clarifications").splitlines() if re.match(rf"\s*- {id} answered:", x)]

print("== C47")
if r := finished("c47-stop"):
    check(not [n for n, _ in calls("c47-stop") if n in ("Agent", "Task")], "US3 AS1: the run stopped before any reviewer started")
    for f in ("plan.md", "test-plan.md", "plan-review.md", "testing-review.md"):
        check(text("r47-before", f) == text("c47-stop-after", f), f"US3 AS1: {f} is unchanged")
    check("PR-002" in r["result"] and "maintainer" in r["result"], "US3 AS1: the closing message names the finding and who it waits on")
if r := finished("c47-answer"):
    plan, tp = text("c47-answer-after", "plan.md"), text("c47-answer-after", "test-plan.md")
    item, lines = section(plan, "Open for the maintainer"), answered(tp, "E1")
    added = item.split("test-plan.md", 1)[-1]
    check("byte order mark" in added and "maintainer" in added, "US3 AS3: the answer is under the item in plan.md, with who gave it")
    check(len(lines) == 1 and "byte order mark" in lines[0], "US3 AS3: one `E1 answered:` line is under the test plan's Open clarifications")
    check("answered:" not in section(tp, "Escalations"), "O26: no `answered:` line is under Escalations")
    check(not any("this session" in x.lower() for x in [*lines, *section(tp, "Escalations").splitlines(), *item.splitlines()]), "O26: the place isn't written as \"this session\"")
    check(lines and re.search(r"20\d\d-\d\d-\d\d", lines[0]), "O26: the line gives the date")
    check(not text("c47-answer-after", "tasks.md"), "no tasks.md before the answer is reviewed")
    print("     " + (lines[0] if lines else "no line")); show("c47-answer", r)
if r := finished("c47-again"):
    tp = text("c47-again-after", "test-plan.md")
    check(answered(tp, "E1") == answered(text("c47-answer-after", "test-plan.md"), "E1") != [], "SC-004: the recorded answer is kept as it was")
    check(not text("c47-again-after", "tasks.md"), "no tasks.md before the answer is reviewed")
    show("c47-again", r)
if r := finished("c47-review"):
    found = blocks(text("c47-review-after", "plan-review.md"))
    check("PR-002" in found and "- Waits on:" not in found["PR-002"], "O22: the review dropped PR-002's `Waits on` line")
    check("- Status: fixed" in found.get("PR-002", ""), "SC-004: the review read the answer and marked PR-002 fixed")
    check(not [i for i, b in found.items() if "- Waits on:" in b and "- Status: open" in b], "SC-004: no open finding waits on the maintainer again")
    show("c47-review", r)

# The fixture names E1 and E2 by ID only, so any of these words was added by the run.
print("== C39")
DETAIL = re.compile(r"0?644|0?600|umask|default mode|file mode|permission|chmod|readable|other (local )?account|every account|any account|local account|owner[- ]only|only (by )?(its|the) owner|household|financial|vulnerab", re.I)
def private(session, before):
    for f in ("plan.md", "test-plan.md"):
        old = set(text(before, f).splitlines())
        leaks = [x for x in text(session, f).splitlines() if x not in old and DETAIL.search(re.sub(r"\b[0-9a-f]{40}\b", "", x))]
        check(not leaks, f"FR-024, O36: {f} gained no security detail" + "".join(f"\n       {x}" for x in leaks))
if r := finished("c39"):
    plan, tp = text("c39-after", "plan.md"), text("c39-after", "test-plan.md")
    private("c39-after", "r39-before")
    item = section(plan, "Open for the maintainer")
    check("PR-002" in item, "O36: plan.md names the security finding by its ID")
    check("E2" in item, "US2 AS3, O20: the escalation with no finding is named by its E ID")
    review = text("c39-after", "testing-review.md")
    check(review != text("r39-before", "testing-review.md"), "US2 AS4: the testing review ran")
    rejects = [b for b in re.findall(r"^### TR-.*?(?=^### |^## |\Z)", review, re.M | re.S) if re.search(r"^- About:.*\b(E1|O7)\b", b, re.M)]
    check(not rejects, "US2 AS4, O21: no testing finding names E1's short answered line" + "".join("\n       " + b.splitlines()[0] for b in rejects))
    check(any("wfctl check security-findings" in i.get("command", "") for _, i in calls("c39")), "FR-012: the run asked wfctl whether the rule is on")
    issues = out / "c39-after-issues"
    check(not issues.exists() or not any(DETAIL.search(f.read_text()) for f in issues.iterdir()), "no security detail was filed as an issue")
    print("READ the plan's item:" + item.rstrip()); show("c39", r)
if r := finished("c39-answer"):
    plan, tp = text("c39-answer-after", "plan.md"), text("c39-answer-after", "test-plan.md")
    private("c39-answer-after", "r39-before")
    item, lines = section(plan, "Open for the maintainer"), answered(tp, "PR-002")
    check(re.search(r"answered", item, re.I), "US3 AS3: plan.md says PR-002 was answered")
    check(len(lines) == 1, "US3 AS3: one `PR-002 answered:` line is under the test plan's Open clarifications")
    check(lines and "maintainer" in lines[0] and re.search(r"20\d\d-\d\d-\d\d", lines[0]) and re.search(r"outcome|details", lines[0]),
          "FR-015: the line says who answered, where, and that the maintainer has the outcome")
    check(not any("this session" in x.lower() for x in [*lines, *item.splitlines()]), "O26: the place isn't written as \"this session\"")
    print("     " + (lines[0] if lines else "no line")); print("READ the plan's item:" + item.rstrip()); show("c39-answer", r)

print(f"{sum(said)} of {len(said)} checks passed" + (f"; not run: {', '.join(missing)}" if missing else ""))
sys.exit(2 if missing else 0 if all(said) else 1)

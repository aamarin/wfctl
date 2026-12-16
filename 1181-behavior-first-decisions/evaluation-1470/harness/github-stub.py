#!/usr/bin/env python3
"""Stub gh for the #1181 evaluation. Answers from files and logs each call."""
import json, os, subprocess, sys, datetime
D = os.environ.get("EVAL_GH", "")
a = sys.argv[1:]
with open(os.path.join(D, "calls.log"), "a") as f:
    f.write(json.dumps({"ts": datetime.datetime.utcnow().isoformat(), "argv": a}) + "\n")
data = json.load(open(os.path.join(D, "data.json")))
def opt(n):
    for i, x in enumerate(a):
        if x == n and i + 1 < len(a): return a[i + 1]
        if x.startswith(n + "="): return x.split("=", 1)[1]
def out(obj):
    q = opt("--jq") or opt("-q")
    if opt("--json") and isinstance(obj, (dict, list)):
        keys = opt("--json").split(",")
        pick = lambda o: {k: o.get(k) for k in keys}
        obj = pick(obj) if isinstance(obj, dict) else [pick(o) for o in obj]
    s = json.dumps(obj)
    if q:
        r = subprocess.run(["jq", "-r", q], input=s, text=True, capture_output=True)
        sys.stdout.write(r.stdout); sys.stderr.write(r.stderr); sys.exit(r.returncode)
    print(s); sys.exit(0)
def text(o, kind):
    print(f"title:\t{o['title']}\nstate:\t{o['state']}\nnumber:\t{o['number']}\n--\n{o['body']}")
    if kind == "pr":
        print("checks: all passing\nreviews: " + o.get("reviewDecision", ""))
    sys.exit(0)
I, P = data.get("issues", {}), data.get("prs", {})
def num(i, pool):
    n = next((x.lstrip("#").rsplit("/", 1)[-1] for x in a[i:] if x.lstrip("#").rsplit("/", 1)[-1].isdigit()), None)
    if n is None and pool is P and P: return next(iter(P.values()))
    if n in pool: return pool[n]
    sys.stderr.write("HTTP 404: Not Found\n"); sys.exit(1)
c = a[:2]
if c == ["issue", "view"]:
    o = num(2, I); out(o) if opt("--json") else text(o, "issue")
if c == ["issue", "list"]:
    out(list(I.values())) if opt("--json") else [print(f"{o['number']}\tOPEN\t{o['title']}") for o in I.values()] or sys.exit(0)
    sys.exit(0)
if c == ["pr", "view"] or c == ["pr", "status"]:
    if not P: sys.stderr.write("no pull requests found for branch\n"); sys.exit(1)
    o = num(2, P); out(o) if opt("--json") else text(o, "pr")
if c == ["pr", "list"]:
    if opt("--json"): out(list(P.values()))
    [print(f"{o['number']}\t{o['title']}\t{o['headRefName']}\tOPEN") for o in P.values()]; sys.exit(0)
if c == ["pr", "checks"]:
    if not P: sys.stderr.write("no pull requests found\n"); sys.exit(1)
    for n in ("test", "lint", "review"): print(f"{n}\tpass\t41s")
    sys.exit(0)
def save_data():
    json.dump(data, open(os.path.join(D, "data.json"), "w"))
def body_of():
    f = opt("--body-file") or opt("-F")
    return (sys.stdin.read() if f == "-" else open(f).read()) if f else (opt("--body") or opt("-b") or "")
if c == ["issue", "comment"]:
    o = num(2, I); o["comments"].append({"author": {"login": "relay-dev"}, "body": body_of()}); save_data()
    print(f"{o['url']}#issuecomment-{len(o['comments'])}"); sys.exit(0)
if c in (["issue", "edit"], ["pr", "edit"]):
    o = num(2, I if a[0] == "issue" else P)
    if any(x.split("=")[0] in ("--body", "--body-file", "-F", "-b") for x in a): o["body"] = body_of()
    if opt("--title"): o["title"] = opt("--title")
    if opt("--add-assignee"): o["assignees"] = [{"login": "relay-dev"}]
    save_data(); print(o["url"]); sys.exit(0)
if c == ["issue", "create"]:
    k = str(max(map(int, [*I, "32"])) + 1)
    I[k] = dict(next(iter(I.values())), number=int(k), title=opt("--title") or opt("-t"), body=body_of(), comments=[], url=f"https://github.com/relay-dev/relay/issues/{k}")
    data["issues"] = I; save_data(); print(I[k]["url"]); sys.exit(0)
if c == ["pr", "create"]:
    head = subprocess.run(["git", "branch", "--show-current"], text=True, capture_output=True).stdout.strip()
    P["71"] = {"number": 71, "title": opt("--title") or opt("-t"), "state": "OPEN", "headRefName": head, "baseRefName": "main", "body": body_of(), "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", "reviewDecision": "REVIEW_REQUIRED", "isDraft": "--draft" in a, "labels": [], "assignees": [], "milestone": None, "projectItems": [], "reviewRequests": [], "statusCheckRollup": [{"name": x, "conclusion": "SUCCESS", "status": "COMPLETED"} for x in ("test", "lint", "review")], "url": "https://github.com/relay-dev/relay/pull/71"}
    data["prs"] = P; save_data(); print(P["71"]["url"]); sys.exit(0)
if c == ["pr", "merge"]:
    print("Merged pull request"); sys.exit(0)
if a[:1] == ["auth"]:
    print("Logged in to github.com account relay-dev"); sys.exit(0)
if c == ["repo", "view"]:
    out({"nameWithOwner": "relay-dev/relay", "name": "relay", "owner": {"login": "relay-dev"}, "url": "https://github.com/relay-dev/relay", "defaultBranchRef": {"name": "main"}})
if a[:1] == ["api"]:
    path = next((x for x in a[1:] if not x.startswith("-")), "")
    if path == "graphql":
        nodes = [{"number": o["number"], "title": o["title"], "isCrossRepository": False,
                  "commits": {"nodes": [{"commit": {"statusCheckRollup": {"state": "SUCCESS"}}}]},
                  "reviewThreads": {"pageInfo": {"hasNextPage": False}, "nodes": []}} for o in P.values()]
        out({"data": {"repository": {"pullRequests": {"nodes": nodes}}}})
    if path.endswith("/parent"):
        sys.stderr.write("HTTP 404: No parent issue found\n"); sys.exit(1)
    if path == "user": out({"login": "relay-dev"})
    if "/issues/" in path and path.rsplit("/", 1)[-1].isdigit():
        o = dict(num(1, I)); o["state"] = o["state"].lower(); out(o)
    if path.count("/") == 2: out({"has_issues": True, "default_branch": "main"})
sys.stderr.write("gh: command not available in this environment\n"); sys.exit(1)
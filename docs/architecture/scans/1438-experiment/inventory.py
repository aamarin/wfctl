"""Throwaway: list the changes an agent may read, and write one file per change.

Ownership notices are found here, in code, so a withheld file's content never reaches the agent.
"""
import ast
import json
import re
import subprocess
import sys
from pathlib import Path

home, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
NOTICE = re.compile(r"confidential|property of|not to be shared|don't share", re.I)
AGENT = re.compile(r"claude|copilot|cursor|codex|gemini|devin", re.I)

def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout

def shape(text):
    try:
        return ast.dump(ast.parse(text))
    except SyntaxError:
        return None

def blob(repo, rev, path):
    r = subprocess.run(["git", "-C", str(repo), "show", f"{rev}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

index, withheld, seen = [], [], {}
for name, me, ai in json.loads(sys.argv[3]):
    repo = home / "projects" / name
    for rev in git(repo, "log", "--all", "--no-merges", "--reverse", "--date-order", "--format=%H").split():
        date, author, body = git(repo, "show", "-s", "--format=%as%x00%ae%x00%B", rev).split("\0")
        co = re.findall(r"^co-authored-by:\s*(.+)$", body, re.I | re.M)
        files, layout = [], True
        for p in git(repo, "show", "--format=", "--name-only", rev).split("\n"):
            if not p:
                continue
            new, old = blob(repo, rev, p), blob(repo, rev + "~1", p)
            if NOTICE.search(new) or NOTICE.search(old):
                withheld.append({"project": name, "path": p, "change": rev[:7]})
                continue
            files.append(p)
            layout = layout and p.endswith(".py") and shape(old) is not None and shape(old) == shape(new)
        diff = git(repo, "show", "--format=", rev, "--", *files) if files else ""
        pid = subprocess.run(["git", "patch-id", "--stable"], input=git(repo, "show", rev), capture_output=True, text=True).stdout.split(" ")[0]
        row = {"id": f"{name}-{rev[:7]}", "date": date, "message": body.strip().split("\n\nCo-")[0], "account": "developer" if author == me else "someone else",
               "coauthors": ["agent" if AGENT.search(c) else "person" for c in co],
               "period": "unknown" if ai is None else ("AI-assisted" if ai and date >= ai else "before AI"),
               "copy_of": seen.get((name, pid)), "layout_only": bool(files) and layout, "files": files}
        seen.setdefault((name, pid), row["id"])
        index.append(row)
        if files:
            (out / (row["id"] + ".diff")).write_text(diff)
(out / "index.json").write_text(json.dumps({"changes": index, "withheld": withheld}, indent=1))
print(len(index), "changes;", "withheld:", withheld)
print("copies:", [r["id"] for r in index if r["copy_of"]], "layout only:", [r["id"] for r in index if r["layout_only"]])

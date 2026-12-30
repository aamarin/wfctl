"""Throwaway: check that every piece of evidence exists and is allowed to count."""
import json
import re
import sys
from pathlib import Path

changes, private = Path(sys.argv[1]), Path(sys.argv[2])
index = {c["id"]: c for c in json.loads((changes / "index.json").read_text())["changes"]}
exports = " ".join(p.read_text() for p in Path(sys.argv[3]).glob("*.json"))


def flat(s):
    return re.sub(r"\s+", " ", s).strip()


problems, counts = [], {}
for e in json.loads((private / "evidence.json").read_text()):
    where, quote = e["change"], flat(e["quote"])
    if where.startswith("review"):
        ok = quote in flat(json.loads(json.dumps(exports)).replace("\\n", " ").replace('\\"', '"'))
        if not ok:
            problems.append((e["pattern"], where, "quote not in the exports"))
        continue
    c = index.get(where)
    if c is None:
        problems.append((e["pattern"], where, "no such change"))
        continue
    diff = changes / f"{where}.diff"
    lines = [line[1:] for line in diff.read_text().splitlines() if line[:1] in "+-" and line[:3] not in ("+++", "---")] if diff.exists() else []
    if quote not in flat(" ".join(lines)) and quote not in flat(c["message"]):
        problems.append((e["pattern"], where, "quote not in the change: " + quote[:60]))
    if e["side"] == "for":
        for bad, why in ((c["account"] != "developer", "someone else's change"), (c["copy_of"], "a copy"), (c["layout_only"], "layout only"),
                         (bool(c["coauthors"]), "has a coauthor"), (c["period"] != "before AI", "not before AI")):
            if bad:
                problems.append((e["pattern"], where, "counted for, but it's " + why))
    counts.setdefault(e["pattern"], {"for": set(), "against": set()})[e["side"]].add(where)
for p, s in counts.items():
    print(p, "for", len(s["for"]), "against", len(s["against"]))
print("problems:", problems or "none")

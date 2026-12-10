"""Check a data-flow model's threat codes against a record's threat model lists.

Usage: check_threats.py <repo> <record.md> <model.json>

The record side is read with wfctl's own reader (`wfctl.arch._threat_codes`),
the model side from LikeC4's JSON export, where each flow carries
`caught`, `accepted` and `let_through` metadata. Checks:
1. every code in the record's lists sits on at least one flow;
2. every code on a flow is in the record;
3. a code's response on the flow matches the list it is in;
4. every caught or accepted threat sits on a flow that crosses a zone boundary,
   since a threat is something that comes in from another side.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

repo, record, model = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(repo))
from wfctl.arch import _threat_codes as tc  # noqa: E402

LIST_OF = {tc.CATCH: "caught", tc.ACCEPTS: "accepted", tc.LET_THROUGH: "let_through"}
# Each reading loses items its own way, so each is checked on its own.
READINGS = [{i.code: LIST_OF[i.heading] for i in items if i.code}
            for _, items in tc.readings(record.read_text())]
record_codes = {code: response for codes in READINGS for code, response in codes.items()}

d = json.loads(model.read_text())
on_flows: dict[str, list[tuple[str, str]]] = {}
findings: list[str] = []
for r in d["relations"].values():
    src, dst = r["source"]["model"], r["target"]["model"]
    meta = r.get("metadata") or {}
    for response in ("caught", "accepted", "let_through"):
        for code in filter(None, (c.strip() for c in str(meta.get(response, "")).split(","))):
            on_flows.setdefault(code, []).append((response, f"{src} -> {dst}"))
            zone_a, zone_b = src.split(".")[0], dst.split(".")[0]
            if response != "let_through" and zone_a == zone_b and r.get("kind") != "refused":
                findings.append(f"boundary: {code} sits on {src} -> {dst}, which crosses no zone")

seen = set(findings)
for codes in READINGS:
    found = []
    for code, response in sorted(codes.items()):
        if code not in on_flows:
            found.append(f"coverage: {code} ({response}) is on no flow")
        for got, where in on_flows.get(code, []):
            if got != response:
                found.append(f"response: {code} is {response} in the record but {got} on {where}")
    for code in sorted(set(on_flows) - set(codes)):
        found.append(f"unknown: {code} is on {on_flows[code][0][1]} but in none of the record's lists")
    findings += [f for f in found if f not in seen]
    seen.update(found)

for f in findings:
    print(f)
print(f"{len(record_codes)} codes in the record, {len(on_flows)} on flows, {len(findings)} finding(s)")
sys.exit(min(len(findings), 100))

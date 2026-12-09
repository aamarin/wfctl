"""Write a data-flow view as DOT from LikeC4's JSON, with threat markers on their flows.

Each marker is a small node placed on the flow's own line: the flow is split
into segments that pass through one marker node per code, and only the last
segment has an arrowhead. The marker's class says how the control responds,
so `postprocess.py` can put `threat-code` on its text.
Usage: gen_dot_flow.py <model.json> <out.dot>
"""
from __future__ import annotations

import json
import sys

d = json.load(open(sys.argv[1]))
elements = {e["id"]: e for e in d["elements"].values()}
CLASS = {"caught": "threat-caught", "accepted": "threat-accepted", "let_through": "threat-let-through"}
SHAPE = {"caught": "circle", "accepted": "circle", "let_through": "square"}


def q(s: str) -> str:
    return '"' + s.replace('"', '\\"') + '"'


def nid(i: str) -> str:
    return i.replace(".", "__")


out = ["digraph flow {",
       '  graph [rankdir=LR, fontname="Helvetica", fontsize=13, nodesep=0.4, ranksep=0.6,'
       ' label="wfctl files a security finding only where the trunk opts in.", labelloc=b];',
       '  node [shape=box, style=rounded, fontname="Helvetica", fontsize=12];',
       '  edge [fontname="Helvetica", fontsize=11];']
for zone in (e for e in elements.values() if e["kind"] == "zone"):
    out.append(f'  subgraph cluster_{zone["id"]} {{ label={q(zone["title"])}; class="group";')
    for e in elements.values():
        if e["id"].startswith(zone["id"] + "."):
            out.append(f'    {nid(e["id"])} [label={q(e["title"])}, class="box"];')
    out.append("  }")
n = 0
for r in d["relations"].values():
    src, dst = nid(r["source"]["model"]), nid(r["target"]["model"])
    meta = r.get("metadata") or {}
    markers = []
    for response in ("caught", "accepted", "let_through"):
        for code in filter(None, (c.strip() for c in str(meta.get(response, "")).split(","))):
            n += 1
            m = f"m{n}_{code}"
            out.append(f'  {m} [label={q(code)}, shape={SHAPE[response]}, width=0.3, height=0.3,'
                       f' fixedsize=true, fontsize=10, class={q(CLASS[response])}];')
            markers.append(m)
    refused = r.get("kind") == "refused"
    edge_class = "refused-edge" if refused else "edge"
    chain = [src, *markers, dst]
    for i, (a, b) in enumerate(zip(chain, chain[1:])):
        attrs = [f"class={q(edge_class)}"]
        if i == 0 and r.get("title"):
            attrs.append(f"label={q(r['title'])}")
        if b != dst:
            attrs.append("arrowhead=none")
        elif refused:
            attrs.append('arrowhead=tee')
        out.append(f"  {a} -> {b} [{', '.join(attrs)}];")
out.append("}")
open(sys.argv[2], "w").write("\n".join(out) + "\n")

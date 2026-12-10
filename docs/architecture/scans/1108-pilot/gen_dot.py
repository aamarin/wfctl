"""Write the stability view as DOT, from the model's JSON export, in wfctl's drawing conventions.

The classes are the ones `drawing-style.md` names, so the SVG Graphviz writes
can be read by the same rules as a hand-drawn one: `box`, `nocode`, `edge`,
`wrong-way` for a stable-to-volatile import, and a caption.
Usage: gen_dot.py <model.json> <out.dot>
"""
from __future__ import annotations

import json
import sys

d = json.load(open(sys.argv[1]))
elements = {e["id"]: e for e in d["elements"].values()}
rels = [r for r in d["relations"].values() if r.get("kind") == "imports"]


def q(s: str) -> str:
    return '"' + s.replace('"', '\\"') + '"'


def node(e: dict) -> str:
    cls = "nocode" if "nocode" in (e.get("tags") or []) else "box"
    return f'    {e["id"]} [label={q(e["title"])}, class={q(cls)}];'


lines = [
    "digraph stability {",
    '  graph [rankdir=TB, fontname="Helvetica", fontsize=14, nodesep=0.5, ranksep=1.0,'
    ' label="No context that rarely changes imports one that changes often.", labelloc=b];',
    '  node [shape=box, style="rounded", fontname="Helvetica", fontsize=13];',
    '  edge [fontname="Helvetica", fontsize=11];',
]
for band, title in (("stable", "Rarely change"), ("volatile", "Change often")):
    lines.append(f'  subgraph cluster_{band} {{ label={q(title)}; class="group";')
    for e in sorted(elements.values(), key=lambda e: e["id"]):
        if e["kind"] in ("context", "shared") and band in (e.get("tags") or []):
            lines.append(node(e))
    lines.append("  }")
for r in sorted(rels, key=lambda r: (r["source"]["model"], r["target"]["model"])):
    s, t = r["source"]["model"], r["target"]["model"]
    wrong = "stable" in elements[s]["tags"] and "volatile" in elements[t]["tags"]
    attrs = [f'class={q("wrong-way" if wrong else "edge")}', f'id={q(f"imports-{s}-{t}")}']
    if r.get("title"):
        attrs.append(f'label={q(r["title"])}')
    if wrong:
        attrs.append('color="#cf222e", fontcolor="#cf222e"')
    # Laid out imported-above-importer, so a sound arrow points up the page.
    lines.append(f"  {t} -> {s} [dir=back, {', '.join(attrs)}];")
lines.append("}")
open(sys.argv[2], "w").write("\n".join(lines) + "\n")

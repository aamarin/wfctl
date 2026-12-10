"""Turn Graphviz's SVG into one that meets wfctl's drawing rules.

Usage: postprocess.py <in.svg> <out.svg>

1. Drops the XML declaration, the DOCTYPE wfctl refuses, and Graphviz's comments.
2. Folds the root group's translate into the viewBox, so every label sits at its
   written coordinates and no group holding labels carries a transform.
3. Adds the `<style>` block with GitHub's light and dark colors, and removes
   Graphviz's white background polygon in favour of a `bg` rect.
4. Puts a class on every `<text>`: `name` inside a node, `label` inside an edge,
   and `threat-code` inside a group whose class starts with `threat-`, since
   Graphviz can't put a class on a text element itself.
5. Copies the group's class onto its shapes, so a class rule styles the shape
   rather than relying on a selector wfctl's reader doesn't read.
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

STYLE = """
.bg { fill: #ffffff; }
.box { fill: #f6f8fa; stroke: #57606a; stroke-width: 1.5; }
.nocode { fill: none; stroke: #8c959f; stroke-width: 1.5; stroke-dasharray: 5 4; }
.group { fill: none; stroke: #8c959f; stroke-dasharray: 4 3; }
.edge { stroke: #57606a; stroke-width: 1.5; fill: none; }
.head { fill: #57606a; stroke: #57606a; }
.wrong-way { stroke: #cf222e; stroke-width: 2; fill: none; }
.refused-edge { stroke: #cf222e; stroke-width: 1.5; fill: none; }
.head-red { fill: #cf222e; stroke: #cf222e; }
.name { fill: #1f2328; font-weight: 600; }
.label { fill: #1f2328; }
.refused-label { fill: #cf222e; font-weight: 600; }
.caption { fill: #59636e; }
.boundary { fill: none; stroke: #cf222e; stroke-dasharray: 6 4; }
.threat-caught { fill: #dafbe1; stroke: #1a7f37; }
.threat-accepted { fill: #fff8c5; stroke: #9a6700; stroke-dasharray: 3 2; }
.threat-let-through { fill: #ddf4ff; stroke: #0969da; }
.threat-code { fill: #1f2328; font-weight: 600; }
@media (prefers-color-scheme: dark) {
  .bg { fill: #0d1117; }
  .box { fill: #161b22; stroke: #8b949e; }
  .nocode, .group { stroke: #6e7681; }
  .edge { stroke: #8b949e; }
  .head { fill: #8b949e; stroke: #8b949e; }
  .wrong-way, .refused-edge { stroke: #ff7b72; }
  .threat-caught { fill: #04260f; stroke: #3fb950; }
  .threat-accepted { fill: #2e2205; stroke: #d29922; }
  .threat-let-through { fill: #0c2d6b; stroke: #58a6ff; }
  .head-red, .refused-label { fill: #ff7b72; stroke: #ff7b72; }
  .name, .label, .threat-code { fill: #e6edf3; }
  .caption { fill: #9198a1; }
  .boundary { stroke: #ff7b72; }
}
/* Text inherits its group's stroke otherwise, which smears every label. */
.name, .label, .caption, .threat-code, .refused-label { stroke: none; }
"""

raw = open(sys.argv[1], encoding="utf-8").read()
raw = re.sub(r"<\?xml[^>]*\?>", "", raw)
raw = re.sub(r"<!DOCTYPE[^>]*>", "", raw, flags=re.S)
raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
root = ET.fromstring(raw)
q = lambda tag: f"{{{SVG}}}{tag}"  # noqa: E731

graph = root.find(q("g"))
m = re.search(r"translate\(([-\d.]+) ([-\d.]+)\)", graph.get("transform", ""))
tx, ty = (float(m.group(1)), float(m.group(2))) if m else (0.0, 0.0)
_, _, w, h = (float(v) for v in root.get("viewBox").split())
root.set("viewBox", f"{-tx:g} {-ty:g} {w:g} {h:g}")
root.set("width", f"{w:g}")
root.set("height", f"{h:g}")
del graph.attrib["transform"]

for poly in list(graph):
    if poly.tag == q("polygon") and poly.get("fill") == "white":
        graph.remove(poly)
bg = ET.Element(q("rect"), {"x": f"{-tx:g}", "y": f"{-ty:g}", "width": f"{w:g}",
                            "height": f"{h:g}", "class": "bg"})
graph.insert(0, bg)
style = ET.Element(q("style"))
style.text = STYLE
root.insert(0, style)

for g in root.iter(q("g")):
    classes = (g.get("class") or "").split()
    own = [c for c in classes if c not in ("node", "edge", "cluster", "graph")]
    for child in g:
        if child.tag == q("text"):
            if any(c.startswith("threat-") for c in own):
                child.set("class", "threat-code")
            elif "edge" in classes:
                child.set("class", "refused-label" if {"wrong-way", "refused-edge"} & set(own) else "label")
            elif "node" in classes:
                child.set("class", "name")
            else:
                child.set("class", "caption")
            child.attrib.pop("fill", None)
        # A plain import edge has no class of its own, only Graphviz's `edge`.
        elif child.tag in (q("path"), q("polygon"), q("polyline"), q("ellipse"), q("rect")) and (own or "edge" in classes):
            cls = own[0] if own else "edge"
            if "edge" in classes and child.tag in (q("polygon"), q("polyline")):
                cls = "head-red" if {"wrong-way", "refused-edge"} & set(own) else "head"
            child.set("class", cls)
            child.attrib.pop("fill", None)
            child.attrib.pop("stroke", None)
for text in graph.findall(q("text")):
    text.set("class", "caption")

ET.ElementTree(root).write(sys.argv[2], encoding="unicode")

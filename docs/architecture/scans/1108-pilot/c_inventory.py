"""Pilot C and the population: measure each drawing in the arch root.

For every SVG under drawings/: bytes, boxes, edges, threat markers, and whether
the record linking it has a threat model. Usage: c_inventory.py <repo>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

arch = Path(sys.argv[1]) / "docs" / "architecture"
records = {p.stem: p.read_text() for p in arch.glob("*.md")}
rows = []
for svg in sorted((arch / "drawings").glob("*.svg")):
    t = svg.read_text()
    linked_by = [s for s, body in records.items() if f"drawings/{svg.name}" in body]
    threat = any(re.search(r"^## Threat model", records[s], re.M) for s in linked_by)
    rows.append((svg.name, len(t), len(re.findall(r'class="(?:box|nocode)"', t)),
                 len(re.findall(r'class="(?:edge|refused-edge|wrong-way)[ "]', t)),
                 len(re.findall(r'class="threat-code"', t)), threat, ",".join(linked_by) or "-"))
print("drawing | bytes | boxes | edges | markers | threat model | linked by")
for r in rows:
    print(" | ".join(str(x) for x in r))
print(f"{len(rows)} drawings; {sum(1 for r in rows if r[4])} with markers; "
      f"{sum(1 for r in rows if r[2] <= 6 and r[3] <= 6 and not r[4])} with <=6 boxes, <=6 edges and no markers")
print(f"records with a threat model: {sum(1 for b in records.values() if re.search(r'^## Threat model', b, re.M))}")

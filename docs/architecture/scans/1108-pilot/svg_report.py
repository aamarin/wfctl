"""Report how a generated SVG fares against wfctl's drawing rules.

Usage: svg_report.py <repo> <svg> [<svg-again>]
Prints: byte-identity with a second render, class counts, transform count,
whether a <style> block exists, and what wfctl's own SVG reader reports.
"""
from __future__ import annotations

import collections
import re
import shutil
import sys
import tempfile
from pathlib import Path

repo, svg = Path(sys.argv[1]), Path(sys.argv[2])
text = svg.read_text()
if len(sys.argv) > 3:
    print("byte-identical to second render:", text == Path(sys.argv[3]).read_text())
print("bytes:", len(text))
print("classes:", dict(collections.Counter(re.findall(r'class="([^"]*)"', text))))
print("transform attributes:", len(re.findall(r"\btransform=", text)))
print("first transform:", (re.findall(r'transform="[^"]*"', text) or [""])[0])
print("<style> block:", "<style" in text)
print("prefers-color-scheme:", "prefers-color-scheme" in text)
print("hard-coded fill/stroke attributes:", len(re.findall(r'\b(fill|stroke)="#', text)))

sys.path.insert(0, str(repo))
from wfctl.arch import _drawing  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    rec = Path(tmp)
    (rec / "drawings").mkdir()
    shutil.copy(svg, rec / "drawings" / svg.name)
    drawing = _drawing.read_svg(f"drawings/{svg.name}", rec)
    for field in ("format", "problem", "labels", "markers", "past_edge"):
        if hasattr(drawing, field):
            value = getattr(drawing, field)
            if isinstance(value, (list, tuple, set, frozenset)) and len(value) > 8:
                value = f"{len(value)} items, first: {list(value)[:8]}"
            print(f"wfctl read_svg {field}:", value)

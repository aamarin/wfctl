"""Try many layouts of the LikeC4 stability view and rank them by how readable they are.

Each layout varies the direction, the spacing, the order of the boxes inside each
group, and the order of the two groups. The score reads the positions LikeC4's
JSON export reports. It only shortlists: a person or an agent still looks at the
top renders, since the score can't tell crowded from clear.

Usage: python search_layouts.py [count] [--ortho]

`--ortho` draws every arrow with right-angle bends, which also sets each label
beside its line rather than on it, and asks for a wider gap between the groups.
"""
from __future__ import annotations

import itertools
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

PILOT = Path(__file__).resolve().parent
SRC = PILOT / "d-layout" / "model.c4"
LIKEC4 = PILOT / "node_modules" / ".bin" / "likec4"

OFTEN = ["guard", "evidence", "session", "design", "attention"]
RARELY = ["arch", "core", "tracker", "install"]

STYLE = """    exclude * -[flow]-> *
    style guard, evidence, session, design, attention, arch, core, tracker, install {
      size sm
      textSize lg
      padding sm
    }
    style design, attention { color muted
      border dashed }
    style core, tracker { color slate }
"""

Point = tuple[float, float]
Box = dict[str, Any]


def group(title: str, ids: list[str]) -> str:
    includes = "".join(f"      include {i}\n" for i in ids)
    return f"    group '{title}' {{\n      color slate\n      opacity 8%\n{includes}    }}\n"


def view(name: str, groups: list[str], direction: str, ranksep: int, nodesep: int, routing: str = "") -> str:
    layout = f"{direction} {ranksep} {nodesep} {routing}".rstrip()
    return f"  view {name} {{\n{''.join(groups)}{STYLE}    autoLayout {layout}\n  }}\n"


def curve(points: list[list[float]]) -> list[Point]:
    """Sample the cubic Bezier segments of one edge."""
    out: list[Point] = []
    for k in range(0, len(points) - 3, 3):
        p0, p1, p2, p3 = points[k : k + 4]
        for j in range(13):
            t = j / 12
            u = 1 - t
            x, y = (u**3 * p0[c] + 3 * u * u * t * p1[c] + 3 * u * t * t * p2[c] + t**3 * p3[c] for c in (0, 1))
            out.append((x, y))
    return out


def turn(p: Point, q: Point, r: Point) -> float:
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def crosses(a: Point, b: Point, c: Point, d: Point) -> bool:
    return turn(a, b, c) * turn(a, b, d) < 0 and turn(c, d, a) * turn(c, d, b) < 0


def inside(point: Point, box: Box, margin: float = 0) -> bool:
    return (
        box["x"] - margin < point[0] < box["x"] + box["width"] + margin
        and box["y"] - margin < point[1] < box["y"] + box["height"] + margin
    )


def overlaps(a: Box, b: Box) -> bool:
    return (
        a["x"] < b["x"] + b["width"]
        and b["x"] < a["x"] + a["width"]
        and a["y"] < b["y"] + b["height"]
        and b["y"] < a["y"] + a["height"]
    )


def gap(a: Box, b: Box) -> float:
    """The space between two boxes, negative when they overlap."""
    return max(b["x"] - a["x"] - a["width"], a["x"] - b["x"] - b["width"],
               b["y"] - a["y"] - a["height"], a["y"] - b["y"] - b["height"])


def score(layout: dict[str, Any], min_gap: float = 0) -> tuple[float, dict[str, int]]:
    """Return the penalty, lower being better, and the counts behind it."""
    boxes = {n["id"]: n for n in layout["nodes"] if not n["id"].startswith("@")}
    groups = [n for n in layout["nodes"] if n["id"].startswith("@")]
    group_gap = gap(*groups) if len(groups) == 2 else 0
    edges = [(e, curve(e["points"])) for e in layout["edges"]]
    crossings = through_box = label_hits = 0
    length = 0.0
    for (e, p), (f, q) in itertools.combinations(edges, 2):
        shared = {e["source"], e["target"]} & {f["source"], f["target"]}
        crossings += any(
            crosses(a, b, c, d) and not any(inside(a, boxes[s], 30) for s in shared)
            for a, b in zip(p, p[1:])
            for c, d in zip(q, q[1:])
        )
    for e, p in edges:
        length += sum(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for a, b in zip(p, p[1:]))
        ends = (e["source"], e["target"])
        through_box += sum(k not in ends and any(inside(x, n) for x in p) for k, n in boxes.items())
        label = e.get("labelBBox")
        if not label:
            continue
        label_hits += sum(overlaps(label, n) for n in boxes.values())
        for f, q in edges:
            if f is e:
                continue
            label_hits += any(inside(x, label) for x in q)
            label_hits += bool(f.get("labelBBox")) and overlaps(label, f["labelBBox"])
    width, height = layout["bounds"]["width"], layout["bounds"]["height"]
    total = (
        10 * crossings
        + 30 * through_box
        + 8 * label_hits
        + length / 400
        + width * height / 150000
        + 8 * abs(width / height - 1.4)
        + max(0, min_gap - group_gap) / 5
    )
    counts = {
        "crossings": crossings,
        "through_box": through_box,
        "label_hits": label_hits,
        "length": round(length),
        "width": width,
        "height": height,
        "group_gap": round(group_gap),
    }
    return total, counts


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--ortho"]
    ortho = "--ortho" in sys.argv[1:]
    count = int(args[0]) if args else 600
    routing, min_gap = ("ortho", 150) if ortho else ("", 0)
    model = SRC.read_text().split("\nviews {")[0]
    rng = random.Random(1)
    # The starting point: the styled view before any search.
    views = [view("start", [group("Change often", OFTEN), group("Rarely change", RARELY)], "TopBottom", 70, 40, routing)]
    for i in range(count):
        often = rng.sample(OFTEN, len(OFTEN))
        rarely = rng.sample(RARELY, len(RARELY))
        direction = rng.choice(["TopBottom", "TopBottom", "LeftRight", "RightLeft"])
        ranksep = rng.choice([160, 200, 250] if ortho else [50, 70, 100, 130])
        nodesep = rng.choice([30, 60, 100, 150])
        groups = [group("Change often", often), group("Rarely change", rarely)]
        if rng.random() < 0.5:
            groups.reverse()
        views.append(view(f"v{i}", groups, direction, ranksep, nodesep, routing))
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "model.c4").write_text(model + "\nviews {\n" + "".join(views) + "}\n")
        out = Path(tmp) / "all.json"
        subprocess.run([str(LIKEC4), "export", "json", tmp, "-o", str(out)], check=True, capture_output=True)
        layouts = json.loads(out.read_text())["views"]
    total, counts = score(layouts["start"], min_gap)
    print("start", round(total), counts)
    ranked = sorted((*score(layouts[f"v{i}"], min_gap), f"v{i}") for i in range(count))
    seen: set[tuple[int, int, int]] = set()
    for total, counts, name in ranked:
        key = (counts["width"], counts["height"], counts["crossings"])
        if key in seen:
            continue
        seen.add(key)
        print(name, round(total), counts)
        if len(seen) == 4:
            break


if __name__ == "__main__":
    main()

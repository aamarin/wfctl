"""Print the context-to-context imports the code has today, as JSON.

Reuses the repository's own import check (`.github/scripts/check_imports.py`) to
place each module in its context, so the pilot's implementation facts are the
same ones CI already trusts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(repo / ".github" / "scripts"))
import check_imports as ci  # noqa: E402

domain = ci.read_domain(repo / ci.PAGE)
baseline = ci.read_baseline(repo, domain.packages())
owners, failures = ci.module_contexts(repo, domain, baseline)
if failures:  # an unplaced module's imports would silently drop out of the facts
    sys.exit(f"unplaced modules: {failures}")


def name(owner: ci.Owner) -> str | None:
    if owner.kind == "shared":
        return owner.package
    if owner.kind == "context":
        return owner.package
    return None  # wiring


edges: dict[tuple[str, str], list[str]] = {}
for imp in ci.import_graph(repo / ci.SOURCE):
    src, dst = owners.get(imp.src), owners.get(imp.dst)
    if src is None or dst is None:
        continue
    a, b = name(src), name(dst)
    if a is None or b is None or a == b:
        continue
    edges.setdefault((a, b), []).append(f"{imp.src_path}:{imp.line} -> {imp.dst}")

print(json.dumps({
    "packages": sorted(domain.packages()),
    "shared": sorted(domain.shared),
    "contexts": domain.contexts,
    "map_arrows": sorted([list(e) for e in domain.arrows]) if hasattr(domain, "arrows") else None,
    "imports": [{"from": a, "to": b, "count": len(v), "example": v[0],
                 "modules": sorted({x.split(" -> ")[1].rsplit(".", 1)[-1]
                                    for x in v if x.split(" -> ")[1].count(".") >= 2})}
                for (a, b), v in sorted(edges.items())],
}, indent=1))

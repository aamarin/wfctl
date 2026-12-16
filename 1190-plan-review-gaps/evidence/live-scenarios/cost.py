"""Print what the sessions in <out-dir> cost. Exits 1 when one left no cost, since an unknown cost isn't zero."""
import json, sys
from pathlib import Path

total = 0.0
for f in sorted(Path(sys.argv[1]).glob("c[0-9]*.json")):
    if f.name.endswith("-status.json"): continue
    try: total += json.loads(f.read_text())["total_cost_usd"]
    except (ValueError, KeyError, TypeError): print(f"{f.name} has no cost"); sys.exit(1)
print(f"{total:.2f}")

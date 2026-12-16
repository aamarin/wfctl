import collections, re, sys
import hypothesis, pytest, test_props, model
from histories import damaged, histories
from hypothesis import given, settings
seen = collections.Counter()
@settings(max_examples=400, deadline=None, database=None, derandomize=True)
@given(damaged())
def reach(case):
    h, truth, at, kind, saved = case
    seen["examples"] += 1
    seen["damage " + kind] += 1
    good = [r for r in h["rounds"].values() if r != "BAD"]
    fixes = collections.Counter(f for r in good for f, (s, d) in r["entries"].items() if d in ("applied", "accepted"))
    seen["one finding fixed in 2 rounds"] += any(v > 1 for v in fixes.values())
    seen["3 or more fixes of one rule"] += any(t["since"] > 2 for t in truth.values())
    seen["a reassessment"] += bool(h["lines"])
    for t in truth.values():
        if t["start"] and at:
            seen["damage before / at / after the baseline: " + ("before" if at < t["start"] else "at" if at == t["start"] else "after")] += 1
            break
reach()
for k, v in sorted(seen.items()): print(f"{v:6d}  {k}")

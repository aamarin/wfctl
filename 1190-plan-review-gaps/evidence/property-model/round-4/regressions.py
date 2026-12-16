"""The three histories round 4's review found, run on the corrected rules."""
import model

A, O, F = "applied", "open", "fixed"


def rd(t, d, e):
    return dict(at=t * 10 + 2, entries=e, digest=f"d{d}")


def sc(n):
    return dict(kind="review", time=n * 10, reviewed=f"r{n}")


def show(name, h, f, want):
    got = model.count(h, f)
    ok = got["state"] == want
    print("ok  " if ok else "FAIL", name, got["state"], got.get("count", got.get("missing")))


# TR-031: an unrecorded review 2, then a report that leaves PR-001 out.
h = dict(links={"PR-003": "PR-001"}, lines=[], scan=[sc(i) for i in (1, 2, 3, 4)], digest="d4", rounds={
    1: rd(1, 1, {"PR-001": (O, A, None)}),
    2: rd(3, 3, {"PR-002": (O, None, None)}),
    3: rd(4, 4, {"PR-002": (O, None, 2), "PR-003": (O, None, None), "PR-001": (O, None, 1)})})
show("TR-031 left-out finding", h, "PR-003", "unknown")

# TR-032: round 3's file is moved out, its Round line is deleted, and review 4 is saved as 003.
moved = {1: rd(1, 1, {"PR-001": (O, A, None)}), 2: rd(2, 2, {"PR-001": (O, A, 1)}), 3: rd(4, 4, {"PR-001": (O, None, 2)})}
h = dict(links={}, lines=[], scan=[sc(i) for i in (1, 2, 3, 4)], digest="d4", rounds=moved)
show("TR-032 line deleted", h, "PR-001", "unknown")
show("TR-032 line kept, which is the undercount", {**h, "lines": [("PR-001", 3, frozenset())]}, "PR-001", "known")

# TR-033: round 2 held PR-004's only link, and it's lost from before the baseline.
r = {1: rd(1, 1, {"PR-001": (O, A, None)}), 3: rd(3, 3, {"PR-001": (O, None, 2), "PR-004": (O, None, 2)}),
     4: rd(4, 4, {"PR-001": (O, A, 3), "PR-004": (O, None, 3)}), 5: rd(5, 5, {"PR-001": (O, None, 4), "PR-004": (O, A, 4)}),
     6: rd(6, 6, {"PR-001": (O, None, 5), "PR-004": (O, None, 5)})}
h = dict(links={}, lines=[("PR-004", 3, frozenset())], scan=[sc(i) for i in range(1, 7)], digest="d6", rounds=r)
show("TR-033 lost link", h, "PR-004", "unknown")
h["rounds"][2] = rd(2, 2, {"PR-001": (O, None, 1), "PR-004": (O, A, "PR-001")})
show("TR-033 with round 2 in place", h, "PR-004", "known")

# Found at 20,000 histories with seed 2: only lost round 2 listed PR-004, which
# linked PR-005 to PR-001. The count for PR-001 read as a known 0.
h = dict(links={"PR-005": "PR-004"}, lines=[("PR-001", 3, frozenset())], scan=[sc(i) for i in (1, 2, 3)], digest="d3", rounds={
    1: rd(1, 1, {"PR-001": (O, A, None)}),
    3: rd(3, 3, {"PR-001": (O, None, 2), "PR-005": (O, A, None)})})
show("link to a finding no round lists", h, "PR-001", "unknown")
h["rounds"][2] = rd(2, 2, {"PR-001": (O, None, 1), "PR-004": (O, None, "PR-001")})
h["rounds"][3]["entries"]["PR-004"] = (O, None, 2)
show("the same history with round 2 in place", h, "PR-001", "known")

# TR-034: round 2's section is gone and another review was never recorded, so
# there are as many sections as rounds.
h = dict(links={}, lines=[], scan=[sc(1), sc(3), sc(4)], digest="d4", rounds={
    1: rd(1, 1, {"PR-001": (O, A, None)}), 2: rd(2, 2, {"PR-001": (O, None, 1)}), 3: rd(4, 4, {"PR-001": (O, None, 2)})})
show("TR-034 as many sections as rounds", h, "PR-001", "unknown")
for mut in ("only-section-totals-compared", "unlisted-link-target-ignored"):
    model.MUT = mut
    if mut == "unlisted-link-target-ignored":
        h = dict(links={"PR-005": "PR-004"}, lines=[("PR-001", 3, frozenset())], scan=[sc(i) for i in (1, 2, 3)], digest="d3", rounds={
            1: rd(1, 1, {"PR-001": (O, A, None)}), 3: rd(3, 3, {"PR-001": (O, None, 2), "PR-005": (O, A, None)})})
    show(f"wrong version {mut} is caught here", h, "PR-001", "known")
model.MUT = None

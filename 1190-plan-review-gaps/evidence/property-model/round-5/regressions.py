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
model.MUT = "only-section-totals-compared"
show("wrong version only-section-totals-compared is caught here", h, "PR-001", "known")
model.MUT = None

# PR-004 was raised only in a review nobody recorded, before the baseline, and PR-005 repeats it.
h = dict(links={"PR-005": "PR-004"}, lines=[("PR-001", 2, frozenset())], scan=[sc(i) for i in (1, 2, 3)], digest="d3", rounds={
    1: rd(1, 1, {"PR-001": (O, A, None)}), 2: rd(3, 3, {"PR-001": (O, None, 1), "PR-005": (O, A, None)})})
show("link to a finding only an unrecorded review had", h, "PR-001", "unknown")
model.MUT = "unlisted-link-target-ignored"
show("wrong version unlisted-link-target-ignored is caught here", h, "PR-001", "known")
model.MUT = None

# TR-037: PR-004 repeats PR-001 in the report, and only lost round 2 held its same_as link to PR-002.
def tr037():
    both = lambda t, p, a, b, c: rd(t, t, {"PR-001": (O, a, p), "PR-002": (O, b, p), "PR-004": (O, c, p)})
    return dict(links={"PR-004": "PR-001"}, lines=[(f, 3, frozenset()) for f in ("PR-001", "PR-002", "PR-004")],
                scan=[sc(i) for i in range(1, 7)], digest="d6", rounds={
        1: rd(1, 1, {"PR-001": (O, None, None), "PR-002": (O, None, None)}),
        3: both(3, 2, None, None, None), 4: both(4, 3, A, None, None), 5: both(5, 4, None, A, None), 6: both(6, 5, None, None, None)})


for f in ("PR-001", "PR-002"):
    show("TR-037 both links, " + f, tr037(), f, "unknown")
# TR-038: round 2's file was moved out, and review 3 was saved as a new 002 without PR-004's link.
h = dict(links={}, lines=[(f, 2, frozenset()) for f in ("PR-001", "PR-004")], scan=[sc(i) for i in (1, 2, 3, 4, 5, 6)], digest="d6", rounds={
    1: rd(1, 1, {"PR-001": (O, None, None)}), 2: rd(3, 3, {"PR-001": (O, None, 1), "PR-004": (O, None, None)}),
    3: rd(4, 4, {"PR-001": (O, A, 2), "PR-004": (O, None, 2)}), 4: rd(5, 5, {"PR-001": (O, None, 3), "PR-004": (O, A, 3)}),
    5: rd(6, 6, {"PR-001": (O, None, 4), "PR-004": (O, None, 4)})})
show("TR-038 with no note, the undercount", h, "PR-001", "known")
show("TR-038 with a note that round 2 was moved", {**h, "moved": [2]}, "PR-001", "unknown")
model.MUT = "moved-round-note-ignored"
show("wrong version moved-round-note-ignored is caught here", {**h, "moved": [2]}, "PR-001", "known")
model.MUT = "lost-round-ignored"
show("wrong version lost-round-ignored is caught here", tr037(), "PR-001", "known")
model.MUT = None

# TR-037 with round 2 back in place. Both of PR-004's links count, so the rule was corrected twice.
h = tr037()
h["rounds"][2] = rd(2, 2, {"PR-001": (O, None, 1), "PR-002": (O, None, 1), "PR-004": (O, None, "PR-002")})
show("TR-037 with round 2 in place", h, "PR-001", "known")

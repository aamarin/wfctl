"""Simulates reviews going forward and keeps its own log of each fix, so the
expected count never comes from the rules under test."""
from hypothesis import strategies as st

OTHER = ("deferred", "rejected")


def root(links, f):
    while f in links:
        f = links[f]
    return f


@st.composite
def histories(draw, damage=False):
    n = draw(st.integers(1, 6))
    links, status, silent = {}, {}, set()
    rounds, scan, lines, log = {}, [], [], []
    base, first, clock, number, digest = {}, {}, 0, 0, None
    skip = draw(st.integers(1, n)) if damage and draw(st.booleans()) else None
    marks, lost = [], None
    for i in range(1, n + 1):
        clock += 10
        if draw(st.integers(0, 5)) == 0:
            scan.append(dict(kind=draw(st.sampled_from(["not-run", "sign-off"])), time=clock - 5, reviewed=f"x{i}"))
        for f in status:
            if f in silent:
                status[f] = "fixed"
            elif f in fixed_now:
                status[f] = draw(st.sampled_from(["fixed", "open"]))
            elif status[f] == "fixed" and draw(st.integers(0, 2)) == 0:
                status[f] = "open"
        silent = set()
        for _ in range(draw(st.integers(0 if status else 1, 3))):
            f = f"PR-{len(status) + 1:03d}"
            if status and draw(st.integers(0, 3)):
                links[f] = draw(st.sampled_from(sorted(status)))
            status[f] = "fixed" if draw(st.integers(0, 7)) == 0 else "open"
            first.setdefault(root(links, f), i)
            if status[f] == "fixed":
                log.append((i, f, len(log)))
        scan.append(dict(kind="review", time=clock, reviewed=f"r{i}"))
        digest = f"d{i}"
        entries = {f: (s, None) for f, s in status.items()}
        recorded = i != skip
        if recorded:
            number += 1
        else:
            lost = i
        marks.append((i, number if recorded else None))
        fixed_now, opened = set(), [f for f in sorted(status) if status[f] == "open"]
        for f in draw(st.permutations(opened)):
            move = draw(st.sampled_from(["none", "applied", "accepted", "applied", "other", "silent"]))
            if move in ("applied", "accepted"):
                entries[f] = ("open", move)
                fixed_now.add(f)
                log.append((i, f, len(log)))
            elif move == "other":
                entries[f] = ("open", draw(st.sampled_from(OTHER)))
            elif move == "silent" and i < n:
                silent.add(f)
                log.append((i, f, len(log)))
            if recorded and draw(st.integers(0, 4)) == 0:
                top = root(links, f)
                done = frozenset(g for j, g, _ in log if j == i and root(links, g) == top and g not in silent)
                lines.append((f, number, done))
                held = {k for j, g, k in log if root(links, g) == top and not (j == i and g in silent)}
                base[top] = (i, number, held)
        if recorded:
            rounds[number] = dict(at=clock + draw(st.integers(0, 4)), entries=entries, digest=digest)
            if draw(st.integers(0, 5)) == 0:
                scan.append(dict(kind="review", time=clock + 6, reviewed=f"r{i}"))
    h = dict(links=links, rounds=rounds, scan=scan, lines=lines, digest=digest)
    truth = {}
    for f in status:
        top = root(links, f)
        mine = [k for _, g, k in log if root(links, g) == top]
        held = base[top][2] if top in base else set()
        truth[f] = dict(since=len([k for k in mine if k not in held]), total=len(mine),
                        start=base[top][0] if top in base else None, first=first[top])
    return h, truth, marks, lost


@st.composite
def damaged(draw):
    h, truth, marks, lost = draw(histories(damage=True))
    if lost is not None:
        return h, truth, lost, "unrecorded", [i for i, n in marks if n]
    kind = draw(st.sampled_from(["deleted", "unreadable", "bad-time", "no-scan"]))
    i, n = draw(st.sampled_from(marks))
    at = i
    if kind == "deleted":
        del h["rounds"][n]
    elif kind == "unreadable":
        h["rounds"][n] = "BAD"
    elif kind == "bad-time":
        for s in h["scan"]:
            if s["kind"] == "review" and s["reviewed"] == f"r{i}":
                s["time"] = None
    else:
        h["scan"], at = None, None
    return h, truth, at, kind, [j for j, m in marks if m]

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
    links, same, status, silent = {}, {}, {}, set()
    both, held_in, fixed_now = {}, {}, set()
    rounds, scan, lines, log = {}, [], [], []
    base, first, clock, number, digest = {}, {}, 0, 0, None
    skip = draw(st.integers(1, n)) if damage and draw(st.booleans()) else None
    marks, lost = [], None
    for i in range(1, n + 1):
        clock += 10
        if draw(st.integers(0, 5)) == 0:
            scan.append(dict(kind=draw(st.sampled_from(["not-run", "sign-off"])), time=clock - 5, reviewed=f"x{i}"))
        # A report should carry every finding, and sometimes leaves one out.
        # Only one a saved round lists, since the files show no trace otherwise.
        # It's common in the middle of a history and rare at the end, where it
        # makes every count unknown.
        left_out = {f for f in held_in if draw(st.integers(0, 4 if i < n else 24)) == 0}
        for f in status:
            if f in left_out:
                continue
            if f in silent:
                status[f] = "fixed"
            elif f in fixed_now:
                status[f] = draw(st.sampled_from(["fixed", "open"]))
            elif status[f] == "fixed" and draw(st.integers(0, 2)) == 0:
                status[f] = "open"
        silent &= left_out
        fixed_now &= left_out
        for _ in range(draw(st.integers(0 if status else 1, 3))):
            f = f"PR-{len(status) + 1:03d}"
            if status and draw(st.integers(0, 3)):
                both[f] = draw(st.sampled_from(sorted(status)))
                (links if draw(st.integers(0, 2)) else same)[f] = both[f]
            status[f] = "fixed" if draw(st.integers(0, 7)) == 0 else "open"
            first.setdefault(root(both, f), i)
            if status[f] == "fixed":
                log.append((i, f, len(log)))
        scan.append(dict(kind="review", time=clock, reviewed=f"r{i}"))
        digest = f"d{i}"
        # As #1182 records it: a finding's first entry holds its same_as, and
        # each later entry names the finding's own latest earlier round.
        entries = {f: (s, None, held_in.get(f, same.get(f))) for f, s in status.items() if f not in left_out}
        recorded = i != skip
        if recorded:
            number += 1
        else:
            lost = i
            # Nobody saved these links, so the next round is given them again.
        marks.append((i, number if recorded else None))
        opened = [f for f in sorted(status) if status[f] == "open" and f not in left_out]
        for f in draw(st.permutations(opened)):
            move = draw(st.sampled_from(["none", "applied", "accepted", "applied", "other", "silent"]))
            if move in ("applied", "accepted"):
                entries[f] = ("open", move, entries[f][2])
                fixed_now.add(f)
                log.append((i, f, len(log)))
            elif move == "other":
                entries[f] = ("open", draw(st.sampled_from(OTHER)), entries[f][2])
            elif move == "silent" and i < n:
                silent.add(f)
                log.append((i, f, len(log)))
            if recorded and draw(st.integers(0, 4)) == 0:
                top = root(both, f)
                done = frozenset(g for j, g, _ in log if j == i and root(both, g) == top and g not in silent)
                lines.append((f, number, done))
                held = {k for j, g, k in log if root(both, g) == top and not (j == i and g in silent)}
                base[top] = (i, number, held)
        if recorded:
            held_in.update(dict.fromkeys(entries, number))
            rounds[number] = dict(at=clock + draw(st.integers(0, 4)), entries=entries, digest=digest)
            if draw(st.integers(0, 5)) == 0:
                scan.append(dict(kind="review", time=clock + 6, reviewed=f"r{i}"))
    if draw(st.booleans()):
        lines.sort(key=lambda x: -x[1])  # keeps file order within a round
    if draw(st.integers(0, 5)) == 0:
        scan.append(dict(kind="review", time=clock + 8, reviewed="later"))
    # Only the current report's Repeats lines exist.
    links = {f: g for f, g in links.items() if f in entries}
    h = dict(links=links, rounds=rounds, scan=scan, lines=lines, digest=digest)
    truth = {}
    for f in status:
        top = root(both, f)
        mine = [k for _, g, k in log if root(both, g) == top]
        held = base[top][2] if top in base else set()
        truth[f] = dict(since=len([k for k in mine if k not in held]), total=len(mine),
                        start=base[top][0] if top in base else None, first=first[top])
    truth_left = {f for r in rounds.values() for f in r["entries"]} - set(entries)
    return h, truth, marks, lost, truth_left


@st.composite
def damaged(draw):
    h, truth, marks, lost, left = draw(histories(damage=True))
    if lost is not None:
        return h, truth, lost, "unrecorded", [i for i, n in marks if n], bool(left)
    kind = draw(st.sampled_from(["deleted", "unreadable", "bad-time", "no-scan", "no-section"]))
    i, n = draw(st.sampled_from(marks))
    at = i
    gone = bool(left)
    if kind in ("deleted", "unreadable"):
        kept = {f for m, r in h["rounds"].items() if m != n for f in r["entries"]}
        top = h["rounds"][max(h["rounds"])]["entries"]
        gone = bool(kept - set(top))
    if kind in ("deleted", "unreadable"):
        # Findings whose first saved entry was in that round, which a later
        # round lists again, and whose link isn't in the report.
        listed = {}
        for m in sorted(h["rounds"]):
            for f in h["rounds"][m]["entries"]:
                listed.setdefault(f, []).append(m)
        gone = gone or any(ms[0] == n and len(ms) > 1 and f not in h["links"] for f, ms in listed.items())
        # Findings listed only in that round, which a surviving link still names.
        named = set(h["links"].values())
        for m, r in h["rounds"].items():
            if m != n:
                named |= {e[2] for e in r["entries"].values() if isinstance(e[2], str)}
        gone = gone or bool(named - kept)
    if kind == "deleted":
        del h["rounds"][n]
    elif kind == "unreadable":
        h["rounds"][n] = "BAD"
    elif kind == "bad-time":
        for s in h["scan"]:
            if s["kind"] == "review" and s["reviewed"] == f"r{i}":
                s["time"] = None
    elif kind == "no-section":
        h["scan"] = [s for s in h["scan"] if s["reviewed"] != f"r{i}"]
    else:
        h["scan"], at = None, None
    return h, truth, at, kind, [j for j, m in marks if m], gone

"""Throwaway model of the rules in data-model.md. Not wfctl code."""
BAD = "BAD"
MUT = None  # the wrong implementation under test


def all_links(h):
    """Repeats links from the current report, and same_as links from the rounds."""
    pairs = list(h["links"].items())
    for r in h["rounds"].values():
        if r != BAD:
            pairs += [(f, e[2]) for f, e in r["entries"].items() if isinstance(e[2], str)]
    return pairs


def points_back(h):
    """Each finding whose first readable entry names its own entry in a round
    that can't be read, with that round's number."""
    first = {}
    for n, r in sorted(h["rounds"].items()):
        if r != BAD:
            for f, e in r["entries"].items():
                first.setdefault(f, e[2])
    return {f: n for f, n in first.items() if isinstance(n, int) and h["rounds"].get(n, BAD) == BAD}


def lost_links(h):
    """A link may be gone with a lost round, or with a finding the report leaves
    out. A finding that a link names and no readable round lists had its own
    link in a lost round."""
    if MUT == "lost-link-ignored":
        return set()
    latest = h["rounds"][max(h["rounds"])]
    seen = {f for r in h["rounds"].values() if r != BAD for f in r["entries"]}
    out = set() if MUT == "left-out-finding-ignored" else seen - set(latest["entries"])
    if MUT != "unlisted-link-target-ignored":
        out |= {b for _, b in all_links(h)} - seen
    return out | {f for f in points_back(h) if f not in h["links"]}


def family(h, fid):
    group, grew = {fid}, True
    while grew:
        grew = False
        for a, b in all_links(h):
            if (a in group) != (b in group):
                group |= {a, b}
                grew = True
    return {fid} if MUT == "ignores-links" else group


def corrections(h, group):
    found = []
    good = [(n, r) for n, r in sorted(h["rounds"].items()) if r != BAD]
    for f in sorted(group):
        listed = [(n, r["entries"][f]) for n, r in good if f in r["entries"]]
        for i, (n, (status, disp, _)) in enumerate(listed):
            if status == "fixed":
                if i == 0 or MUT == "counts-carried-fixed":
                    found.append((n, f))
                continue
            nxt = listed[i + 1][1][0] if i + 1 < len(listed) else None
            by_disp = disp in ("applied", "accepted") or (MUT == "counts-any-disposition" and disp)
            if MUT == "only-successful-fixes":
                by_disp = by_disp and nxt != "open"
            if by_disp or nxt == "fixed":
                found.append((n, f))
        if MUT == "reopen-drops-count" and listed and listed[-1][1][0] == "open":
            found = [c for c in found if c[1] != f or c[0] == listed[-1][0]]
    if MUT == "once-per-finding":
        found = [(n, f) for i, (n, f) in enumerate(found) if f not in {g for _, g in found[:i]}]
    return sorted(found)


def count(h, fid):
    rounds, group = h["rounds"], family(h, fid)
    latest = max(rounds, default=0)
    if not latest or (rounds[latest] != BAD and rounds[latest]["digest"] != h["digest"]):
        return dict(state="unrecorded")
    if rounds[latest] == BAD:
        return dict(state="unknown", line=None)
    good = {n: r for n, r in rounds.items() if r != BAD}
    missing = []
    if not any(fid in r["entries"] for r in good.values()):
        missing.append("named finding")
    lines = [x for x in h["lines"] if x[0] in group]
    base = None
    for x in lines:
        if base is None or (x[1] > base[1] if MUT == "first-of-two-lines" else x[1] >= base[1]):
            base = x
    made = corrections(h, group)
    if base is None:
        if any(not any(f in r["entries"] for r in good.values()) for f in group):
            missing.append("linked finding")
        none = [n for n, r in good.items() if not group & set(r["entries"])]
        lists = [n for n, r in good.items() if group & set(r["entries"])]
        lists += [n for f, n in points_back(h).items() if f in group]
        begins = min(lists, default=0)
        start = max([n for n in none if n < begins or MUT == "any-empty-round-starts"], default=0)
        after = set()
    else:
        _, start, after = base
        if not after <= {f for n, f in made if n == start}:
            missing.append("baseline names a finding with no correction")
    if MUT == "last-line-in-file" and lines:
        _, start, after = lines[-1]
        base = lines[-1]
    low = start if start and MUT != "skips-baseline-round" else start + 1
    for n in range(low, latest + 1):
        if n not in good:
            missing.append(f"round {n}")
    check_scan = start != latest or MUT == "scan-always-matters"
    if check_scan:
        missing += scan_gaps(h, good, start, latest)
    since = [(n, f) for n, f in made if base is None or n > start or (n == start and (f not in after or MUT == "line-ids-ignored"))]
    if MUT == "baseline-ignored":
        since = made
    if MUT == "baseline-skips-own-round" and base is not None:
        since = [c for c in since if c[0] > start]
    missing += [f"a link of {f}" for f in sorted(lost_links(h))]
    if MUT == "missing-is-fine":
        missing = []
    at = latest - 1 if MUT == "line-names-earlier-round" and missing and latest > 1 else latest
    line = (at, frozenset(f for n, f in made if n == at))
    if missing:
        return dict(state="unknown", line=line, missing=missing, least=len(since))
    return dict(state="known", count=len(since), total=len(made), line=line)


def scan_gaps(h, good, start, latest):
    if h["scan"] is None:
        return ["scan file"]
    secs = []
    for s in h["scan"]:
        if s["kind"] != "review":
            if MUT == "sign-off-needs-a-round":
                secs.append(s)
            continue
        if secs and s["reviewed"] == secs[-1]["reviewed"] and MUT != "second-section-is-a-review":
            continue
        secs.append(s)
    began = good[start]["at"] if start in good else -1
    if MUT == "skips-baseline-round" and start and start not in good:
        # Starts from the first round after the unreadable one.
        began = min(r["at"] for n, r in good.items() if n > start) - 5
    if MUT == "unrecorded-before-family-ignored" and start == 0:
        began = min((r["at"] for r in good.values()), default=-1)
    last = good[latest]["at"]
    before = [i for i, s in enumerate(secs) if s["time"] is not None and s["time"] <= began]
    edge = max(before, default=-1)
    scope = [s for i, s in enumerate(secs) if i > edge and (s["time"] is None or s["time"] <= last)]
    gaps = ["a review time"] if any(s["time"] is None for s in scope) else []
    if MUT == "only-section-totals-compared":
        rounds = [n for n in range(start + 1, latest + 1) if n in good]
        return gaps if len(scope) == len(rounds) else gaps + ["a section"]
    if MUT == "bad-time-ignored":
        gaps = []
    owned = set()
    for n in range(start + 1, latest + 1):
        if n not in good:
            continue
        own = [i for i, s in enumerate(secs) if s["time"] is not None and s["time"] <= good[n]["at"]]
        if not own or own[-1] in owned or (own[-1] <= edge and MUT != "start-section-reused"):
            if MUT != "missing-section-ignored":
                gaps.append(f"section for round {n}")
        else:
            owned.add(own[-1])
    for i, s in enumerate(secs):
        if i > edge and s["time"] is not None and (s["time"] <= last or MUT == "later-section-is-a-review") and i not in owned:
            gaps.append(f"review at {s['time']}")
    return gaps

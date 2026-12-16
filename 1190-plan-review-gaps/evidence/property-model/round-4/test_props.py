import copy
import model
from histories import damaged, histories
from hypothesis import assume, given, settings

S = settings(max_examples=400, deadline=None, database=None, derandomize=True)


@S
@given(histories())
def test_a_complete_history_gives_the_number_of_fixes_made(case):
    h, truth, _, _, left = case
    for f, t in truth.items():
        got = model.count(h, f)
        if left:
            assert got["state"] == "unknown" and any(m.startswith("a link") for m in got["missing"]), (f, got)
            continue
        assert got["state"] == "known", (f, got)
        assert (got["count"], got["total"]) == (t["since"], t["total"]), f


@S
@given(damaged())
def test_a_known_count_is_never_lower_than_the_fixes_made(case):
    h, truth, *_ = case
    for f, t in truth.items():
        got = model.count(h, f)
        assert got["state"] != "known" or got["count"] >= t["since"], (f, got, t)


@S
@given(damaged())
def test_damage_matters_only_from_where_the_history_starts(case):
    h, truth, at, kind, saved, gone = case
    last = int(h["digest"][1:])
    whole = [i for i in saved if kind not in ("deleted", "unreadable", "unrecorded") or i != at]
    for f, t in truth.items():
        if t["start"] is None:
            # The last whole round that lists none of the rule's findings.
            t["start"] = max((i for i in whole if i < t["first"]), default=0)
        got = model.count(h, f)
        listed = any(r != "BAD" and f in r["entries"] for r in h["rounds"].values())
        if gone or not listed:
            assert got["state"] != "known", (f, got)
        elif kind == "no-scan":
            assert (got["state"] == "known") == (t["start"] == last), (f, got, t)
        elif kind in ("bad-time", "unrecorded", "no-section"):
            # A bad time in the starting round's own section could also be a
            # later review nobody recorded, so it reads as unknown.
            hurt = t["start"] != last and (at > t["start"] or (kind == "bad-time" and at == t["start"]))
            assert (got["state"] == "known") == (not hurt), (f, got, t, at)
        else:
            assert (got["state"] == "known") == (at < t["start"]), (f, got, t, at)


@S
@given(damaged())
def test_copying_the_printed_line_always_settles_the_count(case):
    h, truth, *_ = case
    for f in truth:
        got = model.count(h, f)
        if got["state"] == "unrecorded" or got["line"] is None:
            continue
        if not any(r != "BAD" and f in r["entries"] for r in h["rounds"].values()):
            continue
        h2 = copy.deepcopy(h)
        h2["lines"].append((f, *got["line"]))
        after = model.count(h2, f)
        if after["state"] == "unknown":
            # Only a link that may be lost outlives a reassessment. The agent
            # then reuses the answer it has, and still counts from zero.
            assert all(m.startswith("a link") for m in after["missing"]), (f, got, after)
            assert after["least"] == 0, (f, got, after)
        else:
            assert after["state"] == "known" and after["count"] == 0, (f, got, after)


@S
@given(histories())
def test_one_more_fix_adds_one_to_its_own_rule_and_nothing_else(case):
    h, truth, _, _, left = case
    n = max(h["rounds"])
    assume(not left)
    free = [f for f, (s, d, _) in h["rounds"][n]["entries"].items() if s == "open" and d is None]
    assume(free)
    before = {f: model.count(h, f)["count"] for f in truth}
    h["rounds"][n]["entries"][free[0]] = ("open", "applied", h["rounds"][n]["entries"][free[0]][2])
    group = model.family(h, free[0])
    for f in truth:
        assert model.count(h, f)["count"] == before[f] + (f in group), f

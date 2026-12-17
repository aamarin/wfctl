"""Every small history on a minute grid: which gaps after the baseline go unseen, and which complete histories read unknown."""
import sys; sys.path.insert(0, sys.argv[1])
from datetime import datetime, timedelta, timezone
from itertools import product
from wfctl.evidence import _plan_corrections as pc
print(pc.__file__)
T0 = datetime(2026, 12, 1, 10, tzinfo=timezone.utc); at = lambda m: T0 + timedelta(minutes=m)
miss = missbad = comp = compunk = pre = preunk = 0; compsame = 0
missed_examples = []
for n in (2, 3, 4, 5):
    # gap before each review, delay before its save (0 = same minute), recorded or not; the last is recorded
    for gaps in product((0, 1), repeat=n - 1):
        for delays in product((0, 1), repeat=n):
            for rec in product((True, False), repeat=n - 1):
                rec = (*rec, True)
                clock = 0; secs = []; rounds = {}; which = {}
                for i in range(n):
                    if i: clock += gaps[i - 1]
                    secs.append(pc.Section(at(clock), f"r{i}", f"## Review {i}"))
                    if rec[i]:
                        clock += delays[i]
                        k = len(rounds) + 1; which[k] = i
                        rounds[k] = pc.SavedRound(at(clock), {"PR-001": pc.Entry("open")})
                for b in [k for k in rounds if k < max(rounds)]:
                    h = pc.History(rounds, (), tuple(secs), (pc.Baseline("PR-001", b),))
                    unknown = bool(pc.count_plan(h, "PR-001").missing)
                    after = any(not rec[j] for j in range(which[b] + 1, n))
                    before = any(not rec[j] for j in range(which[b]))
                    if after:
                        miss += 1; missbad += not unknown
                    elif before:
                        pre += 1; preunk += unknown
                    else:
                        comp += 1; compunk += unknown
print(f"a review after the baseline wasn't saved: {miss}, read as known: {missbad}")
print(f"complete: {comp}, read as unknown: {compunk}")
print(f"only a review before the baseline wasn't saved: {pre}, read as unknown: {preunk}")

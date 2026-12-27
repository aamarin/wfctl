"""Throwaway model, fourth version. "final" follows plan.md's order: expire, save, expire. Synthetic data only. Not wfctl code.

A run goes one step at a time, and the CLI, the user, and other commands act between
its steps. Three designs:
  planned  the planning files as round 3 reviewed them, in their order, with commands
           that don't take the lock
  full     the shorter rule, every command takes the lock, today's whole scope
  split    saving, expiry, and the removal check are separate, and no session has a record
"""
import random, sys, collections

class Sess:
    def __init__(s, sid, t, root=None, inside=False, known=True):
        s.sid, s.root, s.inside, s.known, s.starts = sid, root or sid, inside, known, [t]
        s.msgs, s.file, s.active = [], True, False

class World:
    def __init__(w, design, lock=None):
        w.d, w.t, w.s, w.run = design, 0, {}, None
        w.lock = lock if lock is not None else design != "planned"
        w.periods, w.days, w.floor = [], None, -1
        w.copy, w.sig, w.rec, w.yes = {}, {}, {}, {}
        w.dead, w.bad, w.looked = set(), [], {}
    # facts
    def on(w): return bool(w.periods) and w.periods[-1][1] is None
    def inp(w, t, p=None): return any(a <= t and (b is None or t < b) for a, b in (w.periods if p is None else p))
    def vis(w, s): return s.known and s.file
    def last(w, s): return max([t for t, _ in s.msgs] or s.starts)
    def r(w, sid): return dict(w.rec.get(sid) or dict(cut=-1, holds=0, seen=None, last=None, expired=False))
    # commands
    def settle(w):
        """A command that takes the lock waits for the run to finish."""
        if w.lock and w.run:
            for _ in w.run: pass
            w.run = None
    def turn_on(w, days=None):
        w.settle()
        if days and w.days and days > w.days: w.floor = max(w.floor, w.t - w.days)
        w.days = days or w.days or 90
        if not w.on(): w.periods.append([w.t, None])
    def turn_off(w):
        w.settle()
        if w.on(): w.periods[-1] = [w.periods[-1][0], w.t]
    def hold(w, s, n):
        if w.d in ("split", "final"): return
        w.settle()
        if w.d == "full" and s.sid not in w.rec: return   # nothing to hold or release
        r = w.r(s.sid); r["holds"] = n; w.rec[s.sid] = r
    def accept(w, s): w.settle(); w.yes[s.sid] = w.t
    # writing and deleting copies, with the checks that define a failure
    def put(w, s, ms):
        old = w.copy.get(s.sid, set())
        for m in ms - old:
            if not w.inp(m[0]): w.bad.append("copied without permission")
            if m in w.dead: w.bad.append("expired message came back")
        if old | ms: w.copy[s.sid] = old | ms
    def drop(w, s, days):
        c = w.copy.get(s.sid)
        if c:
            if w.on() and w.vis(s) and any(w.inp(t) and t >= w.t - w.days and t >= w.floor for t, _ in s.msgs): w.bad.append("deleted early")
            if w.held.get(s.sid): w.bad.append("deleted a held copy")
            # A branch wfctl already found keeps shared messages in the full design (approved decision).
            shared = {m for o in w.s.values() if o is not s and w.d not in ("split", "final") and o.sid in w.rec for m in o.msgs if m[0] > w.rec[o.sid]["cut"]}
            w.dead |= set(c) - shared
            del w.copy[s.sid]; w.sig.pop(s.sid, None)
    held = property(lambda w: w.true_holds)
    # a run
    def start_run(w, works=True, upto=None):
        if w.run or not w.periods: return
        w.run = w.steps_final(works) if w.d == "final" else w.steps_split(works) if w.d in ("split", "final") else w.steps_full(works)
    def steps_full(w, works):
        periods, days = [list(p) for p in w.periods], w.days
        ss = list(w.s.values())
        for s in ss:                                     # look at each new conversation
            if w.vis(s) and s.sid not in w.rec:
                r = w.r(s.sid); r["seen"], r["last"] = len(s.msgs), w.last(s)
                cuts = [o["cut"] for k, o in w.rec.items() if k in w.s and w.s[k].root == s.root and (o["expired"] or w.d == "full") and o["cut"] >= 0]
                if cuts: r["cut"] = max(cuts)
                w.rec[s.sid] = r
        yield
        for s in ss:                                     # delete expired copies
            r = w.r(s.sid)
            if r["last"] is None or r["holds"] or w.t <= r["last"] + days: continue
            if w.d == "full" and w.vis(s) and len(s.msgs) != r["seen"]: continue
            yield
            if w.d == "full" and w.vis(s) and len(s.msgs) != r["seen"]: continue
            w.drop(s, days); r["expired"], r["cut"] = True, max(r["cut"], r["last"]); w.rec[s.sid] = r
        for s in sorted(ss, key=w.last):                 # save the changed ones
            if not w.vis(s) or (w.d == "planned" and periods[-1][1] is not None): continue
            r = w.r(s.sid); yield
            snap = list(s.msgs); yield
            ms = {m for m in snap if w.inp(m[0], periods) and m[0] > r["cut"]}
            if not works: continue
            if ms and periods[-1][1] is None: w.put(s, ms); w.sig[s.sid] = len(snap); r["expired"] = False
            r["seen"], r["last"] = len(snap), max([t for t, _ in snap] or [s.starts[0]])
            yield
            w.rec[s.sid] = r
    def steps_split(w, works):
        periods, days, floor = [list(p) for p in w.periods], w.days, w.floor
        ss = list(w.s.values()); on = periods[-1][1] is None
        for s in sorted(ss, key=w.last):                 # save the changed ones
            if not (on and works and w.vis(s)) or w.sig.get(s.sid) == len(s.msgs): continue
            yield
            snap = list(s.msgs); now = w.t; yield
            ms = {m for m in snap if w.inp(m[0], periods) and m[0] >= floor and m[0] >= now - days}
            if ms: w.put(s, ms)
            w.sig[s.sid] = len(snap)                     # a look that finds nothing new still counts
        for s in ss:                                     # then delete what the copies say is overdue
            c = w.copy.get(s.sid)
            if not c or w.t <= max(t for t, _ in c) + days: continue
            if on and w.vis(s) and w.sig.get(s.sid) != len(s.msgs): continue
            w.drop(s, days); yield
    def steps_final(w, works):
        periods, days, floor = [list(p) for p in w.periods], w.days, w.floor
        ss = list(w.s.values()); on = periods[-1][1] is None
        def expire():
            for s in ss:
                c = w.copy.get(s.sid)
                if not c or w.t <= max(t for t, _ in c) + days: continue
                yield
                if on and w.vis(s) and w.sig.get(s.sid) != len(s.msgs) and w.t <= w.last(s) + days: continue
                w.drop(s, days); w.sig[s.sid] = w.looked.get(s.sid)
        yield from expire()
        for s in sorted(ss, key=w.last):
            if not (on and works and w.vis(s)) or w.sig.get(s.sid) == len(s.msgs): continue
            yield
            snap = list(s.msgs); now = w.t; yield
            ms = {m for m in snap if w.inp(m[0], periods) and m[0] >= floor and m[0] >= now - days}
            if ms: w.put(s, ms)
            w.sig[s.sid] = w.looked[s.sid] = len(snap)
        yield from expire()
    def restore_settings(w, days):
        w.settle(); w.days = days; w.floor = w.t
        if not w.on(): w.periods.append([w.t, None])
    # the removal check
    def covered(w, s):
        r = w.r(s.sid)
        if s.sid in w.copy: return True
        if w.d == "planned" and r["expired"]: return False
        if w.vis(s): return any(w.inp(t) and t > r["cut"] for t, _ in s.msgs)
        L = [t for t in s.starts if t > r["cut"]]
        return any(w.inp(t) or (s.inside and (w.on() or t < w.periods[-1][1])) for t in L)
    def stops(w, s):
        if not s.inside or not w.periods or not s.file: return False
        if w.yes.get(s.sid) is not None and w.last(s) <= w.yes[s.sid]: return False
        if w.d in ("split", "final"): return True
        full = w.vis(s) and {m for m in s.msgs if w.inp(m[0]) and m[0] > w.r(s.sid)["cut"]} <= w.copy.get(s.sid, set())
        return w.covered(s) and (s.active or not full)
    def remove(w, works=True):
        w.settle()
        if w.run is None and w.periods:
            w.start_run(works)
            for _ in w.run: pass
            w.run = None
        if any(w.stops(s) for s in w.s.values()): return "stop"
        for s in w.s.values():
            if s.inside and s.file:
                lost = {m for m in s.msgs if w.inp(m[0]) and m[0] >= w.t - (w.days or 0) and m[0] >= w.floor and m[0] > w.r(s.sid)["cut"]} - w.copy.get(s.sid, set())
                if lost and not (w.yes.get(s.sid) is not None and w.last(s) <= w.yes[s.sid]): w.bad.append("removal destroyed a conversation")
                s.file = False
        return "removed"

def fuzz(design, n, lock=None, seed=11, resumes=True):
    rnd = random.Random(seed); hits = collections.Counter(); seen = collections.Counter(); ex = {}
    for i in range(n):
        w = World(design, lock); w.true_holds = {}; trail = []
        for k in range(rnd.randint(5, 26)):
            if w.run and rnd.random() < .6:
                try: next(w.run); seen["step beside other events"] += 1
                except StopIteration: w.run = None
                trail.append((w.t, "step"))
            else:
                w.t += rnd.choice([0, 0, 1, 1, 20, 60, 89]) if not w.run else rnd.choice([0, 1])
                op = rnd.choice("on on on180 off new new msg msg msg run run run badrun kill clidel remove accept hold hold release fork fork resume end lose".split())
                L = [s for s in w.s.values() if s.file]; s = rnd.choice(L) if L else None
                trail.append((w.t, op, s and s.sid)); seen[op + (" during a run" if w.run else "")] += 1
                if op == "on": w.turn_on()
                elif op == "on180": w.turn_on(180)
                elif op == "off": w.turn_off()
                elif op == "lose" and design == "final" and w.periods: w.restore_settings(rnd.choice([90, 180]))
                elif op == "new": q = Sess(f"s{k}", w.t, inside=rnd.random() < .4, known=rnd.random() < .85); q.msgs.append((w.t, f"{q.sid}:0")); w.s[q.sid] = q
                elif op in ("msg", "resume") and s:
                    if op == "resume" or w.t - w.last(s) > 30: s.starts.append(w.t); s.active = True
                    s.msgs.append((w.t, f"{s.sid}:{len(s.msgs)}"))
                elif op == "fork" and s: q = Sess(f"f{k}", w.t, s.root, s.inside, s.known); q.msgs = list(s.msgs) + [(w.t, f"{q.sid}:n")]; w.s[q.sid] = q
                elif op in ("run", "badrun"): w.start_run(op == "run")
                elif op == "kill": w.run = None
                elif op == "clidel" and s and not s.inside: s.file = False
                elif op == "remove": seen[w.remove()] += 1
                elif op == "accept" and s: w.accept(s)
                elif op == "hold" and s and s.sid in w.copy: w.hold(s, 1); w.true_holds[s.sid] = design not in ("split", "final")
                elif op == "release" and s: w.hold(s, 0); w.true_holds[s.sid] = False
                elif op == "end" and s: s.active = False
            if w.bad: break
        if not w.bad:
            w.run = None
            if w.periods:
                for _ in range(2):
                    w.start_run(True)
                    for _ in w.run: pass
                    w.run = None
                for sid, c in w.copy.items():
                    if w.t > max(t for t, _ in c) + w.days and not w.true_holds.get(sid) and w.t > w.last(w.s[sid]) + w.days: w.bad.append("kept past its date")
                for s in w.s.values(): s.active = False; w.accept(s)
                if w.remove() == "stop": w.bad.append("stuck after a yes")
        for b in set(w.bad):
            hits[b] += 1
            if b not in ex or len(trail) < len(ex[b]): ex[b] = trail
    return hits, seen, ex

if __name__ == "__main__":
    for seed in (11, 12, 13, 14):
        for name, lock in (("final, commands skip the lock", False), ("final", None)):
            h, seen, ex = fuzz("final", 60000, lock, seed)
            print(seed, f"{name:32}", dict(h) or "nothing broken")
            if lock is None:
                print("   exercised:", {k: v for k, v in seen.items() if "during" in k or k in ("stop", "removed", "fork", "resume", "lose", "step beside other events")})
                for b, t in ex.items(): print("   shortest", b, t)

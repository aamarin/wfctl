"""The maintainer's four cases, each run against the three designs."""
import sys; sys.path.insert(0, sys.argv[1])
from model3 import World, Sess
def go(w, works=True):
    w.start_run(works)
    for _ in w.run: pass
    w.run = None
def mk(d, days=90): w = World(d); w.true_holds = {}; w.turn_on(days); return w
def add(w, sid, n=1, **k):
    s = Sess(sid, w.t, **k); s.msgs = [(w.t, f"{sid}:{i}") for i in range(n)]; w.s[sid] = s; return s
def msg(w, s): s.msgs.append((w.t, f"{s.sid}:{len(s.msgs)}"))
def off_during_save(d):
    w = mk(d); s = add(w, "a"); w.t = 1; msg(w, s); w.start_run(); next(w.run)
    w.t = 2; w.turn_off(); w.t = 3; msg(w, s)
    if w.run:
        for _ in w.run: pass
    return not w.bad
def hold_during_save(d):
    w = mk(d); s = add(w, "a"); go(w); w.t = 1; msg(w, s); w.start_run(); next(w.run); next(w.run)
    w.hold(s, 1); w.true_holds["a"] = True
    if w.run:
        for _ in w.run: pass
    w.run = None; w.t = 200; go(w); return "a" in w.copy
def two_saves_at_once(d):
    w = mk(d); s = add(w, "a", 3); w.start_run(); next(w.run); r = w.run; w.start_run(); same = w.run is r
    for _ in w.run: pass
    return same and len(w.copy["a"]) == 3
def resumed_day_85_run_day_95(d):
    w = mk(d); s = add(w, "a", 2); go(w); w.t = 85; msg(w, s); w.t = 95; go(w); return "a" in w.copy and not w.bad
def resumed_after_expiry(d):
    w = mk(d); s = add(w, "a", 2); go(w); w.t = 91; go(w); w.t = 92; msg(w, s); go(w); return len(w.copy.get("a", ())) == 1
def resumed_after_expiry_inside_stops(d):
    w = mk(d); s = add(w, "a", 1, inside=True); go(w); w.t = 91; go(w); w.t = 92; msg(w, s); return w.remove(works=False) == "stop"
def days_raised_after_expiry(d):
    w = mk(d); s = add(w, "a", 2); go(w); w.t = 91; go(w); w.t = 100; w.turn_on(180); go(w); return "a" not in w.copy
def branch_keeps_recent_shared(d):
    w = mk(d); a = add(w, "a", 2); go(w); w.t = 80; f = add(w, "f", 0, root="a"); f.msgs = list(a.msgs); msg(w, f); go(w); w.t = 95; go(w); return len(w.copy.get("f", ())) == 3 and "a" not in w.copy
def branch_keeps_shared_older_than_the_period(d):
    w = mk(d); a = add(w, "a", 1); go(w)
    for t in (50, 95): w.t = t; msg(w, a); go(w)
    w.t = 100; f = add(w, "f", 0, root="a"); f.msgs = list(a.msgs); msg(w, f); go(w); w.t = 187; go(w); return len(w.copy.get("f", ())) == 4
def branch_after_resume_after_expiry(d):
    w = mk(d); a = add(w, "a", 1); go(w); w.t = 91; go(w); w.t = 92; msg(w, a); go(w); f = add(w, "f", 0, root="a"); f.msgs = list(a.msgs); go(w); return len(w.copy.get("f", ())) == 1
def branch_after_the_original_loss_was_accepted(d):
    w = mk(d); a = add(w, "a", 1, inside=True); w.accept(a); w.t = 1; f = add(w, "f", 0, root="a", inside=True, known=False); f.msgs = list(a.msgs); return w.remove(works=False) == "stop"
def branch_after_off_never_found(d):
    w = mk(d); a = add(w, "a", 1, inside=True, known=False); w.accept(a); w.t = 1; w.turn_off(); w.t = 2; f = add(w, "f", 0, root="a", inside=True, known=False); f.msgs = list(a.msgs); return w.remove() == "stop"
def ended_and_fully_copied_inside_continues(d):
    w = mk(d); a = add(w, "a", 1, inside=True); go(w); return w.remove() == "removed"
def hold_past_expiry(d):
    w = mk(d); a = add(w, "a"); go(w); w.hold(a, 1); w.true_holds["a"] = d != "split"; w.t = 200; go(w); return "a" in w.copy
D = ("planned", "full", "split")
print(f"{'':46}", *[f"{d:8}" for d in D])
for f in [v for k, v in list(globals().items()) if callable(v) and k not in ("World", "Sess", "go", "mk", "add", "msg")]:
    print(f"{f.__name__:46}", *[f"{'yes' if f(d) else 'NO':8}" for d in D])

"""Stop a save at every step it takes, then lose or damage a round, and check the count.

Each stop is a forked process ended with os._exit, so no cleanup code runs, or
an OSError raised at that step, so the cleanup code does.
"""
import json, os, shutil, tempfile
from collections import Counter
from pathlib import Path
import pytest
from tests.test_findings import repo, withheld_off
from tests.test_rounds import decided, spec
from tests.test_plan_corrections import at, command, review
from wfctl._plan_review import identity
from wfctl.evidence import _rounds, _plan_corrections as pc
from wfctl.evidence._findings import FindingsRefused

__all__ = ["repo", "spec"]
A, B, C = "PR-001", "PR-002", "PR-003"
LINKS = {B: A, C: B}
clock = [0]


def look(spec, minute, found):
    """One review: its report and scan section."""
    clock[0] = minute
    review(spec, minute, found, LINKS, recorded=False)
    report = spec / "plan-review.md"
    report.write_text(report.read_text().replace("| --- | --- | --- |\n",
        f"| --- | --- | --- |\n| plan.md | {identity(spec / 'plan.md')} | plan |\n", 1))


def fixed(spec, f):
    plan = spec / "plan.md"
    plan.write_text(plan.read_text() + f"\nFixed {f}.\n")
    return {"id": f, "disposition": "applied", "evidence": {"kind": "doc", "ref": f"plan.md {identity(plan)}"}}


def save(repo, spec, table):
    path = repo.parent / "t.json"
    path.write_text(json.dumps(table))
    return _rounds.record_round(repo, spec, "plan-review", path)


def scenario(name, repo, spec):
    """The state before the save that's stopped, and that save's table."""
    listed = spec / _rounds.ROUND_LIST
    o = {A: "open", B: "open", C: "open"}
    look(spec, 10, o)
    if name == "the first round":
        return [fixed(spec, A)]
    save(repo, spec, [fixed(spec, A)])
    if name == "the latest round again":
        return [fixed(spec, B)]
    if name == "an old round with no list, again":
        listed.unlink()
        return [fixed(spec, B)]
    look(spec, 20, o)
    if name == "a new round":
        return [fixed(spec, B)]
    if name == "a new round, after old rounds with no list":
        listed.unlink()
        return [fixed(spec, B)]
    save(repo, spec, [fixed(spec, A)])
    look(spec, 30, o)
    if name == "a new round that rewrites two earlier ones":
        return [decided(A, "unverified", {"kind": "test"}, security=True), fixed(spec, B)]
    raise AssertionError(name)

NAMES = ["the first round", "the latest round again", "a new round", "an old round with no list, again",
         "a new round, after old rounds with no list", "a new round that rewrites two earlier ones"]


def stopped(repo, spec, table, at_step, how, log=None):
    """Run the save in its own process and stop it at one step."""
    (repo.parent / "t.json").write_text(json.dumps(table))
    pid = os.fork()
    if pid:
        return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1])
    try:
        seen = [0]
        def wrap(label, real, target):
            def step(*a, **k):
                seen[0] += 1
                mine = seen[0] == at_step
                if log is not None:
                    with open(log, "a") as f: f.write(f"{label} {Path(str(target(a, k))).name}\n")
                if mine and how == "killed before": os._exit(9)
                if mine and how == "error": raise OSError(28, "No space left on device")
                out = real(*a, **k)
                if mine and how == "killed after": os._exit(9)
                return out
            return step
        class Half:
            def __init__(self, f): self.f = f
            def __enter__(self): self.f.__enter__(); return self
            def __exit__(self, *a): return self.f.__exit__(*a)
            def write(self, text):
                seen[0] += 1
                if log is not None:
                    with open(log, "a") as f: f.write("write temp\n")
                if seen[0] == at_step:
                    if how == "killed before": os._exit(9)
                    self.f.write(text[:len(text) // 2]); self.f.flush()
                    if how == "error": raise OSError(28, "No space left on device")
                    os._exit(9)
                return self.f.write(text)
        fdopen = os.fdopen
        tempfile.mkstemp = wrap("temp", tempfile.mkstemp, lambda a, k: k["dir"])
        os.chmod = wrap("chmod", os.chmod, lambda a, k: a[0])
        os.replace = wrap("rename", os.replace, lambda a, k: a[1])
        Path.mkdir = wrap("mkdir", Path.mkdir, lambda a, k: a[0])
        os.fdopen = lambda fd, mode="r", *a, **k: Half(fdopen(fd, mode, *a, **k)) if "w" in mode else fdopen(fd, mode, *a, **k)
        _rounds.record_round(repo, spec, "plan-review", repo.parent / "t.json")
        os._exit(0)
    except OSError:
        os._exit(3)
    except BaseException as e:
        print(repr(e)); os._exit(4)


def rounds(spec):
    return {p: p.read_bytes() for p in sorted((spec / "findings" / "plan-review").glob("*.json"))}


def state(spec):
    found = rounds(spec)
    if (spec / _rounds.ROUND_LIST).exists(): found["list"] = (spec / _rounds.ROUND_LIST).read_bytes()
    return found


def count(spec, f):
    """None when it's unknown."""
    try:
        got = pc.count_plan_corrections(spec, f)
    except (pc.PlanNotRecorded, FindingsRefused):
        return None
    return None if got.missing else got.count


def losses(spec, before):
    yield "nothing lost", lambda: None
    for p in rounds(spec):
        yield f"{p.name} deleted", p.unlink
        yield f"{p.name} cut short", lambda p=p: p.write_bytes(p.read_bytes()[:len(p.read_bytes()) // 2])
        yield f"{p.name} edited", lambda p=p: p.write_text(p.read_text().replace('"applied"', '"rejected"', 1) + " ")
        if p in before and before[p] != p.read_bytes():
            yield f"{p.name} older copy", lambda p=p: p.write_bytes(before[p])


@pytest.mark.parametrize("name", NAMES)
def test_stop(name, repo, spec, tmp_path, monkeypatch, capsys):
    if "rewrites" in name: withheld_off(tmp_path, repo)
    monkeypatch.setattr(_rounds._review, "utc_now", lambda: f"{at(clock[0]):%Y-%m-%dT%H:%M:%SZ}")
    table = scenario(name, repo, spec)
    minute = clock[0]
    kept = tmp_path / "kept"
    shutil.copytree(spec, kept)
    before = state(spec)
    def fresh(src):
        shutil.rmtree(spec); shutil.copytree(src, spec); clock[0] = minute
    log = tmp_path / "log"
    assert stopped(repo, spec, table, 0, "", str(log)) == 0
    steps = log.read_text().splitlines()
    # The fixes made by each point, counted by hand from the tables above.
    made = {"the first round": 1, "the latest round again": 2, "a new round": 2, "an old round with no list, again": 2,
            "a new round, after old rounds with no list": 2, "a new round that rewrites two earlier ones": 3}[name]
    seen, bad = Counter(), []
    def judge(where, truth, cli):
        got = {f: count(spec, f) for f in (A, B, C)}
        known = {f: c for f, c in got.items() if c is not None}
        seen["count unknown" if not known else "count known"] += 1
        if any(c < truth for c in known.values()):
            seen["KNOWN AND TOO LOW"] += 1; bad.append((where, got, truth))
        if cli:
            code, out = command(repo, monkeypatch, "--plan", C)
            ok = (code == 1 and "✗" in out and "✓" not in out and "earlier correction" not in out) if C not in known else code == 0
            seen["command as expected" if ok else "COMMAND WRONG"] += 1
            if not ok: bad.append((where, code, out))
    for n, step in [(0, "finished")] + list(enumerate(steps, 1)):
        for how in ["finished"] if not n else ["killed before", "killed after", "error"]:
            fresh(kept)
            code = stopped(repo, spec, table, n, how)
            assert code == {"finished": 0, "error": 3}.get(how, 9), (step, how, code)
            where = f"{how} {n}:{step}"
            after = tmp_path / "after"
            shutil.rmtree(after, ignore_errors=True); shutil.copytree(spec, after)
            if n and state(spec) == before:
                seen["stops before anything was written"] += 1
                continue
            seen["stops after something was written" if n else "finished saves"] += 1
            listed = _rounds._read_list(spec)
            missing = [p.name for p in rounds(spec) if listed is None or int(p.stem) not in listed]
            if missing: seen["UNREGISTERED ROUND"] += 1; bad.append((where, "unregistered", missing))
            if _rounds.CHANGED in _rounds.damaged_rounds(spec).values():
                seen["OWN WRITE READS AS CHANGED"] += 1; bad.append((where, "changed"))
            for then in ("nothing", "same table again", "empty table", "next review", "again, then next review"):
                fresh(after)
                try:
                    if then in ("same table again", "again, then next review"): save(repo, spec, table)
                    if then == "empty table": save(repo, spec, [])
                    if "next review" in then:
                        look(spec, minute + 10, {A: "open", B: "open", C: "open"}); save(repo, spec, [])
                except FindingsRefused as e:
                    seen["LATER SAVE REFUSED"] += 1; bad.append((where, then, str(e))); continue
                here = tmp_path / "here"
                shutil.rmtree(here, ignore_errors=True); shutil.copytree(spec, here)
                was, then_at = state(spec), clock[0]
                for lost in [l for l, _ in losses(spec, before)]:
                    shutil.rmtree(spec); shutil.copytree(here, spec); clock[0] = then_at
                    dict(losses(spec, before))[lost]()
                    judge((where, then, lost), made, True)
                    if lost != "nothing lost":
                        # What the command asks for when the report has no round,
                        # with every decision forgotten.
                        try:
                            save(repo, spec, [])
                        except FindingsRefused:
                            seen["later save refused while a round is damaged"] += 1
                        else:
                            judge((where, then, lost, "then recorded again, empty"), made, True)
                    if lost != "nothing lost":
                        # A review after the loss must not bring the count back.
                        try:
                            look(spec, minute + 20, {A: "open", B: "open", C: "open"}); save(repo, spec, [])
                        except FindingsRefused:
                            seen["later save refused while a round is damaged"] += 1
                        else:
                            judge((where, then, lost, "then another review"), made, False)
    with capsys.disabled():
        print("\n##", name, "|", len(steps), "steps:", ", ".join(steps))
        print("  ", dict(seen))
        for b in bad[:4]: print("   e.g.", b)
        print("   problems:", len(bad))

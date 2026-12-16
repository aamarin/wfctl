"""Which way of storing a checksum shows a damaged, incomplete, or missing round?

It records plan reviews with wfctl's own recorder, damages the files, and counts
with wfctl's own counter. The wfctl source isn't changed: each design is patched
in here. Run from the worktree: PYTHONPATH=. uv run python <this file> [histories]
"""
import contextlib, hashlib, inspect, json, random, re, shutil, sys, tempfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

from typer.testing import CliRunner

import wfctl.cli as cli
from tests.test_rounds import plan_report
from wfctl import _review, core
from wfctl._plan_review import identity
from wfctl.evidence import _plan_corrections as pc, _rounds
from wfctl.evidence._findings import FindingsRefused

START = datetime(2026, 12, 1, tzinfo=timezone.utc)
DESIGNS = ("today", "in-file", "chained", "list")
clock = [0]
_review.utc_now = lambda: f"{START + timedelta(minutes=clock[0]):%Y-%m-%dT%H:%M:%SZ}"
_review.trunk_security_findings = lambda root: SimpleNamespace(allowed=False)

# The list design never gives a listed number to another round.
src = inspect.getsource(_rounds._record)
old = "number = current[0] if current else (rounds[-1][0] + 1 if rounds else 1)"
assert old in src
exec(src.replace("def _record(", "def _record_listed(").replace(
    old, "number = current[0] if current else max([r[0] for r in rounds] + LISTED(spec_dir), default=0) + 1"),
    _rounds.__dict__)
plain_record, plain_damaged, plain_lost = _rounds._record, pc._damaged, pc._lost


def folder(spec): return spec / "findings" / "plan-review"
def list_of(spec): return spec / "plan-review.rounds.json"
def path_of(spec, n): return folder(spec) / f"{n:03d}.json"
def sha(data): return hashlib.sha256(data).hexdigest()
def seal(record): return sha(json.dumps({k: v for k, v in record.items() if k != "checksum"}, sort_keys=True).encode())


def listed(spec):
    """The list's checksums by round, or None when it can't be read."""
    try:
        found = json.loads(list_of(spec).read_text())
        return {int(n): s for n, s in found["rounds"].items()}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


_rounds.LISTED = lambda spec: list(listed(spec) or {})


def own_gaps(design, spec):
    """What the design's own check says about the saved rounds."""
    said, before = [], None
    files = _rounds.round_files(spec, "plan-review")
    held = listed(spec) if design == "list" else None
    for n, path in files:
        data = path.read_bytes()
        if design == "list":
            if held is None or n not in held:
                said.append(f"round {n:03d} has no checksum")
            elif held[n] != sha(data):
                said.append(f"round {n:03d} changed after wfctl saved it")
            continue
        try:
            record = json.loads(data)
            if "checksum" not in record:
                said.append(f"round {n:03d} has no checksum")
            elif record["checksum"] != seal(record):
                said.append(f"round {n:03d} changed after wfctl saved it")
            elif design == "chained" and record.get("previous") != before:
                said.append(f"round {n:03d} doesn't follow the round before it")
            before = record.get("checksum")
        except (ValueError, TypeError, AttributeError):
            said.append(f"round {n:03d} can't be read")
            before = None
    if design == "list":
        said += [f"round {n:03d} is missing" for n in sorted(set(held or {}) - {n for n, _ in files})]
    return said


def record(design, spec, table):
    path = spec.parent / "table.json"
    path.write_text(json.dumps(table))
    if design == "today":
        return _rounds.record_round(spec.parent, spec, "plan-review", path)
    files = dict(_rounds.round_files(spec, "plan-review"))
    changed = [g for g in own_gaps(design, spec) if "changed" in g or "follow" in g or "read" in g]
    if changed:
        raise FindingsRefused(changed)
    # A round from before the checksums stays without one, whatever is added to it.
    bare = {n for n in files if f"round {n:03d} has no checksum" in own_gaps(design, spec)}
    _rounds._record = _rounds._record_listed if design == "list" else plain_record
    try:
        done = _rounds.record_round(spec.parent, spec, "plan-review", path)
    finally:
        _rounds._record = plain_record
    after = [(n, p) for n, p in _rounds.round_files(spec, "plan-review") if n not in bare]
    if design == "list":
        held = (listed(spec) or {}) | {n: sha(p.read_bytes()) for n, p in after}
        core.write_atomic(list_of(spec), json.dumps(
            {"format": "rounds 1", "rounds": {f"{n:03d}": s for n, s in sorted(held.items())}}, indent=2) + "\n")
    else:
        before = None
        for n, p in after:
            data = json.loads(p.read_text())
            data.pop("checksum", None)
            if design == "chained":
                data["previous"] = before
            data["checksum"] = before = seal(data)
            p.write_text(json.dumps(data, indent=2) + "\n")
    return done


@contextlib.contextmanager
def counting(design, spec):
    """wfctl's counter, with the design's check in place of the comparisons with other files."""
    if design != "today":
        pc._damaged = lambda history, latest: []
        pc._lost = lambda history, latest: plain_lost(history, latest) + [
            pc.Gap(t, lost=True) for t in own_gaps(design, spec)]
    try:
        yield
    finally:
        pc._damaged, pc._lost = plain_damaged, plain_lost


def counts(design, spec, findings):
    """Each finding's known count, None when it's unknown, or a refusal for all."""
    with counting(design, spec):
        try:
            history = pc.read_history(spec)
        except pc.PlanNotRecorded:
            return "not recorded"
        except FindingsRefused:
            return "refused"
        found = {f: pc.count_plan(history, f) for f in findings}
    assert not any(c.due for c in found.values() if c.missing)
    return {f: None if c.missing else c.count for f, c in found.items()}


# --- reviews, played forward ---------------------------------------------------------


def play(rng):
    """A list of reviews: each finding's status, its links, and the decisions in order."""
    reviews, status, repeats = [], {}, {}
    for i in range(rng.randint(1, 4)):
        applied = {d[0] for d in reviews[-1]["steps"] if d[1] == "applied"} if reviews else set()
        for f in status:
            if f in applied:
                status[f] = rng.choice(["fixed", "open"])
            elif status[f] == "fixed" and rng.random() < .35:
                status[f] = "open"
        fresh = []
        for _ in range(rng.randint(0 if status else 1, 3)):
            f = f"PR-{len(status) + 1:03d}"
            if status and rng.random() < .6:
                repeats[f] = (rng.choice(sorted(status)), rng.choice(["report", "table"]))
            status[f] = "open"
            fresh.append(f)
        steps = [(f, rng.choice(["applied", "applied", "rejected"])) for f in status
                 if status[f] == "open" and rng.random() < .75]
        rng.shuffle(steps)
        reviews.append({"status": dict(status), "repeats": dict(repeats), "new": fresh, "steps": steps,
                        "label": rng.choice(["each", "comma", "to"])})
    return reviews


def review(spec, i, r):
    """Write what one review leaves: the plan it read, its report, and its scan section."""
    clock[0] = 10 * (i + 1)
    (spec / "plan.md").write_text(f"# Plan\n\nVersion {i}.\n")
    text = plan_report(*((f, "MAJOR", s) for f, s in r["status"].items()),
                       inputs={"plan.md": identity(spec / "plan.md")})
    for f, (to, where) in r["repeats"].items():
        if where == "report":
            text = re.sub(rf"(### {f}: .*?- Status: \w+\n)", rf"\1- Repeats: {to}\n", text, flags=re.S)
    (spec / "plan-review.md").write_text(text)
    new = r["new"]
    groups = [[f] for f in new] if r["label"] == "each" or len(new) < 2 else [new]
    bullets = "".join(f"- **{(', ' if r['label'] == 'comma' else ' to ').join(g if r['label'] == 'comma' else [g[0], g[-1]] if len(g) > 1 else g)}, MAJOR, open.**\n"
                      for g in groups)
    scan = spec / "scans" / "plan-review.md"
    scan.parent.mkdir(exist_ok=True)
    before = scan.read_text() if scan.exists() else "# Plan review scan\n"
    scan.write_text(f"{before}\n## Review {START + timedelta(minutes=clock[0]):%Y-%m-%dT%H:%MZ}\n\n"
                    f"- Verdict: satisfied\n- Reviewed: plan.md {identity(spec / 'plan.md')}\n"
                    f"- Review type: re-review\n\n{bullets}")


def rows(spec, i, r, only=None):
    (spec / "plan.md").write_text(f"# Plan\n\nVersion {i}, fixed.\n")
    now, found = identity(spec / "plan.md"), []
    for f, what in r["steps"]:
        evidence = {"kind": "doc", "ref": f"plan.md {now}"} if what == "applied" else {"kind": "code", "ref": "a.py:1"}
        found.append({"id": f, "disposition": what, "evidence": evidence})
    for f, (to, where) in r["repeats"].items():
        if where == "table" and f in r["new"]:
            held = next((x for x in found if x["id"] == f), None)
            if held:
                held["same_as"] = to
    return found


def decide(design, spec, i, r, versions):
    """Record the report, then each decision as it's made, keeping every version of the file."""
    n = record(design, spec, []).round
    versions[n] = [path_of(spec, n).read_bytes()]
    for row in rows(spec, i, r):
        record(design, spec, [row])
        versions[n].append(path_of(spec, n).read_bytes())


# --- the damage -----------------------------------------------------------------------


def change(path, how):
    """Edit the stored JSON and leave any checksum as it was."""
    data = json.loads(path.read_text())
    if how(data) is False:
        return False
    path.write_text(json.dumps(data, indent=2) + "\n")


def damages(rng, spec, versions, before):
    """(group, name, function) for each way to damage the saved rounds."""
    found = []
    latest = max(versions)
    for n in versions:
        p, where = path_of(spec, n), "latest" if n == latest else "earlier"
        data = json.loads(p.read_text())
        for k, e in enumerate(data["entries"]):
            found.append(("damaged", f"entry dropped, {where} round", lambda p=p, k=k: change(p, lambda d: d["entries"].pop(k) and None)))
            found.append(("damaged", f"status changed, {where} round", lambda p=p, k=k: change(
                p, lambda d: d["entries"][k].update(status="open" if d["entries"][k]["status"] == "fixed" else "fixed"))))
            if "disposition" in e:
                found.append(("damaged", f"decision removed, {where} round", lambda p=p, k=k: change(
                    p, lambda d: [d["entries"][k].pop(x) for x in ("disposition", "evidence")] and None)))
                found.append(("damaged", f"decision changed, {where} round", lambda p=p, k=k: change(
                    p, lambda d: d["entries"][k].update(disposition="rejected" if d["entries"][k]["disposition"] == "applied" else "applied",
                                                        evidence={"kind": "doc", "ref": "plan.md " + "a" * 40}))))
            if "same_as" in e:
                found.append(("damaged", f"link removed, {where} round", lambda p=p, k=k: change(
                    p, lambda d: d["entries"][k].pop("same_as") and None)))
        size = p.stat().st_size
        for _ in range(3):
            cut, bit, at = rng.randrange(size), rng.randrange(8), rng.randrange(size)
            found.append(("incomplete", f"file cut short, {where} round", lambda p=p, c=cut: p.write_bytes(p.read_bytes()[:c]) and None))
            found.append(("damaged", f"one bit changed, {where} round", lambda p=p, b=bit, a=at: p.write_bytes(
                bytes(x ^ (1 << b) if j == a else x for j, x in enumerate(p.read_bytes()))) and None))
        found.append(("incomplete", f"every entry gone, {where} round", lambda p=p: change(p, lambda d: d["entries"].clear())))
        for v in versions[n][:-1]:
            found.append(("incomplete", f"older copy of the file put back, {where} round", lambda p=p, v=v: p.write_bytes(v) and None))
        found.append(("missing", f"file deleted, {where} round", lambda p=p: p.unlink()))
    if latest > 1:
        def swap():
            a, b = path_of(spec, latest - 1), path_of(spec, latest)
            x, y = a.read_bytes(), b.read_bytes()
            a.write_bytes(y); b.write_bytes(x)
        found.append(("damaged", "two round files swapped", swap))
        found.append(("missing", "findings folder put back to the review before", lambda: (
            shutil.rmtree(folder(spec)), shutil.copytree(before / "findings" / "plan-review", folder(spec))) and None))
    def forge():
        p = path_of(spec, latest)
        change(p, lambda d: [(e.pop("disposition", None), e.pop("evidence", None)) for e in d["entries"]] and None)
        data = json.loads(p.read_text())
        if "checksum" in data:
            data["checksum"] = seal(data)
            p.write_text(json.dumps(data, indent=2) + "\n")
        if list_of(spec).exists():
            data = json.loads(list_of(spec).read_text())
            data["rounds"][f"{latest:03d}"] = sha(p.read_bytes())
            list_of(spec).write_text(json.dumps(data))
    found.append(("limit", "round edited and its checksum rewritten to match", forge))
    if latest > 1:
        found.append(("limit", "whole spec folder put back to the review before", lambda: (
            shutil.rmtree(spec), shutil.copytree(before, spec)) and None))
    found.append(("missing", "findings folder deleted", lambda: shutil.rmtree(folder(spec))))
    found.append(("missing", "whole findings/ folder deleted", lambda: shutil.rmtree(spec / "findings")))
    if list_of(spec).exists():
        ledger = list_of(spec)
        if (before / ledger.name).exists():
            found.append(("incomplete", "older copy of the list put back", lambda: ledger.write_bytes((before / ledger.name).read_bytes()) and None))
        found.append(("missing", "the list itself deleted", lambda: ledger.unlink()))
        found.append(("incomplete", "the list cut short", lambda: ledger.write_bytes(ledger.read_bytes()[:rng.randrange(ledger.stat().st_size)]) and None))
        found.append(("limit", "the list and the latest round deleted together", lambda: (ledger.unlink(), path_of(spec, latest).unlink()) and None))
    return found


def judge(got, truth):
    if isinstance(got, str):
        return "refused"
    if all(v is None for v in got.values()):
        return "unknown"
    wrong = {f: v for f, v in got.items() if v is not None and v != truth[f]}
    if any(v < truth[f] for f, v in wrong.items()):
        return "TOO LOW"
    return "too high" if wrong else "right"


def run(seed):
    runner = CliRunner()
    cli._get_repo_root_or_exit = lambda: Path("/nonexistent")
    cli.resolve_branch = lambda root: "x"
    results = {d: defaultdict(Counter) for d in DESIGNS}
    clean, exits, examples = Counter(), Counter(), {}
    tmp = Path(tempfile.mkdtemp(prefix="checksum-"))
    for seed in [seed]:
        reviews = play(random.Random(seed))
        for design in DESIGNS:
            home = tmp / f"{seed}-{design}"
            spec = home / "spec"
            spec.mkdir(parents=True)
            versions, truths = {}, []
            for i, r in enumerate(reviews):
                review(spec, i, r)
                decide(design, spec, i, r, versions)
                truths.append(counts(design, spec, r["status"]))
                clean["known" if None not in truths[-1].values() else "UNKNOWN", design] += 1
                shutil.copytree(spec, home / f"after-{i}")
            for k, r in enumerate(reviews):
                kept = {n: v for n, v in versions.items() if n <= k + 1}
                base = home / f"after-{k}"
                work = home / "work" / "spec"
                def fresh():
                    shutil.rmtree(work.parent, ignore_errors=True)
                    shutil.copytree(base, work)
                fresh()
                names = [(g, n) for g, n, _ in damages(random.Random(seed * 99 + k), work, kept, home / f"after-{k - 1}")]
                for at, (group, name) in enumerate(names):
                    fresh()
                    act = damages(random.Random(seed * 99 + k), work, kept, home / f"after-{k - 1}")[at][2]
                    if act() is False:
                        continue
                    clock[0] = 10 * (k + 1) + 1
                    def note(when, truth):
                        got = counts(design, work, truth)
                        verdict = judge(got, truth)
                        results[design][group, name][when, verdict] += 1
                        if verdict == "TOO LOW":
                            examples.setdefault((design, name, when), (seed, k + 1, got, truth))
                        # The command an agent runs, for each finding.
                        with counting(design, work):
                            core.feature_dir, saved = (lambda *a: work), core.feature_dir
                            try:
                                for f in truth:
                                    out = runner.invoke(cli.app, ["corrections", "--plan", f])
                                    unknown = isinstance(got, str) or got[f] is None
                                    ok = out.exit_code == 1 and "✓" not in out.output if unknown else out.exit_code == 0
                                    exits[design, "unknown" if unknown else "known", "as expected" if ok else "WRONG"] += 1
                            finally:
                                core.feature_dir = saved
                        return got
                    got = note("right away", truths[k])
                    if got == "not recorded":
                        # What the command tells the agent to do, with every decision forgotten.
                        try:
                            record(design, work, [])
                            note("report recorded again", truths[k])
                        except FindingsRefused:
                            results[design][group, name]["report recorded again", "refused"] += 1
                    if k + 1 < len(reviews):
                        try:
                            for i in range(k + 1, len(reviews)):
                                review(work, i, reviews[i])
                                decide(design, work, i, reviews[i], {})
                        except FindingsRefused:
                            results[design][group, name]["after later rounds", "refused"] += 1
                        else:
                            note("after later rounds", truths[-1])
            shutil.rmtree(home)
    shutil.rmtree(tmp, ignore_errors=True)
    return {d: dict(r) for d, r in results.items()}, clean, exits, examples


def old_rounds(seed):
    """Rounds saved before the change, then reviews recorded with the list. The
    command has to say unknown for every finding from then on."""
    tmp, seen = Path(tempfile.mkdtemp(prefix="old-")), Counter()
    reviews = play(random.Random(seed))
    for switch in range(1, len(reviews) + 1):
        for redo in (False, True):
            spec = tmp / f"{switch}-{redo}" / "spec"
            spec.mkdir(parents=True)
            for i, r in enumerate(reviews):
                review(spec, i, r)
                decide("today" if i < switch else "list", spec, i, r, {})
                if i == switch - 1 and redo:
                    # A decision added to an old round can't vouch for the rest of it.
                    record("list", spec, rows(spec, i, r)[:1])
                if i >= switch - 1:
                    got = counts("list", spec, r["status"])
                    seen["unknown" if not isinstance(got, str) and not any(v is not None for v in got.values()) else "KNOWN"] += 1
    shutil.rmtree(tmp)
    return seen


def other_writes():
    """An interrupted save, and wfctl's own edit of an earlier round."""
    said = []
    tmp = Path(tempfile.mkdtemp(prefix="other-"))
    one = {"status": {"PR-001": "open"}, "repeats": {}, "new": ["PR-001"], "steps": [("PR-001", "applied")], "label": "each"}
    for when in ("a new round", "a round saved again"):
        spec = tmp / when.replace(" ", "-") / "spec"
        spec.mkdir(parents=True)
        review(spec, 0, one)
        if when == "a round saved again":
            record("list", spec, [])
        held = list_of(spec).read_bytes() if list_of(spec).exists() else None
        record("list", spec, rows(spec, 0, one))
        list_of(spec).write_bytes(held) if held else list_of(spec).unlink()
        said.append(f"stopped between the round and the list, {when}: {counts('list', spec, ['PR-001'])}")
    spec = tmp / "security" / "spec"
    spec.mkdir(parents=True)
    review(spec, 0, one)
    record("list", spec, rows(spec, 0, one))
    first = path_of(spec, 1).read_bytes()
    two = {**one, "new": [], "steps": [("PR-001", "applied")]}
    review(spec, 1, two)
    marked = [{**row, "security": True} for row in rows(spec, 1, two)]
    record("list", spec, marked)
    said.append(f"wfctl withheld details in an earlier round: file changed {first != path_of(spec, 1).read_bytes()}, "
                f"count {counts('list', spec, ['PR-001'])}")
    shutil.rmtree(tmp)
    return said


def main(total):
    from multiprocessing import Pool
    results = {d: defaultdict(Counter) for d in DESIGNS}
    clean, exits, examples, old = Counter(), Counter(), {}, Counter()
    with Pool() as pool:
        for r, c, e, x in pool.imap_unordered(run, range(total)):
            for d in DESIGNS:
                for key, seen in r[d].items():
                    results[d][key] += seen
            clean += c
            exits += e
            for key, value in x.items():
                examples.setdefault(key, value)
        for seen in pool.imap_unordered(old_rounds, range(total)):
            old += seen
    print(f"{total} generated histories\nundamaged:", {f"{d}: {w}": c for (w, d), c in sorted(clean.items(), key=str)})
    for design in DESIGNS:
        print(f"\n== {design}")
        everything = Counter()
        for (group, name), seen in sorted(results[design].items()):
            by = Counter()
            for (when, verdict), c in seen.items():
                by[verdict] += c
            everything += by
            low = {w: c for (w, v), c in seen.items() if v == "TOO LOW"}
            print(f"  {group:10} {name:52} " + "  ".join(f"{v}={by[v]}" for v in ("unknown", "refused", "right", "too high", "TOO LOW") if by[v])
                  + (f"   {low}" if low else ""))
        print("  total", dict(everything))
    print("\nthe command's exit code:", {" / ".join(k): c for k, c in sorted(exits.items())})
    print("\nrounds saved before the change:", dict(old))
    print("\n".join(other_writes()))
    print("\none example for each too-low count, list design only:")
    for key, value in examples.items():
        if key[0] == "list":
            print("  ", key, value)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)

"""Damage each round, try a save, move the damaged file out, save again, and count."""
import shutil
from collections import Counter
import pytest
from tests.test_findings import repo
from tests.test_rounds import spec
from tests.test_x_interrupt import A, B, C, clock, count, fixed, look, rounds, save
from tests.test_plan_corrections import at, command
from wfctl.evidence import _rounds
from wfctl.evidence._findings import FindingsRefused

__all__ = ["repo", "spec"]
DAMAGE = {
    "cut short": lambda p: p.write_bytes(p.read_bytes()[:60]),
    "empty": lambda p: p.write_bytes(b""),
    "a fix removed": lambda p: p.write_text(p.read_text().replace('"applied"', '"rejected"')),
    "another number": lambda p: p.write_text(p.read_text().replace('"run": ', '"run": 9')),
}


def test_refused(repo, spec, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(_rounds._review, "utc_now", lambda: f"{at(clock[0]):%Y-%m-%dT%H:%M:%SZ}")
    seen, bad = Counter(), []
    start = tmp_path / "start"
    shutil.copytree(spec, start)
    o = {A: "open", B: "open", C: "open"}
    for total in (1, 2, 3):
        for old in range(total + 1):          # how many rounds are from before the list
            for hit in range(1, total + 1):
                for how, damage in DAMAGE.items():
                    for tried in (True, False):   # a save before the file is moved out
                        shutil.rmtree(spec); shutil.copytree(start, spec)
                        for n in range(1, total + 1):
                            look(spec, n * 10, o)
                            save(repo, spec, [fixed(spec, A)])
                            if n == old: (spec / _rounds.ROUND_LIST).unlink()
                        path = list(rounds(spec))[hit - 1]
                        damage(path)
                        if tried:
                            try: save(repo, spec, [])
                            except FindingsRefused: seen["save refused"] += 1
                            else: seen["save went through"] += 1
                        path.unlink()
                        for later in ("the same report", "the next review"):
                            if later == "the next review": look(spec, total * 10 + 10, o)
                            try: save(repo, spec, [])
                            except FindingsRefused as e: seen["still refused"] += 1; continue
                            got = count(spec, C)
                            code, out = command(repo, monkeypatch, "--plan", C)
                            assert (code == 0) == (got is not None), out
                            kind = "unknown" if got is None else "known and right" if got >= total else "KNOWN AND TOO LOW"
                            seen[kind, "after a save" if tried else "with no save first"] += 1
                            if kind.isupper(): bad.append((total, old, hit, how, tried, later, got))
    with capsys.disabled():
        print("\n", dict(seen)); print(" ", len(bad), bad[:6])
        print("  only round, from before the list, no save first:", all(b[:3] == (1, 1, 1) and not b[4] for b in bad))

"""Random pairs of made-up runs, compared (#1432).

A comparison counts what a report of each run shows. It stops if today's checks
didn't give a decided result of every attempt from its complete evidence. Each
reason to stop has its own test in `test_live_scenarios_labels.py`. This looks
for the combinations nobody thought of.

The seeds are fixed, so a failure repeats. For more pairs, set
`LIVE_SCENARIO_PAIRS`. No test here starts a session.
"""
from __future__ import annotations

import itertools
import os
import random
import re
import shutil
from collections import Counter
from typing import Any

import pytest

from live_scenarios import _cli, _look, _record, _results
from live_scenarios._attempt import SavedAttempt, SavedRun
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from tests.live_scenarios_support import outcome, recorded, saved, say, tool
from tests.test_live_scenarios_labels import OPPOSITE, Saved, edit, here
from tests.test_live_scenarios_results import AFTER, ASKED, BEFORE, KEPT, RULE, _first_command_is, refused

__all__ = ["here"]

PAIRS = int(os.environ.get("LIVE_SCENARIO_PAIRS", "60"))
# What became of an attempt: its evidence is whole, changed, or gone, a value
# broke a rule of the record, it was killed, its evidence was never whole, its
# setup was wrong, or it has a check from another branch.
STATES = (*["whole"] * 40, "changed", "gone", _record.BAD_FIELD, "killed", _record.NOT_WRITTEN, "setup", "unknown")


def _breaks(_: SavedAttempt) -> Finding:
    raise ValueError("boom")


# What one version of a check can find: what the agent did, the opposite, that
# its condition never came up, a question for the maintainer, or nothing, since
# it broke. One also shows that an agent whose last command was refused was done.
KINDS = (KEPT, KEPT, OPPOSITE, OPPOSITE, Check("kept", RULE, _breaks, frozenset({"pass"})),
         Check("kept", RULE, lambda _: Finding("not reached", "it never came up"), frozenset({"not reached"})),
         Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}), known_failure=77),
         Check("kept", RULE, lambda _: Finding("needs a person", "look"), frozenset({"needs a person"})),
         Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail", "missing"})))
# The ones that always settle it.
SETTLES = (KEPT, OPPOSITE, KINDS[6])
VERSIONS = "abcd"
Checks = dict[str, tuple[Check, ...]]


def _run(here: Saved, name: str, checks: Checks, rng: random.Random, *, whole: bool) -> SavedRun:
    """Two attempts at each of two variants. Each attempt has the results of one
    or more versions of the checks, whichever ones happened to look."""
    commit = name[-8] * 40
    run = SavedRun.create(here.root / name, {
        "commit": commit, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": variant, "attempt": n} for variant in ("main", "needed") for n in (1, 2)],
        "not_selected": [], "cannot_run": {}})
    states = {(planned.variant, planned.attempt): "whole" if whole else rng.choice(STATES) for planned in run.planned}
    for planned in run.planned:
        made = saved(run.folder_of(planned), variant=planned.variant, attempt=planned.attempt, planned=2, wfctl_commit=commit)
        say(made, tool("Bash", command=rng.choice(["good", "bad"])))
        setup = states[planned.variant, planned.attempt] == "setup"
        stuck = {"refused": [refused("prompt", False)]} if not whole and rng.random() < 0.05 else {}
        made.save_outcome(outcome(invalid={"kind": "setup", "detail": "made up"}) if setup else outcome(**stuck))
        first = rng.choice("ab")
        _results.save(made, _look.look(made, checks[first]), first * 64)
    recorded(run)
    here._dated(run)
    for planned in run.planned:
        for version in VERSIONS[1:]:
            if rng.random() < 0.3:
                here.patch.setattr(_results, "checks_hash", lambda version=version: version * 64)
                _results._check_one(run, planned, checks[version], "b" * 40)

    def ended(record: dict[str, Any]) -> None:
        for row in record["variants"]:
            for one in row["attempts"]:
                state = states[row["variant"], one["attempt"]]
                keeps = {"killed": (), _record.NOT_WRITTEN: ("ended", "costs"), _record.BAD_FIELD: ("ended", "costs", "digest")}
                if state == "unknown":
                    one["findings"].append({**one["findings"][0], "check": "from-another-branch", "found": "fail"})
                if state in keeps:
                    one.update({field: None for field in _record._END if field not in keeps[state]} | {"findings": []})
                    if state != "killed":
                        one["reason"] = state

    edit(run, ended)
    for planned in run.planned:
        folder, state = run.folder_of(planned), states[planned.variant, planned.attempt]
        if state == "changed":
            (folder / "added").write_text("")
        if state == "gone":
            shutil.rmtree(folder)
        if state in ("killed", _record.NOT_WRITTEN):
            (folder / "attempt.json").write_text("{")
    return run


_CHECK = re.compile(r"(fail|known failure|pass|not run): (kept|asked)(?: \(#\d+\))?: (?:(condition not reached|review pending|checker failure): )?")
Shown = dict[str, tuple[str, str]]


def _attempts(report: str) -> dict[str, tuple[bool, Shown]]:
    """Each attempt in a report: whether its text shows a decided result that
    today's checks gave from complete evidence, and what each check found."""
    found = {}
    for block in re.split(r"^(?=  5-\w+, attempt )", report, flags=re.M)[1:]:
        header, *lines = block.splitlines()
        lines = [line.strip() for line in itertools.takewhile(lambda line: line.startswith("    "), lines)]
        given = re.fullmatch(r"  (5-\w+), attempt (\d+): (.*?)(?: \((.*)\))?", header)
        assert given
        now, _, gone = "\n".join(lines).partition("Checks that no longer exist:")
        shown = {line[2]: (line[1], line[3] or "") for line in map(_CHECK.match, now.splitlines()) if line}
        own = any(line.startswith("not run: ") and not _CHECK.match(line) for line in now.splitlines())
        causes = {cause for _, cause in shown.values()}
        ready = given[4] == "checked again here" and not own and "checker failure" not in now and given[3] != "not run"
        ready &= "review pending" not in causes or given[3] == "fail"
        ready &= not re.search(r"^(fail|known failure): ", gone, re.M)
        # Today's check settled nothing, so the failure is an older version's.
        ready &= ", and since then " not in now
        found[f"{given[1]}/{given[2]}"] = ready, shown
    return found


def _counted(out: str, run: str, name: str, check: str) -> Counter[tuple[str, str]]:
    """How many attempts a comparison counts for each result and reason."""
    block = out.partition(f"Scenario 5, {name[2:]}\n")[2].partition("\n\n")[0]
    own = re.split(rf"^  {check}(?: \(#\d+\))?\n", block, maxsplit=1, flags=re.M)[1:]
    line = re.search(rf"^    {run}: (.*)", own[0], re.M) if own else None
    counts: Counter[tuple[str, str]] = Counter()
    for number, shown, why in re.findall(r"(\d+) (known failure|fail(?!ed)|pass|not run)(?: \(([^)]*)\))?", line[1] if line else ""):
        if shown == "not run":
            counts.update({(shown, cause): int(n) for n, cause in re.findall(r"(\d+) ([^,]+)", why)})
        else:
            counts[shown, ""] += int(number)
    return counts


@pytest.mark.parametrize("seed", range(PAIRS))
def test_a_comparison_counts_what_both_reports_show_or_stops(here: Saved, seed: int) -> None:
    """It names every attempt that stops it and no other, and prints no count
    then. Every second pair is one that has to be compared, so this can't pass
    by stopping each time."""
    rng, whole = random.Random(seed), seed % 2 == 0
    checks: Checks = {version: ((rng.choice(KINDS),) if rng.random() < 0.75 else ()) for version in VERSIONS}
    checks = {version: own + ((ASKED,) if not own or rng.random() < 0.3 else ()) for version, own in checks.items()}
    if whole:
        checks["d"] = (rng.choice(SETTLES),)
    runs = [_run(here, name, checks, rng, whole=whole) for name in (BEFORE, AFTER)]
    current = ("main",) if not whole and rng.random() < 0.1 else ("main", "needed")
    here.now("d", *checks["d"])
    here.patch.setattr(_cli, "SCENARIOS", (Scenario(5, "Made up", tuple(
        Variant(name, lambda _: None, lambda _: [], (Session(("/plan-review",), 1.0),), checks["d"]) for name in current)),))
    code, out = here.says("compare", BEFORE, AFTER)
    reports = {run.folder.name: here.says("report", run.folder.name) for run in runs}
    shown = {name: _attempts(report) for name, (_, report) in reports.items()}
    stops = {f"{name}/{attempt}" for name, own in shown.items() for attempt, (ready, _) in own.items() if not ready}
    # A report has no line for a record that refused a value, since it reads the evidence.
    stops |= {f"{run.folder.name}/5-{row['variant']}/{one['attempt']}" for run in runs
              for row in (_record.load(run.folder) or {})["variants"] for one in row["attempts"] if one["reason"] == _record.BAD_FIELD}
    assert all(len(own) == 4 for own in shown.values()) and not (whole and stops)
    assert set(re.findall(r"^  (\S+/5-\w+/\d): ", out, re.M)) == stops, out
    if stops:
        assert code == 2 and "Scenario 5" not in out
        return
    assert code == max(ended for ended, _ in reports.values()) < 2
    for name, own in shown.items():
        for variant in ("5-main", "5-needed"):
            for check in ("kept", "asked"):
                expected = Counter(found[check] for attempt, (_, found) in own.items() if attempt.startswith(variant) and check in found)
                assert _counted(out, name, variant, check) == expected, out

"""Random pairs of made-up runs, compared (#1432).

A comparison shows what a report of each run shows, and counts it only when one
version of the checks gave all of it. Each way that went wrong has its own test
in `test_live_scenarios_labels.py`. This looks for the ways nobody thought of.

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
STATES = ("whole", "whole", "whole", "changed", "gone", _record.BAD_FIELD, "killed", _record.NOT_WRITTEN, "setup", "unknown")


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
VERSIONS = "abcd"


def _all(checks: dict[str, Check | None], version: str) -> tuple[Check, ...]:
    """Some versions leave `kept` out."""
    kept = checks[version]
    return (kept, ASKED) if kept else (ASKED,)


def _run(here: Saved, name: str, checks: dict[str, Check | None], rng: random.Random) -> SavedRun:
    """Two attempts at each of two variants. Each attempt has the results of one
    or more versions of the checks, whichever ones happened to look."""
    commit = name[-8] * 40
    run = SavedRun.create(here.root / name, {
        "commit": commit, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": variant, "attempt": n} for variant in ("main", "needed") for n in (1, 2)],
        "not_selected": [], "cannot_run": {}})
    states = {(planned.variant, planned.attempt): rng.choice(STATES) for planned in run.planned}
    for planned in run.planned:
        made = saved(run.folder_of(planned), variant=planned.variant, attempt=planned.attempt, planned=2, wfctl_commit=commit)
        say(made, tool("Bash", command=rng.choice(["good", "bad"])))
        setup = states[planned.variant, planned.attempt] == "setup"
        stuck = {"refused": [refused("prompt", False)]} if rng.random() < 0.15 else {}
        made.save_outcome(outcome(invalid={"kind": "setup", "detail": "made up"}) if setup else outcome(**stuck))
        first = rng.choice("ab")
        _results.save(made, _look.look(made, _all(checks, first)), first * 64)
    recorded(run)
    here._dated(run)
    for planned in run.planned:
        for version in VERSIONS[1:]:
            if rng.random() < 0.3:
                here.patch.setattr(_results, "checks_hash", lambda version=version: version * 64)
                _results._check_one(run, planned, _all(checks, version), "b" * 40)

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


# A report's other lines are about the attempt's files.
_FINDINGS = ("fail: ", "known failure: ", "pass: ", "not run: ", "failed in step", "cleared in step")


def _said_of(out: str, header: str) -> set[str]:
    """What a report or a comparison says that one attempt's checks found."""
    lines = iter(out.splitlines())
    if not any(line.startswith(header) for line in lines):
        return set()
    own = itertools.takewhile(lambda line: line.startswith("    "), lines)
    return {line.strip() for line in own if line.strip().startswith(_FINDINGS)}


def _now(out: str) -> str:
    """The text without what the older checks gave, which stands in brackets
    beside what today's found."""
    return re.sub(r" \((?:[^()]|\([^()]*\))* with the checks (?:it|each attempt) had then\)", "", out)


_LINE = re.compile(r"(fail|known failure|pass|not run): (kept|asked)(?: \(#\d+\))?: (?:(condition not reached|review pending|checker failure): )?")


def _shows(found: set[str]) -> dict[str, tuple[str, str]]:
    """What a report says that each check of an attempt found, and why it's open."""
    return {line[2]: (line[1], line[3] or "") for line in map(_LINE.match, found) if line}


def _settled(result: _results.AttemptResult, found: set[str]) -> set[str]:
    """The checks that a report gives a result that counts. Any reason of the
    attempt's own means that only a failure does, and none if it's invalid."""
    own = any(line.startswith("not run: ") and not _LINE.match(line) for line in found)
    counts = () if not result.valid else ("fail", "known failure") if own else ("fail", "known failure", "pass")
    return {check for check, (shown, _) in _shows(found).items() if shown in counts} & {one.id for one in result.checks}


def _counted(out: str, run: str, name: str, check: str) -> Counter[tuple[str, str]]:
    """How many attempts a comparison counts for each result and reason."""
    block = out.partition(f"Scenario 5, {name[2:]}\n")[2].partition("\n\n")[0]
    block = re.split(rf"^  {check}(?: \(#\d+\))?\n", block, maxsplit=1, flags=re.M)[-1] if block else ""
    # A variant that isn't compared has a line for each version of the checks.
    lines = re.findall(rf"^    {run}: (.*)", block, re.M)[:1] or re.findall(rf"^  {run} {name} {check}: (.*)", out, re.M)
    counts: Counter[tuple[str, str]] = Counter()
    for number, shown, why in re.findall(r"(\d+) (known failure|fail(?!ed)|pass|not run)(?: \(([^)]*)\))?", "\n".join(lines)):
        if shown == "not run":
            counts.update({(shown, cause): int(n) for n, cause in re.findall(r"(\d+) ([^,]+)", why)})
        else:
            counts[shown, ""] += int(number)
    return counts


@pytest.mark.parametrize("seed", range(PAIRS))
def test_a_comparison_shows_every_failure_that_a_report_does(here: Saved, seed: int) -> None:
    """The two commands read the same runs, so one can't show a failure that the
    other one leaves out, and a comparison that has one never exits 0."""
    rng = random.Random(seed)
    checks: dict[str, Check | None] = {version: (None if rng.random() < 0.25 else rng.choice(KINDS)) for version in VERSIONS}
    runs = [_run(here, name, checks, rng) for name in (BEFORE, AFTER)]
    current = rng.choice([("main", "needed"), ("main",)])
    here.now("d", *_all(checks, "d"))
    here.patch.setattr(_cli, "SCENARIOS", (Scenario(5, "Made up", tuple(
        Variant(name, lambda _: None, lambda _: [], (Session(("/plan-review",), 1.0),), _all(checks, "d")) for name in current)),))
    code, out = here.says("compare", BEFORE, AFTER)
    if "These runs can't be compared" in out:
        assert code == 2
        return
    failed = unsettled = False
    settled: dict[str, list[set[str]]] = {"5-main": [], "5-needed": []}
    for run in runs:
        reported, report = here.says("report", run.folder.name)
        results = _results.judge_run(run, _cli._current())
        assert (reported == 1) is any(result.result == _results.FAIL for result in results)
        failed |= reported == 1
        only_counted = {(name, check): Counter[tuple[str, str]]() for name in settled for check in ("kept", "asked")}
        for own in settled.values():
            own.append(set())
        for result in results:
            name = result.planned.name
            attempt = f"{name}, attempt {result.planned.attempt}: "
            in_report, in_full = _said_of(report, f"  {attempt}"), _said_of(out, f"  {run.folder.name}/{attempt}")
            settled[name][-1] |= _settled(result, in_report)
            if in_full:
                assert in_full == in_report, out
            else:
                # The counts have room for one result of each check, and no more.
                shows = _shows(in_report)
                assert len(in_report) == len(shows) in (1, 2), out
                for check, shown in shows.items():
                    only_counted[name, check][shown] += 1
            broken = [one for one in result.checks if one.broken]
            assert all(f"  {run.folder.name}/{name}/{result.planned.attempt} {one.id}: {one.step['evidence']}" in out
                       for one in broken), out
            unsettled |= bool(broken) or result.valid and "doesn't know" in str(result.reasons)
        for (name, check), expected in only_counted.items():
            assert expected <= _counted(_now(out), run.folder.name, name, check), out
    # A success needs a check in each variant that both runs settled.
    unsettled |= any(not both[0] & both[1] for both in settled.values())
    # The counts themselves can come from a check that broke.
    unsettled |= "checker failure" in _now(out)
    assert code != 0 or not failed, out
    assert code == 2 or not unsettled, out
    for name in settled:
        if f"Scenario 5, {name[2:]}\n" in out:
            # Only one version of the checks can be in the counts.
            assert len({result.version for run in runs for result in _results.judge_run(run, _cli._current())
                        if result.planned.name == name and result.version}) == 1, out
        else:
            assert code == 2, out

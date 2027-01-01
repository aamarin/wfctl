"""Where each result in a report or a comparison comes from (#1432).

A result is checked again from the evidence, or it's only what the run's record
says. No test here starts a session.
"""
from __future__ import annotations

import dataclasses
import fcntl
import json
import re
import shutil
import tarfile
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _attempt, _cli, _look, _record, _results, _storage
from live_scenarios._attempt import Planned, SavedAttempt, SavedRun
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.scenarios import SCENARIOS
from tests.live_scenarios_support import example, keep_in, outcome, recorded, saved, say, tool
from tests.test_live_scenarios_checks import EXAMPLES
from tests.test_live_scenarios_results import (
    AFTER, ASKED, BEFORE, KEPT, RULE, _first_command_is, command, finished_run, refused, seen,
)
from tests.test_measure_sync import set_private_repo, with_remote

HERE = "checked again here"
RECORDED = "recorded 2026-12-24, checks aaaaaaaaaaaa"
CHANGED = "evidence changed, recorded 2026-12-24"
OLD = "2026-12-24T07:00:00.000000+00:00"
# What today's checks find is the opposite of what the first ones found.
OPPOSITE = Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"}))


class Saved:
    """This checkout's saved runs, and the checks the scenarios have now."""

    def __init__(self, folder: Path, patch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
        self.folder, self.patch, self.capsys = folder, patch, capsys
        self.root = keep_in(folder, patch)
        self.root.mkdir(parents=True, mode=0o700)
        self.now("a", KEPT, ASKED)

    def now(self, version: str, *checks: Check) -> None:
        self.patch.setattr(_results, "checks_hash", lambda: version * 64)
        self.patch.setattr(_cli, "SCENARIOS", (Scenario(5, "Made up", (
            Variant("main", lambda _: None, lambda _: [], (Session(("/plan-review",), 1.0),), checks),)),))

    def rename_the_variant(self) -> None:
        """Leave no current checks for the runs that are saved already."""
        self.patch.setattr(_cli, "SCENARIOS", (Scenario(5, "Made up", (
            Variant("renamed", lambda _: None, lambda _: [], (Session(("/plan-review",), 1.0),), (KEPT, ASKED)),)),))

    def run(self, name: str, *commands: str, **changes: Any) -> SavedRun:
        return self._dated(finished_run(self.root, name, *commands, **changes))

    def run_two(self, name: str, *, main: str, needed: str) -> SavedRun:
        """A run of two variants, which ran one command each. Only `main` has
        current checks, as if `needed` was renamed later."""
        given, commit = {"main": main, "needed": needed}, name[-8] * 40
        run = SavedRun.create(self.root / name, {
            "commit": commit, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
            "planned": [{"scenario": 5, "variant": variant, "attempt": 1} for variant in given],
            "not_selected": [], "cannot_run": {}})
        for planned in run.planned:
            made = saved(run.folder_of(planned), variant=planned.variant, wfctl_commit=commit)
            say(made, tool("Bash", command=given[planned.variant]))
            made.save_outcome(outcome())
            _results.save(made, _look.look(made, [KEPT, ASKED]), "a" * 64)
        return self._dated(recorded(run))

    def _dated(self, run: SavedRun) -> SavedRun:
        def looked(record: dict[str, Any]) -> None:
            for one in attempts(record):
                for found in one["findings"]:
                    found["looked_at"] = OLD

        edit(run, looked)
        return run

    def says(self, *args: str) -> tuple[int, str]:
        self.capsys.readouterr()
        code = command(*args)
        said = self.capsys.readouterr()
        return code, said.out + said.err


@pytest.fixture
def here(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Saved:
    return Saved(tmp_path, monkeypatch, capsys)


def attempts(record: dict[str, Any]) -> list[dict[str, Any]]:
    return [one for row in record["variants"] for one in row["attempts"]]


def edit(run: SavedRun, change: Callable[[dict[str, Any]], object]) -> None:
    """Change a run's record to another one that wfctl could have written."""
    record = _record.load(run.folder)
    assert record is not None
    change(record)
    _record.save(run.folder, record)


def delete_evidence(run: SavedRun) -> None:
    shutil.rmtree(run.folder / "5-main")


def files(*runs: SavedRun) -> dict[Path, bytes]:
    return {path: path.read_bytes() for run in runs for path in run.folder.rglob("*") if path.is_file()}


# The record gives the result that the evidence does


def _shows(result: _results.AttemptResult) -> tuple[Any, ...]:
    return (result.result, result.finished, result.complete, result.valid, result.cost, len(result.reasons), [
        (one.id, one.result, one.pending, one.broken, one.answers, one.known_failure, [failure.step for failure in one.failures])
        for one in result.observed])


def from_record(attempt: SavedAttempt, planned: Planned) -> _results.AttemptResult:
    """The result of an attempt when only its record is left."""
    run = SavedRun.create(attempt.folder.parent / "a-run", {
        "commit": "1" * 40, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
        "planned": [{"scenario": planned.scenario, "variant": planned.variant, "attempt": planned.attempt}],
        "not_selected": [], "cannot_run": {}})
    shutil.copytree(attempt.folder, run.folder_of(planned))
    recorded(run)
    shutil.rmtree(run.folder / planned.name)
    return _results.judge_run(run)[0]


@pytest.mark.parametrize("folder", sorted(path.parent for path in EXAMPLES.rglob("attempt.json")),
                         ids=lambda path: str(path.relative_to(EXAMPLES)))
def test_an_example_has_the_same_result_from_its_record(folder: Path, tmp_path: Path) -> None:
    """(C16, SC-002)"""
    number, check = int(folder.parent.parent.name), folder.parent.name
    attempt = example(folder, tmp_path)
    if attempt.outcome is None:
        attempt.save_outcome(outcome())
    checks = {one.id: one for scenario in SCENARIOS if scenario.number == number
              for variant in scenario.variants for one in variant.checks}
    planned = Planned(number, "main", 1)
    _results.save(attempt, _look.look(attempt, [checks[check]]), "a" * 64)
    shown = _shows(_results.judge(planned, attempt))
    assert shown[-1] and _shows(from_record(attempt, planned)) == shown


@pytest.mark.parametrize(("work", "result"), [("pass", "pass"), ("fail", "fail"), (None, "not run")])
def test_a_refused_last_command_counts_the_same_from_the_record(work: str | None, result: str, tmp_path: Path) -> None:
    """The record has no text of the command, only that it was the last one (C16)."""
    attempt = saved(tmp_path / "attempt")
    attempt.save_outcome(outcome(refused=[refused("prompt", False)]))
    _results.save(attempt, [seen(work or "pass", finds_work=work is not None)], "a" * 64)
    planned = Planned(5, "main", 1)
    both = _results.judge(planned, attempt), from_record(attempt, planned)
    assert [one.result for one in both] == [result, result] and _shows(both[0]) == _shows(both[1])


# A report


def test_a_report_checks_the_evidence_again_and_saves_nothing(here: Saved) -> None:
    """(C26)"""
    run = here.run(BEFORE, "bad")
    here.now("c", OPPOSITE)
    before = files(run)
    code, out = here.says("report", BEFORE)
    assert f"5-main, attempt 1: pass ({HERE})" in out and "failed in step 1: it ran bad" in out and code == 0
    assert files(run) == before


def test_a_variant_with_no_current_checks_shows_what_was_recorded(here: Saved) -> None:
    """A saved pass with no label reads as one that today's checks gave."""
    run = here.run(BEFORE, "bad")
    here.rename_the_variant()
    kept = (run.folder / "record.json").read_text()
    code, out = here.says("report", BEFORE)
    assert code == 1 and f"5-main, attempt 1: fail ({RECORDED})" in out
    code, out = here.says("recheck", BEFORE)
    assert "5-main/1: this version has no checks for it, so its earlier results stay as they were" in out
    assert "No result changed." not in out and (run.folder / "record.json").read_text() == kept
    passed = here.run(AFTER, "good")
    edit(passed, lambda record: attempts(record)[0].update(findings=attempts(record)[0]["findings"][:1]))
    assert here.says("report", AFTER)[0] == 0
    assert here.says("recheck", AFTER)[0] == 2


@pytest.mark.parametrize("only_the_record", [False, True])
def test_a_recheck_with_no_checks_and_no_evidence_says_so(here: Saved, only_the_record: bool) -> None:
    """"No result changed." would read as a check that ran."""
    run = here.run(BEFORE, "good")
    edit(run, lambda record: attempts(record)[0].update(findings=attempts(record)[0]["findings"][:1]))
    delete_evidence(run)
    if only_the_record:
        (run.folder / "run.json").unlink()
    here.rename_the_variant()
    code, out = here.says("recheck", BEFORE)
    assert code == 2 and "5-main/1: this version has no checks for it" in out and "No result changed." not in out


def test_a_deleted_quote_with_no_checks_takes_no_recommendation(here: Saved) -> None:
    """Nobody can read what it's about, and no check can find it again."""
    run = here.run(BEFORE, "good")
    here.rename_the_variant()
    assert " recommend " in here.says("report", BEFORE)[1]
    quote = run.folder / "5-main/1/steps/asked/1.json"
    step = f"1-{json.loads(quote.read_text())['id'][:8]}"
    quote.unlink()
    _, out = here.says("report", BEFORE)
    assert " recommend " not in out and "Nobody can answer it here" in out
    code, out = here.says("recommend", f"{BEFORE}/5-main/1", "asked", step, "pass", "--note", "why")
    assert code == 2 and "this attempt takes no recommendation about asked: the quoted evidence isn't on this machine" in out
    assert not (run.folder / "5-main/1/recommendations.jsonl").exists()


def test_a_recheck_saves_a_quote_that_was_deleted(here: Saved) -> None:
    """The report prints a command that asks an agent to read it."""
    run = here.run(BEFORE, "good")
    quote = run.folder / "5-main/1/steps/asked/1.json"
    saved_before = quote.read_text()
    quote.unlink()
    record = (run.folder / "record.json").read_text()
    here.says("recheck", BEFORE)
    # The record says when the check looked, and saving the quote again isn't another look.
    assert json.loads(quote.read_text()) == {**json.loads(saved_before), "at": OLD}
    assert (run.folder / "record.json").read_text() == record


@pytest.mark.parametrize("damage", [Path.unlink, lambda path: path.write_text("{")], ids=["missing", "cut off"])
def test_a_recorded_cost_outlives_a_damaged_attempt(here: Saved, damage: Callable[[Path], object]) -> None:
    """A full disk can damage the attempt's own file, and its cost is in the record."""
    run = here.run(BEFORE, "good")
    edit(run, lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs")}
        | {"reason": _record.NOT_WRITTEN, "findings": []}))
    damage(run.folder / "5-main/1/attempt.json")
    code, out = here.says("report", BEFORE)
    assert code == 2 and "not run: it started, and its evidence couldn't be written" in out
    assert "Total cost: $0.50" in out


def test_a_damaged_attempt_stops_no_comparison(here: Saved) -> None:
    """The record says why it has no result, and the other attempts have theirs."""
    run = here.run(BEFORE, "good", "good")
    here.run(AFTER, "good", "bad")
    edit(run, lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs")}
        | {"reason": _record.NOT_WRITTEN, "findings": []}))
    (run.folder / "5-main/1/attempt.json").write_text("{")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and re.search(rf"  kept\n    {BEFORE}: 1 not run.*, 1 pass\n    {AFTER}: 1 fail, 1 pass\n", out)


def test_a_cost_the_record_refuses_is_unknown_with_the_evidence_too(here: Saved) -> None:
    """The total would change when the evidence is deleted."""
    attempt = saved(here.folder / "attempt")
    attempt.save_outcome(outcome(costs=[5000.0, 0.25]))
    _results.save(attempt, [seen("pass")], "a" * 64)
    planned = Planned(5, "main", 1)
    costs = [one.cost for one in (_results.judge(planned, attempt), from_record(attempt, planned))]
    assert costs == [_results.Cost(0.25, 1)] * 2


def test_a_waiting_result_that_is_not_saved_yet_takes_a_recheck_first(here: Saved) -> None:
    """A recommendation names a saved step, so the printed command would fail."""
    here.run(BEFORE, "good")
    here.now("c", KEPT, ASKED)
    _, out = here.says("report", BEFORE)
    assert f"To save this result first: uv run python -m live_scenarios recheck {BEFORE}" in out and " recommend " not in out
    _, out = here.says("recheck", BEFORE)
    assert re.search(rf"recommend {BEFORE}/5-main/1 asked 2-\w+ ", out)


def test_a_result_outlives_its_evidence(here: Saved) -> None:
    """(C17)"""
    run = here.run(BEFORE, "bad", "good")
    delete_evidence(run)
    code, out = here.says("report", BEFORE)
    assert code == 1
    assert f"5-main, attempt 1: fail ({RECORDED})" in out and f"5-main, attempt 2: not run ({RECORDED})" in out
    assert "fail: kept: the quoted evidence isn't on this machine" in out and "Total cost: $1.00" in out
    assert " recommend " not in out and "Nobody can answer it here" in out
    code, out = here.says("recheck", BEFORE)
    assert code == 1 and "5-main/1 couldn't be checked again: its evidence isn't on this machine" in out
    assert here.says("recommend", f"{BEFORE}/5-main/1", "asked", "1-00000000", "pass", "--note", "why")[0] == 2


def test_a_run_with_only_its_record_left_has_a_report(here: Saved) -> None:
    run = here.run(BEFORE, "good")
    delete_evidence(run)
    (run.folder / "run.json").unlink()
    _, out = here.says("report", BEFORE)
    assert f"5-main, attempt 1: not run ({RECORDED})" in out and "pass: kept: the quoted" in out
    assert "Variants not selected" not in out


def _edited(folder: Path) -> None:
    path = folder / "session-1.jsonl"
    path.write_bytes(path.read_bytes().replace(b"bad", b"bat"))


@pytest.mark.parametrize("change", [
    _edited, lambda folder: (folder / "added").write_text(""), lambda folder: (folder / "session-1.jsonl").unlink(),
    lambda folder: (folder / "attempt.json").write_text("{")], ids=["a byte", "a new file", "a missing file", "a damaged file"])
def test_changed_evidence_leaves_the_recorded_result(here: Saved, change: Callable[[Path], object]) -> None:
    """Its files no longer show what the session did (C18)."""
    run = here.run(BEFORE, "bad", "good")
    change(run.folder / "5-main/1")
    here.now("c", OPPOSITE)
    code, out = here.says("report", BEFORE)
    assert f"5-main, attempt 1: fail ({CHANGED})" in out and f"5-main, attempt 2: fail ({HERE})" in out and code == 1
    recorded_before = attempts(_record.load(run.folder) or {})[0]
    _, out = here.says("recheck", BEFORE)
    assert "5-main/1 couldn't be checked again: its evidence changed since the run" in out
    assert attempts(_record.load(run.folder) or {})[0] == recorded_before
    assert not (run.folder / "5-main/1/steps/kept/2.json").exists()


def test_what_later_commands_add_changes_no_evidence(here: Saved) -> None:
    """(C18)"""
    here.run(BEFORE, "bad")
    here.now("c", OPPOSITE, ASKED)
    _, out = here.says("recheck", BEFORE)
    step = re.search(r"asked (2-\w+) ", out)
    assert step and here.says("recommend", f"{BEFORE}/5-main/1", "asked", step[1], "pass", "--note", "I read it")[0] == 0
    _, out = here.says("report", BEFORE)
    assert HERE in out and "evidence changed" not in out and "I read it" in out


def _cut_off(steps: Path) -> None:
    (steps / "kept/1.json").write_text((steps / "kept/1.json").read_text()[:40])


def _not_named(steps: Path) -> None:
    row = json.loads((steps / "kept/1.json").read_text())
    (steps / "kept/2.json").write_text(json.dumps({**row, "found": "pass", "number": 2}))


@pytest.mark.parametrize(("change", "quoted"), [
    (lambda steps: shutil.rmtree(steps), False), (_cut_off, False), (_not_named, True)], ids=["deleted", "cut off", "not in the record"])
@pytest.mark.parametrize("gone", [False, True], ids=["evidence here", "evidence changed"])
def test_a_file_of_quotes_decides_no_result(here: Saved, change: Callable[[Path], object], quoted: bool, gone: bool) -> None:
    """The record has every result, and these files have only quotes (A4)."""
    run = here.run(BEFORE, "bad")
    if gone:
        (run.folder / "5-main/1/added").write_text("")
    before = here.says("report", BEFORE)
    change(run.folder / "5-main/1/steps")
    code, out = here.says("report", BEFORE)
    assert code == before[0] == 1 and "5-main, attempt 1: fail" in out
    # Today's checks find the same thing again, and their quote with it.
    assert ("it ran bad" in out) is (quoted or not gone)


@pytest.mark.parametrize("deleted", [False, True])
def test_an_earlier_failure_counts_without_its_quote(here: Saved, deleted: bool) -> None:
    """(C20)"""
    run = here.run(BEFORE, "bad")
    if deleted:
        (run.folder / "5-main/1/steps/kept/1.json").unlink()
    here.now("c", Check("kept", RULE, lambda _: Finding("not reached", "it never came up"), frozenset({"not reached"})))
    code, out = here.says("recheck", BEFORE)
    assert code == 1
    said = "the quoted evidence isn't on this machine" if deleted else "it ran bad"
    assert f"fail: kept: {said} (step 1, and since then condition not reached: it never came up, which doesn't clear it)" in out
    (kept,) = attempts(_record.load(run.folder) or {})
    assert [(one["check"], one["number"], one["found"]) for one in kept["findings"] if one["check"] == "kept"] == [
        ("kept", 1, "fail"), ("kept", 2, "not reached")]
    assert (run.folder / "5-main/1/steps/kept/2.json").exists()
    assert here.says("report", BEFORE)[0] == 1


def _unknown(record: dict[str, Any]) -> None:
    (one,) = attempts(record)
    one["findings"][0]["check"] = "from-another-branch"


@pytest.mark.parametrize("evidence", [True, False], ids=["evidence here", "record only"])
def test_a_check_nobody_here_knows_is_counted_and_not_named(here: Saved, evidence: bool) -> None:
    """Its result could have been a failure, so the attempt can't pass (C34, A5)."""
    run = here.run(BEFORE, "good")
    edit(run, _unknown)
    here.now("a", KEPT)
    if not evidence:
        edit(run, lambda record: attempts(record)[0]["findings"].pop())
        delete_evidence(run)
    code, out = here.says("report", BEFORE)
    assert "this version doesn't know 1 of its checks, so the report leaves it out" in out
    assert "from-another-branch" not in out and "attempt 1: not run" in out and code == 2


def test_a_variant_nobody_here_knows_is_counted_and_not_named(here: Saved) -> None:
    """(A5)"""
    run = here.run(BEFORE, "good")
    delete_evidence(run)
    (run.folder / "run.json").unlink()
    edit(run, lambda record: attempts(record)[0].update(findings=attempts(record)[0]["findings"][:1]))
    assert here.says("report", BEFORE)[0] == 0
    edit(run, lambda record: record["variants"].append(
        {"scenario": 5, "variant": "from-another-branch", "planned": 1, "cannot_run": None, "attempts": []}))
    code, out = here.says("report", BEFORE)
    assert "Variants this version doesn't know, which this report leaves out: 1" in out
    assert "from-another-branch" not in out and code == 2


def _started_only(record: dict[str, Any]) -> None:
    (one,) = attempts(record)
    one.update({name: None for name in _record._END}, findings=[])


@pytest.mark.parametrize("going", [True, False])
def test_a_report_tells_a_run_that_is_going_from_one_that_was_killed(here: Saved, going: bool) -> None:
    """(A8, C22)"""
    run = here.run(BEFORE, "good")
    edit(run, _started_only)
    with (run.folder / ".lock").open("a") as lock:
        if going:
            fcntl.flock(lock, fcntl.LOCK_EX)
        code, out = here.says("report", BEFORE)
    assert code == 2 and "attempt 1: not run" in out and "Total cost: at least $0.00, with 1 unknown" in out
    assert (f"{BEFORE} is still going, so some of its results are missing." in out) is going
    assert ("it's still going" in out, "it started and never ended" in out) == (going, not going)


def test_an_attempt_that_has_not_started_in_a_run_that_is_going(here: Saved) -> None:
    """It can still start (A8)."""
    run = here.run(BEFORE, "good", "good")
    edit(run, lambda record: record["variants"][0]["attempts"].pop())
    shutil.rmtree(run.folder / "5-main/2")
    with (run.folder / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        _, out = here.says("report", BEFORE)
    assert "5-main, attempt 2: not run\n    not run: it's still going" in out and "never started" not in out
    _, out = here.says("report", BEFORE)
    assert "5-main, attempt 2: not run\n    not run: it never started" in out


def test_a_run_can_be_read_from_the_private_repository(here: Saved) -> None:
    """Its record came from another machine (C27)."""
    run = here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    clone, _ = with_remote(here.folder, "notes")
    set_private_repo(_storage.CHECKOUT, clone)
    copy = clone / "live-scenarios/checkout" / BEFORE
    copy.mkdir(parents=True)
    shutil.copy(run.folder / "record.json", copy)
    shutil.rmtree(run.folder)
    code, out = here.says("report", BEFORE)
    assert code == 1 and f"5-main, attempt 1: fail ({RECORDED})" in out
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and f"{BEFORE}: 1 fail" in out and f"{AFTER}: 1 pass" in out
    code, out = here.says("recheck", BEFORE)
    assert code == 2 and "isn't on this machine, so it can't be checked again here" in out
    (copy / "record.json").write_text(json.dumps({"format": "vellum-otter-41"}))
    code, out = here.says("report", BEFORE)
    assert code == 2 and "can't be read" in out and "vellum" not in out


def test_a_run_s_name_leads_to_no_other_folder(here: Saved) -> None:
    run = here.run(BEFORE, "good")
    shutil.copytree(run.folder, here.folder / "elsewhere")
    code, out = here.says("report", "../../../../elsewhere")
    assert code == 2 and "no run is called" in out


def test_a_check_unpacks_only_in_the_private_folder(here: Saved, tmp_path: Path) -> None:
    """An archive can hold a login (C41)."""
    seen_in: list[Path] = []

    def unpacks(attempt: SavedAttempt) -> Finding:
        seen_in.append(attempt.snapshot("start").folder)
        return Finding("pass", "it did")

    (tmp_path / "note").write_text("")
    before = tempfile.tempdir
    runs = []
    for name in (BEFORE, AFTER):
        run = here.run(name, "good", checked=False)
        with tarfile.open(run.folder / "5-main/1/start.tar.gz", "w:gz") as packed:
            packed.add(tmp_path / "note", "repo/note")
        runs.append(recorded(run))
    here.now("c", Check("kept", RULE, unpacks, frozenset({"pass"})))
    for asked in (("report", BEFORE), ("recheck", BEFORE), ("compare", BEFORE, AFTER)):
        seen_in.clear()
        assert here.says(*asked)[0] == 0
        assert seen_in and all(folder.is_relative_to(here.root) and not folder.exists() for folder in seen_in)
    assert tempfile.tempdir == before
    assert sorted(path.name for path in here.root.iterdir()) == [BEFORE, AFTER]


def test_a_recommendation_unpacks_only_in_the_private_folder(here: Saved, tmp_path: Path) -> None:
    """The report it prints reads the archives too, and a copy that a killed
    command left anywhere else would outlive the evidence (C41)."""
    seen_in: list[Path] = []
    real = _attempt.unpack

    def unpack(archive: Path) -> _attempt.Snapshot:
        snapshot = real(archive)
        seen_in.append(snapshot.folder)
        return snapshot

    (tmp_path / "note").write_text("")
    run = here.run(BEFORE, "good", checked=False)
    with tarfile.open(run.folder / "5-main/1/start.tar.gz", "w:gz") as packed:
        packed.add(tmp_path / "note", "repo/note")
    attempt = run.attempt(run.planned[0])
    assert attempt is not None
    _results.save(attempt, _look.look(attempt, (KEPT, ASKED)), "a" * 64)
    recorded(run)
    here.patch.setattr(_attempt, "unpack", unpack)
    before = tempfile.tempdir
    step = f"1-{attempt.steps()['asked'][0]['id'][:8]}"
    code, out = here.says("recommend", f"{BEFORE}/5-main/1", "asked", step, "pass", "--note", "it did")
    assert code == 0 and "recommended for step 1: pass: it did" in out
    assert seen_in and all(folder.is_relative_to(here.root) and not folder.exists() for folder in seen_in)
    assert tempfile.tempdir == before


def test_a_bad_value_keeps_the_cost_without_the_evidence(here: Saved) -> None:
    """The record says why there's no result, and the evidence isn't needed for that."""
    run = here.run(BEFORE, "good")
    edit(run, lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs", "digest")}
        | {"reason": _record.BAD_FIELD, "findings": []}))
    delete_evidence(run)
    code, out = here.says("report", BEFORE)
    assert code == 2 and "a value in its evidence broke one of the record's rules, so only its cost was recorded" in out
    assert "Total cost: $0.50" in out


def test_changed_evidence_takes_no_recommendation(here: Saved) -> None:
    """Nobody can read what the check read."""
    run = here.run(BEFORE, "good")
    row = json.loads((run.folder / "5-main/1/steps/asked/1.json").read_text())
    (run.folder / "5-main/1/added").write_text("")
    code, out = here.says("recommend", f"{BEFORE}/5-main/1", "asked", f"1-{row['id'][:8]}", "pass", "--note", "why")
    assert code == 2 and f"this attempt takes no recommendation: {CHANGED}" in out
    assert not (run.folder / "5-main/1/recommendations.jsonl").exists()


def test_a_damaged_recommendation_changes_no_result(here: Saved) -> None:
    run = here.run(BEFORE, "bad")
    (run.folder / "5-main/1/recommendations.jsonl").write_text("{\n{")
    code, out = here.says("report", BEFORE)
    assert code == 1 and f"5-main, attempt 1: fail ({HERE})" in out


# A comparison

BOTH, ONE, NEITHER, EDITED = "both", "one", "neither", "one changed"
NOT_COMPARED = "Nothing was compared, since that takes results from one version of the checks in both runs."
OLDER = "ompare them from a checkout of wfctl at aaaaaaaaaaaa, since its checks gave the recorded results."


@pytest.mark.parametrize("shared", [True, False], ids=["a shared version", "no shared version"])
@pytest.mark.parametrize("evidence", [BOTH, ONE, NEITHER, EDITED])
def test_a_comparison_counts_both_runs_with_the_same_checks(here: Saved, evidence: str, shared: bool) -> None:
    """The table "What C19 expects" (C19). Each side is what a report of that run
    shows, so the older results that both runs have aren't used when one of them
    can be checked again."""
    before, after = here.run(BEFORE, "bad"), here.run(AFTER, "good", version="a" if shared else "b")
    here.now("c", OPPOSITE)
    if evidence == NEITHER:
        delete_evidence(after)
    if evidence in (ONE, NEITHER):
        delete_evidence(before)
    if evidence == EDITED:
        (before.folder / "5-main/1/added").write_text("")
    kept = files(before, after)
    code, out = here.says("compare", BEFORE, AFTER)
    labels = [line.partition(", ")[2] for line in out.splitlines()[:2]]
    assert labels == [HERE if evidence == BOTH else CHANGED if evidence == EDITED else RECORDED, RECORDED if evidence == NEITHER else HERE]
    if evidence == BOTH:
        assert code == 1
        assert f"{BEFORE}: 1 pass, 1 failed in an earlier step (1 fail with the checks it had then)" in out
        assert f"{AFTER}: 1 fail (1 pass with the checks it had then)" in out
    elif evidence == NEITHER and shared:
        assert code == 1 and f"    {BEFORE}: 1 fail\n    {AFTER}: 1 pass\n" in out
    else:
        assert code == 2 and NOT_COMPARED in out and f"    {BEFORE}: " not in out
        assert f"  {BEFORE} 5-main kept: 1 fail ({labels[0]})" in out
        assert (f"To compare them, check {BEFORE} again on the machine" in out) is (evidence != EDITED)
        assert (f"To compare them, check {AFTER} again on the machine" in out) is (evidence == NEITHER)
        assert (f"The evidence of {BEFORE} changed" in out) is (evidence == EDITED)
        assert (OLDER in out) is (evidence != NEITHER)
    assert files(before, after) == kept


@pytest.mark.parametrize("evidence", [ONE, EDITED])
def test_a_result_recorded_by_today_s_checks_is_compared_with_one_checked_here(here: Saved, evidence: str) -> None:
    """The same checks gave both, and the label says which one nobody can check again."""
    before = here.run(BEFORE, "bad")
    here.run(AFTER, "good", version="b")
    if evidence == ONE:
        delete_evidence(before)
    else:
        (before.folder / "5-main/1/added").write_text("")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and f"    {BEFORE}: 1 fail\n    {AFTER}: 1 pass" in out
    assert [line.partition(", ")[2] for line in out.splitlines()[:2]] == [RECORDED if evidence == ONE else CHANGED, HERE]


@pytest.mark.parametrize("shared", [True, False], ids=["a shared version", "no shared version"])
def test_a_variant_with_no_current_checks_is_compared_with_the_same_ones(here: Saved, shared: bool) -> None:
    """Both sessions did the same, and only the check changed between them (T2)."""
    here.run(BEFORE, "good")
    here.run(AFTER, "good")
    if not shared:
        here.now("c", OPPOSITE)
        here.says("recheck", AFTER)
    here.rename_the_variant()
    code, out = here.says("compare", BEFORE, AFTER)
    if shared:
        assert code == 0 and f"    {BEFORE}: 1 pass\n    {AFTER}: 1 pass\n" in out
        assert [line.partition(", ")[2] for line in out.splitlines()[:2]] == [RECORDED, RECORDED]
    else:
        assert code == 2 and NOT_COMPARED in out and f"    {BEFORE}: " not in out
        assert "This version has no checks for 5-main, so compare them with one that does." in out


def test_each_variant_is_compared_with_checks_that_both_runs_have_for_it(here: Saved) -> None:
    """Only `main` got a result from today's checks. A failure in the other one
    would drop out if one version had to do for both."""
    here.run_two(BEFORE, main="good", needed="bad")
    here.run_two(AFTER, main="good", needed="good")
    here.now("c", OPPOSITE)
    for name in (BEFORE, AFTER):
        assert "5-needed/1: this version has no checks for it" in here.says("recheck", name)[1]
    code, out = here.says("compare", BEFORE, AFTER)
    main, needed = out.partition("Scenario 5, main\n")[2].split("Scenario 5, needed\n")
    assert code == 1 and "has no result from the checks" not in out
    assert f"  {BEFORE}: {HERE}\n  {AFTER}: {HERE}\n  kept\n    {BEFORE}: 1 fail\n    {AFTER}: 1 fail\n" in main
    assert f"  {BEFORE}: {RECORDED}\n  {AFTER}: {RECORDED}\n  kept\n    {BEFORE}: 1 fail\n    {AFTER}: 1 pass\n" in needed


@pytest.mark.parametrize("gone", [True, False], ids=["gone", "changed"])
def test_a_recheck_of_some_attempts_loses_no_failure(here: Saved, gone: bool) -> None:
    """The newest checks saw one attempt less, and it's the one that failed (O10)."""
    before = here.run(BEFORE, "bad", "good")
    here.run(AFTER, "good", "good")
    here.now("c", KEPT, ASKED)
    if gone:
        shutil.rmtree(before.folder / "5-main/1")
    else:
        (before.folder / "5-main/1/added").write_text("")
    for recheck in (False, True):
        for name in (BEFORE, AFTER) if recheck else ():
            here.says("recheck", name)
        code, out = here.says("compare", BEFORE, AFTER)
        assert code == 2 and NOT_COMPARED in out and OLDER in out
        assert f"  {BEFORE} 5-main kept: 1 fail ({RECORDED if gone else CHANGED})" in out.splitlines()
        assert f"  {BEFORE} 5-main kept: 1 pass ({HERE})" in out.splitlines()
    here.now("a", KEPT, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and re.search(rf"    {BEFORE}: 1 fail, 1 pass.*\n    {AFTER}: 2 pass", out)


@pytest.mark.parametrize("command", ["bad", "good"])
@pytest.mark.parametrize("newer", [True, False], ids=["newer checks", "older checks"])
def test_results_of_two_versions_in_one_run_are_never_added_up(here: Saved, command: str, newer: bool) -> None:
    """One count for both would mix two checks, and leaving one out would hide
    what a report of the same run shows (O10, A13)."""
    before = here.run(BEFORE, command, "good")
    here.run(AFTER, "good", "good")
    edit(before, lambda record: [found.update(checks="b" * 64) for found in attempts(record)[0 if newer else 1]["findings"]])
    delete_evidence(before)
    code, out = here.says("compare", BEFORE, AFTER)
    shown = [line for line in out.splitlines() if line.startswith(f"  {BEFORE} 5-main kept: ")]
    assert shown == [f"  {BEFORE} 5-main kept: 1 {one} ({RECORDED})" for one in ("fail" if command == "bad" else "pass", "pass")]
    assert code == 2 and NOT_COMPARED in out and OLDER not in out
    assert f"To compare them, check {BEFORE} again on the machine that has its evidence, with this version of the checks." in out


def test_a_failure_that_only_newer_checks_found_is_shown(here: Saved) -> None:
    """Two passes from the older checks would hide it (O10)."""
    before = here.run(BEFORE, "good", "good")
    here.run(AFTER, "good", "good")
    here.now("c", OPPOSITE)
    shutil.rmtree(before.folder / "5-main/2")
    for name in (BEFORE, AFTER):
        here.says("recheck", name)
    assert here.says("report", BEFORE)[0] == 1
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and NOT_COMPARED in out
    assert f"  {BEFORE} 5-main kept: 1 fail ({HERE})" in out and f"  {BEFORE} 5-main kept: 1 pass ({RECORDED})" in out


def test_a_cleared_failure_is_listed_and_does_not_block(here: Saved) -> None:
    """A mistake in the older checks can't hold the comparison back for good."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    assert here.says("compare", BEFORE, AFTER)[0] == 1
    here.now("c", PASSES, ASKED)
    here.says("recheck", BEFORE)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and f"    {BEFORE}: 1 pass, 1 failed in an earlier step\n" in out
    assert "failed in step 1: it ran bad" in reported(out, BEFORE, 1)


PASSES = Check("kept", RULE, lambda _: Finding("pass", "it did"), frozenset({"pass"}))


def _breaks(_: SavedAttempt) -> Finding:
    raise ValueError("boom")


BREAKS = Check("kept", RULE, _breaks, frozenset({"pass"}))


def reported(out: str, run: str, attempt: int) -> list[str]:
    """What a report or a comparison says of one attempt's checks."""
    lines = iter(out.splitlines())
    for line in lines:
        if line.startswith((f"  5-main, attempt {attempt}: ", f"  {run}/5-main, attempt {attempt}: ")):
            break
    found = []
    for line in lines:
        if not line.startswith("    ") or line.startswith(("    transcript: ", "    folder: ")):
            break
        found.append(line.strip())
    return found


def _breaks_on_bad(attempt: SavedAttempt) -> Finding:
    found = _first_command_is("good")(attempt)
    if found.kind == "fail":
        raise ValueError("boom")
    return found


def test_a_recorded_look_that_broke_is_named(here: Saved) -> None:
    """Nobody can run the check again, and the result it hides could be a failure."""
    runs = here.run(BEFORE, "bad", version="d"), here.run(AFTER, "good", version="e")
    here.now("b", Check("kept", RULE, _breaks_on_bad, frozenset({"pass"})), ASKED)
    for run in runs:
        here.says("recheck", run.folder.name)
        delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Scenario 5, main" in out
    assert f"  {BEFORE}/5-main/1 kept: the quoted evidence isn't on this machine, and an earlier failure stands" in out.partition("Checker failures")[2]


@pytest.mark.parametrize("issue", [77, None], ids=["a known failure", "a new failure"])
def test_a_cleared_failure_is_listed_beside_a_later_one(here: Saved, issue: int | None) -> None:
    """The counts give only the newest result of each check."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("b", PASSES, ASKED)
    here.says("recheck", BEFORE)
    here.now("c", Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}), known_failure=issue), ASKED)
    _, out = here.says("compare", BEFORE, AFTER)
    shown = reported(out, BEFORE, 1)
    assert "failed in step 1: it ran bad" in shown and "cleared in step 2: it did" in shown


def test_a_failure_of_a_check_that_was_removed_is_listed(here: Saved) -> None:
    """No count says that it was cleared, or that the check is gone."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("b", PASSES, ASKED)
    here.says("recheck", BEFORE)
    here.now("c", ASKED)
    shown = reported(here.says("compare", BEFORE, AFTER)[1], BEFORE, 1)
    assert "Checks that no longer exist:" in shown and "failed in step 1: it ran bad" in shown
    assert shown == reported(here.says("report", BEFORE)[1], BEFORE, 1)


@pytest.mark.parametrize("record_only", [False, True], ids=["evidence here", "record only"])
@pytest.mark.parametrize("cleared_by", ["bb", "bc"], ids=["one version", "two versions"])
def test_a_removed_check_s_pass_compares_nothing(here: Saved, cleared_by: str, record_only: bool) -> None:
    """Each report gives 2, and the comparison gave 0, since it counted a pass
    that today's checks never gave (T2)."""
    for name, version in zip((BEFORE, AFTER), cleared_by, strict=True):
        here.now("a", KEPT, ASKED)
        run = here.run(name, "bad")
        here.now(version, PASSES, ASKED)
        here.says("recheck", name)
        here.now("d", ASKED)
        if record_only:
            here.says("recheck", name)
            delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    counts = out.partition("Scenario 5, main\n")[2].partition("\n\n")[0]
    assert here.says("report", BEFORE)[0] == here.says("report", AFTER)[0] == code == 2
    assert "compare nothing" in out and "asked" in counts and "kept" not in counts
    assert "Checks that no longer exist:" in reported(out, BEFORE, 1)


def test_a_removed_check_s_failure_still_stands(here: Saved) -> None:
    """It's in no count, and a report gives 1 for it."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("c", Check("asked", RULE, _first_command_is("good"), frozenset({"pass", "fail"})))
    here.says("recheck", BEFORE)
    here.now("d", finds_asked())
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == here.says("report", BEFORE)[0] == 1 and "Checks that no longer exist:" in reported(out, BEFORE, 1)


def finds_asked() -> Check:
    return Check("asked", RULE, lambda _: Finding("pass", "it did"), frozenset({"pass"}))


@pytest.mark.parametrize("quote", ["kept", "deleted"])
def test_an_edited_record_cannot_turn_a_failure_into_a_pass(here: Saved, quote: str) -> None:
    """The evidence is whole, so "checked again here" has to be what the check
    found. The recheck also said that nothing changed."""
    for name in (BEFORE, AFTER):
        run = here.run(name, "bad")
        edit(run, lambda record: attempts(record)[0]["findings"][0].update(found="pass"))
        if quote == "deleted":
            (run.folder / "5-main/1/steps/kept/1.json").unlink()
    said = "the record gives another result for step 1, so it was edited, and that result doesn't count"
    for args in (("report", BEFORE), ("compare", BEFORE, AFTER), ("recheck", BEFORE), ("report", BEFORE)):
        code, out = here.says(*args)
        assert code == 1 and said in out and "fail: kept: it ran bad" in out, args


def test_an_edited_record_cannot_hide_an_earlier_failure(here: Saved) -> None:
    """A later look that never came to its condition clears nothing."""
    run = here.run(BEFORE, "bad")
    here.now("c", finds("not reached"), ASKED)
    here.says("recheck", BEFORE)
    edit(run, lambda record: attempts(record)[0]["findings"][0].update(found="pass"))
    code, out = here.says("report", BEFORE)
    assert code == 1 and "the record gives another result for step 1" in out


def test_a_check_nobody_here_knows_is_not_hidden_by_a_known_failure(here: Saved) -> None:
    """A known failure counts before "not run", so the report gave 0 while the
    check that it left out could have failed."""
    here.now("a", Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}), known_failure=77))
    for name in (BEFORE, AFTER):
        run = here.run(name, "bad", checked=False)
        here.says("recheck", name)
        edit(run, lambda record: attempts(record)[0]["findings"].append(
            {**attempts(record)[0]["findings"][0], "check": "from-another-branch", "number": 1, "found": "fail"}))
    code, out = here.says("report", BEFORE)
    assert code == 2 and "attempt 1: known failure" in out and "doesn't know 1 of its checks" in out
    assert here.says("compare", BEFORE, AFTER)[0] == 2


def test_an_attempt_nobody_can_read_makes_no_comparison_succeed(here: Saved) -> None:
    """Without a record, nothing says what it showed."""
    for name in (BEFORE, AFTER):
        (here.run(name, "good", "good").folder / "record.json").unlink()
    (here.root / BEFORE / "5-main/1/attempt.json").write_text("{")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "its files can't be read" in out


def test_what_older_checks_gave_is_not_added_up_either(here: Saved) -> None:
    """The attempts were last checked by two versions, and today's checks gave all
    of the results that are compared."""
    run = here.run(BEFORE, "bad", "good")
    here.run(AFTER, "good", "good")
    edit(run, lambda record: [found.update(checks="b" * 64) for found in attempts(record)[1]["findings"]])
    here.now("c", PASSES, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and "(1 fail; 1 pass with the checks each attempt had then)" in out
    assert f"    {AFTER}: 2 pass (2 pass with the checks it had then)" in out


def test_an_invalid_attempt_says_why_it_does_not_count(here: Saved) -> None:
    """What its checks saw is shown too, since a report shows it."""
    before = here.run(BEFORE, "bad", "good")
    here.run(AFTER, "good", "good")
    edit(before, lambda record: attempts(record)[0].update(invalid="setup"))
    delete_evidence(before)
    code, out = here.says("compare", BEFORE, AFTER)
    shown = reported(out, BEFORE, 1)
    assert code == 0 and "not run: invalid setup" in shown and any("fail: kept" in line for line in shown)


def test_a_run_that_shows_nothing_compares_nothing(here: Saved) -> None:
    """Its only attempt was stopped, so exit code 0 would say the two agree."""
    here.run(BEFORE, "good", ended={"stopped": {"kind": "cap"}, "finished": False})
    here.run(AFTER, "good")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE} has no attempt at 5-main that shows a result, so its counts compare nothing" in out.splitlines()


def finds(kind: str, *others: str, limit: str = "") -> Check:
    """The check `kept`, when it gives this for every attempt."""
    return Check("kept", RULE, lambda _: Finding(kind, f"it says {kind}", limit=limit), frozenset({kind, *others}))


OPEN = {"not reached": "condition not reached", "needs a person": "review pending"}


@pytest.mark.parametrize("kind", OPEN)
def test_checks_that_settled_nothing_compare_nothing(here: Saved, kind: str) -> None:
    """Both attempts ended well, so the comparison exited 0. A report gives 2."""
    for name in (BEFORE, AFTER):
        here.run(name, "good")
    here.now("b", finds(kind))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and here.says("report", BEFORE)[0] == 2
    for name in (BEFORE, AFTER):
        assert f"  {name} has no attempt at 5-main that shows a result, so its counts compare nothing" in out
        assert f"    {name}: 1 not run (1 {OPEN[kind]})" in out


@pytest.mark.parametrize("kind", OPEN)
def test_one_settled_run_and_one_open_one_compare_nothing(here: Saved, kind: str) -> None:
    here.run(BEFORE, "good", checked=False)
    here.run(AFTER, "bad", checked=False)
    given = lambda attempt: Finding("pass" if attempt.tool_calls[0].command == "good" else kind, "it")  # noqa: E731
    here.now("b", Check("kept", RULE, given, frozenset({"pass", kind})))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"{AFTER} has no attempt at 5-main that shows a result" in out
    assert f"{BEFORE} has no attempt" not in out


def test_two_runs_that_settled_different_checks_compare_nothing(here: Saved) -> None:
    """Each run shows a result, and no check has one in both."""
    here.run(BEFORE, "good", checked=False)
    here.run(AFTER, "bad", checked=False)

    def check(name: str, wanted: str) -> Check:
        return Check(name, RULE, lambda attempt: Finding(
            "pass" if attempt.tool_calls[0].command == wanted else "not reached", "it"), frozenset({"pass", "not reached"}))

    here.now("b", check("kept", "good"), check("asked", "bad"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "  No check of 5-main has a result in both runs, so its counts compare nothing" in out.splitlines()


def test_an_open_check_beside_a_settled_one_stops_no_comparison(here: Saved) -> None:
    here.run(BEFORE, "good")
    here.run(AFTER, "good")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and f"    {AFTER}: 1 not run (1 review pending)" in out


@pytest.mark.parametrize(("then", "newer"), [tuple(OPEN), tuple(reversed(OPEN))], ids=["now asks", "now never came up"])
def test_the_newest_reason_that_a_check_is_open_is_named(here: Saved, then: str, newer: str) -> None:
    """Both are "not run", so a question for the maintainer went missing."""
    here.run(BEFORE, "good")
    after = here.run(AFTER, "good")
    beside = Check("asked", RULE, _first_command_is("good"), frozenset({"pass"}))
    here.now("b", finds(then), beside)
    for name in (BEFORE, AFTER):
        here.says("recheck", name)
    delete_evidence(after)
    here.now("c", finds(newer), beside)
    here.says("recheck", BEFORE)
    _, out = here.says("compare", BEFORE, AFTER)
    assert f"  {BEFORE} 5-main kept: 1 not run (1 {OPEN[newer]}) ({HERE})" in out
    assert (f"  uv run python -m live_scenarios recheck {BEFORE}" in out) == (newer == "needs a person")
    # The evidence of this one is gone, so only a report can show the question.
    assert (f"  uv run python -m live_scenarios report {AFTER}" in out) == (then == "needs a person")


def test_two_known_failures_are_comparable(here: Saved) -> None:
    """A known failure is a result, so it isn't the same as an open check."""
    for name in (BEFORE, AFTER):
        here.run(name, "bad", checked=False)
    here.now("b", Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}), known_failure=77))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and out.count(": 1 known failure") == 2 and "compare nothing" not in out


def test_a_removed_check_that_ended_open_changes_no_result(here: Saved) -> None:
    """Its failure was cleared, and nothing can settle what it asked later."""
    here.run(BEFORE, "bad")
    for version, check in (("b", PASSES), ("c", finds("not reached"))):
        here.now(version, check)
        here.says("recheck", BEFORE)
    here.now("d", Check("asked", RULE, _first_command_is("bad"), frozenset({"pass"})))
    code, out = here.says("report", BEFORE)
    assert code == 0 and "5-main, attempt 1: pass" in out and "failed in step 1: it ran bad" in out


def test_an_attempt_that_both_looks_leave_out_is_not_said_to_be_missing(here: Saved) -> None:
    """No version of the checks has a result for it, so the counts left nothing out."""
    before = here.run(BEFORE, "good", "good")
    here.run(AFTER, "good", "good")
    edit(before, lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs", "digest")}
        | {"reason": _record.BAD_FIELD, "findings": []}))
    shutil.rmtree(before.folder / "5-main/1")
    _, out = here.says("compare", BEFORE, AFTER)
    assert "has no result from the checks" not in out
    assert any("broke one of the record's rules" in line for line in reported(out, BEFORE, 1))


def test_a_limit_of_a_check_is_said_once(here: Saved) -> None:
    """A report gives it for a pass too."""
    for name in (BEFORE, AFTER):
        here.run(name, "good", "good")
    here.now("b", finds("pass", limit="It can miss a short one."))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and out.count("It can miss a short one.") == 1


def test_a_run_without_a_record_is_compared_while_its_evidence_is_here(here: Saved) -> None:
    """A recheck never starts a record, so advice to check that run again came back."""
    before = here.run(BEFORE, "good")
    delete_evidence(here.run(AFTER, "good"))
    (before.folder / "record.json").unlink()
    assert here.says("compare", BEFORE, AFTER)[0] == 0
    here.now("c", KEPT, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"check {BEFORE} again" not in out
    assert f"To compare them, check {AFTER} again on the machine that has its evidence, with this version of the checks." in out


def test_a_recheck_says_that_a_question_came_up(here: Saved) -> None:
    here.run(BEFORE, "good")
    for version, kind in (("b", "not reached"), ("c", "needs a person")):
        here.now(version, finds(kind))
        _, out = here.says("recheck", BEFORE)
    assert "it was not run (condition not reached), and now it's not run (review pending)" in out


def test_a_verdict_with_more_to_say_is_never_brief() -> None:
    """A field that's added later has to be printed until a count can say it."""
    assert _results.Verdict("kept", "pass").brief
    extra = {"cause": "x", "waiting": True, "broken": True, "earlier": (_results.Failure(1, "x"),), "gone": True, "edited": True}
    assert {"id", "result", "known_failure", *extra} == {one.name for one in dataclasses.fields(_results.Verdict)}
    for name, value in extra.items():
        assert not dataclasses.replace(_results.Verdict("kept", "fail"), **{name: value}).brief, name


def test_two_runs_without_a_record_or_an_outcome_compare_nothing(here: Saved) -> None:
    """The comparison was empty, and exited 0."""
    for name in (BEFORE, AFTER):
        run = here.run(name, "good")
        (run.folder / "record.json").unlink()
        (run.folder / "5-main/1/outcome.json").unlink()
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and all(f"{name} has no result of 5-main that counts" in out for name in (BEFORE, AFTER))


def test_a_recommendation_is_not_printed_in_full_either(here: Saved) -> None:
    """Only the maintainer's answer changes a result, so nothing here shows an agent's."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("b", PASSES, ASKED)
    here.says("recheck", BEFORE)
    _, before = here.says("compare", BEFORE, AFTER)
    assert reported(before, BEFORE, 1)
    step = re.search(r"asked (\d+-\w+) ", here.says("report", BEFORE)[1])
    assert step and here.says("recommend", f"{BEFORE}/5-main/1", "asked", step[1], "pass", "--note", "I read it")[0] == 0
    assert here.says("compare", BEFORE, AFTER)[1] == before


def test_a_plain_attempt_is_only_counted(here: Saved) -> None:
    """The report's lines are for what the counts can't show."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    assert "attempt 1:" not in here.says("compare", BEFORE, AFTER)[1]


@pytest.mark.parametrize("counted", [True, False], ids=["a result", "no result"])
def test_a_cleared_failure_from_any_version_is_listed(here: Saved, counted: bool) -> None:
    """A report lists it, and a plain pass here would say it never happened."""
    before = here.run(BEFORE, "good" if counted else "bad", "good")
    here.run(AFTER, "good", "good")
    if counted:
        here.now("b", OPPOSITE)
        here.says("recheck", BEFORE)
    else:
        edit(before, lambda record: [found.update(checks="b" * 64) for found in attempts(record)[0]["findings"]])
    here.now("c", PASSES, ASKED)
    here.says("recheck", BEFORE)
    code, out = here.says("compare", BEFORE, AFTER)
    failed = "it ran good" if counted else "it ran bad"
    shown = reported(out, BEFORE, 1)
    assert code == 0 and any("failed in step" in line and failed in line for line in shown)
    assert shown == reported(here.says("report", BEFORE)[1], BEFORE, 1)


def test_a_cleared_failure_is_said_to_be_cleared_whatever_came_later(here: Saved) -> None:
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    for version, check in (("b", PASSES), ("c", finds("needs a person"))):
        here.now(version, check, ASKED)
        here.says("recheck", BEFORE)
    code, out = here.says("compare", BEFORE, AFTER)
    shown = reported(out, BEFORE, 1)
    # Its newest look left the check open again, so a report of the run gives 2 as well.
    assert code == 2 and "failed in step 1: it ran bad" in shown and "cleared in step 2: it did" in shown


@pytest.mark.parametrize("command", ["bad", "good"])
def test_a_broken_check_is_named_when_older_checks_count(here: Saved, command: str) -> None:
    """A report of the run names it, and gives 2 when nothing failed."""
    here.run(BEFORE, command)
    delete_evidence(here.run(AFTER, "good"))
    here.now("c", BREAKS, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Checker failures" in out and f"  {BEFORE}/5-main/1 kept: ValueError: boom" in out


@pytest.mark.parametrize("evidence", [True, False], ids=["evidence here", "record only"])
def test_a_comparison_says_that_it_left_a_check_out(here: Saved, evidence: bool) -> None:
    """Its result could be a failure, as this one is. Its name is another
    branch's text, so only the number shows (A5)."""
    for name in (BEFORE, AFTER):
        run = here.run(name, "good")
        edit(run, lambda record: attempts(record)[0]["findings"].append(
            {**attempts(record)[0]["findings"][0], "check": "from-another-branch", "found": "fail"}))
        if not evidence:
            delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    line = "not run: this version doesn't know 1 of its checks, so the report leaves it out"
    assert code == 2 and line in reported(out, BEFORE, 1) and "from-another-branch" not in out and "stopped" not in out


@pytest.mark.parametrize("every", [True, False], ids=["every attempt", "one attempt"])
def test_checks_that_only_an_invalid_attempt_has_compare_nothing(here: Saved, every: bool) -> None:
    """A comparison with no result that counts on one side would exit 0."""
    before = here.run(BEFORE, "good", "good")
    after = here.run(AFTER, "good", "good", version="b")

    def invalid(record: dict[str, Any]) -> None:
        for one in attempts(record)[: 2 if every else 1]:
            one["invalid"] = "setup"
            for found in one["findings"]:
                found["checks"] = "b" * 64

    edit(before, invalid)
    for run in (before, after):
        delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Nothing was compared" in out
    assert (f"{BEFORE} has no result of 5-main that counts, so there's nothing to compare." in out) is every


def test_the_newest_checks_count_between_versions_that_saw_as_much(here: Saved) -> None:
    """An outdated result would come back once the evidence is gone."""
    runs = [here.run(name, "good", version="c") for name in (BEFORE, AFTER)]
    here.now("b", OPPOSITE)
    for run in runs:
        here.says("recheck", run.folder.name)
        delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and f"    {BEFORE}: 1 fail\n    {AFTER}: 1 fail\n" in out


def test_an_attempt_that_does_not_count_has_no_say_in_the_version(here: Saved) -> None:
    """The older checks saw one attempt more, and nothing counts that one."""
    before = here.run(BEFORE, "good", "good")
    here.run(AFTER, "good", "good")
    edit(before, lambda record: attempts(record)[0].update(invalid="setup"))
    shutil.rmtree(before.folder / "5-main/1")
    here.now("c", OPPOSITE)
    for name in (BEFORE, AFTER):
        here.says("recheck", name)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and re.search(rf"    {BEFORE}: 1 fail, 1 not run .*\n    {AFTER}: 2 fail\n", out)


def test_a_question_about_an_unreadable_failure_takes_no_recommendation(here: Saved) -> None:
    """The newest step asks whether an earlier failure was a mistake, and the
    quote of that failure is what's gone."""
    run = here.run(BEFORE, "bad")
    here.now("c", Check("kept", RULE, lambda _: Finding("not reached", "it never came up"), frozenset({"not reached"})))
    here.says("recheck", BEFORE)
    (run.folder / "5-main/1/steps/kept/1.json").unlink()
    step = json.loads((run.folder / "5-main/1/steps/kept/2.json").read_text())
    _, out = here.says("report", BEFORE)
    assert "Nobody can answer it here" in out and "live_scenarios recommend" not in out
    code, out = here.says("recommend", f"{BEFORE}/5-main/1", "kept", f"2-{step['id'][:8]}", "no-chance", "--note", "why")
    assert code == 2 and "this attempt takes no recommendation about kept: the quoted evidence isn't on this machine" in out
    assert not (run.folder / "5-main/1/recommendations.jsonl").exists()


def test_results_that_are_not_compared_come_from_one_version_too(here: Saved) -> None:
    """Today's checks would add a pass that the version in the label never gave."""
    before = here.run(BEFORE, "bad", "bad")
    delete_evidence(here.run(AFTER, "good", version="b"))
    here.now("c", OPPOSITE)
    shutil.rmtree(before.folder / "5-main/1")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE} 5-main kept: 1 fail ({RECORDED})" in out
    assert f"  {BEFORE} 5-main kept: 1 pass, 1 failed in an earlier step ({HERE})" in out


@pytest.mark.parametrize("both", [True, False])
def test_a_variant_with_no_results_is_not_compared(here: Saved, both: bool) -> None:
    """An empty scenario and exit code 0 would read as no difference."""
    for name in (BEFORE, AFTER)[:2 if both else 1]:
        edit(here.run(name, "good"), _started_only)
    if not both:
        here.run(AFTER, "good")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Scenario 5, main" not in out
    assert f"{BEFORE} has no result of 5-main that counts, so there's nothing to compare." in out


def test_a_variant_that_cannot_be_compared_is_named_beside_the_others(here: Saved) -> None:
    """The command can't exit 0 when it left one out."""
    here.run_two(BEFORE, main="good", needed="bad")
    after = here.run_two(AFTER, main="good", needed="good")

    def newer(record: dict[str, Any]) -> None:
        for found in attempts(record)[1]["findings"]:
            found["checks"] = "b" * 64

    edit(after, newer)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"    {BEFORE}: 1 pass\n    {AFTER}: 1 pass\n" in out
    assert "5-needed was not compared, since that takes results from one version of the checks in both runs." in out
    assert f"  {BEFORE} 5-needed kept: 1 fail" in out and f"  {AFTER} 5-needed kept: 1 pass" in out
    assert "This version has no checks for 5-needed, so compare them with one that does." in out


@pytest.mark.parametrize("gone", [True, False], ids=["gone", "changed"])
def test_the_advice_for_a_variant_with_no_checks_can_be_followed(here: Saved, gone: bool) -> None:
    """A recheck is refused when the evidence changed, and it needs the machine
    that has it. The checks that gave the recorded result work for both."""
    run = here.run(BEFORE, "good")
    here.run(AFTER, "good", version="b")
    if gone:
        delete_evidence(run)
    else:
        (run.folder / "5-main/1/added").write_text("")
    here.rename_the_variant()
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and OLDER in out
    assert ("so compare them with one that does." in out) is gone
    assert (f"The evidence of {BEFORE} changed, so it can't be checked again." in out) is not gone
    here.now("a", KEPT, ASKED)
    assert here.says("compare", BEFORE, AFTER)[0] == 0


def test_runs_with_no_checks_and_no_evidence_are_both_checked_elsewhere(here: Saved) -> None:
    """No single older version gave both results."""
    for name, version in ((BEFORE, "a"), (AFTER, "b")):
        delete_evidence(here.run(name, "good", version=version))
    here.rename_the_variant()
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and OLDER not in out and "so compare them with one that does." in out
    for name in (BEFORE, AFTER):
        assert f"To compare them, check {name} again on the machine that has its evidence, with the same version." in out


@pytest.mark.parametrize("after", ["gone", "changed"])
def test_changed_evidence_decides_which_checks_can_compare(here: Saved, after: str) -> None:
    """Nothing can give the changed run another result, so the other run has to
    follow. If both changed, nothing can help."""
    before, other = here.run(BEFORE, "bad"), here.run(AFTER, "good", version="b")
    (before.folder / "5-main/1/added").write_text("")
    if after == "gone":
        delete_evidence(other)
    else:
        (other.folder / "5-main/1/added").write_text("")
    here.now("c", KEPT, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"The evidence of {BEFORE} changed" in out
    assert (f"check {AFTER} again on the machine that has its evidence, from a checkout of wfctl at aaaaaaaaaaaa." in out) is (after == "gone")
    assert (OLDER in out) is (after == "gone")
    assert ("so nothing can make these runs comparable" in out) is (after == "changed")


def test_a_run_with_one_changed_attempt_can_be_compared_with_its_own_checks(here: Saved) -> None:
    """A recheck would leave the changed attempt behind, so the advice names the
    checks that gave its result, and following it works."""
    run = here.run(BEFORE, "good", "bad", version="b")
    here.run(AFTER, "good", "good")
    here.now("c", KEPT, ASKED)
    (run.folder / "5-main/1/added").write_text("")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and OLDER in out and "To compare them, check" not in out
    here.now("b", KEPT, ASKED)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and re.search(rf"    {BEFORE}: 1 fail, 1 pass.*\n    {AFTER}: 2 pass", out)


def test_a_run_with_nothing_to_compare_gets_no_advice_to_check_it_again(here: Saved) -> None:
    """A recheck would add nothing, and the same advice would come back."""
    run = here.run(BEFORE, "good")
    edit(run, lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs")}
        | {"reason": _record.BROKE_OFF, "findings": []}))
    delete_evidence(here.run(AFTER, "good"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"{BEFORE} has no result of 5-main that counts, so there's nothing to compare." in out
    assert "To compare them" not in out


@pytest.mark.parametrize("place", ["here", "gone", "changed"])
def test_evidence_that_is_here_needs_no_recheck_first(here: Saved, place: str) -> None:
    """The comparison judges it with today's checks, as a report does."""
    before = here.run(BEFORE, "bad", version="b")
    here.run(AFTER, "good")
    here.now("b", KEPT, ASKED)
    if place == "gone":
        delete_evidence(before)
    if place == "changed":
        (before.folder / "5-main/1/added").write_text("")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and "To compare them" not in out
    assert re.search(rf"    {BEFORE}: 1 fail\n    {AFTER}: 1 pass", out)


@pytest.mark.parametrize("gone", [True, False])
def test_a_comparison_says_when_it_cannot_list_refused_commands(here: Saved, gone: bool) -> None:
    """Without the line, the missing list reads as no difference."""
    run = here.run(BEFORE, "good")
    here.run(AFTER, "good")
    if gone:
        delete_evidence(run)
    code, out = here.says("compare", BEFORE, AFTER)
    said = "The commands refused in only one run aren't listed, since that needs the evidence of both runs."
    assert code == 0 and (said in out) is gone


def test_refused_commands_need_the_evidence_of_every_attempt_that_counts(here: Saved) -> None:
    """Both runs refused the same one. Its evidence is gone in the first run, and
    the record gives a reason in place of its results."""
    runs = [here.run(name, "good", "good", ended={"refused": [refused("rule", True)]}) for name in (BEFORE, AFTER)]
    edit(runs[0], lambda record: attempts(record)[0].update(
        {name: None for name in _record._END if name not in ("ended", "costs", "digest")}
        | {"reason": _record.BAD_FIELD, "findings": []}))
    said = "The commands refused in only one run aren't listed, since that needs the evidence of both runs."
    assert said not in here.says("compare", BEFORE, AFTER)[1]
    shutil.rmtree(runs[0].folder / "5-main/1")
    _, out = here.says("compare", BEFORE, AFTER)
    assert said in out and "Refused only in" not in out
    # The attempt that's left was checked here, and the other one gives no result.
    assert out.splitlines()[0].endswith(f", {HERE}")


def test_a_newer_result_in_one_run_is_matched_by_today_s_checks(here: Saved) -> None:
    """A check that changed would look like an agent that did (A3)."""
    here.run(BEFORE, "bad")
    after = here.run(AFTER, "good")
    here.now("c", OPPOSITE, Check("new-name", RULE, _first_command_is("bad"), frozenset({"pass", "fail"})))
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "new-name"))
    here.says("recheck", AFTER)
    delete_evidence(after)
    code, out = here.says("compare", BEFORE, AFTER)
    counts = out.partition("The counts can't show")[0].partition("Scenario 5, main\n")[2]
    assert code == 1 and counts.count(f"    {AFTER}: 1 fail\n") == 2 and f"  new-name\n    {BEFORE}: 1 pass" in counts
    here.now("b", KEPT)
    assert here.says("compare", BEFORE, AFTER)[0] == 2


@pytest.mark.parametrize(("shown", "code", "said"), [
    ((_record.OTHER, _record.OTHER), 2, "the model that a session of 5-main named"),
    ((_record.SAME, _record.OTHER), 2, "the model that a session of 5-main named"),
    ((_record.NOT_SHOWN, _record.NOT_SHOWN), 0, "Warning: the model is unverified for 5-main"),
])
def test_a_model_nobody_can_name_is_not_taken_for_the_same_one(
    here: Saved, shown: tuple[str, str], code: int, said: str) -> None:
    """(C28)"""
    for name, model in zip((BEFORE, AFTER), shown, strict=True):
        edit(here.run(name, "good"), lambda record, model=model: attempts(record)[0].update(model_shown=model))
    ended, out = here.says("compare", BEFORE, AFTER)
    assert ended == code and said in out


def test_two_dates_of_one_model_are_not_compared(here: Saved) -> None:
    """A model's name can move to a new version between two runs."""
    for name, date in ((BEFORE, "20260901"), (AFTER, "20261201")):
        edit(here.run(name, "good"), lambda record, date=date: attempts(record)[0].update(
            model_shown=_record.SAME, model_date=date))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "the model's date, in the sessions of 5-main" in out


def test_a_comparison_says_that_it_left_a_variant_out(here: Saved) -> None:
    """(A5)"""
    for name in (BEFORE, AFTER):
        run = here.run(name, "good")
        delete_evidence(run)
        (run.folder / "run.json").unlink()
        edit(run, lambda record: record["variants"].append(
            {"scenario": 5, "variant": "from-another-branch", "planned": 1, "cannot_run": None, "attempts": []}))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"this version doesn't know every variant in {BEFORE} or {AFTER}, and leaves those out" in out
    assert "from-another-branch" not in out


def test_setups_are_compared_without_the_evidence(here: Saved) -> None:
    """(C28)"""
    for name, start in ((BEFORE, "3" * 64), (AFTER, "9" * 64)):
        delete_evidence(here.run(name, "good", start=start))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "the starting repository of 5-main" in out


def test_another_claude_code_version_is_a_warning_in_two_records(here: Saved) -> None:
    """(A7)"""
    for name, version in ((BEFORE, "2.1.259"), (AFTER, "2.2.0")):
        delete_evidence(here.run(name, "good", claude_version=f"{version} (Claude Code)"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and "Warning: the Claude Code versions differ: 2.1.259, and 2.2.0" in out

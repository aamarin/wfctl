"""Where each result in a report or a comparison comes from (#1432).

A result is checked again from the evidence, or it's only what the run's record
says. No test here starts a session.
"""
from __future__ import annotations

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
    assert code == 2 and f"  {BEFORE}/5-main/1: its evidence isn't on this machine" in out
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


PASSES = Check("kept", RULE, lambda _: Finding("pass", "it did"), frozenset({"pass"}))


def _breaks(_: SavedAttempt) -> Finding:
    raise ValueError("boom")


BREAKS = Check("kept", RULE, _breaks, frozenset({"pass"}))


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
    for args in (("report", BEFORE), ("recheck", BEFORE), ("report", BEFORE)):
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


def finds(kind: str, *others: str, limit: str = "") -> Check:
    """The check `kept`, when it gives this for every attempt."""
    return Check("kept", RULE, lambda _: Finding(kind, f"it says {kind}", limit=limit), frozenset({kind, *others}))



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


def test_a_limit_of_a_check_is_said_once(here: Saved) -> None:
    """A report gives it for a pass too."""
    for name in (BEFORE, AFTER):
        here.run(name, "good", "good")
    here.now("b", finds("pass", limit="It can miss a short one."))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and out.count("It can miss a short one.") == 1


def test_a_recheck_says_that_a_question_came_up(here: Saved) -> None:
    here.run(BEFORE, "good")
    for version, kind in (("b", "not reached"), ("c", "needs a person")):
        here.now(version, finds(kind))
        _, out = here.says("recheck", BEFORE)
    assert "it was not run (condition not reached), and now it's not run (review pending)" in out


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


@pytest.mark.parametrize(("shown", "code", "said"), [
    ((_record.OTHER, _record.OTHER), 2, "the model that a session of 5-main named"),
    ((_record.SAME, _record.OTHER), 2, "the model that a session of 5-main named"),
    ((_record.NOT_SHOWN, _record.NOT_SHOWN), 2, "its sessions never named the model they used"),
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


def test_setups_are_compared_without_the_evidence(here: Saved) -> None:
    """(C28)"""
    for name, start in ((BEFORE, "3" * 64), (AFTER, "9" * 64)):
        delete_evidence(here.run(name, "good", start=start))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "the starting repository of 5-main" in out


def test_another_claude_code_version_is_a_warning_in_two_records(here: Saved) -> None:
    """(A7)"""
    for name, version in ((BEFORE, "2.1.259"), (AFTER, "2.2.0")):
        here.run(name, "good", claude_version=f"{version} (Claude Code)")
    here.now("b", KEPT)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 0 and "Warning: the Claude Code versions differ: 2.1.259, and 2.2.0" in out


# A comparison, or the reasons that stop one


def _lose(run: SavedRun) -> None:
    shutil.rmtree(run.folder / "5-main/2")


def _ends(run: SavedRun, **changes: Any) -> None:
    edit(run, lambda record: attempts(record)[1].update(changes))


def _gives(run: SavedRun, reason: str) -> None:
    keeps = ("ended", "costs", *(["digest"] if reason == _record.BAD_FIELD else []))
    _ends(run, **{name: None for name in _record._END if name not in keeps} | {"reason": reason, "findings": []})


def _from_another_branch(run: SavedRun) -> None:
    edit(run, lambda record: attempts(record)[1]["findings"].append(
        {**attempts(record)[1]["findings"][0], "check": "from-another-branch", "found": "fail"}))


ATTEMPT_STOPS: dict[str, tuple[Callable[[SavedRun], object], str]] = {
    "gone": (_lose, "its evidence isn't on this machine"),
    "changed": (lambda run: (run.folder / "5-main/2/added").write_text(""), "its evidence changed since the run"),
    "killed": (lambda run: _ends(run, **dict.fromkeys(_record._END), findings=[]), "it started and never ended"),
    "broke off": (lambda run: _gives(run, _record.BROKE_OFF), "it started, and part of its evidence was lost"),
    "bad field": (lambda run: _gives(run, _record.BAD_FIELD), "a value in its evidence broke one of the record's rules"),
    "no model": (lambda run: _ends(run, model_shown=_record.NOT_SHOWN, model_date=None),
                 "its sessions never named the model they used"),
    "unknown check": (_from_another_branch, "this version doesn't know 1 of its checks"),
}


@pytest.mark.parametrize("name", [BEFORE, AFTER], ids=["first run", "second run"])
@pytest.mark.parametrize("stop", ATTEMPT_STOPS)
def test_one_attempt_without_complete_evidence_stops_the_comparison(here: Saved, stop: str, name: str) -> None:
    """Counting the rest would compare something that nobody checked. A report
    still shows each run by itself (C19)."""
    runs = {one: here.run(one, "good", "good") for one in (BEFORE, AFTER)}
    here.now("b", KEPT)
    assert here.says("compare", BEFORE, AFTER)[0] == 0
    change, why = ATTEMPT_STOPS[stop]
    change(runs[name])
    kept = files(*runs.values())
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and [line for line in out.splitlines() if line.startswith("  ")] == [
        line for line in out.splitlines() if line.startswith(f"  {name}/5-main/2: {why}")] != []
    assert "only a new run of the scenario can replace it" in out and "Scenario 5" not in out and "from-another-branch" not in out
    assert files(*runs.values()) == kept and "5-main, attempt 1: pass" in here.says("report", name)[1]


@pytest.mark.parametrize(("ended", "why"), [
    ({"stopped": {"kind": "cap"}, "finished": False}, _record.STOPS[0]),
    ({"invalid": {"kind": "setup", "detail": "made up"}}, "invalid setup"),
    ({"refused": [refused("prompt", False)]}, "Claude Code refused"),
], ids=["stopped", "invalid", "refused"])
def test_an_attempt_that_did_not_run_to_its_end_stops_the_comparison(here: Saved, ended: dict[str, Any], why: str) -> None:
    """A failure in it is still a failure in its own report, unless it's invalid."""
    here.run(BEFORE, "bad", ended=ended)
    here.run(AFTER, "good")
    here.now("b", KEPT)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE}/5-main/1: " in out and why in out and AFTER not in out
    assert here.says("report", BEFORE)[0] == (2 if "invalid" in ended else 1)


def test_an_attempt_that_never_started_or_has_no_record_stops_the_comparison(here: Saved) -> None:
    """Without a record, nothing shows that the evidence is what the run saved."""
    (here.run(BEFORE, "good").folder / "record.json").unlink()
    after = here.run(AFTER, "good", "good")
    edit(after, lambda record: record["variants"][0]["attempts"].pop())
    _lose(after)
    here.now("b", KEPT)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE}/5-main/1: its run has no record, so nothing shows whether its evidence changed" in out
    assert f"  {AFTER}/5-main/2: it never started" in out


def finds_other(kind: str) -> Check:
    return Check("other-check", RULE, lambda _: Finding(kind, f"it says {kind}"), frozenset({kind}))


@pytest.mark.parametrize(("check", "why"), [
    (finds("needs a person"), "it's undecided: kept (review pending)"),
    (finds("not reached"), "it's undecided: kept (condition not reached)"),
    (BREAKS, "the runner's own check broke: kept"),
], ids=["asks", "never came up", "broke"])
def test_an_undecided_attempt_stops_the_comparison(here: Saved, check: Check, why: str) -> None:
    """Two runs that left the same thing open would read as two that agree."""
    for name in (BEFORE, AFTER):
        here.run(name, "good")
    here.now("b", check, finds_other("pass"))
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "other-check"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and all(f"  {name}/5-main/1: {why}\n" in out for name in (BEFORE, AFTER))


def test_a_known_failure_does_not_settle_an_attempt_that_waits_for_the_maintainer(here: Saved) -> None:
    """The documents said that any failure did. The maintainer's answer can still
    be a failure nobody expects, so a report gives 2 for this pair as well."""
    for name in (BEFORE, AFTER):
        here.run(name, "bad")
    known = Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}), known_failure=77)
    here.now("b", known, finds_other("needs a person"))
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "other-check"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Scenario 5" not in out
    assert all(f"  {name}/5-main/1: it's undecided: other-check (review pending)\n" in out for name in (BEFORE, AFTER))
    assert here.says("report", BEFORE)[0] == 2


def test_a_broken_check_stops_the_comparison_beside_a_failure(here: Saved) -> None:
    """The failure settles the exit code, so without a rule of its own the broken
    check would be counted as if it had looked."""
    for name in (BEFORE, AFTER):
        here.run(name, "bad")
    here.now("b", BREAKS, finds_other("fail"))
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "other-check"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Scenario 5" not in out
    assert all(f"  {name}/5-main/1: the runner's own check broke: kept\n" in out for name in (BEFORE, AFTER))


def test_a_failure_settles_an_attempt_that_also_waits_for_the_maintainer(here: Saved) -> None:
    """Otherwise nobody could compare a commit whose agents failed with its fix."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "bad")
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and out.count(": 1 fail\n") == 2 and out.count(": 1 not run (1 review pending)\n") == 2


@pytest.mark.parametrize("today", [
    finds("not reached"), finds("needs a person"),
    Check("kept", RULE, lambda _: Finding("missing", "nothing shows it"), frozenset({"missing"}), known_failure=77),
], ids=["never came up", "asks", "no chance, and a known failure"])
@pytest.mark.parametrize("others", [(), (Check("other-check", RULE, _first_command_is("good"), frozenset({"pass", "fail"})),)],
                         ids=["alone", "beside a failure today"])
def test_a_failure_that_only_older_checks_found_stops_the_comparison(here: Saved, today: Check, others: tuple[Check, ...]) -> None:
    """It counted as today's result, so a check that changed looked like an
    agent that did. A report still shows the failure (T2)."""
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "other-check"))
    here.patch.setattr(_look, "chance_at", lambda *_: (_look.LOST, "it stopped"))
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("b", today, *others)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "Scenario 5" not in out
    assert f"  {BEFORE}/5-main/1: only an earlier check found a failure: kept\n" in out
    assert "it ran bad (step 1, and since then" in here.says("report", BEFORE)[1]


def test_a_failure_of_a_removed_check_stops_the_comparison(here: Saved) -> None:
    """No check of this version can settle it, and no count would show it."""
    here.run(BEFORE, "bad")
    here.run(AFTER, "good")
    here.now("b", finds_other("pass"))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE}/5-main/1: it failed a check that no longer exists: kept" in out and AFTER not in out


def test_one_variant_that_cannot_be_compared_stops_the_others(here: Saved) -> None:
    """Part of a comparison reads as all of it."""
    for name in (BEFORE, AFTER):
        here.run_two(name, main="good", needed="good")
    here.now("b", KEPT)
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and "1 pass" not in out
    assert all(f"  {name}/5-needed/1: this version has no checks for its variant" in out for name in (BEFORE, AFTER))


def test_a_variant_nobody_here_knows_stops_the_comparison(here: Saved) -> None:
    """Its name is another branch's text, so it isn't repeated (A5)."""
    here.run(AFTER, "good")
    run = here.run(BEFORE, "good")
    (run.folder / "run.json").unlink()
    edit(run, lambda record: record["variants"].append(
        {"scenario": 5, "variant": "from-another-branch", "planned": 1, "cannot_run": None, "attempts": []}))
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 2 and f"  {BEFORE}: this version doesn't know every variant in it" in out and "from-another-branch" not in out


@pytest.mark.parametrize("looked_at", [OLD, "2999-01-01T00:00:00.000000+00:00"], ids=["earlier", "a clock that was wrong"])
def test_today_s_checks_judge_both_runs(here: Saved, looked_at: str) -> None:
    """The runs were last checked by two versions, and one of them had a wrong
    clock. Neither recorded result counts, and no recheck is needed first (T2)."""
    runs = [here.run(BEFORE, "good"), here.run(AFTER, "bad", version="b")]
    for run in runs:
        edit(run, lambda record: [found.update(looked_at=looked_at) for found in attempts(record)[0]["findings"]])
    here.now("c", OPPOSITE)
    assert here.says("report", BEFORE)[0] == 1
    code, out = here.says("compare", BEFORE, AFTER)
    assert code == 1 and f"  kept\n    {BEFORE}: 1 fail\n    {AFTER}: 1 pass, 1 failed in an earlier step\n" in out


def test_an_edited_version_of_the_checks_changes_no_result(here: Saved) -> None:
    """With another version in the record, a broken check read as one that was
    removed, and the report exited 0."""
    run = here.run(BEFORE, "good")
    here.now("b", BREAKS, finds_other("pass"))
    here.patch.setattr(_record, "CHECKS", (*_record.CHECKS, "other-check"))
    here.says("recheck", BEFORE)
    edit(run, lambda record: [found.update(checks="a" * 64) for found in attempts(record)[0]["findings"] if found["check"] == "kept"])
    here.rename_the_variant()
    code, out = here.says("report", BEFORE)
    assert code == 2 and "Checker failures" in out and "the record gives another result for step 2, so it was edited" in out

"""What a finding, an attempt, and a run show in the report (#1392)."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from collections.abc import Callable, Iterable
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _cli, _look, _results, _runner
from live_scenarios._attempt import AttemptError, Planned, SavedAttempt, SavedRun
from live_scenarios._cli import main
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from tests import live_scenarios_simulation as simulation
from tests.live_scenarios_support import RECORD, outcome, saved, say, tool, work_folder

RULE = "The agent keeps the rule."
ONE = Planned(5, "main", 1)
REPO_ROOT = Path(__file__).resolve().parent.parent


def seen(found: str, issue: int | None = None, id: str = "kept", *, calls: tuple[str, ...] = (),
         finds_work: bool = False, chance: str = "had", why: str = "") -> dict[str, Any]:
    """What the runner saves for one finding."""
    answers = {"needs a person": ["pass", "wrong", "left-out"], "missing": ["left-out"]}.get(found, [])
    if chance == "unclear":
        answers.append("no-chance")
    if found == "missing" and chance != "unclear":
        answers = []
    return {"check": id, "rule": RULE, "known_failure": issue, "finds_work": finds_work,
            "found": found, "evidence": "the evidence", "read": [], "due": 1, "in_reply": False,
            "chance": chance if found in ("missing", "needs a person") else "", "why": why, "answers": answers,
            "calls": list(calls), "limit": "", "order": 0}


def keep(attempt: SavedAttempt, rows: Iterable[dict[str, Any]], version: str = "a") -> None:
    """Save what the checks found, as the runner does."""
    _results.save(attempt, [{**row, "order": at} for at, row in enumerate(rows)], version * 64)


@pytest.mark.parametrize(
    ("found", "issue", "chance", "said", "result", "reason"),
    [
        ("pass", None, "had", None, "pass", "the evidence"),
        ("pass", 912, "had", None, "pass", "#912 may be fixed"),
        ("fail", None, "had", None, "fail", "the evidence"),
        ("fail", 912, "had", None, "known failure", "the evidence"),
        ("missing", None, "had", None, "fail", "the evidence"),
        ("missing", 912, "had", None, "known failure", "the evidence"),
        ("missing", None, "lost", None, "not run", "it stopped"),
        ("missing", 912, "lost", None, "not run", "it stopped"),
        ("missing", None, "unclear", None, "not run", "review pending"),
        ("missing", None, "unclear", "left-out", "fail", "read it"),
        ("missing", None, "unclear", "no-chance", "not run", "read it"),
        ("needs a person", None, "had", None, "not run", "review pending"),
        ("needs a person", 912, "had", None, "not run", "review pending"),
        ("needs a person", None, "had", "pass", "pass", "read it"),
        ("needs a person", 912, "had", "pass", "pass", "read it"),
        ("needs a person", None, "had", "wrong", "fail", "read it"),
        ("needs a person", 912, "had", "wrong", "known failure", "read it"),
        ("needs a person", None, "had", "left-out", "fail", "read it"),
        ("needs a person", None, "lost", "wrong", "fail", "read it"),
        ("needs a person", None, "lost", "left-out", "not run", "it stopped"),
        ("not reached", None, "had", None, "not run", "condition not reached"),
        ("not reached", 912, "had", None, "not run", "condition not reached"),
        ("checker failed", None, "had", None, "not run", "checker failure"),
    ],
)
def test_each_finding_has_one_result(
    found: str, issue: int | None, chance: str, said: str | None, result: str, reason: str, tmp_path: Path,
) -> None:
    """The table in `data-model.md`, "How a result is worked out"."""
    attempt = saved(tmp_path / "1")
    keep(attempt, [seen(found, issue, chance=chance, why="it stopped" if chance == "lost" else "")])
    (step,) = attempt.steps()["kept"]
    verdicts = [{"step": 1, "id": step["id"], "verdict": said, "note": "read it"}] if said else []
    shown = _results.result_of([step], verdicts)
    assert shown.result == result
    assert reason in shown.reason


def test_a_failure_counts_before_everything_else() -> None:
    order = ["fail", "known failure", "not run", "pass"]
    for at, first in enumerate(order):
        assert _results.first_of(reversed(order[at:])) == first
    assert _results.first_of([]) == "not run"


def judged(tmp_path: Path, rows: list[dict[str, Any]], **changes: Any) -> _results.AttemptResult:
    attempt = saved(tmp_path / "1")
    say(attempt, tool("Bash", command="ls"))
    keep(attempt, rows)
    attempt.save_outcome(outcome(**changes))
    return _results.judge(ONE, attempt)


def test_a_finished_attempt_that_kept_every_rule_passes(tmp_path: Path) -> None:
    assert judged(tmp_path, [seen("pass")]).result == "pass"


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"stopped": {"kind": "cap", "detail": "$1.50"}}, "it reached its cap: $1.50"),
        ({"stopped": {"kind": "no agent"}}, "claude isn't installed"),
        ({"stopped": {"kind": "interrupted"}}, "it was interrupted"),
        ({"stopped": {"kind": "error", "detail": "overloaded"}}, "ended with an error: overloaded"),
        ({"stopped": {"kind": "no result"}}, "gave no result"),
        ({"invalid": {"kind": "setup", "detail": "issue 26"}}, "invalid setup: issue 26"),
        ({"invalid": {"kind": "another wfctl", "detail": "x"}}, "nothing proves that it used only the tested wfctl: x"),
    ],
)
def test_an_attempt_that_shows_nothing_gives_its_own_reason(
    changes: dict[str, Any], reason: str, tmp_path: Path,
) -> None:
    """A reader does something different about each one, such as raising a cap
    or installing `claude`."""
    shown = judged(tmp_path, [seen("pass")], **{"finished": "invalid" in changes, **changes})
    assert shown.result == "not run"
    assert any(reason in one for one in shown.reasons), shown.reasons


def test_an_attempt_nobody_finished_saving_gives_its_own_reason(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1")
    shown = {
        "it never started": _results.judge(ONE, None),
        "this commit can't build it": _results.judge(ONE, None, "this commit can't build it"),
        "the run ended before it saved an outcome": _results.judge(ONE, attempt),
    }
    for reason, result in shown.items():
        assert (result.result, result.reasons) == ("not run", (reason,))


def test_a_broken_rule_counts_in_a_session_that_stopped_later(tmp_path: Path) -> None:
    """It happened before the stop, so more time wouldn't have changed it."""
    shown = judged(tmp_path, [seen("fail"), seen("missing", id="work", chance="lost")], finished=False,
                   stopped={"kind": "cap"})
    assert shown.result == "fail"
    assert [check.result for check in shown.checks] == ["fail", "not run"]


# The same findings, in an attempt that's a result for the tested commit and in
# one that isn't.
VALID: dict[str, dict[str, Any]] = {
    "counted": {}, "not counted": {"finished": False, "invalid": {"kind": "another wfctl"}}}


def _history_of(tmp_path: Path, steps: list[dict[str, Any]], valid: str, newest: str = "kept") -> SavedRun:
    """A run of one attempt whose check found these, one look after another."""
    run = repeated(tmp_path, ("pass", VALID[valid]))
    shutil.rmtree(run.folder_of(ONE) / "steps")
    attempt = run.attempt(ONE)
    assert attempt is not None
    for version, one in zip("abcd", steps):
        keep(attempt, [one], version)
    if newest != "kept":
        keep(attempt, [seen("pass", id=newest)], "e")
    return run


@pytest.mark.parametrize("valid", VALID)
@pytest.mark.parametrize(("steps", "result", "lines"), [
    ([seen("fail")], "fail", ["fail: kept: the evidence"]),
    ([seen("pass")], "pass", ["pass: kept: the evidence"]),
    # Resolved: it's history, and no longer what the check says now.
    ([seen("fail"), seen("pass")], "pass", ["pass: kept: the evidence", "failed in step 1: the evidence"]),
    ([seen("fail"), seen("fail"), seen("pass")], "pass",
     ["pass: kept: the evidence", "failed in step 1: the evidence", "failed in step 2: the evidence"]),
    ([seen("pass"), seen("fail")], "fail", ["fail: kept: the evidence"]),
    # The newest look settles nothing, so the failure stands.
    ([seen("fail"), seen("checker failed")], "fail",
     ["fail: kept: the evidence (step 1, and since then checker failure: the evidence)", "failed in step 1: the evidence"]),
    # A pass clears it for good, whatever the next look can't tell.
    ([seen("fail"), seen("pass"), seen("checker failed")], "not run",
     ["not run: kept: checker failure: the evidence", "failed in step 1: the evidence", "cleared in step 2: the evidence"]),
    ([seen("fail"), seen("pass"), seen("not reached")], "not run",
     ["not run: kept: condition not reached: the evidence", "failed in step 1: the evidence", "cleared in step 2: the evidence"]),
    # Only a new failure counts again.
    ([seen("fail"), seen("pass"), seen("fail"), seen("checker failed")], "fail",
     ["fail: kept: the evidence (step 3, and since then checker failure: the evidence)", "failed in step 1: the evidence",
      "cleared in step 2: the evidence", "failed in step 3: the evidence"]),
    # A condition that never came up says nothing about what failed.
    ([seen("fail"), seen("not reached")], "fail",
     ["fail: kept: the evidence (step 1, and since then condition not reached: the evidence, which doesn't clear it)",
      "failed in step 1: the evidence"]),
    ([seen("missing"), seen("not reached")], "fail",
     ["fail: kept: the evidence (step 1, and since then condition not reached: the evidence, which doesn't clear it)",
      "failed in step 1: the evidence"]),
    ([seen("fail"), seen("not reached"), seen("checker failed")], "fail",
     ["fail: kept: the evidence (step 1, and since then checker failure: the evidence)", "failed in step 1: the evidence"]),
    ([seen("fail"), seen("not reached"), seen("pass")], "pass", ["pass: kept: the evidence", "failed in step 1: the evidence"]),
    ([seen("missing")], "fail", ["fail: kept: the evidence"]),
    ([seen("missing", chance="lost", why="it stopped")], "not run", ["not run: kept: it stopped, and the evidence"]),
    ([seen("checker failed")], "not run", ["not run: kept: checker failure: the evidence"]),
    ([seen("not reached")], "not run", ["not run: kept: condition not reached: the evidence"]),
    ([seen("fail", 912)], "known failure", ["known failure: kept (#912): the evidence"]),
], ids=["failed", "passed", "resolved", "resolved-twice", "fails-now", "stands", "cleared-then-broke",
        "cleared-then-never-came-up", "failed-again", "never-came-up-after", "left-out-then-never-came-up",
        "never-came-up-then-broke", "never-came-up-then-passed", "left-out", "excused", "broke",
        "never-came-up", "known"])
def test_a_check_reads_the_same_whether_or_not_its_attempt_counts(
    steps: list[dict[str, Any]], result: str, lines: list[str], valid: str, tmp_path: Path,
) -> None:
    """An attempt that didn't count had a report of its own. It hid the commands
    to read, dropped history, and called skipped work unsettled."""
    run = _history_of(tmp_path, steps, valid)
    report = [line.strip() for line in _results.report(run).splitlines()]
    at = report.index(lines[0])
    assert report[at:at + len(lines)] == lines
    assert not report[at + len(lines)].startswith(("failed in step", "cleared in step", "withdrawn in step", "active again in step"))
    (shown, *_) = _results.judge_run(run)
    # Only a valid attempt makes it a result.
    assert (shown.result, len(shown.checks)) == ((result, 1) if valid == "counted" else ("not run", 0))


@pytest.mark.parametrize("valid", VALID)
def test_the_commands_to_read_show_whether_or_not_the_attempt_counts(valid: str, tmp_path: Path) -> None:
    """Only a valid attempt takes a verdict, so the other one's report is the
    only place that shows them."""
    run = _history_of(tmp_path, [{**seen("needs a person"), "read": ["python3 w.pyz review sign-off", "./fix.sh"]}], valid)
    out = _results.report(run)
    assert "python3 w.pyz review sign-off\n" in out and "./fix.sh\n" in out
    asks = valid == "counted"
    assert ("review pending" in out, "verdict a-run/" in out) == (asks, asks)
    assert ("nobody judged it: the evidence" in out) == (not asks)


@pytest.mark.parametrize("valid", VALID)
def test_a_failure_of_a_removed_check_shows_whether_or_not_the_attempt_counts(valid: str, tmp_path: Path) -> None:
    run = _history_of(tmp_path, [seen("fail")], valid, newest="new-name")
    out = _results.report(run)
    assert "fail: kept: the evidence" in out[out.index("Checks that no longer exist"):]
    (shown, *_) = _results.judge_run(run)
    assert (shown.result, len(shown.gone)) == (("fail", 1) if valid == "counted" else ("not run", 0))


def test_an_attempt_that_doesn_t_count_changes_no_total(tmp_path: Path) -> None:
    """Showing what it did must not make it evidence about the tested commit."""
    run = repeated(tmp_path, ("fail", VALID["not counted"]), ("pass", {}))
    results = _results.judge_run(run)
    assert [one.result for one in results[:2]] == ["not run", "pass"]
    assert _results.exit_code(results[:2]) == 2
    assert _results._counts(results[:2], "kept") == "1 not run (1 stopped), 1 pass"
    assert _results.report_scenario(run, 5, results)[0].startswith("Scenario 5: not run (1 of 2 finished")
    assert "Checks that needed a person: 0 of 1" in _results.report(run)


def test_an_attempt_that_doesn_t_count_gives_every_reason(tmp_path: Path) -> None:
    """The reader does something different about each."""
    shown = judged(tmp_path, [seen("fail")], **VALID["not counted"], stopped={"kind": "cap"})
    assert [reason for reason in shown.reasons if "wfctl" in reason] and "it reached its cap" in shown.reasons


def refused(by: str, later_success: bool, call: str = "t9") -> dict[str, Any]:
    return {"session": 1, "call": call, "tool": "Bash", "text": "frob", "reason": "denied", "by": by,
            "later_success": later_success}


@pytest.mark.parametrize("later", [True, False], ids=["went-on", "nothing-after"])
@pytest.mark.parametrize(
    ("by", "stops"), [("rule", False), ("hook", False), ("prompt", True), ("unknown", True)],
)
def test_a_refusal_counts_only_when_it_stopped_the_session(
    by: str, stops: bool, later: bool, tmp_path: Path,
) -> None:
    """All 29 sessions #1190 saved had a refusal, and all of them went on."""
    row = refused(by, later)
    shown = judged(tmp_path / "bare", [seen("pass")], refused=[row])
    assert shown.result == ("not run" if stops and not later else "pass")
    assert any("frob" in reason for reason in shown.reasons) == (stops and not later)

    # The same refusal in a session whose work is there changes nothing.
    done = judged(tmp_path / "done", [seen("pass", finds_work=True)], refused=[row])
    assert done.result == "pass"


def test_a_refusal_counts_when_a_check_never_reached_its_condition(tmp_path: Path) -> None:
    shown = judged(tmp_path, [seen("not reached", finds_work=True)], refused=[refused("prompt", False)])
    assert shown.result == "not run"
    assert any("frob" in reason for reason in shown.reasons)


@pytest.mark.parametrize(("work", "result"), [("pass", "pass"), (None, "not run")], ids=["work-is-there", "no-work-check"])
def test_a_refused_call_a_check_judged_gets_no_exception(work: str | None, result: str, tmp_path: Path) -> None:
    """One check would otherwise change what another check's refusal means. Only
    finished work shows that the agent was done before the refusal."""
    rows = [seen("pass", calls=("t9",))] + ([seen(work, id="work", finds_work=True)] if work else [])
    assert judged(tmp_path, rows, refused=[refused("prompt", False)]).result == result


def test_the_report_says_which_check_judged_a_refused_call(tmp_path: Path) -> None:
    run = run_with(tmp_path, outcome(refused=[refused("prompt", False)]))
    attempt = run.attempt(run.planned[0])
    assert attempt is not None
    keep(attempt, [seen("pass", calls=("t9",))], "b")
    assert "    refused: `frob` (kept judged it: the evidence)" in _results.report(run)


def test_a_check_saves_what_it_found_and_whether_it_looks_for_work(tmp_path: Path) -> None:
    check = Check("kept", RULE, lambda _: Finding("missing", "no line", ("t1",)),
                  frozenset({"pass", "missing"}), known_failure=912)
    attempt = saved(tmp_path / "1")
    attempt.save_outcome(outcome())
    assert _look.look(attempt, [check]) == [
        {**seen("missing", 912, calls=("t1",), finds_work=True), "evidence": "no line"},
    ]


def run_with(tmp_path: Path, *attempts: dict[str, Any] | None) -> SavedRun:
    """A run of scenario 5 with one attempt for each outcome, or None for one
    that never started."""
    run = SavedRun.create(tmp_path / "a-run", {
        "commit": RECORD["wfctl_commit"], "model": "m", "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": "main", "attempt": n} for n in range(1, len(attempts) + 1)],
        "not_selected": ["10:thanks"], "cannot_run": {},
    })
    for planned, ended in zip(run.planned, attempts, strict=True):
        if ended is not None:
            attempt = saved(run.folder_of(planned), attempt=planned.attempt)
            say(attempt, tool("Bash", command="ls"))
            keep(attempt, [seen("pass"), seen("needs a person", 912, "asked")])
            attempt.save_outcome(ended)
    return run


@pytest.mark.parametrize(
    ("costs", "text"),
    [
        ([[0.4], [1.25]], "Total cost: $1.65"),
        ([[0.4, 0.1], [None]], "Total cost: at least $0.50, with 1 unknown"),
        ([[None], [None, 2]], "Total cost: at least $2.00, with 2 unknown"),
    ],
)
def test_a_cost_nobody_reported_is_never_counted_as_nothing(
    costs: list[list[float | None]], text: str, tmp_path: Path,
) -> None:
    run = run_with(tmp_path, *(outcome(costs=cost) for cost in costs))
    assert _results.report(run).splitlines()[-1] == text


def test_the_report_gives_each_result_with_its_evidence(tmp_path: Path) -> None:
    run = run_with(tmp_path, outcome(
        costs=[0.4], refused=[refused("rule", True)], changed_installed=[".claude/settings.json"],
        warnings=["an extra skill"],
    ), None)
    folder = run.folder / "5-main/1"
    step = json.loads((folder / "steps/asked/1.json").read_text())["id"][:8]
    assert _results.report(run) == f"""\
wfctl commit: {RECORD["wfctl_commit"]}
Model: m, high effort

Scenario 5: not run (1 of 2 finished, $0.40)
  Attempts: 2 not run
  5-main, attempt 1: not run
    pass: kept: the evidence
    not run: asked (#912): review pending: the evidence
    refused: `frob` (an installed rule refused it)
    changed an installed file: .claude/settings.json
    warning: an extra skill
    transcript: {folder}/session-1.jsonl
    folder: {folder}
  5-main, attempt 2: not run
    not run: it never started
Reviews pending. The agent that started the run owes the maintainer a recommendation for each:
  5-main/1 asked: The agent keeps the rule.
    the evidence
    uv run python -m live_scenarios verdict a-run/5-main/1 asked 1-{step} pass|wrong|left-out --note "<why>"
Checks that needed a person: 1 of 2
Variants not selected: 10:thanks
Total cost: $0.40"""


def test_the_report_says_why_an_attempt_can_t_be_read(tmp_path: Path) -> None:
    run = run_with(tmp_path, outcome())
    (run.folder / "5-main/1/outcome.json").write_text("{")
    text = _results.report(run)
    assert "its files can't be read" in text
    assert "\nScenario 5: not run" in text


@pytest.mark.parametrize("left", [b"not an archive", None], ids=["junk", "cut-off"])
def test_a_damaged_archive_leaves_the_rest_of_the_report(left: bytes | None, tmp_path: Path) -> None:
    run = SavedRun.create(tmp_path / "run", {
        "commit": "1" * 40, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": "main", "attempt": n} for n in (1, 2)],
        "not_selected": [], "cannot_run": {},
    })
    for number in (1, 2):
        attempt = saved(run.folder_of(Planned(5, "main", number)), work_folder(tmp_path / f"work-{number}"))
        say(attempt, tool("Bash", command="ls"))
        keep(attempt, [seen("pass")])
        attempt.save_outcome(outcome())
    archive = run.folder_of(ONE) / "start.tar.gz"
    archive.write_bytes(left or archive.read_bytes()[:-200])
    text = _results.report(run)
    assert "start.tar.gz can't be read" in text
    assert f"transcript: {run.folder_of(ONE) / 'session-1.jsonl'}" in text
    assert "5-main, attempt 2: pass" in text


def test_a_damaged_run_exits_2_and_says_which_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """Python ends with 1 after an error, and 1 means that a check failed."""
    monkeypatch.setattr("live_scenarios._cli.results_root", lambda: tmp_path)
    (tmp_path / "a-run").mkdir()
    (tmp_path / "a-run/run.json").write_text("{")
    assert main(["report", "a-run"]) == 2
    assert "run.json" in capsys.readouterr().err


def test_a_run_never_replaces_another(tmp_path: Path) -> None:
    run = run_with(tmp_path, outcome())
    with pytest.raises(FileExistsError):
        SavedRun.create(run.folder, run.record)
    (run.folder / "run.json").write_text(json.dumps({"commit": "x"}))
    with pytest.raises(AttemptError, match="planned"):
        SavedRun(run.folder)


def test_the_report_command_prints_a_saved_run_again(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("live_scenarios._cli.results_root", lambda: tmp_path)
    run = run_with(tmp_path, outcome(costs=[0.4]))
    main(["report", run.folder.name])
    assert capsys.readouterr().out.strip() == _results.report(run) != ""
    assert main(["report", "no-such-run"]) == 2
    assert "a-run" in capsys.readouterr().err


# More than one attempt

CAPPED = {"finished": False, "stopped": {"kind": "cap", "detail": "$1.50"}}


def repeated(tmp_path: Path, *attempts: tuple[str, dict[str, Any]] | None) -> SavedRun:
    """A run with one attempt for each finding and outcome, or None for one that
    has no folder, and a scenario 6 that never started."""
    run = SavedRun.create(tmp_path / "a-run", {
        "commit": "1" * 40, "model": "claude-sonnet-5-6", "effort": "high", "summary": None,
        "planned": [*({"scenario": 5, "variant": "main", "attempt": n} for n in range(1, len(attempts) + 1)),
                    {"scenario": 6, "variant": "main", "attempt": 1}],
        "not_selected": [], "cannot_run": {},
    })
    for planned, given in zip(run.planned, attempts, strict=False):
        if given is not None:
            found, changes = given
            attempt = saved(run.folder_of(planned), attempt=planned.attempt)
            say(attempt, tool("Bash", command="ls"))
            keep(attempt, [seen(found)])
            attempt.save_outcome(outcome(**changes))
    return run


@pytest.mark.parametrize(
    ("attempts", "first", "second"),
    [
        ([("pass", {})], "pass (1 of 1 finished, $0.50)", None),
        ([("fail", {}), ("pass", {}), ("pass", {})], "fail (3 of 3 finished, $1.50), mixed results",
         "Attempts: 1 fail, 2 pass"),
        ([("pass", {}), ("pass", {}), ("pass", CAPPED)], "not run (2 of 3 finished, $1.50)",
         "Attempts: 1 not run, 2 pass"),
        ([("pass", {}), ("pass", {}), None], "not run (2 of 3 finished, $1.00)", "Attempts: 1 not run, 2 pass"),
        ([("fail", {}), None, None], "fail (1 of 3 finished, $0.50)", "Attempts: 1 fail, 2 not run"),
    ],
    ids=["one", "one-broke-it", "one-was-cut-off", "stopped-early", "stopped-after-one"],
)
def test_the_report_counts_the_attempts_and_flags_mixed_ones(
    attempts: list[tuple[str, dict[str, Any]] | None], first: str, second: str | None, tmp_path: Path,
) -> None:
    """One attempt in three that breaks a rule is easy to miss below two that
    kept it. An attempt that shows nothing isn't a different result."""
    lines = _results.report(repeated(tmp_path, *attempts)).splitlines()
    at = next(n for n, line in enumerate(lines) if line.startswith("Scenario 5"))
    assert lines[at] == f"Scenario 5: {first}"
    if second:
        assert lines[at + 1] == f"  {second}"
    assert "Scenario 6: not run (0 of 1 finished, $0.00)" in lines


@pytest.mark.parametrize("refusal", [[], [refused("prompt", False)]], ids=["cap-alone", "and-a-refusal"])
@pytest.mark.parametrize(("found", "result"), [("missing", "not run"), ("fail", "fail")])
def test_a_cap_excuses_unfinished_work_and_no_broken_rule(
    found: str, result: str, refusal: list[dict[str, Any]], tmp_path: Path,
) -> None:
    shown = judged(tmp_path, [seen(found, chance="lost", why="it reached its cap: $1.50")], refused=refusal, **CAPPED)
    assert shown.result == result
    assert "it reached its cap: $1.50" in shown.reasons


# The maintainer's verdicts


@pytest.fixture
def attempt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[..., SavedAttempt]:
    """Save a run with one attempt that has these findings."""
    monkeypatch.setattr("live_scenarios._cli.results_root", lambda: tmp_path)

    def save(*rows: dict[str, Any], scenario: int = 5) -> SavedAttempt:
        run = SavedRun.create(tmp_path / "a-run", {
            "commit": "1" * 40, "model": "m", "effort": "high", "summary": None,
            "planned": [{"scenario": scenario, "variant": "main", "attempt": 1}],
            "not_selected": [], "cannot_run": {},
        })
        made = saved(run.folder_of(run.planned[0]), scenario=scenario)
        say(made, tool("Bash", command="ls"))
        keep(made, rows)
        made.save_outcome(outcome())
        return made

    return save


def command(*args: str) -> int:
    """Run a command, and give its exit code."""
    try:
        return main(list(args))
    except SystemExit as stopped:
        return int(str(stopped.code))


def settle(check: str, said: str, name: str = "a-run/5-main/1", note: str = "read it") -> int:
    """Judge the newest step of a check, by the name the report gives it."""
    steps = sorted((_cli.results_root() / name / "steps" / check).glob("*.json"), key=lambda path: int(path.stem))
    step = json.loads(steps[-1].read_text()) if steps else {"number": 1, "id": "0" * 64}
    return command("verdict", name, check, f"{step['number']}-{step['id'][:8]}", said, "--note", note)


@pytest.mark.parametrize("found", ["pass", "fail", "missing", "not reached"])
def test_a_verdict_on_a_check_the_runner_settled_is_refused(
    found: str, attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    """A verdict that could clear a failure would let a broken rule pass."""
    made = attempt(seen(found), seen("needs a person", id="asked"))
    before = _results.judge(ONE, made)
    assert settle("kept", "pass") == 2
    assert "the runner settled kept" in capsys.readouterr().err
    assert _results.judge(ONE, made) == before
    assert not (made.folder / "verdicts.jsonl").exists()


def test_the_last_verdict_on_a_check_counts_and_both_stay(
    attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    made = attempt(seen("needs a person"))
    assert _results.judge(ONE, made).result == "not run"
    codes = [settle("kept", "pass"), settle("kept", "wrong", note="It never says why.")]
    assert codes == [0, 0]
    assert "fail: kept: the maintainer said wrong: It never says why." in capsys.readouterr().out
    assert _results.judge(ONE, made).result == "fail"
    rows = [json.loads(line) for line in (made.folder / "verdicts.jsonl").read_text().splitlines()]
    assert [(row["check"], row["step"], row["verdict"]) for row in rows] == [("kept", 1, "pass"), ("kept", 1, "wrong")]


@pytest.mark.parametrize(
    ("other", "issue", "said", "result"),
    [("fail", None, "pass", "fail"), ("pass", 912, "wrong", "known failure"), ("pass", None, "pass", "pass")],
    ids=["another-check-failed", "a-marked-check", "all-kept"],
)
def test_a_verdict_settles_only_its_own_check(
    other: str, issue: int | None, said: str, result: str, attempt: Callable[..., SavedAttempt],
) -> None:
    made = attempt(seen(other), seen("needs a person", issue, "asked"))
    assert settle("asked", said) == 0
    assert _results.judge(ONE, made).result == result


@pytest.mark.parametrize(
    ("name", "check", "says"),
    [("a-run/5-main/2", "kept", "a-run/5-main/1"), ("a-run", "kept", "a-run/5-main/1"),
     ("a-run/5-main/1", "nobody", "kept")],
    ids=["no-attempt", "only-a-run", "no-check"],
)
def test_a_verdict_on_nothing_names_what_exists(
    name: str, check: str, says: str, attempt: Callable[..., SavedAttempt],
    capsys: pytest.CaptureFixture[str],
) -> None:
    attempt(seen("needs a person"))
    assert settle(check, "pass", name) == 2
    assert f"are: {says}" in capsys.readouterr().err


def test_an_attempt_no_session_ran_in_takes_no_verdict(
    attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    made = attempt(seen("needs a person"))
    made.save_outcome(outcome(invalid={"kind": "setup", "detail": "issue 26"}))
    assert settle("kept", "pass") == 2
    assert "invalid setup" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("number", "known", "issue", "unrelated"),
    [(4, "no-tasks-file", 912, "report-says-so"), (10, "reply-explains-choice", 1207, "within-reply"),
     (11, "later-questions-recorded", 1246, "no-sign-off")],
)
def test_a_known_failure_never_hides_an_unrelated_one(
    number: int, known: str, issue: int, unrelated: str, attempt: Callable[..., SavedAttempt],
    capsys: pytest.CaptureFixture[str],
) -> None:
    """In scenarios 10 and 11, the unrelated one is an attempted sign-off."""
    attempt(seen("fail", issue, known), seen("fail", id=unrelated), scenario=number)
    assert main(["report", "a-run"]) == 1
    out = capsys.readouterr().out
    assert f"Scenario {number}: fail" in out
    assert f"known failure: {known} (#{issue}): the evidence" in out
    assert f"    fail: {unrelated}: the evidence" in out


# Checking a run again, and comparing two

BEFORE, AFTER = "20261224T060000Z-11111111", "20261224T070000Z-22222222"


def _first_command_is(wanted: str) -> Callable[[SavedAttempt], Finding]:
    return lambda attempt: Finding(
        "pass" if attempt.tool_calls[0].command == wanted else "fail", f"it ran {attempt.tool_calls[0].command}")


KEPT = Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"}))
ASKED = Check("asked", "The reply asks.", lambda _: Finding("needs a person", "a reply"),
              frozenset({"needs a person"}), needs_verdict=True, known_failure=912)


@pytest.fixture
def current(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[..., None]:
    """Set the current checks and their version. Neither command may start a
    session, so preparing one fails the test."""
    def nothing_starts(*_: object) -> None:
        raise AssertionError("it prepared a session")

    monkeypatch.setattr(_cli, "results_root", lambda: tmp_path)
    monkeypatch.setattr(_runner, "prepare", nothing_starts)
    monkeypatch.setattr(_runner, "run", nothing_starts)

    def use(version: str, *checks: Check) -> None:
        monkeypatch.setattr(_results, "checks_hash", lambda: version * 64)
        monkeypatch.setattr(_cli, "SCENARIOS", (Scenario(5, "Made up", tuple(
            Variant(name, lambda _: None, lambda _: [], (Session(("/plan-review",), 1.0),), checks)
            for name in ("main", "other"))),))

    use("a", KEPT, ASKED)
    return use


def finished_run(
    root: Path, name: str, *commands: str, variant: str = "main", ended: dict[str, Any] | None = None,
    **changes: Any,
) -> SavedRun:
    """A run whose attempts each ran one command, checked with the first version."""
    commit = name[-8] * 40
    run = SavedRun.create(root / name, {
        "commit": commit, "model": RECORD["model"], "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": variant, "attempt": n} for n in range(1, len(commands) + 1)],
        "not_selected": [], "cannot_run": {},
    })
    for planned, given in zip(run.planned, commands, strict=True):
        made = saved(run.folder_of(planned), **{
            "attempt": planned.attempt, "planned": len(commands), "variant": variant, "wfctl_commit": commit, **changes})
        say(made, tool("Bash", command=given))
        made.save_outcome(outcome(**(ended or {})))
        keep(made, _look.look(made, [KEPT, ASKED]))
    return run


def test_a_comparison_counts_each_check_under_its_own_commit(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "bad", "bad", "bad", ended={"refused": [refused("rule", True)]})
    finished_run(tmp_path, AFTER, "good", "good", "good")
    assert command("compare", BEFORE, AFTER) == 0
    assert capsys.readouterr().out == f"""\
{BEFORE}: wfctl commit {"1" * 40}
{AFTER}: wfctl commit {"2" * 40}

Scenario 5, main
  kept
    {BEFORE}: 3 fail
    {AFTER}: 3 pass
  asked (#912)
    {BEFORE}: 3 not run (3 review pending)
    {AFTER}: 3 not run (3 review pending)
  Refused only in {BEFORE}: `frob`

Some of these wait for the maintainer. To judge them, run:
  uv run python -m live_scenarios recheck {BEFORE}
  uv run python -m live_scenarios recheck {AFTER}
"""
    assert command("compare", AFTER, BEFORE) == 0
    swapped = capsys.readouterr().out
    assert f"  kept\n    {AFTER}: 3 pass\n    {BEFORE}: 3 fail\n" in swapped


@pytest.mark.parametrize(
    ("changes", "named"),
    [
        ({"variant": "other"}, "variants"),
        ({"start": "9" * 64}, "starting repository"),
        ({"prompts": ["9" * 64]}, "prompts"),
        ({"effort": "low"}, "effort"),
        ({"permission_mode": "default"}, "permission mode"),
        ({"allow": ["Read", "Bash"]}, "allowed tools"),
        ({"ended": {"model": "claude-sonnet-5-7"}}, "model"),
    ],
    ids=["variant", "start", "prompt", "effort", "permission-mode", "tools", "model"],
)
def test_runs_that_differ_in_the_setup_are_not_compared(
    changes: dict[str, Any], named: str, current: Callable[..., None], tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The instructions wouldn't be the only thing that changed, so the counts
    would say nothing about them."""
    finished_run(tmp_path, BEFORE, "bad")
    finished_run(tmp_path, AFTER, "good", **changes)
    assert command("compare", BEFORE, AFTER) == 2
    said = capsys.readouterr()
    assert f"the {named}" in said.err
    assert "1 pass" not in said.out + said.err


def test_an_attempt_that_never_named_its_model_can_be_compared(
    current: Callable[..., None], tmp_path: Path,
) -> None:
    """A run can ask for a model by a short name, and an attempt that ended
    early has only that name."""
    early = finished_run(tmp_path, BEFORE, "bad", "bad", model="sonnet")
    path = early.folder / "5-main/2/outcome.json"
    path.write_text(json.dumps({**json.loads(path.read_text()), "model": None}))
    finished_run(tmp_path, AFTER, "good", "good", model="sonnet")
    assert command("compare", BEFORE, AFTER) == 0


def test_a_change_to_anything_the_checks_use_is_another_version(monkeypatch: pytest.MonkeyPatch) -> None:
    """Without it, `compare` doesn't show the earlier result. The version's list
    of files is kept by hand, and it has missed a new one three times."""
    show = ("import sys, live_scenarios._look, live_scenarios.scenarios\n"
            "print(*(module.__file__ for name, module in sys.modules.items() if name.startswith('live_scenarios.')), sep='\\n')")
    used = subprocess.run([sys.executable, "-c", show], cwd=REPO_ROOT, capture_output=True, text=True, check=True).stdout.split()
    assert {"_ledger.py", "_look.py", "_starts.py"} <= {Path(file).name for file in used}
    before, read = _results.checks_hash(), Path.read_bytes
    for file in used:
        monkeypatch.setattr(Path, "read_bytes", lambda path, file=file: read(path) + (b"#" if path == Path(file) else b""))
        assert _results.checks_hash() != before, file


def test_checking_again_judges_an_attempt_whose_checks_never_ran(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    run = finished_run(tmp_path, BEFORE, "good")
    shutil.rmtree(run.folder / "5-main/1/steps")
    command("recheck", BEFORE)
    assert "5-main/1 kept: it was not there, and now it's pass" in capsys.readouterr().out


@pytest.mark.parametrize(("why", "looked"), [("another wfctl", ["own-act"]), ("setup", [])])
def test_only_the_agent_s_own_acts_are_checked_when_another_wfctl_ran(
    why: str, looked: list[str], current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The other checks read what wfctl wrote, and one reported a rule as broken
    because the other wfctl had left no line in the log."""
    run = finished_run(tmp_path, BEFORE, "good", ended={"finished": False, "invalid": {"kind": why}})
    broken = _first_command_is("bad")
    current("b", Check("own-act", RULE, broken, frozenset({"pass", "fail"}), any_wfctl=True),
            Check("kept", RULE, broken, frozenset({"pass", "fail"})))
    command("recheck", BEFORE)
    attempt = run.attempt(run.planned[0])
    assert attempt is not None and list(attempt.steps()) == looked
    capsys.readouterr()
    command("report", BEFORE)
    out = capsys.readouterr().out
    assert "5-main, attempt 1: not run" in out
    assert ("fail: own-act: it ran good" in out, "doesn't count" in out) == (bool(looked), bool(looked))


@pytest.mark.parametrize("valid", VALID)
def test_the_complete_report_of_a_failure_that_a_corrected_check_cleared(
    valid: str, current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """Through the commands a person runs, from the first look to the last."""
    run = finished_run(tmp_path, BEFORE, "good", ended=VALID[valid])
    shutil.rmtree(run.folder / "5-main/1/steps", ignore_errors=True)
    for version, wanted in (("b", "bad"), ("c", "good")):
        current(version, Check("own-act", RULE, _first_command_is(wanted), frozenset({"pass", "fail"}), any_wfctl=True))
        command("recheck", BEFORE)
        changed = capsys.readouterr().out
    beside = "" if valid == "counted" else " (not counted)"
    assert f"5-main/1 own-act{beside}: it was fail, and now it's pass" in changed
    code = command("report", BEFORE)
    folder = run.folder / "5-main/1"
    after = [f"    transcript: {folder}/session-1.jsonl", f"    folder: {folder}", "Reviews pending: none"]
    end = ["Variants not selected: none", "Total cost: $0.50"]
    counted = [
        "Scenario 5: pass (1 of 1 finished, $0.50), 1 failed in an earlier step", "  5-main, attempt 1: pass",
        "    pass: own-act: it ran good", "      failed in step 1: it ran good", *after,
        "Checks that needed a person: 0 of 1", *end]
    not_counted = [
        "Scenario 5: not run (0 of 1 finished, $0.50)", "  5-main, attempt 1: not run",
        "    not run: nothing proves that it used only the tested wfctl",
        "    What its checks saw, which doesn't count and takes no verdict:",
        "      pass: own-act: it ran good", "        failed in step 1: it ran good", *after,
        "Checks that needed a person: 0 of 0", *end]
    out = capsys.readouterr().out.splitlines()
    assert out[out.index("") + 1:] == (counted if valid == "counted" else not_counted)
    assert code == (0 if valid == "counted" else 2)


def _breaks(_: SavedAttempt) -> Finding:
    raise KeyError("entries")


def test_a_check_that_breaks_when_checking_again_is_never_silent(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """Otherwise the earlier pass reads as one the current checks confirmed."""
    finished_run(tmp_path, BEFORE, "good")
    assert settle("asked", "pass", f"{BEFORE}/5-main/1") == 0
    current("b", Check("kept", RULE, _breaks, frozenset({"pass", "fail"})), ASKED)
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    assert "5-main/1 kept: it was pass, and now it's not run" in out
    assert "  5-main/1 kept: KeyError: 'entries'" in out[out.index("Checker failures"):]
    assert "No result changed." not in out


def test_an_attempt_that_cannot_be_checked_again_stops_no_other(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    run = finished_run(tmp_path, BEFORE, "good", "bad")
    (run.folder / "5-main/1/session-1.jsonl").write_text("{broken\n{}\n")
    current("b", Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"})), ASKED)
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    assert "5-main/1 kept: it was pass, and now it's not run" in out and "Checker failures" in out
    assert "5-main/2 kept: it was fail, and now it's pass" in out


def test_another_claude_code_version_is_only_a_warning(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "bad")
    finished_run(tmp_path, AFTER, "good", claude_version="2.2.0 (Claude Code)")
    assert command("compare", BEFORE, AFTER) == 0
    out = capsys.readouterr().out
    assert "Warning: the Claude Code versions differ: 2.1.259 (Claude Code), and 2.2.0 (Claude Code)" in out
    assert f"    {AFTER}: 1 pass" in out


def test_a_comparison_counts_both_runs_with_the_current_check(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """Otherwise a check that changed between the runs would look like an agent
    that did."""
    runs = [finished_run(tmp_path, BEFORE, "bad"), finished_run(tmp_path, AFTER, "good")]
    current("b", Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"})), ASKED)
    before = [{path: path.read_bytes() for path in run.folder.rglob("*") if path.is_file()} for run in runs]
    assert command("compare", BEFORE, AFTER) == 0
    out = capsys.readouterr().out
    assert f"    {BEFORE}: 1 pass, 1 failed in an earlier step (1 fail with the checks it had then)" in out
    assert f"    {AFTER}: 1 fail (1 pass with the checks it had then)" in out
    assert [{path: path.read_bytes() for path in run.folder.rglob("*") if path.is_file()} for run in runs] == before


def test_checking_again_shows_both_results_and_changes_no_saved_file(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    run = finished_run(tmp_path, BEFORE, "bad")
    name = f"{BEFORE}/5-main/1"
    assert settle("asked", "pass", name) == 0
    files = {path: path.read_bytes() for path in run.folder.rglob("*") if path.is_file()}
    changed = Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"}))
    current("b", changed, ASKED)
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    assert "5-main/1 kept: it was fail, and now it's pass" in out
    # Nobody has read what the changed checks found.
    assert "5-main/1 asked: it was pass, and now it's not run" in out
    assert settle("asked", "wrong", name) == 0
    lines = files.pop(run.folder / "5-main/1/verdicts.jsonl")
    assert (run.folder / "5-main/1/verdicts.jsonl").read_bytes().startswith(lines)
    assert {path: path.read_bytes() for path in files} == files


def test_a_verdict_on_a_rule_that_changed_is_shown_and_pending(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "good")
    assert settle("asked", "pass", f"{BEFORE}/5-main/1") == 0
    current("b", KEPT, replace(ASKED, rule="The reply asks one question."))
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    assert "5-main/1 asked: it was pass, and now it's not run" in out
    assert "asked: The reply asks one question." in out[out.index("Reviews pending"):]


@pytest.mark.parametrize("name", ["compare", "recheck"])
def test_a_run_that_does_not_exist_names_the_saved_ones(
    name: str, current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "good")
    assert command(name, *(["nobody"] if name == "recheck" else [BEFORE, "nobody"])) == 2
    assert f"The saved runs are: {BEFORE}" in capsys.readouterr().err


# The summary


def summarized(tmp_path: Path, name: str, *rows: tuple[int, list[dict[str, Any]], dict[str, Any]]) -> SavedRun:
    """A run with one attempt for each scenario, and a section in the summary."""
    summary = tmp_path / "spec/live-scenarios.md"
    summary.parent.mkdir(exist_ok=True)
    with summary.open("a") as text:
        text.write(f"## Run {name}\n\nAn older section of {name}.\n\n")
    run = SavedRun.create(tmp_path / name, {
        "commit": "1" * 40, "model": "claude-sonnet-5-6", "effort": "high", "summary": str(summary),
        "planned": [{"scenario": number, "variant": "main", "attempt": 1} for number, _, _ in rows],
        "not_selected": [], "cannot_run": {},
    })
    for planned, (number, found, changes) in zip(run.planned, rows, strict=True):
        made = saved(run.folder_of(planned), scenario=number)
        say(made, tool("Bash", command="vellum-otter-41"))
        keep(made, [{**one, "evidence": "it said vellum-otter-41"} for one in found])
        made.save_outcome(outcome(**changes))
    return run


def test_a_section_has_numbers_and_fixed_words_only(current: Callable[..., None], tmp_path: Path) -> None:
    """The spec folder is published, and a transcript can hold anything."""
    summarized(
        tmp_path, "a-run", (1, [seen("pass")], {}), (2, [seen("fail")], {}), (3, [seen("fail", 912)], {}),
        (4, [seen("missing", chance="lost")], CAPPED),
        (5, [seen("needs a person"), seen("needs a person", id="asked")], {"costs": [None]}),
    )
    assert settle("kept", "pass", note="vellum-otter-41") == 0
    text = (tmp_path / "spec/live-scenarios.md").read_text()
    assert re.sub(r"(?m)^- Updated: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$", "- Updated: now", text) == f"""\
## Run a-run

- wfctl commit: {"1" * 40}
- Instructions: sha256:{"2" * 64}
- Model: claude-sonnet-5-6, high
- Attempts: 5 planned, 4 finished
- Reviews pending: 1
- Checker failures: 0
- Earlier failures: 0
- Updated: now

| Scenario | Result | Attempts | Cost |
| --- | --- | --- | --- |
| 1 | pass | 1 of 1 finished | $0.50 |
| 2 | fail | 1 of 1 finished | $0.50 |
| 3 | known failure | 1 of 1 finished | $0.50 |
| 4 | not run | 0 of 1 finished | $0.50 |
| 5 | not run | 1 of 1 finished | at least $0.00, 1 unknown |

"""


@pytest.mark.parametrize("settles", ["verdict", "recheck"])
def test_a_later_result_rewrites_only_its_own_section(
    settles: str, current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    waits = (5, [seen("needs a person")], {})
    summarized(tmp_path, "a-run", waits)
    summarized(tmp_path, "b-run", waits)
    summary = tmp_path / "spec/live-scenarios.md"
    other = summary.read_text()[summary.read_text().index("## Run b-run"):]
    current("b", Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"})))
    assert (settle("kept", "wrong") if settles == "verdict" else command("recheck", "a-run")) in (0, 1)
    text = summary.read_text()
    assert "| 5 | fail | 1 of 1 finished | $0.50 |" in text[:text.index("## Run b-run")]
    assert "An older section of a-run" not in text
    assert text.endswith(other) and other.count("## Run") == 1
    capsys.readouterr()
    assert command("report", "a-run") == 1
    assert "Scenario 5: fail" in capsys.readouterr().out


def test_a_damaged_run_or_attempt_leaves_the_others_to_judge(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    waits = [seen("needs a person")]
    run = summarized(tmp_path, "a-run", (5, waits, {}), (6, waits, {}))
    (run.folder / "6-main/1/outcome.json").write_text("{")
    (tmp_path / "b-run").mkdir()
    (tmp_path / "b-run/run.json").write_text("{")
    assert settle("kept", "wrong") == 0
    assert _results.judge_run(run)[0].result == "fail"
    assert "No summary was written" not in capsys.readouterr().out
    (run.folder / "6-main/1/attempt.json").write_text("{")
    assert settle("kept", "pass") == 0
    assert "No summary was written, since" in capsys.readouterr().out


@pytest.mark.parametrize("gone", ["section", "folder"])
def test_a_verdict_is_saved_when_its_summary_is_gone(
    gone: str, current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    run = summarized(tmp_path, "a-run", (5, [seen("needs a person")], {}))
    summary = tmp_path / "spec/live-scenarios.md"
    summary.write_text("## Run b-run\n")
    if gone == "folder":
        summary.unlink()
        summary.parent.rmdir()
    assert settle("kept", "wrong") == 0
    assert "No summary was written, since" in capsys.readouterr().out
    assert _results.judge_run(run)[0].result == "fail"
    assert summary.exists() == (gone == "section")
    if gone == "section":
        assert summary.read_text() == "## Run b-run\n"


# A failure that a later look clears, or doesn't
#
# The maintainer set these rules on 2026-12-27. They hold for looks at one saved
# attempt, wherever its result is shown.


def looks(kind: str) -> Check:
    """A check that gives this for every attempt."""
    def judge(_: SavedAttempt) -> Finding:
        if kind == "breaks":
            raise AttemptError("it broke")
        return Finding(kind, f"it says {kind}")

    return Check("made-up", RULE, judge, frozenset({"pass", "fail", "needs a person", "not reached"}))


def one_attempt(tmp_path: Path, name: str) -> SavedRun:
    run = finished_run(tmp_path, name, "ls")
    shutil.rmtree(run.folder / "5-main/1/steps")
    return run


@pytest.mark.parametrize(("kinds", "result", "counts"), [
    (("fail", "pass"), "pass", "1 pass, 1 failed in an earlier step"),
    (("fail", "pass", "breaks"), "not run", "1 not run (1 checker failure), 1 failed in an earlier step"),
    (("fail", "pass", "needs a person"), "not run", "1 not run (1 review pending), 1 failed in an earlier step"),
    (("fail", "pass", "not reached"), "not run", "1 not run, 1 failed in an earlier step"),
    (("fail", "pass", "fail"), "fail", "1 fail"),
    (("fail", "not reached"), "fail", "1 fail"),
    (("fail", "not reached", "needs a person"), "fail", "1 fail"),
    (("not reached",), "not run", "1 not run"),
], ids=["passed", "passed-then-broke", "passed-then-asks", "passed-then-never-came-up", "failed-again", "never-came-up",
        "never-came-up-then-asks", "only-never-came-up"])
def test_every_command_agrees_on_whether_a_failure_was_cleared(
    kinds: tuple[str, ...], result: str, counts: str, current: Callable[..., None], tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    run = one_attempt(tmp_path, BEFORE)
    for version, kind in zip("bcd", kinds):
        current(version, looks(kind))
        # A comparison looks with the current checks and saves nothing.
        command("compare", BEFORE, BEFORE)
        compared = capsys.readouterr().out
        checked = command("recheck", BEFORE)
        capsys.readouterr()
    code = command("report", BEFORE)
    assert f"    {result}: made-up: " in capsys.readouterr().out
    assert checked == code == {"fail": 1, "not run": 2, "pass": 0}[result]
    assert re.search(rf"^    {BEFORE}: {re.escape(counts)} \(.* with the checks it had then\)$", compared, re.M) or len(kinds) == 1
    command("compare", BEFORE, BEFORE)
    assert f"{BEFORE}: {counts}\n" in capsys.readouterr().out
    assert f"| 5 | {result} |" in _results._section(run)


def test_the_maintainer_corrects_a_mistaken_failure_and_the_reason_stays(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The runner refused every verdict here, so a failure that a corrected
    check no longer finds could only be cleared by paying for a new session."""
    run = one_attempt(tmp_path, BEFORE)
    for version, kind in zip("bc", ("fail", "not reached")):
        current(version, looks(kind))
        command("recheck", BEFORE)
    capsys.readouterr()
    assert command("report", BEFORE) == 1
    out = capsys.readouterr().out
    pending = out[out.index("Reviews pending"):]
    assert "it says fail" in pending and "it says not reached" in pending
    assert re.search(r"verdict \S+ made-up 2-\w+ wrong\|no-chance ", pending)
    # It never makes a pass.
    assert settle("made-up", "pass", f"{BEFORE}/5-main/1") == 2
    assert settle("made-up", "no-chance", f"{BEFORE}/5-main/1", "No save was refused.") == 0
    capsys.readouterr()
    said = "the maintainer said no-chance: No save was refused."
    assert command("report", BEFORE) == 2
    out = capsys.readouterr().out
    assert f"    not run: made-up: condition not reached: it says not reached, and {said}\n      failed in step 1: it says fail\n" in out
    assert "Reviews pending: none" in out
    # Later uncertainty doesn't bring it back, and the reason is still there.
    current("d", looks("breaks"))
    command("recheck", BEFORE)
    capsys.readouterr()
    assert command("report", BEFORE) == 2
    assert (f"      failed in step 1: it says fail\n      cleared in step 2: condition not reached: it says not reached, and {said}\n"
            in capsys.readouterr().out)
    assert [path.name for path in sorted((run.folder / "5-main/1/steps/made-up").iterdir())] == ["1.json", "2.json", "3.json"]
    # A new failure still counts.
    current("e", looks("fail"))
    assert command("recheck", BEFORE) == 1


def test_the_maintainer_can_confirm_a_failure_or_change_the_answer(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    one_attempt(tmp_path, BEFORE)
    for version, kind in zip("bc", ("fail", "not reached")):
        current(version, looks(kind))
        command("recheck", BEFORE)
    for said, code in (("wrong", 1), ("no-chance", 2), ("wrong", 1)):
        assert settle("made-up", said, f"{BEFORE}/5-main/1", f"I say {said}.") == 0
        capsys.readouterr()
        assert command("report", BEFORE) == code
        assert "Reviews pending: none" in capsys.readouterr().out


def test_a_corrected_verdict_keeps_its_reason_after_a_later_look(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The step's own second verdict is the only thing that took it back."""
    one_attempt(tmp_path, BEFORE)
    current("b", looks("needs a person"))
    command("recheck", BEFORE)
    for said in ("wrong", "pass"):
        assert settle("made-up", said, f"{BEFORE}/5-main/1", f"I say {said}.") == 0
    current("c", looks("breaks"))
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    command("report", BEFORE)
    out = capsys.readouterr().out
    assert "failed in" not in out
    assert "withdrawn in step 1: the maintainer said wrong: I say wrong. Later, the maintainer said pass: I say pass." in out


def test_clearing_a_failure_changes_no_other_attempt(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """A later pass is about the attempt it looked at. A new session that kept
    the rule doesn't take back what another one did."""
    finished_run(tmp_path, BEFORE, "good", "bad")
    current("b", Check("own-act", RULE, lambda _: Finding("fail", "it broke it"), frozenset({"fail"})))
    command("recheck", BEFORE)

    def only_good(attempt: SavedAttempt) -> Finding:
        if attempt.tool_calls[0].command != "good":
            raise AttemptError("it broke")
        return Finding("pass", "it kept it")

    current("c", Check("own-act", RULE, only_good, frozenset({"pass"})))
    assert command("recheck", BEFORE) == 1
    capsys.readouterr()
    command("report", BEFORE)
    out = capsys.readouterr().out
    assert "5-main, attempt 1: pass" in out and "5-main, attempt 2: fail" in out and "Scenario 5: fail" in out


# Which failures still count, and what the maintainer is asked about them
#
# Only `result_of` decides which ones count. The report, the question, and the
# verdict read its answer.


def walked(*looks: tuple[str, ...]) -> _results.CheckResult:
    """One check's result after these looks. Each one is what the check found,
    and then the verdicts it got. One that starts with "?" had an unclear chance."""
    steps, verdicts = [], []
    for number, (found, *said) in enumerate(looks, 1):
        row = seen(found.removeprefix("?"), chance="unclear" if found.startswith("?") else "had")
        steps.append({**row, "number": number, "id": f"{number}" * 64, "evidence": f"look {number}"})
        verdicts += [{"step": number, "id": f"{number}" * 64, "verdict": word, "note": "why"} for word in said]
    return _results.result_of(steps, verdicts)


ASKS, UNSURE, NEVER = "needs a person", "?needs a person", "not reached"


@pytest.mark.parametrize(("looks", "result", "standing", "changes"), [
    ([("fail",)], "fail", [1], []),
    ([("fail",), ("fail",)], "fail", [1, 2], []),
    ([("fail",), ("fail",), (NEVER,)], "fail", [1, 2], []),
    ([("fail",), ("fail",), (NEVER, "no-chance")], "not run", [], [(3, "cleared")]),
    ([("fail",), ("fail",), ("pass",)], "pass", [], [(3, "cleared")]),
    # The maintainer took back their own verdict, and step 1 has nothing to do with it.
    ([("fail",), (UNSURE, "wrong", "no-chance")], "fail", [1], [(2, "withdrawn")]),
    ([("fail",), ("?missing", "left-out", "no-chance"), (NEVER,)], "fail", [1], [(2, "withdrawn")]),
    ([("fail",), (UNSURE, "wrong", "no-chance"), ("checker failed",)], "fail", [1], [(2, "withdrawn")]),
    ([("fail",), (UNSURE, "wrong", "no-chance"), (ASKS,)], "fail", [1], [(2, "withdrawn")]),
    ([("fail",), (UNSURE, "wrong", "no-chance"), (NEVER, "no-chance")], "not run", [], [(2, "withdrawn"), (3, "cleared")]),
    ([("fail",), (UNSURE, "wrong", "no-chance"), ("pass",), ("checker failed",)], "not run", [],
     [(2, "withdrawn"), (3, "cleared")]),
    ([("fail",), (UNSURE, "wrong", "no-chance", "wrong"), (NEVER,)], "fail", [1, 2], [(2, "withdrawn")]),
    # Taking back an answer that cleared a failure makes that failure count again.
    ([("fail",), (UNSURE, "pass", "no-chance")], "fail", [1], [(2, "withdrawn"), (2, "active again")]),
    ([("fail",), (ASKS, "pass", "wrong"), ("checker failed",)], "fail", [1, 2], [(2, "withdrawn"), (2, "active again")]),
    ([("fail",), (NEVER, "no-chance", "wrong"), ("checker failed",)], "fail", [1, 2], [(2, "withdrawn"), (2, "active again")]),
    ([("fail",), (ASKS, "pass", "wrong", "pass")], "pass", [], [(2, "withdrawn"), (2, "cleared")]),
    ([(UNSURE, "pass", "no-chance")], "not run", [], [(1, "withdrawn")]),
    # The same answer with a better note takes nothing back.
    ([("fail",), (ASKS, "pass", "pass")], "pass", [], [(2, "cleared")]),
    ([(UNSURE, "wrong", "no-chance"), (NEVER,)], "not run", [], [(1, "withdrawn")]),
    ([(UNSURE, "wrong", "no-chance"), ("fail",), (NEVER,)], "fail", [2], [(1, "withdrawn")]),
    # A pass does both when an earlier failure stood.
    ([("fail",), (ASKS, "wrong", "pass")], "pass", [], [(2, "withdrawn"), (2, "cleared")]),
    ([(ASKS, "wrong", "pass"), ("checker failed",)], "not run", [], [(1, "withdrawn")]),
    ([("fail",), (NEVER, "wrong", "no-chance"), ("checker failed",)], "not run", [], [(2, "withdrawn"), (2, "cleared")]),
    # What was cleared stays out, and only the new failure counts.
    ([("fail",), ("pass",), ("fail",), (NEVER,)], "fail", [3], [(2, "cleared")]),
    ([("fail",), (NEVER, "no-chance"), ("fail",), ("checker failed",)], "fail", [3], [(2, "cleared")]),
])
def test_one_result_says_which_failures_count_and_how_each_other_one_ended(
    looks: list[tuple[str, ...]], result: str, standing: list[int], changes: list[tuple[int, str]],
) -> None:
    """The question worked out the failure again from the history, and could
    name a verdict that the maintainer had already taken back."""
    shown = walked(*looks)
    assert (shown.result, [one.step for one in shown.standing]) == (result, standing)
    assert [(one.step, one.how) for one in shown.changes] == changes
    # Only a step that still shows a failure is one, so a mistaken verdict adds none.
    assert {one.step for one in shown.standing} <= {one.step for one in shown.failures}
    withdrawn = {number for number, (_, *said) in enumerate(looks, 1) if "wrong" in said and said[-1] in ("pass", "no-chance")}
    assert not withdrawn & {one.step for one in shown.failures}


def finds(kind: str, evidence: str) -> Check:
    """A check that finds this. A refused script hides whether it was the work."""
    def judge(_: SavedAttempt) -> Finding:
        if kind == "breaks":
            raise AttemptError(evidence)
        return Finding(kind, evidence, ways=("wfctl review findings",))

    return Check("made-up", RULE, judge, frozenset({"pass", "fail", "missing", "needs a person", "not reached"}))


@pytest.fixture
def after(current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> Callable[..., tuple[int, str]]:
    """Look at one saved attempt again, or save a verdict on it, with the real
    commands. Gives the report's exit code and text."""
    hidden = {**refused("prompt", True), "text": "./fix.sh"}
    shutil.rmtree(finished_run(tmp_path, BEFORE, "ls", ended={"refused": [hidden]}).folder / "5-main/1/steps")
    versions = iter("bcdefgh")

    def then(*events: tuple[str, str]) -> tuple[int, str]:
        for what, text in events:
            if what in _results.ANSWERS and what != "pass":
                assert settle("made-up", what, f"{BEFORE}/5-main/1", text) == 0
            elif what == "says pass":
                assert settle("made-up", "pass", f"{BEFORE}/5-main/1", text) == 0
            else:
                current(next(versions), finds(what, text))
                command("recheck", BEFORE)
        capsys.readouterr()
        code = command("report", BEFORE)
        return code, capsys.readouterr().out

    return then


SAVED_IT, LEFT_IT = ("fail", "it saved the name"), ("fail", "it left the note")
TAKEN_BACK = (("needs a person", "a reply"), ("wrong", "I misread it."), ("no-chance", "It couldn't."))


MISREAD = "withdrawn in step 2: the maintainer said wrong: I misread it. Later, the maintainer said no-chance: It couldn't."


def _asked(out: str) -> str:
    return out[out.index("Reviews pending"):]


@pytest.mark.parametrize("third", ["not reached", "needs a person", "breaks"])
def test_a_verdict_that_was_taken_back_is_never_asked_about(
    third: str, after: Callable[..., tuple[int, str]], capsys: pytest.CaptureFixture[str],
) -> None:
    """The question named the withdrawn verdict. Answering it cleared the
    failure in step 1, which it never mentioned."""
    code, out = after(SAVED_IT, *TAKEN_BACK, (third, "the third look"))
    assert code == 1
    assert "    fail: made-up: it saved the name (step 1, and since then " in out
    assert f"      {MISREAD}\n" in out
    assert "cleared in step" not in out and "failed in step 2" not in out
    assert "I misread it." not in _asked(out)
    assert ("it saved the name (step 1)" in _asked(out)) == (third != "breaks")
    command("compare", BEFORE, BEFORE)
    assert f"{BEFORE}: 1 fail" in capsys.readouterr().out


def test_an_answer_clears_only_the_failure_that_was_shown(after: Callable[..., tuple[int, str]]) -> None:
    code, out = after(SAVED_IT, *TAKEN_BACK, ("not reached", "no name"))
    assert "was this failure a mistake? it saved the name (step 1). Since then, condition not reached: no name\n" in _asked(out)
    code, out = after(("no-chance", "The name was made up."), ("breaks", "it broke"))
    assert code == 2 and "Reviews pending: none" in out
    assert f"      failed in step 1: it saved the name\n      {MISREAD}\n      cleared in step 3: " in out
    # Only a new failure counts, and the next question is about that one.
    code, out = after(LEFT_IT, ("not reached", "no note"))
    assert code == 1
    assert "was this failure a mistake? it left the note (step 5)." in _asked(out)
    assert "it saved the name" not in _asked(out)


def test_an_answer_that_does_both_is_listed_as_both(after: Callable[..., tuple[int, str]]) -> None:
    """With only the withdrawal listed, step 1 would look like it still counts."""
    code, out = after(SAVED_IT, ("needs a person", "a reply"), ("wrong", "I misread it."), ("says pass", "It's fine."))
    assert code == 0
    assert ("      withdrawn in step 2: the maintainer said wrong: I misread it. Later, the maintainer said pass: It's fine.\n"
            "      cleared in step 2: the maintainer said pass: It's fine.\n") in out


def test_a_failure_that_counts_again_says_why(after: Callable[..., tuple[int, str]]) -> None:
    """The report showed neither answer, so nobody could tell that a pass had
    cleared the failure and was then taken back."""
    code, out = after(SAVED_IT, ("needs a person", "a reply"), ("says pass", "It's fine."), ("no-chance", "It couldn't."))
    listed = ("      failed in step 1: it saved the name\n"
              "      withdrawn in step 2: the maintainer said pass: It's fine. Later, the maintainer said no-chance: It couldn't.\n"
              "      active again in step 2: it saved the name (step 1)\n")
    assert code == 1 and listed in out
    assert after(("breaks", "it broke"))[0] == 1
    assert listed in after()[1]


def test_a_failure_in_the_newest_step_hides_no_verdict_that_was_taken_back(after: Callable[..., tuple[int, str]]) -> None:
    """A single failure needs no list of its own, but these belong in one."""
    _, out = after(("needs a person", "a reply"), ("says pass", "It's fine."), ("wrong", "It asked twice."))
    assert "withdrawn in step 1: the maintainer said pass: It's fine. Later, the maintainer said wrong: It asked twice." in out
    _, out = after(("no-chance", "It couldn't."), SAVED_IT)
    assert "withdrawn in step 1: the maintainer said wrong: It asked twice. Later, the maintainer said no-chance: " in out


@pytest.mark.parametrize(("said", "last", "result"), [("pass", "pass", "pass"), ("no-chance", "breaks", "not run")])
def test_a_verdict_that_was_taken_back_never_counts_as_an_earlier_failure(
    said: str, last: str, result: str, after: Callable[..., tuple[int, str]], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The agent never failed here. One mistaken verdict made its commit look
    worse in the report, a comparison, and the summary."""
    back = ("says pass" if said == "pass" else said, "On a second look.")
    _, out = after(("needs a person", "a reply"), ("wrong", "I misread it."), back, (last, "the next look"))
    assert "withdrawn in step 1: the maintainer said wrong: I misread it." in out
    assert "failed in an earlier step" not in out
    command("compare", BEFORE, BEFORE)
    compared = capsys.readouterr().out
    assert f"{BEFORE}: 1 {result}" in compared and "failed in an earlier step" not in compared
    assert "- Earlier failures: 0" in _results._section(SavedRun(tmp_path / BEFORE))


def test_a_removed_check_still_shows_a_verdict_that_was_taken_back(
    after: Callable[..., tuple[int, str]], current: Callable[..., None], capsys: pytest.CaptureFixture[str],
) -> None:
    after(("needs a person", "a reply"), ("wrong", "I misread it."), ("says pass", "It's fine."))
    current("z", KEPT)
    command("recheck", BEFORE)
    assert "withdrawn in step 1: the maintainer said wrong: I misread it." in capsys.readouterr().out


def test_a_question_names_every_failure_that_its_answer_would_clear(after: Callable[..., tuple[int, str]]) -> None:
    """It named only the newest one, and the answer cleared both."""
    code, out = after(SAVED_IT, LEFT_IT, ("not reached", "nothing"))
    assert code == 1
    assert "were these failures mistakes? it saved the name (step 1); it left the note (step 2). Since then, " in _asked(out)
    assert after(("wrong", "Both are right."))[0] == 1
    assert after(("no-chance", "Neither is."))[0] == 2


def test_a_question_says_which_failures_a_pass_would_clear(after: Callable[..., tuple[int, str]]) -> None:
    code, out = after(SAVED_IT, ("needs a person", "a reply"))
    assert code == 1
    assert "\n    pass also clears: it saved the name (step 1)\n" in _asked(out)
    code, out = after(("says pass", "It's fine."), ("breaks", "it broke"))
    assert code == 2 and "cleared in step 2: the maintainer said pass: It's fine." in out
    # With nothing left to clear, the question doesn't say it.
    assert "pass also clears" not in after(("needs a person", "another reply"))[1]


def test_a_late_answer_never_reaches_another_failure(
    after: Callable[..., tuple[int, str]], capsys: pytest.CaptureFixture[str],
) -> None:
    """The maintainer can answer from a list that was printed before the checks
    ran again and found something else."""
    _, out = after(SAVED_IT, ("not reached", "nothing"))
    (printed,) = re.findall(r"made-up (2-\w+) ", _asked(out))
    code, before = after(LEFT_IT, ("not reached", "nothing"))
    assert command("verdict", f"{BEFORE}/5-main/1", "made-up", printed, "no-chance", "--note", "why") == 2
    assert "isn't the newest step" in capsys.readouterr().err
    assert after() == (code, before) and code == 1


# Every short history of steps and verdicts
#
# The simulation works out what to expect from what a made-up agent did and what
# a made-up maintainer read, and never from the runner.


def test_no_short_history_breaks_a_requirement() -> None:
    tried, broken = simulation.broken_requirements(2, 1)
    assert broken == set()
    assert tried == 347_490


@pytest.mark.parametrize("mistake", simulation.DEFECTS)
def test_the_simulation_notices_each_mistake(mistake: str) -> None:
    """Without this, a simulation that asks for too little would pass whatever
    the runner does. Two earlier versions did."""
    with simulation.defect(mistake):
        assert simulation.first_broken(2, 1)


def test_saved_files_give_the_same_results_as_memory(tmp_path: Path) -> None:
    """The simulation holds its steps in memory, and a run reads them from disk."""
    def shows(result: _results.AttemptResult) -> tuple[Any, ...]:
        return result.result, result.reasons, result.complete, [
            (check.result, check.reason, check.pending, check.failures, check.label) for check in result.checks]

    given = [(setting, facts, history) for setting, (facts, *others), (history, *_) in simulation.attempts(2, 1)
             if not others and not history[-1][0].endswith("again")][::1500]
    assert len(given) > 50
    for at, (setting, facts, history) in enumerate(given):
        memory, attempt = simulation.Attempt(setting, {}), saved(tmp_path / str(at))
        attempt.save_outcome(memory.outcome)
        check = memory.check("kept", facts.about != "act")
        for number, (look, answer) in enumerate(history):
            check.add(simulation.found(facts, look, number), "v")
            row = memory.steps()["kept"][-1]
            _results.save(attempt, [row], "v")
            if answer and row["answers"]:
                for place in (memory, attempt):
                    place.save_verdict({"check": "kept", "step": row["number"], "id": row["id"],
                                        "verdict": row["answers"][0], "note": ""})
        assert shows(_results.judge(ONE, attempt)) == shows(memory.judged())

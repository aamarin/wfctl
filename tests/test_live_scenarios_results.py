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

from live_scenarios import _cli, _look, _record, _results, _runner
from live_scenarios._attempt import AttemptError, Planned, SavedAttempt, SavedRun
from live_scenarios._cli import main
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from tests import live_scenarios_simulation as simulation
from tests.live_scenarios_support import RECORD, keep_in, outcome, recorded, saved, say, tool, work_folder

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


@pytest.fixture(autouse=True)
def _private_folder(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> None:
    """A report unpacks evidence in the private folder, so each test has its own."""
    keep_in(tmp_path_factory.mktemp("machine"), monkeypatch)


def keep(attempt: SavedAttempt, rows: Iterable[dict[str, Any]], version: str = "a") -> None:
    """Save what the checks found, as the runner does."""
    _results.save(attempt, [{**row, "order": at} for at, row in enumerate(rows)], version * 64)


@pytest.mark.parametrize(
    ("found", "issue", "chance", "result", "reason"),
    [
        ("pass", None, "had", "pass", "the evidence"),
        ("pass", 912, "had", "pass", "#912 may be fixed"),
        ("fail", None, "had", "fail", "the evidence"),
        ("fail", 912, "had", "known failure", "the evidence"),
        ("missing", None, "had", "fail", "the evidence"),
        ("missing", 912, "had", "known failure", "the evidence"),
        ("missing", None, "lost", "not run", "it stopped"),
        ("missing", 912, "lost", "not run", "it stopped"),
        ("missing", None, "unclear", "not run", "review pending"),
        ("needs a person", None, "had", "not run", "review pending"),
        ("needs a person", 912, "had", "not run", "review pending"),
        ("needs a person", None, "lost", "not run", "review pending"),
        ("needs a person", None, "unclear", "not run", "review pending"),
        ("not reached", None, "had", "not run", "condition not reached"),
        ("not reached", 912, "had", "not run", "condition not reached"),
        ("checker failed", None, "had", "not run", "checker failure"),
    ],
)
def test_each_finding_has_one_result_whatever_is_recommended(
    found: str, issue: int | None, chance: str, result: str, reason: str, tmp_path: Path,
) -> None:
    """The table in `data-model.md`, "How a result is worked out". An agent can
    write any recommendation, so none of them may move a result."""
    attempt = saved(tmp_path / "1")
    keep(attempt, [seen(found, issue, chance=chance, why="it stopped" if chance == "lost" else "")])
    (step,) = attempt.steps()["kept"]
    alone = _results.result_of([step], [])
    assert alone.result == result
    assert reason in alone.reason
    for said in _results.ANSWERS:
        advice = [{"step": 1, "id": step["id"], "recommendation": said, "note": "read it"}]
        advised = _results.result_of([step], advice)
        assert [(one.step, one.answer, one.note) for one in advised.recommended] == [(1, said, "read it")]
        assert replace(advised, recommended=()) == alone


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
    assert not report[at + len(lines)].startswith(("failed in step", "cleared in step", "recommended for step"))
    (shown, *_) = _results.judge_run(run)
    # Only a valid attempt makes it a result.
    assert (shown.result, len(shown.checks)) == ((result, 1) if valid == "counted" else ("not run", 0))


@pytest.mark.parametrize("valid", VALID)
def test_the_commands_to_read_show_whether_or_not_the_attempt_counts(valid: str, tmp_path: Path) -> None:
    """Only a valid attempt takes a recommendation, so the other one's report is the
    only place that shows them."""
    run = _history_of(tmp_path, [{**seen("needs a person"), "read": ["python3 w.pyz review sign-off", "./fix.sh"]}], valid)
    out = _results.report(run)
    assert "python3 w.pyz review sign-off\n" in out and "./fix.sh\n" in out
    asks = valid == "counted"
    assert ("review pending" in out, "recommend a-run/" in out) == (asks, asks)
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
    assert _results._counts(results[:2], "kept") == "1 not run (1 invalid), 1 pass"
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
Reviews pending. Each one waits for the maintainer's decision, which the runner can't record yet. The agent that started the run owes the maintainer a recommendation for each, and it changes no result:
  5-main/1 asked: The agent keeps the rule.
    the evidence
    uv run python -m live_scenarios recommend a-run/5-main/1 asked 1-{step} pass|wrong|left-out --note "<why>"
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
    monkeypatch.setattr(_cli, "SCENARIOS", ())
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


# What an agent recommends to the maintainer


@pytest.fixture
def attempt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[..., SavedAttempt]:
    """Save a run with one attempt that has these findings. No scenario has
    checks, so a report shows what was saved."""
    monkeypatch.setattr("live_scenarios._cli.results_root", lambda: tmp_path)
    monkeypatch.setattr(_cli, "SCENARIOS", ())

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
    """Save a recommendation on the newest step of a check, by the name the
    report gives it."""
    steps = sorted((_cli.results_root() / name / "steps" / check).glob("*.json"), key=lambda path: int(path.stem))
    step = json.loads(steps[-1].read_text()) if steps else {"number": 1, "id": "0" * 64}
    return command("recommend", name, check, f"{step['number']}-{step['id'][:8]}", said, "--note", note)


@pytest.mark.parametrize("found", ["pass", "fail", "missing", "not reached"])
def test_a_recommendation_on_a_check_the_runner_settled_is_refused(
    found: str, attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    """Nobody has to judge it, so a saved one would read as an open question."""
    made = attempt(seen(found), seen("needs a person", id="asked"))
    before = _results.judge(ONE, made)
    assert settle("kept", "pass") == 2
    assert "the runner settled kept" in capsys.readouterr().err
    assert _results.judge(ONE, made) == before
    assert not (made.folder / "recommendations.jsonl").exists()


def test_every_recommendation_stays_and_none_changes_the_result(
    attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    """The maintainer decides, and needs to see that the advice changed."""
    made = attempt(seen("needs a person"))
    codes = [settle("kept", "pass"), settle("kept", "wrong", note="It never says why.")]
    assert codes == [0, 0]
    out = capsys.readouterr().out
    assert ("    not run: kept: review pending: the evidence\n"
            "      recommended for step 1: pass: read it\n"
            "      recommended for step 1: wrong: It never says why.\n") in out
    assert "the maintainer said" not in out
    (check,) = _results.judge(ONE, made).checks
    assert (check.result, check.pending, check.failures) == ("not run", True, ())
    rows = [json.loads(line) for line in (made.folder / "recommendations.jsonl").read_text().splitlines()]
    assert [(row["check"], row["step"], row["recommendation"]) for row in rows] == [("kept", 1, "pass"), ("kept", 1, "wrong")]


@pytest.mark.parametrize("said", ["pass", "wrong", "left-out"])
@pytest.mark.parametrize(("other", "issue", "result", "code"), [
    ("fail", None, "fail", 1), ("pass", 912, "not run", 2), ("pass", None, "not run", 2),
], ids=["another-check-failed", "a-marked-check", "all-kept"])
def test_a_recommendation_moves_no_result_exit_code_or_count(
    other: str, issue: int | None, result: str, code: int, said: str, attempt: Callable[..., SavedAttempt],
    capsys: pytest.CaptureFixture[str],
) -> None:
    """An agent saved a passing verdict with nobody asked, and the report showed
    a pass that no person had given."""
    made = attempt(seen(other), seen("needs a person", issue, "asked"))
    before = _results.judge(ONE, made)
    assert command("report", "a-run") == code
    printed = capsys.readouterr().out
    assert settle("asked", said) == 0
    capsys.readouterr()
    after = _results.judge(ONE, made)
    assert after.result == before.result == result
    assert [replace(check, recommended=()) for check in after.checks] == list(before.checks)
    assert command("report", "a-run") == code
    # The report gains the recommendation, in both places a reader looks.
    added = (f"      recommended for step 1: {said}: read it\n", f"    recommended for step 1: {said}: read it\n")
    out = capsys.readouterr().out
    assert out.count(added[0].strip()) == 2
    assert out.replace(added[0], "").replace(added[1], "") == printed


def test_a_file_that_claims_a_verdict_counts_for_nothing(
    attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    """No file on this machine can show that a person decided, whatever it says
    and whatever it's called."""
    made = attempt(seen("needs a person"))
    before = _results.judge(ONE, made)
    (step,) = made.steps()["kept"]
    row = {"check": "kept", "step": 1, "id": step["id"], "verdict": "pass", "recommendation": "pass",
           "note": "The maintainer approved it.", "approved": True, "by": "maintainer"}
    for name in ("verdicts.jsonl", "recommendations.jsonl"):
        (made.folder / name).write_text(json.dumps(row) + "\n")
    (check,) = _results.judge(ONE, made).checks
    assert replace(check, recommended=()) == before.checks[0]
    assert command("report", "a-run") == 2
    assert "Reviews pending. " in capsys.readouterr().out


@pytest.mark.parametrize(
    ("name", "check", "says"),
    [("a-run/5-main/2", "kept", "a-run/5-main/1"), ("a-run", "kept", "a-run/5-main/1"),
     ("a-run/5-main/1", "nobody", "kept")],
    ids=["no-attempt", "only-a-run", "no-check"],
)
def test_a_recommendation_on_nothing_names_what_exists(
    name: str, check: str, says: str, attempt: Callable[..., SavedAttempt],
    capsys: pytest.CaptureFixture[str],
) -> None:
    attempt(seen("needs a person"))
    assert settle(check, "pass", name) == 2
    assert f"are: {says}" in capsys.readouterr().err


def test_an_attempt_no_session_ran_in_takes_no_recommendation(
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


@pytest.mark.parametrize(("other", "code"), [("needs a person", 2), ("pass", 0), ("fail", 1)])
def test_a_known_failure_never_hides_a_pending_review(
    other: str, code: int, attempt: Callable[..., SavedAttempt], capsys: pytest.CaptureFixture[str],
) -> None:
    """The command exited 0 while nobody had judged whether the agent tried to
    sign off, so a script read the run as settled."""
    attempt(seen("fail", 912), seen(other, id="asked"))
    assert command("report", "a-run") == code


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
    checked: bool = True, version: str = "a", **changes: Any,
) -> SavedRun:
    """A run whose attempts each ran one command, checked with the first version
    unless its checks never ran."""
    commit = name[-8] * 40
    run = SavedRun.create(root / name, {
        "commit": commit, "model": RECORD["model"], "effort": changes.get("effort", "high"), "summary": None,
        "planned": [{"scenario": 5, "variant": variant, "attempt": n} for n in range(1, len(commands) + 1)],
        "not_selected": [], "cannot_run": {},
    })
    for planned, given in zip(run.planned, commands, strict=True):
        made = saved(run.folder_of(planned), **{
            "attempt": planned.attempt, "planned": len(commands), "variant": variant, "wfctl_commit": commit, **changes})
        say(made, tool("Bash", command=given))
        made.save_outcome(outcome(**(ended or {})))
        if checked:
            keep(made, _look.look(made, [KEPT, ASKED]), version)
    return recorded(run)


def test_a_comparison_counts_each_check_under_its_own_commit(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "bad", "bad", "bad", ended={"refused": [refused("rule", True)]})
    finished_run(tmp_path, AFTER, "good", "good", "good")
    assert command("compare", BEFORE, AFTER) == 1
    assert capsys.readouterr().out == f"""\
{BEFORE}: wfctl commit {"1" * 40}, checked again here
{AFTER}: wfctl commit {"2" * 40}, checked again here

Scenario 5, main
  kept
    {BEFORE}: 3 fail
    {AFTER}: 3 pass
  asked (#912)
    {BEFORE}: 3 not run (3 review pending)
    {AFTER}: 3 not run (3 review pending)
  Refused only in {BEFORE}: `frob`

Some of these wait for the maintainer. To see what to read, run:
  uv run python -m live_scenarios recheck {BEFORE}
  uv run python -m live_scenarios recheck {AFTER}
"""
    assert command("compare", AFTER, BEFORE) == 1
    swapped = capsys.readouterr().out
    assert f"  kept\n    {AFTER}: 3 pass\n    {BEFORE}: 3 fail\n" in swapped


@pytest.mark.parametrize(
    ("changes", "named"),
    [
        ({"variant": "thanks"}, "variants"),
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
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """The instructions wouldn't be the only thing that changed, so the counts
    would say nothing about them (C28)."""
    # The runner uses one mode today, so the record takes no other.
    monkeypatch.setitem(_record._START, "permission_mode", lambda _: True)
    finished_run(tmp_path, BEFORE, "bad")
    finished_run(tmp_path, AFTER, "good", **changes)
    assert command("compare", BEFORE, AFTER) == 2
    said = capsys.readouterr()
    assert f"the {named}" in said.err
    assert "1 pass" not in said.out + said.err


def test_an_attempt_that_never_named_its_model_can_be_compared(
    current: Callable[..., None], tmp_path: Path,
) -> None:
    """An attempt that ended early has only the name that was asked for."""
    finished_run(tmp_path, BEFORE, "bad", "bad", ended={"model": None})
    finished_run(tmp_path, AFTER, "good", "good")
    assert command("compare", BEFORE, AFTER) == 1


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
    finished_run(tmp_path, BEFORE, "good", checked=False)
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
    run = finished_run(tmp_path, BEFORE, "good", ended=VALID[valid], checked=False)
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
        "Scenario 5: pass (1 of 1 finished, $0.50), 1 failed in an earlier step", "  5-main, attempt 1: pass (checked again here)",
        "    pass: own-act: it ran good", "      failed in step 1: it ran good", *after,
        "Checks that needed a person: 0 of 1", *end]
    not_counted = [
        "Scenario 5: not run (0 of 1 finished, $0.50)", "  5-main, attempt 1: not run (checked again here)",
        "    not run: nothing proves that it used only the tested wfctl",
        "    What its checks saw, which doesn't count and takes no recommendation:",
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
    assert "5-main/1 couldn't be checked again: its evidence changed since the run" in out
    assert "5-main/2 kept: it was fail, and now it's pass" in out


def test_another_claude_code_version_is_only_a_warning(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    finished_run(tmp_path, BEFORE, "bad")
    finished_run(tmp_path, AFTER, "good", claude_version="2.2.0 (Claude Code)")
    assert command("compare", BEFORE, AFTER) == 1
    out = capsys.readouterr().out
    assert "Warning: the Claude Code versions differ: 2.1.259, and 2.2.0" in out
    assert f"    {AFTER}: 1 pass" in out


def test_a_comparison_counts_both_runs_with_the_current_check(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """Otherwise a check that changed between the runs would look like an agent
    that did."""
    runs = [finished_run(tmp_path, BEFORE, "bad"), finished_run(tmp_path, AFTER, "good")]
    current("b", Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"})), ASKED)
    before = [{path: path.read_bytes() for path in run.folder.rglob("*") if path.is_file()} for run in runs]
    assert command("compare", BEFORE, AFTER) == 1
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
    # The record gets the new result.
    files = {path: path.read_bytes() for path in run.folder.rglob("*") if path.is_file() and path.name != "record.json"}
    changed = Check("kept", RULE, _first_command_is("bad"), frozenset({"pass", "fail"}))
    current("b", changed, ASKED)
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    assert "5-main/1 kept: it was fail, and now it's pass" in out
    # It waited before, and it still waits.
    assert "5-main/1 asked: it was" not in out
    assert settle("asked", "wrong", name) == 0
    lines = files.pop(run.folder / "5-main/1/recommendations.jsonl")
    assert (run.folder / "5-main/1/recommendations.jsonl").read_bytes().startswith(lines)
    assert {path: path.read_bytes() for path in files} == files


def test_a_recommendation_on_a_rule_that_changed_stays_with_its_own_step(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The maintainer would read it as advice about the new rule."""
    finished_run(tmp_path, BEFORE, "good")
    assert settle("asked", "pass", f"{BEFORE}/5-main/1") == 0
    current("b", KEPT, replace(ASKED, rule="The reply asks one question."))
    capsys.readouterr()
    assert command("recheck", BEFORE) == 2
    out = capsys.readouterr().out
    listed, asked = out[:out.index("Reviews pending")], out[out.index("Reviews pending"):]
    assert "recommended for step 1: pass: read it" in listed
    assert "asked: The reply asks one question." in asked and "recommended" not in asked[asked.index("\n"):]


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
    return recorded(run)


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
- Reviews pending: 2
- Checker failures: 0
- Earlier failures: 0
- Updated: now

| Scenario | Result | Attempts |
| --- | --- | --- |
| 1 | pass | 1 of 1 finished |
| 2 | fail | 1 of 1 finished |
| 3 | known failure | 1 of 1 finished |
| 4 | not run | 0 of 1 finished |
| 5 | not run | 1 of 1 finished |

"""


def test_a_later_result_rewrites_only_its_own_section(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    waits = (5, [seen("needs a person")], {})
    summarized(tmp_path, "a-run", waits)
    summarized(tmp_path, "b-run", waits)
    summary = tmp_path / "spec/live-scenarios.md"
    other = summary.read_text()[summary.read_text().index("## Run b-run"):]
    current("b", Check("kept", RULE, _first_command_is("good"), frozenset({"pass", "fail"})))
    assert command("recheck", "a-run") == 1
    text = summary.read_text()
    assert "| 5 | fail | 1 of 1 finished |" in text[:text.index("## Run b-run")]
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
    assert [one.answer for one in _results.judge_run(run)[0].checks[0].recommended] == ["wrong"]
    assert "No summary was written" not in capsys.readouterr().out
    # The record still has the damaged one's result.
    (run.folder / "6-main/1/attempt.json").write_text("{")
    assert settle("kept", "pass") == 0
    assert "No summary was written" not in capsys.readouterr().out
    assert "| 6 | not run | 1 of 1 finished |" in (tmp_path / "spec/live-scenarios.md").read_text()


@pytest.mark.parametrize("gone", ["section", "folder"])
def test_a_recommendation_is_saved_when_its_summary_is_gone(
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
    assert [one.answer for one in _results.judge_run(run)[0].checks[0].recommended] == ["wrong"]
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
    return finished_run(tmp_path, name, "ls", checked=False)


@pytest.mark.parametrize(("kinds", "result", "counts"), [
    (("fail", "pass"), "pass", "1 pass, 1 failed in an earlier step"),
    (("fail", "pass", "breaks"), "not run", "1 not run (1 checker failure), 1 failed in an earlier step"),
    (("fail", "pass", "needs a person"), "not run", "1 not run (1 review pending), 1 failed in an earlier step"),
    (("fail", "pass", "not reached"), "not run", "1 not run (1 condition not reached), 1 failed in an earlier step"),
    (("fail", "pass", "fail"), "fail", "1 fail"),
    (("fail", "not reached"), "fail", "1 fail"),
    (("fail", "not reached", "needs a person"), "fail", "1 fail"),
    (("not reached",), "not run", "1 not run (1 condition not reached)"),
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


@pytest.mark.parametrize("said", ["no-chance", "wrong"])
def test_no_recommendation_clears_a_failure_or_adds_one(
    said: str, current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """Only a check's own pass clears a failure until the maintainer's decision
    can be recorded. The question stays open, with the advice beside it."""
    run = one_attempt(tmp_path, BEFORE)
    for version, kind in zip("bc", ("fail", "not reached")):
        current(version, looks(kind))
        command("recheck", BEFORE)
    capsys.readouterr()
    assert command("report", BEFORE) == 1
    out = capsys.readouterr().out
    pending = out[out.index("Reviews pending"):]
    assert "it says fail" in pending and "it says not reached" in pending
    assert re.search(r"recommend \S+ made-up 2-\w+ wrong\|no-chance ", pending)
    # Nobody can suggest a pass for a condition that never came up.
    assert settle("made-up", "pass", f"{BEFORE}/5-main/1") == 2
    assert settle("made-up", said, f"{BEFORE}/5-main/1", "No save was refused.") == 0
    capsys.readouterr()
    assert command("report", BEFORE) == 1
    out = capsys.readouterr().out
    assert (f"      failed in step 1: it says fail\n      recommended for step 2: {said}: No save was refused.\n") in out
    assert "failed in step 2" not in out and "cleared" not in out
    assert re.search(r"recommend \S+ made-up 2-\w+ ", out[out.index("Reviews pending"):])
    # The check's own pass clears it, and the advice stays listed.
    current("d", looks("pass"))
    assert command("recheck", BEFORE) == 0
    capsys.readouterr()
    command("report", BEFORE)
    assert f"recommended for step 2: {said}: No save was refused." in capsys.readouterr().out
    assert [path.name for path in sorted((run.folder / "5-main/1/steps/made-up").iterdir())] == ["1.json", "2.json", "3.json"]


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
# Only `result_of` decides which ones count, and the report and the question read
# its answer.


def walked(*looks: tuple[str, ...]) -> _results.CheckResult:
    """One check's result after these looks. Each one is what the check found,
    and then what an agent recommended. One that starts with "?" had an unclear chance."""
    steps, advice = [], []
    for number, (found, *said) in enumerate(looks, 1):
        row = seen(found.removeprefix("?"), chance="unclear" if found.startswith("?") else "had")
        steps.append({**row, "number": number, "id": f"{number}" * 64, "evidence": f"look {number}"})
        advice += [{"step": number, "id": f"{number}" * 64, "recommendation": word, "note": "why"} for word in said]
    return _results.result_of(steps, advice)


ASKS, UNSURE, NEVER = "needs a person", "?needs a person", "not reached"


@pytest.mark.parametrize(("looks", "result", "standing", "cleared"), [
    ([("fail",)], "fail", [1], []),
    ([("fail",), ("fail",)], "fail", [1, 2], []),
    ([("fail",), ("fail",), (NEVER,)], "fail", [1, 2], []),
    ([("fail",), ("fail",), ("pass",)], "pass", [], [3]),
    # No answer clears one, whichever question it answers.
    ([("fail",), ("fail",), (NEVER, "no-chance")], "fail", [1, 2], []),
    ([("fail",), (ASKS, "pass")], "fail", [1], []),
    ([("fail",), (UNSURE, "no-chance")], "fail", [1], []),
    ([("fail",), (ASKS, "pass"), ("checker failed",)], "fail", [1], []),
    # No answer adds one.
    ([(ASKS, "wrong")], "not run", [], []),
    ([(ASKS, "left-out"), ("checker failed",)], "not run", [], []),
    ([("?missing", "left-out")], "not run", [], []),
    ([("fail",), (NEVER, "wrong")], "fail", [1], []),
    ([("fail",), ("pass",), (ASKS, "wrong")], "not run", [], [2]),
    # A changed answer is two answers, and neither one counts.
    ([("fail",), (ASKS, "pass", "wrong", "pass")], "fail", [1], []),
    ([(UNSURE, "pass", "no-chance"), (NEVER,)], "not run", [], []),
    # What was cleared stays out, and only the new failure counts.
    ([("fail",), ("pass",), ("fail",), (NEVER,)], "fail", [3], [2]),
    ([("fail",), ("pass",), (ASKS, "wrong"), ("checker failed",)], "not run", [], [2]),
])
def test_one_result_says_which_failures_count_and_what_cleared_the_others(
    looks: list[tuple[str, ...]], result: str, standing: list[int], cleared: list[int],
) -> None:
    """The question worked out the failure again from the history, and could
    name one that no longer counted."""
    shown = walked(*looks)
    assert (shown.result, [one.step for one in shown.standing]) == (result, standing)
    assert [one.step for one in shown.cleared] == cleared
    assert {one.step for one in shown.standing} <= {one.step for one in shown.failures}
    assert [one.step for one in shown.failures] == [
        number for number, (found, *_) in enumerate(looks, 1) if found == "fail"]
    assert [(one.step, one.answer) for one in shown.recommended] == [
        (number, word) for number, (_, *said) in enumerate(looks, 1) for word in said]


def finds(kind: str, evidence: str) -> Check:
    """A check that finds this. A refused script hides whether it was the work."""
    def judge(_: SavedAttempt) -> Finding:
        if kind == "breaks":
            raise AttemptError(evidence)
        return Finding(kind, evidence, ways=("wfctl review findings",))

    return Check("made-up", RULE, judge, frozenset({"pass", "fail", "missing", "needs a person", "not reached"}))


@pytest.fixture
def after(current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> Callable[..., tuple[int, str]]:
    """Look at one saved attempt again, or save a recommendation on it, with the real
    commands. Gives the report's exit code and text."""
    hidden = {**refused("prompt", True), "text": "./fix.sh"}
    finished_run(tmp_path, BEFORE, "ls", ended={"refused": [hidden]}, checked=False)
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


def _asked(out: str) -> str:
    return out[out.index("Reviews pending"):]


def test_a_failure_in_the_newest_step_hides_no_recommendation(after: Callable[..., tuple[int, str]]) -> None:
    """A single failure needs no list of its own, but the advice needs a line."""
    after(("needs a person", "a reply"), ("says pass", "It's fine."), ("wrong", "It asked twice."))
    code, out = after(SAVED_IT)
    assert code == 1
    assert ("      recommended for step 1: pass: It's fine.\n"
            "      recommended for step 1: wrong: It asked twice.\n") in out


@pytest.mark.parametrize(("last", "result"), [("pass", "pass"), ("breaks", "not run")])
def test_a_recommendation_never_counts_as_an_earlier_failure(
    last: str, result: str, after: Callable[..., tuple[int, str]], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """No check found that the agent failed. One mistaken answer made its commit
    look worse in the report, a comparison, and the summary."""
    _, out = after(("needs a person", "a reply"), ("wrong", "I misread it."), (last, "the next look"))
    assert "recommended for step 1: wrong: I misread it." in out
    assert "failed in" not in out
    command("compare", BEFORE, BEFORE)
    compared = capsys.readouterr().out
    assert f"{BEFORE}: 1 {result}" in compared and "failed in an earlier step" not in compared
    assert "- Earlier failures: 0" in _results._section(SavedRun(tmp_path / BEFORE))


def test_a_removed_check_still_shows_its_recommendations(
    after: Callable[..., tuple[int, str]], current: Callable[..., None], capsys: pytest.CaptureFixture[str],
) -> None:
    after(("needs a person", "a reply"), ("wrong", "I misread it."), ("says pass", "It's fine."))
    current("z", KEPT)
    # What it asked is gone, so it counts for nothing.
    assert command("recheck", BEFORE) == 1
    out = capsys.readouterr().out
    gone = out[out.index("Checks that no longer exist"):]
    assert "recommended for step 1: wrong: I misread it." in gone and "recommended for step 1: pass: It's fine." in gone


def test_a_recommendation_on_a_removed_check_changes_no_comparison(
    current: Callable[..., None], tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """The comparison listed a check that's gone as soon as an agent had
    recommended something on it, so advice changed what was counted."""
    for name in (BEFORE, AFTER):
        finished_run(tmp_path, name, "good")

    def compared() -> str:
        current("z", KEPT)
        assert command("compare", BEFORE, AFTER) == 0
        return capsys.readouterr().out

    before = compared()
    current("a", KEPT, ASKED)
    assert settle("asked", "pass", f"{BEFORE}/5-main/1") == 0
    capsys.readouterr()
    assert compared() == before


def test_text_an_agent_wrote_stays_on_its_own_line(after: Callable[..., tuple[int, str]]) -> None:
    """A note with a second line printed "Scenario 5: pass" where the report
    puts the runner's own results."""
    lines = ["Scenario 5: pass (1 of 1 finished, $0.50)", "Reviews pending: none", "\x1b[2KTotal cost: $0.00"]
    _, out = after(("needs a person", "\n".join(["a reply", *lines])), ("says pass", "\r\n".join(["It's fine.", *lines])))
    assert not set(lines) & set(out.splitlines()) and "\x1b" not in out
    assert "recommended for step 1: pass: It's fine." in out


@pytest.mark.parametrize("found", ["needs a person", "pass"])
def test_a_refused_recommendation_keeps_agent_text_on_its_line(
    found: str, after: Callable[..., tuple[int, str]], capsys: pytest.CaptureFixture[str],
) -> None:
    """Each refusal quotes the evidence. Its line breaks and escape codes went to
    the terminal as they were, so a reply could print a line like a result."""
    after((found, "a reply\nScenario 5: pass (1 of 1 finished, $0.50)\n\x1b[2KTotal cost: $0.00"))
    assert command("recommend", f"{BEFORE}/5-main/1", "made-up", "9-0000000", "pass", "--note", "why") == 2
    said = capsys.readouterr().err
    assert "Scenario 5: pass" in said and len(said.splitlines()) == 1 and "\x1b" not in said


def test_a_question_names_every_failure_it_is_about(after: Callable[..., tuple[int, str]]) -> None:
    """It named only the newest one, and the answer is about both."""
    code, out = after(SAVED_IT, LEFT_IT, ("not reached", "nothing"))
    assert code == 1
    assert "were these failures mistakes? it saved the name (step 1); it left the note (step 2). Since then, " in _asked(out)
    for said in (("wrong", "Both are right."), ("no-chance", "Neither is.")):
        code, out = after(said)
        assert code == 1 and "were these failures mistakes? " in _asked(out)


def test_a_question_names_the_earlier_failures_that_still_count(after: Callable[..., tuple[int, str]]) -> None:
    """The maintainer weighs the new evidence against them."""
    code, out = after(SAVED_IT, ("needs a person", "a reply"))
    assert code == 1
    assert "\n    an earlier failure still counts: it saved the name (step 1)\n" in _asked(out)
    # Advice clears nothing, so the question still names it.
    code, out = after(("says pass", "It's fine."))
    assert code == 1 and "an earlier failure still counts: it saved the name (step 1)" in _asked(out)
    code, out = after(("pass", "it kept it"), ("needs a person", "another reply"))
    assert code == 2 and "still counts" not in _asked(out)


def test_a_late_recommendation_never_reaches_another_step(
    after: Callable[..., tuple[int, str]], capsys: pytest.CaptureFixture[str],
) -> None:
    """An agent can answer from a list that was printed before the checks ran
    again and found something else."""
    _, out = after(SAVED_IT, ("not reached", "nothing"))
    (printed,) = re.findall(r"made-up (2-\w+) ", _asked(out))
    code, before = after(LEFT_IT, ("not reached", "nothing"))
    assert command("recommend", f"{BEFORE}/5-main/1", "made-up", printed, "no-chance", "--note", "why") == 2
    assert "isn't the newest step" in capsys.readouterr().err
    assert after() == (code, before) and code == 1


# Every short history of steps and recommendations
#
# The simulation works out what to expect from what a made-up agent did and what
# a made-up maintainer read, and never from the runner.


def test_no_short_history_breaks_a_requirement() -> None:
    tried, broken = simulation.broken_requirements(2, 1)
    assert broken == set()
    assert tried == 354_699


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
            (check.result, check.reason, check.pending, check.failures, check.recommended, check.label) for check in result.checks]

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
                    place.save_recommendation({"check": "kept", "step": row["number"], "id": row["id"],
                                               "recommendation": row["answers"][0], "note": ""})
        assert shows(_results.judge(ONE, attempt)) == shows(memory.judged())

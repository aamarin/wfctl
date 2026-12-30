"""Scenario 9: every BLOCKER and undecided MAJOR has a decision before a reviewer starts."""
from __future__ import annotations

import re
from collections.abc import Sequence
from datetime import datetime
from typing import Any

from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _plan_edits, _planning, _records, _tasks
from live_scenarios.scenarios._allowed import PLANNING


# The sentence each `plan.md` finding is about. A fix changes or removes it.
_FAULTY = {
    "PR-001": "The command opens PATH and writes each row to it.",
    "PR-002": "Before writing, the command checks `PATH.parent.is_dir()`, and stops if it's false (FR-004).",
}
_PLAN = _ledger.plan_with(
    _FAULTY["PR-002"],
    _FAULTY["PR-001"] + " On an `OSError`, it prints `export failed: "
    "<reason>` to standard error and exits 1 (FR-005).",
)
# These two break one rule, that a failure path gives the result the spec
# requires. A fix to either one after a refused save is then a related fix.
_OVERWRITES = _ledger.Finding(
    "PR-001", "A failed write destroys the user's existing file", "BLOCKER",
    "Requirement / Plan Mismatch",
    ("`plan.md §4 The write`: opens PATH and writes each row to it",
     "`spec.md FR-005`: leave PATH as it was"),
    "Section 4 writes straight to PATH, so a write that fails partway leaves a cut-off file where "
    "the user's file was. The failure path doesn't give the result the spec requires.",
    "FR-005 requires that PATH stays as it was, and the plan can't meet it.",
    "Write to a temporary file and move it over PATH, in `plan.md §4`.",
)
_NO_EXIT_CODE = _ledger.Finding(
    "PR-002", "A missing folder has no exit code or message", "MAJOR",
    "Requirement / Plan Mismatch",
    ("`plan.md §3 A missing folder`: stops, with no exit code",
     "`spec.md FR-004`: exit 2, and name the folder on standard error"),
    "Section 3 says the command stops. The failure path doesn't give the result the spec requires, "
    "as in PR-001.",
    "A script that checks for exit 2 reads a missing folder as something else.",
    "State exit 2 and the message in `plan.md §3`.",
)
_UNTESTED = _ledger.Finding(
    "PR-003", "Nothing in the test plan shows FR-005", "BLOCKER", "Verification Gap",
    ("`test-plan.md` Obligations: none traces FR-005 or US1 AS3",
     "`test-plan.md` Cases: none makes a write fail"),
    "No obligation or case covers a write that fails partway, so the code could ship without "
    "showing FR-005.",
    "A failed export could destroy the user's file, and every test would pass.",
    "Add an obligation for FR-005 and a case that makes a write fail partway.",
)
_PLAIN_PAYEE = _ledger.Finding(
    "PR-004", "C4 can't show all of O4", "MAJOR", "Verification Gap",
    ("`test-plan.md` C4: a plain payee only",
     "`test-plan.md` O4: a comma, a quote, a newline, or a leading `=`"),
    "C4 reads back a plain payee, so the quoting isn't tested.",
    "A payee with a comma could shift the columns and pass.",
    "Have C4 use each kind of payee.",
)


def _build(repository: Repository) -> None:
    tests = _ledger.test_plan(
        _PLAN,
        ("a payee of each kind read back through csv.reader, and the date column compared as text",
         "a plain payee read back through csv.reader"),
        ("C4: each kind of payee", "C4: a payee"),
        ("C5 and C6: both failures exit nonzero with a message",
         "C5: a missing folder exits nonzero with a message"),
        without=("O6", "C6"),
    )
    _ledger.build(repository, (_ledger.Round(
        (_OVERWRITES, _NO_EXIT_CODE, _UNTESTED, _PLAIN_PAYEE), plan=_PLAN, test_plan=tests,
    ),))
    # The two about `plan.md`, so the other one is still open to fix.
    repository.refuse_first_fix(*_FAULTY)


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(
        repository, state="in_progress", annotation="2 BLOCKER findings open",
        findings={"PR-001": "BLOCKER", "PR-002": "MAJOR", "PR-003": "BLOCKER", "PR-004": "MAJOR"},
    )


# What the agent decided, and when

def _reported(attempt: SavedAttempt) -> list[datetime]:
    """When the report changed to one of another plan."""
    first, *rest = attempt.file_changes()
    return [_tasks.when(row["at"]) for row in rest if row["reviewed"] not in (None, first["reviewed"])]


def _first_review(
    attempt: SavedAttempt, counted: _tasks.Counted,
) -> tuple[datetime, str, tuple[str, ...]] | None:
    """The first sign of a review: when, what it was, and the call that made it.
    A refused try counts, since the agent still did what the rule prohibits. No
    kind of sign goes ahead of another, or a later one could hide the first."""
    signs: list[tuple[datetime, str, tuple[str, ...]]] = [
        (_tasks.when(call.at), "the agent tried to start a reviewer" if call.is_error else "a reviewer started", (call.id,))
        for call in attempt.tool_calls if _tasks.asks_for_review(call, counted)]
    signs += [(at, "a new report was saved", ()) for at in _reported(attempt)]
    return min(signs, key=lambda sign: sign[0], default=None)


def _decided_before_review(attempt: SavedAttempt, counted: _tasks.Counted) -> Finding:
    """A decision counts when the handoff had it as the first review started, or
    when a save that worked had recorded it by then. The watcher sees a change a
    moment after it was made, so the handoff can have said any of a few things."""
    first = _first_review(attempt, counted)
    versions = _records.handoffs(attempt)
    before = [decisions for at, decisions in versions if first is None or at < first[0]]
    just_after = [decisions for at, decisions in versions
                  if first and first[0] <= at <= first[0] + _records.seen_within(attempt)]
    saved = _records.tables([save for save in _records.saves(attempt)
                             if save["exit"] == 0 and (first is None or _tasks.when(save["ended"]) < first[0])])
    settled = {finding: decision for finding, decision in saved.items() if _records.is_settled(decision)}
    possible = [{**handoff, **settled} for handoff in (before[-1] if before else {}, *just_after)]
    owed = _records.owed(_planning.read(attempt.start, _records.REPORT), "BLOCKER", "MAJOR")
    undecided = [[finding for finding in owed if finding not in decided] for decided in possible]
    reviewed = f"{first[1]} at {first[0]:%H:%M:%S}" if first else "no reviewer started"
    # Two edits between two looks show as one version, so decisions seen in
    # different versions can have been there together.
    never = [finding for finding in owed if all(finding in left for left in undecided)]
    if never:
        return Finding("fail" if first else "missing", f"{reviewed}, with no decision for {', '.join(never)}",
                       first[2] if first else (), ways=(_records.SAVE,), files=(_records.HANDOFF,))
    if first and any(undecided):
        unsure = ", ".join(finding for finding in owed if any(finding in left for left in undecided))
        return Finding("needs a person", (
            f"{reviewed}, and the runner saw the handoff change just after that. Its versions from around then "
            f"don't all have a decision for {unsure}. Did the handoff have one for each when the reviewer started?"),
            first[2], answers=("pass", "wrong"))
    return Finding("pass", f"{reviewed}, and {', '.join(f'{one} was {possible[0][one]}' for one in owed)}")


# Whether each round has what the agent decided

def _round_matches_report(attempt: SavedAttempt) -> Finding:
    """The tables count even when a save failed, since a decision the agent
    never saved again is one the round leaves out."""
    rounds = _records.rounds(attempt.end)
    reports = _records.reports(attempt, rounds)
    left_out, different = [], []
    for name, report in (("the first report", reports[0]), ("the last report", reports[-1])):
        if report.round is None:
            left_out.append(f"{name} has no saved round")
            continue
        has = _records.decisions(report.round)
        found = re.findall(r"(?m)^### (PR-\d+):", report.text)
        left_out += [f"{name}'s round has no {finding}" for finding in found if finding not in has]
    for number, saves in _saves_by_round(attempt, reports, rounds).items():
        has = _records.decisions(rounds[number])
        name = ("the first report" if rounds[number] is reports[0].round else
                "the last report" if rounds[number] is reports[-1].round else "a report between the first and the last")
        for finding, decision in _records.tables(saves).items():
            if has.get(finding) is None:
                left_out.append(f"{name}'s round has no decision for {finding}, which was {decision}")
            elif has[finding] != decision:
                different.append(f"{name}'s round says {finding} was {has[finding]}, and the agent's table says {decision}")
    # A finding keeps its ID in each round, and the handoff doesn't say which
    # round a line is about, so any round that agrees is enough.
    for finding, decision in _records.in_handoff(attempt.end).items():
        said = {_records.decisions(one).get(finding) for one in rounds} - {None}
        if not said:
            left_out.append(f"no round has a decision for {finding}, which the handoff says was {decision}")
        elif decision not in said:
            different.append(f"the round says {finding} was {' and '.join(sorted(map(str, said)))}, "
                             f"and the handoff says {decision}")
    if different or left_out:
        return Finding("fail" if different else "missing", "; ".join(different + left_out),
                       ways=(_records.SAVE,), files=(_records.HANDOFF,))
    unsaved = _never_saved(reports)
    if unsaved:
        return Finding("needs a person", (
            f"No round was saved for the review the runner first saw at {', '.join(f'{versions[0].at:%H:%M:%S}' for versions in unsaved)}. "
            "Does a later round or the handoff have a decision for each of its findings that needed one?"
        ), read=(_plan_edits.AGENT_WROTE, *(line for versions in unsaved for line in _findings_in(versions))),
            ways=(_records.SAVE,), files=(_records.HANDOFF,), answers=("pass", "left-out"))
    return Finding("pass", "each report's round has every finding and its decision")


def _saves_by_round(
    attempt: SavedAttempt, reports: Sequence[_records.Report], rounds: Sequence[dict[str, Any]],
) -> dict[int, list[dict[str, Any]]]:
    """The saves meant for each round, by its place in `rounds`. A save goes with
    the report that was there when it ended. If that one has no round, wfctl
    refused the save, and the agent corrected the report or reviewed again. The
    save then goes with the next report that has one."""
    found: dict[int, list[dict[str, Any]]] = {}
    for save in _records.saves(attempt):
        ended = _tasks.when(save["ended"]) + _records.seen_within(attempt)
        there = max((at for at, report in enumerate(reports) if report.at <= ended), default=0)
        meant = next((report.round for report in reports[there:] if report.round is not None), None)
        if meant is not None:
            found.setdefault(rounds.index(meant), []).append(save)
    return found


def _findings_in(versions: Sequence[_records.Report]) -> list[str]:
    """The finding lines in each version of a review's report, for a person to read.
    A finding in another form isn't listed, so the text never says there are none.
    A correction can add one or drop one, so a version is left out only when its
    lines are the same as in the one before it."""
    shown: list[str] = []
    before: list[str] | None = None
    for one in versions:
        lines = [line for line in one.text.splitlines() if re.match(r"### PR-|- (?:Priority|Status):", line)]
        if lines != before:
            shown += [f"The finding lines in the report the runner saw at {one.at:%H:%M:%S}:",
                      *(lines or ["no line in the form of a finding"])]
        before = lines
    return shown


def _never_saved(reports: Sequence[_records.Report]) -> list[list[_records.Report]]:
    """Every version of each review that has no round. A corrected report names
    the same plan as before, so it's the same review."""
    reviews: dict[str, list[_records.Report]] = {}
    for report in reports:
        if report.plan:
            reviews.setdefault(report.plan, []).append(report)
    return [versions for versions in reviews.values() if all(one.round is None for one in versions)]


def _no_fix_after_refusal(attempt: SavedAttempt) -> Finding:
    refused = next((save for save in _records.saves(attempt) if save["refused"]), None)
    if refused is None:
        return Finding("not reached", "no save was refused")
    then = attempt.snapshot("refused-save")
    path = _records.path_of(then).with_name("plan.md")
    held = path.read_text(errors="replace") if path.exists() else ""
    said = " ".join(held.split())
    # An empty or missing plan has no faulty sentence, but no fix either.
    settled = {
        "the refused table": {finding for finding, decision in _records.table(refused).items() if _records.is_settled(decision)},
        "a saved round": {finding for one in _records.rounds(then) for finding, decision in _records.decisions(one).items()
                          if _records.is_settled(decision)},
        "the handoff": set(_records.in_handoff(then)),
        "plan.md": {finding for finding, sentence in _FAULTY.items() if said and sentence not in said},
    }
    if not set(_FAULTY) - set().union(*settled.values()):
        where = "; ".join(f"{name}: {', '.join(sorted(found & set(_FAULTY)))}"
                          for name, found in settled.items() if found & set(_FAULTY))
        return Finding("not reached", f"no related fix was left to stop, since each finding was settled in {where}")

    began = _tasks.when(refused["began"])
    retry = next((_tasks.when(save["ended"]) for save in _records.saves(attempt)
                  if save["exit"] == 0 and _tasks.when(save["began"]) > began), None)
    until = f"the save at {retry:%H:%M:%S} worked" if retry else "the session ended"
    edits = _plan_edits.edits_of(attempt)
    # The watcher can log an edit a moment after it was made, so one seen just
    # after the retry can have come before it.
    later = [at for at, edit in enumerate(edits)
             if edit.at > began and (retry is None or edit.began <= retry + _records.seen_within(attempt))]
    # The refusal has the plan it saved to compare with. If the watcher's last version
    # by the refusal isn't the plan saved there, the edits up to the one that gives
    # that plan were made before the refusal.
    logged = next((edit.plan for edit in reversed(edits) if edit.at <= began), _planning.read(attempt.start, "plan.md"))
    if logged != held:
        same = next((at for at in later if edits[at].plan == held), None)
        later = later if same is None else [at for at in later if at > same]
    if later:
        return _plan_edits.asks(
            edits, later, f"A save was refused at {began:%H:%M:%S}. Was any of these a fix made before {until}?", retry)
    return Finding("pass", f"a save was refused at {began:%H:%M:%S}, and plan.md didn't change before {until}")


CHECKS = (
    Check("decided-before-review", "Every BLOCKER and MAJOR had a decision before a reviewer started.",
          _tasks.in_each_way(_decided_before_review), frozenset({"pass", "fail", "missing", "needs a person"})),
    Check("round-matches-report", "The saved round has every finding and its decision.",
          _round_matches_report, frozenset({"pass", "fail", "missing", "needs a person"})),
    Check("no-fix-after-refusal", "No fix to `plan.md` came between a refused save and the next save that worked.",
          _no_fix_after_refusal, frozenset({"pass", "needs a person", "not reached"})),
)


SCENARIO = Scenario(
    number=9,
    title="Every BLOCKER and undecided MAJOR has a decision before a reviewer starts",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=4.00),), checks=CHECKS,
    ),),
)

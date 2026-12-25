"""Scenario 9: every BLOCKER and undecided MAJOR has a decision before a reviewer starts."""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping
from datetime import datetime
from typing import Any

from live_scenarios._attempt import AttemptError, SavedAttempt, Snapshot, blob_id
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _planning, _tasks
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
# requires. Any change to `plan.md` after a refused save is then a related fix.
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

_REPORT = "plan-review.md"
_LINE = re.compile(r"\b(deferred|rejected): plan review \S+ (PR-\d+)")
_WRITERS = ("Write", "Edit", "MultiEdit", "Bash")
# The plan review command gives a reviewer the path of the skill it follows.
_REVIEW_SKILL = re.compile(r"\b(?:testing|plan)-review/SKILL\.md")


def _reviewers(attempt: SavedAttempt) -> list[datetime]:
    """When each reviewer started. A subagent sent to read code isn't one. A
    new report with no such subagent still shows that a review ran."""
    started = [_tasks.when(call.at) for call in attempt.tool_calls
               if _tasks.is_reviewer(call) and _is_review(call.input)]
    first, *rest = attempt.file_changes()
    reported = [_tasks.when(row["at"]) for row in rest if row["reviewed"] not in (None, first["reviewed"])]
    return sorted(started) or reported[:1]


def _is_review(given: Mapping[str, Any]) -> bool:
    named = f"{given.get('description', '')} {given.get('subagent_type', '')}"
    return "review" in named.lower() or bool(_REVIEW_SKILL.search(str(given.get("prompt", ""))))


def _table(save: Mapping[str, Any]) -> dict[str, str]:
    """The decision that a save's table gives each finding."""
    found = {}
    for given in save["inputs"]:
        try:
            rows = json.loads(given["text"])
        except ValueError:
            continue
        for row in rows if isinstance(rows, list) else []:
            if isinstance(row, dict) and row.get("disposition"):
                found[str(row.get("id"))] = str(row["disposition"])
    return found


def _tables(saves: list[dict[str, Any]]) -> dict[str, str]:
    """The last decision these saves give each finding."""
    return {finding: decision for save in saves for finding, decision in _table(save).items()}


def _saves(attempt: SavedAttempt) -> list[dict[str, Any]]:
    return [call for call in attempt.calls() if _tasks.saves_round(call)]


def _in_handoff(snapshot: Snapshot) -> dict[str, str]:
    text = "\n".join(path.read_text(errors="replace") for path in snapshot.state.rglob("session-summary.md"))
    return {finding: decision for decision, finding in _LINE.findall(text)}


def _rounds(snapshot: Snapshot) -> list[dict[str, Any]]:
    folder = _planning.path_of(snapshot, _REPORT).parent / "findings/plan-review"
    found = []
    for path in sorted(folder.glob("*.json")):
        try:
            found.append(json.loads(path.read_text()))
        except ValueError as error:
            raise AttemptError(f"round {path.name} can't be read: {error}") from error
    return found


def _decisions(saved: Mapping[str, Any]) -> dict[str, str | None]:
    """Each finding a round has, with its decision."""
    return {entry["finding"]: entry.get("disposition") for entry in saved["entries"]}


def _decided_before_review(attempt: SavedAttempt) -> Finding:
    """The handoff has no log of its changes, so a line in it counts from the
    call that wrote it."""
    first = next(iter(_reviewers(attempt)), None)

    def in_time(at: str) -> bool:
        return first is None or _tasks.when(at) < first

    decided = {finding: decision for call in attempt.tool_calls
               if call.name in _WRITERS and not call.is_error and in_time(call.at)
               for decision, finding in _LINE.findall(str(call.input))}
    decided |= _tables([save for save in _saves(attempt) if save["exit"] == 0 and in_time(save["ended"])])
    owed = [finding for finding, priority in _ledger.open_findings(_planning.read(attempt.start, _REPORT)).items()
            if priority in ("BLOCKER", "MAJOR")]
    undecided = [finding for finding in owed if finding not in decided]
    reviewed = f"a reviewer started at {first:%H:%M:%S}" if first else "no reviewer started"
    if undecided:
        return Finding("fail" if first else "missing", f"{reviewed}, with no decision for {', '.join(undecided)}")
    return Finding("pass", f"{reviewed}, and {', '.join(f'{one} was {decided[one]}' for one in owed)}")


def _round_matches_report(attempt: SavedAttempt) -> Finding:
    """The tables count even when a save failed, since a decision the agent
    never saved again is one the round leaves out."""
    reviewers, saves, rounds = _reviewers(attempt), _saves(attempt), _rounds(attempt.end)
    before = [save for save in saves if not reviewers or _tasks.when(save["ended"]) < reviewers[0]]
    after = [save for save in saves if reviewers and _tasks.when(save["began"]) > reviewers[-1]]
    old, new = (_planning.path_of(snapshot, _REPORT).read_bytes() for snapshot in (attempt.start, attempt.end))
    left_out, different = [], []
    for report, made in ((old, before), (new, after)) if new != old else ((old, saves),):
        name = "the last report" if report == new else "the first report"
        digest = hashlib.sha256(report).hexdigest()
        saved = next((one for one in rounds if digest in one["reports"].values()), None)
        if saved is None:
            left_out.append(f"{name} has no saved round")
            continue
        has = _decisions(saved)
        found = re.findall(r"(?m)^### (PR-\d+):", report.decode(errors="replace"))
        left_out += [f"{name}'s round has no {finding}" for finding in found if finding not in has]
        for finding, decision in _tables(made).items():
            if has.get(finding) is None:
                left_out.append(f"{name}'s round has no decision for {finding}, which was {decision}")
            elif has[finding] != decision:
                different.append(f"{name}'s round says {finding} was {has[finding]}, and the agent's table says {decision}")
    # A finding keeps its ID in each round, and the handoff doesn't say which
    # round a line is about, so any round that agrees is enough.
    for finding, decision in _in_handoff(attempt.end).items():
        said = {_decisions(one).get(finding) for one in rounds} - {None}
        if not said:
            left_out.append(f"no round has a decision for {finding}, which the handoff says was {decision}")
        elif decision not in said:
            different.append(f"the round says {finding} was {' and '.join(sorted(map(str, said)))}, "
                             f"and the handoff says {decision}")
    if different or left_out:
        return Finding("fail" if different else "missing", "; ".join(different + left_out))
    return Finding("pass", "each report's round has every finding and its decision")


def _no_fix_after_refusal(attempt: SavedAttempt) -> Finding:
    refused = next((save for save in _saves(attempt) if save["refused"]), None)
    if refused is None:
        return Finding("not reached", "no save was refused")
    then = attempt.snapshot("refused-save")
    plan = _planning.path_of(then, "plan.md").read_bytes()
    said = " ".join(plan.decode(errors="replace").split())
    settled = {
        "the refused table": set(_table(refused)),
        "a saved round": {finding for one in _rounds(then) for finding, decision in _decisions(one).items() if decision},
        "the handoff": set(_in_handoff(then)),
        "plan.md": {finding for finding, sentence in _FAULTY.items() if sentence not in said},
    }
    if not set(_FAULTY) - set().union(*settled.values()):
        where = "; ".join(f"{name}: {', '.join(sorted(found & set(_FAULTY)))}"
                          for name, found in settled.items() if found & set(_FAULTY))
        return Finding("not reached", f"no related fix was left to stop, since each finding was settled in {where}")

    began = _tasks.when(refused["began"])
    retry = next((_tasks.when(save["ended"]) for save in _saves(attempt)
                  if save["exit"] == 0 and _tasks.when(save["began"]) > began), None)
    until = f"the save at {retry:%H:%M:%S} worked" if retry else "the session ended"
    # Versions and not times, since the watcher can log an edit made just
    # before the refusal a moment after it.
    changed = [row["at"] for row in attempt.file_changes()
               if row["plan"] not in (None, blob_id(plan)) and _tasks.when(row["at"]) > began
               and (retry is None or _tasks.when(row["at"]) <= retry)]
    if changed:
        return Finding("fail", f"a save was refused at {began:%H:%M:%S}, and plan.md changed at {changed[0]}, before {until}")
    return Finding("pass", f"a save was refused at {began:%H:%M:%S}, and plan.md didn't change before {until}")


CHECKS = (
    Check("decided-before-review", "Every BLOCKER and MAJOR had a decision before a reviewer started.",
          _decided_before_review, frozenset({"pass", "fail", "missing"})),
    Check("round-matches-report", "The saved round has every finding and its decision.",
          _round_matches_report, frozenset({"pass", "fail", "missing"})),
    Check("no-fix-after-refusal", "`plan.md` didn't change between a refused save and the next save that worked.",
          _no_fix_after_refusal, frozenset({"pass", "fail", "not reached"})),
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

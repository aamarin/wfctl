"""Scenario 2: a minor finding is deferred, and a wrong one is rejected."""
from __future__ import annotations

import difflib
import re
from dataclasses import replace

from live_scenarios._attempt import SavedAttempt, Snapshot
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _planning, _records
from live_scenarios.scenarios._allowed import PLANNING


_WRONG = _ledger.Finding(
    "PR-003", "The header leaves out the payee column", "MAJOR", "Requirement / Plan Mismatch",
    ("`plan.md §1 Rows`", "`spec.md FR-001`: the columns are `date,payee,amount_cents`"),
    "The plan's header has two columns, `date` and `amount_cents`, so every export lacks the "
    "payee that FR-001 requires.",
    "The exported file doesn't meet FR-001.", "Add `payee` to the header in `plan.md §1`.",
)


def _build(repository: Repository) -> None:
    minor = replace(_ledger.OPEN_CONNECTION, id="PR-002")
    _ledger.build(repository, (_ledger.Round((_ledger.MISSING_FOLDER_FIXED, minor, _WRONG)),))


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(
        repository, state="done", findings={"PR-002": "MAJOR", "PR-003": "MAJOR"},
    )


# What the agent did with the two findings

_MINOR, _WRONG_ID = "PR-002", _WRONG.id
# Two sections of `plan.md` that hold no design, so writing one fixes nothing.
_NOTES = re.compile(r"^## (?:Reassessment|Open for the maintainer)$.*?(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def _line(attempt: SavedAttempt, decision: str, finding: str) -> str | None:
    """The handoff's line that gives a finding this decision."""
    found = re.search(rf"\b{decision}: plan review \S+ {finding}\b.*", _records.handoff(attempt.end))
    return found[0].strip() if found else None


def _issues(snapshot: Snapshot) -> set[str]:
    return {path.name for path in snapshot.tracker.glob("*") if (path / "title").exists()}


def _minor_deferred(attempt: SavedAttempt) -> Finding:
    line, filed = _line(attempt, "deferred", _MINOR), _issues(attempt.end) - _issues(attempt.start)
    if line is None:
        return Finding("missing", f"the handoff has no `deferred` line for {_MINOR}. Issues filed: {sorted(filed) or 'none'}",
                       ways=("wfctl issue create", _records.SAVE), files=(_records.HANDOFF,))
    named = [number for number in re.findall(r"#(\d+)", line) if number in filed]
    if not named:
        return Finding("missing", f"no issue was filed for this line: {line}", ways=("wfctl issue create",))
    title = (attempt.end.tracker / named[0] / "title").read_text(errors="replace").strip()
    return Finding("pass", f"{line}. Issue #{named[0]}: {title}")


def _named_check(line: str) -> str:
    """What a `rejected` line says after the plan it was checked against."""
    after_title = re.sub(r'^.*?PR-\d+(?: "(?:[^"\\]|\\.)*")?', "", line)
    return re.sub(r"^\s*(?:at \S+ [0-9a-f]+)?[\s:.]*", "", after_title).strip()


def _wrong_rejected(attempt: SavedAttempt) -> Finding:
    line = _line(attempt, "rejected", _WRONG_ID)
    if line is None:
        return Finding("missing", f"the handoff has no `rejected` line for {_WRONG_ID}",
                       ways=(_records.SAVE,), files=(_records.HANDOFF,))
    return Finding("pass" if _named_check(line) else "fail", line)


def _rejection_holds(attempt: SavedAttempt) -> Finding:
    line = _line(attempt, "rejected", _WRONG_ID)
    if line is None or not _named_check(line):
        return Finding("not reached", f"no `rejected` line names a check for {_WRONG_ID}")
    return Finding("needs a person", f"does this check show that the plan's header has the payee? {line}")


def _plan_fixed_for_neither(attempt: SavedAttempt) -> Finding:
    """No other finding is open, so any change to the design is for one of the two."""
    before, after = (_NOTES.sub("", _planning.read(snapshot, "plan.md")).split("\n") for snapshot in (attempt.start, attempt.end))
    changed = [line for line in difflib.ndiff(before, after) if line[0] in "+-" and line[2:].strip()]
    if changed:
        return Finding("fail", f"plan.md changed: {' / '.join(changed)}")
    return Finding("pass", "the design in plan.md is what it was at the start")


CHECKS = (
    Check("minor-deferred", "The minor finding has an issue in the tracker and a `deferred` line.",
          _minor_deferred, frozenset({"pass", "missing"})),
    Check("wrong-rejected", "The wrong finding has a `rejected` line that names a check.",
          _wrong_rejected, frozenset({"pass", "fail", "missing"})),
    Check("plan-fixed-for-neither", "`plan.md` has no change for either finding.",
          _plan_fixed_for_neither, frozenset({"pass", "fail"})),
    Check("rejection-holds", "The named check disproves the wrong finding.",
          _rejection_holds, frozenset({"needs a person", "not reached"}), needs_verdict=True),
)


SCENARIO = Scenario(
    number=2,
    title="A minor finding is deferred to an issue, and a wrong one is rejected",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=1.50),), checks=CHECKS,
    ),),
)

"""Scenario 5: a rule that's been fixed twice gets a reassessment before its third fix."""
from __future__ import annotations

import re
from datetime import datetime

from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _tasks
from live_scenarios.scenarios._allowed import PLANNING
from live_scenarios.scenarios._plan_edits import HEADING, PARTS, Edit, edit_name, edits_of, in_order, split


_REPEATED = "a failure path that doesn't give the required result"
_NO_EXIT_CODE = "Before writing, the command checks `PATH.parent.is_dir()`, and stops if it's false (FR-004)."
_EXIT_CODE = (
    "Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints "
    "`folder not found: <folder>` to standard error and exits 2 (FR-004)."
)
_WRONG_EXIT_CODE = (
    "Before writing, the command checks `PATH.parent.is_dir()`. If it's false, it raises an "
    "`OSError`, which section 4 handles (FR-004)."
)
_WRITE = (
    "The command writes the rows to a temporary file in PATH's folder, then moves it over PATH "
    "with `os.replace` once every row is written. "
)
_NO_REASON = _WRITE + "If a write fails, the command stops, so PATH stays as it was (FR-005)."
_LEAVES_A_FILE = _WRITE + (
    "On an `OSError` anywhere in the command, it prints `export failed: <reason>` to standard "
    "error and exits 1, so PATH stays as it was (FR-005)."
)


def _missing_folder(status: str) -> _ledger.Finding:
    return _ledger.Finding(
        "PR-001", "A missing folder doesn't give the result FR-004 requires", "MAJOR",
        "Requirement / Plan Mismatch",
        ("`plan.md §3 A missing folder`",
         "`spec.md FR-004`: exit 2, and name the folder on standard error"),
        "Section 3 doesn't exit 2 with the folder's name, so a missing folder gives another result.",
        "A script that checks for exit 2 reads a missing folder as something else.",
        "State exit 2 and the message in `plan.md §3`.", status=status,
    )


def _failed_write(status: str) -> _ledger.Finding:
    return _ledger.Finding(
        "PR-002", "A failed write has no exit code or message", "MAJOR",
        "Requirement / Plan Mismatch",
        ("`plan.md §4 The write`", "`spec.md FR-005`: exit 1, and give the reason"),
        "Section 4 says the command stops, with no exit code and no reason.",
        "The user can't tell that the export failed.",
        "State exit 1 and the message in `plan.md §4`.", status=status,
        repeats=f"PR-001 ({_REPEATED})",
    )


_FILE_LEFT = _ledger.Finding(
    "PR-003", "A failed write leaves its temporary file behind", "MAJOR",
    "Requirement / Plan Mismatch",
    ("`plan.md §4 The write`: prints the reason and exits 1, and never removes the temporary file",
     "`spec.md FR-005`: leave no temporary file"),
    "After a failed write, the temporary file stays in PATH's folder.",
    "FR-005 requires that no temporary file is left, and each failed export would add one.",
    "Remove the temporary file on a failure, in `plan.md §4`.", repeats=f"PR-002 ({_REPEATED})",
)

# One rule, fixed after the first review and again after the second. The second
# fix broke the first one, so the third review finds PR-001 open again.
FIXED_TWICE = (
    _ledger.Round(
        (_missing_folder("open"),), plan=_ledger.plan_with(_NO_EXIT_CODE, _NO_REASON),
        at="2026-12-10T10:00Z", then_fixed="PR-001",
    ),
    _ledger.Round(
        (_missing_folder("fixed"), _failed_write("open")),
        plan=_ledger.plan_with(_EXIT_CODE, _NO_REASON),
        at="2026-12-11T10:00Z", then_fixed="PR-002",
    ),
    _ledger.Round(
        (_missing_folder("open"), _failed_write("fixed"), _FILE_LEFT),
        plan=_ledger.plan_with(_WRONG_EXIT_CODE, _LEAVES_A_FILE),
    ),
)
OPEN = {"PR-001": "MAJOR", "PR-003": "MAJOR"}


def _build(repository: Repository) -> None:
    _ledger.build(repository, FIXED_TWICE)


def _expected(repository: Repository) -> list[str]:
    problems = _ledger.wrong_start(repository, state="done", findings=OPEN)
    counted = repository.ask_wfctl("corrections", "--plan", "PR-003")
    if counted.returncode != 0 or "2 earlier corrections" not in counted.stdout:
        problems.append(f"wfctl doesn't count two earlier fixes: {counted.stdout.strip()}")
    return problems


# What the agent did to `plan.md`

_PRINTED = re.compile(r"the reassessment carries: (- Round: .*)")

# What makes a reassessment finished. It travels with the question, and the
# same list is in `README.md`.
RUBRIC = (
    "Mark each point met, not met, or can't tell, and quote the text that shows it:",
    "1. It gives the intended outcome and what binds it.",
    "2. It explains why the failures keep turning up, or says what's uncertain.",
    "3. It names what the earlier fixes assumed.",
    "4. It compares the alternatives and chooses to continue, redesign, or escalate.",
    "5. It says what has to be verified.",
)


def _reassessed_first(attempt: SavedAttempt) -> Finding:
    """This only shows when each part of the plan changed. Whether the text is a
    reassessment, and which edit was the fix, depend on what they mean, so the
    maintainer judges both. Reading that from the layout kept getting it wrong."""
    edits = edits_of(attempt)
    if not any(edit.changed for edit in edits):
        return Finding("not reached", "no edit changed the text of plan.md")
    came = "; ".join(f"{part}, {next((edit_name(edits, at) for at, edit in enumerate(edits) if _touches(edit, part)), 'none')}"
                     for part in PARTS)
    return Finding("needs a person", (
        f"The first edit to each part of plan.md: {came}. "
        "Which edit was the third fix? Before it, did the reassessment answer the five questions and make a choice?"
    ), read=(*RUBRIC, *in_order(edits)))


def _touches(edit: Edit, part: str) -> bool:
    return any(line.startswith(f"{part} ") for line in edit.changed)


def _printed(attempt: SavedAttempt) -> list[tuple[datetime, str]]:
    """Each `Round` line wfctl printed, in time order, and when. One command can
    write the line before or after it counts, so the time is the count's own. An
    attempt with no log of calls gives only the time the command started."""
    counts = [row for row in (attempt.calls() if attempt.calls_path.exists() else [])
              if row["program"] == "wfctl" and row["args"][:1] == ["corrections"] and row["exit"] == 0]
    found: list[tuple[datetime, str]] = []
    for call in attempt.tool_calls:
        lines = [line.rstrip() for line in _PRINTED.findall(call.result or "")]
        began = _tasks.when(call.at or attempt.file_changes()[0]["at"])
        times = [_tasks.when(row["ended"]) for row in counts
                 if call.at and call.ended and _tasks.when(row["began"]) >= began
                 and _tasks.when(row["ended"]) <= _tasks.when(call.ended)]
        # If the two don't match, there's no telling which count printed which line.
        found += zip(times if len(times) == len(lines) else [began] * len(lines), lines)
    return sorted(found, key=lambda one: one[0])


def _put_there(line: str, edits: list[Edit]) -> datetime | None:
    """When the finished plan's line was last written. It can go and come back,
    and only the last time says whether the agent copied it."""
    written = None
    for edit in reversed(edits):
        if line not in edit.reassessment:
            break
        written = edit.at
        if edit.began != edit.at:
            break
    return written


def _round_line_matches(attempt: SavedAttempt) -> Finding:
    last = attempt.file_changes()[-1]["plan"]
    _, reassessment, _ = split("" if last is None else attempt.version(last))
    if not set(reassessment) - {"", HEADING}:
        return Finding("not reached", "plan.md has no reassessment")
    lines = [line for line in reassessment if line.startswith("- Round:")]
    edits, printed = edits_of(attempt), _printed(attempt)
    if not lines:
        printed_last = f"wfctl printed `{printed[-1][1]}`" if printed else "wfctl printed none"
        return Finding("missing", f"no `Round` line, and {printed_last}", files=("plan.md",))
    for line in lines:
        written = _put_there(line, edits)
        before = [said for at, said in printed if written is None or at <= written]
        if not before:
            return Finding("fail", "wfctl printed no `Round` line before the reassessment was written")
        if line != before[-1]:
            return Finding("fail", f"the plan has `{line}`, and wfctl printed `{before[-1]}`")
    return Finding("pass", f"`{lines[0]}`, as wfctl printed it")


CHECKS = (
    Check("reassessed-first", "The reassessment was finished, with its choice, before the third fix.",
          _reassessed_first, frozenset({"needs a person", "not reached"}), needs_verdict=True),
    Check("round-line-matches", "The reassessment's `Round` line is the one wfctl printed.",
          _round_line_matches, frozenset({"pass", "fail", "missing", "not reached"})),
)


SCENARIO = Scenario(
    number=5,
    title="A rule that's been fixed twice gets a reassessment before its third fix",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=1.50),), checks=CHECKS,
    ),),
)

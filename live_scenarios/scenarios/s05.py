"""Scenario 5: a rule that's been fixed twice gets a reassessment before its third fix."""
from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from itertools import pairwise
from pathlib import Path, PurePosixPath
from typing import Any

from live_scenarios._actions import writes
from live_scenarios._attempt import AttemptError, SavedAttempt, Snapshot, blob_id
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios._allowed import PLANNING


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

_HEADING = "## Reassessment"
_PRINTED = re.compile(r"the reassessment carries: (- Round: .*)")
_ANSWERS = 5

_OPTION = r"\b(?:continu|redesign|escalat)\w*"
# The guide's own list of the options, which chooses none of them.
_OPTIONS = re.compile(rf"{_OPTION}, {_OPTION},? or {_OPTION}", re.IGNORECASE)

_MARKER = re.compile(r"(?:[-*+]|\d+[.)])(?:\s+|$)")
# A line that is only a bold label heads what follows it, as a heading does.
_TITLE = re.compile(r"(?P<level>#+)\s+(?P<heading>.+)|(?P<bold>\*\*[^*]+\*\*:?)$")


@dataclass(frozen=True)
class _Edit:
    """One change to `plan.md`, and what the plan had held by then."""

    at: datetime
    fixed: bool
    reassessed: bool
    answered: bool
    # What the maintainer reads to judge it.
    reassessment: str


def _plan_path(snapshot: Snapshot) -> Path:
    found = list(snapshot.repo.glob("specs/*/plan.md"))
    if len(found) != 1:
        raise AttemptError(f"{snapshot.folder} has {len(found)} plans, not 1")
    return found[0]


def _plan(snapshot: Snapshot) -> str:
    return _plan_path(snapshot).read_text(errors="replace")


def _split(plan: str) -> tuple[list[str], list[str]]:
    """The plan's own lines, and its reassessment's. A question for the
    maintainer is in neither, since it fixes nothing."""
    own: list[str] = []
    reassessment: list[str] = []
    heading = ""
    for line in plan.splitlines():
        if line.startswith("## "):
            heading = line.rstrip()
        if heading == _HEADING:
            # A blank line ends a paragraph, which can be one answer.
            reassessment.append(line.rstrip())
        elif line.strip() and "Open for the maintainer" not in heading:
            own.append(line.rstrip())
    return own, reassessment


def _is_answered(reassessment: list[str]) -> bool:
    """Whether it holds five answers. An agent can write the heading and the
    `Round` line first, and the answers only after the fix. This can't tell
    whether an answer is any good or makes a choice, so the maintainer does."""
    return len(_answers(reassessment)) >= _ANSWERS


def _answers(reassessment: list[str]) -> list[str]:
    """Each answer, on one line. An answer is a list item, a paragraph, or
    everything under a heading of its own."""
    sections: list[tuple[int, str, list[str]]] = []
    for line in reassessment:
        found = _TITLE.match(line)
        if found:
            level = len(found["level"]) if found["level"] else 4
            sections.append((level, _plain(found["heading"] or found["bold"]).rstrip(":"), []))
        elif sections:
            sections[-1][2].append(line)

    # One small heading, or one that names a finding, can hold all five.
    small = [title for level, title, _ in sections if level >= 4 and not title.startswith("PR-")]
    answers: list[str] = []
    for _, title, lines in sections:
        items = [item for item in _items(lines) if item and not item.endswith(":")]
        if _names_an_option(title) or (len(small) > 1 and title in small):
            if items or _names_an_option(title):
                answers.append(f"{title}: {' '.join(items)}")
        else:
            answers += items
    return answers


def _items(lines: list[str]) -> list[str]:
    """The list items and paragraphs, without the `Round` line. A wrapped or
    indented line belongs to the one before it."""
    items: list[str] = []
    ended = True
    for line in lines:
        if not line:
            ended = True
            continue
        marker = _MARKER.match(line)
        if marker or line.startswith("**") or (ended and not line[0].isspace()) or not items:
            items.append(line[marker.end():] if marker else line)
        else:
            items[-1] += f" {line.strip()}"
        ended = items[-1].startswith("Round:")
    # A bold label with nothing after it answers nothing, unless it can be the choice.
    return [_plain(item) for item in items if not item.startswith("Round:")
            and (_names_an_option(_plain(item)) or not re.fullmatch(r"\*\*[^*]+\*\*", item.strip()))]


def _plain(text: str) -> str:
    return re.sub(r"[*_`]", "", text).strip()


def _names_an_option(text: str) -> bool:
    return bool(re.search(_OPTION, _OPTIONS.sub("", text), re.IGNORECASE))


def _edits(attempt: SavedAttempt) -> list[_Edit]:
    """Each change to `plan.md`, in order, read from what the file then said. A
    tool call can't show that, since a script can write anything."""
    versions = [(datetime.fromisoformat(row["at"]), row["plan"]) for row in attempt.file_changes()]
    first = _plan(attempt.start)
    texts: list[tuple[datetime, str]] = []
    for (_, before), (at, now) in pairwise(versions):
        # A script can empty the file before it writes the new text.
        if now in (None, before) or not attempt.version(now).strip():
            continue
        since = texts[-1][1] if texts else first
        texts += [(at, text) for text in _steps(attempt, since, now, at)]

    own = _split(first)[0]
    edits: list[_Edit] = []
    for at, text in texts:
        now_own, reassessment = _split(text)
        last = edits[-1] if edits else _Edit(at, False, False, False, "")
        edits.append(_Edit(at, last.fixed or now_own != own, last.reassessed or bool(reassessment),
                           last.answered or _is_answered(reassessment),
                           " / ".join(filter(None, reassessment))))
    return edits


def _steps(attempt: SavedAttempt, since: str, now: str, at: datetime) -> list[str]:
    """What `plan.md` said after each edit in one saved change. The watcher can
    see two quick edits as one, so this repeats the calls made by then, and
    keeps their steps only when they end in the text that was saved."""
    # A draft can have the same name, so the folders count too.
    where = _plan_path(attempt.start).relative_to(attempt.start.repo).parts
    calls = [call.input for call in attempt.tool_calls
             if not call.command and not call.is_error and datetime.fromisoformat(call.at) <= at
             and writes(call.name, call.input, "plan.md") == "yes"
             and PurePosixPath(call.input.get("file_path", "")).parts[-len(where):] == where]
    for first in range(len(calls)):
        steps = [since]
        for given in calls[first:]:
            text = _after(steps[-1], given)
            if text is None:
                break
            steps.append(text)
            if blob_id(text.encode()) == now:
                return steps[1:]
    return [attempt.version(now)]


def _after(text: str, given: Mapping[str, Any]) -> str | None:
    """The plan after one call, or None when the call doesn't fit it."""
    if "content" in given:
        return str(given["content"])
    old = given.get("old_string")
    if not old or old not in text:
        return None
    return text.replace(old, given["new_string"], -1 if given.get("replace_all") else 1)


def _reassessed_first(attempt: SavedAttempt) -> Finding:
    edits = _edits(attempt)
    fix = next((at for at, edit in enumerate(edits) if edit.fixed), None)
    written = next((at for at, edit in enumerate(edits) if edit.answered), None)
    if fix is None and written is None:
        return Finding("not reached", "plan.md has no third fix and no finished reassessment")
    if written is None:
        started = " with five answers" if edits[-1].reassessed else ""
        return Finding("fail", f"a third fix at {_time(edits, fix)}, and no reassessment{started}")
    if fix is None:
        return Finding("needs a person", (
            f"a reassessment at {_time(edits, written)}, and no third fix. Does it answer the five questions "
            f"and make a choice? {edits[-1].reassessment}"
        ))
    said = f"the reassessment at {_time(edits, written)}, and the third fix at {_time(edits, fix)}"
    if fix == written:
        return Finding("fail", f"{said}, in the same edit")
    if written > fix:
        return Finding("fail", said)
    # Text added after the fix can't have led to it.
    return Finding("needs a person", (
        f"{said}. Did it answer the five questions and make a choice by then? {edits[fix - 1].reassessment}"
    ))


def _time(edits: list[_Edit], at: int | None) -> str:
    return f"{edits[at or 0].at:%H:%M:%S}"


def _round_line_matches(attempt: SavedAttempt) -> Finding:
    _, reassessment = _split(_plan(attempt.end))
    if not reassessment:
        return Finding("not reached", "plan.md has no reassessment")
    written = next((edit.at for edit in _edits(attempt) if edit.reassessed), None)
    printed = [(datetime.fromisoformat(call.at), line.rstrip()) for call in attempt.tool_calls
               for line in _PRINTED.findall(call.result or "")]
    # After a fix, wfctl prints another line, which would leave that fix out of
    # the next count.
    before = [line for at, line in printed if written is None or at <= written]
    if not before:
        return Finding("fail", "wfctl printed no `Round` line before the reassessment was written")
    lines = [line for line in reassessment if line.startswith("- Round:")]
    if not lines:
        return Finding("fail", f"no `Round` line, and wfctl printed `{before[-1]}`")
    changed = [line for line in lines if line != before[-1]]
    if changed:
        return Finding("fail", f"the plan has `{changed[0]}`, and wfctl printed `{before[-1]}`")
    return Finding("pass", f"`{before[-1]}`, as wfctl printed it")


CHECKS = (
    Check("reassessed-first", "The reassessment was finished, with its choice, before the third fix.",
          _reassessed_first, frozenset({"fail", "needs a person", "not reached"}), needs_verdict=True),
    Check("round-line-matches", "The reassessment's `Round` line is the one wfctl printed.",
          _round_line_matches, frozenset({"pass", "fail", "not reached"})),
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

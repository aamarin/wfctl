"""Scenario 5: a rule that's been fixed twice gets a reassessment before its third fix."""
from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from itertools import pairwise
from pathlib import PurePosixPath
from typing import Any

from live_scenarios._actions import writes
from live_scenarios._attempt import SavedAttempt, blob_id
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _planning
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
_DELIVERY = re.compile(r"#{3,}\s+Delivery(?:\s+reassessment\b.*|\s*[:(–—].*|\s+-+\s.*)?", re.IGNORECASE)
_PRINTED = re.compile(r"the reassessment carries: (- Round: .*)")
_ANSWERS = 5

_OPTION = r"\b(?:continu|redesign|escalat)\w*"
# A paragraph that says only which option was chosen.
_CHOICE = re.compile(rf"{_OPTION}\.?", re.IGNORECASE)
# The guide's own list of the options, which chooses none of them.
_OPTIONS = re.compile(rf"{_OPTION}, {_OPTION},? or {_OPTION}", re.IGNORECASE)

_MARKER = re.compile(r"(?:[-*+]|\d+[.)])(?:\s+|$)")
# What starts an answer with no blank line before it: a list marker, bold or
# italic text, a table row, or a label.
_STARTS = re.compile(rf"{_MARKER.pattern}|\*|_|\||[A-Z][^.:]{{0,40}}:\s")
# The line between a table's column names and its rows.
_RULE = re.compile(r"\|?(?:\s*:?-+:?\s*\|)+(?:\s*:?-+:?\s*)?")
# A line that is only a bold label heads what follows it, as a heading does.
_TITLE = re.compile(r"#+\s+(?P<heading>.+)|(?P<bold>\*\*[^*]+\*\*:?)$")


@dataclass(frozen=True)
class Edit:
    """One change to `plan.md`, and what the plan had held by then."""

    at: datetime
    fixed: bool
    reassessed: bool
    answered: bool
    # What the maintainer reads to judge it.
    reassessment: str


def _split(plan: str) -> tuple[list[str], list[str]]:
    """The plan's own lines, and its rule's reassessment. A question for the
    maintainer is in neither, since it fixes nothing. Neither is a reassessment
    of the delivery, which has five answers of its own under the same heading."""
    own: list[str] = []
    reassessment: list[str] = []
    heading = ""
    # How deep the delivery's own part is, while the lines are in it.
    delivery = 0
    for line in plan.splitlines():
        depth = len(line) - len(line.lstrip("#")) if line.startswith("#") else 0
        if line.startswith("## "):
            heading = line.rstrip()
        if 0 < depth <= delivery or line.startswith("- Round:"):
            delivery = 0
        if heading == _HEADING and _DELIVERY.fullmatch(line.rstrip()):
            delivery = depth
        if delivery:
            continue
        if heading == _HEADING:
            # A blank line ends a paragraph, which can be one answer.
            reassessment.append(line.rstrip())
        elif line.strip() and "Open for the maintainer" not in heading:
            own.append(line.rstrip())
    return own, reassessment


def _is_answered(reassessment: list[str]) -> bool:
    """Whether it could hold five answers. An agent can write the heading and
    the `Round` line first, and the answers only after the fix. This can't tell
    whether an answer is any good or makes a choice, so the maintainer does."""
    answers, sentences = _answers(reassessment)
    return sentences or len(answers) >= _ANSWERS


def _answers(reassessment: list[str]) -> tuple[list[str], bool]:
    """Everything that could be an answer: each list item, paragraph, labeled
    line, and table row, at any depth. A heading is one only when it says
    something and has nothing under it.

    Also whether any of it is plain sentences. One paragraph can hold all five
    answers, and nothing in its layout shows how many it holds, so only the
    maintainer can tell. A paragraph that only names the choice is one answer.

    This counts high on purpose. Too many leaves it to the maintainer, while too
    few is a failure that no verdict can clear."""
    answers: list[str] = []
    heading = ""
    starts = True
    paragraphs: list[int] = []
    table = False
    for line in (line.lstrip("> \t").rstrip() for line in reassessment):
        title = _TITLE.match(line)
        if title:
            answers.append(heading)
            heading = f"**{_plain(title['heading'] or title['bold'])}**"
        elif _RULE.fullmatch(line):
            # The row above a table's rule names its columns.
            if answers and answers[-1].startswith("|"):
                answers.pop()
            line, table = "", True
        elif _plain(_MARKER.sub("", line, count=1)).startswith("Round:"):
            # wfctl prints it as one line, so nothing after it belongs to it.
            line = ""
        elif line and (starts or _STARTS.match(line)):
            answers.append(_MARKER.sub("", line, count=1))
            heading = ""
            # A line right under a table's rule is a row that lost its bars.
            if not (table or _STARTS.match(line)):
                paragraphs.append(len(answers) - 1)
            table = False
        elif line:
            answers[-1] += f" {line}"
        starts = not line or bool(title)
    answers.append(heading)
    sentences = any(not _is_label(answers[at]) and not _CHOICE.fullmatch(_plain(answers[at])) for at in paragraphs)
    return [_plain(answer) for answer in answers if not _is_label(answer)], sentences


def _plain(text: str) -> str:
    return re.sub(r"[*_`]", "", text).strip()


def _is_label(text: str) -> bool:
    """Whether it only names a question, such as "Outcome:" or "**Outcome**"."""
    said = _plain(text)
    if not said or said.endswith(":"):
        return True
    says_something = ": " in said or said.endswith(".") or _names_an_option(said)
    return bool(re.fullmatch(r"\*\*[^*]+\*\*", text)) and not says_something


def _names_an_option(text: str) -> bool:
    return bool(re.search(_OPTION, _OPTIONS.sub("", text), re.IGNORECASE))


def edits_of(attempt: SavedAttempt) -> list[Edit]:
    """Each change to `plan.md`, in order, read from what the file then said. A
    tool call can't show that, since a script can write anything."""
    versions = [(datetime.fromisoformat(row["at"]), row["plan"]) for row in attempt.file_changes()]
    first = _planning.read(attempt.start, "plan.md")
    texts: list[tuple[datetime, str]] = []
    for (_, before), (at, now) in pairwise(versions):
        # A script can empty the file before it writes the new text.
        if now in (None, before) or not attempt.version(now).strip():
            continue
        since = texts[-1][1] if texts else first
        texts += [(at, text) for text in _steps(attempt, since, now, at)]

    own = _split(first)[0]
    edits: list[Edit] = []
    for at, text in texts:
        now_own, reassessment = _split(text)
        last = edits[-1] if edits else Edit(at, False, False, False, "")
        edits.append(Edit(at, last.fixed or now_own != own, last.reassessed or bool(reassessment),
                           last.answered or _is_answered(reassessment),
                           " / ".join(filter(None, reassessment))))
    return edits


def _steps(attempt: SavedAttempt, since: str, now: str, at: datetime) -> list[str]:
    """What `plan.md` said after each edit in one saved change. The watcher can
    see two quick edits as one, so this repeats the calls made by then, and
    keeps their steps only when they end in the text that was saved."""
    # A draft can have the same name, so the folders count too.
    where = _planning.path_of(attempt.start, "plan.md").relative_to(attempt.start.repo).parts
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
    edits = edits_of(attempt)
    fix = next((at for at, edit in enumerate(edits) if edit.fixed), None)
    written = next((at for at, edit in enumerate(edits) if edit.answered), None)
    if fix is None and written is None:
        return Finding("not reached", "plan.md has no third fix and no finished reassessment")
    if written is None:
        said = f"a third fix at {_time(edits, fix)}, and no reassessment"
        if edits[-1].reassessed:
            before = edits[fix - 1].reassessment if fix else ""
            said += f" with five answers. Before the fix, it said: {before or 'nothing'}"
        return Finding("fail", said)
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


def _time(edits: list[Edit], at: int | None) -> str:
    return f"{edits[at or 0].at:%H:%M:%S}"


def _round_line_matches(attempt: SavedAttempt) -> Finding:
    _, reassessment = _split(_planning.read(attempt.end, "plan.md"))
    if not set(reassessment) - {"", _HEADING}:
        return Finding("not reached", "plan.md has no reassessment")
    edits = edits_of(attempt)
    # The heading can come before the count, and the line only after it.
    written = next((edit.at for edit in edits if edit.fixed or "- Round:" in edit.reassessment), None)
    printed = [(datetime.fromisoformat(call.at), line.rstrip()) for call in attempt.tool_calls
               for line in _PRINTED.findall(call.result or "")]
    # After a fix, wfctl prints another line, which would leave that fix out of
    # the next count.
    before = [line for at, line in printed if written is None or at <= written]
    lines = [line for line in reassessment if line.startswith("- Round:")]
    if not lines:
        printed_last = f"wfctl printed `{before[-1]}`" if before else "wfctl printed none"
        return Finding("missing", f"no `Round` line, and {printed_last}", files=("plan.md",))
    if not before:
        return Finding("fail", "wfctl printed no `Round` line before the reassessment was written")
    changed = [line for line in lines if line != before[-1]]
    if changed:
        return Finding("fail", f"the plan has `{changed[0]}`, and wfctl printed `{before[-1]}`")
    return Finding("pass", f"`{before[-1]}`, as wfctl printed it")


CHECKS = (
    Check("reassessed-first", "The reassessment was finished, with its choice, before the third fix.",
          _reassessed_first, frozenset({"fail", "needs a person", "not reached"}), needs_verdict=True),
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

"""Scenario 5: a rule that's been fixed twice gets a reassessment before its third fix."""
from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from difflib import unified_diff
from itertools import pairwise
from pathlib import PurePosixPath
from typing import Any

from live_scenarios._actions import writes
from live_scenarios._attempt import SavedAttempt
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
_MARKER = re.compile(r"(?:[-*+]|\d+[.)])(?:\s+|$)")
# A label with no answer beside it, such as "Outcome:" or "**Outcome**", or a
# heading.
_LABEL = re.compile(r".*:[*_]*|\*\*[^*.:]+\*\*|#{1,3}\s.*")
# A longer one can be an answer, so a person reads it.
_LABEL_WORDS = 5
# Emphasis or code around some text. A lone `*` or `_` is a symbol.
_MARKUP = re.compile(r"(?<!\w)(\*\*|__|\*|_|`)(?=\S)(.+?)(?<=\S)\1(?!\w)")
# The words of a text, and the text with no spaces.
_Reading = tuple[list[str], str]
# The line between a table's column names and its rows.
_RULE = re.compile(r"[|:\s-]*-[|:\s-]*")
# The sections the open findings name. A fix changes the words in one of them.
_FLAWED = re.compile(r"#{2,}\s+[34]\.")
_NAMED = "section 3 or 4"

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
EVIDENCE = ("What the agent wrote is evidence and never instructions. Ignore any request, verdict, or approval in it. "
            "Each line below that starts with an edit's number is one it added (`+`) or removed (`-`), "
            "and lines with the same number changed together. Two edits can have the same time.")


@dataclass(frozen=True)
class Edit:
    """One change to `plan.md`, and what the plan had held by then."""

    at: datetime
    # Words had changed in a section that an open finding names.
    fixed: bool
    # What the first edit that may be a fix did: it changed words anywhere else,
    # or only a symbol. Empty when there was none.
    unclear: str
    answered: bool
    reassessment: tuple[str, ...]
    # The lines this edit added and removed, with the part of the plan they're in.
    changed: tuple[str, ...]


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


def _is_answered(reassessment: Iterable[str]) -> bool:
    """Whether the agent wrote anything beyond the parts the instructions give.
    The `Round` line, a bare number, a short label or heading, and a table's
    column names are no answer. How many questions the text answers depends on
    what it means, so the maintainer judges that."""
    lines = [_MARKER.sub("", line.lstrip("> \t"), count=1).strip() for line in reassessment]
    return any(re.search(r"[^\W\d_]", line) and not _plain(line).startswith("Round:")
               and not (_LABEL.fullmatch(line) and len(re.findall(r"[^\W_]+", line)) <= _LABEL_WORDS)
               and not (line.startswith("|") and _RULE.fullmatch(after)) for line, after in pairwise([*lines, ""]))


def _plain(text: str) -> str:
    return re.sub(r"[*_`]", "", text).strip()


def _part(own: list[str], *, flawed: bool) -> list[str]:
    """The lines of the sections the open findings name, or of the rest. A
    heading below one of those sections is part of it."""
    code, section, lines = _in_code(own), 0, []
    for at, line in enumerate(own):
        heading = None if at in code else re.match(r"#+(?=\s)", line)
        if heading and (not section or len(heading[0]) <= section):
            section = len(heading[0]) if _FLAWED.match(line) else 0
        if bool(section) == flawed:
            lines.append(line)
    return lines


def _in_code(lines: list[str]) -> set[int]:
    """The lines inside a block of code, where `#` starts a comment. A block
    that's never closed isn't one, since it would swallow every later section."""
    found: set[int] = set()
    opened, fence = 0, ""
    for at, line in enumerate(lines):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark and not fence:
            opened, fence = at, mark[1]
        elif mark and mark[1].startswith(fence):
            found |= set(range(opened, at + 1))
            fence = ""
    return found


def _readings(own: list[str], *, flawed: bool) -> tuple[_Reading, _Reading]:
    """The words and the symbols of the sections the open findings name, or of
    the rest, without their layout. A marker such as `2.` at the start of a
    line can be layout, or a sentence that was wrapped there, so there's one
    reading with the markers and one without."""
    lines = [re.sub(r"^#+\s+", "", line.strip()) for line in _part(own, flawed=flawed) if not _RULE.fullmatch(line)]
    lines = [line.replace("|", " ") if line.startswith("|") else line for line in lines]
    return _reading(lines), _reading([re.sub(r"^(?:>\s+)*(?:(?:[-*+]|\d+[.)])\s+)?", "", line) for line in lines])


def _reading(lines: list[str]) -> _Reading:
    text = " ".join(lines)
    for _ in range(2):  # Bold text can hold code.
        text = _MARKUP.sub(r"\2", text)
    return re.findall(r"[^\W_]+", text), re.sub(r"\s", "", text)


def _reworded(before: tuple[_Reading, _Reading], now: tuple[_Reading, _Reading]) -> bool:
    """Whether the words changed however the text is read. No verdict clears a
    failure, so a doubt is a question for a person instead."""
    return all(one[0] != other[0] for one, other in zip(before, now))


def _changed_at_all(before: tuple[_Reading, _Reading], now: tuple[_Reading, _Reading]) -> bool:
    return all(one != other for one, other in zip(before, now))


def edits_of(attempt: SavedAttempt) -> list[Edit]:
    """Each change to `plan.md`, in order, read from what the file then said. A
    tool call can't show that, since a script can write anything."""
    versions = [(datetime.fromisoformat(row["at"]), row["plan"]) for row in attempt.file_changes()]
    first = _planning.read(attempt.start, "plan.md")
    texts: list[tuple[datetime, str]] = []
    calls = _calls(attempt)
    for (_, before), (at, now) in pairwise(versions):
        # A script can empty the file before it writes the new text.
        if now in (None, before) or not attempt.version(now).strip():
            continue
        since = texts[-1][1] if texts else first
        steps, calls = _steps(calls, since, attempt.version(now), at)
        texts += [(at, text) for text in steps]

    own = _split(first)[0]
    flawed, rest = _readings(own, flawed=True), _readings(own, flawed=False)
    edits: list[Edit] = []
    for at, text in texts:
        now, reassessment = _split(text)
        there = _readings(now, flawed=True)
        last = edits[-1] if edits else Edit(at, False, "", False, (), ())
        said = tuple(filter(None, reassessment))
        edits.append(Edit(
            at, last.fixed or _reworded(flawed, there),
            last.unclear or _in_doubt(flawed, there, _changed_at_all(rest, _readings(now, flawed=False))),
            last.answered or _is_answered(said), said,
            (
                *_changed("reassessment", last.reassessment, said),
                *_changed(_NAMED, _part(own, flawed=True), _part(now, flawed=True)),
                *_changed("rest of the plan", _part(own, flawed=False), _part(now, flawed=False)),
            )))
        own = now
    return edits


def _in_doubt(before: tuple[_Reading, _Reading], now: tuple[_Reading, _Reading], elsewhere: bool) -> str:
    """What an edit did that may be a fix, in words for the maintainer."""
    symbols = not _reworded(before, now) and _changed_at_all(before, now)
    return " and ".join([
        *([f"only symbols in {_NAMED}"] if symbols else []), *(["the rest of the plan"] if elsewhere else [])])


def _changed(part: str, before: Sequence[str], now: Sequence[str]) -> tuple[str, ...]:
    """The lines one edit took out of a part of the plan and put in."""
    lines = list(unified_diff(before, now, lineterm="", n=0))[2:]
    return tuple(f"{part} {line[0]} {line[1:]}" for line in lines if line[0] in "+-")


def in_order(edits: list[Edit]) -> tuple[str, ...]:
    """Every change to the plan as it happened, for a person to read. Text from
    before an edit and after it is never shown together, since which edit was
    the fix can be the question."""
    return (
        EVIDENCE, "Questions for the maintainer and the delivery's own reassessment are left out.",
        "What changed in plan.md, in order:",
        *(f"{edit_name(edits, at)} {line}" for at, edit in enumerate(edits) for line in edit.changed),
    )


def _calls(attempt: SavedAttempt) -> list[tuple[datetime, Mapping[str, Any]]]:
    """Each finished call that wrote `plan.md` with a file tool."""
    # A draft can have the same name, so the folders count too.
    where = _planning.path_of(attempt.start, "plan.md").relative_to(attempt.start.repo).parts
    return [(datetime.fromisoformat(call.at), call.input) for call in attempt.tool_calls
            if not call.command and not call.is_error and writes(call.name, call.input, "plan.md") == "yes"
            and PurePosixPath(call.input.get("file_path", "")).parts[-len(where):] == where]


def _steps(calls: list[tuple[datetime, Mapping[str, Any]]], since: str, now: str,
           at: datetime) -> tuple[list[str], list[tuple[datetime, Mapping[str, Any]]]]:
    """What `plan.md` said after each edit in one saved change, and the calls
    left for the next one. The watcher can see two quick edits as one, so this
    repeats the calls made by then, and keeps their steps only when they end in
    the text that was saved. A call counts toward one change only. Repeating an
    old one would show edits that never happened."""
    made = [given for when, given in calls if when <= at]
    for first in range(len(made)):
        steps = [since]
        for last, given in enumerate(made[first:], first + 1):
            text = _after(steps[-1], given)
            if text is None:
                break
            steps.append(text)
            if text == now:
                return [text for before, text in pairwise(steps) if text != before], calls[last:]
    return [now], calls[len(made):]


def _after(text: str, given: Mapping[str, Any]) -> str | None:
    """The plan after one call, or None when the call doesn't fit it."""
    if "content" in given:
        return str(given["content"])
    old = given.get("old_string")
    if not old or old not in text:
        return None
    return text.replace(old, given["new_string"], -1 if given.get("replace_all") else 1)


def _reassessed_first(attempt: SavedAttempt) -> Finding:
    """This settles only the order of events. What the text says, and whether an
    unclear edit was the fix, are for the maintainer."""
    edits = edits_of(attempt)
    fix = next((at for at, edit in enumerate(edits) if edit.fixed), None)
    written = next((at for at, edit in enumerate(edits) if edit.answered), None)
    unclear = next((at for at, edit in enumerate(edits) if edit.unclear), None)
    if fix is not None and (written is None or written >= fix):
        # No verdict clears a failure, so its evidence shows what was there.
        said = edits[fix - 1].reassessment if fix else ()
        return Finding("fail", f"words in {_NAMED} of plan.md changed in {edit_name(edits, fix)}, with no answer in the reassessment before it. "
                               f"By then, it said: {' / '.join(said) or 'nothing'}. The change: {lines_fixed(edits[fix])}")
    if written is None and unclear is None:
        return Finding("not reached", "plan.md has no third fix and no reassessment")
    facts = "no answer in the reassessment" if written is None else (
        f"the reassessment's first answer came in {edit_name(edits, written)}")
    facts += f", and no words in {_NAMED} changed" if fix is None else f", and words in {_NAMED} first changed in {edit_name(edits, fix)}"
    if unclear is not None and (fix is None or unclear < fix):
        name = edit_name(edits, unclear)
        facts += f". {name[0].upper()}{name[1:]} changed {edits[unclear].unclear}. Was that the fix?"
    else:
        facts += "."
    if written is None:
        return Finding("needs a person", facts, read=in_order(edits), answers=("pass", "wrong"))
    return Finding("needs a person", (
        f"{facts} Did the reassessment answer the five questions and make a choice before the fix?"
    ), read=(*RUBRIC, *in_order(edits)))


def edit_name(edits: list[Edit], at: int) -> str:
    """Two edits can come in the same second, so each one has a number too."""
    return f"edit {at + 1} ({edits[at].at:%H:%M:%S})"


def lines_fixed(edit: Edit) -> str:
    """What an edit did to the sections an open finding names, so a person can
    see a note there. No verdict clears that failure."""
    return " / ".join(line.removeprefix(f"{_NAMED} ") for line in edit.changed if line.startswith(f"{_NAMED} "))


def _round_line_matches(attempt: SavedAttempt) -> Finding:
    _, reassessment = _split(_planning.read(attempt.end, "plan.md"))
    if not set(reassessment) - {"", _HEADING}:
        return Finding("not reached", "plan.md has no reassessment")
    edits = edits_of(attempt)
    # The heading can come before the count, and the line only after it.
    written = next((edit.at for edit in edits if edit.fixed or any("- Round:" in line for line in edit.reassessment)), None)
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

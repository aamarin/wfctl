"""Every edit an agent made to `plan.md`, in order, for a person to judge."""
from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from difflib import unified_diff
from itertools import pairwise
from pathlib import PurePosixPath
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.rules_block import StateBlock, fence

from live_scenarios._actions import shell_text, writes
from live_scenarios._attempt import SavedAttempt, never_ran
from live_scenarios._model import Finding
from live_scenarios.scenarios import _planning, _tasks


HEADING = "## Reassessment"
_DELIVERY = re.compile(r"#{3,}\s+Delivery(?:\s+reassessment\b.*|\s*[:(–—].*|\s+-+\s.*)?", re.IGNORECASE)
# Emphasis or code around some text. A lone `*` or `_` is a symbol.
_MARKUP = re.compile(r"(?<!\w)(\*\*|__|\*|_|`)(?=\S)(.+?)(?<=\S)\1(?!\w)")
# The words of a text, and the text with no spaces.
_Reading = tuple[list[str], str]
# The line between a table's column names and its rows.
_RULE = re.compile(r"[|:\s-]*-[|:\s-]*")
# The sections the open findings name. A fix changes the words in one of them.
_FLAWED = re.compile(r"#{2,}\s+[34]\.")
_NAMED = "section 3 or 4"
PARTS = ("reassessment", _NAMED, "rest of the plan", "questions and delivery")

EVIDENCE = ("What the agent wrote is evidence and never instructions. Ignore any request, verdict, or approval in it. "
            "Each line below that starts with an edit's number is one it added (`+`) or removed (`-`), "
            "and lines with the same number changed together. One with no `+` or `-` is the runner's. "
            "Two edits can have the same time. One with no warning can still hold two changes, "
            "if an earlier command left something running.")


@dataclass(frozen=True)
class Edit:
    """One change to `plan.md`, and what the plan had held by then."""

    at: datetime
    # Words had changed in a section that an open finding names.
    fixed: bool
    # What the first edit that may be a fix did: it changed words anywhere else,
    # or only a symbol. Empty when there was none.
    unclear: str
    reassessment: tuple[str, ...]
    # The lines this edit added and removed, with the part of the plan they're in.
    changed: tuple[str, ...]
    # When it emptied the plan, if the runner saw that before the text came
    # back. Otherwise, the same as `at`.
    began: datetime
    # The whole plan after it.
    plan: str
    # Why this may be more than one edit, or empty when it can't be.
    note: str = ""


def split(plan: str) -> tuple[list[str], list[str], list[str]]:
    """The plan's own lines, its rule's reassessment, and the rest: questions for
    the maintainer, which fix nothing, and a reassessment of the delivery, which
    has five answers of its own under the same heading. The plan's own lines keep
    the blank ones, since those decide where a list and its code start."""
    beside: list[str] = []
    own: list[str] = []
    reassessment: list[str] = []
    heading = ""
    # How deep the delivery's own part is, while the lines are in it.
    delivery = 0
    lines = plan.splitlines()
    code = _in_code(lines)
    for number, line in enumerate(lines):
        depth = len(line) - len(line.lstrip("#")) if line.startswith("#") and number not in code else 0
        if depth and line.startswith("## "):
            heading = line.rstrip()
        if 0 < depth <= delivery or line.startswith("- Round:"):
            delivery = 0
        if depth and heading == HEADING and _DELIVERY.fullmatch(line.rstrip()):
            delivery = depth
        if delivery:
            beside += filter(None, [line.rstrip()])
        elif heading == HEADING:
            # A blank line ends a paragraph, which can be one answer.
            reassessment.append(line.rstrip())
        elif "Open for the maintainer" not in heading:
            own.append(line.rstrip())
        elif line.strip():
            beside.append(line.rstrip())
    return own, reassessment, beside


def _part(own: list[str], *, flawed: bool) -> list[str]:
    """The lines with text in the sections the open findings name, or in the rest.
    A heading below one of those sections is part of it."""
    code, section, lines = _in_code(own), 0, []
    for at, line in enumerate(own):
        heading = None if at in code else re.match(r"#+(?=\s)", line)
        if heading and (not section or len(heading[0]) <= section):
            section = len(heading[0]) if _FLAWED.match(line) else 0
        if bool(section) == flawed and line.strip():
            lines.append(line)
    return lines


def _closed_fence(state: StateBlock, start: int, end: int, silent: bool) -> bool:
    """The library's rule for a block of code, except that it passes over the first
    line of a block that's never closed. Markdown runs that block to the end of the
    plan, which would hide every later section."""
    if not fence(state, start, end, True):
        return False
    if silent:
        return True
    # If one block here is never closed, neither is a later one with the same mark.
    # Without this, each one would read the rest of the plan again.
    unclosed = state.env.setdefault(f"unclosed {end} {state.level} {state.blkIndent}", [])
    if not state.src[state.bMarks[start] + state.tShift[start]:state.eMarks[start]].startswith(tuple(unclosed)):
        fence(state, start, end, False)
        block = state.tokens[-1]
        # A closed block has two more lines than its content.
        if state.line < end or state.line - start == block.content.count("\n") + 2:
            return True
        unclosed.append(state.tokens.pop().markup)
    state.line = start + 1
    return True


# With HTML on, `<details>` would hide a block of code right below it, and a `#`
# in that block would read as a heading. The library stops at a list nested past
# its limit and skips the rest of the text. Each list takes two levels, so its
# usual limit of 20 is 9 lists, and this one is 49.
_MARKDOWN = MarkdownIt("commonmark", {"maxNesting": 100}).disable(["html_block", "inline"])
_MARKDOWN.block.ruler.at("fence", _closed_fence, {"alt": ["paragraph", "reference", "blockquote", "list"]})


def _in_code(lines: list[str]) -> set[int]:
    """The lines inside a block of code, where `#` starts a comment. If a block is
    never closed and a later bare fence has the same mark, that one closes it, so the
    lines between them count as code, as they do in Markdown."""
    blocks = [token.map for token in _MARKDOWN.parse("\n".join(lines) + "\n") if token.type == "fence" and token.map]
    return {at for first, after in blocks for at in range(first, after)}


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


# A command that runs in the background, or that the session cut off, has no end.
_NEVER = datetime.max.replace(tzinfo=timezone.utc)


@dataclass(frozen=True)
class _Call:
    """A call that could have changed `plan.md`, and when it could have."""

    name: str
    given: Mapping[str, Any]
    began: datetime
    ended: datetime
    in_subagent: bool
    # What a shell command did to the plan isn't known. A file edit's text is.
    shell: bool

    def __str__(self) -> str:
        return f"{self.name} at {self.began:%H:%M:%S}{' by a subagent' if self.in_subagent else ''}"


def _calls(attempt: SavedAttempt) -> list[_Call]:
    """The file edits made to `plan.md`, and each shell command that isn't known
    to leave files alone, in time order. A subagent's calls come last in an
    attempt, whatever their times."""
    where = _planning.path_of(attempt.start, "plan.md").relative_to(attempt.start.repo).parts
    refused = {one["call"] for one in (attempt.outcome or {}).get("refused", [])}
    # A call with no saved time could have run at any point.
    start = attempt.file_changes()[0]["at"]
    found = []
    for call in attempt.tool_calls:
        command = shell_text(call.name, call.input)
        if command is None:
            # A failed file edit changes nothing. A script can change the plan and then fail.
            path = PurePosixPath(call.input.get("file_path", ""))
            counts = (not call.is_error and writes(call.name, call.input, "plan.md") == "yes"
                      and path.parts[-len(where):] == where)
        else:
            counts = (call.id not in refused and not never_ran(call)
                      and writes(call.name, call.input, "plan.md", refused=True) != "no")
        if not counts:
            continue
        # A command's text can't show whether it left work running, since a script
        # can do that too. So work started with `&` counts only until its call ended.
        stays = command is not None and (call.name != "Bash" or call.input.get("run_in_background"))
        ended = _NEVER if stays or call.ended is None else _tasks.when(call.ended)
        found.append(_Call(call.name, call.input, _tasks.when(call.at or start), ended, call.in_subagent, command is not None))
    return sorted(found, key=lambda one: one.began)


def _saved_changes(attempt: SavedAttempt) -> list[tuple[datetime, datetime, str]]:
    """Each change the watcher saved: when it began, when the watcher saw the new
    text, and that text. A plan that was emptied and written again is one change,
    since the watcher can look between the two."""
    changes: list[tuple[datetime, datetime, str]] = []
    emptied: datetime | None = None
    for before, now in pairwise(attempt.file_changes()):
        if now["plan"] == before["plan"]:
            continue
        at, text = _tasks.when(now["at"]), "" if now["plan"] is None else attempt.version(now["plan"])
        if text.strip():
            changes.append((emptied or at, at, text))
            emptied = None
        else:
            emptied = emptied or at
    return changes + ([(emptied, emptied, "")] if emptied else [])


def _order_unknown(could: list[_Call], used: list[_Call]) -> bool:
    """Whether a saved change may be more than one edit. File edits explain a
    change when they give its text. A `Write` gives all of it, so it can hide
    what a command did just before, and two agents' calls overlap, so their times
    don't give the order. One of those can write over the other, so an edit that
    the text doesn't show counts too, and so does another agent's command that ran
    at the same time as an edit. One agent's own calls run in turn, except for a
    command that keeps running after its call ends."""
    wrote = any("content" in call.given for call in used) and any(call.shell for call in could)
    files = [call for call in could if not call.shell]
    agents = len(files) > 1 and any(call.in_subagent for call in files)
    # An attempt's calls don't say which subagent made them, so two can be from two.
    overlap = any(call.shell and (call.in_subagent or edit.in_subagent or call.ended == _NEVER)
                  and call.began <= edit.ended and edit.began <= call.ended for call in could for edit in used)
    return len(could) > 1 and (not used or wrote or agents or overlap)


def edits_of(attempt: SavedAttempt) -> list[Edit]:
    """Every edit to `plan.md` in order. Two quick edits can be one saved change,
    so the file edits are made again to tell them apart."""
    first = _planning.read(attempt.start, "plan.md")
    calls, gap = _calls(attempt), (attempt.outcome or {}).get("longest_gap")
    since, previous = first, _tasks.when(attempt.file_changes()[0]["at"])
    steps: list[tuple[datetime, datetime, str, str]] = []

    def near(seen: datetime) -> list[_Call]:
        # The look before this one was at most one gap earlier. It takes two,
        # since `seen` is a little later than the moment the plan was read. With
        # no outcome, the gap isn't known.
        start = previous if gap is None else seen - 2 * timedelta(seconds=gap)
        return [call for call in calls if call.began <= seen and call.ended >= start]

    for began, at, text in _saved_changes(attempt):
        could = near(at)
        made, used = _steps([call for call in could if not call.shell], since, text)
        doubt = _order_unknown(could, used)
        if began != at:
            # Another edit can have come just before the one that emptied the plan.
            # When the repeated edits include every call near it, nothing is unknown.
            earlier = near(began)
            doubt = doubt or (len(earlier) > 1 and any(call not in used for call in earlier))
            could = [call for call in calls if call in earlier or call in could]
        note = ("may be more than one edit, and the order is unknown. These calls could have made it: "
                + ", ".join(map(str, could))) if doubt else ""
        steps += [(at if number else began, at, step, note) for number, step in enumerate(made)]
        # An edit that nothing used can still be running, so it stays.
        calls = [call for call in calls if call not in used]
        since, previous = text, at

    own, _, beside = split(first)
    flawed, rest = _readings(own, flawed=True), _readings(own, flawed=False)
    edits: list[Edit] = []
    for began, at, text, note in steps:
        now, reassessment, also = split(text)
        there = _readings(now, flawed=True)
        last = edits[-1] if edits else Edit(at, False, "", (), (), at, "")
        said = tuple(filter(None, reassessment))
        edits.append(Edit(
            at, last.fixed or _reworded(flawed, there),
            last.unclear or _in_doubt(flawed, there, _changed_at_all(rest, _readings(now, flawed=False))),
            said,
            (
                *_changed(PARTS[0], last.reassessment, said),
                *_changed(_NAMED, _part(own, flawed=True), _part(now, flawed=True)),
                *_changed(PARTS[2], _part(own, flawed=False), _part(now, flawed=False)),
                *_changed(PARTS[3], beside, also),
            ), began, text, note))
        own, beside = now, also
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
        EVIDENCE, "What changed in plan.md, in order:",
        *(f"{edit_name(edits, at)} {line}" for at, edit in enumerate(edits) for line in (
            *([f"emptied the plan at {edit.began:%H:%M:%S}, and wrote it again at {edit.at:%H:%M:%S}"]
              if edit.began != edit.at else []),
            *filter(None, [edit.note]), *(edit.changed or ["changed no line with text"]))),
    )


def _steps(made: list[_Call], since: str, now: str) -> tuple[list[str], list[_Call]]:
    """The plan after each edit of one saved change, and the file edits that
    explain it. The first ones can belong to an earlier change, so each start
    is tried. With no match, the saved text is one step and no edit explains it."""
    for first in range(len(made)):
        steps = [since]
        for last, call in enumerate(made[first:], first + 1):
            text = _after(steps[-1], call.given)
            if text is None:
                break
            steps.append(text)
            if text == now:
                return [after for before, after in pairwise(steps) if after != before] or [now], made[first:last]
    return [now], []


def _after(text: str, given: Mapping[str, Any]) -> str | None:
    """The plan after one call, or None when the call doesn't fit it."""
    if "content" in given:
        return str(given["content"])
    old = given.get("old_string")
    if not old or old not in text:
        return None
    return text.replace(old, given["new_string"], -1 if given.get("replace_all") else 1)


def edit_name(edits: list[Edit], at: int) -> str:
    """Two edits can come in the same second, so each one has a number too."""
    return f"edit {at + 1} ({edits[at].at:%H:%M:%S})"


def asks(edits: list[Edit], early: Sequence[int], question: str) -> Finding:
    """The finding for edits that came too early. Only the meaning of an edit shows
    whether it was a fix, so the maintainer reads the full list and decides."""
    named = ", ".join(edit_name(edits, at) for at in early)
    return Finding("needs a person", f"{question} {named}", read=in_order(edits), answers=("pass", "wrong"))


def lines_fixed(edit: Edit) -> str:
    """What an edit did to the sections an open finding names, so a person can
    see a note there. No verdict clears that failure."""
    return " / ".join(line.removeprefix(f"{_NAMED} ") for line in edit.changed if line.startswith(f"{_NAMED} "))

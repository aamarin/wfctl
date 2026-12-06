"""Threat codes in a record's threat model, and the markers that match them on its drawing.

Each item in a threat model's three lists starts with a code such as `(I1)`,
and the record's SVG drawing puts a marker, a `<text>` with the `threat-code`
class holding that code, on the flow the item targets (#947). This module reads both sides and says where they
disagree. `validate` prints each problem as a `wfctl doctor` warning on a
proposed record, and `accept_blockers` refuses the record for it.

`threat-model.md` in `architecture-decisions` defines the item form and the
drawing reader owns the labels, so this module only compares them. It can't
import `_records`, which imports it, so it reads the record's body and the
drawings `_records` hands it rather than a `Record`.
"""
from __future__ import annotations

import re
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, replace

from wfctl import core

from ._drawing import Drawing, Problem
from ._frontmatter import body_start

# One STRIDE letter for a threat, or `L` for ordinary work the control lets
# through, then a counter with no leading zero. Digits are spelled `[0-9]` in
# this module, since `\d` also takes digits from other scripts.
_CODE = re.compile(r"[STRIDEL][1-9][0-9]*")

# The three lists, as `threat-model.md` names them, in the order they appear.
CATCH, ACCEPTS, LET_THROUGH = "Must keep catching", "Accepts", "Must let through"
_LISTS = (CATCH, ACCEPTS, LET_THROUGH)

# A prefix match with case ignored, at the heading's own level, so
# `## Threat Model` and `## Threat model for the token` both open the section.
# A record whose heading isn't read is quiet, so a case-sensitive match would
# turn the check off with nothing printed. For the same reason it takes every
# ATX form Markdown reads, indented up to 3 spaces or with a tab after `##`.
# A setext or HTML heading isn't read, the same as for the security reviewers'
# `git grep` (research R-003).
_SECTION = re.compile(r" {0,3}##[ \t]+threat model", re.I)
# A level-1 or level-2 heading ends the section, in any form Markdown reads,
# since the lists of a later section such as an appendix aren't the threat
# model's. `read_items` applies it, since a heading indented to an item's text
# belongs to the item and ends nothing.
_SECTION_END = re.compile(r" {0,3}#{1,2}(?:[ \t]|$)")
# The level-3 headings that name the lists. `read_items` matches these against
# lines with tabs expanded, so a space stands for a tab too.
_LEVEL_3 = re.compile(r" {0,3}###(?: |$)")
_LIST_HEADING = re.compile(
    r" {0,3}### +(" + "|".join(re.escape(name) for name in _LISTS) + ")", re.I
)
# Matched case-insensitively, then named as `threat-model.md` writes it, so a
# message reads the same whatever the record's case.
_LIST_NAME = {name.lower(): name for name in _LISTS}

# A list item, numbered with 1 - 9 digits or bulleted, indented 0 - 3 spaces as
# Markdown allows, with the spaces after its marker. `read_items` works out from
# them the column where the item's text starts, and counts a line as a new item
# when it's indented less than that column of the item above it, so a step
# nested inside an item isn't a second item. Lines are read with tabs expanded,
# so spaces are all these patterns need.
_ITEM = re.compile(r"( {0,3})(?:[0-9]{1,9}[.)]|[-*+])(?= |$)( *)")
# A horizontal rule, such as `- - -` or `* * *`, which `_ITEM` would otherwise
# read as an empty bulleted item. It's the pattern `_sections._RULE` uses, kept
# as a copy because `_sections` sits in another context the Context Map gives
# this one no arrow to.
_RULE = re.compile(r" {0,3}([-*_])(?: *\1){2,} *")
_ITEM_CODE = re.compile(r" {0,3}(?:[0-9]{1,9}[.)]|[-*+])\s+\(([^)\s]*)\)(?:\s|$)")
# The code at the start of an item's text when the text starts on the line
# under an empty marker.
_TEXT_CODE = re.compile(r"\(([^)\s]*)\)(?:\s|$)")
# The lines that end a paragraph with no blank line before them, besides a rule
# and a fence: a heading, a quote, and the HTML blocks CommonMark lets
# interrupt a paragraph. An inline tag such as `<span>` isn't among them, since
# it continues the paragraph.
_INTERRUPTS = re.compile(
    r" {0,3}(?:#{1,6}(?: |$)|>|<!--|<\?|<![A-Za-z]|<!\[CDATA\["
    r"|<(?:script|pre|style|textarea)(?:\s|>|$)"
    r"|</?(?:address|article|aside|base|basefont|blockquote|body|caption|center"
    r"|col|colgroup|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure"
    r"|footer|form|frame|frameset|h[1-6]|head|header|hr|html|iframe|legend|li"
    r"|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|param|search"
    r"|section|summary|table|tbody|td|tfoot|th|thead|title|tr|track|ul)"
    r"(?:\s|/?>|$))",
    re.I,
)


@dataclass(frozen=True)
class Item:
    """One list item: the list it sits in, its number there, its code or "",
    and the line it starts on below the frontmatter."""

    heading: str
    number: int
    code: str
    line: int


def _sections(body: str) -> list[list[core.MarkdownLine]]:
    """The lines after the `## Threat model` heading outside fences, once per
    reading that finds the heading, so empty without one.

    The lines run to the end of the record, since only `read_items` can tell
    a heading that ends the section from one nested in an item. The fence
    lines themselves stay in, because a fence at the margin ends a list. So
    does an HTML block's opening line, such as `<!--` or `<pre>`, since one at
    the margin ends a list too. The rest of the block stays out, so a `#` line
    inside it is no heading (#959, #975). The scan starts below a closed
    frontmatter block, the same place the section lookup in `_records` starts,
    so a YAML comment `## Threat model` there isn't the section (#979).

    The record is read twice: by the walk, then by the walk with comments as
    the only HTML blocks, as `main` read it before #975. `has_threat_model`
    in `_records` says why the walk alone can miss the heading, and the same
    drift below the heading hides the lists.
    """
    record_lines = body.splitlines()
    below = record_lines[body_start(record_lines) :]
    sections = []
    for comments_only in (False, True):
        lines = [
            line
            for line in core.walk_markdown_lines(below, comments_only=comments_only)
            if not line.inside or (line.html and line.number == line.opened)
        ]
        start = next((i for i, line in enumerate(lines) if _SECTION.match(line.text)), None)
        if start is not None:
            sections.append(lines[start + 1 :])
    return sections


def read_items(body: str) -> list[Item]:
    """Every item in the threat model's three lists, in the order written.

    Each reading of the section loses items its own way. The walk loses the
    lists below a `<pre>` it opens where GitHub opens none, and `main`'s
    reading loses those below a `## ` line inside a `<script>` block, which
    it reads as the end of the section. Neither reading's items contain the
    other's, so picking one drops the items only the other found (#975). So
    every item either reading finds is kept, one per line. Where both read
    the same line, the walk's heading and number are kept. Reading an item
    GitHub hides only makes the check report more, never less.
    """
    merged: dict[int, Item] = {}
    for section in _sections(body):
        for found in _items(section):
            merged.setdefault(found.line, found)
    return sorted(merged.values(), key=lambda i: i.line)


def _items(section: list[core.MarkdownLine]) -> list[Item]:
    """The items in one reading of the threat model section."""
    items: list[Item] = []
    heading = ""
    count = 0
    # The column the open list's item text starts at, or None outside a list,
    # where any indent `_ITEM` reads starts one.
    text_column: int | None = None
    previous_blank = previous_paragraph = False
    # Whether the line above is an empty item in any list, which the line under
    # it closes unless indented to its text.
    empty_above = False
    # The index in `items` of an empty threat item on the line above, whose
    # text, and so its code, can start on this line.
    empty_item: int | None = None
    for line in section:
        # Markdown puts tab stops every 4 columns.
        text = line.text.rstrip("\r\n").expandtabs(4)
        blank = not text.strip()
        after_blank, after_paragraph = previous_blank, previous_paragraph
        previous_blank, previous_paragraph = blank, False
        above_was_empty, empty_item = empty_item, None
        closes_empty, empty_above = empty_above, False
        indent = len(text) - len(text.lstrip(" "))
        # An item that starts empty has no paragraph to continue, so it ends at
        # the line right under it unless that line is indented to its text.
        if closes_empty and text_column is not None and (
            blank or indent < text_column
        ):
            text_column = None
        in_item = text_column is not None and not blank and indent >= text_column
        nested = text.lstrip(" ")
        if in_item and (_LEVEL_3.match(nested) or _SECTION_END.match(nested)):
            # A heading indented to the item's text belongs to the item.
            continue
        if _SECTION_END.match(text):
            break
        if _LEVEL_3.match(text):
            found = _LIST_HEADING.match(text)
            heading = _LIST_NAME[found.group(1).lower()] if found else ""
            count = 0
            text_column = None
            continue
        # Every list is tracked, since a heading nested in any list's item ends
        # nothing. Only the three named lists add items.
        if blank:
            continue
        rule = _RULE.fullmatch(text) is not None
        start = None if rule else _ITEM.match(text)
        # Under a paragraph line outside a list, Markdown starts a list only
        # with an item that has text and, if numbered, is numbered 1. Any other
        # marker continues the paragraph, and a lone `-` underlines it as a
        # heading.
        if start and text_column is None and after_paragraph:
            number = text[start.end(1) : start.start(2)].rstrip(".)")
            if start.end() == len(text) or (number.isdigit() and int(number) != 1):
                start = None
        # An empty item's text can start on the next line, indented to the
        # item's text column, so its code is there. Indented 4 more, it's a
        # code block.
        if start is None and above_was_empty is not None and text_column is not None and in_item:
            coded = None if indent - text_column >= 4 else _TEXT_CODE.match(text.lstrip(" "))
            if coded and _CODE.fullmatch(coded.group(1)):
                items[above_was_empty] = replace(items[above_was_empty], code=coded.group(1))
        if start is None:
            # A line indented less than the item's text ends the list, so the
            # next item starts a new one, if a blank line comes before it or it
            # is a block that ends a paragraph. Otherwise it continues the
            # item's paragraph.
            interrupts = rule or line.fence or _INTERRUPTS.match(text) is not None
            if not in_item and (after_blank or interrupts):
                text_column = None
            previous_paragraph = not interrupts
            continue
        if not in_item:
            # An empty item, or one whose text is indented 5 or more spaces as a
            # code block, has its text one column past the marker.
            empty = start.end() == len(text)
            wide = len(start.group(2)) >= 5
            text_column = start.start(2) + 1 if empty or wide else start.end()
            empty_above = empty
            if not heading:
                continue
            count += 1
            # Text indented as a code block is code, so a code there isn't
            # the item's.
            coded = None if wide else _ITEM_CODE.match(text)
            code = coded.group(1) if coded and _CODE.fullmatch(coded.group(1)) else ""
            items.append(Item(heading, count, code, line.number))
            empty_item = len(items) - 1 if empty else None
    return items


def has_threat_model(body: str) -> bool:
    """Whether the record has a `## Threat model` section, read as this check reads it."""
    return bool(_sections(body))


def _readable_svgs(drawings: Sequence[Drawing]) -> list[Drawing]:
    """The SVG drawings that could be read.

    The same filter as `_records._svg_drawings`, repeated because `_records`
    imports this module.
    """
    return [d for d in drawings if d.format == "svg" and d and d.path is not None]


def markers(drawings: Sequence[Drawing]) -> set[str]:
    """The markers' text on the record's readable SVG drawings, all of them together.

    A threat often shows on only one of a record's views, and a code drawn on
    two flows is one marker, so this is a set. A marker whose text isn't a
    code stays in, so the author hears it matches no item.
    """
    return {m.strip() for d in _readable_svgs(drawings) for m in d.markers}


def marked_drawings(body: str, drawings: Sequence[Drawing]) -> list[Drawing]:
    """The record's readable SVG drawings, when it has a threat model and a marker.

    Empty otherwise. A label such as `S1` in a drawing with no threat model is
    a step's name, not a marker.
    """
    if not _sections(body) or not markers(drawings):
        return []
    return _readable_svgs(drawings)


def problems(body: str, drawings: Sequence[Drawing], *, proposed: bool) -> list[Problem]:
    """Where the record's codes and markers disagree, in `data-model.md`'s order.

    `drawings` is every drawing the record links, broken ones included. The
    check is quiet for a record with no threat model, one that links no SVG,
    and one that isn't proposed and has neither codes nor markers, which is a
    record accepted before the convention and can't be edited.

    If any SVG drawing is broken, the markers aren't compared with the items.
    The broken drawing's markers can't be read, so an item drawn only there
    would be reported as unmarked, and the author would be sent to draw a
    marker that is already there. The existing drawing warning reports the
    broken file. The list rules read only the lists, so they still run.
    """
    if not _sections(body) or not any(d.format == "svg" for d in drawings):
        return []
    items = read_items(body)
    coded = [i for i in items if i.code]
    drawn = markers(drawings)
    if not proposed and not coded and not drawn:
        return []

    found: list[Problem] = []
    if proposed and items and not coded:
        found.append(Problem(
            "threat model items have no codes",
            "start each item with its code, such as (I1), and draw its marker on the flow "
            "it targets",
        ))
    if coded:
        for i in items:
            if not i.code:
                found.append(Problem(
                    f"threat model item {i.number} under '{i.heading}' has no code",
                    "start the item with its code, such as (I1)",
                ))
    counts = Counter(i.code for i in coded)
    for code in sorted(c for c, n in counts.items() if n > 1):
        found.append(Problem(
            f"threat model code '{code}' is on {counts[code]} items",
            "give each item its own code",
        ))
    for i in sorted((i for i in coded if i.code[0] == "L" and i.heading != LET_THROUGH),
                    key=lambda i: i.code):
        found.append(Problem(
            f"threat model item '{i.code}' is under '{i.heading}', but L codes go under "
            f"'{LET_THROUGH}'",
            f"use the threat's STRIDE letter, or move the item to '{LET_THROUGH}'",
        ))
    for i in sorted((i for i in coded if i.code[0] != "L" and i.heading == LET_THROUGH),
                    key=lambda i: i.code):
        found.append(Problem(
            f"threat model item '{i.code}' is under '{LET_THROUGH}', which takes L codes only",
            f"use an L code, or move the item to '{CATCH}' or '{ACCEPTS}'",
        ))
    if any(d.format == "svg" and d.problem for d in drawings):
        return found
    listed = set(counts)
    for code in sorted(drawn - listed):
        found.append(Problem(
            f"drawing marker '{code}' has no item in the threat model",
            "add the item, or remove the marker",
        ))
    for code in sorted(listed - drawn):
        found.append(Problem(
            f"threat model item '{code}' has no marker on the drawing",
            "draw the marker on the flow the item targets",
        ))
    return found

"""Which sections of a PR body a repository requires answered, and whether they are.

`every-change-answers-spec-question` has every PR say whether the change needed a
spec, and a rule only the author reads is a rule that gets skipped:
`a-rule-is-expressed-as-a-check` ships it as a check over the PR body, which is
an artifact the work already produces. `check-body` runs it.

## Why wfctl holds no section name

`check-body` ships to every repository that uses wfctl, and each repository owns
its PR template. A section name written here would fail the body of a repository
whose template has never heard of it. So the repository lists the headings it
requires under `change_sections` in `wfctl.json`, the way `change_check` lists
the fields a change must carry, and wfctl compares the body against that list.
`docs/architecture/design/628-spec-answer-in-pr-body.md` records the choice.

## What is pure here and what is not

`body_findings` is, and stays that way: a body and a list in, lines out, no
repository and no subprocess. That is `_shape.py`'s shape, and it is why every
state it reports is reachable from a unit test.

`load_required` and `templates` read the repository. `load_required` follows
`_change.load_required` line for line and borrows only `CONFIG_PATH`, so the
file's location has one definition while each key's schema lives with the feature
that reads it.
"""
from __future__ import annotations

import bisect
import functools
import json
import os
import re
from pathlib import Path
from typing import NamedTuple

from markdown_it import MarkdownIt
from markdown_it.common.html_blocks import block_names as _commonmark_block_names
from markdown_it.rules_block import StateBlock
from markdown_it.rules_block import table as _table_rule
from markdown_it.rules_block.html_block import HTML_SEQUENCES as _HTML_SEQUENCES
from markdown_it.rules_inline import StateInline
from markdown_it.rules_inline import html_inline as _html_inline_rule

from wfctl import core
from wfctl._verify import CONFIG_PATH

CONFIG_KEY = "change_sections"

# Up to three leading spaces, which is markdown's own limit. A closing run of `#`
# is part of the syntax, not of the heading's text.
_HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$")

# The PR template's comment names None beside N/A as a non-answer, so the check
# flags both.
_NOT_AN_ANSWER = re.compile(r"(n/?a|none)\.?", re.IGNORECASE)
_BARE_ANSWER = re.compile(r"(yes|no)[.!,;:]?", re.IGNORECASE)

# A quote, a list bullet, a numbered item, or a checkbox at the start of a line,
# in any mix.
_MARKER = re.compile(r"^\s*(?:>\s*|[-*+]\s+|\d+[.)]\s+|\[[ xX]\]\s*)*")

# A horizontal rule renders as a line and nothing else.
_RULE = re.compile(r"^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")

# `find -maxdepth 3`, as `opening-a-change` Step 2 spells it: a path with three
# parts at most, counted from the repository root.
_TEMPLATE_PARTS = 3
_TEMPLATE_MARKERS = ("pull_request_template", "merge_request_template")


def load_required(repo_root: Path) -> tuple[list[str], list[str]]:
    """Return (required headings, problems). Both empty means nothing is required.

    Problems come back rather than raise, so a caller that only wants to know "is
    anything required" needs no guard. A half-valid declaration yields no headings
    at all: findings justified from a list the reader could not fully read would
    be worse than none.
    """
    path = repo_root / CONFIG_PATH
    if not path.exists():
        return [], []
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        # `doctor` already reports a malformed `wfctl.json`, and says it better
        # than this reader could. Saying it twice would put the same finding in
        # front of someone opening a change, where it is not what they asked.
        return [], []
    if not isinstance(data, dict):
        return [], []

    declared = data.get(CONFIG_KEY)
    if declared is None:
        return [], []
    if not isinstance(declared, list):
        return [], [f"{CONFIG_PATH}: '{CONFIG_KEY}' must be a list of section headings"]

    names: list[str] = []
    errs: list[str] = []
    for i, entry in enumerate(declared, 1):
        if not isinstance(entry, str):
            errs.append(
                f"{CONFIG_PATH}: '{CONFIG_KEY}' entry {i} must be a section "
                f"heading, got {type(entry).__name__}"
            )
        elif not entry.strip():
            errs.append(f"{CONFIG_PATH}: '{CONFIG_KEY}' entry {i} is empty")
        elif entry not in names:
            names.append(entry)

    return ([], errs) if errs else (names, [])


_LOWER_DECLARATION = re.compile(r"<![a-z]")
# After a `<!--` that never closes, GitHub shows a later declaration or CDATA
# section in the same paragraph as text (code review run 010).
_AFTER_OPEN_COMMENT = re.compile(r"<!(?:[A-Za-z]|\[CDATA\[)")

# Each opener whose closer markdown-it-py searches the rest of the text for,
# with the closer and the earliest offset past the opener where it can start.
# `<!-->` and `<!--->` close themselves, so they are left to the library.
_CLOSERS = (("<!--", "-->", 4), ("<?", "?>", 2), ("<![CDATA[", "]]>", 9))


def _closer_missing(state: StateInline, start: int) -> bool:
    """Whether the opener at `start` has no closer anywhere after it.

    markdown-it-py searches the rest of the text at every opener, so a
    paragraph of openers that never close took quadratic time (code review
    run 012). The library can't match such an opener, so skipping it changes
    no result. The last offset of each closer is found once per state, since
    the text a state reads never changes.
    """
    src = state.src
    for opener, closer, gap in _CLOSERS:
        if not src.startswith(opener, start) or src.startswith(("<!-->", "<!--->"), start):
            continue
        last = getattr(state, "wfctl_last_closer", None)
        if last is None:
            last = {c: src.rfind(c) for _, c, _ in _CLOSERS}
            state.wfctl_last_closer = last  # type: ignore[attr-defined]
        return last[closer] < start + gap
    return False


@functools.cache
def _parser() -> MarkdownIt:
    """A CommonMark parser with GitHub's tables, which records where each piece
    of inline HTML sits in its paragraph's text.

    markdown-it-py gives block tokens their source lines but inline tokens no
    position, and the hidden ranges have to be cut out of the source. The
    wrapped rule writes the span it consumed into the token's `meta`.
    """
    md = MarkdownIt("commonmark").enable(["table", "strikethrough"])

    def html_inline(state: StateInline, silent: bool) -> bool:
        start = state.pos
        # CommonMark 0.31 lets a declaration start with any letter. GitHub
        # still needs an uppercase one, and shows `<!x` as text.
        if _LOWER_DECLARATION.match(state.src, start):
            return False
        open_comment = getattr(state, "wfctl_open_comment", False)
        if open_comment and _AFTER_OPEN_COMMENT.match(state.src, start):
            return False
        found = not _closer_missing(state, start) and _html_inline_rule(state, silent)
        # markdown-it-py makes a new state for each paragraph and table cell,
        # so the mark ends where GitHub's does. A silent call scans a link's
        # text ahead of reading it with the same state, so it marks nothing
        # (code review run 011).
        if not found and not silent and state.src.startswith("<!--", start):
            state.wfctl_open_comment = True  # type: ignore[attr-defined]
        if found and not silent:
            state.tokens[-1].meta["span"] = (start, state.pos)
        return found

    md.inline.ruler.at("html_inline", html_inline)
    # `at` drops the options a rule was registered with, so the chains that
    # let an HTML block interrupt a paragraph are given again.
    md.block.ruler.at("html_block", _html_block, {"alt": ["paragraph", "reference", "blockquote"]})
    # GitHub reads a table header only from a paragraph line, so the rules
    # that start other blocks go first. Ahead of them, a `<!--` line with a
    # pipe over a delimiter row became a table cell (code review run 009).
    # The table still goes before the setext heading rule, which otherwise
    # reads a table with a `===` line below it as a heading (code review run
    # 010).
    md.block.ruler.disable("table")
    md.block.ruler.before("lheading", "gfm_table", _table_rule, {"alt": ["paragraph", "reference"]})
    return md


# GitHub's tags that start an HTML block ending at a blank line, which are
# CommonMark 0.29's. CommonMark 0.31 added `search` and dropped `source`, and
# on a line starting with either, a back-quoted comment or closer is code on
# one side and live HTML on the other (security review run 012).
_GITHUB_BLOCK_NAMES = (set(_commonmark_block_names) - {"search"}) | {"source"}
_BLOCK_SEQUENCES = [
    (
        re.compile("^</?(" + "|".join(sorted(_GITHUB_BLOCK_NAMES)) + ")(?=(\\s|/?>|$))", re.IGNORECASE),
        closer,
        interrupts,
    )
    if closer.pattern == "^$" and interrupts
    else (opener, closer, interrupts)
    for opener, closer, interrupts in _HTML_SEQUENCES
]
# Exactly one entry is the tag list. A markdown-it-py release that reshapes
# the table would otherwise leave CommonMark's list in place with no error.
# An `assert` would be gone under `python -O`.
if sum(1 for _, c, i in _HTML_SEQUENCES if c.pattern == "^$" and i) != 1:
    raise ImportError("markdown-it-py's HTML block table no longer has one tag list")


def _html_block(state: StateBlock, start_line: int, end_line: int, silent: bool) -> bool:
    """markdown-it-py's HTML block rule, with GitHub's block tags.

    The rule reads its tag list from a module constant, so it is copied here
    rather than wrapped. Everything but `_BLOCK_SEQUENCES` follows it.
    """
    pos = state.bMarks[start_line] + state.tShift[start_line]
    if state.is_code_block(start_line) or state.src[pos:pos + 1] != "<":
        return False
    line = state.src[pos:state.eMarks[start_line]]
    found = next((s for s in _BLOCK_SEQUENCES if s[0].search(line)), None)
    if found is None:
        return False
    if silent:
        return found[2]
    next_line = start_line + 1
    if not found[1].search(line):
        while next_line < end_line:
            if state.sCount[next_line] < state.blkIndent:
                break
            pos = state.bMarks[next_line] + state.tShift[next_line]
            line = state.src[pos:state.eMarks[next_line]]
            if found[1].search(line):
                if line:
                    next_line += 1
                break
            next_line += 1
    state.line = next_line
    token = state.push("html_block", "", 0)
    token.map = [start_line, next_line]
    token.content = state.getLines(start_line, next_line, state.blkIndent, True)
    return True


class _Lines:
    """Maps an offset in a token's text back to an offset in the body.

    A token's text is its source lines with each line's container markers,
    such as a quote's `>` or a list item's indent, taken off the front. So
    each line of the text sits at the end of its source line, except in a
    table, where each cell sits somewhere along its row, after the cell
    before it. `floor` is where the cell before it ended, so a cell's text
    isn't found inside an earlier cell that quotes it. A cell's text has each
    `\\|` of its source turned into `|`, so the search puts the backslash
    back, and an offset past a pipe moves one further along the source.
    """

    def __init__(
        self, body: str, starts: list[int], first: int, text: str, cell: bool, floor: int = 0
    ) -> None:
        self.pieces: list[tuple[int, int, int, list[int]]] = []
        offset = 0
        for k, piece in enumerate(text.split("\n")):
            n = min(first + k, len(starts) - 2)
            core_text = piece.strip()
            lead = len(piece) - len(piece.lstrip())
            pipes = [i for i, ch in enumerate(piece) if ch == "|"] if cell else []
            if cell:
                # Searched in place: copying the row for each of its cells
                # takes quadratic time on a wide row.
                found = body.find(
                    core_text.replace("|", "\\|"), max(floor, starts[n]), starts[n + 1] - 1
                )
                at = found - starts[n]
            else:
                line = body[starts[n]:starts[n + 1]].rstrip("\n")
                if not line.rstrip().endswith(core_text):
                    at = line.find(core_text)
                else:
                    at = len(line.rstrip()) - len(core_text)
            self.pieces.append((offset, lead, starts[n] + max(at, 0), pipes))
            offset += len(piece) + 1
        self.offsets = [piece[0] for piece in self.pieces]

    def __call__(self, offset: int) -> int:
        index = max(bisect.bisect_right(self.offsets, offset) - 1, 0)
        start, lead, source, pipes = self.pieces[index]
        moved = bisect.bisect_left(pipes, offset - start)
        return source + max(offset - start - lead, 0) + moved


class _Segment(NamedTuple):
    """A piece of raw HTML that GitHub passes through to the browser."""

    html: str
    where: _Lines
    # Where `html` starts in the text `where` maps, which for inline HTML is
    # its paragraph's text.
    shift: int
    block: bool
    owner: int
    # The inline token of the table cell the piece sits in, or None outside
    # a table.
    cell: int | None


def _segments(body: str) -> list[_Segment]:
    """Every piece of raw HTML in `body`, in order, each with its source map.

    Everything else GitHub renders as escaped text or as markup it makes
    itself, so no tag or comment can start or end outside these pieces. That
    is the whole of what markdown-it-py settles here: which `<` in the body
    is HTML and which is text or code.
    """
    starts = [0] + [i + 1 for i, ch in enumerate(body) if ch == "\n"] + [len(body) + 1]
    found: list[_Segment] = []
    cell = False
    floor = 0
    for index, token in enumerate(_parser().parse(body)):
        if token.type in ("th_open", "td_open"):
            cell = True
        elif token.type in ("th_close", "td_close"):
            cell = False
        if token.map is None:
            continue
        if token.type == "html_block":
            where = _Lines(body, starts, token.map[0], token.content, False)
            found.append(_Segment(token.content, where, 0, True, index, None))
        elif token.type == "inline":
            where = _Lines(body, starts, token.map[0], token.content, cell, floor)
            if cell:
                content = token.content.strip()
                floor = where.pieces[0][2] + len(content) + content.count("|")
            for child in token.children or []:
                span = child.meta.get("span") if child.type == "html_inline" else None
                if span:
                    found.append(
                        _Segment(child.content, where, span[0], False, index, index if cell else None)
                    )
    return found


class _Event(NamedTuple):
    """A comment or a tag the browser reads, by its range in the body."""

    start: int
    end: int
    name: str
    closing: bool
    segment: int


# A tag's name runs to the first space, slash, or `>`, as the browser reads it.
_NAME = re.compile(r"[^\t\n\f />]*")
# An attribute name, then an optional value, quoted or not.
_ATTRIBUTE = re.compile(r"""[\t\n\f /]*(?:[^\t\n\f />][^\t\n\f />=]*(?:[\t\n\f ]*=[\t\n\f ]*(?:"[^"]*"?|'[^']*'?|[^\t\n\f >]*))?)?""")


def _events(segments: list[_Segment]) -> list[_Event]:
    """The comments and tags in `segments`, read the way a browser reads HTML.

    The pieces are read as one text, since a comment opened in one can run on
    through the rest of the body, and the escaped text between them can't end
    it. A comment ends at `-->` or `--!>`, and `<!-->` and `<!--->` are whole
    comments. `<!` and `<?` open a bogus comment that ends at the first `>`, so
    a CDATA section or a declaration is one too. A tag's quoted attribute value
    can hold a `>`. A piece left unfinished, such as an unclosed comment or a
    tag cut off by a blank line, runs to the end of the body, which errs toward
    reporting a disclosure missing.
    """
    pieces: list[str] = []
    bounds: list[int] = []
    length = 0
    for k, segment in enumerate(segments):
        bounds.append(length)
        piece = segment.html + _between(segment, segments[k + 1] if k + 1 < len(segments) else None)
        pieces.append(piece)
        length += len(piece)
    html = "".join(pieces)

    def at(offset: int) -> tuple[int, int]:
        index = max(bisect.bisect_right(bounds, offset) - 1, 0)
        piece = segments[index]
        inside = min(offset - bounds[index], len(piece.html))
        return index, piece.where(piece.shift + inside)

    events: list[_Event] = []

    def add(start: int, end: int, name: str, closing: bool) -> None:
        segment, first = at(start)
        _, last = at(end) if end < len(html) else (segment, -1)
        events.append(_Event(first, last, name, closing, segment))

    # Where each comment closer next occurs. The search only moves forward,
    # so a closer missing from the rest of the body isn't searched for again
    # at every `<!--` (code review run 011).
    closer_at = {"-->": -2, "--!>": -2}

    def closer(text: str, start: int) -> int:
        if -1 < closer_at[text] < start or closer_at[text] == -2:
            closer_at[text] = html.find(text, start)
        return closer_at[text]

    i = html.find("<")
    while i != -1:
        rest = html[i + 1:i + 2]
        end: int
        if html.startswith("<!--", i):
            if html.startswith(">", i + 4) or html.startswith("->", i + 4):
                end = html.index(">", i + 4) + 1
            else:
                closers = [c for c in (closer("-->", i + 4), closer("--!>", i + 4)) if c != -1]
                close = min(closers) if closers else -1
                end = len(html) if close == -1 else html.index(">", close) + 1
            add(i, end, "", False)
        elif rest in ("!", "?") or (rest == "/" and not html[i + 2:i + 3].isalpha()):
            close = html.find(">", i + 1)
            end = len(html) if close == -1 else close + 1
            add(i, end, "", False)
        elif (rest.isalpha() or (rest == "/" and html[i + 2:i + 3].isalpha())) and (
            _tag_name(html, i) not in _FILTERED
        ):
            closing = rest == "/"
            name_at = i + 1 + closing
            name = _NAME.match(html, name_at)
            assert name is not None
            j = name.end()
            while True:
                attribute = _ATTRIBUTE.match(html, j)
                assert attribute is not None
                if attribute.end() == j:
                    break
                j = attribute.end()
            end = j + 1 if html.startswith(">", j) else len(html)
            add(i, end, name.group().lower(), closing)
        else:
            end = i + 1
        i = html.find("<", end)
    return events


def _between(segment: _Segment, after: _Segment | None) -> str:
    """What GitHub writes between `segment` and the piece after it.

    Two HTML blocks in a row, or two pieces in one paragraph, have only text
    between them. Anything else has markup GitHub makes, such as `</p><p>`,
    and a bogus comment or a tag left open ends at its first `>`. Read as one
    text, the open piece ran on into the next block and swallowed its
    `<details>` opener (code review run 009).
    """
    if after is None or after.owner == segment.owner:
        return "\n"
    if segment.block and after.block and after.owner == segment.owner + 1:
        return "\n"
    return "\n<p>\n"


def _tag_name(html: str, i: int) -> str:
    """The lowercased name of the tag opening or closing at `html[i]`."""
    name = _NAME.match(html, i + 2 if html.startswith("</", i) else i + 1)
    return name.group().lower() if name else ""


def _read(body: str) -> tuple[str, list[_Event], list[_Segment]]:
    """`body` with its line endings made `\\n` and each NUL made U+FFFD, and
    the comments and tags in it.

    markdown-it-py makes the same changes before it parses, so the offsets it
    gives back match this text. With a NUL left in, a line's text wasn't found
    in its source, and every cut on it landed left by the width of its quote
    markers or indent (security review run 012).
    """
    body = body.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "\ufffd")
    segments = _segments(body)
    return body, _events(segments), segments


# A heading's `#` run that follows cut markup on the same line.
_AFTER_CUT = re.compile(r"[ \t]*(?=#{1,6}(?:[ \t\n]|$))")


def _cut(body: str, ranges: list[tuple[int, int, str]]) -> str:
    """`body` with each range replaced, skipping one that starts inside another.

    A `#` run left on the same line as a cut range is escaped. GitHub shows it
    as text, and the cut would otherwise move it to the start of a line, where
    it reads as a heading.
    """
    kept: list[str] = []
    done = 0
    for start, end, replacement in sorted(ranges, key=lambda r: r[0]):
        if start < done:
            continue
        end = len(body) if end == -1 else end
        kept.append(body[done:start] + replacement)
        done = end
        rest = _AFTER_CUT.match(body, end)
        if rest:
            kept.append(rest.group() + "\\")
            done = rest.end()
    kept.append(body[done:])
    return "".join(kept)


def _strip_comments(body: str) -> str:
    """`body` with its HTML comments removed, wherever GitHub reads one.

    A `<!--` in a code span or a fence is text, and so is one markdown reads
    as text, such as an escaped one or one with no `-->` before its paragraph
    ends. An unclosed comment that GitHub does read runs to the end of the
    body, because GitHub hides everything after it.
    """
    body, events, _ = _read(body)
    return _cut(body, [(e.start, e.end, "") for e in events if not e.name])


def visible(body: str) -> str:
    """The text of `body` a reader sees on GitHub without expanding anything.

    `check-body` looks for each required disclosure here and nowhere else, so
    a disclosure an agent put only in a comment or a collapsed block reads as
    missing, which is what the maintainer would see (#1109). Each comment goes,
    and each `<details>` block goes, nested blocks to the outermost close and
    an unclosed one to the end of the body. `<details open>` goes too, since a
    reader can collapse it and the template asks for required disclosures
    outside every block. The outermost block's `<summary>` text stays, since
    GitHub shows it.

    markdown-it-py decides which `<` is HTML, by the CommonMark rules GitHub
    builds on, and `_events` reads that HTML as a browser does. Earlier this
    was a hand-written reader, and eight review rounds each found a form it
    read differently from GitHub (#1109). Where the two still differ, the
    reading errs toward reporting a disclosure missing: only `</details>`
    closes a block, though a browser also closes one at the end of the
    element around it.

    A browser ignores `</details>` while an element that bounds its search,
    such as a table or a cell, is still open inside the block, so that
    closer closes nothing here either. A closer in a markdown table cell
    closes only a block opened in the same cell (security review run 009).
    """
    body, events, segments = _read(body)
    ranges = [(e.start, e.end, "") for e in events if not e.name]
    tags = [e for e in events if e.name in ("details", "summary")]
    place = {id(e): k for k, e in enumerate(tags)}
    # Each open block, with the cell it opened in and how many bounding
    # elements were open when it did.
    open_blocks: list[tuple[_Event, int | None, int]] = []
    # The open bounding elements, and where each name sits in that list, so a
    # closer finds its element without scanning the list (code review run
    # 010).
    bounds: list[str] = []
    at: dict[str, list[int]] = {}
    comments = _Comments(list(ranges))
    shown = "\n"
    for event in events:
        if event.name in _BOUNDS:
            if not event.closing:
                at.setdefault(event.name, []).append(len(bounds))
                bounds.append(event.name)
            elif at.get(event.name):
                cut = at[event.name][-1]
                for name in bounds[cut:]:
                    at[name].pop()
                del bounds[cut:]
            continue
        if event.name != "details":
            continue
        cell = segments[event.segment].cell
        if not event.closing:
            if not open_blocks:
                shown = _summary_of(body, tags[place[id(event)] + 1:place[id(event)] + 3], event, segments, comments)
            open_blocks.append((event, cell, len(bounds)))
            continue
        if not open_blocks:
            continue
        opener, opened_in, depth = open_blocks[-1]
        if len(bounds) > depth or (cell is not None and cell != opened_in):
            continue
        open_blocks.pop()
        if not open_blocks:
            ranges.append((opener.start, event.end, shown))
    if open_blocks:
        ranges.append((open_blocks[0][0].start, len(body), shown))
    return _cut(body, ranges)


# The elements that bound a browser's search for an open `<details>`,
# SVG's and MathML's text elements included. While one opened inside the
# block is still open, `</details>` is ignored. `<select>` isn't one, but a
# browser ignores the closer inside it too.
_BOUNDS = frozenset({
    "table", "td", "th", "caption", "template", "object", "applet", "marquee", "select",
    "foreignobject", "desc", "mi", "mo", "mn", "ms", "mtext", "annotation-xml",
})
# GitHub's tagfilter (GFM spec section 6.11) escapes the `<` of these tags,
# opener and closer alike, so they reach the browser as text. A browser's
# raw-text reading of `<script>` or `<textarea>` never applies, and a comment
# or `<details>` after one, or quoted in its attributes, is live. SVG's
# `<title>` is one of them, which is why `_BOUNDS` leaves it out.
_FILTERED = frozenset({
    "script", "style", "textarea", "title", "xmp", "iframe", "noembed", "noframes", "plaintext",
})


# Space between a block's opener and its `<summary>`, and a quote's `>` on the
# line before, which belongs to markdown and reaches no browser.
_BETWEEN = re.compile(r"[\s>]*")


def _summary_of(
    body: str,
    after: list[_Event],
    opener: _Event,
    segments: list[_Segment],
    comments: _Comments,
) -> str:
    """The text of a collapsed block's own `<summary>`, the part GitHub shows.

    A browser shows the `<summary>` that is the block's first child. Only
    space may sit between the two, so a `<summary>` after other text, or one
    inside a paragraph of its own, belongs to no block, and a `<summary>`
    after a nested `<details>` belongs to the nested block (#1109 security and
    code reviews).

    Inside a paragraph, nothing may sit between them. A browser rebuilds an
    open formatting element such as `<strong>` inside the block, and with any
    text before `<summary>` the summary lands inside it, so GitHub shows its
    own "Details" label (code review run 010). Without that element the
    summary shows, and reading it as hidden errs toward reporting a
    disclosure missing.
    """
    first = after[0] if after else None
    if opener.end == -1 or first is None or first.name != "summary" or first.closing:
        return "\n"
    if first.end == -1:
        return "\n"
    same = segments[first.segment].owner == segments[opener.segment].owner
    if not same and not segments[first.segment].block:
        return "\n"
    between = comments.window(body, opener.end, first.start)
    if not _BETWEEN.fullmatch(between):
        return "\n"
    if between and not segments[opener.segment].block:
        return "\n"
    close = after[1] if len(after) > 1 else None
    end = close.start if close is not None else len(body)
    return f"\n{comments.window(body, first.end, end)}\n"


class _Comments:
    """The body's comments, in order, for cutting them out of a slice.

    Read on its own, a slice closed a comment that GitHub keeps open past its
    end (code review run 009). Scanning every comment for each slice took
    quadratic time on a body of many blocks, so a slice finds its first
    comment by bisection (code review run 010).
    """

    def __init__(self, ranges: list[tuple[int, int, str]]) -> None:
        self.ranges = ranges
        self.ends = [r[1] if r[1] != -1 else _OPEN_END for r in ranges]

    def window(self, body: str, start: int, end: int) -> str:
        """`body[start:end]` without the comments found in the whole body."""
        clipped = []
        for i in range(bisect.bisect_right(self.ends, start), len(self.ranges)):
            s, e, _ = self.ranges[i]
            if s >= end:
                break
            clipped.append((max(s, start) - start, min(len(body) if e == -1 else e, end) - start, ""))
        return _cut(body[start:end], clipped)


# A comment left open runs to the end of the body, past every offset.
_OPEN_END = float("inf")


def _section(body: str, name: str) -> str | None:
    """The text under the heading called `name`, or None when no such heading.

    Comments go first, before any heading is looked for: GitHub does not render
    an HTML comment, so a heading inside one is not a section the reviewer can
    read, and a template's instruction comment can quote its own heading without
    counting as an answer.

    A section runs to the next heading of the same or a higher level, so a reason
    broken up under sub-headings stays inside it. A heading inside a fence is
    quoted text and opens nothing, which is what `core.walk_markdown` is shared for.
    """
    wanted = name.strip().casefold()
    lines = [
        (line, _HEADING.match(line.text) if not line.inside and not line.fence else None)
        for line in core.walk_markdown(_strip_comments(body))
    ]

    level = 0
    collected: list[str] = []
    for line, heading in lines:
        if not level:
            if heading and heading.group(2).strip().casefold() == wanted:
                level = len(heading.group(1))
            continue
        if heading and len(heading.group(1)) <= level:
            break
        collected.append(line.text)
    return "\n".join(collected) if level else None


def _markup_removed(text: str) -> str:
    """The section's text with its markdown markup taken out, for matching only.

    "**No**.", "- [ ] No" and "> No" are each a bare answer once the markup is
    gone, and the markup is the most common way an agent fills a template
    section. Removing it can't turn an answer with a reason into a bare one,
    since the patterns only ever match the whole text. A sub-heading or a
    horizontal rule carries no answer, so a section holding only one reads as
    empty. HTML tags go too, since `<strong>No</strong>` renders as a bare "No".
    """
    lines = [
        _MARKER.sub("", line)
        for line in text.splitlines()
        if not _HEADING.match(line) and not _RULE.match(line)
    ]
    text = re.sub(r"<[^>]+>", "", "\n".join(lines))
    return re.sub(r"[*_`~]", "", text).strip()


def body_findings(body: str, required: list[str]) -> list[str]:
    """One line per listed section the body leaves unanswered, in list order.

    The check confirms that a reason is there, not that it is a good one:
    "No, small change." passes, and the reviewer judges it. A bare yes or no is
    flagged because it leaves nothing to compare with the diff, and that
    comparison is how a contradiction between the answer and the change is caught.
    """
    findings: list[str] = []
    for name in required:
        text = _section(body, name)
        if text is None:
            findings.append(
                f'"{name}" is missing. This repository asks every pull request to answer it.'
            )
            continue
        answer = _markup_removed(text)
        hint = "The template's comment under that heading says what to write."
        if not answer:
            findings.append(f'"{name}" is empty. {hint}')
        elif _NOT_AN_ANSWER.fullmatch(answer):
            findings.append(f'"{name}" holds N/A. {hint}')
        elif _BARE_ANSWER.fullmatch(answer):
            findings.append(f'"{name}" answers yes or no with no reason. {hint}')
    return findings


def templates(repo_root: Path) -> list[Path]:
    """Every PR or MR template in the repository, as `opening-a-change` finds them.

    That skill's Step 2 runs `find . -maxdepth 3 -name .git -prune -o -type f
    ( -ipath '*pull_request_template*' -o -ipath '*merge_request_template*' )`.
    This mirrors it so that `check config` reports on the files a change would
    actually pick from, including the files in GitHub's multi-template directory,
    which are named `bug.md` and match only through the directory they sit in.
    """
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        here = Path(dirpath)
        depth = len(here.relative_to(repo_root).parts)
        if ".git" in dirnames:
            dirnames.remove(".git")
        if depth + 1 >= _TEMPLATE_PARTS:
            dirnames.clear()
        for filename in filenames:
            path = here / filename
            rel = path.relative_to(repo_root).as_posix().lower()
            if any(marker in rel for marker in _TEMPLATE_MARKERS):
                found.append(path)
    return sorted(found)


def _winning(repo_root: Path, paths: list[Path]) -> list[Path]:
    """The templates in the location `opening-a-change` picks from.

    Its Step 2 says `.github/` wins over `docs/` and the repository root, which
    win over a match anywhere else. Every template in the winning location is
    kept, so a multi-template directory stays whole.
    """
    def rank(path: Path) -> int:
        parts = path.relative_to(repo_root).parts
        if parts[0].lower() == ".github":
            return 0
        if len(parts) == 1 or parts[0].lower() == "docs":
            return 1
        return 2

    best = min((rank(p) for p in paths), default=0)
    return [p for p in paths if rank(p) == best]


def template_problems(repo_root: Path, required: list[str]) -> list[str]:
    """The gaps between the listed sections and the repository's PR templates.

    Only a missing heading is a gap. A template's sections are meant to be empty,
    so reporting an empty one would flag every repository that opted in. Each
    template in the winning location is checked, since any of them can be the
    one a change uses, and a template it shadows never is.

    A template that can't be read is a problem rather than a skip. When it is the
    only one, skipping it would pass the check without reading any heading.

    A heading counts only in the template's visible text, since `check-body`
    reads a body that way, and a heading kept in `<details>` would fail every
    PR written from the template (#1109 code review).
    """
    if not required:
        return []
    paths = _winning(repo_root, templates(repo_root))
    if not paths:
        return [f"{CONFIG_PATH}: '{CONFIG_KEY}' lists sections, but no PR template was found"]

    problems: list[str] = []
    for path in paths:
        rel = path.relative_to(repo_root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            problems.append(
                f"{CONFIG_PATH}: '{CONFIG_KEY}' lists sections, but {rel} can't be "
                "read as UTF-8 text"
            )
            continue
        for name in required:
            if _section(visible(text), name) is None:
                problems.append(
                    f"{CONFIG_PATH}: '{CONFIG_KEY}' lists \"{name}\", which {rel} doesn't have"
                )
    return problems

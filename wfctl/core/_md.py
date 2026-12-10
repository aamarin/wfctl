"""One fence walker, for the modules that were each carrying their own.

Knowing which lines of a markdown document sit inside a fenced code block was
answered three times and three ways before this existed: `_shape` implemented
CommonMark's closing rule, and the other two matched a prefix. A prefix match
closes a fence on ```` ```python ```` appearing *inside* one, so a document
quoting a fenced example — which every caller here reads, because each is
checking text that quotes the rules it enforces — has the rest of the example
scanned as prose.

So the strict rule is the shared one, and it is the one whose failure `_shape`
already documented: a reply quoting a ```-block inside a ````-fence reported
every heading in the quotation as a violation of the rule it was quoting.

This yields per-line state and projects nothing. Each caller wants a different
shape from the same walk — lines outside, blocks with their opening line number,
or the text with fenced lines blanked — and a walker that returned any one of
them would have the other two building it back from a lossy view.
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Iterator
from typing import NamedTuple

# Up to three leading spaces, which is markdown's own limit: at four the line is
# an indented code block and opens nothing. The info string is captured because
# it is what separates an opening fence from a closing one.
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


# The walk opens an HTML block other than a comment only where GitHub opens
# one too. A block it opens wrongly hides lines GitHub shows, and the threat
# model check then misses a heading. Where the walk can't tell, it opens no
# such block, which at worst shows lines GitHub hides.
#
# Comments and fences open wherever they start a line, within three spaces,
# whatever `<div>`-style block surrounds them. That hides a heading after a fence
# inside a `<div>` block, which GitHub reads as raw HTML. A comment closes on
# the first line holding `-->`. A `<!--` after it on that line reaches the
# browser as raw HTML, and GitHub hides every line below it. The walk doesn't
# follow it, so it shows lines GitHub hides. Following it is #1001.
#
# The other HTML blocks that end on a marker rather than at a blank line are
# CommonMark's kinds 1, 3, 4, and 5, each listed here as its opener and its
# end marker. A `<pre>` block shows its lines verbatim and the other kinds
# show nothing, so a `#` line inside any of them is no heading. Each opens
# only at the margin. The walk doesn't track list items, and on GitHub an
# indented `<pre>` in one ends with the item. The patterns follow GitHub's
# renderer, cmark-gfm, which implements CommonMark 0.29, so a declaration
# opens only on an uppercase letter. An opener partway through a line is
# inline HTML, which is paragraph text to the walk; `_evidence` and
# `_sections` strip comments of that kind themselves.
_COMMENT_OPEN = re.compile(r"^ {0,3}<!--")
_COMMENT_END = re.compile("-->")
_HTML_BLOCKS: tuple[tuple[re.Pattern[str], re.Pattern[str]], ...] = (
    (
        re.compile(r"^<(?:script|pre|style|textarea)(?:[ \t\r>]|$)", re.IGNORECASE),
        # Any of the four end tags closes the block, whichever one opened it.
        re.compile(r"</(?:script|pre|style|textarea)>", re.IGNORECASE),
    ),
    (_COMMENT_OPEN, _COMMENT_END),
    (re.compile(r"^<\?"), re.compile(r"\?>")),
    (re.compile(r"^<![A-Z]"), re.compile(r">")),
    (re.compile(r"^<!\[CDATA\["), re.compile(r"\]\]>")),
)

# CommonMark's HTML blocks that end at a blank line, kinds 6 and 7. Kind 6
# starts with a block-level tag, open or closing, whatever follows it on the
# line. Kind 7 is any other complete tag alone on its line. GitHub renders
# their lines as raw HTML, and the browser shows their text, so the walk
# reads them as prose. Callers that collect text would otherwise drop what
# GitHub shows. The walk tracks them only so that no `<pre>`-style block
# opens inside one: CommonMark ends the block at the next blank line, and a
# heading after it renders.
#
# Reading a line as one of these when GitHub doesn't only keeps a
# `<pre>`-style block from opening, which at worst shows lines GitHub hides.
# So the match errs wide. Kind 7 opens even where it would continue a
# paragraph, which CommonMark doesn't allow, and on any lone tag, `</pre>`
# and `<pre/>` included, since neither opens a `<pre>` block. The tag list
# holds both cmark-gfm's `source` and CommonMark 0.31's `search`.
_BLOCK_TAGS = (
    "address|article|aside|base|basefont|blockquote|body|caption|center|col|"
    "colgroup|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|"
    "footer|form|frame|frameset|h1|h2|h3|h4|h5|h6|head|header|hr|html|iframe|"
    "legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|"
    "param|search|section|source|summary|table|tbody|td|tfoot|th|thead|title|"
    "tr|track|ul"
)
_BLOCK_TAG = re.compile(rf"^ {{0,3}}</?(?:{_BLOCK_TAGS})(?:\s|/?>|$)", re.IGNORECASE)
# A quoted attribute value can hold `>`, so a tag is matched attribute by
# attribute rather than up to the first `>`.
_ATTRIBUTE = r"""\s+[A-Za-z_:][\w.:-]*(?:\s*=\s*(?:[^\s"'=<>`]+|'[^']*'|"[^"]*"))?"""
_LONE_TAG = re.compile(
    rf"^ {{0,3}}(?:<[A-Za-z][\w-]*(?:{_ATTRIBUTE})*\s*/?>|</[A-Za-z][\w-]*\s*>)\s*$",
    re.IGNORECASE,
)


def _html_block(line: str, comments_only: bool) -> re.Pattern[str] | None:
    """The end marker of the HTML block this line opens, or None.

    With `comments_only`, only a comment opens. The walk passes it inside a
    block that ends at a blank line too, since only a comment opens there.
    """
    if comments_only:
        return _COMMENT_END if _COMMENT_OPEN.match(line) else None
    return next((end for opener, end in _HTML_BLOCKS if opener.match(line)), None)


def _opens_blank_ended(line: str) -> bool:
    """Whether this line opens an HTML block that ends at a blank line."""
    return bool(_BLOCK_TAG.match(line) or _LONE_TAG.match(line))


def opens_fence(line: str) -> str | None:
    """The delimiter run this line opens a fenced block with, or None.

    Exported beside the walk for the caller that cannot use it. `_evidence`
    interleaves fences with comments that open partway through a line, which
    the walk leaves as prose, so it has to decide *per line* which of the two is
    open. The rule itself stays here, which is the whole of what this module is
    for — a caller reaching for these is reusing the fence rule, not carrying a
    fourth copy of it.
    """
    fence = _FENCE.match(line)
    return fence.group(1) if fence else None


def closes_fence(line: str, marker: str) -> bool:
    """Whether this line closes a block opened with `marker`.

    CommonMark's rule, and the reason it is not a prefix match: same character,
    at least as long as the opener, and no info string. A prefix match closes on
    ```` ```python ```` appearing *inside* a block, which is what every reader
    here has to survive.
    """
    fence = _FENCE.match(line)
    return (
        fence is not None
        and fence.group(1)[0] == marker[0]
        and len(fence.group(1)) >= len(marker)
        and not fence.group(2).strip()
    )


class Line(NamedTuple):
    """One line of the document, and where it sits relative to the fences."""

    number: int
    """1-based, so a caller can name it in a finding without adjusting."""

    text: str
    """Verbatim. Callers that want it stripped do their own stripping."""

    inside: bool
    """Inside a fenced block or an HTML block that ends on a marker, such as a
    comment or a `<pre>` block, so not prose. The fence delimiters themselves
    are not inside — they are the boundary, and `_arch` prints one as output.
    An HTML block's first and last lines are inside, since CommonMark reads
    both as part of the block. A `<div>`-style block, which ends at a blank
    line, stays prose, as `walk_lines` says."""

    opened: int | None
    """For a line inside a block, the line number of the line that opened it.
    None elsewhere. This is what lets a caller group a walk back into blocks
    without re-deriving the boundaries."""

    fence: bool
    """This line is a fence delimiter. Neither inside nor prose, and all three
    callers need to tell it from both: two skip it, and `_arch` prints it. It is
    reported rather than left to a caller's own regex because a caller matching
    its own would be deciding again what this walk already decided."""

    html: bool
    """This line is part of an HTML block that ends on a marker, such as a
    comment or a `<pre>` block, its first and last lines included. An HTML line is `inside` too,
    so a caller asking only whether a line is prose needs nothing more.
    `_shape` groups fenced blocks, and an HTML block is not one, so it reads
    this. The threat model section reader in `_threat_codes` reads it too,
    since it keeps an HTML block's opening line."""

    comment: bool
    """This line is part of an HTML comment, its first and last lines
    included, so `html` is true too. The threat model section reader in
    `_threat_codes` keeps a comment's closing line, since the text after its
    `-->` renders, and no other HTML block's (#960)."""

    raw: bool = False
    """This line is prose inside a `<div>`-style HTML block, which ends at a
    blank line, its opening line included. GitHub reads it as raw HTML, so
    backticks there are plain text. `_sections` reads it to leave a tag between
    backticks live."""


def walk_lines(lines: Iterable[str], *, comments_only: bool = False) -> Iterator[Line]:
    """`walk`, over lines that are already split.

    The primitive, because a caller holding `splitlines(keepends=True)` has line
    endings inside each string and rejoining them to re-split loses the mapping
    between a `Line.number` and that caller's own list index. Every index past
    the first fence comes back short by the number of lines before it, which
    `test_supersession_appends_inside_the_log_section` is what catches.

    Trailing newlines are harmless to the fence match: `.` does not cross one and
    `$` sits before it, so ``` and ```` compare the same either way.

    An HTML block is opaque the way a fence is: a comment since #959, and the
    other kinds `_HTML_BLOCKS` lists since #975. GitHub renders no line of one
    as markdown, so a `#` line inside it is no heading, and a section reader
    that saw one there ended the section early. Whichever of a fence or an
    HTML block opens first holds until it closes: a ``` inside a comment opens
    no fence, and a `<!--` inside a fence opens no comment. A block closes on
    the first line holding its end marker, which is its opening line when it
    fits on one, and an unclosed one takes the rest of the document, as an
    unclosed fence does.

    A `<div>`-style block, which ends at a blank line, stays prose, and no
    HTML block other than a comment opens inside it.

    `comments_only` opens no HTML block but a comment, which is how the walk
    read a record before #975. The threat model checks read a record both
    ways, and `has_threat_model` in `_records` says why.
    """
    marker: str | None = None
    end: re.Pattern[str] | None = None
    # A blank line ends a `<div>`-style block even inside a comment opened in
    # it, since CommonMark reads the comment's lines as part of that block.
    # Blank means spaces and tabs only, as CommonMark counts it, so a line
    # holding a no-break space doesn't end the block.
    blank_ended = False
    opened = 0
    for number, line in enumerate(lines, 1):
        blank_ended = blank_ended and bool(line.strip(" \t\r\n"))
        if end is not None:
            comment = end is _COMMENT_END
            if end.search(line):
                end = None
            yield Line(
                number, line, inside=True, opened=opened, fence=False, html=True, comment=comment,
            )
            continue
        if marker is None:
            # Only a comment opens inside a block that ends at a blank line.
            block = _html_block(line, blank_ended or comments_only)
            if block is not None:
                opened = number
                end = None if block.search(line) else block
                yield Line(
                    number, line, inside=True, opened=number, fence=False, html=True,
                    comment=block is _COMMENT_END,
                )
                continue
            opener = opens_fence(line)
            blank_ended = blank_ended or _opens_blank_ended(line)
            yield Line(
                number, line, inside=False, opened=None, fence=opener is not None,
                html=False, comment=False, raw=blank_ended,
            )
            if opener is not None:
                marker, opened = opener, number
            continue
        if closes_fence(line, marker):
            marker = None
            yield Line(
                number, line, inside=False, opened=None, fence=True, html=False, comment=False,
            )
            continue
        yield Line(
            number, line, inside=True, opened=opened, fence=False, html=False, comment=False,
        )


def walk(text: str) -> Iterator[Line]:
    """Every line of `text`, tagged with whether it sits inside a fence or an
    HTML block.

    A fence closes only on the same character, at least as long as the opener,
    and carrying no info string — CommonMark's rule. An unclosed fence takes the
    rest of the document with it, which is what a truncated reply looks like and
    the correct reading of it.
    """
    return walk_lines(text.splitlines())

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
from collections.abc import Callable, Iterable, Iterator
from typing import NamedTuple

# Up to three leading spaces, which is markdown's own limit: at four the line is
# an indented code block and opens nothing. The info string is captured because
# it is what separates an opening fence from a closing one.
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


# The test an open HTML block applies to each line. It returns the test for
# the next line, or None once the block has closed. A test returns another
# test, rather than a yes or no, so a comment can move into a second state
# after it reopens, where its lines are markdown again.
_Still = Callable[[str], "_Still | None"]

_COMMENT_OPENER = re.compile(r"^ {0,3}<!--")


def _until(end: str) -> _Still:
    """A block that stays open until a line holds `end`."""
    pattern = re.compile(end, re.IGNORECASE)

    def still_open(line: str) -> _Still | None:
        return None if pattern.search(line) else still_open

    return still_open


def _in_comment(line: str) -> _Still | None:
    """The test after `line`, a line of a comment block.

    CommonMark ends the block on the first line holding `-->`, but the rest of
    that line reaches the browser as raw HTML. A `<!--` after the last `-->`
    opens a comment there, and GitHub renders nothing below it (#975). So the
    line's last `<!--` against its last `-->` decides it. `<!-->` is a whole
    comment, which the comparison reads as closed.
    """
    reopened, closed = line.rfind("<!--"), line.rfind("-->")
    if closed < 0:
        return _in_comment
    return _reopened if reopened > closed else None


def _reopened(line: str) -> _Still | None:
    """The test after `line`, while a comment that reopened is still open.

    The HTML block has ended, so `line` is markdown, and CommonMark escapes a
    `-->` in a paragraph or a code block before it reaches the browser. Only
    a line that opens a new comment block passes raw, so only its `-->` can
    close the comment. Another kind of HTML block holding `-->` would close
    it too, and the walk keeps it open there, which hides more lines than
    GitHub does rather than fewer.
    """
    return _in_comment(line) if _COMMENT_OPENER.match(line) else _reopened


# CommonMark's HTML blocks that end on a marker rather than at a blank line,
# kinds 1 to 5, each as its opener and the test for whether it is still open
# after a line. Each opens within the same three spaces as a fence. A `<pre>`
# block shows its lines verbatim and the other kinds show nothing, so a `#`
# line inside any of them is no heading. Kinds 6 and 7, such as `<div>` and
# `<details>`, end at a blank line and render their content, so their lines
# stay prose. Callers that collect text would otherwise drop what GitHub
# shows. Since the walk doesn't track kinds 6 and 7, it reads a `<pre>` line
# inside a `<div>` block as an opener. CommonMark ends the `<div>` block at
# the next blank line, so a heading after it renders while the walk hides it.
# An opener partway through a line is inline HTML, which is paragraph
# text to the walk; `_evidence` and `_sections` strip comments of that kind
# themselves.
_HTML_BLOCKS: tuple[tuple[re.Pattern[str], _Still], ...] = (
    (
        re.compile(r"^ {0,3}<(?:script|pre|style|textarea)(?:[ \t\r>]|$)", re.IGNORECASE),
        # Any of the four end tags closes the block, whichever one opened it.
        _until(r"</(?:script|pre|style|textarea)>"),
    ),
    (_COMMENT_OPENER, _in_comment),
    (re.compile(r"^ {0,3}<\?"), _until(r"\?>")),
    (re.compile(r"^ {0,3}<![A-Za-z]"), _until(r">")),
    (re.compile(r"^ {0,3}<!\[CDATA\["), _until(r"\]\]>")),
)


def _html_block(line: str) -> _Still | None:
    """The still-open test of the HTML block this line opens, or None."""
    return next((stays_open for opener, stays_open in _HTML_BLOCKS if opener.match(line)), None)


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
    """Inside a fenced block or an HTML block, so not prose. The fence
    delimiters themselves are not inside — they are the boundary, and `_arch`
    prints one as output. An HTML block's first and last lines are inside,
    since CommonMark reads both as part of the block."""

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
    """This line is part of an HTML block, such as a comment or a `<pre>`
    block, its first and last lines included. An HTML line is `inside` too,
    so a caller asking only whether a line is prose needs nothing more.
    `_shape` groups fenced blocks, and an HTML block is not one, so it reads
    this. The threat model section reader in `_threat_codes` reads it too,
    since it keeps an HTML block's opening line."""


def walk_lines(lines: Iterable[str]) -> Iterator[Line]:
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
    unclosed fence does. A comment that reopens on its closing line closes
    only at a later comment block's `-->`, since a `-->` in markdown text
    never reaches the browser.
    """
    marker: str | None = None
    stays_open: _Still | None = None
    opened = 0
    for number, line in enumerate(lines, 1):
        if stays_open is not None:
            stays_open = stays_open(line)
            yield Line(number, line, True, opened, False, True)
            continue
        if marker is None:
            block = _html_block(line)
            if block is not None:
                opened = number
                stays_open = block(line)
                yield Line(number, line, True, number, False, True)
                continue
            opener = opens_fence(line)
            yield Line(number, line, False, None, opener is not None, False)
            if opener is not None:
                marker, opened = opener, number
            continue
        if closes_fence(line, marker):
            marker = None
            yield Line(number, line, False, None, True, False)
            continue
        yield Line(number, line, True, opened, False, False)


def walk(text: str) -> Iterator[Line]:
    """Every line of `text`, tagged with whether it sits inside a fence.

    A fence closes only on the same character, at least as long as the opener,
    and carrying no info string — CommonMark's rule. An unclosed fence takes the
    rest of the document with it, which is what a truncated reply looks like and
    the correct reading of it.
    """
    return walk_lines(text.splitlines())

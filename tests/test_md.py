"""Tests for wfctl.core._md — the one fence walker its callers share.

The closing rule is the whole reason this module exists, and before it existed
each caller had its own. `_shape` implemented CommonMark's and the other two
matched a prefix; the difference only shows on a document that quotes a fenced
example, which is exactly what each of them reads. So these tests pin the rule
itself rather than any one caller's projection of it — a caller's own tests
cover shapes that reach it, and the shapes that did *not* reach it are the ones
that made three implementations disagree for a year without anyone noticing.
"""
from __future__ import annotations

import pytest

from wfctl.core import _md


def _inside(text: str) -> list[str]:
    return [line.text for line in _md.walk(text) if line.inside]


def test_a_fence_closes_on_the_same_character_at_the_same_length() -> None:
    """The base case every other test here is a deviation from."""
    assert _inside("a\n```\nb\n```\nc\n") == ["b"]


def test_a_longer_run_closes_a_shorter_fence() -> None:
    """CommonMark closes on *at least* the opening length, not exactly it."""
    assert _inside("```\nb\n````\nc\n") == ["b"]


def test_a_shorter_run_does_not_close_a_longer_fence() -> None:
    """The asymmetry that lets a ````-fence quote a ```-block.

    Reversed, the inner marker closes the outer fence and everything after it is
    scanned as prose — which is how a reply quoting the response-shape rules
    reported every heading in the quotation as a violation of the rule it was
    quoting.
    """
    assert _inside("````\nb\n```\nc\n") == ["b", "```", "c"]


def test_the_other_fence_character_does_not_close() -> None:
    """`~~~` and ``` are separate fences, so one cannot terminate the other."""
    assert _inside("```\nb\n~~~\nc\n") == ["b", "~~~", "c"]


def test_a_closer_carrying_an_info_string_is_content() -> None:
    """An info string means this is an opening, and inside a block that is text.

    The rule a prefix match does not have, and `_arch` was one: a document
    showing two fenced examples back to back had the second one's opening read
    as the first one's close.
    """
    assert _inside("````\nb\n```python\nc\n````\n") == ["b", "```python", "c"]


def test_three_spaces_open_a_fence_and_four_do_not() -> None:
    """Markdown's own limit: at four the line is an indented code block.

    `_arch` matched `stripped[:3]`, so a fence indented inside a list item
    opened one and the rest of the record read as an example.
    """
    assert _inside("   ```\nb\n   ```\n") == ["b"]
    assert _inside("    ```\nb\n    ```\n") == []


def test_an_unclosed_fence_carries_to_the_end() -> None:
    """What a truncated reply leaves, read as what it looks like."""
    assert _inside("a\n```\nb\nc\n") == ["b", "c"]


def test_a_delimiter_is_neither_inside_nor_prose() -> None:
    """Three states, because `_arch` prints a delimiter and the other two skip it."""
    walked = list(_md.walk("a\n```\nb\n```\n"))
    assert [(line.text, line.inside, line.fence) for line in walked] == [
        ("a", False, False),
        ("```", False, True),
        ("b", True, False),
        ("```", False, True),
    ]


def test_opened_names_the_line_the_block_started_on() -> None:
    """`_shape` puts this number in a finding, so it counts from 1 like an editor."""
    assert [(line.number, line.opened) for line in _md.walk("a\n```\nb\nc\n```\n")
            if line.inside] == [(3, 2), (4, 2)]


def test_walk_lines_keeps_the_caller_s_index_when_endings_are_kept() -> None:
    """`splitlines(keepends=True)` is what `_arch.supersede` holds.

    Rejoining that list to re-split it doubles every newline, so `Line.number`
    stops matching the caller's own index — every line past the first fence
    shifts by the number of lines before it, and `supersede` appends the
    transition outside the `## Log` section it was aiming at.
    """
    lines = "## Log\n```\nx\n```\ntail\n".splitlines(keepends=True)
    assert [(line.number, line.inside) for line in _md.walk_lines(lines)] == [
        (1, False), (2, False), (3, True), (4, False), (5, False)
    ]


def test_a_carriage_return_still_closes() -> None:
    """CRLF reaches `walk_lines` intact, because the caller kept its endings."""
    lines = "```\r\nb\r\n```\r\n".splitlines(keepends=True)
    assert [line.text for line in _md.walk_lines(lines) if line.inside] == ["b\r\n"]


def _prose(text: str) -> list[str]:
    return [line.text for line in _md.walk(text) if not line.inside and not line.fence]


def test_a_multi_line_comment_is_not_prose() -> None:
    """#959. GitHub hides a comment, so a `#` line inside one is no heading,
    and a section reader that saw one there ended the section early. The
    delimiter lines go too, since an HTML block takes its whole first and last
    line."""
    assert _prose("a\n<!--\n# draft note\n-->\nb\n") == ["a", "b"]


def test_a_comment_opener_indented_three_spaces_opens_and_four_does_not() -> None:
    """The same limit as a fence: at four spaces the line is indented code."""
    assert _prose("   <!--\n# x\n-->\n") == []
    assert _prose("    <!--\n# x\n") == ["    <!--", "# x"]


def test_a_one_line_comment_closes_on_its_own_line() -> None:
    """Otherwise a template's one-line instruction comment would hide the rest
    of the document."""
    assert _prose("<!-- note -->\n# heading\n") == ["# heading"]


def test_an_unclosed_comment_takes_the_rest_of_the_document() -> None:
    """CommonMark's reading, and the one an unclosed fence already gets."""
    assert _prose("a\n<!--\n# x\n# y\n") == ["a"]


def test_a_fence_inside_a_comment_opens_no_block() -> None:
    """A renderer never sees the fence, so the heading after the comment is a
    heading. Read as a fence, the ``` would hold the rest of the document open
    and hide every heading below it."""
    assert _prose("<!--\n```\n-->\n# after\n") == ["# after"]


def test_a_comment_opener_inside_a_fence_is_fenced_text() -> None:
    """A record quoting a comment in a code block still closes that block."""
    assert _inside("```\n<!--\n```\n# after\n") == ["<!--"]
    assert _prose("```\n<!--\n```\n# after\n") == ["# after"]


def test_an_html_block_is_not_a_fenced_block() -> None:
    """`_shape` groups inside lines into fenced blocks, and a comment or a
    `<pre>` block holding an aligned table is not a drawing in the PR body.
    `_shape` read a `<pre>` block as prose before #975, so this keeps its
    reading."""
    walked = list(_md.walk("<!--\nx\n-->\n<pre>\nz\n</pre>\n```\ny\n```\n"))
    assert [(line.text, line.html) for line in walked if line.inside] == [
        ("<!--", True), ("x", True), ("-->", True),
        ("<pre>", True), ("z", True), ("</pre>", True), ("y", False),
    ]


@pytest.mark.parametrize("tag", ["script", "pre", "style", "textarea"])
def test_a_heading_inside_a_raw_html_block_is_not_prose(tag: str) -> None:
    """#975. CommonMark reads every line from `<pre>` to its end tag as one
    HTML block, blank lines included, and GitHub never renders a `## ` line
    there as a heading. Read as prose, it ended a record section early."""
    text = f"a\n<{tag}>\n## inside\n\n## still inside\n</{tag}>\nb\n"
    assert _prose(text) == ["a", "b"]


def test_a_raw_html_opener_matches_any_case_and_attributes_but_not_a_longer_name() -> None:
    """CommonMark matches the tag name without regard to case and lets
    attributes follow it. `<preview>` is a different tag, whose block ends at
    a blank line, so it is not this kind."""
    assert _prose('<PRE class="x">\n## x\n</PRE>\nb\n') == ["b"]
    assert _prose("<preview>\n## x\n") == ["<preview>", "## x"]


def test_a_raw_html_block_closes_on_any_of_the_four_end_tags() -> None:
    """CommonMark's end condition names all four tags and need not match the
    opener, so `</script>` closes a `<pre>` block."""
    assert _prose("<pre>\n## x\n</script>\n## after\n") == ["## after"]


def test_a_raw_html_block_on_one_line_closes_there_and_four_spaces_open_nothing() -> None:
    """A one-line `<pre>` would otherwise hide the rest of the document, and at
    four spaces the line is indented code, as for a fence or a comment."""
    assert _prose("<pre>x</pre>\n## after\n") == ["## after"]
    assert _prose("    <pre>\n## x\n") == ["    <pre>", "## x"]


@pytest.mark.parametrize(
    "opener, closer",
    [("<?php", "?>"), ("<!DOCTYPE x", ">"), ("<![CDATA[", "]]>")],
    ids=["processing-instruction", "declaration", "cdata"],
)
def test_the_other_end_marker_html_blocks_hide_a_heading(opener: str, closer: str) -> None:
    """CommonMark's HTML block kinds 3 to 5 end on a marker the way a comment
    does, and GitHub renders none of their lines as markdown."""
    assert _prose(f"a\n{opener}\n## x\n{closer}\n## after\n") == ["a", "## after"]


def test_a_comment_that_reopens_on_its_closing_line_stays_open() -> None:
    """#975. CommonMark closes the comment on the line holding `-->`, but the
    `<!--` after it reaches the browser as raw HTML and hides what follows.
    GitHub's markdown API renders `## A`, `<!-- a`, `--> <!-- b`,
    `## Heading`, `text` as `<h2>A</h2>` alone."""
    assert _prose("## A\n\n<!-- a\n--> <!-- b\n## Heading\n\ntext\n") == ["## A", ""]


def test_a_one_line_comment_stays_open_only_when_a_later_opener_is_unclosed() -> None:
    """The line's last `<!--` against its last `-->` decides it, and `<!-->`
    is a whole comment in both CommonMark and HTML."""
    assert _prose("<!-- a --> <!-- b\n## x\n") == []
    assert _prose("<!-- a --> <!-- b -->\n## x\n") == ["## x"]
    assert _prose("<!-->\n## x\n") == ["## x"]


@pytest.mark.parametrize(
    "closer",
    ["-->", "text -->", "--> <!-- c", "```\n-->\n```"],
    ids=["bare", "in-a-paragraph", "reopened-again", "in-a-fence"],
)
def test_a_reopened_comment_ignores_a_closing_marker_in_markdown(closer: str) -> None:
    """Code run 001 on #975, c2. Once a comment reopens on its closing line,
    the HTML block has ended and the lines below it are markdown again.
    CommonMark escapes a `-->` in a paragraph or a code block, so it never
    reaches the browser, and the comment hides the rest of the file. The walk
    closed it at that `-->` and read `## Hidden` as a heading."""
    assert _prose(f"<!-- old --> <!-- new\nmore\n{closer}\n## Hidden\n") == []


@pytest.mark.parametrize(
    "closer", ["<!-- c -->", "<!-- c\nx\n-->"], ids=["one-line", "multi-line"],
)
def test_a_reopened_comment_closes_at_a_new_comment_block(closer: str) -> None:
    """A line that opens a comment block passes to the browser as raw HTML,
    so its `-->` closes the comment that reopened above it."""
    assert _prose(f"<!-- old --> <!-- new\nmore\n{closer}\n## Shown\n") == ["## Shown"]

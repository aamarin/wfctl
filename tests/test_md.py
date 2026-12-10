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


def test_a_backtick_in_a_backtick_fences_info_string_opens_nothing() -> None:
    """CommonMark refuses that info string, so the line is a paragraph with an
    inline code span (#1109 code review run 006, c1, c2). A walk that opened a
    fence there read the lines after it as code that GitHub shows as prose."""
    assert _md.opens_fence("``` aa ```") is None
    assert _md.opens_fence("``` x`y") is None
    assert _md.opens_fence("````") == "````"
    assert _md.opens_fence("~~~ a`b") == "~~~"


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


def test_reading_comments_only_hides_a_comment_and_no_other_html_block() -> None:
    """Code run 004 on #975, c1. The threat model checks read a record a
    second time with `comments_only`, to report what `main` reported, and
    only those checks exercised the flag. It has to read every other HTML
    block as markdown, as `main` did, or the second reading stops matching
    `main`'s."""
    lines = ["<pre>", "## a", "</pre>", "<!--", "## b", "-->", "<div>", "```", "", "<pre>", "c"]
    walked = list(_md.walk_lines(lines, comments_only=True))
    # The fence after `<div>` opens, and runs to the end, as it did for `main`.
    assert [line.text for line in walked if line.inside] == [
        "<!--", "## b", "-->", "", "<pre>", "c",
    ]
    assert all(line.comment for line in walked if line.html)


def test_only_a_comments_lines_carry_the_comment_flag() -> None:
    """Security run 011 on #975, s1 and s2. The threat model reader keeps a
    comment's closing line, since the text after its `-->` renders, and no
    other HTML block's (#960). It tells the two apart by this flag, which no
    test pinned once `main`'s test moved to `html`."""
    walked = list(_md.walk("<!--\nx\n-->\n<pre>\nz\n</pre>\n<!-- a -->\n```\ny\n```\n"))
    assert [(line.text, line.comment) for line in walked] == [
        ("<!--", True), ("x", True), ("-->", True),
        ("<pre>", False), ("z", False), ("</pre>", False),
        ("<!-- a -->", True), ("```", False), ("y", False), ("```", False),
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


def test_a_comment_block_closes_at_its_first_closing_line_even_when_it_reopens() -> None:
    """#975. A `<!--` after the closing `-->` on the same line reaches the
    browser as raw HTML, and GitHub hides every line below it. The walk still
    closes the comment on the first line holding `-->`, as it did before #975.
    Tracking the reopened comment hid headings GitHub shows in each of three
    security rounds, and the threat model check must never hide one. Reading
    a reopened comment the way GitHub does is #1001."""
    assert _prose("<!-- a --> <!-- b\n## x\n") == ["## x"]
    assert _prose("<!-- a\n--> <!-- b\n## x\n") == ["## x"]


def test_a_bang_closer_does_not_end_a_comment_block() -> None:
    """Security run 004 on #975, s1. CommonMark keeps every line of a comment
    block raw until `-->`, so a `--!>` there ends nothing, and GitHub shows a
    `#` line below it as text. GitHub's markdown API renders `<!-- a`,
    `b --!>`, `## x`, `-->`, `## y` as the text `## x` and `-->`, then
    `<h2>y</h2>`."""
    assert _prose("<!-- a\nb --!>\n## x\n-->\n## y\n") == ["## y"]


@pytest.mark.parametrize(
    "opener",
    ["<div>", '<DIV class="x">', '<span title="a>b">', "</details>", "</pre>", "<pre/>"],
    ids=[
        "block-tag", "block-tag-attributes", "any-tag-alone", "closing-tag",
        "raw-end-tag", "self-closing-raw-tag",
    ],
)
@pytest.mark.parametrize(
    "inner", ["<pre>", "<script>", "<?php", "<!DOCTYPE x"],
    ids=["pre", "script", "processing-instruction", "declaration"],
)
def test_no_raw_html_block_opens_inside_an_html_block_that_ends_at_a_blank_line(
    opener: str, inner: str
) -> None:
    """Security run 005 on #975. CommonMark reads a `<div>` line, or any tag
    alone on its line, as the start of an HTML block that runs to the next
    blank line, and every line in it is raw HTML. A `<pre>` there opens no
    block of its own, so the heading after the blank line renders. GitHub's
    markdown API renders `<div>`, `<pre>`, a blank line, `## x` with
    `<h2>x</h2>`. The walk opened a `<pre>` block there and hid the heading,
    so the threat model check could miss a record's section."""
    assert _prose(f"a\n\n{opener}\n{inner}\n\n## x\n")[-1] == "## x"


def test_a_comment_still_opens_inside_an_html_block_that_ends_at_a_blank_line() -> None:
    """The browser hides a comment wherever it sits in raw HTML, and GitHub's
    markdown API renders `<div>`, `<!--`, a blank line, `## x` with no
    heading. A comment is the one block the walk still opens there."""
    assert _prose("<div>\n<!--\n\n## x\n") == ["<div>"]


def test_an_html_block_that_ends_at_a_blank_line_ends_there() -> None:
    """A `<pre>` after the blank line is a block of its own again, and one
    blank line inside a comment still ends the `<div>` block around it, since
    CommonMark reads the comment's lines as part of that block."""
    assert _prose("<div>\n\n<pre>\n## x\n</pre>\n") == ["<div>", ""]
    assert _prose("<div>\n<!-- a\n\nb -->\n<pre>\n## x\n") == ["<div>"]


def test_a_fence_opens_inside_an_html_block_that_ends_at_a_blank_line() -> None:
    """Security run 006 on #975, s1, s2, and s3. The walk opens a `<div>`-style
    block where GitHub opens none, such as on a lone tag that continues a
    paragraph. When it also kept a fence from opening there, a `<!--` that
    GitHub shows as code inside the fence opened a comment and hid every
    heading below it. A fence there now opens as it does on `main`, so a
    misread tag only ever leaves the walk reading as `main` did."""
    walked = list(_md.walk("a\n<span>\n```\n<!--\n```\n## x\n"))
    assert [line.text for line in walked if not line.inside and not line.fence] == [
        "a", "<span>", "## x"
    ]


def test_a_raw_html_block_opens_only_at_the_margin() -> None:
    """Security run 006 on #975, s1, s2, and s3. The walk doesn't track list
    items, and an indented `<pre>` in one ends with the item on GitHub, which
    then renders the heading at the margin. An indented opener now opens
    nothing, which shows the lines of a top-level indented block GitHub
    hides, never the reverse. A comment keeps `main`'s three spaces, since
    the browser hides it past the end of the list item."""
    assert _prose("- item\n  <pre>\n## x\n") == ["- item", "  <pre>", "## x"]
    assert _prose(" <?x\n## x\n") == [" <?x", "## x"]
    assert _prose("- item\n  <!--\n## x\n") == ["- item"]


def test_a_declaration_opens_only_on_an_uppercase_letter() -> None:
    """Security run 006 on #975, s2 and s3. GitHub's renderer follows
    CommonMark 0.29, which opens a declaration block only on `<!` and an
    uppercase letter, and renders `<!x` as paragraph text with the heading
    below it."""
    assert _prose("<!x\n## x\n>\n") == ["<!x", "## x", ">"]
    assert _prose("<!X\n## x\n>\n") == []

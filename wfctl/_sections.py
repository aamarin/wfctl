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

import json
import os
import re
from pathlib import Path

from wfctl import core
from wfctl._verify import CONFIG_PATH

CONFIG_KEY = "change_sections"

# An unclosed comment runs to the end of the body, because GitHub hides
# everything after it.
_COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.DOTALL)

# A character no PR body carries, standing in for `<` in code so the tag
# patterns below can't match text GitHub shows as code.
_MASK = "\x00"

# The start of an inline HTML tag, as CommonMark reads one: a name, then
# attributes whose quoted values may hold `>` or a backtick. `_mask_inline`
# matches it from a `<` and checks where it stopped.
_TAG_START = re.compile(
    r"</?[A-Za-z][A-Za-z0-9-]*"
    r"(?:\s+[A-Za-z_:][\w.:-]*(?:\s*=\s*(?:\"[^\"]*(?:\"|$)|'[^']*(?:'|$)|[^\s\"'=<>`]+))?)*"
    r"\s*/?(>)?"
)
# A `</details>` inside a construct GitHub reads as one piece, such as a
# comment or a tag's attribute value, where it closes nothing.
_INNER_CLOSER = re.compile(r"<(?=/details)", re.IGNORECASE)

# An opening tag with any attributes, or a closing one, in any case. Group 1 is
# set on a closing tag. A closer takes no attribute and no slash, as CommonMark
# rules, since GitHub shows `</details foo>` as text, and an opener in doubt
# stays loose.
_DETAILS_TAG = re.compile(
    r"<(?:(/)details\s*|details(?:\s[^>]*)?\s*/?)>", re.IGNORECASE
)
# A link reference definition, which GitHub hides whole.
_REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:")

# The `<` of a `</details>` after an odd run of backslashes, which CommonMark
# escapes, so `_mask_code` masks it.
_ESCAPED_CLOSER = re.compile(r"((?<!\\)\\(?:\\\\)*)<(?=/details)", re.IGNORECASE)

# A fence indented four spaces or more, such as one under a nested list item.
# The walk's own fence rule stops at three spaces, which is markdown's limit at
# the top level, so `_fenced` finds these itself.
_DEEP_FENCE = re.compile(r"^ {4,}(`{3,}(?!`)(?=[^`]*$)|~{3,})(.*)$")
# A backtick fence whose info string holds a backtick. CommonMark refuses it,
# since "``` aa ```" is a code span in a paragraph, and the walk opens one.
_FALSE_FENCE = re.compile(r"^ {0,3}`{3,}(?!`)[^`]*`")
# A blockquote line. The walk doesn't see a fence behind its `>`.
_QUOTED = re.compile(r"^ {0,3}>")
# A tag right after a list or quote marker, which may open an HTML block the
# walk doesn't see, since it reads block tags only at the line's start.
_MARKED_TAG = re.compile(r"^ *(?:[-*+]|\d{1,9}[.)]|>)[ \t]*<[A-Za-z/!]")
# A tag indented four spaces or more. Under a list item whose content starts
# at column 4, GitHub opens an HTML block there, and the walk, which reads
# block tags only within three spaces of the margin, doesn't.
_INDENTED_TAG = re.compile(r"^ {4,}<[A-Za-z/!]")

# A list item's marker and the spaces after it. Its length is the column the
# item's content starts at.
_LIST_ITEM = re.compile(r"^ *(?:[-*+]|\d{1,9}[.)])[ \t]+")
_SUMMARY = re.compile(r"<summary(?:\s[^>]*)?>(.*?)</summary\s*>", re.IGNORECASE | re.DOTALL)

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


def _mask_code(body: str) -> str:
    """`body` with each `<` in code replaced by `_MASK`, so a tag quoted there
    matches no pattern. The caller puts the `<` back.

    Code is a fenced block or an inline code span. A span counts too because
    the skill writes `` `<details>` `` in running text, and an unmasked one read
    as an opener that never closed and hid the rest of the body (#1109 security
    review). A span is matched within one line, which is how PR bodies write
    them. A span isn't masked inside an HTML block, such as `<pre>` or `<div>`,
    since GitHub reads that as raw HTML and the backticks as plain text.

    A fence counts only where `_fenced` finds it. Where this reading and
    GitHub's could differ, the safe reading depends on the tag. An opener
    stays live, so a disclosure after it reads as missing rather than a hidden
    one counting. A `</details>` closes nothing, since a closer read as live
    when GitHub shows it as text ends a collapsed block early (#1109 code
    review). The lines in doubt are those `_in_doubt` names, a line with a
    backtick left unpaired, and every line after it up to the paragraph's
    end. A closer after an odd run of backslashes is
    masked on every line, since CommonMark escapes it.

    A NUL the author wrote becomes U+FFFD first, as GitHub reads it. Left as
    it was, the caller would turn it into a `<`, and deleted, it would join
    the halves of a `-->` or a slug that GitHub shows broken.
    """
    lines = list(core.walk_markdown(body.replace(_MASK, "\ufffd")))
    # From a fence the walk opens and GitHub doesn't, the walk's fences can
    # drift from GitHub's to the end of the body, so every line after it is
    # in doubt and no fence after it counts (#1109 code review).
    drift = next(
        (i for i, line in enumerate(lines) if line.fence and _FALSE_FENCE.match(line.text)),
        len(lines),
    )
    code = {i for i in _fenced(lines) if i < drift}
    columns = _list_columns(lines)
    masked = []
    # Set up to the paragraph's end by a backtick left unpaired, which may
    # open a span that GitHub continues onto later lines, and by a tag after a
    # list or quote marker, which may open an HTML block the walk doesn't see.
    loose = False
    # Set up to the paragraph's end by a tag indented four spaces or more.
    raw_below = False
    for i, line in enumerate(lines):
        if not line.text.strip():
            loose = raw_below = False
        if i in code:
            masked.append(line.text.replace("<", _MASK))
            continue
        prose = not (line.inside or line.fence or line.raw)
        marked = _MARKED_TAG.match(line.text) is not None
        if _INDENTED_TAG.match(line.text.expandtabs(4)):
            raw_below = True
        doubt = (
            _in_doubt(line, columns[i]) or loose or i >= drift or marked
            or _REFERENCE.match(line.text) is not None
        )
        # On a raw line, GitHub may read the backticks as plain text, or as a
        # span where the tag line only continues a paragraph. Inside a fence
        # the walk counts, they may be code. Below an indented tag, a span's
        # opener stays live, but a bare closer still closes, since GitHub
        # reads one in that HTML block as a tag.
        text, unpaired = _mask_inline(line.text, doubt=doubt or raw_below or not prose)
        if marked or (prose and unpaired):
            loose = doubt = True
        if doubt:
            text = _mask_closers(text)
        masked.append(_ESCAPED_CLOSER.sub(lambda m: m.group(1) + _MASK, text))
    return "\n".join(masked)


def _in_doubt(line: core.MarkdownLine, column: int | None) -> bool:
    """Whether GitHub may show this line as code although `_fenced` didn't
    count it: a fence line, a line inside a fence, a line in a blockquote,
    whose fences the walk doesn't see, or a line indented four spaces or more
    past `column`, the content column of the list item it continues. A line
    in a `<div>`-style block isn't, since GitHub reads it as raw HTML."""
    if line.raw:
        return False
    indent = _indent(line.text)
    return (
        line.fence
        or (line.inside and not line.html)
        or indent - (column or 0) >= 4
        or _QUOTED.match(line.text) is not None
    )


def _mask_closers(text: str) -> str:
    """`text` with each `</details>` masked, except one closing an opener
    earlier on the same line. GitHub reads the pair the same way whether the
    line is code or not, and a masked closer would leave its opener hiding the
    rest of the body (#1109 code review)."""
    out: list[str] = []
    pos = 0
    opened = 0
    for tag in _DETAILS_TAG.finditer(text):
        if tag.group(1) is None:
            opened += 1
        elif opened:
            opened -= 1
        else:
            out.append(text[pos:tag.start()] + _MASK)
            pos = tag.start() + 1
    out.append(text[pos:])
    return "".join(out)


def _list_columns(lines: list[core.MarkdownLine]) -> list[int | None]:
    """For each line, the content column of the list item it continues, or
    None outside a list.

    A line continues the nearest earlier line indented less than it, so a
    stack of open indents finds it in one pass. A list item sets the column
    its own content starts at, and any other line keeps its parent's when it
    is indented at least that far.
    """
    stack: list[tuple[int, int | None]] = []
    columns: list[int | None] = []
    for line in lines:
        if not line.text.strip():
            columns.append(None)
            continue
        indent = _indent(line.text)
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1] if stack else None
        columns.append(parent)
        item = _LIST_ITEM.match(line.text.expandtabs(4))
        if item:
            # Five spaces or more after the marker start indented code, and
            # CommonMark puts the content one column past the marker.
            marker = len(item.group(0).rstrip(" \t"))
            spaces = len(item.group(0)) - marker
            stack.append((indent, marker + 1 if spaces >= 5 else marker + spaces))
        else:
            stack.append((indent, parent if parent is not None and indent >= parent else None))
    return columns


def _fenced(lines: list[core.MarkdownLine]) -> set[int]:
    """The indexes of the lines GitHub shows as fenced code, delimiters
    included.

    A fence counts only when it closes, and no line inside it is indented less
    than its opening line. GitHub ends a fence nested in a list when the list
    item ends, which the walk doesn't track, so a fence read past that point
    masked a live `<details>` after it (#1109 code review). A fence in a
    `<div>`-style block doesn't count, since GitHub reads the block as raw
    HTML.

    A fence indented four spaces or more, such as one under a nested list item,
    is found here, since the walk's fence rule stops at three spaces. It counts
    only after a blank line, since GitHub reads one right after a paragraph
    line as more of the paragraph.
    """
    code: set[int] = set()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.fence:
            end = next((j for j in range(i + 1, len(lines)) if lines[j].fence), None)
            depth = _indent(line.text)
            if not line.raw and end is not None and all(
                _indent(inner.text) >= depth for inner in lines[i + 1:end] if inner.text.strip()
            ):
                code.update(range(i, end + 1))
            # A walk fence that doesn't count, one in a `<div>` block included,
            # is skipped whole, so its closing line isn't read as an opener.
            i = len(lines) if end is None else end + 1
        elif (
            not (line.inside or line.fence or line.raw)
            and (i == 0 or not lines[i - 1].text.strip())
            and (deep := _DEEP_FENCE.match(line.text.expandtabs(4)))
        ):
            end, stop = _deep_close(lines, i, deep.group(1))
            if end is not None:
                code.update(range(i, end + 1))
                i = end + 1
            else:
                # The lines up to `stop` can hold no closer for this fence, and
                # any fence they open is in doubt anyway. Skipping them keeps
                # the walk linear (#1109 code review).
                i = max(stop, i + 1)
        else:
            i += 1
    return code


def _deep_close(
    lines: list[core.MarkdownLine], i: int, marker: str,
) -> tuple[int | None, int]:
    """The index of the line closing the deep fence `lines[i]` opens, or None,
    and where the search stopped: at the closer, at the first line indented
    less than the opener, at a line the walk reads as a fence or a block, or at
    the end."""
    depth = _indent(lines[i].text)
    for j in range(i + 1, len(lines)):
        inner = lines[j]
        if inner.inside or inner.fence or (inner.text.strip() and _indent(inner.text) < depth):
            return None, j
        expanded = inner.text.expandtabs(4)
        if _DEEP_FENCE.match(expanded) and core.closes_fence(expanded.lstrip(" "), marker):
            return j, j
    return None, len(lines)


def _indent(text: str) -> int:
    """The width of the line's indent, a tab reaching the next multiple of
    four as CommonMark expands it."""
    expanded = text.expandtabs(4)
    return len(expanded) - len(expanded.lstrip(" "))


def _mask_inline(text: str, doubt: bool = False) -> tuple[str, bool]:
    """`text` with each `<` inside an inline code span masked, and whether a
    backtick on the line was left unpaired.

    The line is read left to right, as CommonMark reads it, so the construct
    that starts first wins and a backtick inside it opens no span. A comment,
    a processing instruction, an HTML tag, and a link's destination each read
    as one piece, and a `</details>` inside one closes nothing, while an
    opener inside one stays live. A piece left open at the line's end runs to
    it, since its end may be on a later line. A `<x` that can't start a tag,
    such as `n<k ` before a backtick, is text.

    When `doubt` is set, a span is read the same way, since GitHub may not
    show it as code. A backslash escapes the character after it.
    """
    out: list[str] = []
    unpaired = False
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        end = None
        if ch == "\\":
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == "`":
            run = n - i - len(text[i:].lstrip("`"))
            close = re.compile(rf"(?<!`)`{{{run}}}(?!`)").search(text, i + run)
            if close is None:
                unpaired = True
                out.append(text[i:i + run])
                i += run
                continue
            span = text[i:close.end()]
            out.append(_INNER_CLOSER.sub(_MASK, span) if doubt else span.replace("<", _MASK))
            i = close.end()
            continue
        if text.startswith("<!--", i):
            found = text.find("-->", i + 4)
            end = n if found < 0 else found + 3
        elif text.startswith("<?", i):
            found = text.find("?>", i + 2)
            end = n if found < 0 else found + 2
        elif ch == "<" and (tag := _TAG_START.match(text, i)):
            if tag.group(1) or tag.end() == n:
                end = tag.end()
        elif text.startswith("](", i):
            end = _link_end(text, i + 2)
        if end is None:
            out.append(ch)
            i += 1
            continue
        out.append(ch + _INNER_CLOSER.sub(_MASK, text[i + 1:end]))
        i = end
    return "".join(out), unpaired


def _link_end(text: str, start: int) -> int:
    """Where a link's destination and title, starting at `start`, end: past
    the `)` that balances the `(` before `start`, or the line's end."""
    depth = 1
    quote = None
    for k in range(start, len(text)):
        ch = text[k]
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'" and text[k - 1] in " \t":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return k + 1
    return len(text)


def _strip_comments(body: str) -> str:
    """`body` with its HTML comments removed, leaving fenced code alone.

    A fenced block shows `<!--` as code, so a comment opener quoted there hides
    nothing. `_COMMENT` alone ran across fences, and an unclosed opener quoted
    in one hid every heading after it (#1109 plan review, PR-026). The fenced
    lines' `<` is masked for the match and put back after.
    """
    return _COMMENT.sub("", _mask_code(body)).replace(_MASK, "<")


def visible(body: str) -> str:
    """The text of `body` a reader sees on GitHub without expanding anything.

    `check-body` looks for each required disclosure here and nowhere else, so
    a disclosure an agent put only in a comment or a collapsed block reads as
    missing, which is what the maintainer would see (#1109). Comments go first,
    so a `<details>` inside one opens nothing. Then each `<details>` block goes,
    nested blocks to the outermost close and an unclosed one to the end of the
    body. `<details open>` goes too, since a reader can collapse it and the
    template asks for required disclosures outside every block. The outermost
    block's `<summary>` text stays, since GitHub shows it.

    Tags quoted in code open nothing, as `_mask_code` says.
    """
    # Masked again after the comments go, since removing one can change
    # which lines the walk reads as code.
    text = _mask_code(_strip_comments(body))
    kept: list[str] = []
    depth = 0
    start = 0
    for tag in _DETAILS_TAG.finditer(text):
        if tag.group(1) is None:
            if depth == 0:
                kept.append(text[start:tag.start()])
                start = tag.start()
            depth += 1
        elif depth:
            depth -= 1
            if depth == 0:
                kept.append(_summary_of(text[start:tag.end()]))
                start = tag.end()
    kept.append(_summary_of(text[start:]) if depth else text[start:])
    return "".join(kept).replace(_MASK, "<")


def _summary_of(block: str) -> str:
    """The text of a collapsed block's own `<summary>`, the part GitHub shows.

    Only a `<summary>` before the first nested `<details>` belongs to the outer
    block. One further in belongs to a nested block, which GitHub keeps hidden
    (#1109 security review). So does one with any other tag before it, since a
    browser shows the block's `<summary>` only as its own child (#1109 code
    review).
    """
    opener = _DETAILS_TAG.match(block)
    nested = _DETAILS_TAG.search(block, opener.end()) if opener else None
    summary = _SUMMARY.search(block, 0, nested.start() if nested else len(block))
    if summary is None or "<" in block[opener.end() if opener else 0:summary.start()]:
        return "\n"
    return f"\n{summary.group(1)}\n"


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

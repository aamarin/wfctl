"""The one reader for the tables in a branch's `test-plan.md`.

The scope check reads `Inputs`, the coverage check reads `Obligations`, and the
stale walkthrough check reads `Case evidence`. Each had the same table shape to
parse, so they share this rather than disagree about what a row is.
"""
from __future__ import annotations

import html
import re


# The two dispositions that close an obligation with no result. Each needs its
# whole form, so a bare or half-written one doesn't read as settled.
# A character, or one pair of parentheses with its contents, so the closing
# bracket that ends the cell is the one that opened it.
_PART = r"(?:[^()]|\([^()]*\))"
_ACCEPTED = re.compile(
    rf"accepted risk\s*\(\s*[^,()]*[^,()\s]\s*,\s*(?:[^()\s]|\([^()]*\)){_PART}*\)\.?"
)
_WITHDRAWN = re.compile(rf"withdrawn\s*\((?={_PART}*?\w){_PART}*\)\.?")
# Anything in angle brackets that doesn't open on a space is a template
# placeholder left unfilled, not only the contract's own `<person>` and
# `<where>`, whatever it opens on and whatever punctuation it holds, such as
# `<1-line reason>`, `<maintainer's name>`, or an empty `<>`. `closes` reads
# the cell with HTML entities decoded first, so an escaped bracket, which a
# rendered template pasted back leaves, counts as the bracket it stands for. A
# reason that uses `<` and `>` as comparison signs, with a space after `<`,
# still closes, so a placeholder written `< reason >` closes as well.
_UNSETTLED = re.compile(
    r"\b(pending|awaiting|tbd|todo(?!-)|unapproved|not yet)\b|<(?!\s)[^<>]*>"
)
# A link names a place, and its path can hold any of the words above. Links
# come out first, an autolink with its brackets, so its closing bracket can't
# end a placeholder. A bare URL stops at a bracket, so a placeholder written
# onto one, such as `https://host/issues/<number>`, stays behind to be found.
_LINK = re.compile(r"<https?://[^\s<>]*>|https?://[^\s()<>]+")


def closes(disposition: str) -> bool:
    """Whether a `Disposition` cell is `accepted risk (<person>, <where>)` or
    `withdrawn (<reason>)`, as the plan contract writes them.

    The reviewer still checks who the person is and whether they said it.
    A word such as "pending" leaves the row open even in a reason that only
    mentions it, since listing settled work costs less than dropping open work.
    """
    word = html.unescape(disposition.replace("*", "")).strip().lower()
    if _UNSETTLED.search(_LINK.sub("", word)):
        return False
    return bool(_ACCEPTED.fullmatch(word) or _WITHDRAWN.fullmatch(word))


def _cells(line: str) -> list[str]:
    inner = line.strip().removeprefix("|").removesuffix("|")
    return [
        cell.strip().replace("`", "").replace(r"\|", "|")
        for cell in re.split(r"(?<!\\)\|", inner)
    ]


def table_lines(text: str, heading: str) -> list[list[str]]:
    """The cells of every `|` line under `## <heading>`, up to the next `##`.

    For the scope check's save refusals, which must not miss a row because a
    blank line or a second table came before it.
    """
    inside = False
    found: list[list[str]] = []
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == f"## {heading}"
        elif inside and line.startswith("|"):
            found.append(_cells(line))
    return found


def plan_table(text: str, heading: str) -> list[dict[str, str]]:
    """The rows of the first table under the `##` or `###` heading `heading`,
    keyed by the header cells, with backticks removed.

    A row with fewer cells than the header is left out, so a half-written row
    never reads as one that says something.
    """
    inside = False
    header: list[str] = []
    rows: list[dict[str, str]] = []
    for line in text.splitlines():
        if line.startswith(("## ", "### ")):
            if header:
                break
            inside = line.lstrip("#").strip() == heading
        elif not inside:
            continue
        elif line.startswith("|"):
            cells = _cells(line)
            if not header:
                header = cells
            elif not all(set(cell) <= set("-: ") for cell in cells):
                if len(cells) >= len(header):
                    rows.append(dict(zip(header, cells)))
        elif header:
            break
    return rows

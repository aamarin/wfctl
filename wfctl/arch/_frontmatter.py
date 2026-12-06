"""Where a record's frontmatter ends, for every reader of the record.

Its own module because `_threat_codes` needs the rule too, and it can't import
`_records`, which imports it. A second copy of the rule there would be where
the two readers disagree about which lines are settings and which are body.
"""
from __future__ import annotations


def frontmatter_end(lines: list[str]) -> int | None:
    """Index just past the frontmatter's key lines; None when there is no block.

    The single place that knows how far frontmatter extends, so the parser and
    `supersede` cannot disagree about which lines are settings and which are
    body prose.

    An unterminated block ends at the last line rather than counting as absent:
    the keys above a missing final `---` are still the ones the author wrote,
    and dropping them would silently blank a record's status.
    """
    if not lines or lines[0].strip() != "---":
        return None
    return next(
        (i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), len(lines)
    )


def body_start(lines: list[str]) -> int:
    """Index of the first line below a closed frontmatter block, or 0.

    The section readers start here, since a YAML comment such as `## Log` in
    the frontmatter reads as a heading to a line scan, and `accept` wrote its
    Log line under one (#979).

    A block that never closes skips nothing. `frontmatter_end` runs it to the
    end of the file so its keys stay readable, but skipping that far would
    leave a record with no sections, and GitHub renders an unclosed `---` as a
    divider with markdown below it.
    """
    end = frontmatter_end(lines)
    return 0 if end is None or end == len(lines) else end + 1

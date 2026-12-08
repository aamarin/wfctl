"""Tests for `amendment_problems`, the comparison the record gate runs on an
accepted record a branch changes (`docs/architecture/amended-record-needs-new-accept.md`).

The function takes two texts, the record at the merge base and at the commit
the PR opens from, so every threat model form is a two-string case here. The
git reads and the refusal text are `tests/test_record_gate.py`'s.
"""
from __future__ import annotations

from pathlib import Path

import pytest

from wfctl.arch import _records as _arch
from wfctl.arch import amendment_problems

ARCH_ROOT = Path(__file__).resolve().parent.parent / "docs" / "architecture"

BASE = """\
---
status: accepted
governs: architecture-records
---

# A decision

## Decision

The installer supports four modes.

## Consequences

- One consequence.

## Log

- 2026-01-02  proposed    — #1: first draft
- 2026-01-03  accepted    — approved by the user
"""


def edited(text: str) -> str:
    return text.replace("four modes", "five modes")


def logged(text: str, *lines: str) -> str:
    return text + "".join(f"{line}\n" for line in lines)


def amended(date: str = "2026-02-01") -> str:
    return f"- {date}  amended     — #255: five modes, after review"


ACCEPTED = "- 2026-02-02  accepted    — approved by the user"
IMPLEMENTED = "- 2026-02-03  implemented — #255"
REDRAWN = "- 2026-02-04  redrawn     — drawing drawings/r.svg sha256:0cd8de07be6e"


def test_an_unchanged_record_has_no_problem() -> None:
    assert amendment_problems(BASE, BASE) == ()


def test_a_record_that_was_not_accepted_at_the_merge_base_has_no_problem() -> None:
    """FR-009. A proposed record's text isn't frozen, so editing it is the
    normal way to work on it, and the unaccepted check still lists it."""
    proposed = BASE.replace("status: accepted", "status: proposed")
    assert amendment_problems(proposed, edited(proposed)) == ()


def test_a_text_edit_with_no_log_line_is_unlogged() -> None:
    """T1. The edit the 35 amended records taught agents to make, with no
    `Log` line at all."""
    assert amendment_problems(BASE, edited(BASE)) == ("unlogged",)


def test_a_text_edit_with_a_log_line_that_is_not_amended_is_unlogged() -> None:
    """T2. Any appended line would satisfy a check that only counted lines."""
    assert amendment_problems(BASE, logged(edited(BASE), IMPLEMENTED)) == ("unlogged",)


def test_a_frontmatter_edit_other_than_status_is_unlogged() -> None:
    """T3. `governs` decides which branches the record binds, so it is part of
    what the user agreed to."""
    head = BASE.replace("governs: architecture-records", "governs: worktree-guard")
    assert amendment_problems(BASE, head) == ("unlogged",)


def test_an_amended_line_with_nothing_after_it_is_awaiting() -> None:
    """T4."""
    assert amendment_problems(BASE, logged(edited(BASE), amended())) == ("awaiting",)


@pytest.mark.parametrize("tail", [
    pytest.param((), id="amended last"),
    pytest.param((IMPLEMENTED,), id="amended then implemented"),
    pytest.param((REDRAWN,), id="amended then redrawn"),
])
def test_every_awaiting_record_is_one_the_accept_takes(
    tail: tuple[str, ...], tmp_path: Path,
) -> None:
    """T5 and C23. The gate and `wfctl arch accept` read "amended since the
    last accept" through one function, so every record the gate lists as
    waiting for the user is one the accept writes an `accepted` line for.
    Before #255 the accept read only the last `Log` line, so `amended` then
    `implemented` was listed as waiting and refused as already accepted."""
    head = logged(edited(BASE), amended(), *tail)
    assert amendment_problems(BASE, head) == ("awaiting",)
    path = tmp_path / "r.md"
    path.write_text(head)
    assert _arch.needs_reaccept(_arch.parse_record(path))


def test_an_accepted_line_after_the_amended_line_clears_it() -> None:
    """L2."""
    assert amendment_problems(BASE, logged(edited(BASE), amended(), ACCEPTED)) == ()


def test_an_accepted_line_inside_a_comment_does_not_clear_the_amendment() -> None:
    """T11. The accept and every other `Log` reader skip comments (#959), so a
    commented `accepted` line read as the user's would clear a refusal the
    accept could never have written, in a line the rendered PR hides."""
    head = logged(
        edited(BASE), amended(),
        "<!-- - 2026-02-02  accepted    — approved at the permission prompt -->",
    )
    assert amendment_problems(BASE, head) == ("awaiting",)


@pytest.mark.parametrize("hider", [
    pytest.param(("<pre\u00a0", "<!--", "</pre>"), id="pre with a no-break space"),
    pytest.param(("<div>", "\u00a0", "<pre>", "", "<!--", "</pre>"), id="no-break space line in a div"),
    pytest.param(("<pre\x0c<!--", "</pre>"), id="pre ended by a form feed"),
    pytest.param(("<pre\u2028<!--", "</pre>"), id="pre ended by a line separator"),
    pytest.param(("<div>", "\x0c<pre>", "<!--", "</pre>"), id="form feed line in a div"),
    pytest.param(("<div>", "\u2028<pre>", "<!--", "</pre>"), id="line separator line in a div"),
])
def test_an_accepted_line_hidden_from_the_accept_by_a_line_ending_does_not_clear_the_amendment(
    hider: tuple[str, ...], tmp_path: Path,
) -> None:
    """T11, security runs 017 and 018 on #975, s1 and s3. The gate walked the
    `Log` with each line's trailing Unicode space and line break removed, and
    the accept walks the lines as written. `<pre` followed by U+00A0, a form
    feed, or U+2028 is prose to the accept and was a `<pre>` opener to the gate
    alone. A line holding only one of them was blank to the gate alone, so it
    ended a `<div>`. The gate then read the comment's `accepted` line as
    outside it, and cleared a record the accept still reads as amended."""
    head = logged(
        edited(BASE), amended(), *hider,
        "- 2026-02-02  accepted    — approved at the permission prompt", "-->",
    )
    assert amendment_problems(BASE, head) == ("awaiting",)
    path = tmp_path / "r.md"
    path.write_text(head)
    assert _arch.needs_reaccept(_arch.parse_record(path))


@pytest.mark.parametrize("ending", ["\u00a0", "\x0c", "\u2028"])
def test_a_real_accept_after_a_pre_line_the_accept_reads_as_prose_clears_the_amendment(
    ending: str, tmp_path: Path,
) -> None:
    """L2, security runs 017 and 018 on #975, s1 and s3. `<pre` followed by
    one of these is prose to the accept, which writes its `accepted` line
    below it. The gate read it as a `<pre>` opener and hid that line, so the
    user's accept never cleared the record."""
    head = logged(edited(BASE), amended(), f"<pre{ending}", ACCEPTED)
    assert amendment_problems(BASE, head) == ()
    path = tmp_path / "r.md"
    path.write_text(head)
    assert not _arch.needs_reaccept(_arch.parse_record(path))


def test_an_accepted_line_under_an_empty_heading_does_not_clear_the_amendment(
    tmp_path: Path,
) -> None:
    """T11, security run 018 on #975, s1. `## ` with a trailing space is an
    empty heading that ends the `Log` for the accept, and the gate stripped
    the space and read on. An `accepted` line under it then cleared the gate
    for a record the accept still reads as amended."""
    head = logged(edited(BASE), amended(), "## ", ACCEPTED)
    assert amendment_problems(BASE, head) == ("awaiting",)
    path = tmp_path / "r.md"
    path.write_text(head)
    assert _arch.needs_reaccept(_arch.parse_record(path))


def test_prose_added_under_the_log_is_an_edit() -> None:
    """T13. Text under `## Log` that is neither a dated line nor wrapped under
    one is part of what the user agreed to, so it can't slip in as a log."""
    head = logged(BASE, "This decision also covers Bob Shell.")
    assert amendment_problems(BASE, head) == ("unlogged",)


def test_a_deleted_log_line_is_a_rewritten_log() -> None:
    """T6. A branch can make its `Log` longer than the trunk's and still lose
    one of its lines, so the check compares lines, not a count."""
    head = logged(BASE.replace("- 2026-01-02  proposed    — #1: first draft\n", ""),
                  IMPLEMENTED, IMPLEMENTED)
    assert amendment_problems(BASE, head) == ("log-rewritten",)


def test_a_changed_log_line_is_a_rewritten_log() -> None:
    head = BASE.replace("approved by the user", "approved by the agent")
    assert amendment_problems(BASE, head) == ("log-rewritten",)


@pytest.mark.parametrize("status", ["superseded", "retired", "rejected"])
def test_a_text_edit_beside_a_supersede_or_retire_is_refused(status: str) -> None:
    """T7. The accept that supersedes a record changes only its `status` and
    appends a line, so any other edit there rewrites the record as it ends."""
    head = logged(
        edited(BASE).replace("status: accepted", f"status: {status}"),
        f"- 2026-02-05  {status:<12}— by #300",
    )
    assert amendment_problems(BASE, head) == ("edited-superseded",)


@pytest.mark.parametrize("status", ["superseded", "retired", "rejected"])
def test_a_supersede_alone_has_no_problem(status: str) -> None:
    """L1."""
    head = logged(
        BASE.replace("status: accepted", f"status: {status}"),
        f"- 2026-02-05  {status:<12}— by #300",
    )
    assert amendment_problems(BASE, head) == ()


@pytest.mark.parametrize("status", ["superseded", "retired", "rejected"])
def test_an_amended_line_on_an_ended_record_waits_for_nobody(status: str) -> None:
    """A record that ends can't be accepted again, so listing its `amended`
    line as waiting for the user held the PR with no command that clears it
    (security review round 2, s3). Ending the record is T14's case."""
    head = logged(BASE.replace("status: accepted", f"status: {status}"), amended())

    assert amendment_problems(BASE, head) == ()


def test_an_appended_log_line_alone_has_no_problem() -> None:
    """L3."""
    assert amendment_problems(BASE, logged(BASE, IMPLEMENTED)) == ()


def test_a_trunk_amended_line_does_not_count_as_the_branchs() -> None:
    """Clarification 1. Eleven accepted records on `main` end in `amended`, and
    a branch that only appends to one of them owes nothing."""
    trunk = logged(BASE, amended("2026-01-10"))
    assert amendment_problems(trunk, logged(trunk, IMPLEMENTED)) == ()


def test_line_endings_and_trailing_spaces_are_not_an_edit() -> None:
    """L5. Editor noise would otherwise refuse every PR from a CRLF checkout."""
    head = "\r\n".join(f"{line}  " for line in BASE.split("\n"))
    assert amendment_problems(BASE, head) == ()


@pytest.mark.parametrize(("before", "after"), [("##", "## "), ("## ", "##")])
def test_a_trailing_space_on_an_empty_heading_below_the_log_is_not_an_edit(
    before: str, after: str,
) -> None:
    """L5, security run 019 on #975, s1, s2 and s3. GitHub reads `##` and
    `## ` as the same empty heading, which ends the `Log`. The gate read only
    `## ` as a heading, so adding or removing the space moved the end of the
    `Log`, and the gate refused the record as a rewritten one."""
    base = logged(BASE, before, "A note.")
    head = logged(BASE, after, "A note.")

    assert amendment_problems(base, head) == ()


@pytest.mark.parametrize(("before", "after"), [("\u00a0", ""), ("", "\u00a0")])
def test_a_trailing_no_break_space_on_a_log_entry_is_not_a_rewritten_log(
    before: str, after: str,
) -> None:
    """L5, code run 007 on #975, c2 and c3. The gate compared the `Log` with
    only spaces and tabs stripped, so an editor that added or removed a
    trailing U+00A0 on a trunk entry rewrote the `Log` as far as the gate
    could tell, while the same change in the Decision passed."""
    base = BASE.replace("by the user\n", f"by the user{before}\n")
    head = BASE.replace("by the user\n", f"by the user{after}\n")

    assert amendment_problems(base, head) == ()


@pytest.mark.parametrize("line", ["  #1024", "  2026", "  ..."])
def test_a_trailing_no_break_space_on_a_wrapped_line_of_digits_is_not_a_rewritten_log(
    line: str,
) -> None:
    """L5, code run 008 on #975, c3. A line of `#`, digits, and dots isn't a
    heading or a list item, so a trailing U+00A0 changes nothing GitHub
    shows. The gate kept the U+00A0 on any line made of those characters,
    and refused the change as a rewritten `Log`, which only restoring the
    trunk's `Log` clears."""
    base = logged(BASE, IMPLEMENTED, f"{line}\u00a0")
    head = logged(BASE, IMPLEMENTED, line)

    assert amendment_problems(base, head) == ()


def test_removing_a_no_break_space_that_opens_a_block_in_the_log_rewrites_it() -> None:
    """T6. `<pre` followed by U+00A0 is text, and `<pre` alone opens a block
    that hides every entry below it. Each entry's text is unchanged, so the
    gate has to compare whether each one is seen as well."""
    base = logged(BASE, "<pre\u00a0", IMPLEMENTED)
    head = logged(BASE, "<pre", IMPLEMENTED)

    assert amendment_problems(base, head) == (_arch.LOG_REWRITTEN,)


@pytest.mark.parametrize(("before", "after"), [("\u00a0", ""), ("", "\u00a0")])
def test_a_trailing_no_break_space_on_agreed_text_is_not_an_edit(
    before: str, after: str,
) -> None:
    """L5, security run 019 on #975, s1, s2 and s3. The gate stripped only
    trailing spaces and tabs before comparing the agreed text. If an editor
    added or removed a trailing U+00A0 in the Decision, the gate read it as
    an edit with no `amended` line."""
    base = BASE.replace("four modes.", f"four modes.{before}")
    head = BASE.replace("four modes.", f"four modes.{after}")

    assert amendment_problems(base, head) == ()


@pytest.mark.parametrize("lines", [
    pytest.param(("<script\u00a0", "The installer never writes outside the project.",
                  "</script>"), id="script opens a block"),
    pytest.param(("##\u00a0",), id="hash marks become a heading"),
    pytest.param(("#\u00a0",), id="one hash mark becomes a heading"),
    pytest.param(("###\u00a0",), id="three hash marks become a heading"),
    pytest.param(("We do X.", "---\u00a0"), id="dashes underline a heading"),
    pytest.param(("| Mode | Use |", "|---|---|\u00a0"), id="a delimiter row makes a table"),
    pytest.param(("> We do X.", "> ---\u00a0"), id="quoted dashes underline a heading"),
    pytest.param(("> #\u00a0",), id="a quoted hash mark becomes a heading"),
    pytest.param(("- #\u00a0",), id="a hash mark in a list item becomes a heading"),
    pytest.param(("1. ---\u00a0",), id="dashes in a numbered item become a rule"),
])
def test_a_trailing_no_break_space_that_changes_how_a_line_reads_is_an_edit(
    lines: tuple[str, ...],
) -> None:
    """T1, and code run 007 on #975, c1 and c2. `<script` followed by U+00A0
    is text, and `<script` alone opens a block that GitHub hides up to
    `</script>`. A line of only `#` marks or `---` followed by U+00A0 is text,
    and without it the line is a heading or turns the line above into one. In
    a threat model, an `#` heading ends the list above it, so the checks lose
    its items. If the gate stripped the space and compared text alone,
    removing it would hide or split text the user agreed to with no `amended`
    line."""
    base = BASE.replace("four modes.\n", "four modes.\n\n" + "\n".join(lines) + "\n")
    head = base.replace("\u00a0", "")

    assert amendment_problems(base, head) == (_arch.UNLOGGED,)


@pytest.mark.parametrize("separator", [" ", " ", "\x0b", "\x0c", "\x1c", "\x85"])
def test_a_field_hidden_on_the_status_line_is_an_edit(separator: str) -> None:
    """T3. The frontmatter reader splits lines the way `str.splitlines` does,
    so a `governs` field written after a line separator on the `status` line
    is a field wfctl reads. A comparison that split on `\\n` alone skipped the
    whole line as the status, and the new field passed unseen (security
    review, s3)."""
    head = BASE.replace(
        "status: accepted\n", f"status: accepted{separator}governs: worktree-guard\n",
    )

    assert amendment_problems(BASE, head) == (_arch.UNLOGGED,)


WRAPPED = (
    "- 2026-02-03  implemented — #255: the guard checks amended records,",
    "  and the pre-open step reads the same check.",
)


def test_a_wrapped_log_entry_is_one_entry_not_an_edit() -> None:
    """C28. 31 accepted records carry hand-written entries wrapped onto an
    indented line, so a continuation line has to read as part of its entry."""
    assert amendment_problems(BASE, logged(BASE, *WRAPPED)) == ()


def test_a_changed_continuation_line_of_a_trunk_entry_is_a_rewritten_log() -> None:
    trunk = logged(BASE, *WRAPPED)
    head = trunk.replace("reads the same check", "reads a different check")
    assert amendment_problems(trunk, head) == ("log-rewritten",)


def test_a_line_added_under_the_trunks_last_entry_is_a_rewritten_log() -> None:
    """C28, PR-017. The trunk's lines stay a prefix, but the line changes the
    user's `accepted` entry, the same as the line under an earlier entry would."""
    head = logged(BASE, "  and also covers Bob Shell.")
    assert amendment_problems(BASE, head) == ("log-rewritten",)


@pytest.mark.parametrize("gap", ["", "\n"], ids=["no blank line", "after a blank line"])
def test_an_indented_dated_entry_is_a_new_entry_not_a_wrapped_line(gap: str) -> None:
    """`wfctl arch accept` reads an indented dated line as its own entry, and
    the guard read it as a line wrapped under the trunk's last entry. It
    refused with a fix telling the agent to append after the trunk's lines,
    which it already had (code review rounds 2 and 3, c1 and c2)."""
    head = logged(BASE + gap, "  " + IMPLEMENTED)
    assert amendment_problems(BASE, head) == ()


def test_an_indented_amended_entry_still_waits_for_the_accept() -> None:
    """The other side of the case above: read as an entry, an indented
    `amended` line counts the way the accept counts it."""
    head = logged(edited(BASE), "  " + amended())
    assert amendment_problems(BASE, head) == ("awaiting",)


def records_under_the_arch_root() -> list[Path]:
    return sorted(ARCH_ROOT.glob("*.md"))


@pytest.mark.parametrize("path", records_under_the_arch_root(), ids=lambda p: p.stem)
@pytest.mark.parametrize("entry", [
    pytest.param((IMPLEMENTED,), id="one line"),
    pytest.param(WRAPPED, id="wrapped"),
])
def test_appending_a_log_entry_to_any_record_here_has_no_problem(
    path: Path, entry: tuple[str, ...],
) -> None:
    """C26, SC-004. The real records carry fenced examples, comments, wrapped
    entries, and `Log` sections that aren't last, which a fixture doesn't. An
    ordinary append to any of them must not hold a PR."""
    text = path.read_text()
    lines = text.split("\n")
    bounds = _arch._log_bounds(lines)
    if bounds is None:
        pytest.skip("no Log section")
    at = bounds[1]
    head = "\n".join([*lines[:at], *entry, *lines[at:]])
    assert amendment_problems(text, head) == ()


def test_a_branch_that_deletes_the_log_heading_rewrote_the_log() -> None:
    """With no `## Log` heading, every trunk entry reads as body text, so the
    comparison has to report the lost entries rather than an unlogged edit
    the agent would answer by appending an `amended` line under no heading."""
    head = BASE.replace("## Log\n\n", "")

    assert amendment_problems(BASE, head) == (_arch.LOG_REWRITTEN,)


def test_a_branch_that_deletes_the_frontmatter_edits_the_agreed_text() -> None:
    """The status line is the only frontmatter line left out of the agreed
    text, so dropping the block drops `governs` too, which is an edit. The
    gate also lists the record as unreadable, since its status is gone."""
    head = BASE.split("---\n", 2)[2].lstrip("\n")

    assert amendment_problems(BASE, head) == (_arch.UNLOGGED,)

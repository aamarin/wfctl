"""The guard's record checks: a pull request doesn't open or merge while the
branch's level-2 records contradict its own answer, or wait on a person.

Three rules, run by `_review_gate._judge` once every review group has reviewed
the commit the command acts on (`design-exceptions-live-with-specs`). The first
has a per-context form, for a repo whose domain page lists contexts:

1. The branch's own spec folder says no boundary moved, and the branch changes a
   level-2 record anyway. The gate reads the boundary exception before it asks
   git about records, so an agent that wrote "no new boundary" early and added
   a record later passes the gate with a wrong answer. The record answers the
   question, so the refusal prints the command that removes the exception.
2. The branch edits an accepted record's text with no `amended` line, rewrites
   a `Log` line the trunk had, or edits a record it also supersedes, retires,
   or rejects (`amended-record-needs-new-accept`). Before #255 the gate read only the
   status, so changed accepted text merged with nobody asked.
3. A level-2 record the branch changes has a status nobody ruled on, or an
   `amended` line with no `accepted` line after it. Before this, an unattended
   run could open and merge a PR whose boundary nobody approved, and
   `wfctl status` showing an unmet fact was the only sign.

Each rule is a function returning every problem it finds, and `refusal` joins
them for the guard. The pre-open step runs the same three functions, so the
guard and the step can't disagree about a branch
(`docs/architecture/design/809-check-returns-every-result.md`). Each reads the
changed records, so a refusal runs that diff three times.

The records are read at the commit the command acts on, through git, never from
the working tree: `gh pr merge` from the `main` checkout judges a branch that
isn't checked out, and the working tree there holds `main`'s records.

Like the review check, any error refuses. Nothing here imports `typer`, `rich`
or `_evidence`, since the guard runs before every Bash call. `rich` still loads
through `resolve_spec_dir`, once a command has matched.
"""
from __future__ import annotations

import shlex
from pathlib import Path
from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from wfctl.evidence import Problem

# The names the pre-open step records for each check, so a result written
# before a check shipped reads as missing it.
CONTRADICTION = "record-contradiction"
UNLOGGED_EDIT = "record-unlogged-edit"
UNACCEPTED = "record-unaccepted"


class GitSession(Protocol):
    """The two things these checks need from `_review_gate`'s session: the
    checkout to judge, and a git call that raises on failure so any error
    refuses. Named here rather than imported, since that class is private."""

    root: Path

    def run(self, *args: str, keep_cr: bool = False) -> str: ...


def touched(session: GitSession, trunk: str, head: str) -> list[Path]:
    """The level-2 records the branch adds or modifies, as repo-relative paths.

    Three dots, so a record the trunk gained after the branch point isn't the
    branch's. Deleted files are left out, since a deleted record decides nothing
    a person has to rule on. A path counts only when its parent is the arch
    root, which is the set `_evidence.branch_records` reads: level-3 records,
    views, scans and an old declaration all sit one level down.

    A record changed only by `redrawn` Log lines is left out, since a redraw is
    the user's sign-off on a layout fix and decides nothing (FR-026). Its diff
    and text come through the session, so a git error refuses here too.
    """
    from wfctl.arch import redraw_only
    from wfctl.core import arch_root, is_in_tree

    root = session.root
    arch = arch_root(root)
    if not is_in_tree(arch, root):
        # An arch root outside the working tree is never in the diff, so the
        # branch can't be shown to change a record there.
        return []
    relative = arch.resolve().relative_to(root.resolve())
    # NUL-separated, since git quotes a name holding a non-ASCII byte, `"`, `\`
    # or a control character, and the quoted line would fail the `.md` test.
    listed = session.run(
        "git", "diff", "-z", "--name-only", "--diff-filter=d",
        f"{trunk}...{head}", "--", str(relative),
    )
    records = [
        Path(name) for name in listed.split("\0")
        if name.endswith(".md") and Path(name).parent == relative
    ]
    # The diff is taken without the user's color, external diff tool, or
    # textconv filter, any of which rewrites the hunks `redraw_only` trusts.
    # The text keeps a lone carriage return, as `record_change` does, so its
    # lines number the way the hunk headers count them.
    return [
        path for path in records
        if not redraw_only(
            session.run(
                "git", "diff", "--no-color", "--no-ext-diff", "--no-textconv", "-U0",
                f"{trunk}...{head}", "--", str(path),
            ),
            session.run("git", "show", "--no-textconv", f"{head}:{path}", keep_cr=True),
        )
    ]


def _context_contradictions(
    session: GitSession, branch: str, head: str, records: list[Path], spec_dir: Path
) -> list[Problem]:
    """A problem for each record that governs a context the branch said needs
    no new boundary.

    The per-context form of the first rule. With a name list a branch-wide "no"
    can't be written, so that rule never fires and this one catches the same
    contradiction a context at a time. It lists the branch's own per-context
    files and never reads the name list, so a domain page moved back to draft
    after a branch wrote its notes doesn't switch it off (#653). A "no" for one
    context beside a record for another is not a contradiction (research R8).
    """
    from wfctl import _design_exceptions
    from wfctl.arch import parse_governs
    from wfctl.evidence import Problem

    said_none = set(_design_exceptions.boundary_contexts(spec_dir))
    if not said_none:
        return []
    found = []
    for record in records:
        governs = parse_governs(session.run("git", "show", f"{head}:{record}"))
        # Every matching context, so one run names every exception to delete
        # rather than one per run.
        for context in (c for c in governs if c in said_none):
            exception = _design_exceptions.path(
                spec_dir, _design_exceptions.BOUNDARY, context=context
            )
            found.append(Problem(CONTRADICTION, "fix", record.stem, (
                f"{branch} touches {record}, which governs {context}, "
                f"but its spec folder says {context} needs no new boundary.",
                "The record answers that context, so delete the exception:",
                f"rm {shlex.quote(str(exception))}",
            )))
    return found


def contradictions(session: GitSession, branch: str, head: str, trunk: str) -> list[Problem]:
    """A `fix` problem for each record the branch changes that contradicts its
    own "no boundary moved" answer, branch-wide or for one context.

    `trunk` is the ref `trunk_branch` returned, `origin/` prefix and all, since
    that is the ref git diffs against. A branch-wide "no" is contradicted by
    every record, so the per-context answers aren't read beside it.
    """
    from wfctl import _design_exceptions
    from wfctl.core import is_own_spec_dir, resolve_spec_dir
    from wfctl.evidence import Problem

    records = touched(session, trunk, head)
    if not records:
        return []
    # An epic's folder that a sub-issue falls back to isn't the sub-issue's: the
    # epic's "no" stays true for its other sub-issues, and the record answers it
    # for this one.
    spec_dir = resolve_spec_dir(branch, session.root)
    if spec_dir is None or not is_own_spec_dir(spec_dir, branch, session.root):
        return []
    if _design_exceptions.boundary(spec_dir) is None:
        return _context_contradictions(session, branch, head, records, spec_dir)
    exception = _design_exceptions.path(spec_dir, _design_exceptions.BOUNDARY)
    return [
        Problem(CONTRADICTION, "fix", record.stem, (
            f"{branch} touches {record}, but its spec folder says no boundary moved.",
            "The record answers the boundary question, so delete the exception:",
            f"rm {shlex.quote(str(exception))}",
        ))
        for record in records
    ]


def _record_changes(
    session: GitSession, trunk: str, head: str
) -> list[tuple[Path, str, tuple[str, ...]]]:
    """Each record the branch changes, with its text at `head` and what
    `amendment_problems` finds comparing it with the merge base.

    The merge base, not the trunk's tip, so an edit the trunk made after the
    branch left isn't read as the branch's, which is the base `touched` diffs
    from. `git ls-tree` tells a record the branch added, which has no base to
    compare, from a failed read, which refuses like every other git error here.
    """
    from wfctl.arch import amendment_problems

    records = touched(session, trunk, head)
    if not records:
        return []
    base = session.run("git", "merge-base", trunk, head).strip()
    changes = []
    for path in records:
        text = session.run("git", "show", f"{head}:{path}")
        found: tuple[str, ...] = ()
        if session.run("git", "ls-tree", "--name-only", base, "--", str(path)).strip():
            found = amendment_problems(session.run("git", "show", f"{base}:{path}"), text)
        changes.append((path, text, found))
    return changes


def _unlogged_lines(branch: str, path: Path, outcome: str, status: str) -> tuple[str, ...]:
    """The lines `contracts/guard-output.md` gives for one of the three
    outcomes the agent can fix itself."""
    from datetime import date

    from wfctl.arch import EDITED_SUPERSEDED, LOG_REWRITTEN, format_log_line

    if outcome == LOG_REWRITTEN:
        return (
            f"{branch} changes or deletes a Log line {path} had on the trunk.",
            "Restore the Log lines from the trunk, and append new lines after them.",
        )
    if outcome == EDITED_SUPERSEDED:
        return (
            f"{branch} edits {path} and also marks it {status}.",
            f"A {status} record keeps the text it had. Undo the edits outside its status"
            " field and Log.",
        )
    return (
        f"{branch} edits {path}, an accepted record, with no amended line.",
        "Append a line saying what changed and why, then ask the user to accept it again:",
        format_log_line(date.today().isoformat(), "amended", "<what changed and why>"),
        "If the decision itself changed, write a new record that supersedes it instead.",
    )


def unlogged_edits(session: GitSession, branch: str, head: str, trunk: str) -> list[Problem]:
    """A `fix` problem for each way the branch changed an accepted record that
    the agent can put right itself: text edited with no `amended` line, a trunk
    `Log` line changed or deleted, or text edited beside a supersede, retire,
    or reject.

    Kept apart from `contradictions`, whose name means the branch contradicts
    its own "no boundary moved" answer, since `check-body` and readers of the
    pre-open result read the check name.
    """
    from wfctl.arch import AWAITING, parse_status
    from wfctl.evidence import Problem

    return [
        Problem(UNLOGGED_EDIT, "fix", path.stem,
                _unlogged_lines(branch, path, outcome, parse_status(text)))
        for path, text, found in _record_changes(session, trunk, head)
        for outcome in found if outcome != AWAITING
    ]


def unaccepted(session: GitSession, branch: str, head: str, trunk: str) -> list[Problem]:
    """A `person` problem for each record the branch changes whose status
    nobody has ruled on, or that the branch amended with no `accepted` line
    after it.

    A record listed once: one whose status isn't ruled on keeps its status
    line even when the branch also amended it, since accepting it covers both.
    """
    from wfctl.arch import AWAITING, RULED_ON, parse_status
    from wfctl.evidence import Problem

    found = []
    for path, text, outcomes in _record_changes(session, trunk, head):
        status = parse_status(text)
        if status not in RULED_ON:
            line = f"{path.stem} ({status or 'unreadable'})"
        elif AWAITING in outcomes:
            line = f"{path.stem} (amended, not accepted since)"
        else:
            continue
        found.append(Problem(UNACCEPTED, "person", path.stem, (line,)))
    return found


def refusal(session: GitSession, branch: str, head: str, trunk: str) -> str | None:
    """The refusal for the branch's records at `head`, or None to allow it.

    Every contradiction prints first, then every unlogged edit, each as its own
    `✗` block, then every unaccepted record under one header. The agent fixes
    the first two itself, so they come before what waits on a person.
    """
    blocks = [
        "\n".join([f"✗ {p.lines[0]}", *(f"  {line}" for line in p.lines[1:])])
        for p in [
            *contradictions(session, branch, head, trunk),
            *unlogged_edits(session, branch, head, trunk),
        ]
    ]
    waiting = unaccepted(session, branch, head, trunk)
    if waiting:
        blocks.append("\n".join([
            f"✗ {branch} touches records nobody has accepted:",
            *(f"  {line}" for p in waiting for line in p.lines),
            # The agent's accept makes its own checks and refuses what stays
            # the person's, so naming it here can't widen what it accepts.
            "  Under auto-approve, first run wfctl arch agent-accept <slug> on each record"
            " this branch adds.",
            "  Ask a person to accept each amended record, and to accept or reject each"
            " proposed one, before the PR opens.",
        ]))
    return "\n".join(blocks) or None

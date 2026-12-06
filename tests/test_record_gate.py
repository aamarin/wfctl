"""Tests for the guard's record checks (`wfctl/_record_gate.py`).

Each test runs a hook payload through `_hook.worktree_guard`, the same way the
host does, on the real repository `test_review_gate.py` builds: a bare
`origin`, a `main` checkout, and worktrees on `604-x` and `630-x`. The review
groups are completed first in every test that expects the record checks to
run, since they run only once the review check finds nothing pending.
"""
from __future__ import annotations

import json
import shlex
from datetime import date
from pathlib import Path

import pytest

from tests.test_paths import _delivery_map
from tests import test_review_gate
from tests.test_review_gate import Guard, Repos, git
from wfctl import _design_exceptions, _record_gate, _review_gate, evidence

# `test_review_gate`'s repository and guard, shared rather than rebuilt: the
# record checks run only after its review check, on the same repository.
repos = test_review_gate.repos
guard = test_review_gate.guard

RECORD = "---\nstatus: {status}\n---\n\n# A decision\n"


@pytest.fixture
def specs(repos: Repos, monkeypatch: pytest.MonkeyPatch) -> Path:
    """One spec root every checkout reads, as a repo that records a spec root
    outside its working tree does."""
    root = repos.tmp / "specs"
    root.mkdir()
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(root))
    return root


def record(repo: Path, slug: str, status: str, under: str = "") -> str:
    """Commit one record on `repo`'s branch and push it, returning the commit."""
    folder = repo / "docs" / "architecture" / under
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{slug}.md").write_text(RECORD.format(status=status))
    git(repo, "add", "docs")
    git(repo, "commit", "-q", "-m", f"record {slug}")
    git(repo, "push", "-q", "origin", "HEAD")
    return git(repo, "rev-parse", "HEAD")


def own_exception(specs: Path, branch: str) -> Path:
    spec_dir = specs / branch
    _design_exceptions.write(spec_dir, _design_exceptions.BOUNDARY, "nothing moves")
    return _design_exceptions.path(spec_dir, _design_exceptions.BOUNDARY)


def test_a_record_contradicting_the_branchs_own_answer_is_refused(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Scenario 5.3. The gate reads the exception before it asks git about
    records, so a "no new boundary" written early and a record added later both
    pass it. The record is the answer, so the refusal says to delete the
    exception and prints the path to delete."""
    exception = own_exception(specs, "604-x")
    record(repos.feature, "owns-a-thing", "accepted")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert err == (
        "✗ 604-x touches docs/architecture/owns-a-thing.md, but its spec folder says no "
        "boundary moved.\n"
        "  The record answers the boundary question, so delete the exception:\n"
        f"  rm {shlex.quote(str(exception))}\n"
    )


def test_an_exception_inherited_from_an_epic_is_not_a_contradiction(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Scenario 5.4. The epic's "no" stays true for its other sub-issues, and
    this sub-issue's record answers the question for it, so refusing would ask
    the sub-issue to delete an answer its siblings still rely on."""
    epic = specs / "600-epic"
    epic.mkdir()
    (epic / "delivery.md").write_text(_delivery_map("#604"))
    _design_exceptions.write(epic, _design_exceptions.BOUNDARY, "the epic reuses the store")
    record(repos.feature, "owns-a-thing", "accepted")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_proposed_record_holds_both_the_create_and_the_merge(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Scenario 5.5. Before this, a record nobody accepted showed as an unmet
    fact in `wfctl status` and nothing else, so an unattended run could open
    and merge a PR whose boundary nobody approved."""
    head = record(repos.feature, "owns-a-thing", "proposed")
    repos.complete(repos.feature, "604-x")
    repos.gh(prs={"": {"headRefName": "604-x", "headRefOid": head}})
    expected = (
        "✗ 604-x touches records nobody has accepted:\n"
        "  owns-a-thing (proposed)\n"
        "  Under auto-approve, first run wfctl arch agent-accept <slug> on each record"
        " this branch adds.\n"
        "  Ask a person to accept each amended record, and to accept or reject each"
        " proposed one, before the PR opens.\n"
    )

    assert guard("gh pr create --fill", repos.feature) == (2, expected)
    assert guard("gh pr merge --merge", repos.feature) == (2, expected)


def test_a_merge_from_main_reads_the_status_at_the_prs_head(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Scenario 5.6. `gh pr merge` from the `main` checkout judges a branch that
    isn't checked out. A check that read the working tree would find `main`'s
    records there, here an accepted copy of the same slug, and let the merge
    through."""
    head = record(repos.other, "owns-a-thing", "proposed")
    repos.complete(repos.other, "630-x")
    repos.gh(prs={"630": {"headRefName": "630-x", "headRefOid": head}})
    stale = repos.main / "docs" / "architecture"
    stale.mkdir(parents=True)
    (stale / "owns-a-thing.md").write_text(RECORD.format(status="accepted"))

    code, err = guard("gh pr merge 630", repos.main)

    assert code == 2
    assert "  owns-a-thing (proposed)" in err


def test_a_git_failure_reading_the_records_refuses(
    repos: Repos, guard: Guard, specs: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-018. Like the review check, an error refuses: a check that allowed on
    error would let every bug through as an approved boundary."""
    record(repos.feature, "owns-a-thing", "accepted")
    repos.complete(repos.feature, "604-x")
    run = _review_gate._Session.run

    def diff_fails(self: _review_gate._Session, *args: str) -> str:
        if args[0] == "git" and "diff" in args:
            raise _review_gate._Failed("git diff failed: bad revision")
        return run(self, *args)

    monkeypatch.setattr(_review_gate._Session, "run", diff_fails)

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert "✗ the review check failed: git diff failed: bad revision" in err


@pytest.mark.parametrize("exception", [True, False], ids=["exception", "no-exception"])
def test_a_level_3_record_alone_passes_both_checks(
    repos: Repos, guard: Guard, specs: Path, exception: bool,
) -> None:
    """A level-3 record governs one feature and draws no boundary, so it
    neither contradicts "no new boundary" nor needs a person's ruling here."""
    if exception:
        own_exception(specs, "604-x")
    record(repos.feature, "a-choice", "proposed", under="design")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_deleted_file_under_the_arch_root_passes(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """A deleted record decides nothing a person has to rule on, at the top
    level or under a subdirectory, so `--diff-filter=d` leaves it out."""
    record(repos.main, "old", "proposed")
    record(repos.main, "a-scan", "proposed", under="scans")
    git(repos.feature, "fetch", "-q", "origin")
    git(repos.feature, "merge", "-q", "origin/main")
    git(repos.feature, "rm", "-q", "docs/architecture/old.md", "docs/architecture/scans/a-scan.md")
    git(repos.feature, "commit", "-q", "-m", "drop them")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_record_the_trunk_gained_after_the_branch_point_is_not_the_branchs(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The diff runs from the merge base, so a proposed record that reached
    `main` after the branch was cut holds only the branch that wrote it."""
    record(repos.main, "someone-elses", "proposed")
    git(repos.feature, "fetch", "-q", "origin")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_the_guard_lists_the_records_the_accepted_fact_lists(
    repos: Repos, specs: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The guard and the "architecture accepted" fact have to agree on which
    records the branch changed. Built twice, they would drift, and a branch
    held for a record the fact never listed is held for a reason nothing else
    on screen names."""
    from wfctl._evidence import branch_records
    from wfctl.core._paths import arch_root, trunk_branch
    from wfctl._record_gate import touched

    record(repos.main, "old", "accepted")
    git(repos.feature, "fetch", "-q", "origin")
    git(repos.feature, "merge", "-q", "origin/main")
    record(repos.feature, "new-one", "proposed")
    record(repos.feature, "a-choice", "proposed", under="design")
    record(repos.feature, "a-scan", "proposed", under="scans")
    git(repos.feature, "rm", "-q", "docs/architecture/old.md")
    git(repos.feature, "commit", "-q", "-m", "drop old")
    monkeypatch.chdir(repos.feature)
    monkeypatch.setenv("WFCTL_BRANCH", "604-x")

    session = _review_gate._Session.open(str(repos.feature))
    trunk = trunk_branch(repos.feature)
    assert trunk is not None
    head = git(repos.feature, "rev-parse", "HEAD")
    listed = sorted(p.stem for p in touched(session, trunk, head))

    assert listed == ["new-one"]
    assert listed == sorted(branch_records(repos.feature, arch_root(repos.feature)))


def test_a_branch_with_no_records_passes_whatever_its_spec_folder_says(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The existing guard tests run on branches with no records, and must stay
    green unchanged. The record checks ask git for nothing more once the list
    comes back empty."""
    own_exception(specs, "604-x")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")
    assert json.loads(repos.table.read_text())["repo"] == "acme/widgets"


def test_the_printed_rm_survives_a_quote_in_the_spec_folders_path(
    repos: Repos, guard: Guard, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The refusal tells the agent to run the `rm` it prints. Wrapped in bare
    single quotes, a path holding one closed the quote early, so the shell ran
    the rest of the path as a second command."""
    root = repos.tmp / "it's specs"
    root.mkdir()
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(root))
    exception = own_exception(root, "604-x")
    record(repos.feature, "owns-a-thing", "accepted")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    command = err.splitlines()[-1].strip()
    assert shlex.split(command) == ["rm", str(exception)]


def test_a_proposed_record_with_a_non_ascii_name_still_holds_the_pr(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Git quotes a path holding a non-ASCII character in `--name-only` output,
    so the line ended in `.md"` and the `.md` test dropped it. A proposed
    record named that way let a PR open that nobody had accepted."""
    record(repos.feature, "décision", "proposed")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert "décision (proposed)" in err


def test_a_proposed_record_with_a_quote_in_its_name_still_holds_the_pr(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """`core.quotePath=false` stops git quoting non-ASCII names only. A name
    holding `"` still came back quoted, ending in `.md"`, and the guard dropped
    it while `branch_records` listed it."""
    record(repos.feature, 'a"b', "proposed")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert 'a"b (proposed)' in err


def test_a_folder_found_by_issue_number_is_the_branchs_own(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Plan review PR-020. `resolve_spec_dir` finds `604-other` for branch
    `604-x` by its issue number, so the folder is the branch's own. Comparing
    exact names called it an epic's, and the guard let a record through beside
    the branch's own "no boundary moved"."""
    spec_dir = specs / "604-other"
    _design_exceptions.write(spec_dir, _design_exceptions.BOUNDARY, "nothing moves")
    record(repos.feature, "owns-a-thing", "accepted")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert "but its spec folder says no boundary moved" in err


# --- #649: a per-context "no" and a record about the same context ------------


def governed_record(repo: Path, slug: str, governs: str, status: str = "accepted") -> str:
    """Commit one level-2 record that governs `governs`, and push it."""
    folder = repo / "docs" / "architecture"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{slug}.md").write_text(
        f"---\nstatus: {status}\ngoverns: {governs}\n---\n\n# A decision\n"
    )
    git(repo, "add", "docs")
    git(repo, "commit", "-q", "-m", f"record {slug}")
    git(repo, "push", "-q", "origin", "HEAD")
    return git(repo, "rev-parse", "HEAD")


def own_context_exception(specs: Path, branch: str, context: str) -> Path:
    spec_dir = specs / branch
    _design_exceptions.write(
        spec_dir, _design_exceptions.BOUNDARY, "nothing moves", context=context
    )
    return _design_exceptions.path(spec_dir, _design_exceptions.BOUNDARY, context=context)


def test_a_record_that_governs_a_context_the_branch_said_needs_none_is_refused(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """A per-context "no" and a record for that same context contradict each
    other, as #635's branch-wide pair does. With a name list the branch-wide
    check can never fire, so this is the one that catches it (FR-021)."""
    exception = own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "session-continuity, attention")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert err == (
        "✗ 604-x touches docs/architecture/owns-a-thing.md, which governs "
        "session-continuity, but its spec folder says session-continuity needs no new "
        "boundary.\n"
        "  The record answers that context, so delete the exception:\n"
        f"  rm {shlex.quote(str(exception))}\n"
    )


def test_a_record_that_governs_two_excepted_contexts_names_both_exceptions(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The check took only the first matching context, so deleting the one
    exception it named and running again turned up the second. That's the
    one-at-a-time loop #809 set out to end (CodeRabbit on #908)."""
    first = own_context_exception(specs, "604-x", "session-continuity")
    second = own_context_exception(specs, "604-x", "install-and-drift")
    governed_record(repos.feature, "owns-a-thing", "session-continuity, install-and-drift")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert f"rm {shlex.quote(str(first))}" in err
    assert f"rm {shlex.quote(str(second))}" in err


def test_a_record_for_a_different_context_is_not_a_contradiction(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The "no" is for `session-continuity` and the record is about
    `install-and-drift`, so both are true (research R8). The record is accepted,
    so the check for unaccepted records doesn't refuse it first."""
    own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "install-and-drift")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_the_check_runs_without_a_name_list_on_the_domain_page(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The check lists the branch's per-context files and doesn't read the name
    list, so moving the domain page back to draft after a branch wrote its
    notes doesn't stop it (#653). This repository has no domain page at all."""
    own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "session-continuity")
    repos.complete(repos.feature, "604-x")

    code, _ = guard("gh pr create --fill", repos.feature)

    assert code == 2


def test_a_per_context_exception_inherited_from_an_epic_is_not_a_contradiction(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The epic's "no" stays true for its other sub-issues, as its branch-wide
    one does."""
    epic = specs / "600-epic"
    epic.mkdir()
    (epic / "delivery.md").write_text(_delivery_map("#604"))
    _design_exceptions.write(
        epic, _design_exceptions.BOUNDARY, "reuses the store", context="session-continuity"
    )
    governed_record(repos.feature, "owns-a-thing", "session-continuity")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_the_branch_wide_contradiction_is_named_before_the_per_context_one(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    exception = own_exception(specs, "604-x")
    own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "session-continuity")
    repos.complete(repos.feature, "604-x")

    _, err = guard("gh pr create --fill", repos.feature)

    assert f"rm {shlex.quote(str(exception))}" in err


# --- #769: a redraw is not a changed record ----------------------------------

ACCEPTED_WITH_LOG = (
    "---\nstatus: accepted\n---\n\n# A decision\n\n## Log\n\n"
    "- 2026-09-26  accepted  — the walkthrough · drawing drawings/a-data-flow.svg "
    "sha256:000000000000\n"
)
REDRAWN = (
    "- 2026-11-20  redrawn     — the walkthrough · drawing drawings/a-data-flow.svg "
    "sha256:3f9a0c1b2d4e\n"
)


def accepted_on_trunk_then_redrawn(repos: Repos, *extra: str) -> None:
    """Put an accepted record on `main`, then commit a `redrawn` line to it on
    the branch, followed by any `extra` lines. The gate reads through git at the
    commit, so the redraw has to be committed rather than left in the tree."""
    folder = repos.main / "docs" / "architecture"
    folder.mkdir(parents=True)
    (folder / "owns-a-thing.md").write_text(ACCEPTED_WITH_LOG)
    git(repos.main, "add", "docs")
    git(repos.main, "commit", "-q", "-m", "accepted record")
    git(repos.main, "push", "-q", "origin", "HEAD")
    git(repos.feature, "fetch", "-q", "origin")
    git(repos.feature, "merge", "-q", "origin/main")
    # The merge made the record trunk's, so the diff the gate reads starts here.
    path = repos.feature / "docs" / "architecture" / "owns-a-thing.md"
    path.write_text(path.read_text() + REDRAWN + "".join(extra))
    git(repos.feature, "commit", "-qam", "redraw it")


def test_a_redraw_alone_does_not_contradict_the_branchs_no_boundary_answer(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """FR-026. A redraw is the user's sign-off on a layout fix, not a new
    decision. Counted as a changed record, the gate refused the PR of a branch
    that truthfully says no boundary moved, and told its author to delete that
    answer."""
    own_exception(specs, "604-x")
    accepted_on_trunk_then_redrawn(repos)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_an_accepted_line_beside_a_redraw_still_contradicts_the_answer(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """A `redrawn` line is the only edit the gate lets through. A hand-written
    `accepted` line next to it claims a second agreement, so the record counts as
    changed and the refusal is the one a touched record gets today."""
    exception = own_exception(specs, "604-x")
    accepted_on_trunk_then_redrawn(
        repos, "- 2026-11-20  accepted  — written by hand\n"
    )
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert err == (
        "✗ 604-x touches docs/architecture/owns-a-thing.md, but its spec folder says no "
        "boundary moved.\n"
        "  The record answers the boundary question, so delete the exception:\n"
        f"  rm {shlex.quote(str(exception))}\n"
    )


# --- #809: every problem, as the pre-open step reads them ---------------------


def _checks(repos: Repos) -> tuple[_review_gate._Session, str, str, str]:
    """The arguments the guard and the pre-open step both pass a record check."""
    session = _review_gate._Session.open(str(repos.feature))
    return session, "604-x", git(repos.feature, "rev-parse", "HEAD"), "refs/remotes/origin/main"


def test_a_contradiction_is_one_fix_problem_holding_the_guards_lines(
    repos: Repos, specs: Path,
) -> None:
    """The step prints a problem's lines under its own header, so the lines are
    the guard's block without the `✗ ` and indent that only the guard's layout
    needs."""
    exception = own_exception(specs, "604-x")
    record(repos.feature, "owns-a-thing", "accepted")

    assert _record_gate.contradictions(*_checks(repos)) == [evidence.Problem(
        _record_gate.CONTRADICTION, "fix", "owns-a-thing", (
            "604-x touches docs/architecture/owns-a-thing.md, but its spec folder "
            "says no boundary moved.",
            "The record answers the boundary question, so delete the exception:",
            f"rm {shlex.quote(str(exception))}",
        ),
    )]


def test_each_unaccepted_record_is_one_person_problem(repos: Repos, specs: Path) -> None:
    """`check-body` looks for each subject in the PR body, so a problem per
    record lets it name the one record the body leaves out."""
    record(repos.feature, "owns-a-thing", "proposed")
    record(repos.feature, "owns-another", "proposed")

    assert _record_gate.unaccepted(*_checks(repos)) == [
        evidence.Problem(_record_gate.UNACCEPTED, "person", "owns-a-thing", ("owns-a-thing (proposed)",)),
        evidence.Problem(_record_gate.UNACCEPTED, "person", "owns-another", ("owns-another (proposed)",)),
    ]


def test_one_refusal_names_a_contradiction_and_an_unaccepted_record(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """Before #809 the guard stopped at the contradiction, so the agent heard
    about the proposed record only after deleting the exception and trying
    again."""
    exception = own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "session-continuity")
    governed_record(repos.feature, "owns-another", "attention", status="proposed")
    repos.complete(repos.feature, "604-x")

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert err == (
        "✗ 604-x touches docs/architecture/owns-a-thing.md, which governs "
        "session-continuity, but its spec folder says session-continuity needs no new "
        "boundary.\n"
        "  The record answers that context, so delete the exception:\n"
        f"  rm {shlex.quote(str(exception))}\n"
        "✗ 604-x touches records nobody has accepted:\n"
        "  owns-another (proposed)\n"
        "  Under auto-approve, first run wfctl arch agent-accept <slug> on each record"
        " this branch adds.\n"
        "  Ask a person to accept each amended record, and to accept or reject each"
        " proposed one, before the PR opens.\n"
    )


def test_two_records_contradicting_one_context_are_both_named(
    repos: Repos, specs: Path,
) -> None:
    """The per-context check used to return the first record it found, so the
    second record's contradiction surfaced only on the next run."""
    own_context_exception(specs, "604-x", "session-continuity")
    governed_record(repos.feature, "owns-a-thing", "session-continuity")
    governed_record(repos.feature, "owns-another", "session-continuity")

    found = _record_gate.contradictions(*_checks(repos))

    assert [p.subject for p in found] == ["owns-a-thing", "owns-another"]


# --- #255: an accepted record changed on a branch -----------------------------

SLUG = "install-modes"
PATH = f"docs/architecture/{SLUG}.md"
TRUNK_RECORD = (
    "---\nstatus: accepted\ngoverns: architecture-records\n---\n\n# A decision\n\n"
    "## Decision\n\nThe installer supports four modes.\n\n## Log\n\n"
    "- 2026-01-02  proposed    — #1: first draft\n"
    "- 2026-01-03  accepted    — approved by the user\n"
)
AMENDED = "- 2026-02-01  amended     — #255: five modes, after review\n"
IMPLEMENTED = "- 2026-02-03  implemented — #255\n"
LAST_LINE = (
    "  Ask a person to accept each amended record, and to accept or reject each"
    " proposed one, before the PR opens.\n"
)


def on_trunk(repos: Repos, text: str = TRUNK_RECORD, slug: str = SLUG) -> None:
    """Put a record on `main` and merge it into the branch, so the merge base the
    gate reads holds it."""
    folder = repos.main / "docs" / "architecture"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{slug}.md").write_text(text)
    git(repos.main, "add", "docs")
    git(repos.main, "commit", "-q", "-m", f"record {slug}")
    git(repos.main, "push", "-q", "origin", "HEAD")
    git(repos.feature, "fetch", "-q", "origin")
    git(repos.feature, "merge", "-q", "origin/main")


def on_branch(repos: Repos, text: str, slug: str = SLUG, newline: str | None = None) -> None:
    folder = repos.feature / "docs" / "architecture"
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / f"{slug}.md").open("w", newline=newline) as f:
        f.write(text)
    git(repos.feature, "add", "docs")
    git(repos.feature, "commit", "-q", "-m", f"change {slug}")


def edited(text: str = TRUNK_RECORD) -> str:
    return text.replace("four modes", "five modes")


def unlogged(path: str = PATH) -> str:
    return (
        f"✗ 604-x edits {path}, an accepted record, with no amended line.\n"
        "  Append a line saying what changed and why, then ask the user to accept it again:\n"
        f"  - {date.today().isoformat()}  amended     — <what changed and why>\n"
        "  If the decision itself changed, write a new record that supersedes it instead.\n"
    )


def waiting(*lines: str) -> str:
    return (
        "✗ 604-x touches records nobody has accepted:\n"
        + "".join(f"  {line}\n" for line in lines)
        + "  Under auto-approve, first run wfctl arch agent-accept <slug> on each record"
        " this branch adds.\n"
        + LAST_LINE
    )


@pytest.mark.parametrize("change", [
    pytest.param(edited(), id="no log line"),
    pytest.param(edited() + IMPLEMENTED, id="a log line that is not amended"),
    pytest.param(
        TRUNK_RECORD.replace("architecture-records", "worktree-guard"), id="governs",
    ),
])
def test_an_unlogged_edit_to_an_accepted_record_is_refused_with_the_fix(
    repos: Repos, guard: Guard, specs: Path, change: str,
) -> None:
    """C1 - C3, T1 - T3. Before #255 the gate read only the status, so an agent
    following the 35 records amended by hand could change accepted text and
    open the PR, and the user saw it only by reading the record's diff."""
    on_trunk(repos)
    on_branch(repos, change)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (2, unlogged())
    assert _record_gate.unlogged_edits(*_checks(repos)) == [evidence.Problem(
        _record_gate.UNLOGGED_EDIT, "fix", SLUG, tuple(
            line.removeprefix("✗ ").removeprefix("  ") for line in unlogged().splitlines()
        ),
    )]


@pytest.mark.parametrize("tail", [
    pytest.param("", id="amended last"),
    pytest.param(IMPLEMENTED, id="amended then implemented"),
])
def test_an_amendment_waits_for_the_users_accept(
    repos: Repos, guard: Guard, specs: Path, tail: str,
) -> None:
    """C4, C5, T4, T5. An amendment the agent logged still needs the user, so
    the record joins the list a person rules on, and the list's last line no
    longer says only proposed records wait."""
    on_trunk(repos)
    on_branch(repos, edited() + AMENDED + tail)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (
        2, waiting(f"{SLUG} (amended, not accepted since)"),
    )
    assert _record_gate.unaccepted(*_checks(repos)) == [evidence.Problem(
        _record_gate.UNACCEPTED, "person", SLUG, (f"{SLUG} (amended, not accepted since)",),
    )]


def test_a_rewritten_trunk_log_is_refused(repos: Repos, guard: Guard, specs: Path) -> None:
    """C6, T6. The branch's `Log` is longer than the trunk's and still lost a
    line, so a count would let it through."""
    on_trunk(repos)
    on_branch(
        repos,
        TRUNK_RECORD.replace("- 2026-01-02  proposed    — #1: first draft\n", "")
        + IMPLEMENTED + IMPLEMENTED,
    )
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (2, (
        f"✗ 604-x changes or deletes a Log line {PATH} had on the trunk.\n"
        "  Restore the Log lines from the trunk, and append new lines after them.\n"
    ))


@pytest.mark.parametrize("status", ["superseded", "retired"])
def test_an_edit_beside_a_supersede_or_retire_is_refused(
    repos: Repos, guard: Guard, specs: Path, status: str,
) -> None:
    """C7, T7. The accept that supersedes a record changes only its status and
    appends a line, so any other edit rewrites the record as it ends."""
    on_trunk(repos)
    on_branch(
        repos,
        edited().replace("status: accepted", f"status: {status}")
        + f"- 2026-02-05  {status:<12}— by #300\n",
    )
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (2, (
        f"✗ 604-x edits {PATH} and also marks it {status}.\n"
        f"  A {status} record keeps the text it had. Undo the edits outside its status"
        " field and Log.\n"
    ))


def test_a_git_failure_reading_the_merge_base_refuses(
    repos: Repos, guard: Guard, specs: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C17, FR-010. A failed read would otherwise look like a record the branch
    added, which the check leaves alone."""
    on_trunk(repos)
    on_branch(repos, edited())
    repos.complete(repos.feature, "604-x")
    run = _review_gate._Session.run

    def ls_tree_fails(self: _review_gate._Session, *args: str, **kw: bool) -> str:
        if args[:2] == ("git", "ls-tree"):
            raise _review_gate._Failed("git ls-tree failed: bad object")
        return run(self, *args, **kw)

    monkeypatch.setattr(_review_gate._Session, "run", ls_tree_fails)

    code, err = guard("gh pr create --fill", repos.feature)

    assert code == 2
    assert "✗ the review check failed: git ls-tree failed: bad object" in err


def test_a_proposed_trunk_record_edited_on_the_branch_is_only_listed_as_proposed(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """C19, FR-009. A proposed record's text isn't frozen yet."""
    proposed = TRUNK_RECORD.replace("status: accepted", "status: proposed")
    on_trunk(repos, proposed)
    on_branch(repos, edited(proposed))
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (2, waiting(f"{SLUG} (proposed)"))


@pytest.mark.parametrize("amend", [False, True], ids=["no amended line", "amended line"])
def test_an_accepted_record_set_back_to_proposed_and_edited(
    repos: Repos, guard: Guard, specs: Path, amend: bool,
) -> None:
    """C21, clarification 2. Setting the status back doesn't excuse the edit,
    and a record proposed at the head gets only its `(proposed)` line."""
    on_trunk(repos)
    on_branch(
        repos,
        edited().replace("status: accepted", "status: proposed") + (AMENDED if amend else ""),
    )
    repos.complete(repos.feature, "604-x")

    expected = waiting(f"{SLUG} (proposed)")
    assert guard("gh pr create --fill", repos.feature) == (
        2, expected if amend else unlogged() + expected,
    )


def test_one_refusal_orders_a_contradiction_an_unlogged_edit_and_an_amendment(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """C27. The contract prints contradictions, then unlogged edits, then the
    list a person rules on, so the agent fixes its own problems before asking."""
    exception = own_exception(specs, "604-x")
    on_trunk(repos)
    on_trunk(repos, slug="other-modes")
    on_branch(repos, edited())
    on_branch(repos, edited() + AMENDED, slug="other-modes")
    repos.complete(repos.feature, "604-x")

    def contradiction(path: str) -> str:
        return (
            f"✗ 604-x touches {path}, but its spec folder says no boundary moved.\n"
            "  The record answers the boundary question, so delete the exception:\n"
            f"  rm {shlex.quote(str(exception))}\n"
        )

    assert guard("gh pr create --fill", repos.feature) == (2, (
        contradiction(PATH)
        + contradiction("docs/architecture/other-modes.md")
        + unlogged()
        + waiting("other-modes (amended, not accepted since)")
    ))


@pytest.mark.parametrize("change", [
    pytest.param(edited() + AMENDED + "- 2026-02-02  accepted    — approved by the user\n",
                 id="amended then accepted"),
    pytest.param(TRUNK_RECORD + IMPLEMENTED, id="a log line appended"),
    pytest.param(
        TRUNK_RECORD.replace("status: accepted", "status: superseded")
        + "- 2026-02-05  superseded  — by successor\n",
        id="the accept's supersede",
    ),
])
def test_an_ordinary_change_to_an_accepted_record_passes(
    repos: Repos, guard: Guard, specs: Path, change: str,
) -> None:
    """C8 - C10, L1 - L3. A check that refused these would be worked around."""
    on_trunk(repos)
    on_branch(repos, change)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_trunk_record_already_ending_in_amended_passes_an_appended_line(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """C20, clarification 1. Eleven accepted records on `main` end in `amended`,
    and only the branch's own lines count."""
    on_trunk(repos, TRUNK_RECORD + AMENDED)
    on_branch(repos, TRUNK_RECORD + AMENDED + IMPLEMENTED)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_trunk_amendment_after_the_branch_point_is_not_the_branchs_edit(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """The gate compares against the merge base, not the trunk's tip. Every
    other gate test merges `main` into the branch, so the two were the same
    commit, and a gate reading the tip passed them all (code review round 1,
    c2). Read from the tip, the trunk's later amendment would look like the
    branch rewrote the record and its `Log`."""
    on_trunk(repos)
    later = repos.main / "docs" / "architecture" / f"{SLUG}.md"
    later.write_text(
        edited() + AMENDED + "- 2026-02-02  accepted    — approved by the user\n"
    )
    git(repos.main, "commit", "-q", "-am", "amend on main")
    git(repos.main, "push", "-q", "origin", "HEAD")
    git(repos.feature, "fetch", "-q", "origin")
    on_branch(repos, TRUNK_RECORD + IMPLEMENTED)
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_a_record_the_branch_adds_and_edits_after_the_agents_accept_passes(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """C11, L4. The record isn't at the merge base, so it's the branch's own
    work, and the agent's accept already covered it."""
    on_branch(repos, TRUNK_RECORD)
    on_branch(repos, edited())
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")


def test_line_endings_and_trailing_spaces_alone_pass(
    repos: Repos, guard: Guard, specs: Path,
) -> None:
    """C12, L5."""
    on_trunk(repos)
    on_branch(repos, "\n".join(f"{line}  " for line in TRUNK_RECORD.split("\n")), newline="\r\n")
    repos.complete(repos.feature, "604-x")

    assert guard("gh pr create --fill", repos.feature) == (0, "")

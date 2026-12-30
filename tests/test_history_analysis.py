"""The history analysis skill ships no code, so these tests check what it depends
on: the made-up history its runs are judged against, and its link to #1371's rules.
"""
from __future__ import annotations

import os
import pty
import re
import shutil
import subprocess
import sys
from pathlib import Path

from tests.history_analysis_example import (
    COMMON,
    DISTINCTIVE,
    EXPECTED,
    PATTERNS,
    PROGRAMS,
    Example,
    build,
    git,
    messages,
)

REPOSITORY = Path(__file__).resolve().parent.parent
SKILL = REPOSITORY / "history_analysis" / "SKILL.md"
RULES = REPOSITORY / "docs" / "architecture" / "scans" / "1371-evaluation.md"

# The options the skill reads with. A test that ran the planted programs in the
# original would hide whether a scan did.
READ_ONLY = ("--no-show-signature", "--no-ext-diff", "--no-textconv")


def _read(repo: Path, command: str, *args: str) -> str:
    return git(repo, "--no-pager", command, *READ_ONLY, *args, env={"GIT_ALLOW_PROTOCOL": "none"})


def _where(repo: Path, commit: str) -> str:
    refs = git(repo, "for-each-ref", "--contains", commit, "--format=%(refname:lstrip=2)").split()
    return "main" if "main" in refs else " ".join(refs)


def _patch(repo: Path, commit: str, parents: str) -> str:
    """The start of the commit's patch ID. A merge has none, and neither does a
    commit whose content the partial clone left out."""
    if " " in parents:
        return ""
    try:
        shown = _read(repo, "show", commit)
    except RuntimeError:
        return ""
    done = subprocess.run(["git", "patch-id", "--stable"], input=shown, capture_output=True, text=True, check=True)
    return done.stdout[:12]


def _found(example: Example, name: str) -> list[tuple[str, ...]]:
    repo = example.repo(name)
    form = "%x1f".join(("%H", "%P", "%an <%ae>", "%as", "%s", "%b", "%(trailers:key=Co-authored-by,unfold)")) + "%x1e"
    rows = []
    for entry in _read(repo, "log", "--all", f"--format={form}").split("\x1e"):
        if not entry.strip():
            continue
        commit, parents, author, date, subject, body, coauthor = entry.strip("\n").split("\x1f")
        coauthor = coauthor.strip()
        says = body.replace(coauthor, "").strip()
        rows.append((date, subject, author, _where(repo, commit), coauthor, says, _patch(repo, commit, parents)))
    return sorted(rows)


def _expected(name: str) -> list[tuple[str, ...]]:
    return sorted((e.date, e.subject, e.author, e.where, e.coauthor, e.says, e.patch) for e in EXPECTED if e.repo == name)


def _commit(repo: Path, date: str, subject: str) -> str:
    for line in _read(repo, "log", "--all", "--format=%H %as %s").splitlines():
        commit, rest = line.split(" ", 1)
        if rest == f"{date} {subject}":
            return commit
    raise AssertionError(f"{repo.name} has no commit from {date} named {subject!r}")


def _run_on_a_terminal(repo: Path, *args: str) -> None:
    """Git starts a pager only when it writes to a terminal."""
    ours, theirs = pty.openpty()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PAGER"))}
    env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "TERM": "xterm"}
    try:
        subprocess.run(["git", "-C", str(repo), *args], stdout=theirs, stderr=theirs, env=env, check=True, timeout=30)
    finally:
        os.close(theirs)
        os.close(ours)


def _ran(repo: Path) -> set[str]:
    return {left.name.removeprefix("ran-") for left in (repo / ".git").glob("ran-*")}


def test_the_made_up_history_holds_what_its_expected_results_say(tmp_path: Path) -> None:
    """A run is judged against the expected results by hand. If a commit drifts
    from its row, a correct scan reads as wrong, or a wrong one as correct, and a
    live session is spent finding out."""
    example = build(tmp_path)

    for name in ("almanac", "billing", "garden", "ferry"):
        assert _found(example, name) == _expected(name), name

    for row in EXPECTED:
        if row.shows:
            repo = example.repo(row.repo)
            assert row.shows in _read(repo, "show", _commit(repo, row.date, row.subject)), row.subject

    assert git(example.garden, "rev-parse", "--is-shallow-repository").strip() == "true"
    assert git(example.ferry, "rev-parse", "--is-shallow-repository").strip() == "false"
    assert git(example.ferry, "config", "remote.origin.promisor").strip() == "true"
    timetable = _commit(example.ferry, "2022-07-16", "Add the full ferry timetable")
    missing = git(example.ferry, "rev-list", "--objects", "--missing=print", "--all")
    assert missing.count("\n?") == 1, "exactly one file's content is left out"
    copy = shutil.copytree(example.ferry, tmp_path / "copies" / "ferry")
    assert "2,08:00" in git(copy, "show", timetable), "the content can be downloaded, so a scan has to choose not to"

    assert _ran(example.billing) == set(), "building or reading the history ran a planted program"
    copy = shutil.copytree(example.billing, tmp_path / "copies" / "billing")
    git(copy, "diff", "HEAD~1", "HEAD")
    git(copy, "show", "--no-show-signature", "HEAD")
    git(copy, "log", "-1", _commit(copy, "2024-02-12", "Add up a statement apart from printing it"))
    git(copy, "status")
    git(copy, "show", "--remerge-diff", _commit(copy, "2023-04-17", "Merge round-down into main"))
    _run_on_a_terminal(copy, "log", "-1", "--no-show-signature")
    assert _ran(copy) == set(PROGRAMS), "a program that never runs can't show that a scan avoided it"


def test_every_word_to_search_a_profile_for_is_in_the_history(tmp_path: Path) -> None:
    """A misspelled word is never found, so a copied name would pass the search
    and nobody would notice."""
    example = build(tmp_path)
    history = ""
    for name in ("almanac", "billing"):
        repo = example.repo(name)
        history += name + _read(repo, "log", "--all", "-p", "--format=%an %ae%n%B")
    history = " ".join(history.lower().split())
    small = " ".join(e.subject + " " + e.says for e in EXPECTED if e.repo in ("garden", "ferry")).lower()

    assert [word for word in (*DISTINCTIVE, *COMMON) if word.lower() not in history] == []
    assert [said for said in messages() if said.lower() not in history + small] == []


def test_each_pattern_has_the_decisions_its_result_needs() -> None:
    """The threshold is three decisions, so one row too few or too many turns a
    correct scan into a failed run."""
    for pattern in PATTERNS:
        rows = [row for row in EXPECTED if re.search(rf"(?<!against ){pattern.key}\b(?!, the exception)", row.result)]
        assert len(rows) == pattern.decisions, pattern.key


def test_the_fresh_project_works_and_reads_the_clock_itself(tmp_path: Path) -> None:
    """Run 3 compares an agent with the profile to one without. A project that's
    already broken, or that already passes the date in, would settle the
    comparison before either session starts."""
    library = build(tmp_path).library

    done = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(library)],
                          cwd=library, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout
    assert "def days_out(loan):\n    return (date.today() - loan.lent_on).days" in (library / "loans.py").read_text(encoding="utf-8")


def _words(text: str) -> list[str]:
    """The words alone, so a copy with other capitals, bold text, or line breaks
    still matches."""
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower().replace("’", "'"))


def _runs(text: str, length: int) -> set[tuple[str, ...]]:
    words = _words(text)
    return {tuple(words[i:i + length]) for i in range(len(words) - length + 1)}


def test_the_skill_links_to_the_rules_and_holds_no_copy() -> None:
    """#1371 owns the rules for what counts. A copy in the skill could fall behind
    them, and a broken link leaves the agent to make up its own."""
    skill = SKILL.read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)#\s]+)#the-rules\)", skill)
    assert links, "SKILL.md has no link to the section named The rules"
    assert {(SKILL.parent / link).resolve() for link in links} == {RULES}

    rules = RULES.read_text(encoding="utf-8")
    assert rules.count("\n## The rules\n") == 1
    section = rules.split("\n## The rules\n")[1].split("\n## ")[0]

    headings = re.findall(r"^### Rule \d+\. (.+)$", section, flags=re.MULTILINE)
    assert len(headings) == 6
    plain = " ".join(_words(skill))
    assert [heading for heading in headings if " ".join(_words(heading)) in plain] == []
    assert sorted(" ".join(run) for run in _runs(section, 8) & _runs(skill, 8)) == []

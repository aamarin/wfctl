"""The saved copy of the rubrics wfctl ships, built from the real files.

Every other test uses small skills it writes itself. A shipped rubric that gained
a link the rule in `_rubric.py` can't follow would pass all of them, and then
stop every review after a release.
"""
from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

import pytest

import wfctl
from tests._installed_wfctl import from_git, installed_in, put_in_worktree
from tests._review_output import saved_copy
from tests.conftest import cpu_time_under
from tests.test_review import commit
from tests.test_review_minimum import asks, config, repo, start, trunk, warnings
from wfctl.evidence import _rubric

__all__ = ["repo"]

SHIPPED = Path(wfctl.__file__).parent / "agents" / "skills"
# Written apart from the pattern in `_rubric.py`, so a mistake there can't hide
# itself here.
_TO_THE_WORKTREE = re.compile(r"(?<![\w/~.-])(?:\./)*\.agents/skills/([a-z0-9-]+)(?![\w<*{-])")
_BARE = re.compile(r"\.agents/skills/(?![a-z0-9])")
_RELATIVE = re.compile(r"(?<![\w/~.-])(?:\.\./)+[\w./-]+")


@pytest.mark.parametrize("skill", ["code-review", "reviewing-security", "testing-review"])
def test_every_link_in_a_shipped_rubrics_copy_stays_in_the_copy(
    tmp_path: Path, repo: Path, skill: str,
) -> None:
    """C33. A link left pointing at `.agents/skills/` sends the reviewer to the
    branch's text."""
    made = installed_in(tmp_path)
    shutil.rmtree(made.skills)
    shutil.copytree(SHIPPED, made.skills, ignore=shutil.ignore_patterns("__pycache__"))
    made.record(from_git())
    put_in_worktree(repo, made)
    trunk(tmp_path, repo, config(asks("audit", skill, claude=1)))
    commit(repo, "a")

    output = start("audit")
    copy = saved_copy(output)

    assert warnings(output) == []
    skills = {p.name for p in copy.iterdir()}
    assert skills == {p.parent.name for p in SHIPPED.glob("*/SKILL.md")}
    for file in (p for p in copy.rglob("*") if p.is_file()):
        text = file.read_text(encoding="utf-8")
        shipped = (SHIPPED / file.relative_to(copy)).read_text(encoding="utf-8")
        assert not skills & set(_TO_THE_WORKTREE.findall(text)), file
        for unchanged in (_BARE, _TO_THE_WORKTREE):
            assert _outside(skills, unchanged, text) == _outside(skills, unchanged, shipped), file
        others = skills - {file.relative_to(copy).parts[0]}
        for link in _RELATIVE.findall(text):
            target = Path(os.path.normpath(file.parent / link.rstrip(".")))
            if target.is_relative_to(copy) and target.relative_to(copy).parts[:1]:
                if target.relative_to(copy).parts[0] in others:
                    assert target.exists(), f"{file}: {link}"


def test_the_code_rubric_sends_no_reviewer_to_the_worktrees_skills() -> None:
    """C88. "Skim `.agents/skills/`" named no skill, so the saved copy kept it as
    it was, and a reviewer who followed it read the branch's version of every
    rubric. The skills beside the copy are the trusted ones."""
    text = (SHIPPED / "code-review" / "SKILL.md").read_text(encoding="utf-8")

    assert "skim the other skills" in text
    assert not _BARE.findall(text)


def _outside(skills: set[str], pattern: re.Pattern[str], text: str) -> list[str]:
    """What `pattern` finds in `text`, without the links to a skill in the copy."""
    return [found for found in pattern.findall(text) if found not in skills]


def test_words_that_cant_be_paths_cost_almost_nothing() -> None:
    """C109. Each word of each file was read as a path, which made a review start
    0.7 seconds slower. The skills hold 1.3 MB, and nearly all of it is prose. One
    long word is there because a pattern that tries each of its letters as a start
    takes 9 seconds."""
    text = "Read the rubric and follow it. " * 100_000 + "a" * 40_000

    with cpu_time_under(1):
        assert list(_rubric._paths("a", "a/SKILL.md", text)) == []

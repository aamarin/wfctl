"""`docs/reference.md` says what a review's minimum panel and saved rubric do and
don't guarantee (#1488).

A user reads these limits only here. The release note that also gives them is
deleted when the release is cut.
"""
from __future__ import annotations

from pathlib import Path

import pytest

_REFERENCE = Path(__file__).parents[1] / "docs" / "reference.md"


def _section(heading: str) -> str:
    text = _REFERENCE.read_text(encoding="utf-8")
    assert f"\n### {heading}\n" in text
    body = text.split(f"\n### {heading}\n")[1]
    return " ".join(body.split("\n### ")[0].split("\n## ")[0].split())


def test_the_reference_says_the_saved_rubric_shows_no_reviewer_followed_it() -> None:
    """C46. A maintainer who read the hash in `run.json` as proof would stop
    reading the reports."""
    assert (
        "It doesn't show that a reviewer opened or followed them."
    ) in _section("What `main` decides about a review")


@pytest.mark.parametrize("says", [
    "runs from source files in the checkout under review",
    "was built from the checkout under review",
    "was built from a commit that isn't on the trunk",
    "was changed after it was installed",
    "install record is missing or damaged",
    "uv pip install --reinstall-package wfctl --no-cache --python",
    "-m pip install --force-reinstall --no-deps --no-cache-dir",
    "rm -r",
])
def test_the_reference_says_when_an_installed_wfctl_cant_supply_the_rubric(says: str) -> None:
    """C73. The review stops, and the user needs the reason and the command."""
    assert says in _section("When the installed wfctl can't supply the rubric")


def test_the_reference_says_a_branch_can_choose_an_older_wfctl() -> None:
    """C73. wfctl can't detect this, so the only protection is a maintainer who
    knows to look at the diff."""
    section = _section("When the installed wfctl can't supply the rubric")

    assert "A branch can choose an older wfctl" in section
    assert "isn't a changed install" in section
    assert "The PR diff shows" in section and "`run.json` holds the version" in section

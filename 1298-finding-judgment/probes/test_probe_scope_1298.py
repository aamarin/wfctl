"""C13 probes against today's `wfctl scope save`."""
from __future__ import annotations

import pytest

from tests.test_scope import DECISION, FILES, branch, Branch

__all__ = ["branch"]


def live_id(branch: Branch) -> str:
    code, out = branch.check()
    return next(w for w in out.split() if len(w) == 40 and all(c in "0123456789abcdef" for c in w))


def test_c13_missing_issue_text_saves_today(branch: Branch) -> None:
    """PROPOSED: today a decided save with no --issue-text succeeds."""
    code, out = branch.run("save", *DECISION)
    assert code == 0 and (branch.folder / FILES[0]).exists()


@pytest.mark.parametrize("value", ["", "   ", "<id>"])
def test_c13_empty_issue_text_is_already_refused_for_another_reason(value: str, branch: Branch) -> None:
    """FINDING: refused today, but as a changed issue text, so only an assertion
    on the new message fails before the change."""
    code, out = branch.run("save", *DECISION, "--issue-text", value)
    assert code == 1 and not (branch.folder / FILES[0]).exists()
    print(out)
    assert "no longer has the text you read" in out or "placeholder" in out


@pytest.mark.parametrize("option", [0, 2, 4])
def test_c13_one_option_alone_is_refused_as_incomplete_today(option: int, branch: Branch) -> None:
    """FINDING: one decision option alone is refused today as an incomplete
    decision, with or without --issue-text, so C13's success half can only use all three."""
    alone = DECISION[option:option + 2]
    code, out = branch.run("save", *alone, "--issue-text", live_id(branch))
    assert code == 1 and "missing or empty" in out


def test_c13_full_decision_with_the_id_saves(branch: Branch) -> None:
    code, out = branch.run("save", *DECISION, "--issue-text", live_id(branch))
    assert code == 0

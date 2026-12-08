"""The post-code half of the `testing-review` skill, and how a repository turns it on.

A repository adds the post-code testing review as a review group in `wfctl.json`,
and wfctl adds no code, step, or state for it (`post-code-testing-review-group`).
These tests check the wiring around that group: the snippet the docs show loads
as a whole `wfctl.json`, the group runs after `security` and `code`, and the docs
a maintainer reads point at it. Whether a reviewer following the skill finds a
gap is checked by walkthroughs on the installed skill, as `AGENTS.md` asks for a
change under `wfctl/agents/`.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from wfctl._review_config import load

_REPO_ROOT = Path(__file__).resolve().parents[1]
_SKILLS = _REPO_ROOT / "wfctl" / "agents" / "skills"


def _skill_text(relative: str) -> str:
    """A shipped skill file's text, from its path under `wfctl/agents/skills/`.
    The tests read the source tree rather than an installed copy, since an
    install from another wfctl would hide the edit under test."""
    return (_SKILLS / relative).read_text(encoding="utf-8")

# The group `docs/reference.md` tells a repository to add.
_TESTING_GROUP = {
    "groups": [
        {"group": "testing", "skill": "testing-review",
         "reviewers": [{"name": "claude", "count": 3}]},
    ],
}


def test_a_testing_group_runs_after_security_and_code_with_ids_t1_to_t3(
    tmp_path: Path,
) -> None:
    """The testing reviewer reads the tests after the security and code groups
    have committed their fixes, so a group config that ran it earlier would
    review tests the next two groups then change. It passes on commit, since
    the panel already orders custom groups this way, and it fails if that
    ordering or the `t` ids ever change under the group the docs tell a
    repository to add."""
    (tmp_path / "wfctl.json").write_text(json.dumps({"review": _TESTING_GROUP}))
    groups, problems = load(tmp_path)
    assert problems == []
    assert [g.name for g in groups] == ["security", "code", "testing"]
    testing = groups[2]
    assert testing.skill == "testing-review"
    assert [r.id for r in testing.reviewers] == ["t1", "t2", "t3"]


def test_the_one_docs_block_naming_testing_review_loads_as_a_whole_wfctl_json(
    tmp_path: Path,
) -> None:
    """A maintainer turns the review on by copying the block the docs show. If
    the docs and the config parser disagree, the copied block either fails
    `wfctl check config` or loads without the testing group, and nothing else
    reads the docs to notice. Exactly one block names the skill, so the test
    checks the block a maintainer would copy rather than whichever one comes
    first."""
    text = (_REPO_ROOT / "docs" / "reference.md").read_text(encoding="utf-8")
    blocks = [
        b for b in re.findall(r"```json\n(.*?)```", text, re.DOTALL)
        if '"testing-review"' in b
    ]
    assert len(blocks) == 1
    (tmp_path / "wfctl.json").write_text(blocks[0])
    groups, problems = load(tmp_path)
    assert problems == []
    assert "testing-review" in [g.skill for g in groups]


def test_agents_md_declaring_reviewers_names_the_testing_review() -> None:
    """An agent working on wfctl reads `AGENTS.md`'s section on declaring
    reviewers, not `docs/reference.md`. If the section doesn't name the testing
    review, that agent has no way to learn a repository can add it."""
    text = (_REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    start = text.index("\n## Declaring reviewers\n")
    end = text.find("\n## ", start + 1)
    assert "testing-review" in text[start:end]


def test_the_test_planning_references_no_longer_send_the_reviewer_to_replay_a_commit() -> None:
    """The post-code reviewer runs nothing in the shared tree, since another
    session may be working there (FR-009). Both references used to tell it to
    check out a commit's parent and run the test, so a reviewer following them
    would move the tree under the implementing agent. #880's isolated
    execution is where a replay belongs, and each reference has to say so, or
    a reader is left with no account of how a `failed before` claim gets
    checked."""
    for relative in (
        "test-planning/references/plan-contract.md",
        "test-planning/references/implementing-the-plan.md",
    ):
        text = _skill_text(relative)
        assert not re.search(r"reviewer[^.]*\bchecks? out\b", text), relative
        assert "#880" in text, relative

"""The light record and the full record, read together (#935).

A repository that declares `verify_light` runs it after each review fix, and
`implement` accepts either kind of pass at HEAD. These tests pin the order
`verification_block` checks the two records in (`data-model.md`), because the
order decides which reason a blocked agent reads first, and a light run at the
same commit as a full pass must never be what hides it.

Every record here is written directly rather than by running a list, since what
is under test is how the records are read, not how they're produced.
`tests/test_verify.py` covers the run.
"""
from __future__ import annotations

import json
import subprocess
import types
from pathlib import Path

import pytest

from wfctl import _evidence, _verify
from wfctl._pipeline import build_report

FULL = [["pytest", "-q"], ["ruff", "check"]]
LIGHT = [["ruff", "check"]]


def _declare(repo: Path, config: dict) -> str:
    """Commit `wfctl.json` and return the new HEAD sha."""
    (repo / "wfctl.json").write_text(json.dumps(config))
    subprocess.run(["git", "-C", str(repo), "add", "wfctl.json"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "declare checks"],
        check=True, capture_output=True,
    )
    sha, _ = _verify.code_identity(repo)
    return sha


def _rec(command: list[list[str]], sha: str, **over: object) -> dict:
    base = {
        "command": command, "exit": 0, "failed": [], "sha": sha, "dirty": False,
        "inconclusive": False, "at": "2026-12-02T00:00:00Z",
    }
    base.update(over)
    return base


@pytest.fixture
def light_repo(storyctl_dir: types.SimpleNamespace) -> types.SimpleNamespace:
    """A branch whose tasks are all done, with a light list in use."""
    storyctl_dir.stage_upstream_of("tasks")
    storyctl_dir.head = _declare(
        storyctl_dir.repo_root, {"verify": FULL, "verify_light": LIGHT}
    )
    return storyctl_dir


def _block(ns: types.SimpleNamespace) -> str | None:
    return _evidence.verification_block(ns.repo_root)


def test_a_full_pass_at_head_finishes_implement(light_repo: types.SimpleNamespace) -> None:
    _verify.write_record(light_repo.agent_dir, _rec(FULL, light_repo.head))
    assert _block(light_repo) is None


def test_a_light_pass_at_head_finishes_implement(light_repo: types.SimpleNamespace) -> None:
    """FR-006, and the reason the feature exists: a review fix needs only this."""
    _verify.write_light_record(light_repo.agent_dir, _rec(LIGHT, light_repo.head))
    assert _block(light_repo) is None


def test_a_failed_light_run_at_head_names_its_failed_commands(
    light_repo: types.SimpleNamespace,
) -> None:
    _verify.write_light_record(
        light_repo.agent_dir, _rec(LIGHT, light_repo.head, exit=1, failed=LIGHT),
    )
    assert _block(light_repo) == (
        f"light run failed — 1 of 1 at {light_repo.head[:7]}: ruff check"
    )


def test_an_inconclusive_light_run_at_head_asks_for_another_light_run(
    light_repo: types.SimpleNamespace,
) -> None:
    _verify.write_light_record(
        light_repo.agent_dir, _rec(LIGHT, light_repo.head, inconclusive=True),
    )
    assert _block(light_repo) == "light run inconclusive — re-run `wfctl verify --light`"


def test_a_failed_full_run_at_head_names_its_failed_commands(
    light_repo: types.SimpleNamespace,
) -> None:
    _verify.write_record(
        light_repo.agent_dir,
        _rec(FULL, light_repo.head, exit=1, failed=[["pytest", "-q"]]),
    )
    assert _block(light_repo) == (
        f"full run failed — 1 of 2 at {light_repo.head[:7]}: pytest -q"
    )


def test_an_inconclusive_full_run_at_head_asks_for_a_light_run(
    light_repo: types.SimpleNamespace,
) -> None:
    """A light run is what `implement` needs, so that's what the reason names."""
    _verify.write_record(
        light_repo.agent_dir, _rec(FULL, light_repo.head, inconclusive=True),
    )
    assert _block(light_repo) == "full run inconclusive — re-run `wfctl verify --light`"


def test_a_failed_light_run_is_named_before_a_failed_full_run(
    light_repo: types.SimpleNamespace,
) -> None:
    """The light run is the one the agent was just told to run."""
    _verify.write_record(
        light_repo.agent_dir,
        _rec(FULL, light_repo.head, exit=1, failed=[["pytest", "-q"]]),
    )
    _verify.write_light_record(
        light_repo.agent_dir, _rec(LIGHT, light_repo.head, exit=1, failed=LIGHT),
    )
    assert (_block(light_repo) or "").startswith("light run failed")


def test_a_pass_at_head_on_a_dirty_tree_is_stale(light_repo: types.SimpleNamespace) -> None:
    _verify.write_light_record(light_repo.agent_dir, _rec(LIGHT, light_repo.head))
    (light_repo.repo_root / "README.md").write_text("an edit nobody committed\n")
    assert _block(light_repo) == (
        f"stale — verified at {light_repo.head[:7]}, tree has uncommitted changes"
    )


def test_no_record_asks_for_a_light_pass_at_head(light_repo: types.SimpleNamespace) -> None:
    assert _block(light_repo) == (
        f"light pass needed at {light_repo.head[:7]} — run `wfctl verify --light`"
    )


def test_a_light_pass_at_an_older_commit_asks_for_a_new_light_pass(
    light_repo: types.SimpleNamespace,
) -> None:
    """The case after every review fix, which is what this answer is for."""
    _verify.write_light_record(light_repo.agent_dir, _rec(LIGHT, "0" * 40))
    assert (_block(light_repo) or "").startswith("light pass needed at")


def test_a_full_pass_at_head_wins_over_a_failed_light_record(
    light_repo: types.SimpleNamespace,
) -> None:
    """A leftover light record never hides a full pass (edge case in `spec.md`)."""
    _verify.write_light_record(
        light_repo.agent_dir, _rec(LIGHT, light_repo.head, exit=1, failed=LIGHT),
    )
    _verify.write_record(light_repo.agent_dir, _rec(FULL, light_repo.head))
    assert _block(light_repo) is None


def test_a_light_record_for_a_different_light_list_counts_as_absent(
    light_repo: types.SimpleNamespace,
) -> None:
    """The same rule a changed `verify` list has: a pass of a list nobody
    declares any more certifies nothing."""
    _verify.write_light_record(light_repo.agent_dir, _rec([["mypy"]], light_repo.head))
    assert (_block(light_repo) or "").startswith("light pass needed at")


def test_with_no_light_list_the_reasons_are_today_s(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    """SC-005: a repository with no `verify_light` sees no change, and a light
    record left on disk doesn't count for it."""
    storyctl_dir.stage_upstream_of("tasks")
    head = _declare(storyctl_dir.repo_root, {"verify": FULL})
    _verify.write_light_record(storyctl_dir.agent_dir, _rec(LIGHT, head))
    assert _evidence.verification_block(storyctl_dir.repo_root) == (
        "unverified — run `wfctl verify`"
    )


def test_an_empty_light_list_reads_like_no_light_list(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    storyctl_dir.stage_upstream_of("tasks")
    _declare(storyctl_dir.repo_root, {"verify": FULL, "verify_light": []})
    assert _evidence.verification_block(storyctl_dir.repo_root) == (
        "unverified — run `wfctl verify`"
    )


# --- routing a held `implement` ----------------------------------------------

def test_a_held_implement_routes_to_a_light_run_when_a_light_list_is_in_use(
    light_repo: types.SimpleNamespace,
) -> None:
    """`auto: false`, the same as the full run it replaces (research R14)."""
    report = build_report(light_repo.spec_dir, light_repo.repo_root, light_repo.agent_dir)
    assert report.next_command == "wfctl verify --light"
    assert report.auto is False


def test_a_held_implement_routes_to_a_full_run_without_a_light_list(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    storyctl_dir.stage_upstream_of("tasks")
    _declare(storyctl_dir.repo_root, {"verify": FULL})
    report = build_report(
        storyctl_dir.spec_dir, storyctl_dir.repo_root, storyctl_dir.agent_dir,
    )
    assert report.next_command == "wfctl verify"
    assert report.auto is False

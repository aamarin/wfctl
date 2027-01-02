"""One check for every refusal of `review start`.

A refusal that wrote a run or used a round would cost the user a review that
never happened, and one whose printed fix doesn't work leaves them stuck. A test
of the message alone shows neither.
"""
from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path

from typer.testing import CliRunner

from wfctl.cli import app
from wfctl.core import private_dir, resolve_agent_dir, resolve_branch, resolve_round_dir


def _used(repo: Path, group: str) -> tuple[list[str], list[str], int]:
    """The run folders in the state and private folders, and the rounds counted."""
    from wfctl import _review

    branch = resolve_branch(repo)
    state, private = (
        sorted(p.name for p in (base / "reviews" / group / "runs").glob("*"))
        for base in (resolve_agent_dir(repo, branch, create=False), private_dir(repo, branch))
    )
    return state, private, _review.rounds_tallied(resolve_round_dir(repo, branch), group)


def refuses_cleanly(
    repo: Path, group: str, message: str | Sequence[str], fix: Callable[[], object],
) -> list[str]:
    """Check that `review start <group>` refuses with `message` and costs nothing,
    then that it starts round 1 once `fix` has run. Returns the output of that
    second start.

    `message` is every line from the first `✗` on, or text that line holds, for
    the one refusal whose wording comes from a JSON error.
    """
    before = _used(repo, group)
    refused = CliRunner().invoke(app, ["review", "start", group])
    assert refused.exit_code == 1, refused.output
    lines = refused.output.splitlines()
    first = next((i for i, line in enumerate(lines) if line.startswith("✗")), None)
    assert first is not None, refused.output
    if isinstance(message, str):
        assert message in lines[first]
    else:
        assert lines[first:] == list(message)
    assert _used(repo, group) == before

    fix()
    started = CliRunner().invoke(app, ["review", "start", group])
    assert started.exit_code == 0, started.output
    assert " · round 1 of " in started.output, started.output
    return started.output.splitlines()

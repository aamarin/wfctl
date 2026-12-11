"""`wfctl doctor` names an unedited PR template an older release seeded (#1109).

`install-config` writes `.github/pull_request_template.md` once and refuses to
overwrite it, so a repository seeded before #1109 never sees the new sections.
Doctor names the file only when it is byte-identical to a template wfctl
shipped, since an edited file is the project's own. The line is informational,
so the exit code never changes.

`NO_COLOR` is set once in `conftest.py`, since these assert on console text.
"""
from __future__ import annotations

import os
import subprocess
import types
from pathlib import Path

import pytest
from typer.testing import CliRunner

from wfctl.cli import _runner, app

runner = CliRunner()

_ROOT = Path(__file__).resolve().parent.parent
_CURRENT = _ROOT / "wfctl/agents/configs/github/.github/pull_request_template.md"
_LINE = "is the PR template wfctl"


def _release_template(tag: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(_ROOT), "show", f"{tag}:wfctl/agents/configs/github/.github/pull_request_template.md"],
        capture_output=True, check=True,
    ).stdout


@pytest.fixture
def v031() -> bytes:
    try:
        return _release_template("v0.31.0")
    except subprocess.CalledProcessError:
        pytest.skip("this clone has no v0.31.0 tag")


def _write(repo_root: Path, body: bytes, rel: str = ".github/pull_request_template.md") -> Path:
    path = repo_root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
    return path


def _doctor() -> tuple[int, str]:
    result = runner.invoke(app, ["doctor"])
    return result.exit_code, result.output


def test_an_unedited_older_template_is_named_with_its_releases_and_the_repair(
    storyctl_dir: types.SimpleNamespace, v031: bytes,
) -> None:
    """C12. The line names the releases that shipped the file and the command
    that replaces it, with the program doctor's other repair lines name. Its
    label isn't `update:`, which an unattended session runs (code review run
    002, c2), since replacing the template is the project's choice."""
    without_code, _ = _doctor()
    _write(storyctl_dir.repo_root, v031)
    code, out = _doctor()
    assert ".github/pull_request_template.md is the PR template wfctl 0.28.0 - 0.31.0 shipped, unedited." in out
    assert "wfctl now ships a newer one." in out
    assert f"to replace it: {_runner(storyctl_dir.repo_root)} install-config github --force" in out
    assert "update: " not in out.split("unedited.", 1)[1].split("\n\n", 1)[0]
    assert code == without_code


def test_an_edited_template_gets_no_line_and_stays_as_it_was(
    storyctl_dir: types.SimpleNamespace, v031: bytes,
) -> None:
    """C13. An edited template is the project's own; doctor says nothing and
    writes nothing."""
    path = _write(storyctl_dir.repo_root, v031 + b"\nOur own note.\n")
    before = path.read_bytes()
    _, out = _doctor()
    assert _LINE not in out
    assert path.read_bytes() == before


@pytest.mark.parametrize("case", ["current", "missing"])
def test_the_current_template_or_none_gets_no_line(
    storyctl_dir: types.SimpleNamespace, case: str,
) -> None:
    """C13. Nothing newer exists for the current template, and no file means
    nothing was seeded."""
    if case == "current":
        _write(storyctl_dir.repo_root, _CURRENT.read_bytes())
    _, out = _doctor()
    assert _LINE not in out


def test_an_unreadable_template_gets_no_line_and_doctor_finishes(
    storyctl_dir: types.SimpleNamespace, v031: bytes,
) -> None:
    """C24. A file doctor can't read is no reason to stop the other checks."""
    if os.geteuid() == 0:
        pytest.skip("root reads a mode-000 file")
    path = _write(storyctl_dir.repo_root, v031)
    path.chmod(0)
    try:
        code, out = _doctor()
    finally:
        path.chmod(0o644)
    assert _LINE not in out
    assert code in (0, 1)


@pytest.mark.parametrize(
    "case", ["not utf-8", "directory layout", "crlf", "docs path"],
)
def test_other_shapes_of_template_get_no_line(
    storyctl_dir: types.SimpleNamespace, v031: bytes, case: str,
) -> None:
    """C24, C26. Only a byte-identical copy at the path wfctl seeds is stock; a
    CRLF copy or one somewhere else is a file the project made."""
    root = storyctl_dir.repo_root
    if case == "not utf-8":
        _write(root, b"\xff\xfe" + v031)
    elif case == "directory layout":
        _write(root, v031, ".github/PULL_REQUEST_TEMPLATE/feature.md")
    elif case == "crlf":
        _write(root, v031.replace(b"\n", b"\r\n"))
    else:
        _write(root, v031, "docs/pull_request_template.md")
    code, out = _doctor()
    assert _LINE not in out
    assert code in (0, 1)


@pytest.mark.parametrize("linked", ["file", "folder"])
def test_a_template_reached_through_a_symlink_gets_no_line(
    storyctl_dir: types.SimpleNamespace, v031: bytes, tmp_path: Path, linked: str,
) -> None:
    """CodeRabbit on PR #1146: the note's `install-config --force` writes
    through a symlink, so following it would change a file other checkouts
    share."""
    shared = _write(tmp_path, v031, "shared/pull_request_template.md")
    github = storyctl_dir.repo_root / ".github"
    if linked == "folder":
        github.symlink_to(shared.parent, target_is_directory=True)
    else:
        github.mkdir(exist_ok=True)
        (github / "pull_request_template.md").symlink_to(shared)
    _, out = _doctor()
    assert _LINE not in out


def test_a_named_pipe_at_the_template_path_is_not_opened(
    storyctl_dir: types.SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """CodeRabbit on PR #1146: reading a pipe nothing writes to never returns,
    so doctor hung. The read is made to fail here so the test can't hang."""
    github = storyctl_dir.repo_root / ".github"
    github.mkdir(exist_ok=True)
    os.mkfifo(github / "pull_request_template.md")
    read: list[Path] = []
    real = Path.read_bytes

    def spy(path: Path) -> bytes:
        if path.name == "pull_request_template.md" and path.is_fifo():
            read.append(path)
            return b""
        return real(path)

    monkeypatch.setattr(Path, "read_bytes", spy)
    _doctor()
    assert not read

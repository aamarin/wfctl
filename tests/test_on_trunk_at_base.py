"""Tests for `core.on_trunk_at_base`, the trunk check behind `wfctl arch agent-accept`.

The agent may accept only a record its own branch adds, so this check decides
which records stay the user's. Every way git can fail to answer has to come back
as None rather than False, since False lets the agent accept the record.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from wfctl.core import on_trunk_at_base

from tests.conftest import git_repo


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def _repo(tmp_path: Path) -> Path:
    """`main` holds `on-trunk.md`, and `feature` adds `on-branch.md`."""
    repo = git_repo(tmp_path / "repo")
    arch = repo / "docs" / "architecture"
    arch.mkdir(parents=True)
    (arch / "on-trunk.md").write_text("x\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "trunk record")
    _git(repo, "switch", "-c", "feature")
    (arch / "on-branch.md").write_text("y\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "branch record")
    return repo


def test_a_record_the_trunk_had_at_the_branch_point_is_on_trunk(tmp_path: Path) -> None:
    repo = _repo(tmp_path)

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "main") is True


def test_a_record_the_branch_committed_is_not_on_trunk(tmp_path: Path) -> None:
    repo = _repo(tmp_path)

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-branch.md", "main") is False


def test_an_uncommitted_new_record_is_not_on_trunk(tmp_path: Path) -> None:
    """The agent accepts a record as soon as it's complete, which can be before
    the commit that adds it."""
    repo = _repo(tmp_path)
    path = repo / "docs/architecture/draft.md"
    path.write_text("z\n")

    assert on_trunk_at_base(repo, path, "main") is False


def test_a_trunk_ref_git_cant_resolve_is_cant_tell(tmp_path: Path) -> None:
    """`git ls-tree` on a missing path exits 0 with no output, so a failure has
    to be read from `merge-base`'s exit code, never from an empty listing."""
    repo = _repo(tmp_path)

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "no-such") is None


def test_a_trunk_with_no_common_history_is_cant_tell(tmp_path: Path) -> None:
    """An orphan branch shares no merge base, as `specs-trunk` doesn't with
    `main`, and reading that as "nothing on the trunk" would make every record
    new."""
    repo = _repo(tmp_path)
    _git(repo, "switch", "--orphan", "orphan")
    (repo / "o.txt").write_text("o\n")
    _git(repo, "add", "o.txt")
    _git(repo, "commit", "-m", "orphan")
    _git(repo, "switch", "feature")

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "orphan") is None


def test_a_trunk_record_with_a_name_git_quotes_is_on_trunk(tmp_path: Path) -> None:
    """Security run 001, s1. Without `-z`, `ls-tree` quotes a non-ASCII path,
    the listing never equals the plain path, and a trunk record read as new."""
    repo = _repo(tmp_path)
    _git(repo, "switch", "main")
    path = repo / "docs/architecture/décision.md"
    path.write_text("x\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "quoted name")
    _git(repo, "switch", "-c", "quoted-branch")

    assert on_trunk_at_base(repo, path, "main") is True


@pytest.mark.parametrize("kind", ["branch", "tag"])
def test_a_local_ref_shadowing_the_remote_trunk_is_not_read(tmp_path: Path, kind: str) -> None:
    """Security run 001, s2. Git resolves a short name to a tag or local
    branch before a remote-tracking ref, so a local `origin/main` pointing at
    an old commit would move the merge base back and make a trunk record new."""
    upstream = _repo(tmp_path)
    _git(upstream, "switch", "main")
    clone = tmp_path / "clone"
    subprocess.run(["git", "clone", "-q", str(upstream), str(clone)], check=True, capture_output=True)
    _git(clone, "switch", "-q", "-c", "work")
    first = subprocess.run(
        ["git", "-C", str(clone), "rev-list", "--max-parents=0", "HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    _git(clone, kind, "origin/main", first)

    assert on_trunk_at_base(clone, clone / "docs/architecture/on-trunk.md", "origin/main") is True


def test_a_record_outside_the_repository_is_cant_tell(tmp_path: Path) -> None:
    """An arch root outside the project is a supported setting, and git can't
    say whether the trunk has a file it doesn't track."""
    repo = _repo(tmp_path)
    outside = tmp_path / "elsewhere" / "r.md"
    outside.parent.mkdir()
    outside.write_text("x\n")

    assert on_trunk_at_base(repo, outside, "main") is None


def test_a_replace_ref_doesnt_hide_a_trunk_record(tmp_path: Path) -> None:
    """Code run 004, c2. `git replace` swapping the trunk's commit for an
    older one made a trunk record read as new. The review code turns replace
    refs and grafts off for the same reason, and the trunk check does too."""
    repo = _repo(tmp_path)
    records_commit = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "main"], check=True, capture_output=True, text=True,
    ).stdout.strip()
    init_commit = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "main~1"], check=True, capture_output=True, text=True,
    ).stdout.strip()
    _git(repo, "replace", records_commit, init_commit)

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "main") is True


def test_a_graft_doesnt_hide_a_trunk_record(tmp_path: Path) -> None:
    """Security run 006, all four reviewers. A `.git/info/grafts` line giving
    the trunk's commit an older parent and tree history isn't reachable by
    `--no-replace-objects`, so the trunk check points `GIT_GRAFT_FILE` at a
    file that can't exist. Without that, the graft below would make the
    merge base the first commit and the trunk record read as new."""
    repo = _repo(tmp_path)
    feature = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], check=True, capture_output=True, text=True,
    ).stdout.strip()
    root = subprocess.run(
        ["git", "-C", str(repo), "rev-list", "--max-parents=0", "HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    grafts = repo / ".git" / "info" / "grafts"
    grafts.parent.mkdir(parents=True, exist_ok=True)
    grafts.write_text(f"{feature} {root}\n")

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "main") is True


def test_an_inherited_git_dir_doesnt_redirect_the_trunk_check(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """PR #907, CodeRabbit. Git honors `GIT_DIR` over the working directory,
    so an inherited one pointing at another repository made the trunk check
    read that repository's trunk, where the record is missing."""
    repo = _repo(tmp_path)
    other = git_repo(tmp_path / "other")
    monkeypatch.setenv("GIT_DIR", str(other / ".git"))

    assert on_trunk_at_base(repo, repo / "docs/architecture/on-trunk.md", "main") is True




def test_a_non_ascii_trunk_record_is_on_trunk_under_a_latin1_locale(tmp_path: Path) -> None:
    """PR #907, CodeRabbit. The trunk listing was decoded with the locale's
    encoding, so under Latin-1 a UTF-8 name such as `décision.md` decoded to
    different text, and a record the trunk had read as new."""
    import os
    import sys

    repo = git_repo(tmp_path / "repo")
    arch = repo / "docs" / "architecture"
    arch.mkdir(parents=True)
    (arch / "décision.md").write_text("x\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "trunk record")
    _git(repo, "switch", "-c", "feature")
    env = {**os.environ, "LC_ALL": "en_US.ISO8859-1", "PYTHONUTF8": "0", "PYTHONIOENCODING": "utf-8"}
    # The path comes from the directory, as `load_records` gets it, so the
    # child decodes the name with its own filesystem encoding.
    code = (
        "import locale, sys; from pathlib import Path; from wfctl.core import on_trunk_at_base; "
        "r = Path(sys.argv[1]); p = next((r / 'docs/architecture').glob('*.md')); "
        "print(locale.getpreferredencoding(False)); print(on_trunk_at_base(r, p, 'main'))"
    )

    out = subprocess.run(
        [sys.executable, "-c", code, str(repo)], env=env, capture_output=True, text=True,
        encoding="utf-8",
    )
    encoding, _, answer = out.stdout.strip().partition("\n")

    # A host without the locale runs the child in UTF-8, which proves
    # nothing, so the case is skipped there. The test below sets the
    # filesystem encoding by hand and runs everywhere.
    if encoding.replace("-", "").upper() not in ("ISO88591", "LATIN1"):
        pytest.skip(f"the Latin-1 locale isn't available here (got {encoding or out.stderr})")
    assert answer == "True", out.stderr


def test_a_non_ascii_trunk_record_is_on_trunk_under_a_latin1_filesystem_encoding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Code run 008, c1. On Linux under a Latin-1 locale, Python decodes a
    file name with Latin-1, so a record read from disk carries different text
    from git's UTF-8 listing. macOS always decodes names as UTF-8, so the
    filesystem encoding is set here by hand."""
    import os

    repo = git_repo(tmp_path / "repo")
    arch = repo / "docs" / "architecture"
    arch.mkdir(parents=True)
    (arch / "décision.md").write_text("x\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "trunk record")
    _git(repo, "switch", "-c", "feature")
    on_disk = "décision.md".encode("utf-8").decode("latin-1")
    monkeypatch.setattr(os, "fsencode", lambda s: s.encode("latin-1") if isinstance(s, str) else s)
    monkeypatch.setattr(os, "fsdecode", lambda b: b.decode("latin-1") if isinstance(b, bytes) else b)

    assert on_trunk_at_base(repo, arch / on_disk, "main") is True


def test_a_record_the_trunk_had_under_another_folder_is_on_trunk(tmp_path: Path) -> None:
    """Security run 010, s2 and s4. A record whose folder moved on the branch
    is still the trunk's record."""
    repo = _repo(tmp_path)
    _git(repo, "mv", "docs/architecture", "docs/records")
    _git(repo, "commit", "-m", "move")

    assert on_trunk_at_base(repo, repo / "docs/records/on-trunk.md", "main") is True
    assert on_trunk_at_base(repo, repo / "docs/records/on-branch.md", "main") is False

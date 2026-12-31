"""A stand-in for the wfctl that pip or uv installed, for tests of `review start`.

`review start` reads its rubric from the installed package, and it checks the
metadata the installer saved beside it. The tests themselves run from one
editable install, whose metadata names this repository. A test that relied on it
would read the real skills, and couldn't break the install without breaking its
own.
"""
from __future__ import annotations

import base64
import hashlib
import json
import shutil
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import pytest

RELEASE_COMMIT = "4ca1604f3172d5f1ecd0221a2ca6d8d6fb231e22"
RELEASE_URL = "https://github.com/aamarin/wfctl.git"


def from_git(url: str = RELEASE_URL, commit: str = RELEASE_COMMIT) -> dict[str, object]:
    return {"url": url, "vcs_info": {"vcs": "git", "commit_id": commit}}


def from_folder(path: Path, *, editable: bool = False) -> dict[str, object]:
    return {"url": path.as_uri(), "dir_info": {"editable": True} if editable else {}}


def from_file(path: Path) -> dict[str, object]:
    return {"url": path.as_uri(), "archive_info": {}}


def rubric(name: str, text: str = "") -> str:
    return f"---\nname: {name}\n---\n\n# {name}\n\n{text or 'As the installed wfctl ships it.'}\n"


def hash_of(data: bytes) -> str:
    return "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")


@dataclass(frozen=True)
class Install:
    """One installed wfctl: `site/wfctl`, and its metadata folder beside it."""

    site: Path
    version: str = "0.38.0"

    @property
    def package(self) -> Path:
        return self.site / "wfctl"

    @property
    def skills(self) -> Path:
        return self.package / "agents" / "skills"

    @property
    def metadata(self) -> Path:
        return self.site / f"wfctl-{self.version}.dist-info"

    def skill(self, name: str, files: Mapping[str, str] | str) -> None:
        """Write a skill's files. They count as installed once `record` has run."""
        given = {"SKILL.md": files} if isinstance(files, str) else files
        for path, text in given.items():
            target = self.skills / name / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)

    def record(
        self, source: Mapping[str, object] | None = None, *, installer: str = "uv",
        compiled: bool = False,
    ) -> None:
        """Write the metadata pip and uv save, for the files there now.

        `source` is `direct_url.json`. None leaves the file out, as an install
        from a package index does. `compiled` adds a `.pyc` entry with no hash,
        as pip does.
        """
        self.metadata.mkdir(parents=True, exist_ok=True)
        (self.metadata / "METADATA").write_text(
            f"Metadata-Version: 2.4\nName: wfctl\nVersion: {self.version}\n"
        )
        (self.metadata / "INSTALLER").write_text(installer)
        direct = self.metadata / "direct_url.json"
        direct.unlink(missing_ok=True)
        if source is not None:
            direct.write_text(json.dumps(source))
        if compiled:
            cache = self.skills / "code-review" / "scripts" / "__pycache__" / "x.cpython-313.pyc"
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_bytes(b"\x00")
        rows = []
        for path in sorted(p for p in self.site.rglob("*") if p.is_file() and p.name != "RECORD"):
            data = path.read_bytes()
            entry = path.relative_to(self.site).as_posix()
            hashed = "" if "__pycache__" in entry else hash_of(data)
            rows.append(f"{entry},{hashed},{len(data) if hashed else ''}\n")
        (self.metadata / "RECORD").write_text("".join(rows) + f"{self.metadata.name}/RECORD,,\n")


def install(
    monkeypatch: pytest.MonkeyPatch, site: Path, *, bundle: Path | None = None,
) -> Install:
    """Make a release of wfctl under `site` the one that's running, with the two
    rubrics the built-in groups use. `bundle` is copied in first."""
    made = Install(site)
    if bundle is not None:
        shutil.copytree(bundle, made.package)
    for name in ("code-review", "reviewing-security"):
        made.skill(name, rubric(name))
    made.record(from_git())
    monkeypatch.setattr("wfctl.install.BUNDLE_ROOT", made.package)
    return made


def installed_in(tmp_path: Path) -> Install:
    """The install `review_repo` made."""
    return Install(tmp_path / "python" / "site-packages")


def put_in_worktree(repo: Path, made: Install) -> None:
    """Copy the package's skills to `.agents/skills`, as `install-skills` does."""
    target = repo / ".agents" / "skills"
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(made.skills, target)

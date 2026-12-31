"""Where the running wfctl was installed from, read once and asked three ways.

The answer is PEP 610's `direct_url.json`, which pip and uv write for every
install that did not come from an index. That it is already on disk is what
keeps every caller free: no build-time stamping, no packaging change, no
network.

`parse` is the only place the file's shapes are enumerated
(`docs/architecture/design/install-origin-parsed-once.md`). The callers ask
different questions of the result and disagree about what a checkout means:
`doctor` asks whether the build can drift from a branch, where a checkout has
no branch to compare; `install-skills` asks which files it just wrote, where a
checkout is the answer that matters most. So the parse is shared and the
interpretation is not.
"""
from __future__ import annotations

import base64
import binascii
import csv
import enum
import hashlib
import importlib.util
import json
import shlex
import sys
from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import url2pathname


class Kind(enum.Enum):
    """Named for the key that decides it, so a reader can match a kind to a file.

    VCS           `vcs_info` — a repository at a commit
    DIRECTORY     `dir_info` — a working copy, editable or copied from one
    ARCHIVE       `archive_info` — a wheel or sdist named by path or URL
    INDEX         no file at all — resolved from a package index
    UNREADABLE    a file this process cannot use, or no distribution to ask
    """

    VCS = "vcs"
    DIRECTORY = "directory"
    ARCHIVE = "archive"
    INDEX = "index"
    UNREADABLE = "unreadable"


@dataclass(frozen=True)
class Origin:
    kind: Kind
    url: str = ""
    commit: str = ""
    pinned: bool = False
    """The user asked for a fixed revision, so drift against a branch is not news."""
    vcs: str = ""
    """`vcs_info.vcs`, such as `git`. PEP 610 keeps it out of `url`."""
    editable: bool = False
    """A directory installed in place, so the running code is that checkout's."""

    @property
    def requirement(self) -> str:
        """`url` as uv and pip accept it on a command line.

        PEP 610 records a repository's url bare, `https://…`, and names the VCS
        in a separate key, while a requirement needs the two joined as
        `git+https://…` (#870). `url` stays bare because `git ls-remote` reads
        it, and git rejects the prefixed form.
        """
        return f"{self.vcs}+{self.url}" if self.vcs else self.url


def parse(raw: str | None) -> Origin:
    """The file's text as an `Origin`. Pure, and never raises.

    None is a missing file and "" an empty one. They are different kinds: an
    index install writes nothing, and an empty file is something another tool
    left behind. A health check must not raise on either.

    `vcs_info` is tested first because it is what makes an install comparable
    to a branch, and `git+file://` is a real git install of a local clone even
    though its URL looks like a directory's.
    """
    if raw is None:
        return Origin(Kind.INDEX)
    try:
        payload = json.loads(raw)
    except ValueError:
        return Origin(Kind.UNREADABLE)
    if not isinstance(payload, dict):
        return Origin(Kind.UNREADABLE)
    url = payload.get("url")
    if not isinstance(url, str) or not url:
        return Origin(Kind.UNREADABLE)
    vcs = payload.get("vcs_info")
    if isinstance(vcs, dict):
        commit = vcs.get("commit_id")
        if not isinstance(commit, str) or not commit:
            return Origin(Kind.UNREADABLE)
        # A missing `vcs` keeps the origin rather than voiding it: an
        # unreadable origin sends doctor's remedy to upstream, which for a fork
        # is a swap of lineage, and a bare url only costs uv's refusal.
        name = vcs.get("vcs")
        return Origin(
            Kind.VCS,
            url,
            commit,
            pinned="requested_revision" in vcs,
            vcs=name if isinstance(name, str) else "",
        )
    if isinstance(payload.get("dir_info"), dict):
        return Origin(Kind.DIRECTORY, url,
                      editable=payload["dir_info"].get("editable") is True)
    if isinstance(payload.get("archive_info"), dict):
        return Origin(Kind.ARCHIVE, url)
    return Origin(Kind.UNREADABLE)


def read() -> Origin:
    """The running wfctl's `Origin`.

    `distribution` is looked up at call time rather than imported at module
    load, so a test that stubs `importlib.metadata.distribution` reaches it.

    ValueError covers a file that is not UTF-8. A file this user cannot read
    is the one case that reads as an index install, because `read_text`
    swallows PermissionError and returns what it returns for a missing file.
    """
    from importlib.metadata import PackageNotFoundError, distribution

    try:
        raw = distribution("wfctl").read_text("direct_url.json")
    except (PackageNotFoundError, OSError, ValueError):
        return Origin(Kind.UNREADABLE)
    return parse(raw)


def _tail(url: str, segments: int) -> str:
    """The last `segments` path segments of a URL: `aamarin/wfctl`, `wt/69-x`.

    Two for an origin rather than one, because the leaf alone repeats; every
    fork ends in `wfctl`, and every worktree of one clone sits in the same
    parent. Two rather than the whole path, because this ends a success line
    read at a glance, and an absolute path pushes the version off a narrow
    terminal.
    """
    path = unquote(urlsplit(url).path).rstrip("/")
    path = path.removesuffix(".git")
    parts = [p for p in path.split("/") if p]
    return "/".join(parts[-segments:]) if parts else url


def describe(origin: Origin) -> str:
    """The clause `install-skills` appends to its success line.

    Every kind has one. A line that says nothing for some installs is the
    failure this exists to end, since a reader cannot tell "a release" from "a
    shape nobody named".
    """
    if origin.kind is Kind.VCS:
        return f"{_tail(origin.url, 2)} @ {origin.commit[:7]}"
    if origin.kind is Kind.DIRECTORY:
        return f"working copy {_tail(origin.url, 2)}"
    if origin.kind is Kind.ARCHIVE:
        return f"archive {_tail(origin.url, 1)}"
    if origin.kind is Kind.INDEX:
        return "package index"
    return "origin unreadable"


def checkout(origin: Origin) -> Path | None:
    """The working copy's directory, or None for every other kind.

    Also None for a `dir_info` URL that is not `file:`, which PEP 610 does not
    allow and which no path could be read from anyway.
    """
    return _local_path(origin.url) if origin.kind is Kind.DIRECTORY else None


def _local_path(url: str) -> Path | None:
    parts = urlsplit(url)
    return Path(url2pathname(parts.path)) if parts.scheme == "file" else None


@dataclass(frozen=True)
class Installed:
    """What the running wfctl's install metadata holds, for `review start` to
    decide whether the package can supply a rubric (`review-panel-from-trunk`).

    Only facts. The decision also needs the checkout under review and the trunk,
    so `evidence` makes it.
    """

    root: Path
    """The folder that holds the `wfctl` package."""
    metadata: Path | None = None
    """The `.dist-info` folder, or None when there's none for this package."""
    origin: Origin = Origin(Kind.UNREADABLE)
    readable: bool = False
    """Whether the metadata can be relied on: it's there, it parses, and the
    source it names is the one the installer wrote."""
    hashes: Mapping[str, str] = field(default_factory=dict)
    """Each installed file's SHA-256, by its path from `root`. Empty for a file
    `RECORD` lists with none."""
    installer: str = ""

    @property
    def editable(self) -> bool:
        return self.origin.editable

    @property
    def commit(self) -> str:
        return self.origin.commit

    @property
    def source(self) -> Path | None:
        """The folder or file on this machine wfctl was installed from. For a
        repository, its folder."""
        return _local_path(self.origin.url)


def installed(package: Path) -> Installed:
    """What's recorded about the wfctl that runs from `package`. Never raises
    for a missing or damaged file.

    `importlib.metadata` isn't asked, since it returns the first wfctl on
    Python's path, and that can be a different install from the one running.
    """
    root = package.parent
    metadata = _metadata_of(package)
    if metadata is None:
        return Installed(root)
    raw = _bytes(metadata / "direct_url.json")
    origin = _parsed(raw)
    hashes = _hashes(metadata / "RECORD")
    saved = hashlib.sha256(raw).hexdigest() if raw is not None else None
    # An index install writes no `direct_url.json`, so only `RECORD` shows that
    # one was deleted. `RECORD` lists this file for an editable install too, and
    # none of the package's.
    intact = hashes.get(f"{metadata.name}/direct_url.json") == saved and (
        origin.editable or any(name.startswith(f"{package.name}/") for name in hashes)
    )
    installer = _bytes(metadata / "INSTALLER") or b""
    return Installed(
        root, metadata, origin, origin.kind is not Kind.UNREADABLE and intact, hashes,
        installer.decode(errors="replace").strip(),
    )


def _bytes(path: Path) -> bytes | None:
    try:
        return path.read_bytes()
    except OSError:
        return None


def _parsed(raw: bytes | None) -> Origin:
    try:
        return parse(None if raw is None else raw.decode())
    except ValueError:
        return Origin(Kind.UNREADABLE)


def _metadata_of(package: Path) -> Path | None:
    """The metadata folder of the wfctl at `package`.

    It's beside the package, or it's an editable install's and the folder it
    names holds the package. Any other wfctl's metadata says nothing about the
    files this one runs.
    """
    beside = next(_metadata_in(package.parent), None)
    if beside is not None:
        return beside
    running = package.resolve()
    for entry in sys.path:
        for found in _metadata_in(Path(entry)):
            origin = _parsed(_bytes(found / "direct_url.json"))
            source = checkout(origin)
            if origin.editable and source is not None and running.is_relative_to(source.resolve()):
                return found
    return None


def _metadata_in(folder: Path) -> Iterator[Path]:
    return iter(sorted(p for p in folder.glob("wfctl-*.dist-info") if p.is_dir()))


def _hashes(record: Path) -> dict[str, str]:
    """`RECORD` as each file's SHA-256 in hex, or empty for a file with none.
    No entries when the file is missing or isn't one."""
    raw = _bytes(record)
    try:
        rows = list(csv.reader((raw or b"").decode().splitlines()))
    except (ValueError, csv.Error):
        return {}
    return {row[0]: _hex(row[1]) for row in rows if len(row) >= 2}


def _hex(saved: str) -> str:
    kind, _, digest = saved.partition("=")
    if kind != "sha256":
        return ""
    try:
        return base64.urlsafe_b64decode(digest + "=" * (-len(digest) % 4)).hex()
    except (ValueError, binascii.Error):
        return ""


def _has_pip() -> bool:
    return importlib.util.find_spec("pip") is not None


def reinstall_command(installer: str, requirement: str) -> str:
    """The command that replaces the running wfctl with `requirement`.

    `--no-cache`, because uv can share one file on disk between its cache and an
    install, so an edit changes both, and a plain reinstall puts the edited file
    back. An environment uv made has no pip, so pip's command is given only
    where pip is there to run it.
    """
    python, address = shlex.quote(sys.executable), shlex.quote(requirement)
    if installer != "uv" and _has_pip():
        return f"{python} -m pip install --force-reinstall --no-deps --no-cache-dir {address}"
    return f"uv pip install --reinstall-package wfctl --no-cache --python {python} {address}"


def runner(origin: Origin, here: Path) -> str:
    """The words that start this same wfctl from `here`, for a remedy to print.

    A bare `wfctl` is whatever is on PATH, which beside a working copy is
    usually the release. A remedy printed by a working copy that says `wfctl`
    installs the release's bundle over the checkout under test, and reports
    success doing it. So a working copy is run through uv, as this
    repository's own `post_create` does.

    `--project` names the checkout unless `here` is that checkout. `uv run`
    finds its project by walking up from the working directory, and it leaves
    that directory alone, so the install still lands in `here`. Equality and
    not containment: a worktree nested under the main checkout finds its own
    `pyproject.toml` first.

    The program only. Which bundle it installs is `--from`'s question, and a
    caller that has one still adds it.
    """
    path = checkout(origin)
    if path is None:
        return "wfctl"
    if path.resolve() == here.resolve():
        return "uv run wfctl"
    return f"uv run --project {shlex.quote(str(path))} wfctl"

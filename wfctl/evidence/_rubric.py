"""The instructions a review's reviewers get, from a source the branch under
review can't edit (`review-panel-from-trunk`, `1488-run-saves-trusted-skills`).

A rubric is a skill, and it links to other skills. The trusted copy holds every
skill the trunk tracks, and every other one the installed wfctl can supply, with
the links rewritten so that none leads back to the worktree.

`install` reads the package's metadata and this module decides what it's worth,
because the decision also needs the checkout and the trunk. `cli.py` passes the
facts in, since `evidence` may not import `install`.
"""
from __future__ import annotations

import hashlib
import posixpath
import re
import subprocess
from collections.abc import Callable, Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import NamedTuple, Protocol
from urllib.parse import unquote

from wfctl import core
from wfctl._review import ReviewError

SKILLS = ".agents/skills"
# Where the trunk can track a skill, the first one found winning. wfctl's own
# repository keeps the skills it ships in the second.
_TRUNK_FOLDERS = (SKILLS, "wfctl/agents/skills")
_MAIN_FILE = "SKILL.md"


class InstalledPackage(Protocol):
    """What `install.installed` returns, as far as this module reads it."""

    @property
    def root(self) -> Path: ...
    @property
    def readable(self) -> bool: ...
    @property
    def editable(self) -> bool: ...
    @property
    def commit(self) -> str: ...
    @property
    def source(self) -> Path | None: ...
    @property
    def hashes(self) -> Mapping[str, str]: ...


class NoTrustedCopy(ReviewError):
    """The rubric, or a skill its links lead to, has no text wfctl can trust.
    `remedy` is the step that fixes it."""

    def __init__(self, message: str, remedy: str = "") -> None:
        self.remedy = remedy
        super().__init__(message)


class UnusablePackage(NoTrustedCopy):
    """Only the installed wfctl has the skill, and it can't supply it.

    `reason` is what the repair depends on: `record` for damaged metadata,
    `checkout` for a wfctl that came from the branch, and `changed` for an
    edited file.
    """

    def __init__(self, message: str, reason: str) -> None:
        self.reason = reason
        super().__init__(message)


@dataclass(frozen=True)
class Rubric:
    """The instructions for one run. `files` is the trusted copy, and empty for a
    rubric that has none: a plugin's, or one from a group only the branch lists."""

    skill: str
    source: str
    files: Mapping[str, bytes]
    differs: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()

    @property
    def _path(self) -> str:
        return f"{self.skill}/{_MAIN_FILE}"

    def given(self, folder: Path) -> str:
        """What each reviewer is told to read, with the copy saved in `folder`."""
        if self.source == "plugin":
            return self.skill
        return f"{SKILLS}/{self._path}" if self.source == "branch" else str(folder / self._path)

    def save(self, folder: Path) -> None:
        for name, data in self.files.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    def record(self) -> dict[str, object]:
        """What `run.json` holds. The path starts at the run's report folder,
        since that folder's own path can differ on another machine."""
        if self.source == "plugin":
            return {"source": "plugin", "unverified": True}
        if self.source == "branch":
            return {"source": "branch"}
        digest = hashlib.sha256()
        for name in sorted(self.files):
            data = self.files[name]
            digest.update(_bytes(f"{name}\0{len(data)}\0") + data)
        return {
            "source": self.source,
            "path": f"rubric/{self._path}",
            "hash": digest.hexdigest(),
            "differs": list(self.differs),
        }


def resolve_rubric(
    repo_root: Path,
    group: str,
    skill: str,
    *,
    on_trunk: bool,
    trunk: str,
    ref: str,
    package: InstalledPackage,
) -> Rubric:
    """The rubric `group`'s reviewers follow. Raises `NoTrustedCopy` when the
    trunk lists the group and its rubric, or a skill it leads to, has none.

    `trunk` is the full ref on `origin`, and `ref` is how a message names it.
    Writes nothing, so a refusal costs no round.
    """
    if ":" in skill:
        return Rubric(skill, "plugin", {}, warnings=(
            f"{group}: wfctl can't check the text of {skill}, since it comes from a plugin. "
            "The run records it as unverified",
        ))
    if not on_trunk:
        return Rubric(skill, "branch", {})
    sources = _Sources(repo_root.resolve(), trunk, ref, package)
    try:
        linked = sources.follow(skill)
    except UnusablePackage as e:
        raise UnusablePackage(f"{group}: {e}", e.reason) from None
    except NoTrustedCopy as e:
        raise NoTrustedCopy(f"{group}: {e}", e.remedy) from None
    differs, warnings = [], []
    for name in (skill, *linked):
        if said := _difference(sources.here / name, sources.copy[name]):
            differs.append(name)
            warnings.append(
                f"{group}: this worktree{said.format(_shown(name))}, so reviewers are given the "
                "trusted copy"
            )
    return Rubric(
        skill, "trunk" if skill in sources.tracked else "package",
        {
            (where := _where(name, path)): _rewritten(where, data)
            for name, files in sources.copy.items() for path, data in files.items()
        },
        tuple(differs), tuple(warnings),
    )


def _difference(worktree: Path, trusted: Mapping[str, bytes]) -> str | None:
    """How the worktree's copy of a skill differs, to follow `this worktree`. A
    file only the worktree has isn't a difference, since `install-skills` leaves
    one behind when a release drops it."""
    if not worktree.exists():
        return " has no {}"
    for path, data in trusted.items():
        try:
            if (worktree / path).read_bytes() == data:
                continue
        except OSError:
            pass
        return "'s {} differs from the trusted copy"
    return None


# --- where a skill's text comes from ---------------------------------------------------


@dataclass
class _Tracked:
    """A skill as the trunk tracks it: its regular files, by path. A file that
    sits beside the skills, in no folder, is one too, and its path is empty."""

    root: str
    files: dict[str, bytes]
    is_link: bool = False
    left_out: dict[str, str] = field(default_factory=dict)
    """What the copy has no text for, by path, and what it is."""


# The order the causes are reported in when a rubric's links have more than one.
_TRACKED_BADLY, _PACKAGE_UNUSABLE, _NOBODY_HAS, _FILE_MISSING = range(4)


class _Refused(NamedTuple):
    """Why a skill has no trusted copy, after `<skill> has no trusted copy: `.
    `reason` is `UnusablePackage`'s."""

    rank: int
    why: str
    remedy: str = ""
    reason: str = ""


class _Sources:
    """The trunk's skills and the installed package's, and the copy built from
    them. Each skill comes whole from one of the two."""

    def __init__(
        self, checkout: Path, trunk: str, ref: str, package: InstalledPackage,
    ) -> None:
        self.checkout = checkout
        self.here = checkout / SKILLS
        self.trunk = trunk
        self.ref = ref
        self.package = package
        self.not_folders = _not_folders(checkout, trunk)
        self.tracked = _tracked_skills(checkout, trunk)
        self.copy: dict[str, dict[str, bytes]] = {
            name: found.files for name, found in self.tracked.items() if found.files
        }
        self._unusable: dict[str, _Refused] = {}
        for name in self._shipped - self.tracked.keys():
            files = self._from_package(name)
            if isinstance(files, _Refused):
                self._unusable[name] = files
            else:
                self.copy[name] = files

    # The package.

    @property
    def _folder(self) -> Path:
        return self.package.root / "wfctl" / "agents" / "skills"

    @cached_property
    def _shipped(self) -> set[str]:
        """The skills the package has. `RECORD` lists them, so a folder someone
        added isn't one. Without a `RECORD` to go by, the folders say, and that
        only chooses the message."""
        if self.package.readable and not self.package.editable:
            start = "wfctl/agents/skills/"
            return {
                parts[0] for name in self.package.hashes if name.startswith(start)
                if len(parts := name.removeprefix(start).split("/")) == 2 and parts[1] == _MAIN_FILE
            }
        return {p.parent.name for p in self._folder.glob(f"*/{_MAIN_FILE}")}

    def _from_package(self, skill: str) -> dict[str, bytes] | _Refused:
        """The skill's files, or why the package can't supply them."""
        start = f"wfctl/agents/skills/{skill}/"
        saved = {
            name.removeprefix(start): digest for name, digest in self.package.hashes.items()
            if name.startswith(start) and "__pycache__" not in name and ".." not in name.split("/")
        }
        if not self.package.readable or (not self.package.editable and "" in saved.values()):
            return self._package_refused(
                "this wfctl's install record is missing or damaged", "record")
        if self._branch_built is not None:
            return self._package_refused(self._branch_built, "checkout")
        folder = self._folder / skill
        if self.package.editable:
            # The source can be outside the checkout and still link here, and then
            # an edit on the branch changes the text.
            if (real := folder.resolve()).is_relative_to(self.checkout):
                return self._package_refused(
                    f"this wfctl's {skill} comes from the checkout under review, "
                    f"at {self._place(real)}", "checkout")
            return {
                p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
                if p.is_file() and not p.is_symlink() and "__pycache__" not in p.parts
            }
        files = {}
        for path in sorted(saved):
            try:
                data = (folder / path).read_bytes()
            except OSError:
                data = None
            # The bytes that were checked are the bytes that get saved, so an
            # edit between the two can't get in.
            if data is None or hashlib.sha256(data).hexdigest() != saved[path]:
                return self._package_refused(
                    f"this wfctl's {skill}/{path} isn't the one that was installed", "changed")
            files[path] = data
        return files

    def _package_refused(self, why: str, reason: str) -> _Refused:
        return _Refused(_PACKAGE_UNUSABLE, f"{self.ref} doesn't track it, and {why}", reason=reason)

    @cached_property
    def _branch_built(self) -> str | None:
        """How the package came from the checkout under review, or None. Paths
        are compared with their links followed."""
        root = self.package.root.resolve()
        if self.package.editable:
            if not root.is_relative_to(self.checkout):
                return None
            return (
                "this wfctl runs from source files in the checkout under review, "
                f"at {self._place(root)}"
            )
        commit = self.package.commit
        source = self.package.source.resolve() if self.package.source else None
        if source is not None and source.is_relative_to(self.checkout):
            # The checkout's own repository holds the trunk's commits too, so
            # there the commit decides.
            if not commit or source not in (self.checkout, self.checkout / ".git"):
                return (
                    "this wfctl was built from the checkout under review, "
                    f"at {self._place(source)}"
                )
        if commit and self._only_here(commit):
            return f"this wfctl was built from {commit[:7]}, a commit that isn't on {self.ref}"
        return None

    def _place(self, path: Path) -> str:
        return str(path if path == self.checkout else path.relative_to(self.checkout))

    def _only_here(self, commit: str) -> bool:
        """Whether this repository has `commit` and the trunk doesn't. In a
        partial clone, git downloads an object it's asked about and doesn't
        have, so the question is asked with downloads off."""
        with core.offline_git():
            has = core.git_trusted(self.checkout, "cat-file", "-e", f"{commit}^{{commit}}")
            if has.returncode != 0:
                return False
            on_trunk = core.git_trusted(
                self.checkout, "merge-base", "--is-ancestor", commit, self.trunk)
        return on_trunk.returncode != 0

    # The links.

    def follow(self, rubric: str) -> list[str]:
        """Check the rubric and every skill its links lead to, to the end. The
        skills it links to directly, in order."""
        if refused := self._refusal(rubric, is_rubric=True):
            raise _error(refused, f"{rubric} has no trusted copy: {refused.why}")
        direct: list[str] = []
        found: list[tuple[_Refused, str]] = []
        reached = [rubric]
        for skill in reached:
            for path, text in _texts(self.copy[skill]):
                where = _where(skill, path)
                for link in filter(None, map(self._meant, _paths(skill, where, text))):
                    if refused := self._link_refusal(link):
                        what = (
                            f"{_shown(link.target)}, which {refused.why}" if refused.rank == _FILE_MISSING
                            else f"{_shown(link.skill)}, which has no trusted copy: {refused.why}"
                        )
                        found.append((
                            refused, f"{rubric} leads to {what}. The link is in {_shown(where)}",
                        ))
                        continue
                    if link.skill not in reached:
                        reached.append(link.skill)
                    if skill == rubric and link.skill not in (rubric, *direct):
                        direct.append(link.skill)
        if found:
            refused, message = min(found, key=lambda each: each[0].rank)
            raise _error(refused, message)
        return direct

    def _meant(self, readings: list[_Link]) -> _Link | None:
        """Which of the links a path can be is the one it means: one to something
        that exists, then one that names a skill, then one into a skill's folder."""
        checks: tuple[Callable[[_Link], bool], ...] = (
            self._holds, lambda link: link.names_a_skill, lambda link: self._has(link.skill))
        return next((link for check in checks for link in readings if check(link)), None)

    def _holds(self, link: _Link) -> bool:
        if not link.path:
            return self._has(link.skill)
        tracked = self.tracked.get(link.skill)
        return (
            link.path in self.copy.get(link.skill, {})
            or (tracked is not None and link.path in tracked.left_out)
            or _exists(self.here / link.target)
        )

    def _has(self, skill: str) -> bool:
        return (
            skill in self.copy or skill in self.tracked or skill in self._unusable
            or _exists(self.here / skill)
        )

    def _link_refusal(self, link: _Link) -> _Refused | None:
        """Why a link can't be followed, or None."""
        if refused := self._refusal(link.skill):
            return refused
        if link.skill in self.copy:
            return self._no_file(link)
        return self._nobody(link.skill)

    def _refusal(self, skill: str, *, is_rubric: bool = False) -> _Refused | None:
        """Why `skill`, which the trunk or the package has, can't be used."""
        tracked = self.tracked.get(skill)
        for root in _TRUNK_FOLDERS:
            if tracked is not None and tracked.root == root:
                break
            if how := self.not_folders.get(root):
                return _Refused(
                    _TRACKED_BADLY, f"{self.ref} tracks {how}",
                    f"Commit the skills folder itself to {self.ref} in its place, or ask the user "
                    "to sign off.",
                )
        if tracked is None:
            if skill in self._unusable:
                return self._unusable[skill]
            return self._nobody(skill) if is_rubric and skill not in self.copy else None
        if tracked.is_link:
            return _Refused(
                _TRACKED_BADLY, f"{self.ref} tracks it as a symbolic link, which wfctl doesn't follow",
                f"Commit the skill's files to {self.ref} in its place, or ask the user to sign off.",
            )
        if not tracked.files or (is_rubric and _MAIN_FILE not in tracked.files):
            return _Refused(
                _TRACKED_BADLY, f"{self.ref} tracks it without a {_MAIN_FILE}",
                f"Commit {tracked.root}/{_shown(skill)}/{_MAIN_FILE} to {self.ref}, or ask the user to "
                "sign off.",
            )
        return None

    def _nobody(self, skill: str) -> _Refused:
        path = self.here / skill
        slash = "" if _exists(path) and path.is_file() else "/"
        return _Refused(
            _NOBODY_HAS, f"{self.ref} doesn't track it, and wfctl doesn't ship it",
            f"Commit {SKILLS}/{_shown(skill)}{slash} to {self.ref}, with git add -f if Git ignores it, or "
            "ask the user to sign off.",
        )

    def _no_file(self, link: _Link) -> _Refused | None:
        """A linked file the copy leaves out, in a skill the copy has. One nobody
        has is a broken link, and there's no text to be sent to."""
        files = self.copy[link.skill]
        if not link.path or link.path in files:
            return None
        tracked = self.tracked.get(link.skill)
        for path, what in tracked.left_out.items() if tracked else ():
            if f"{link.path}/".startswith(f"{path}/"):
                how = f"as {what}"
            elif path.startswith(f"{link.path}/"):
                how = f"with {_shown(path.removeprefix(f'{link.path}/'))} in it as {what}"
            else:
                continue
            return _Refused(
                _FILE_MISSING, f"{self.ref} tracks {how}",
                f"Commit the file itself to {self.ref} in its place, or ask the user to sign off.",
            )
        if any(name.startswith(f"{link.path}/") for name in files):
            return None
        if not _exists(self.here / link.skill / link.path):
            return None
        root = tracked.root if tracked else SKILLS
        return _Refused(
            _FILE_MISSING, "only this worktree has",
            f"Commit {root}/{_shown(link.skill)}/ to {self.ref} with that file in it, or remove the link "
            "there, or ask the user to sign off.",
        )


def _exists(path: Path) -> bool:
    """Whether the worktree has `path`. Text can hold something that only looks
    like a path, such as an image in base64, and the system refuses a name that
    long with an error."""
    try:
        return path.exists()
    except (OSError, ValueError):
        return False


def _error(refused: _Refused, message: str) -> NoTrustedCopy:
    if refused.reason:
        return UnusablePackage(message, refused.reason)
    return NoTrustedCopy(message, refused.remedy)


def _not_folders(repo_root: Path, trunk: str) -> dict[str, str]:
    """How the trunk tracks each of `_TRUNK_FOLDERS`, or the folder above it, if
    that's a symbolic link or a submodule. Git lists no skill under either, so the
    trunk would seem to have none, and wfctl would use the package's text instead.

    `wfctl` itself isn't checked. In most projects that have one, it's the tool, as
    a submodule or a link to a script, and refusing it would stop every review."""
    checked = {path: root for root in _TRUNK_FOLDERS for path in (posixpath.dirname(root), root)}
    listed = _git(repo_root, "ls-tree", "-z", "--full-tree", trunk, "--", *checked)
    found = {}
    for line in filter(None, listed.split(b"\0")):
        about, _, raw = line.partition(b"\t")
        name = raw.decode("utf-8", "surrogateescape")
        # Git lists what's beside a skills folder too.
        if name not in checked:
            continue
        if about.startswith(b"120000"):
            found[checked[name]] = f"{name} as a symbolic link, which wfctl doesn't follow"
        elif about.startswith(b"160000"):
            found[checked[name]] = f"{name} as a submodule, which wfctl doesn't read"
    return found


def _tracked_skills(repo_root: Path, trunk: str) -> dict[str, _Tracked]:
    """Every skill the trunk tracks, with its files as they were committed.

    Read with `cat-file` rather than checked out, since a checkout applies the
    worktree's `.gitattributes`, which would let an uncommitted file change the
    trunk's text.
    """
    listed = _git(repo_root, "ls-tree", "-r", "-z", "--full-tree", trunk, "--", *_TRUNK_FOLDERS)
    found: dict[str, _Tracked] = {}
    blobs: list[tuple[str, str, bytes]] = []
    entries = []
    for line in filter(None, listed.split(b"\0")):
        about, _, raw = line.partition(b"\t")
        mode, _, sha = about.split(b" ")
        entries.append((raw.decode("utf-8", "surrogateescape"), mode, sha))
    for root in _TRUNK_FOLDERS:
        mine: dict[str, _Tracked] = {}
        for name, mode, sha in entries:
            if not name.startswith(f"{root}/"):
                continue
            skill, _, path = name.removeprefix(f"{root}/").partition("/")
            if skill in found:
                continue
            here = mine.setdefault(skill, _Tracked(root, {}))
            if mode.startswith(b"100"):
                blobs.append((skill, path, sha))
            elif mode == b"120000":
                here.is_link = here.is_link or path in ("", _MAIN_FILE)
                here.left_out[path] = "a symbolic link that wfctl doesn't follow"
            else:
                here.left_out[path] = "a submodule that wfctl doesn't read"
        found |= mine
    texts = _blobs(repo_root, [sha for _, _, sha in blobs])
    for (skill, path, _), data in zip(blobs, texts, strict=True):
        found[skill].files[path] = data
    return found


def _blobs(repo_root: Path, shas: list[bytes]) -> Iterator[bytes]:
    """The content of each object, in order."""
    out = _git(repo_root, "cat-file", "--batch", given=b"".join(sha + b"\n" for sha in shas))
    at = 0
    for sha in shas:
        end = out.index(b"\n", at)
        header = out[at:end].split(b" ")
        if len(header) != 3:
            raise ReviewError(f"git can't read {sha.decode()}, a skill's file on the trunk")
        size = int(header[2])
        yield out[end + 1:end + 1 + size]
        at = end + 1 + size + 1


def _git(repo_root: Path, *args: str, given: bytes = b"") -> bytes:
    done = subprocess.run(
        ["git", "--no-replace-objects", *args], cwd=repo_root, input=given,
        capture_output=True, env=core.trusted_env(),
    )
    if done.returncode != 0:
        raise ReviewError(f"git {args[0]} failed: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


# --- which text is a link to a skill ------------------------------------------------------

# The worktree's skills folder, with any `../` or `./` before it. Not when only
# punctuation follows, since `.agents/skills/` alone means the project's own skills.
_FOLDER = re.compile(
    r"(?:(?<![./])(?:\.{1,2}/+)+)?\.agents/+(?:\./+)*skills/+"
    r"(?!(?:[`'\")\],.;:_|]|\*\*)*(?:\s|\Z|</))")
# A run of characters that a path is usually written with, with a `/` or a `.` in
# it. The character after it can show that the path goes on, as in `my-*`.
_PATH = re.compile(r"(?<![\w@+-])[\w@+-]*[./][\w./@+-]*")
_GOES_ON = tuple("*{<$[%\\")
# Where a Markdown link goes. Its end is marked, so any name there can be read.
# One that starts with `https:` or the like leads out of the project.
_TARGET = re.compile(
    r"(?:\]\(|^ *\[[^\]\n]+\]:)[ \t]*(?![A-Za-z][\w+.-]*:)(?:<([^<>\n]+)>|([^\s()<>]+))", re.MULTILINE)
# How wfctl names a skill. `.agents/skills/<name>` names one even when nobody has
# it. A project can use any other name, so there a file or a folder has to exist.
_NAME = re.compile(r"[a-z0-9]+(?:-+[a-z0-9]+)*")
# `\_` is how Markdown writes a `_` that isn't italics.
_ESCAPED = re.compile(r"\\([_.@+-])")
# What a name can hold that can also be markup around it, as in `_name_`.
_MARKUP = "_@+-"


class _Link(NamedTuple):
    """A path that lands in a skill's folder. `path` is what it names there, and
    empty for the folder."""

    skill: str
    path: str
    from_worktree: bool
    """Written from the worktree's root, as `.agents/skills/…`."""
    in_doubt: bool
    """The name can be cut short or stand for others, so only a file shows it's real."""

    @property
    def target(self) -> str:
        return f"{self.skill}/{self.path}" if self.path else self.skill

    @property
    def names_a_skill(self) -> bool:
        """Whether the path alone shows it means a skill. `../drawings/` could
        be any folder."""
        if self.in_doubt:
            return False
        if self.path == _MAIN_FILE:
            return True
        return self.from_worktree and _NAME.fullmatch(self.skill) is not None


def _where(skill: str, path: str) -> str:
    """A file's place in the skills folder. `path` is empty for a file beside
    the skills."""
    return f"{skill}/{path}" if path else skill


def _paths(skill: str, where: str, text: str) -> Iterator[list[_Link]]:
    """Each plainly written path in `text` that could lead to a file in the skills
    folder, as every link it can be. A name can end in `_` and so can text in
    italics, so only the files show which one it is.

    This only decides whether to refuse or warn. A path it can't read is still
    kept away from the worktree, since `_rewritten` doesn't depend on it.
    """
    text = _ESCAPED.sub(r"\1", text)
    for found in _TARGET.finditer(text):
        target = unquote(re.split(r"[#?]", found[1] or found[2])[0], errors="surrogateescape")
        in_doubt = text.startswith(("<", "("), found.end()) or any(c in target for c in _GOES_ON)
        for base in _bases(skill, where, target):
            if target and (link := _link(base, f"./{target}")):
                yield [link._replace(in_doubt=in_doubt)]
    # What follows a path can leave its name in doubt, so it's a link only when a
    # skill has it. Most words that end a sentence aren't paths, and a file repeats
    # the ones it has, so skipping both keeps the start fast.
    words = dict.fromkeys(
        (path.group(), text.startswith(_GOES_ON, path.end())) for path in _PATH.finditer(text)
        if "/" in path.group() or "." in path.group().rstrip(".")
    )
    for written, in_doubt in words:
        # A `-` before a wildcard is never markup.
        readings = _readings(written, "_@+" if in_doubt else _MARKUP)
        for base in _bases(skill, where, readings[-1]):
            links = [
                # `.agents/skills/my-skill/` and anything after it show that the
                # name is whole.
                link._replace(in_doubt=in_doubt and not link.path and not each.endswith("/"))
                for each in readings if (link := _link(base, each))
            ]
            if links:
                yield links


def _bases(skill: str, where: str, written: str) -> Iterable[str]:
    """The folders a path is read from. `references/limits.md` is read from the
    file's folder and from the skill's, since skills write it both ways."""
    here = posixpath.dirname(where)
    climbs = posixpath.normpath(written).startswith("../")
    return dict.fromkeys((here, here if climbs or "/" not in where else skill))


def _readings(written: str, at_the_end: str) -> list[str]:
    """What a path's text can name, the longest first: `_limits.md_` can be a name,
    or `limits.md` in italics. Markdown puts at most three such characters on a side.
    One before `../` or `.agents/` is never part of the name."""
    if (start := written.lstrip(_MARKUP)).startswith(("./", "../", ".agents/")):
        written = start
    ends = [written.rstrip(".")]
    while len(ends) < 4 and ends[-1].endswith(tuple(at_the_end)):
        ends.append(ends[-1][:-1].rstrip("."))
    found = []
    for end in ends:
        found.append(end)
        for _ in range(3):
            if not found[-1].startswith(tuple(_MARKUP)):
                break
            found.append(found[-1][1:])
    return sorted(dict.fromkeys(found), key=len, reverse=True)


def _link(base: str, written: str) -> _Link | None:
    """The link `written` is when it's read from `base`, a place in the skills
    folder. A word with no `/` and no extension is none."""
    if "/" not in written and "." not in written:
        return None
    landed = posixpath.normpath(written)
    from_worktree = landed.startswith(f"{SKILLS}/")
    if not from_worktree:
        landed = posixpath.normpath(posixpath.join(SKILLS, base, landed))
        if not landed.startswith(f"{SKILLS}/"):
            return None
    name, _, path = landed.removeprefix(f"{SKILLS}/").partition("/")
    return _Link(name, path, from_worktree, False)


def _text(data: bytes) -> str | None:
    """A file's text, or None for a file with a NUL byte, which is how Git tells
    that a file isn't text. A byte that isn't UTF-8 is kept, so `_bytes` gives
    back the same file, and links in another encoding are still read."""
    return None if b"\0" in data else data.decode("utf-8", "surrogateescape")


def _bytes(text: str) -> bytes:
    return text.encode("utf-8", "surrogateescape")


def _shown(name: str) -> str:
    """A file's name for a message, which can't print a byte that isn't UTF-8."""
    return _bytes(name).decode("utf-8", "replace")


def _texts(files: Mapping[str, bytes]) -> Iterator[tuple[str, str]]:
    """Each text file, with `SKILL.md` first, since a message names the first
    file that holds a link."""
    for path in sorted(files, key=lambda p: (p != _MAIN_FILE, p)):
        text = _text(files[path])
        if text is not None:
            yield path, text


def _rewritten(where: str, data: bytes) -> bytes:
    """The file with the worktree's skills folder replaced by the copy's, wherever
    its name appears. Finding each path's end first left some leading to the
    worktree, since plain text doesn't always show it."""
    text = _text(data)
    if text is None:
        return data
    up = "../" * where.count("/")
    # A path can also climb to `.agents/` and come back, as `../../skills/x` does.
    climbs = r"(?:\.\./+(?:\./+)*)" * (where.count("/") + 1)
    text = re.sub(rf"(?<![./])(?:\./+)*{climbs}skills/+", lambda _: up, text)
    return _bytes(_FOLDER.sub(lambda _: up, text))

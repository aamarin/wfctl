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
from collections.abc import Container, Iterator, Mapping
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
                f"{group}: this worktree{said.format(name)}, so reviewers are given the "
                "trusted copy"
            )
    return Rubric(
        skill, "trunk" if skill in sources.tracked else "package",
        {
            (where := _where(name, path)): _rewritten(where, data, sources.copy)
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
        self.not_a_folder = _not_a_folder(checkout, trunk)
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
                for link in _links(skill, where, text):
                    if refused := self._link_refusal(link):
                        what = (
                            f"{link.target}, which {refused.why}" if refused.rank == _FILE_MISSING
                            else f"{link.skill}, which has no trusted copy: {refused.why}"
                        )
                        found.append((
                            refused, f"{rubric} leads to {what}. The link is in {_shown(where)}",
                        ))
                    elif link.skill in self.copy:
                        if link.skill not in reached:
                            reached.append(link.skill)
                        if skill == rubric and link.skill not in (rubric, *direct):
                            direct.append(link.skill)
        if found:
            refused, message = min(found, key=lambda each: each[0].rank)
            raise _error(refused, message)
        return direct

    def _link_refusal(self, link: _Link) -> _Refused | None:
        """Why a link can't be followed. None also for a path that isn't a link
        to a skill, such as `../drawings/`, which the copy doesn't have either."""
        if refused := self._refusal(link.skill):
            return refused
        if link.skill in self.copy:
            return self._no_file(link)
        if link.names_a_skill or _exists(self.here / link.skill):
            return self._nobody(link.skill)
        return None

    def _refusal(self, skill: str, *, is_rubric: bool = False) -> _Refused | None:
        """Why `skill`, which the trunk or the package has, can't be used."""
        if self.not_a_folder:
            return _Refused(
                _TRACKED_BADLY, f"{self.ref} tracks {self.not_a_folder}",
                f"Commit the skills folder itself to {self.ref} in its place, or ask the user to "
                "sign off.",
            )
        tracked = self.tracked.get(skill)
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
                f"Commit {tracked.root}/{skill}/{_MAIN_FILE} to {self.ref}, or ask the user to "
                "sign off.",
            )
        return None

    def _nobody(self, skill: str) -> _Refused:
        slash = "" if (self.here / skill).is_file() else "/"
        return _Refused(
            _NOBODY_HAS, f"{self.ref} doesn't track it, and wfctl doesn't ship it",
            f"Commit {SKILLS}/{skill}{slash} to {self.ref}, with git add -f if Git ignores it, or "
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
            f"Commit {root}/{link.skill}/ to {self.ref} with that file in it, or remove the link "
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


def _not_a_folder(repo_root: Path, trunk: str) -> str | None:
    """How the trunk tracks the skills folder, or the one above it, if that's a
    symbolic link or a submodule. Git lists no skill under either, so the trunk
    would seem to have none, and wfctl would use the package's text instead."""
    listed = _git(
        repo_root, "ls-tree", "-z", "--full-tree", trunk, "--", posixpath.dirname(SKILLS), SKILLS)
    for line in filter(None, listed.split(b"\0")):
        about, _, name = line.partition(b"\t")
        if about.startswith(b"120000"):
            return f"{name.decode()} as a symbolic link, which wfctl doesn't follow"
        if about.startswith(b"160000"):
            return f"{name.decode()} as a submodule, which wfctl doesn't read"
    return None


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

# Each pattern runs twice. A name can hold a letter such as `é`, so the first run
# takes any letter as part of the path. Chinese and Japanese put no space between
# a path and the text around it, so the second takes only ASCII ones.
_ALPHABETS = (re.UNICODE, re.ASCII)
# `\_` is how Markdown writes a `_` that isn't italics.
_PATH = r"(?:[\w./@+-]|\\[_.@+-])"
# A path that starts at the worktree's skills folder, or that climbs from the
# file. In `/home/me/app/.agents/skills/x`, neither is where the path starts.
_LINKS = [re.compile(
    rf"(?<![^\W_])(?<![./])(?:\./)*(?P<start>\.agents/+skills/+|\.\./){_PATH}*(?P<next>[*{{$<\[]?)",
    letters,
) for letters in _ALPHABETS]
# Any other path or file name, which could be in the skill's own folder.
_OWN = [re.compile(rf"(?<![\w./@+-])(?=[\w.@+\\-]*(?:/|\.\w)){_PATH}+", letters)
        for letters in _ALPHABETS]
# Where a Markdown link goes. It can be a name with a space or no extension.
_TARGET = re.compile(
    r"(?:\]\(|^ *\[[^\]\n]+\]:)[ \t]*(?:<(?P<quoted>[^<>\n]+)>|(?P<bare>[^\s()<>]+))", re.MULTILINE)
# How wfctl names a skill. `.agents/skills/<name>` names one even when nobody has
# it. A project can use any other name, so there a file or a folder has to exist.
_NAME = re.compile(r"[a-z0-9]+(?:-+[a-z0-9]+)*")
# The period or the dots that end a sentence, and not `..`.
_FULL_STOP = re.compile(r"(?<=[^./])\.+$|(?<=/)\.{3,}$")
# What a name can hold that can also be markup around it, as in `_name_`.
_MARKUP = ("_", "@", "+", "-")


class _Link(NamedTuple):
    """A path that lands in a skill's folder. `path` is what it names there, and
    empty for the folder."""

    skill: str
    path: str
    from_worktree: bool
    """Written from the worktree's root, as `.agents/skills/…`."""

    @property
    def target(self) -> str:
        return f"{self.skill}/{self.path}" if self.path else self.skill

    @property
    def names_a_skill(self) -> bool:
        """Whether the path alone shows it means a skill. `../drawings/` could
        be any folder."""
        if self.path == _MAIN_FILE:
            return True
        return self.from_worktree and _NAME.fullmatch(self.skill) is not None


def _where(skill: str, path: str) -> str:
    """A file's place in the skills folder. `path` is empty for a file beside
    the skills."""
    return f"{skill}/{path}" if path else skill


def _plain(written: str) -> str:
    """A path without the backslashes that Markdown needs."""
    return written.replace("\\", "")


def _readings(written: str, markup: tuple[str, ...] = _MARKUP) -> list[str]:
    """What a path's text can name, the longest first. `_limits.md_` can be a
    name, or `limits.md` in italics, and only the files show which."""
    found = [_FULL_STOP.sub("", written)]
    while found[-1].endswith(markup):
        found.append(_FULL_STOP.sub("", found[-1][:-1]))
    return found


def _links_at(where: str, found: re.Match[str]) -> Iterator[tuple[_Link, str]]:
    """Each link `found` can be in the file at `where`, with the text that names
    it. A path that lands outside the skills folder is none."""
    from_worktree = found["start"] != "../"
    base = "" if from_worktree else posixpath.dirname(f"{SKILLS}/{where}")
    # The `*` in `my-*` stands for the rest of a name, and the one in
    # `**Read my-skill**` is markup. Both leave the name in doubt, so it's a link
    # only when a skill has it. A `-` before a wildcard is never markup.
    unfinished = bool(found["next"])
    markup = tuple(c for c in _MARKUP if c != "-") if unfinished else _MARKUP
    for written in _readings(found.group().removesuffix(found["next"]), markup):
        landed = posixpath.normpath(posixpath.join(base, _plain(written)))
        if not landed.startswith(f"{SKILLS}/"):
            continue
        name, _, rest = landed.removeprefix(f"{SKILLS}/").partition("/")
        in_doubt = unfinished and not rest and not written.endswith("/")
        yield _Link(name, rest, from_worktree and not in_doubt), written


def _links(skill: str, where: str, text: str) -> Iterator[_Link]:
    """Each path in `text` that could lead to a file in the skills folder. A
    plain one, such as `references/limits.md`, is read from the file's folder
    and from the skill's, since skills write it both ways. For a file beside the
    skills, both are the skills folder."""
    for pattern in _LINKS:
        for found in pattern.finditer(text):
            for link, _ in _links_at(where, found):
                yield link
    here = posixpath.dirname(where)
    for written in dict.fromkeys(_own_paths(text)):
        climbs = posixpath.normpath(written).startswith("../")
        for base in dict.fromkeys((here, here if climbs or "/" not in where else skill)):
            name, _, rest = posixpath.normpath(posixpath.join(base, written)).partition("/")
            if name not in ("", ".", ".."):
                yield _Link(name, rest, False)


def _own_paths(text: str) -> Iterator[str]:
    """Each reading of the plain paths in `text`."""
    for found in _TARGET.finditer(text):
        target = re.split(r"[#?]", found["quoted"] or found["bare"])[0]
        if target:
            yield unquote(_plain(target))
    for run in dict.fromkeys(run for pattern in _OWN for run in pattern.findall(text)):
        starts = [run]
        while starts[-1].startswith(_MARKUP):
            starts.append(starts[-1][1:])
        for start in starts:
            yield from map(_plain, _readings(start))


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


def _rewritten(where: str, data: bytes, copy: Container[str]) -> bytes:
    """The file with each link that would leave the copy made relative to it.

    A `../` path that stays inside is left as it is, and so is a link to a skill
    the copy doesn't have.
    """
    text = _text(data)
    if text is None:
        return data
    here = posixpath.dirname(where)
    up = "../" * where.count("/")

    def inside(found: re.Match[str]) -> str:
        at = next((each for each in _links_at(where, found) if each[0].skill in copy), None)
        if at is None:
            return found.group()
        link, written = at
        if not link.from_worktree and posixpath.normpath(
            posixpath.join(here, _plain(written))
        ) == link.target:
            return found.group()
        slash = "/" if written.endswith("/") else ""
        return f"{up}{link.target}{slash}{found.group()[len(written):]}"

    for pattern in _LINKS:
        text = pattern.sub(inside, text)
    return _bytes(text)

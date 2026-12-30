"""Cleans a finished attempt, searches the clean copy, and stores it.

`docs/architecture/scenario-secrets-removed-first.md` says what this has to
catch. An attempt is cleaned once, after its last session, as
`docs/architecture/design/1432-clean-finished-attempt.md` decides.
"""
from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import zlib
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from live_scenarios._attempt import blob_id, git_environment, git_objects
from live_scenarios._secrets import Known, SearchFailed, search
from live_scenarios._starts import joined

IN_HISTORY, SEARCH_FAILED = "secret in history", "search failed"
SECRET_LEFT, NOT_WRITTEN = "secret left", "not written"
# The runner's own two, for an attempt that never got this far.
NOT_SET_UP, BROKE_OFF = "not set up", "broke off"


class NotStored(Exception):
    """Nothing from this attempt can be stored. The reason is one of the fixed
    ones, since an error's own text can quote a file."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


class Unreadable(Exception):
    """A file that nobody can open, so nobody can say that it's clean."""


@dataclass(frozen=True)
class Text:
    """One text in an attempt. One that's `fixed` can't be changed, since the
    checks read the name or the Git ID that would change with it."""

    text: str
    fixed: bool


@dataclass(frozen=True)
class Cleaned:
    # The names of what was removed.
    removed: list[str]
    # Everything the second search has to look for.
    known: Known


def clean(raw: Path, to: Path, known: Known) -> Cleaned:
    """Write a copy of `raw` with a marker in place of each secret. A file with
    none is copied byte for byte."""
    try:
        texts = list(dict.fromkeys(opened(raw)))
        known = known.also(search(each for text in texts for each in _read_as(text.text)))
    except (Unreadable, SearchFailed, OSError):
        raise NotStored(SEARCH_FAILED) from None
    if any(known.remove(text.text)[1] for text in texts if text.fixed):
        raise NotStored(IN_HISTORY)
    copy = _Copy(raw, known)
    copy.write(to)
    return Cleaned(sorted(copy.removed), known)


def verify(folder: Path, known: Known) -> None:
    """Open the clean copy from the start and search all of it again. The pass
    that removed the secrets can't check itself."""
    try:
        texts = [each for text in dict.fromkeys(opened(folder)) for each in _read_as(text.text)]
        left = any(known.remove(text)[1] for text in texts) or search(texts)
    except (Unreadable, SearchFailed, OSError):
        raise NotStored(SEARCH_FAILED) from None
    if left:
        raise NotStored(SECRET_LEFT)


def store(folder: Path, to: Path, partial: Path) -> None:
    """Copy a verified attempt into the synced folder. It gets its own name only
    once it's complete, since a sync can run at any moment."""
    try:
        shutil.copytree(folder, partial)
        to.parent.mkdir(parents=True, exist_ok=True)
        partial.rename(to)
    except OSError:
        raise NotStored(NOT_WRITTEN) from None
    finally:
        shutil.rmtree(partial, ignore_errors=True)


# Opening what an attempt saved


# A format this can't open, by the bytes it starts with.
_UNKNOWN = (b"PK\x03\x04", b"BZh", b"\xfd7zXZ\0", b"\x28\xb5\x2f\xfd", b"7z\xbc\xaf\x27\x1c", b"\x04\x22\x4d\x18",
            b"\x1f\x9d", b"Rar!\x1a\x07")
_GZIP = b"\x1f\x8b"
# Git lists what's in these two. Any other file under `objects/` is searched as it is.
_LISTED = re.compile(r"[0-9a-f]{2}/[0-9a-f]{38,62}|pack/pack-[0-9a-f]+\.pack")
# Changing one of these would change a branch or a file name with it.
_GIT_NAMES = ("HEAD", "packed-refs", "index")


@dataclass(frozen=True)
class _Entry:
    """A file, a link, or a folder, on the disk or in an archive."""

    path: str
    data: bytes | None = None
    link: str = ""


def opened(folder: Path) -> Iterator[Text]:
    """Every text in an attempt, whatever its files are called."""
    return _opened(_on_disk(folder))


def _on_disk(folder: Path) -> Iterator[_Entry]:
    for path in sorted(folder.rglob("*")):
        name = str(path.relative_to(folder))
        if path.is_symlink():
            yield _Entry(name, link=os.readlink(path))
        else:
            yield _Entry(name, path.read_bytes() if path.is_file() else None)


def _opened(entries: Iterable[_Entry]) -> Iterator[Text]:
    entries = list(entries)
    repositories = _repositories(entries)
    for entry in entries:
        yield Text(entry.path, fixed=True)
        if entry.link:
            yield Text(entry.link, fixed=True)
        if entry.data is not None and not _in_objects(entry.path, repositories):
            yield from _contents(entry.path, entry.data, fixed=_names_refs(entry.path, repositories))
    for repository in repositories:
        prefix = f"{repository}/objects/" if repository else "objects/"
        yield from _git_texts({
            entry.path.removeprefix(prefix): entry.data for entry in entries
            if entry.data is not None and entry.path.startswith(prefix)})


def _repositories(entries: Iterable[_Entry]) -> list[str]:
    """Each folder Git would read as a repository."""
    paths = {entry.path for entry in entries}
    found = [path.rpartition("/")[0] for path in paths if path.rpartition("/")[2] == "HEAD"]
    return sorted(folder for folder in found if (f"{folder}/objects" if folder else "objects") in paths)


def _in_objects(path: str, repositories: Iterable[str]) -> bool:
    return any(path.startswith(f"{folder}/objects/" if folder else "objects/") for folder in repositories)


def _names_refs(path: str, repositories: Iterable[str]) -> bool:
    folder, _, name = path.rpartition("/")
    return name in _GIT_NAMES and folder in repositories


def _contents(path: str, data: bytes, fixed: bool = False) -> Iterator[Text]:
    if data.startswith(_UNKNOWN):
        raise Unreadable(path)
    if data.startswith(_GZIP):
        yield from _contents(path, _decompressed(path, data), fixed)
        return
    if _is_archive(data):
        texts = _opened(entry for _, entry in _members(path, data))
        yield from (Text(text.text, True) for text in texts) if fixed else texts
        return
    text = _decode(data)
    yield Text(text, fixed)
    if _is_starts(path):
        yield Text("\n".join(joined(text)), fixed)


def _is_starts(path: str) -> bool:
    return path.startswith("starts-")


def _is_archive(data: bytes) -> bool:
    return data[257:262] == b"ustar"


def _decompressed(path: str, data: bytes) -> bytes:
    try:
        return gzip.decompress(data)
    except (OSError, EOFError, zlib.error):
        raise Unreadable(path) from None


def _members(path: str, data: bytes) -> list[tuple[tarfile.TarInfo, _Entry]]:
    found = []
    try:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as packed:
            for member in packed:
                file = packed.extractfile(member) if member.isreg() else None
                inside = file.read() if file is not None else None
                found.append((member, _Entry(member.name, inside, member.linkname)))
    except (tarfile.TarError, OSError, EOFError):
        raise Unreadable(path) from None
    # A cut-off archive can end between two members, which reads as its end.
    if not data.endswith(b"\0" * 1024):
        raise Unreadable(path)
    return found


def _git_texts(files: Mapping[str, bytes]) -> Iterator[Text]:
    """What's in a repository's `objects` folder. Git reads a copy that has
    only those files, so nothing the agent configured applies."""
    for name, data in files.items():
        if _LISTED.fullmatch(name):
            continue
        if name.rpartition("/")[2].startswith("tmp_obj_"):
            try:
                data = zlib.decompress(data)
            except zlib.error:
                raise Unreadable(name) from None
        yield from _contents(name, data, fixed=True)
    with tempfile.TemporaryDirectory() as folder:
        git_dir = Path(folder)
        (git_dir / "refs").mkdir()
        (git_dir / "HEAD").write_text("ref: refs/heads/main\n")
        for name, data in files.items():
            if name.startswith("pack/") or _LISTED.fullmatch(name):
                path = git_dir / "objects" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        (git_dir / "objects").mkdir(exist_ok=True)
        # Ctrl-C in the terminal would end it with the session.
        ran = subprocess.run(["git", "cat-file", "--batch", "--batch-all-objects"], env=git_environment(git_dir),
                             capture_output=True, start_new_session=True)
        # It reports an object it can't read and still exits 0.
        if ran.returncode != 0 or ran.stderr:
            raise Unreadable("objects")
        try:
            for name, _, data in git_objects(ran.stdout):
                yield from _contents(name, data, fixed=True)
        except ValueError:
            raise Unreadable("objects") from None


def _decode(data: bytes) -> str:
    """Any bytes as text, in a way that `_encode` turns back into the same bytes."""
    return data.decode(errors="surrogateescape")


def _encode(text: str) -> bytes:
    return text.encode(errors="surrogateescape")


def _read_as(text: str) -> Iterator[str]:
    """The text, and what the strings of any JSON in it say. A token pattern can
    miss a value that's written with JSON's escapes."""
    yield text
    inside = list(_strings(text, 3))
    if inside:
        yield "\n".join(inside)


def _strings(text: str, depth: int) -> Iterator[str]:
    whole = [text] if text.count("\n") else []
    for line in [*whole, *text.split("\n")]:
        # With no escape in it, every string is in the text as it is.
        if "\\" not in line or line.lstrip()[:1] not in ("{", "[") or not depth:
            continue
        try:
            read = json.loads(line)
        except (ValueError, RecursionError):
            continue
        for value in _values(read):
            yield value
            yield from _strings(value, depth - 1)


def _values(read: Any) -> Iterator[str]:
    left = [read]
    while left:
        one = left.pop()
        if isinstance(one, str):
            yield one
        elif isinstance(one, dict):
            left += [*one, *one.values()]
        elif isinstance(one, list):
            left += one


# Writing the clean copy


class _Copy:
    """A clean copy of an attempt. A changed file gets a new Git ID and hash, and
    other files record the old ones, so those are replaced too."""

    _ROUNDS = 10

    def __init__(self, raw: Path, known: Known) -> None:
        self._raw = raw
        self._known = known
        self.removed: set[str] = set()
        # What each changed file's old Git ID and SHA-256 are now.
        self._ids: dict[bytes, bytes] = {}
        self._changes: dict[bytes, bytes] = {}

    def write(self, to: Path) -> None:
        entries = list(_on_disk(self._raw))
        # A report that records a plan's ID gets a new hash itself once that ID
        # is replaced, and another file can record that hash.
        for _ in range(self._ROUNDS):
            before = dict(self._ids)
            copied = [(entry, None if entry.data is None else self._file(entry.path, entry.data)) for entry in entries]
            if self._ids == before:
                break
        else:
            raise NotStored(SEARCH_FAILED)
        to.mkdir(parents=True)
        for entry, data in copied:
            path = to / self._named(entry.path)
            if entry.link:
                path.symlink_to(entry.link)
            elif data is None:
                path.mkdir()
            else:
                path.write_bytes(data)

    def _named(self, path: str) -> str:
        """A file in `versions/` is named by its Git ID."""
        folder, _, name = path.rpartition("/")
        return f"{folder}/{self._ids.get(name.encode(), name.encode()).decode()}" if folder == "versions" else path

    def _file(self, path: str, data: bytes) -> bytes:
        if data.startswith(_GZIP):
            inside = gzip.decompress(data)
            new = self._file(path, inside)
            return data if new == inside else gzip.compress(new, mtime=0)
        return self._archive(path, data) if _is_archive(data) else self._text(path, data)

    def _archive(self, path: str, data: bytes) -> bytes:
        members = _members(path, data)
        repositories = _repositories(entry for _, entry in members)
        changed, inside = False, []
        for member, entry in members:
            new = entry.data
            # A secret in what's left out here keeps the attempt from being stored.
            fixed = _in_objects(entry.path, repositories) or _names_refs(entry.path, repositories)
            if new is not None and not fixed:
                new = self._file(entry.path, new)
                changed = changed or new != entry.data
            inside.append((member, new))
        if not changed:
            return data
        packed = io.BytesIO()
        with tarfile.open(fileobj=packed, mode="w:") as archive:
            for member, new in inside:
                member.size = len(new or b"")
                archive.addfile(member, None if new is None else io.BytesIO(new))
        return packed.getvalue()

    def _text(self, path: str, data: bytes) -> bytes:
        new = self._without_secrets(path, data)
        for old, now in self._ids.items():
            new = new.replace(old, now)
        if new != data:
            self._ids |= {_encode(blob_id(data)): _encode(blob_id(new)),
                          _sha256(data): _sha256(new)}
        return new

    def _without_secrets(self, path: str, data: bytes) -> bytes:
        if data not in self._changes:
            text = _decode(data)
            new, names = self._known.remove(text)
            if _is_starts(path):
                # A secret can be split across two lines of this record. Its
                # reader joins them anyway.
                whole = self._known.remove("\n".join(joined(text)))
                new, names = whole if whole[1] else (new, names)
            self.removed |= names
            self._changes[data] = _encode(new)
        return self._changes[data]


def _sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).hexdigest().encode()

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
from collections.abc import Iterable, Iterator, Mapping, Sequence, Set
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from live_scenarios._attempt import blob_id, git_environment, git_objects
from live_scenarios._secrets import Known, SearchFailed, search
from live_scenarios._starts import joined

IN_HISTORY, SEARCH_FAILED = "secret in history", "search failed"
SECRET_LEFT, NOT_WRITTEN = "secret left", "not written"
UNSEARCHABLE = "unsearchable output"
# The runner's own two, for an attempt that never got this far.
NOT_SET_UP, BROKE_OFF = "not set up", "broke off"


class NotStored(Exception):
    """Nothing from this attempt can be stored. The reason is one of the fixed
    ones, since an error's own text can quote a file."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


# What the list of removed names has for output that was left out, and what a
# transcript has in its place.
LEFT_OUT = "UNSEARCHABLE-OUTPUT"
_IN_ITS_PLACE = f"REMOVED-{LEFT_OUT}"


class Unreadable(Exception):
    """A file that nobody can open, so nobody can say that it's clean."""


@dataclass(frozen=True)
class Text:
    """One text in an attempt. One that's `fixed` can't be changed, since the
    checks read the name or the Git ID that would change with it."""

    text: str
    fixed: bool
    # What to look for terminal codes in, when Git wrote the rest. All of the
    # text is still searched for secrets.
    written: str | None = None

    @property
    def unsearchable(self) -> bool:
        return unsearchable(self.text if self.written is None else self.written)


@dataclass(frozen=True)
class Cleaned:
    # The names of what was removed.
    removed: list[str]
    # Everything the second search has to look for.
    known: Known


def clean(raw: Path, to: Path, known: Known) -> Cleaned:
    """Write a copy of `raw` with a marker in place of each secret, and of each
    part of a transcript that can't be searched. A file with neither is copied
    byte for byte."""
    try:
        entries = list(_on_disk(raw))
        texts = list(dict.fromkeys(_opened(entries)))
        # This covers what's left out too, since a secret in it can also be somewhere else.
        known = known.also(search(each for text in texts for each in read_as(text.text)))
        left_out = any(text.unsearchable for text in texts)
        if left_out:
            entries = [_searchable(entry) for entry in entries]
            texts = list(dict.fromkeys(_opened(entries)))
    except (Unreadable, SearchFailed, OSError):
        raise NotStored(SEARCH_FAILED) from None
    if left_out and any(text.unsearchable for text in texts):
        raise NotStored(UNSEARCHABLE)
    if any(known.remove(text.text)[1] for text in texts if text.fixed):
        raise NotStored(IN_HISTORY)
    copy = _Copy(entries, known)
    copy.write(to)
    return Cleaned(sorted(copy.removed | ({LEFT_OUT} if left_out else set())), known)


def verify(folder: Path, known: Known) -> None:
    """Open the clean copy from the start and search all of it again. The pass
    that removed the secrets can't check itself."""
    try:
        whole = list(dict.fromkeys(opened(folder)))
        if any(text.unsearchable for text in whole):
            raise NotStored(UNSEARCHABLE)
        texts = [each for text in whole for each in read_as(text.text)]
        left = any(known.remove(text)[1] for text in texts) or search(map(known.without_markers, texts))
    except (Unreadable, SearchFailed, OSError):
        raise NotStored(SEARCH_FAILED) from None
    if left:
        raise NotStored(SECRET_LEFT)


def store(folder: Path, to: Path, partial: Path) -> None:
    """Copy a verified attempt into the synced folder. It gets its own name only
    once it's complete, since a sync can run at any moment."""
    try:
        # The search read where a link points, and not the file behind it.
        shutil.copytree(folder, partial, symlinks=True)
        to.parent.mkdir(parents=True, exist_ok=True)
        partial.rename(to)
    except OSError:
        raise NotStored(NOT_WRITTEN) from None
    finally:
        shutil.rmtree(partial, ignore_errors=True)


# Opening what an attempt saved


# A format this can't open, by the bytes it starts with.
_UNKNOWN = (b"PK\x03\x04", b"BZh", b"\xfd7zXZ\0", b"\x28\xb5\x2f\xfd", b"7z\xbc\xaf\x27\x1c", b"\x04\x22\x4d\x18",
            b"\x1f\x9d", b"Rar!\x1a\x07", b"\x5d\0\0", b"PACK\0\0\0", b"# v2 git bundle\n", b"# v3 git bundle\n")
_GZIP = b"\x1f\x8b"
# Git lists what's in these two. Any other file under `objects/` is opened like
# a file anywhere else, so a compressed one keeps the attempt from being stored.
_LOOSE = re.compile(r"[0-9a-f]{2}/[0-9a-f]{38}")
_PACK = re.compile(r"(pack/pack-[0-9a-f]{40})\.pack")
# A line break or a tab that somebody wrote out, such as in `printf 'one\ntwo'`.
_WRITTEN_BREAK = re.compile(r"\\+[nrt]([^\s\\]{16,})")
# A terminal code, such as a color. It can be written out, as `\033[32m`, or
# shown by `cat -v`, as `^[[32m`, and a program can drop its first character.
_WRITTEN_CODE = re.compile(
    r"(?:\\+(?:u001b|x1b|u\{1b\}|0?33|e)|\^\[|#x1b)[\[\]=78()]|\[[0-9][0-9;:]*m(?:[^\]]|$)", re.I)
# The last one here is a byte that isn't text by itself, as `_decode` reads it.
_CODE = re.compile(r"[\x07\x1b\x9b\udc9b]")
# One line of a folder's listing in Git, with a file's name and its raw ID.
_LISTED = re.compile(rb"[0-7]{5,6} ([^\0]+)\0(.{20})", re.S)
# Where a word diff's marks start and end.
_MARKS = (("[-", "-]"), ("{+", "+}"))
# The only files with parts that can be left out alone.
_TRANSCRIPT = re.compile(r"session-\d+(?:-subagents/.+)?\.jsonl")
_STRACE = re.compile(r"\\([0-7]{1,3}|.)")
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
    if data.startswith(_UNKNOWN) or _is_zlib(data):
        raise Unreadable(path)
    if data.startswith(_GZIP):
        headers, inside = _decompressed(path, data)
        yield Text(_decode(headers), fixed=True)
        yield from _contents(path, inside, fixed)
        return
    if _is_archive(data):
        members = _members(path, data)
        yield Text(_around(members, data), fixed=True)
        texts = _opened(entry for _, entry in members)
        yield from (replace(text, fixed=True) for text in texts) if fixed else texts
        return
    text = _decode(data)
    yield Text(text, fixed)
    if _is_starts(path):
        whole = "\n".join(joined(text))
        yield Text(whole, fixed)
        # The letter of an escape can touch a token, which gitleaks then misses.
        # strace writes each byte of a letter such as `é` as an escape of its own.
        yield Text(_decode(_encode(_STRACE.sub(_unescaped, whole))), fixed)


def _unescaped(escape: re.Match[str]) -> str:
    what = escape[1]
    if what.isdigit() and what[0] < "8":
        return _decode(bytes([int(what, 8) & 255]))
    return {"n": "\n", "t": "\t", "v": "\v", "f": "\f", "r": "\r"}.get(what, what)


def _is_zlib(data: bytes) -> bool:
    """Whether it starts as compressed data, even when it's cut off or damaged
    further on. Two characters of ordinary text, such as `x^`, can start one."""
    if data[:2] not in (b"x\x01", b"x^", b"x\x9c", b"x\xda"):
        return False
    opening = zlib.decompressobj()
    try:
        # One byte at a time, since an error hides what came before it.
        if not any(opening.decompress(data[at:at + 1]) for at in range(len(data))):
            return False
    except zlib.error:
        return False
    try:
        data.decode()
    except UnicodeDecodeError:
        return True
    try:
        _inflated("", data)
    except Unreadable:
        return False
    return True


def _is_starts(path: str) -> bool:
    return path.startswith("starts-")


def _is_archive(data: bytes) -> bool:
    return data[257:262] == b"ustar"


def _decompressed(path: str, data: bytes) -> tuple[bytes, bytes]:
    """What a gzip file's headers say, such as a file's name, and its text. One
    file can be several, one after another."""
    headers, inside = [], []
    while data.startswith(_GZIP):
        headers.append(_gzip_header(path, data))
        text, data = _inflated(path, data, zlib.MAX_WBITS | 16)
        inside.append(text)
        data = data.lstrip(b"\0")
    if data:
        raise Unreadable(path)
    return b"\n".join(headers), b"".join(inside)


def _gzip_header(path: str, data: bytes) -> bytes:
    flags, at = data[3] if len(data) > 11 else 0, 10
    if flags & 4:
        at += 2 + int.from_bytes(data[10:12], "little")
    for text in (8, 16):
        if flags & text:
            at = data.find(b"\0", at) + 1
            if not at:
                raise Unreadable(path)
    return data[10:at]


def _inflated(path: str, data: bytes, format: int = zlib.MAX_WBITS) -> tuple[bytes, bytes]:
    """The text of one piece of compressed data, and what comes after it."""
    opening = zlib.decompressobj(format)
    try:
        text = opening.decompress(data)
    except zlib.error:
        raise Unreadable(path) from None
    if not opening.eof:
        raise Unreadable(path)
    return text, opening.unused_data


def _members(path: str, data: bytes) -> list[tuple[tarfile.TarInfo, _Entry]]:
    found = []
    try:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as packed:
            for member in packed:
                file = packed.extractfile(member) if member.isreg() else None
                inside = file.read() if file is not None else None
                found.append((member, _Entry(member.name, inside, member.linkname)))
            rest = data[packed.offset:]
    except (tarfile.TarError, OSError, EOFError):
        raise Unreadable(path) from None
    # It stops with no error at a damaged member, at the first of two ends, and
    # where an archive was cut off between two members.
    if len(rest) < 1024 or rest.strip(b"\0"):
        raise Unreadable(path)
    return found


def _around(members: Iterable[tuple[tarfile.TarInfo, _Entry]], data: bytes) -> str:
    """What an archive holds besides its files' text, such as a comment."""
    parts, at = [], 0
    for member, entry in members:
        parts.append(data[at:member.offset_data])
        # A sparse file's text isn't in one place, so all of it counts here.
        at = member.offset_data + (0 if entry.data is None or member.issparse() else member.size)
    return _decode(re.sub(rb"\0+", b"\n", b"".join([*parts, data[at:]])))


def _git_texts(files: Mapping[str, bytes]) -> Iterator[Text]:
    """What's in a repository's `objects` folder. Git reads a copy that has
    only those files, so nothing the agent configured applies."""
    loose = {name for name in files if _LOOSE.fullmatch(name)}
    # Git skips a pack with no index and reports nothing.
    listed = loose | {name for name in files if (pack := _PACK.fullmatch(name)) and f"{pack[1]}.idx" in files}
    indexes = {}
    for name, data in files.items():
        if name in listed:
            continue
        if name.endswith(".idx") and name.removesuffix("idx") + "pack" in listed:
            indexes[name] = data
            continue
        if name.rpartition("/")[2].startswith("tmp_obj_"):
            data, after = _inflated(name, data)
            if after:
                raise Unreadable(name)
        yield from _contents(name, data, fixed=True)
    with tempfile.TemporaryDirectory() as folder:
        git_dir = Path(folder)
        (git_dir / "refs").mkdir()
        (git_dir / "HEAD").write_text("ref: refs/heads/main\n")
        for name, data in files.items():
            # An archive's names are the agent's, and one with `..` in it would
            # lead out of this folder. These two kinds can't.
            if name in listed or name in indexes:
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
            objects = list(git_objects(ran.stdout))
        except ValueError:
            raise Unreadable("objects") from None
        seen = {name for name, _, _ in objects}
        for name, kind, data in objects:
            if kind == "tree" and (names := _listed_names(data, seen)) is not None:
                yield Text(_decode(data), fixed=True, written=names)
            else:
                yield from _contents(name, data, fixed=True)
        for name, data in indexes.items():
            # Git lists only what the index names, so another index could leave
            # out an object that's in the pack.
            if _index_of(git_dir, name.removesuffix("idx") + "pack") != data:
                raise Unreadable(name)
            yield Text(_decode(data), fixed=True, written="")
        if not {name.replace("/", "") for name in loose} <= seen:
            raise Unreadable("objects")


def _listed_names(data: bytes, objects: Set[str]) -> str | None:
    """The file names in a folder's listing, or None unless the rest of it is
    only the IDs of objects that are searched too."""
    lines = list(_LISTED.finditer(data))
    if b"".join(line[0] for line in lines) != data or any(line[2].hex() not in objects for line in lines):
        return None
    return "\n".join(_decode(line[1]) for line in lines)


def _index_of(git_dir: Path, pack: str) -> bytes | None:
    """The index Git makes from a pack, or None when it can't make one. An index
    that's the same holds nothing the agent wrote."""
    made = git_dir / "made.idx"
    ran = subprocess.run(["git", "index-pack", "--no-rev-index", "-o", str(made), str(git_dir / "objects" / pack)],
                         env=git_environment(git_dir), capture_output=True, start_new_session=True)
    try:
        return made.read_bytes() if ran.returncode == 0 else None
    finally:
        made.unlink(missing_ok=True)


def _decode(data: bytes) -> str:
    """Any bytes as text, in a way that `_encode` turns back into the same bytes."""
    return data.decode(errors="surrogateescape")


def _encode(text: str) -> bytes:
    return text.encode(errors="surrogateescape")


def read_as(text: str) -> Iterator[str]:
    """The text, and what else it says. A token pattern can miss a value that's
    written with JSON's escapes, or one that the letter of a written-out line
    break touches."""
    yield text
    inside = list(_strings(text, 3))
    if inside:
        yield "\n".join(inside)
    words = {word for each in (text, *inside) for word in _WRITTEN_BREAK.findall(each)}
    if words:
        yield "\n".join(sorted(words))


def unsearchable(text: str) -> bool:
    """Whether the text can hide a token from both searches. A terminal code or
    a word diff's mark can be inside a token, or be all there is between two
    words. The runner doesn't try to read these the way a person does, since
    there are too many kinds to know them all."""
    return any(map(_has_code, (text, *_strings(text, 3)))) or _is_word_diff(text)


def _has_code(text: str) -> bool:
    return _WRITTEN_CODE.search(text) is not None or _CODE.search(text) is not None


def _is_word_diff(text: str) -> bool:
    """Whether one line has both versions of a word, as in `[-old-]{+new+}`. Git
    can also put each on a line of its own, and then ends them with `~`."""
    for line in text.split("\n"):
        if line == "~":
            return True
        if "~" not in line and not any(start in line for start, _ in _MARKS):
            continue
        # The marks of two separate fields aren't a pair.
        fields = _fields(line)
        if fields is None and any(0 <= line.find(start) < line.rfind(end) - 2 for start, end in _MARKS):
            return True
        if any(map(_is_word_diff, fields or ())):
            return True
    return False


def _fields(line: str) -> list[str] | None:
    """Every string in a line of JSON, or None for any other line."""
    if line.lstrip()[:1] not in ("{", "["):
        return None
    try:
        return list(_values(json.loads(line)))
    except (ValueError, RecursionError):
        return None


def _searchable(entry: _Entry) -> _Entry:
    """The entry, with a marker in place of each part of a transcript that can't
    be searched. The checks run on both copies, so one that needs that part
    finds something else and waits for a person."""
    if entry.data is None or not _TRANSCRIPT.fullmatch(entry.path):
        return entry
    lines = _decode(entry.data).split("\n")
    return replace(entry, data=_encode("\n".join(_with_markers(line) if unsearchable(line) else line for line in lines)))


def _with_markers(line: str) -> str:
    try:
        return json.dumps(_marked(json.loads(line)))
    except (ValueError, RecursionError):
        return line


def _marked(read: Any) -> Any:
    if isinstance(read, dict):
        return {key: _marked(value) for key, value in read.items()}
    if isinstance(read, list):
        return [_marked(value) for value in read]
    return _IN_ITS_PLACE if isinstance(read, str) and unsearchable(read) else read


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

    def __init__(self, entries: Sequence[_Entry], known: Known) -> None:
        self._entries = entries
        self._known = known
        self.removed: set[str] = set()
        # What each changed file's old Git ID and SHA-256 are now.
        self._ids: dict[bytes, bytes] = {}
        self._changes: dict[bytes, bytes] = {}

    def write(self, to: Path) -> None:
        # A report that records a plan's ID gets a new hash itself once that ID
        # is replaced, and another file can record that hash.
        for _ in range(self._ROUNDS):
            before = dict(self._ids)
            copied = [(entry, None if entry.data is None else self._file(entry.path, entry.data)) for entry in self._entries]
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
            _, inside = _decompressed(path, data)
            changed = self._file(path, inside)
            new = data if changed == inside else gzip.compress(changed, mtime=0)
        else:
            new = self._archive(path, data) if _is_archive(data) else self._text(path, data)
        if new != data:
            self._ids |= {_encode(blob_id(data)): _encode(blob_id(new)),
                          _sha256(data): _sha256(new)}
        return new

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

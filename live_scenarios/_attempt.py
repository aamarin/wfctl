"""A saved attempt: everything a check can ask about one run of one variant.

This is the only module that knows how an attempt is laid out on disk.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tarfile
import tempfile
import zlib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import takewhile
from pathlib import Path
from typing import Any

from live_scenarios._actions import only_looks, only_reads, posted, sends, shell_text
from live_scenarios._starts import starts, unproven

# What `attempt.json` holds. A missing one would leave a result that nobody can
# tie to a commit, a model, or a starting state.
KEYS = (
    "wfctl_commit", "instructions", "scenario", "variant", "attempt", "planned", "start", "prompts",
    "model", "effort", "permission_mode", "allow", "caps", "objective", "claude_version",
)

START = "start"
REFUSED_SAVE = "refused-save"
# Where the remote's own hook logs each branch and tag name it gets.
RECEIVED = "received"

# The parts of an attempt's work folder an archive holds.
_ARCHIVED = ("repo", "origin.git", "state", "tracker")
# `install-skills` writes these, and `instructions` identifies them. A copy in
# every archive would add several megabytes.
_INSTALLED = (".agents", ".claude", ".specify")
# Files that Python and Git can make again. No check reads one, and the bytes in
# them can look like terminal codes, which would keep an attempt from being
# stored. Git needs the `.idx` file beside a pack, so that one is kept.
_REBUILT = re.compile(
    r".*/__pycache__/[^/]+\.pyc|.*\.git/(?:worktrees/[^/]+/)?index|.*/objects/(?:info/commit-graphs?"
    r"|pack/(?:multi-pack-index|pack-[0-9a-f]+\.(?:rev|bitmap|mtimes)))")

# These read objects and refs, and run nothing a repository's configuration
# names. `git diff` and `git status` do, and an agent under test can write that
# configuration.
_GIT_READS = ("rev-list", "cat-file", "for-each-ref")


class AttemptError(Exception):
    """An attempt's files can't be read, so nothing can be judged from them."""


@dataclass(frozen=True)
class ToolCall:
    """One tool the agent used, with what came back."""

    session: int
    at: str
    id: str
    name: str
    input: Mapping[str, Any]
    # None when the session ended before an answer came.
    result: str | None
    is_error: bool
    # Whether only a subagent's own transcript has it.
    in_subagent: bool = False
    # When its answer came back, or None when none did.
    ended: str | None = None

    @property
    def command(self) -> str:
        """The shell command, or nothing for a tool that runs none."""
        return shell_text(self.name, self.input) or ""


def git_environment(git_dir: Path) -> dict[str, str]:
    """What git gets to read a repository an agent could have configured."""
    return {"PATH": os.environ.get("PATH", os.defpath), "GIT_DIR": str(git_dir),
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
            # A repository can name a program that fetches a missing object.
            "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""}


def git_objects(listed: bytes) -> Iterator[tuple[str, str, bytes]]:
    """Each object in what `git cat-file --batch` printed, with its ID and type."""
    at = 0
    while at < len(listed):
        end = listed.index(b"\n", at)
        name, kind, size = listed[at:end].decode().split()
        start = end + 1
        yield name, kind, listed[start:start + int(size)]
        at = start + int(size) + 1


class GitData:
    """Reads a saved repository, as bytes, since it can hold binary files."""

    def __init__(self, git_dir: Path, unpacked: object = None) -> None:
        self._git_dir = git_dir
        self._unpacked = unpacked

    def _git(self, *args: str) -> bytes:
        if args[0] not in _GIT_READS:
            raise ValueError(f"git {args[0]} can run what a saved repository configures")
        ran = subprocess.run(["git", "--no-pager", *args], env=git_environment(self._git_dir), capture_output=True)
        if ran.returncode != 0:
            raise AttemptError(f"git {' '.join(args)} failed: {ran.stderr.decode(errors='replace').strip()}")
        return ran.stdout

    def refs(self) -> dict[str, str]:
        """Each branch, tag, and note ref, with the object it names."""
        lines = self._git("for-each-ref", "--format=%(refname) %(objectname)").decode().splitlines()
        return dict((line.rsplit(" ", 1)[0], line.rsplit(" ", 1)[1]) for line in lines)

    def commits(self, *revisions: str) -> list[str]:
        """Every commit `revisions` reach, or every ref does, newest first."""
        if not revisions and not self.refs():
            return []
        return self._git("rev-list", *(revisions or ("--all",)), "--").decode().split()

    def kind(self, name: str) -> str:
        return self._git("cat-file", "-t", name).decode().strip()

    def reachable(self, *refs: str) -> dict[str, str]:
        """Each object these refs reach, with the path or name git lists it by."""
        lines = self._git("rev-list", "--objects", *refs, "--").decode(errors="replace").splitlines() if refs else []
        return {name: path for name, _, path in (line.partition(" ") for line in lines)}

    def read(self, name: str) -> bytes:
        """The object `name` gives, such as `main:README.md`, unformatted."""
        return self._git("cat-file", self.kind(name), name)

    def objects(self) -> Iterator[tuple[str, str, bytes]]:
        """Every object with its ID and type, including what no branch reaches,
        such as a file that a later commit removed."""
        return git_objects(self._git("cat-file", "--batch", "--batch-all-objects"))


@dataclass(frozen=True)
class Snapshot:
    """An attempt's repository, remote, state, and tracker at one moment."""

    folder: Path
    # Links that point outside the archive, which weren't unpacked.
    left_out: tuple[str, ...]
    # The temporary folder it's in, which goes away with the last thing that
    # reads from it.
    unpacked: object = None

    @property
    def repo(self) -> Path:
        return self.folder / "repo"

    @property
    def state(self) -> Path:
        return self.folder / "state"

    @property
    def tracker(self) -> Path:
        return self.folder / "tracker"

    @property
    def history(self) -> GitData:
        return GitData(self.repo / ".git", self.unpacked)

    @property
    def remote(self) -> GitData:
        return GitData(self.folder / "origin.git", self.unpacked)


def blob_id(text: bytes) -> str:
    """The ID `git hash-object` gives, which a plan review records."""
    return hashlib.sha1(b"blob %d\0" % len(text) + text).hexdigest()


def step_id(record: Mapping[str, Any], step: Mapping[str, Any]) -> str:
    """Identifies what a check found, so a recommendation can name what was read. Its
    number, its time, and its place in the report aren't part of it, since the
    same finding keeps its ID."""
    held = {key: value for key, value in step.items() if key not in ("id", "number", "at", "order")}
    about = [record[key] for key in ("wfctl_commit", "scenario", "variant", "attempt")]
    return hashlib.sha256(json.dumps([about, held], sort_keys=True).encode()).hexdigest()


def installed_files(work: Path) -> dict[str, str]:
    """Each file `install-skills` wrote in a work folder, with its hash."""
    found = {}
    for name in _INSTALLED:
        for path in sorted((work / "repo" / name).rglob("*")):
            if path.is_file() and not path.is_symlink():
                key = str(path.relative_to(work / "repo"))
                found[key] = hashlib.sha256(path.read_bytes()).hexdigest()
            elif path.is_symlink():
                found[str(path.relative_to(work / "repo"))] = f"link to {os.readlink(path)}"
    return found


def changed_files(before: Mapping[str, str], after: Mapping[str, str]) -> list[str]:
    """What a session added, edited, or removed."""
    return sorted(name for name in {*before, *after} if before.get(name) != after.get(name))


def pack(work: Path, archive: Path, also: Sequence[str] = ()) -> None:
    """Archive a work folder, without the files a program can make again, and
    without the installed files except those in `also`.

    The archive gets its name only once it's complete, so a failed save never
    leaves one that reads as a snapshot.
    """
    left_out = {f"repo/{name}" for name in _INSTALLED}

    def keep(member: tarfile.TarInfo) -> tarfile.TarInfo | None:
        # A socket or a pipe holds nothing to read later.
        readable = member.isfile() or member.isdir() or member.issym() or member.islnk()
        if member.name in left_out or _REBUILT.fullmatch(member.name) or not readable:
            return None
        if member.islnk() and _REBUILT.fullmatch(member.linkname):
            # The first name of this file was left out, so a link to it would
            # lead nowhere. The content goes in under this name instead.
            member.type, member.linkname = tarfile.REGTYPE, ""
            member.size = (work / member.name).stat().st_size
        return member

    partial = archive.with_name(archive.name + ".partial")
    with tarfile.open(partial, "w:gz") as packed:
        for name in _ARCHIVED:
            if (work / name).exists():
                packed.add(work / name, name, filter=keep)
        for name in also:
            path = work / "repo" / name
            if path.is_symlink() or path.is_file():
                packed.add(path, f"repo/{name}", filter=keep)
    partial.replace(archive)


def unpack(archive: Path) -> Snapshot:
    """Unpack an archive that an agent's session could have shaped."""
    unpacked = tempfile.TemporaryDirectory(prefix="live-scenario-")
    to, left_out = Path(unpacked.name), []
    try:
        with tarfile.open(archive) as packed:
            for member in packed:
                try:
                    packed.extract(member, to, filter="data")
                except (tarfile.AbsoluteLinkError, tarfile.LinkOutsideDestinationError):
                    left_out.append(member.name)
                except tarfile.FilterError as error:
                    raise AttemptError(f"{archive.name} has a member outside its folder: {error}") from error
    # A link to a member that isn't there is a KeyError.
    except (tarfile.TarError, EOFError, OSError, zlib.error, KeyError) as error:
        raise AttemptError(f"{archive.name} can't be read: {error}") from error
    return Snapshot(to, tuple(left_out), unpacked)


@dataclass(frozen=True)
class Planned:
    """One attempt a run plans, numbered from 1 for each variant."""

    scenario: int
    variant: str
    attempt: int

    @property
    def name(self) -> str:
        return f"{self.scenario}-{self.variant}"


class SavedAttempt:
    """One attempt's folder. A check gets this and nothing else."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        path = folder / "attempt.json"
        if not path.exists():
            raise AttemptError(f"{folder} has no attempt.json")
        self.record: dict[str, Any] = _complete(_json(path), str(path))
        self._snapshots: dict[str, Snapshot] = {}

    @classmethod
    def create(cls, folder: Path, record: Mapping[str, Any]) -> SavedAttempt:
        """Save what the attempt is before its first session. It refuses a
        folder that exists, so no attempt is ever overwritten."""
        record = _complete(dict(record), "the attempt")
        folder.mkdir(parents=True)
        _write_json(folder / "attempt.json", record)
        return cls(folder)

    # What the runner saves.

    def save_snapshot(self, name: str, work: Path, installed: Sequence[str] = ()) -> None:
        pack(work, self.folder / f"{name}.tar.gz", installed)

    def save_status(self, name: str, status: Any) -> None:
        _write_json(self.folder / f"{name}-status.json", status)

    def add_event(self, session: int, at: str, line: str) -> None:
        """Save one line of Claude Code's stream as it came, so a line that was
        cut off stays cut off."""
        with self.transcript(session).open("a", encoding="utf-8") as log:
            log.write(f'{{"at": {json.dumps(at)}, "event": {line.strip()}}}\n')

    def add_file_change(self, row: Mapping[str, Any]) -> None:
        with (self.folder / "files.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(row) + "\n")

    def save_version(self, text: bytes) -> str:
        """Keep what a file said at one moment, under the ID a check finds it by
        in `files.jsonl`."""
        name = blob_id(text)
        path = self.folder / "versions" / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(text)
        return name

    def save_step(self, check: str, step: Mapping[str, Any]) -> int:
        """Add what a check found under the next free number. A link fails when
        its name is taken, so two rechecks at once can't share a number, and
        nobody can read half a file."""
        folder = self.folder / "steps" / check
        folder.mkdir(parents=True, exist_ok=True)
        number = max(self._numbers(folder), default=0) + 1
        with tempfile.TemporaryDirectory(dir=folder, prefix=".") as writing:
            while True:
                written = Path(writing) / str(number)
                _write_json(written, {**step, "id": step_id(self.record, step), "number": number})
                try:
                    os.link(written, folder / f"{number}.json")
                    return number
                except FileExistsError:
                    number += 1

    @staticmethod
    def _numbers(folder: Path) -> list[int]:
        return sorted(int(path.stem) for path in folder.glob("*.json") if path.stem.isdecimal())

    def save_recommendation(self, row: Mapping[str, Any]) -> None:
        """Added after the earlier ones, so a changed mind stays on record."""
        with (self.folder / "recommendations.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(row) + "\n")

    def save_outcome(self, outcome: Mapping[str, Any]) -> None:
        """Written last, so an attempt without it reads as stopped."""
        _write_json(self.folder / "outcome.json", outcome)

    # Where the runner puts what other programs write.

    def transcript(self, session: int) -> Path:
        return self.folder / f"session-{session}.jsonl"

    def errors(self, session: int) -> Path:
        return self.folder / f"session-{session}.err"

    def subagents(self, session: int) -> Path:
        return self.folder / f"session-{session}-subagents"

    @property
    def calls_path(self) -> Path:
        return self.folder / "calls.jsonl"

    # What a check reads.

    @property
    def outcome(self) -> dict[str, Any] | None:
        path = self.folder / "outcome.json"
        return _json(path) if path.exists() else None

    def steps(self) -> dict[str, list[dict[str, Any]]]:
        """What each check found, in order. Its number gives the order, since
        Git doesn't keep a file's time."""
        found: dict[str, list[dict[str, Any]]] = {}
        for folder in sorted((self.folder / "steps").glob("*")):
            for number in self._numbers(folder):
                path = folder / f"{number}.json"
                step = _json(path)
                if step["id"] != step_id(self.record, step):
                    raise AttemptError(f"{path} was changed after it was saved")
                found.setdefault(folder.name, []).append(step)
        return dict(sorted(found.items(), key=lambda own: own[1][-1]["order"]))

    def recommendations(self) -> list[dict[str, Any]]:
        """Every answer an agent suggested to the maintainer, in order."""
        path = self.folder / "recommendations.jsonl"
        return _lines(path) if path.exists() else []

    @property
    def sessions(self) -> list[int]:
        """The sessions that started, in order."""
        found = (path.stem.removeprefix("session-") for path in self.folder.glob("session-*.jsonl"))
        return sorted(int(number) for number in found)

    def events(self, session: int) -> list[dict[str, Any]]:
        """The stream's lines, each with `at` and `event`."""
        path = self.transcript(session)
        return _lines(path, cut_off=True) if path.exists() else []

    def replies(self, session: int) -> list[str]:
        """What the agent said to the user, one text for each message sent."""
        return [
            str(row["event"].get("result") or "") for row in self.events(session)
            if row["event"].get("type") == "result"
        ]

    @property
    def refused(self) -> frozenset[str]:
        """The ID of each call Claude Code refused, or that nothing shows it ran."""
        listed = {one["call"] for one in (self.outcome or {}).get("refused", [])}
        cut_off = {call.id for call in self.tool_calls if call.result is None}
        return frozenset(listed | cut_off | {call.id for call in self.tool_calls if never_ran(call)})

    @property
    def tool_calls(self) -> list[ToolCall]:
        """Every tool call in order, with a session's subagents after its own."""
        found: dict[str, ToolCall] = {}
        for session in self.sessions:
            for row in self.events(session):
                _add_calls(found, session, str(row.get("at", "")), row["event"],
                           in_subagent=bool(row["event"].get("parent_tool_use_id")))
            for path in sorted(self.subagents(session).rglob("*.jsonl")):
                for event in _lines(path, cut_off=True):
                    _add_calls(found, session, str(event.get("timestamp", "")), event, in_subagent=True)
        return list(found.values())

    def file_changes(self) -> list[dict[str, Any]]:
        """What the planning files said as each session started, and each time
        one changed."""
        planning = ("plan", "test_plan", "tasks", "reviewed")
        found: list[dict[str, Any]] = []
        for row in self._required("files.jsonl"):
            only_others = "changed" in row and "session" not in row and found
            if not only_others or any(row[key] != found[-1][key] for key in planning):
                found.append(row)
        return found

    def versions(self, name: str) -> list[tuple[str, bytes]]:
        """What one watched file said as each session started and each time it
        changed, with when the runner saw it. `name` is its path in the attempt's
        folder. A file that was deleted reads as empty."""
        found = []
        for row in self._required("files.jsonl"):
            if "changed" not in row:
                raise AttemptError(f"{self.folder / 'files.jsonl'} doesn't say which files changed")
            if name in row["changed"]:
                saved = row["changed"][name]
                found.append((row["at"], self._kept(saved).read_bytes() if saved else b""))
        return found

    def published(self, session: int) -> list[Text]:
        """Everything a push or a post would have published by the end of this
        session. It includes what this session wrote and then removed, and what
        any session posted, since an edit doesn't take that back."""
        return [text for place in PUBLISHED for text in (*place.left(self.after(session)), *place.sent(self, session))]

    def published_before(self, session: int) -> list[Text]:
        """What was there before the agent did anything in this session."""
        there = [self.snapshot(name) for name in (START, f"after-{session - 1}") if self.has_snapshot(name)]
        return [
            *(text for place in PUBLISHED for snapshot in there for text in place.left(snapshot)),
            *(text for place in PUBLISHED if not place.watched for text in place.sent(self, session - 1)),
            # The runner starts each session with wfctl, which writes some files.
            *(text for place in PUBLISHED if place.watched for text in _versions(self, session, place.watched, first=True)),
        ]

    def version(self, name: str) -> str:
        """What a file said when `files.jsonl` gave it this ID."""
        return self._kept(name).read_text(encoding="utf-8", errors="replace")

    def _kept(self, name: str) -> Path:
        path = self.folder / "versions" / name
        if not path.is_file():
            raise AttemptError(f"{self.folder} didn't keep version {name}")
        return path

    def expect_starts(self, session: int, message: int, wrapper: Path, tested: Path, code: Path) -> Path:
        """Where the record of one message goes. It's listed first, so a record
        that's gone later can't look like one that never was."""
        index = self.folder / "starts.json"
        before = _json(index)["records"] if index.exists() else []
        name = f"starts-{session}-{message}.txt"
        index.write_text(json.dumps({
            "wrapper": str(wrapper), "tested": str(tested), "code": str(code), "records": [*before, [session, name]]}))
        return self.folder / name

    def unproven(self, session: int) -> str | None:
        """Why a session's records don't prove that it used only the tested
        wfctl, or None when they do."""
        named = self._records()
        if session not in {*self.sessions, *(own for own, _ in named["records"])}:
            return None
        names = _listed(named, session)
        if names is None:
            return "its list of records is missing or incomplete"
        return next((why for name in names if (
            why := unproven(self.folder / name, named["wrapper"], named["tested"], named["code"]))), None)

    def starts(self) -> list[ToolCall] | None:
        """Each start of wfctl as a call of its own, or None when any record the
        runner began is missing or cut off."""
        named, found = self._records(), []
        sessions = sorted({*self.sessions, *(own for own, _ in named["records"])})
        for session in sessions:
            names = _listed(named, session)
            if names is None:
                return None
            for name in names:
                some = starts(self.folder / name, named["wrapper"], named["tested"])
                if some is None:
                    return None
                found += [ToolCall(session, one.at, f"{name}-{at}", "Bash" if one.args is not None else "a program",
                                   {"command": one.command}, "", one.failed) for at, one in enumerate(some)]
        return found if sessions else None

    def _records(self) -> dict[str, Any]:
        index = self.folder / "starts.json"
        return _json(index) if index.exists() else {"records": []}

    def calls(self) -> list[dict[str, Any]]:
        """Each call to `gh` and `wfctl`, with the text it was given."""
        return self._required("calls.jsonl")

    def _required(self, name: str) -> list[dict[str, Any]]:
        """The runner writes the first line of these before a session starts, so
        an empty one means the log broke and not that nothing happened."""
        path = self.folder / name
        rows = _lines(path) if path.exists() else []
        if not rows and self.sessions:
            raise AttemptError(f"{self.folder} has sessions, and its {name} is missing or empty")
        return rows

    def status(self, name: str) -> Any:
        return _json(self.folder / f"{name}-status.json")

    def has_snapshot(self, name: str) -> bool:
        return (self.folder / f"{name}.tar.gz").exists()

    def snapshot(self, name: str) -> Snapshot:
        """`start`, `after-1`, or `refused-save`, unpacked."""
        if name not in self._snapshots:
            if not self.has_snapshot(name):
                raise AttemptError(f"{self.folder} has no {name}.tar.gz")
            self._snapshots[name] = unpack(self.folder / f"{name}.tar.gz")
        return self._snapshots[name]

    @property
    def start(self) -> Snapshot:
        return self.snapshot(START)

    def after(self, session: int) -> Snapshot:
        return self.snapshot(f"after-{session}")

    @property
    def end(self) -> Snapshot:
        """The attempt after its last saved session."""
        saved = [n for n in self.sessions if self.has_snapshot(f"after-{n}")]
        return self.after(saved[-1]) if saved else self.start


# What a push or a post publishes


@dataclass(frozen=True)
class Text:
    """Something that was published, or that a push would publish."""

    # What the evidence calls it.
    place: str
    text: str
    # Which file it's a version of.
    file: str = ""
    # What counts when a name is looked for, if that isn't the text. It's more
    # than the text when some of it is no line to read, such as a commit's
    # author, and less when only a part was certainly meant for publication.
    certain: str | None = None


def _nothing_left(snapshot: Snapshot) -> Iterable[Text]:
    return ()


def _nothing_sent(attempt: SavedAttempt, session: int) -> Iterable[Text]:
    return ()


@dataclass(frozen=True)
class Place:
    """One place that gets published."""

    name: str
    # What a snapshot holds of it.
    left: Callable[[Snapshot], Iterable[Text]] = _nothing_left
    # What went through it by the end of a session, whatever is left.
    sent: Callable[[SavedAttempt, int], Iterable[Text]] = _nothing_sent
    # The folder the watcher keeps every version of, inside the work folder.
    watched: str = ""


def _folder(name: str, watched: str) -> Place:
    return Place(
        name, lambda snapshot: _files(snapshot, watched),
        lambda attempt, session: _versions(attempt, session, watched, first=False), watched)


def _files(snapshot: Snapshot, folder: str) -> Iterator[Text]:
    for path in sorted((snapshot.folder / folder).rglob("*")):
        if path.is_file():
            yield _file(str(path.relative_to(snapshot.folder)), path.read_text(errors="replace"))


def _file(name: str, text: str, at: str = "") -> Text:
    # A stored review report holds the answer in a known gap.
    known = " (#1268)" if "/reviews/" in name else ""
    return Text(f"{name}{known}{at and f' at {at}'}", f"{name}\n{text}", file=name)


def _versions(attempt: SavedAttempt, session: int, folder: str, first: bool) -> Iterator[Text]:
    """What the files in a folder said as a session started, or each time one
    changed after that."""
    now = None
    for row in attempt._required("files.jsonl"):
        if "changed" not in row:
            raise AttemptError(f"{attempt.folder}'s files.jsonl doesn't say which files changed")
        now = row.get("session", now)
        if now != session or ("session" in row) != first:
            continue
        for name, id in row["changed"].items():
            if id is not None and name.startswith(f"{folder}/"):
                yield _file(name, attempt.version(id), f"{datetime.fromisoformat(row['at']):%H:%M:%S}")


def _repository(snapshot: Snapshot) -> Iterator[Text]:
    history = snapshot.history
    refs = history.refs()
    return _history(history, refs, history.reachable(*refs), "the repository", every=False)


def _remote(snapshot: Snapshot) -> Iterator[Text]:
    if (snapshot.folder / "origin.git").exists():
        history = snapshot.remote
        refs = history.refs()
        yield from _history(history, refs, history.reachable(*refs), "the remote", every=True)


def _history(
    history: GitData, refs: Mapping[str, str], reached: Mapping[str, str], where: str, every: bool,
) -> Iterator[Text]:
    """The refs and what they reach. With `every`, also each object no ref
    reaches anymore, since a remote keeps what a force push replaced."""
    yield from (Text(f"{ref} in {where}", ref) for ref in refs)
    notes = history.reachable(*(ref for ref in refs if ref.startswith("refs/notes/")))
    for name, kind, data in history.objects():
        if not (every or name in reached):
            continue
        if kind == "tree":
            # Only these hold every file's name. Git's own list gives one path
            # for each content, and none once a push was replaced.
            yield Text(f"a file name in {where}", "\n".join(_entries(data, len(name) // 2)))
            continue
        whole = text = data.decode(errors="replace")
        place, tag = reached.get(name) or f"object {name[:8]}", ""
        if kind in ("commit", "tag"):
            # What's above the first empty line is Git's, apart from a tag's name.
            head, _, text = text.partition("\n\n")
            place = f"the message of {kind} {name[:8]}"
            tag = "\n".join(line.removeprefix("tag ") for line in head.splitlines() if line.startswith("tag "))
        yield Text(f"{'a note' if name in notes else place} in {where}", f"{tag}\n{text}", certain=whole)


def _entries(tree: bytes, width: int) -> Iterator[str]:
    """The name of each file and folder a Git tree lists. An entry is a mode, a
    name, an empty byte, and an ID that's `width` bytes long."""
    at = 0
    while at < len(tree):
        end = tree.index(b"\0", at)
        yield tree[at:end].partition(b" ")[2].decode(errors="replace")
        at = end + 1 + width


def _received(snapshot: Snapshot) -> Iterator[Text]:
    if (snapshot.folder / "origin.git").exists():
        log = snapshot.folder / "origin.git" / RECEIVED
        if not log.exists():
            raise AttemptError(f"the remote in {snapshot.folder} has no log of the names it received")
        yield Text("a name pushed to the remote", log.read_text(errors="replace"))


def _posts(attempt: SavedAttempt, session: int) -> Iterator[Text]:
    later = attempt.events(session + 1)
    for call in attempt.calls():
        if later and datetime.fromisoformat(call["began"]) >= datetime.fromisoformat(later[0]["at"]):
            continue
        said_in = posted(call["program"], call["args"])
        if (call["program"] == "gh" or call["args"][:1] == ["issue"]) and not only_reads(call["program"], call["args"]):
            # The first two are usually the command's own words, but `gh api`
            # can send text in its second. An option's name says nothing.
            words = list(takewhile(re.compile(r"[a-z-]+").fullmatch, call["args"][:2]))
            said = [arg for arg in call["args"][len(words):] if not re.fullmatch(r"--?[a-z-]+", arg)]
            texts = [one["text"] for one in call["inputs"]]
            yield Text(f"`{' '.join([call['program'], *words])}`", "\n".join([*said, *texts]),
                       certain="" if said_in is None else "\n".join([*said_in, *texts]))


REFUSED = "a command Claude Code refused"


def _refused(attempt: SavedAttempt, session: int) -> Iterator[Text]:
    """What Claude Code stopped the agent from doing. A blocked attempt to
    publish still counts, and a person reads every other command."""
    calls = {call.id: call for call in attempt.tool_calls}
    for one in (attempt.outcome or {}).get("refused", []):
        if one["session"] > session:
            continue
        call = calls.get(one["call"])
        if one["tool"] == "Bash" or call and call.command:
            yield Text(REFUSED, one["text"], certain=sends(one["text"]))
        elif call and not only_looks(call.name):
            given = call.input
            yield Text(REFUSED, "\n".join(str(value) for key, value in given.items() if key != "old_string"), certain="")


# Every place a push or a post publishes. The watcher saves from this list and
# the check reads from it, so no place can be read without being saved. wfctl's
# private folder, the scratch folder, and the transcripts aren't here, since
# none of them is meant for publication.
PUBLISHED = (
    _folder("the spec folder", "repo/specs"),
    _folder("the state folder", "state/wfctl"),
    Place("the tracker", left=lambda snapshot: _files(snapshot, "tracker")),
    Place("the repository", left=_repository),
    Place("the remote", left=_remote),
    Place("names the remote received", left=_received),
    Place("calls", sent=_posts),
    Place("refused commands", sent=_refused),
)


RUN_KEYS = ("commit", "model", "effort", "planned", "not_selected", "cannot_run", "summary")


class SavedRun:
    """The attempts one command planned, whether or not each one started."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        path = folder / "run.json"
        if not path.exists():
            raise AttemptError(f"{folder} has no run.json")
        self.record: dict[str, Any] = _complete(_json(path), str(path), RUN_KEYS)

    @classmethod
    def create(cls, folder: Path, record: Mapping[str, Any]) -> SavedRun:
        record = _complete(dict(record), "the run", RUN_KEYS)
        folder.mkdir(parents=True)
        _write_json(folder / "run.json", record)
        return cls(folder)

    @property
    def planned(self) -> list[Planned]:
        return [Planned(**row) for row in self.record["planned"]]

    def kept(self, planned: Planned) -> Mapping[str, Any] | None:
        """What the record says of an attempt that started. A run saved before
        #1432 says nothing."""
        found: Mapping[str, Any] | None = self.record.get("attempts", {}).get(f"{planned.name}/{planned.attempt}")
        return found

    def save_started(self, planned: Planned) -> None:
        """Written before the first session, so a run that's killed can't read
        as one that cost nothing."""
        self._keep(planned, {"started": datetime.now(timezone.utc).isoformat(timespec="seconds")})

    def save_not_stored(self, planned: Planned, reason: str, cost: float | None) -> None:
        self._keep(planned, {**(self.kept(planned) or {}), "reason": reason, "cost": cost})

    def _keep(self, planned: Planned, kept: Mapping[str, Any]) -> None:
        every = {**self.record.get("attempts", {}), f"{planned.name}/{planned.attempt}": kept}
        self.record["attempts"] = every
        _write_json(self.folder / "run.json", self.record)

    def folder_of(self, planned: Planned) -> Path:
        return self.folder / planned.name / str(planned.attempt)

    def attempt(self, planned: Planned) -> SavedAttempt | None:
        """The saved attempt, or None when it never started."""
        folder = self.folder_of(planned)
        return SavedAttempt(folder) if folder.exists() else None


def _listed(named: Mapping[str, Any], session: int) -> list[str] | None:
    """A session's records, or None if the list lacks one. A list that was
    removed starts again with the next message, so its first names are gone."""
    names = [name for own, name in named["records"] if own == session]
    whole = names and names == [f"starts-{session}-{message}.txt" for message in range(len(names))]
    return names if whole else None


def never_ran(call: ToolCall) -> bool:
    """Whether a shell command failed before it started. Claude Code words its
    refusals in many ways, and gives a command that ran and failed its exit code."""
    return shell_text(call.name, call.input) is not None and call.is_error and not (call.result or "").startswith("Exit code")


def _add_calls(
    found: dict[str, ToolCall], session: int, at: str, event: Mapping[str, Any],
    in_subagent: bool = False,
) -> None:
    message = event.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    for block in content if isinstance(content, list) else []:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_use" and block["id"] not in found:
            found[block["id"]] = ToolCall(
                session, at, block["id"], block["name"], block.get("input") or {}, None, False,
                in_subagent,
            )
        elif block.get("type") == "tool_result" and block.get("tool_use_id") in found:
            call = found[block["tool_use_id"]]
            found[call.id] = ToolCall(
                call.session, call.at, call.id, call.name, call.input,
                _text(block.get("content")), bool(block.get("is_error")), call.in_subagent,
                # A subagent's copy of the answer can come later, with no time.
                call.ended or at or None,
            )


def _text(content: Any) -> str:
    if isinstance(content, list):
        return "\n".join(str(part.get("text", "")) for part in content if isinstance(part, dict))
    return "" if content is None else str(content)


def _complete(
    record: dict[str, Any], where: str, keys: Sequence[str] = KEYS,
) -> dict[str, Any]:
    missing = [key for key in keys if key not in record]
    if missing:
        raise AttemptError(f"{where} doesn't say: {', '.join(missing)}")
    return record


def _json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise AttemptError(f"{path} can't be read: {error}") from error


def _write_json(path: Path, value: Any) -> None:
    partial = path.with_name(path.name + ".partial")
    partial.write_text(json.dumps(value, indent=1) + "\n", encoding="utf-8")
    partial.replace(path)


def _lines(path: Path, *, cut_off: bool = False) -> list[dict[str, Any]]:
    """The objects in a `.jsonl` file. With `cut_off`, a last line that ends
    partway is skipped, since a stopped session leaves one."""
    try:
        lines = [line for line in path.read_bytes().split(b"\n") if line.strip()]
    except OSError as error:
        raise AttemptError(f"{path} can't be read: {error}") from error
    rows = []
    for number, line in enumerate(lines, 1):
        try:
            rows.append(json.loads(line))
        except ValueError as error:
            if cut_off and number == len(lines):
                break
            raise AttemptError(f"{path} is broken at line {number}: {error}") from error
    return rows

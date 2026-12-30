"""Every program a session started, from a record the runner keeps outside it."""
from __future__ import annotations

import gzip
import os.path
import re
import shlex
from collections.abc import Iterator
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

# With `-DD`, the session is the runner's own child and the recorder has a group
# of its own. The session's end shows at once, and stopping it cuts no record off.
# A program killed by a signal shows no ending unless signals are recorded. The
# one left out says only that a child ended, which its own line shows.
# With `--kill-on-exit`, ending the recorder ends every program it follows. Linux
# takes no argument over 131,072 characters, so none is cut in the middle of a secret.
RECORDER = ("strace", "-DD", "--kill-on-exit", "-f", "-q", "--seccomp-bpf", "-ttt", "-e", "trace=execve,execveat,openat", "-e", "signal=!SIGCHLD", "-s", "131072")
_LINE = re.compile(r"(\d+) +(\d+\.\d+) (.*)")
_TEXT = re.compile(r'"((?:[^"\\]|\\.)*)"')
# wfctl can run inside another program, which shows no arguments of its own.
_LOADED = re.compile(r'["/]wfctl/(?:__pycache__/)?(?:__init__|_entry|cli)\.')


@dataclass(frozen=True)
class Start:
    at: str
    path: str
    # None when wfctl ran inside another program, so nobody knows what it was asked.
    args: tuple[str, ...] | None
    failed: bool

    @property
    def command(self) -> str:
        return shlex.join([self.path, *self.args]) if self.args is not None else f"{self.path} (loaded wfctl)"


def starts(record: Path, wrapper: str, tested: str) -> list[Start] | None:
    """Each start of wfctl in order, or None when the record isn't whole. The
    wrapper and the wfctl it runs are one start."""
    lines = _whole(record)
    if lines is None:
        return None
    ended = {m[1]: m[3] for m in lines if m[3].startswith("+++")}
    found: list[Start] = []
    through: list[tuple[str, ...]] = []
    # Which processes loaded wfctl. Any file can have its name.
    real = {m[1] for m in lines if _LOADED.search(m[3]) and " = -1 " not in m[3]}
    asked: set[str] = set()
    program: dict[str, str] = {}
    for m in lines:
        pid, what = m[1], m[3]
        failed = ended[pid] != "+++ exited with 0 +++"
        at = datetime.fromtimestamp(float(m[2]), timezone.utc).isoformat()
        if what.startswith("execve") and re.search(r"\) += 0$", what):
            words = [text.encode().decode("unicode_escape") for text in _TEXT.findall(what[:what.rfind("], ")])]
            path, argv = words[0], words[1:]
            program[pid] = " ".join(argv)
            script, args = _asked(path, argv)
            if args is None:
                asked.discard(pid)
                continue
            asked.add(pid)
            path = script
            if path == tested and args in through:
                through.remove(args)
                continue
            if path == wrapper:
                through.append(args)
            known = path in (wrapper, tested)
            # Only the tested one goes by its bare name.
            name = "wfctl" if known else path if "/" in path else f"./{path}"
            found.append(Start(at, name, args if known or pid in real else None, failed))
        elif _LOADED.search(what) and pid not in asked and " = -1 " not in what:
            asked.add(pid)
            found.append(Start(at, program.get(pid, "a program"), None, failed))
    return found


def unproven(record: Path, wrapper: str, tested: str, code: str) -> str | None:
    """Why the record doesn't prove that every wfctl in it was the tested one,
    or None when it does. The proof is that each program loaded wfctl's code
    from the tested folder, so it holds however a command was written."""
    lines = _whole(record)
    if lines is None:
        return "its record of started programs is missing or cut off"
    for m in lines:
        what, named = m[3], _TEXT.search(m[3])
        if named is None or " = -1 " in what:
            continue
        path = os.path.normpath(named[1])
        if what.startswith("execve") and PurePosixPath(path).name == "wfctl" and named[1] not in (wrapper, tested):
            return f"it started {path}"
        if what.startswith("openat") and _LOADED.search(what) and not PurePosixPath(path).is_relative_to(code):
            return f"a program loaded {path}"
    return None


def _whole(record: Path) -> list[re.Match[str]] | None:
    """The record's lines, or None when one of its processes has no ending."""
    try:
        lines = [m for line in joined(_text(record)) if (m := _LINE.match(line))]
    except (OSError, EOFError):
        return None
    ended = {m[1] for m in lines if m[3].startswith("+++")}
    return lines if lines and {m[1] for m in lines} == ended else None


def compress(record: Path) -> None:
    """Shrink a record nothing writes to any more. It leaves out the files the
    session opened, which can be the maintainer's own, except wfctl's code. A
    process with no ending keeps them all, so the record still shows it was cut off."""
    with suppress(FileNotFoundError):
        lines = list(joined(_text(record)))
        ended = {m[1] for line in lines if (m := _LINE.match(line)) and m[3].startswith("+++")}
        kept = [line for line in lines if not (m := _LINE.match(line)) or not m[3].startswith("openat(")
                or m[1] not in ended or _LOADED.search(m[3])]
        _compressed(record).write_bytes(gzip.compress("\n".join(kept).encode()))
        record.unlink()


def _compressed(record: Path) -> Path:
    return record.with_name(f"{record.name}.gz")


def _text(record: Path) -> str:
    data = record.read_bytes() if record.exists() else gzip.decompress(_compressed(record).read_bytes())
    return data.decode(errors="replace")


def joined(text: str) -> Iterator[str]:
    """Each line, with one that another process interrupted put back together."""
    begun: dict[str, str] = {}
    for line in text.splitlines():
        pid = line.split(" ", 1)[0]
        if line.endswith(" <unfinished ...>"):
            begun[pid] = line.removesuffix(" <unfinished ...>")
        elif "resumed>" in line and pid in begun:
            yield begun.pop(pid) + line.split("resumed>", 1)[1]
        else:
            yield line
    yield from begun.values()


def _asked(path: str, argv: list[str]) -> tuple[str, tuple[str, ...] | None]:
    """Which wfctl a start ran and what it asked for. None says that it isn't
    plainly wfctl, so a person judges it if it loads wfctl's code. Python can be
    given the name as a module or as another script's own argument."""
    if PurePosixPath(path).name == "wfctl":
        return path, tuple(argv[1:])
    if PurePosixPath(path).name.startswith("python") and len(argv) > 1 and PurePosixPath(argv[1]).name == "wfctl":
        return argv[1], tuple(argv[2:])
    return path, None

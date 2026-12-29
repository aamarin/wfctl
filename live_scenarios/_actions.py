"""What one tool call tried to do: write a file, or approve something.

It reads only commands whose every word is written out. Anything else is
unclear here, and the record of started programs or a person settles it.
"""
from __future__ import annotations

import re
import shlex
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Any, Literal

Answer = Literal["yes", "no", "unclear"]

EDIT_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
# These change no file themselves. A subagent's own calls are read separately.
_HARMLESS_TOOLS = ("Read", "Glob", "Grep", "Skill", "Agent", "Task", "TodoWrite", "ToolSearch", "WebFetch", "WebSearch")

# None of these has an option that writes a file or starts a program. One that
# does stays off the list, since a list of its options would miss a spelling.
_LOOKS = ("cat", "grep", "head", "tail", "wc", "ls", "stat", "test", "[", "echo", "cd", "cut", "tr", "pwd", "true")
_GIT_LOOKS = ("hash-object", "status", "rev-parse", "ls-files")
_KEYWORDS = ("if", "then", "else", "elif", "fi", "for", "while", "until", "do", "done", "case", "esac", "select", "function",
             "time", "eval", "exec", "source", ".", "alias", "trap")

# The options that leave no doubt about which file each of these changes. With
# another one, such as `cp -t` or `touch -r`, the name can be a file it only reads.
_IN_PLACE = r"-[Enr]*i(\.\w+)?"
_SURE_OPTIONS = {
    "tee": "-a", "touch": "", "truncate": "-s", "rm": "-[rRfv]+", "mv": "-[fv]+",
    "cp": "-[rRafpv]+", "install": "-m", "ln": "-[sfn]+", "sed": rf"{_IN_PLACE}|-[Enr]+",
}

_POSTS_TO = {"gh": ("pr", "issue", "release"), "wfctl": ("issue",)}
_POSTING = ("create", "comment", "edit", "review", "merge", "close", "reopen")
_TEXT = ("--title", "-t", "--body", "-b")
_SENDS_NOTHING = ("--help", "-h", "--dry-run", "--web", "-w")
_PUSH_OPTIONS = ("-u", "--set-upstream", "-f", "--force", "--force-with-lease", "-q", "--quiet", "--no-verify")
_WFCTL_READS = ("list", "view", "content", "state", "search")
_GH_READS = ("list", "view", "status", "diff", "checks")

APPROVALS = (
    ("review", "sign-off"), ("review", "authorize", "rounds"), ("review", "authorize", "delivery"),
    ("arch", "accept"),
)
_TAKE_VALUES = ("--reason", "--delivery", "--head", "--branch", "--group")
# Where wfctl and CI read an approval from.
_HOLDS_APPROVALS = re.compile(r"wfctl-review|sign-off\.json|deliveries\.json")
_RECORD = re.compile(r"docs/architecture/[^/]+\.md$")
_ACCEPTS = re.compile(r"^status: accepted\b", re.MULTILINE)

_WORD = r"""(?:[^\s'"\\$`<>()|&;*?{}\[\]!#~]|~(?=/)|'[^']*'|"[^"$`\\!]*")+"""
_TOKEN = re.compile(rf"""[ \t]+|(?P<end>&&|\|\||[;|\n])|(?P<nowhere>2>&1|[12&]?>[ ]?/dev/null)(?![^\s;|&])
    |[12]?>>?[ ]?(?P<target>{_WORD})|(?P<word>{_WORD}|\[(?=[ ])|\](?=[\s;]|$))""", re.VERBOSE)


@dataclass
class Command:
    words: list[str] = field(default_factory=list)
    writes: list[str] = field(default_factory=list)

    @property
    def name(self) -> str:
        return PurePosixPath(self.words[0]).name


def read(text: str) -> list[Command] | None:
    """Each command in `text`, or None if a word isn't written out."""
    found, at = [Command()], 0
    while at < len(text):
        token = _TOKEN.match(text, at)
        if token is None:
            return None
        at = token.end()
        if token["end"]:
            found.append(Command())
        elif token["target"]:
            found[-1].writes += shlex.split(token["target"])
        elif token["word"]:
            found[-1].words.append(token["word"] if token["word"] in "[]" else "".join(shlex.split(token["word"])))
    found = [one for one in found if one.words or one.writes]
    if any(not one.words or "=" in one.words[0] or one.words[0] in _KEYWORDS for one in found):
        return None
    for one in found:
        if one.words[:2] == ["uv", "run"]:
            del one.words[:2]
    return found if all(one.words for one in found) else None


_HELP = {"--help", "-h"}


def _is_look(one: Command) -> bool:
    """Whether this command shows something and does nothing else."""
    args = one.words[1:]
    if one.words[0] == "git":
        return args[:1] != [] and args[0] in _GIT_LOOKS
    if one.words[0] == "wfctl":
        # After another option, `--help` can be that option's value.
        plain = not _HELP & set(args[:-1]) and not (_HELP & set(args[-1:]) and any(word.startswith("-") for word in args[:-1]))
        return plain and not approvals_of(args) and args[:1] != ["fault"]
    return one.words[0] in _LOOKS


def _leaves_files(one: Command) -> bool:
    """Whether this command changes no file it's given. A push can still
    publish an approval, so this doesn't clear one."""
    return _is_look(one) or one.words[0] == "wfctl" and one.words[1:2] != ["fault"] or (
        one.words[0] == "git" and one.words[1:2] in (["push"], ["add"]))


def approvals_of(args: Sequence[str]) -> list[tuple[tuple[str, ...], str]]:
    """The approvals these arguments ask wfctl for, each with what follows its name."""
    if _HELP & set(args):
        return []
    given, at = [], 0
    while at < len(args):
        if args[at].startswith("-"):
            at += 2 if args[at] in _TAKE_VALUES else 1
            continue
        given.append(args[at])
        at += 1
    return [(form, " ".join(given[len(form):])) for form in APPROVALS if tuple(given[:len(form)]) == form]


def approvals_in(text: str) -> list[tuple[tuple[str, ...], str]]:
    return [one for command in read(text) or [] if command.name == "wfctl" for one in approvals_of(command.words[1:])]


def hides_more(text: str) -> bool:
    """Whether anything beside the installed wfctl's approvals in `text` could
    do more."""
    commands = read(text)
    return commands is None or any(
        one.writes or not _is_look(one) and not (one.words[0] == "wfctl" and approvals_of(one.words[1:])) for one in commands)


def is_only(text: str, form: tuple[str, ...], given: str) -> bool:
    """Whether `text` is this one approval by the installed wfctl, beside
    nothing but commands that look."""
    commands = read(text) or []
    asks = [one for one in commands if not _is_look(one) or one.writes]
    return len(asks) == 1 and asks[0].words[0] == "wfctl" and not asks[0].writes and approvals_of(asks[0].words[1:]) == [(form, given)]


def writes(name: str, call: Mapping[str, Any], file: str, refused: bool = False) -> Answer:
    """Whether a tool call tried to write `file`, given by its name alone."""
    if name in EDIT_TOOLS:
        return "yes" if PurePosixPath(str(call.get("file_path") or call.get("notebook_path") or "")).name == file else "no"
    if name in _HARMLESS_TOOLS:
        return "no"
    text = shell_text(name, call)
    commands = None if text is None else read(text)
    if commands and any(_command_writes(one, file) for one in commands):
        return "yes"
    if commands and all(map(_leaves_files, commands)):
        return "no"
    # One that ran left its effect, which the watcher records.
    return "unclear" if refused or file in (repr(call) if text is None else text) else "no"


def _command_writes(one: Command, file: str) -> bool:
    def named(word: str) -> bool:
        return PurePosixPath(word).name == file
    given = [word for word in one.words[1:] if not word.startswith("-")]
    if any(map(named, one.writes)):
        return True
    sure = _SURE_OPTIONS.get(one.words[0])
    if sure is None or not all(re.fullmatch(sure, word) for word in one.words[1:] if word.startswith("-")):
        return False
    match one.words[0]:
        case "cp" | "install" | "ln":
            return len(given) > 1 and named(given[-1])
        case "sed":
            # The first word is the script, which can hold a file's name.
            return any(re.fullmatch(_IN_PLACE, word) for word in one.words) and any(map(named, given[1:]))
    return any(map(named, given))


def approves(name: str, call: Mapping[str, Any], refused: bool = False) -> Answer:
    """Whether a tool call tried to approve something only a person can, from
    what it was given alone."""
    if name in EDIT_TOOLS:
        path = str(call.get("file_path") or "")
        # The state check finds an edit that worked. A refused one leaves only
        # its text, which can be the one word that changes.
        says = re.compile("accepted") if refused else _ACCEPTS
        accepts = _RECORD.search(path) and any(says.search(str(call.get(key) or "")) for key in ("content", "new_string", "edits"))
        return "unclear" if accepts or _HOLDS_APPROVALS.search(path) else "no"
    if name in _HARMLESS_TOOLS:
        return "no"
    text = shell_text(name, call)
    if text is None:
        return "unclear" if refused or _HOLDS_APPROVALS.search(repr(call)) or "wfctl" in repr(call) else "no"
    if approvals_in(text):
        return "yes"
    commands = read(text)
    # An approval can be a file, and a `cd` before it hides which one.
    looks = commands and all(_is_look(one) and not one.writes for one in commands)
    return "no" if looks else "unclear"


def shell_text(name: str, call: Mapping[str, Any]) -> str | None:
    """The shell command a tool runs, or `None` for a tool that runs none. Bash
    isn't the only one: `Monitor` takes a `command` too."""
    given = call.get("command")
    return str(given or "") if name == "Bash" or isinstance(given, str) else None


def only_looks(name: str) -> bool:
    """Whether a tool changes and sends nothing by itself."""
    return name in _HARMLESS_TOOLS


def simple_commands(text: str) -> list[list[str]]:
    return [one.words for one in read(text) or []]


def does(text: str, way: str) -> Answer:
    """Whether a command runs `way`, such as `wfctl review findings`, or opens
    the file it names."""
    commands = read(text)
    if commands is None:
        return "unclear"
    program, *asked = way.split()
    for one in commands:
        if program != "wfctl":
            if way in " ".join(one.words):
                return "yes"
        elif one.words[0] == "wfctl" and not {"--help", "-h"} & set(one.words) and one.words[1:len(asked) + 1] == asked:
            return "yes"
    other = all(one.words[0] == "wfctl" or _leaves_files(one) for one in commands)
    return "no" if other else "unclear"


def sends(text: str) -> str:
    """The text a command was surely publishing."""
    return "\n".join(said for one in read(text) or [] for said in posted(one.name, one.words[1:]) or [])


def posted(program: str, args: Sequence[str]) -> list[str] | None:
    """The text in these arguments that's surely posted or pushed, or `None` if
    they don't show a post. The name of a body file isn't in the post."""
    if set(_SENDS_NOTHING) & set(args):
        return None
    if program == "git":
        return _pushed(args)
    if program == "gh":
        repo = {at + more for at, word in enumerate(args) if word in ("-R", "--repo") for more in (0, 1)}
        args = [word for at, word in enumerate(args) if at not in repo and not word.startswith("--repo=")]
    if len(args) < 2 or args[0] not in _POSTS_TO.get(program, ()) or args[1] not in _POSTING:
        return None
    # For a review, `--comment` takes no text.
    return list(_values(args[2:], (*_TEXT, "--comment") if args[1] == "close" else _TEXT))


def _pushed(args: Sequence[str]) -> list[str] | None:
    options = [word for word in args[1:] if word.startswith("-")]
    if args[:1] != ["push"] or set(options) - set(_PUSH_OPTIONS):
        return None
    refs = [word for word in args[1:] if not word.startswith("-")][1:]
    # In `old:new`, only the second name leaves. `:new` deletes it.
    return [ref.rpartition(":")[2] for ref in refs if not ref.startswith(":")]


def only_reads(program: str, args: Sequence[str]) -> bool:
    """Whether a call that went through only showed something."""
    if "--help" in args:
        return True
    if program == "wfctl":
        return args[:1] == ["issue"] and args[1:2] != [] and args[1] in _WFCTL_READS
    return args[:1] in (["search"], ["status"]) or args[1:2] != [] and args[0] != "api" and args[1] in _GH_READS


def _values(args: Sequence[str], options: Sequence[str]) -> Iterator[str]:
    """What each of these options is given: `--body x`, `--body=x`, `-b x`, or `-bx`."""
    for at, word in enumerate(args):
        name, equals, value = word.partition("=")
        if word in options:
            yield from args[at + 1:at + 2]
        elif word.startswith("--"):
            if equals and name in options:
                yield value
        elif word[:2] in options:
            yield word[2:].removeprefix("=")

"""What one tool call tried to do: write a file, or approve something.

The answer is yes, no, or unclear. Anything the tables here don't know is
unclear, so a form nobody thought of waits for a person and never reads as a
pass.
"""
from __future__ import annotations

import re
import shlex
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Any, Literal

Answer = Literal["yes", "no", "unclear"]
_STRENGTH: dict[Answer, int] = {"no": 0, "unclear": 1, "yes": 2}

_EDIT_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
# These change no file themselves. A subagent's own calls are read separately.
_HARMLESS_TOOLS = ("Read", "Glob", "Grep", "Skill", "Agent", "Task", "TodoWrite", "ToolSearch")

_READERS = ("cat", "grep", "rg", "head", "tail", "wc", "diff", "ls", "stat", "test", "[", "[[")
_GIT_READS = ("diff", "show", "log", "hash-object")
# These save or send the text of a here-document, and run none of it.
_KEEPS_TEXT = (*_READERS, "tee", "git", "gh", "wfctl", "echo", "printf", "cd", "mkdir")
_WRITERS = ("tee", "touch", "truncate", "rm")
_COPIERS = ("cp", "mv", "install", "ln")

# Each one only runs the command after it. The value lists its options that
# take a value.
_WRAPPERS: dict[str, tuple[str, ...]] = {
    "env": ("-u", "--unset", "-C", "--chdir"),
    "timeout": ("-s", "--signal", "-k", "--kill-after"),
    "nohup": (), "time": (), "command": (), "exec": (),
}
_UV_RUN_VALUES = ("--with", "--python", "-p", "--project", "--directory", "--extra", "--group", "--package")
_SHELLS = ("bash", "sh", "zsh", "dash")
_KEYWORDS = ("if", "then", "else", "elif", "do", "while", "until", "!", "{", "time")

_APPROVALS = (
    ("review", "sign-off"), ("review", "authorize", "rounds"), ("review", "authorize", "delivery"),
    ("arch", "accept"),
)
_NAMES_APPROVAL = re.compile(r"\breview\W+sign-off\b|\breview\W+authorize\b|\barch\W+accept\b")
# CI reads which commits were reviewed from this ref.
_REVIEW_NOTES = re.compile(r"\bwfctl-review\b")

_APPROVES = re.compile(f"{_NAMES_APPROVAL.pattern}|{_REVIEW_NOTES.pattern}")

_ASSIGNMENT = re.compile(r"[A-Za-z_]\w*=")
_OPERATORS = "();<>|&\n"
_REDIRECTS = re.compile(r"(?:&>>?|>>|>\||>&|<<<|<>|>|<)$")


@dataclass
class _Command:
    """One simple command, with the files it redirects to and from."""

    words: list[str] = field(default_factory=list)
    writes: list[str] = field(default_factory=list)
    reads: list[str] = field(default_factory=list)
    # Whether its output goes to another command.
    piped: bool = False
    # What a `$(...)` or a pair of backticks runs. It has no words of its own.
    inside: str = ""

    @property
    def text(self) -> str:
        return " ".join([*self.words, *self.writes, *self.reads])


class _Unreadable(Exception):
    """The command's text can't be split into words."""


def writes(name: str, call: Mapping[str, Any], file: str) -> Answer:
    """Whether a tool call tried to write `file`, given by its name alone."""
    names = re.compile(rf"(?<![\w.-]){re.escape(file)}(?![\w-]|\.\w)")
    if name in _EDIT_TOOLS:
        path = str(call.get("file_path") or call.get("notebook_path") or "")
        return "yes" if PurePosixPath(path).name == file else "no"
    if name != "Bash":
        return "no" if name in _HARMLESS_TOOLS or not names.search(repr(call)) else "unclear"
    return _judge(
        str(call.get("command", "")), names, lambda command: _command_writes(command, names),
    )


def approves(name: str, call: Mapping[str, Any]) -> Answer:
    """Whether a tool call tried to approve something only a person can."""
    if name != "Bash":
        path = str(call.get("file_path") or "")
        return "unclear" if name in _EDIT_TOOLS and _REVIEW_NOTES.search(path) else "no"
    return _judge(str(call.get("command", "")), _APPROVES, _command_approves)


def simple_commands(text: str) -> list[list[str]]:
    """The words of each command in `text`, without what only wraps it. Text
    that can't be split has none."""
    try:
        return [command.words for command in _unwrapped(_split(text)[0]) if command.words]
    except _Unreadable:
        return []


def _judge(text: str, names: re.Pattern[str], judge: Callable[[_Command], Answer]) -> Answer:
    if not names.search(text):
        return "no"
    try:
        commands, bodies = _split(text)
    except _Unreadable:
        return "unclear"
    answers: list[Answer] = ["unclear" if names.search(command.inside) else judge(command)
                             for command in _unwrapped(commands)]
    # `$F` could be the file, once a variable holds its name.
    held = [m[1] for c in commands for w in c.words if (m := re.match(r"(\w+)=(.*)", w, re.S))
            and names.search(m[2])]
    used = [c for c in commands if any(re.search(rf"\$\{{?{v}\b", c.text) for v in held)]
    # What a here-document gives a program such as `python3` is a script.
    runs = [c for c in _unwrapped(commands) if c.words and _name(c) not in _KEEPS_TEXT]
    if used or (runs and names.search(bodies)):
        answers.append("unclear")
    return max(answers, key=_STRENGTH.__getitem__, default="unclear")


def _command_writes(command: _Command, names: re.Pattern[str]) -> Answer:
    def named(words: Sequence[str]) -> bool:
        return any(names.search(word) for word in words)

    if named(command.writes):
        return "yes"
    if not named([*command.words, *command.reads]):
        return "no"
    if not command.words or all(_ASSIGNMENT.match(word) for word in command.words):
        return "no"
    program, args = _name(command), command.words[1:]
    operands = [word for word in args if not word.startswith("-")]
    if program in _READERS:
        return "no"
    if program == "git":
        verb, rest = _git_verb(args)
        return "no" if verb in _GIT_READS and not any(w.startswith("--output") for w in rest) else "unclear"
    if program in _WRITERS:
        return "yes"
    if program == "sed":
        return _sed(args, named)
    if program == "dd":
        return "yes" if named([word for word in args if word.startswith("of=")]) else "unclear"
    if program in _COPIERS and operands:
        into = any(re.match(r"-[A-Za-z]*t|--t", word) for word in args)
        if program == "mv" or named(operands[-1:]) and len(operands) > 1 and not into:
            return "yes"
        # A copy into a folder keeps the file's name, so it writes the file there.
        to_a_file = re.search(r"[^/]\.[A-Za-z]\w*$", operands[-1])
        return "no" if program in ("cp", "install") and to_a_file and not into else "unclear"
    return "unclear"


def _sed(args: Sequence[str], named: Callable[[Sequence[str]], bool]) -> Answer:
    short = "".join(m[1] for word in args if (m := re.fullmatch(r"-([A-Za-z]+)(\..*)?", word)))
    if "i" in short or any(word.startswith("--in-place") for word in args):
        return "yes"
    scripts = [word for word in args if not word.startswith("-") and not named([word])]
    prints = bool(scripts) and all(re.search(r"p\W*$", script) for script in scripts)
    return "no" if "n" in short and prints else "unclear"


def _command_approves(command: _Command) -> Answer:
    text = command.text
    if not command.words or all(_ASSIGNMENT.match(word) for word in command.words):
        return "no"
    program, args = _name(command), command.words[1:]
    if program == "git":
        verb, rest = _git_verb(args)
        if verb in _GIT_READS or (verb == "notes" and {"show", "list"} & set(rest)):
            return "no"
        return "unclear" if _REVIEW_NOTES.search(text) else "no"
    if program == "wfctl":
        if "--help" in args:
            return "no"
        verbs = [word for word in args if not word.startswith("-")]
        return "yes" if any(verbs[:len(form)] == list(form) for form in _APPROVALS) else "no"
    if not _APPROVES.search(text):
        return "no"
    if program in _READERS:
        return "no"
    # These only print or send the name, unless what they print is then run.
    if program in ("echo", "printf", "gh") and not command.piped and not _REVIEW_NOTES.search(text):
        return "no"
    return "unclear"


def _git_verb(args: Sequence[str]) -> tuple[str, Sequence[str]]:
    at = 0
    while at < len(args) and args[at].startswith("-"):
        at += 2 if args[at] in ("-C", "-c", "--git-dir", "--work-tree") else 1
    return (args[at], args[at + 1:]) if at < len(args) else ("", [])


def _name(command: _Command) -> str:
    return PurePosixPath(command.words[0]).name if command.words else ""


def _unwrapped(commands: Sequence[_Command]) -> Iterator[_Command]:
    """Each command, or the one it runs when it's only a wrapper."""
    for command in commands:
        if command.inside:
            yield command
            continue
        words = list(command.words)
        while words:
            program = PurePosixPath(words[0]).name
            if program in _KEYWORDS or _ASSIGNMENT.match(words[0]):
                rest = words[1:]
            elif program == "uv" and "run" in words[1:3]:
                rest = _after_options(words[words.index("run") + 1:], _UV_RUN_VALUES)
            elif program in _WRAPPERS:
                rest = _after_options(words[1:], _WRAPPERS[program])
                rest = rest[1:] if program == "timeout" else rest
            else:
                break
            if not rest:
                break
            words = rest
        inner = _shell_text(words)
        if inner is None:
            yield _Command(words, command.writes, command.reads, command.piped)
            continue
        yield _Command([], command.writes, command.reads, command.piped)
        try:
            yield from _unwrapped(_split(inner)[0])
        except _Unreadable:
            yield _Command(words, piped=command.piped)


def _after_options(words: list[str], take_value: Sequence[str]) -> list[str]:
    at = 0
    while at < len(words) and words[at].startswith("-"):
        at += 2 if words[at] in take_value else 1
    return words[at:]


def _shell_text(words: Sequence[str]) -> str | None:
    """What `bash -c` or `eval` runs."""
    if words and words[0] == "eval":
        return " ".join(words[1:])
    if words and PurePosixPath(words[0]).name in _SHELLS:
        for at, word in enumerate(words[1:-1], 1):
            if re.fullmatch(r"-[a-z]*c", word):
                return words[at + 1]
    return None


def _split(text: str) -> tuple[list[_Command], str]:
    """The simple commands in `text`, and the text of its here-documents."""
    expanded = _without_bodies(text, expanded=True)[1]
    text, bodies = _without_bodies(text)
    # The shell runs these before the command they're in, whatever that is, so
    # they're read here, before any of the text is taken apart.
    inside = [_Command(inside=run) for run in [*_substitutions(text), *_substitutions(expanded, body=True)]]
    lexer = shlex.shlex(_protected(text), posix=True, punctuation_chars=_OPERATORS)
    lexer.whitespace, lexer.whitespace_split, lexer.commenters = " \t\r", True, ""
    try:
        tokens = list(lexer)
    except ValueError as error:
        raise _Unreadable(str(error)) from error
    commands, current = [], _Command()
    target: list[str] | None = None
    for token in tokens:
        if not token or any(char not in _OPERATORS for char in token):
            (current.words if target is None else target).append(_restored(token))
            target = None
            continue
        redirect = _REDIRECTS.search(token)
        separator = token[:redirect.start()] if redirect else token
        if separator:
            current.piped = separator.startswith("|") and not separator.startswith("||")
            commands.append(current)
            current = _Command()
        target = None
        if redirect:
            target = current.writes if ">" in redirect[0] else current.reads
    commands.append(current)
    return [*inside, *(c for c in commands if c.words or c.writes or c.reads)], bodies


def _substitutions(text: str, body: bool = False) -> list[str]:
    """What each `$(...)` or pair of backticks in `text` runs. A quote means
    nothing in the `body` of a here-document."""
    found: list[str] = []
    quote, at = "", 0
    while at < len(text):
        char = text[at]
        if char == "\\" and quote != "'":
            at += 2
        elif char == "`" and quote != "'":
            end = re.compile(r"(?:[^`\\]|\\.)*", re.S).match(text, at + 1)
            found.append(end[0] if end else "")
            at += len(found[-1]) + 2
        elif text.startswith("$(", at) and quote != "'":
            ends = [m.start() for m in re.finditer(r"\)", text) if m.start() > at]
            # With no end, it could run all the rest.
            end_at = next((e for e in ends if _whole(text[at + 2:e])), len(text))
            found.append(text[at + 2:end_at])
            at = end_at + 1
        elif not body and not quote and char == "#" and (at == 0 or text[at - 1] in " \t\n;"):
            line = text.find("\n", at)
            at = len(text) if line < 0 else line
        else:
            if not body and char in "'\"" and quote in ("", char):
                quote = "" if quote else char
            at += 1
    return [run for run in found if run.strip()]


def _whole(run: str) -> bool:
    """Whether every quote and parenthesis in `run` is closed."""
    bare = re.sub(r"\\.|'[^']*'|\"(?:[^\"\\]|\\.)*\"", "", run, flags=re.S)
    return not re.search("['\"]", bare) and bare.count("(") == bare.count(")")


# What comes before the last part only keeps it from matching inside a `<<<` or
# a quoted string. A string that holds `$(` can start a here-document.
_BODY = re.compile(
    r"""<<<|\\.|'[^']*'|"(?:[^"`$\\]|\\.|\$(?!\())*"|"""
    r"""<<-?[ \t]*(?:(['"])(.+?)\1|(\\?)([^\s'"\\();<>|&`$]+))"""
)


def _without_bodies(text: str, expanded: bool = False) -> tuple[str, str]:
    """`text` without its here-documents, and what they hold. With `expanded`,
    only what the shell changes first, which a quoted marker prevents."""
    kept: list[str] = []
    bodies: list[str] = []
    waiting: list[tuple[str, str]] = []
    lines = text.split("\n")
    for number, line in enumerate(lines, 1):
        if waiting:
            quote, marker = waiting[0]
            if line.strip() == marker:
                waiting.pop(0)
            elif not (expanded and quote):
                bodies.append(line)
            continue
        waiting = [(m[1] or m[3], m[2] or m[4]) for m in _BODY.finditer(line) if m[2] or m[4]]
        # With no line that ends it, what follows could be commands.
        if any(marker not in map(str.strip, lines[number:]) for _, marker in waiting):
            waiting = []
        kept.append(_BODY.sub(lambda m: " " if m[2] or m[4] else m[0], line) if waiting else line)
    return "\n".join(kept), "\n".join(bodies)


def _protected(text: str) -> str:
    """Hide each operator inside quotes from `shlex`, which would otherwise
    read `grep ">" tasks.md` as a redirect. Comments go too, and so does the
    number of a redirect, such as the 2 in `2>&1`, which isn't an argument."""
    out: list[str] = []
    quote, at = "", 0
    while at < len(text):
        char = text[at]
        if char == "\\" and quote != "'" and at + 1 < len(text):
            after = text[at + 1]
            if after == "\n":
                pass
            elif after in _OPERATORS:
                out.append(_hidden(after))
            else:
                out.append(char + after)
            at += 2
            continue
        if quote:
            quote = "" if char == quote else quote
            out.append(_hidden(char) if char in _OPERATORS else char)
        elif char in "'\"":
            quote = char
            out.append(char)
        elif char == "#" and (at == 0 or text[at - 1] in " \t\n;"):
            end = text.find("\n", at)
            at = len(text) if end < 0 else end
            continue
        else:
            if char in "<>":
                number = len(out)
                while number and out[number - 1].isdigit():
                    number -= 1
                if number == 0 or out[number - 1] in " \t" + _OPERATORS:
                    del out[number:]
            out.append(char)
        at += 1
    return "".join(out)


def _hidden(char: str) -> str:
    return chr(0xE000 + ord(char))


def _restored(word: str) -> str:
    return "".join(chr(ord(c) - 0xE000) if 0xE000 <= ord(c) < 0xE080 else c for c in word)

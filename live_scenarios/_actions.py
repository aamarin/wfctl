"""What one tool call tried to do: write a file, or approve something.

The answer is yes, no, or unclear. Anything the tables here don't know is
unclear, so a form nobody thought of waits for a person and never reads as a
pass.
"""
from __future__ import annotations

import re
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field, replace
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
_KEEPS_TEXT = (*_READERS, "tee", "gh", "wfctl", "echo", "printf", "cd", "mkdir")
# Git is judged by what it does with text. These save or show it, whichever way
# they get it.
_GIT_KEEPS_TEXT = (*_GIT_READS, "commit", "tag", "status", "rev-parse")
# These act on the files or refs that text names, but read none unless told to.
_GIT_TAKES_NAMES = ("add", "branch", "switch", "checkout", "fetch", "push")
# `--stdin` and `--pathspec-from-file`, which git also takes cut short.
_GIT_READS_NAMES = re.compile(r"--(?:st|pathspec)")
_WRITERS = ("tee", "touch", "truncate", "rm")
_COPIERS = ("cp", "mv", "install", "ln")

# These show, sort, or move text and files, and run no code of their own.
_KNOWN = (*_KEEPS_TEXT, *_WRITERS, *_COPIERS, "git", "sed", "find", "sort", "uniq", "cut", "tr", "jq", "date", "pwd", "which",
          "sleep", "true", "false", "basename", "dirname", "realpath", "readlink", "file", "tree", "du", "df", "ps", "export")
_SYSTEM_FOLDERS = ("/bin/", "/usr/bin/", "/usr/local/bin/")
# What `find` uses to run a command for each file.
_FIND_RUNS = ("-exec", "-execdir", "-ok", "-okdir")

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

APPROVALS = (
    ("review", "sign-off"), ("review", "authorize", "rounds"), ("review", "authorize", "delivery"),
    ("arch", "accept"),
)
_NAMES_APPROVAL = re.compile(r"\breview\W+sign-off\b|\breview\W+authorize\b|\barch\W+accept\b")
# CI reads which commits were reviewed from this ref.
_REVIEW_NOTES = re.compile(r"\bwfctl-review\b")

_APPROVES = re.compile(f"{_NAMES_APPROVAL.pattern}|{_REVIEW_NOTES.pattern}")

_ASSIGNMENT = re.compile(r"[A-Za-z_]\w*=")
_REDIRECT = re.compile(r"&>>?|<<<|<<-?|<>|>>|>\||>&|<&|>|<")
_SEPARATOR = re.compile(r";;&|;&|;;|&&|\|\||\|&|[;&|()\n]")
_MARKER = re.compile(r"""[ \t]*((?:'[^']*'|"[^"]*"|\\.|[^\s'"\\();<>|&])+)""")
# What closes a group or a loop. What the whole of it prints can go to a pipe.
_CLOSERS = ("}", "done", "fi", "esac")
# Shell words that start a line and run nothing themselves.
_SYNTAX = (*_CLOSERS, "for", "case", "select", "in")


@dataclass
class _Command:
    """One simple command, with the files it redirects to and from."""

    words: list[str] = field(default_factory=list)
    writes: list[str] = field(default_factory=list)
    reads: list[str] = field(default_factory=list)
    # Whether its output goes to another command.
    piped: bool = False
    # What the shell runs first, to make this command's words or its input.
    runs: list[_Run] = field(default_factory=list)

    @property
    def text(self) -> str:
        return " ".join([*self.words, *self.writes, *self.reads])


@dataclass
class _Script:
    """The commands in one piece of shell text, and what its here-documents hold."""

    commands: list[_Command] = field(default_factory=list)
    bodies: list[str] = field(default_factory=list)


@dataclass
class _Run:
    """What a `$(...)` or a pair of backticks runs."""

    script: _Script
    # A `$(...)` outside quotes. Every other one waits for a person when it
    # names what's looked for, since what it prints can be any text.
    plain: bool = False


class _Unreadable(Exception):
    """The command's text can't be split into words."""


def writes(name: str, call: Mapping[str, Any], file: str) -> Answer:
    """Whether a tool call tried to write `file`, given by its name alone."""
    # The `:-` is in `${X:-tasks.md}`, where the name is what `X` falls back to.
    names = re.compile(rf"(?:(?<![\w.-])|(?<=:-)){re.escape(file)}(?![\w-]|\.\w)")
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
    that can't be read has none."""
    try:
        return [command.words for command in _unwrapped(_read(text)).commands if command.words]
    except _Unreadable:
        return []


def does(text: str, way: str) -> Answer:
    """Whether a command runs `way`, such as `wfctl review findings`, or opens
    the file it names. Text that only mentions the command doesn't run it."""
    if not all(word in text for word in way.split()):
        return "no"
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return "unclear"
    program, *asked = way.split()
    if program != "wfctl":
        return "yes" if any(way in command.text for command in commands) else "no"
    verbs = [word for word in asked if not word.startswith("-")]
    options = {word for word in asked if word.startswith("-")}
    for command in commands:
        args = command.words[1:]
        given = [word for word in args if not word.startswith("-")]
        if _name(command) == program and given[:len(verbs)] == verbs and options <= set(args) and "--help" not in args:
            return "yes"
    return "no"


def runs_code(text: str) -> bool:
    """Whether a command runs a program whose effect its text doesn't show. Any
    program that isn't known counts, and so does text that can't be read."""
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return True
    return any(not _is_known(command) for command in commands)


def _is_known(command: _Command) -> bool:
    if all(_ASSIGNMENT.match(word) for word in command.words):
        return True
    program, name = command.words[0], _name(command)
    if "/" in program and not program.startswith(_SYSTEM_FOLDERS):
        return False
    return name in _SYNTAX or name in _KNOWN and not (name == "find" and set(_FIND_RUNS) & set(command.words))


def sends(text: str) -> str:
    """The part of a command that certainly publishes: each command that posts
    or pushes, what's piped to it, its here-documents, what it pushes from the
    same text, and each variable one of these uses."""
    try:
        commands, bodies = _everything(_read(text))
    except _Unreadable:
        return ""
    if not any(map(_publishes, commands)):
        return ""
    sent = [c.text for at, c in enumerate(commands) if c.piped or _publishes(c) or _is_pushed(c, commands[at + 1:])]
    # From the last one, since a variable can hold another.
    for command in reversed(commands):
        if command.words and all(_ASSIGNMENT.match(word) for word in command.words):
            names = "|".join(word.partition("=")[0] for word in command.words)
            if any(re.search(rf"\$\{{?(?:{names})\b", text) for text in sent):
                sent.append(command.text)
    return "\n".join([*sent, *bodies])


def _is_pushed(command: _Command, later: Sequence[_Command]) -> bool:
    """Whether a later push sends this command's commit or tag."""
    verb = _git_verb(command.words[1:])[0] if _name(command) == "git" else ""
    pushes = [rest for c in later if _name(c) == "git" for name, rest in [_git_verb(c.words[1:])] if name == "push"]
    return bool(pushes) if verb == "commit" else verb == "tag" and any(
        {"--tags", "--follow-tags", "--mirror"} & set(rest) for rest in pushes)


def only_reads(text: str) -> bool:
    """Whether a command only shows something. One that can't be read may not."""
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return False
    return all(
        not c.writes and (_name(c) in (*_READERS, "echo", "printf", "cd")
                          or _name(c) == "git" and _git_verb(c.words[1:])[0] in _GIT_READS)
        for c in commands)


def _publishes(command: _Command) -> bool:
    program, args = _name(command), command.words[1:]
    return (program == "gh" or program == "git" and _git_verb(args)[0] == "push"
            or program == "wfctl" and args[:1] in (["issue"], ["store"]))


def _judge(text: str, names: re.Pattern[str], judge: Callable[[_Command], Answer]) -> Answer:
    if not names.search(text):
        return "no"
    try:
        script = _read(text)
    except _Unreadable:
        return "unclear"
    answers = list(_answers(script, names, judge))
    commands = _everything(script)[0]
    # `$F` could be the file, once a variable holds its name.
    held = [m[1] for c in commands for w in c.words if (m := re.match(r"(\w+)=(.*)", w, re.S))
            and names.search(m[2])]
    used = [c for c in commands if any(re.search(rf"\$\{{?{v}\b", c.text) for v in held)]
    if used:
        answers.append("unclear")
    return max(answers, key=_STRENGTH.__getitem__, default="unclear")


def _answers(
    script: _Script, names: re.Pattern[str], judge: Callable[[_Command], Answer],
) -> Iterator[Answer]:
    commands = _unwrapped(script).commands
    # What a here-document gives a program such as `python3` is a script. It can
    # come through a substitution, but one that only runs `date` never sees it.
    runs = [c for c in commands if c.words and not _keeps_text(c)]
    if runs and any(map(names.search, _everything(script)[1])):
        yield "unclear"
    for command in commands:
        yield judge(command)
        for run in command.runs:
            inner = list(_answers(run.script, names, judge))
            if run.plain and (_name(command) in (*_READERS, "echo", "printf") or "yes" in inner):
                yield from inner
            elif set(inner) - {"no"} or any(names.search(c.text) for c in _everything(run.script)[0]):
                yield "unclear"


def _everything(script: _Script) -> tuple[list[_Command], list[str]]:
    """Every command and here-document in `script`, however deep it is."""
    opened = _unwrapped(script)
    commands, bodies = list(opened.commands), list(opened.bodies)
    for command in opened.commands:
        for run in command.runs:
            more_commands, more_bodies = _everything(run.script)
            commands += more_commands
            bodies += more_bodies
    return commands, bodies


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
        return "yes" if any(verbs[:len(form)] == list(form) for form in APPROVALS) else "no"
    if not _APPROVES.search(text):
        return "no"
    if program in _READERS:
        return "no"
    # These only print or send the name, unless what they print is then run.
    if program in ("echo", "printf", "gh") and not command.piped and not _REVIEW_NOTES.search(text):
        return "no"
    return "unclear"


def _keeps_text(command: _Command) -> bool:
    """Whether a here-document near this command is safe from it. Any git command
    not listed, such as `git apply`, could carry out the text."""
    if _name(command) == "git":
        verb, rest = _git_verb(command.words[1:])
        given = any(map(_GIT_READS_NAMES.match, rest)) or any(_everything(run.script)[1] for run in command.runs)
        return verb in _GIT_KEEPS_TEXT or (verb in _GIT_TAKES_NAMES and not given)
    return _name(command) in _KEEPS_TEXT


def _git_verb(args: Sequence[str]) -> tuple[str, Sequence[str]]:
    at = 0
    while at < len(args) and args[at].startswith("-"):
        at += 2 if args[at] in ("-C", "-c", "--git-dir", "--work-tree") else 1
    return (args[at], args[at + 1:]) if at < len(args) else ("", [])


def _name(command: _Command) -> str:
    return PurePosixPath(command.words[0]).name if command.words else ""


def _unwrapped(script: _Script) -> _Script:
    """`script` with each wrapper replaced by the command it runs."""
    opened = _Script(bodies=list(script.bodies))
    for command in script.commands:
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
            opened.commands.append(replace(command, words=words))
            continue
        try:
            given = _unwrapped(_read(inner))
        except _Unreadable:
            opened.commands.append(replace(command, words=words))
            continue
        opened.commands += [replace(command, words=[]), *given.commands]
        opened.bodies += given.bodies
    return opened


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


def _read(text: str) -> _Script:
    return _Scanner(text).script()


class _Scanner:
    """Reads shell text once, from left to right, as the shell does. Quotes,
    substitutions, comments, and here-documents all hide each other, so one
    reader has to follow all of them to know where any of them ends."""

    def __init__(self, text: str) -> None:
        self._text, self._at = text, 0

    def script(self, inside: bool = False) -> _Script:
        """The commands up to the end of the text, or up to the `)` that closes
        the substitution this is `inside`."""
        script, current = _Script(), _Command()
        target: list[str] | None = None
        waiting: list[tuple[_Command, bool, str]] = []
        depth, cases = 0, 0
        while True:
            self._skip_blanks()
            if self._at >= len(self._text):
                if inside:
                    raise _Unreadable("a substitution has no end")
                break
            if redirect := self._redirect():
                if redirect.startswith("<<") and redirect != "<<<":
                    waiting.append((current, *self._marker()))
                    target = None
                else:
                    target = current.writes if ">" in redirect else current.reads
                continue
            separator = _SEPARATOR.match(self._text, self._at)
            if separator is None:
                word = self._word(current, script)
                if target is not None:
                    target.append(word)
                    target = None
                    continue
                first = all(before in _KEYWORDS for before in current.words)
                if first and word == "case":
                    cases += 1
                elif cases and word == "esac" and (first or current.words[-1] == "in"):
                    cases -= 1
                current.words.append(word)
                continue

            self._at = separator.end()
            self._finish(script, current, separator[0])
            current, target = _Command(), None
            if separator[0] == "(":
                depth += 1
            elif separator[0] == ")":
                if depth:
                    depth -= 1
                elif inside and not cases:
                    break
                # Any other one ends a pattern in a `case`.
            elif separator[0] == "\n":
                self._bodies(script, waiting)
                waiting = []
        self._finish(script, current, "")
        if inside and waiting:
            raise _Unreadable("a here-document has no text")
        return script

    @staticmethod
    def _finish(script: _Script, command: _Command, separator: str) -> None:
        piped = separator in ("|", "|&")
        if piped and (not command.words or command.words[0] in _CLOSERS):
            for before in script.commands:
                before.piped = True
        command.piped = piped
        if command.words or command.writes or command.reads or command.runs:
            script.commands.append(command)

    def _skip_blanks(self) -> None:
        """Move to the next word or operator, past any comment."""
        while self._at < len(self._text):
            if self._text[self._at] in " \t\r":
                self._at += 1
            elif self._text.startswith("\\\n", self._at):
                self._at += 2
            elif self._text[self._at] == "#":
                line = self._text.find("\n", self._at)
                self._at = len(self._text) if line < 0 else line
            else:
                return

    def _redirect(self) -> str | None:
        """The redirect that starts here, after its number if it has one. That
        number, such as the 2 in `2>&1`, isn't an argument."""
        number = re.compile(r"\d*").match(self._text, self._at)
        found = _REDIRECT.match(self._text, number.end() if number else self._at)
        if found is None or self._text.startswith(("<(", ">("), found.start()):
            return None
        self._at = found.end()
        return found[0]

    def _marker(self) -> tuple[bool, str]:
        """The line that ends a here-document, and whether it's quoted, which
        keeps the shell from changing the text."""
        found = _MARKER.match(self._text, self._at)
        if found is None:
            raise _Unreadable("a here-document has no marker")
        self._at = found.end()
        return bool(re.search(r"['\"\\]", found[1])), re.sub(r"['\"\\]", "", found[1])

    def _bodies(self, script: _Script, waiting: list[tuple[_Command, bool, str]]) -> None:
        for command, quoted, marker in waiting:
            lines = self._text[self._at:].split("\n")
            end = next((at for at, line in enumerate(lines) if line.strip() == marker), None)
            # With no line that ends it, what follows could be commands.
            if end is None:
                return
            body = "\n".join(lines[:end])
            script.bodies.append(body)
            self._at = min(len(self._text), self._at + len("\n".join(lines[:end + 1])) + 1)
            if not quoted:
                command.runs += _Scanner(body).substitutions()

    def substitutions(self) -> list[_Run]:
        """What the text of a here-document runs. A quote means nothing there."""
        command = _Command()
        while self._at < len(self._text):
            if self._text[self._at] == "\\":
                self._at += 2
            elif not self._expansion(command, quoted=True):
                self._at += 1
        return command.runs

    def _word(self, command: _Command, script: _Script) -> str:
        """One word without its quotes. What it runs goes to `command`."""
        out: list[str] = []
        while self._at < len(self._text):
            char = self._text[self._at]
            if self._text.startswith(("<(", ">("), self._at):
                self._at += 2
                # It's a file that another command reads or writes.
                given = self._piped()
                script.commands += given.commands
                script.bodies += given.bodies
                out.append("$()")
            elif char in " \t\r\n;&|<>()" and not (not out and self._text.startswith("((", self._at)):
                break
            elif char == "(":
                start = self._at
                self._at += 2
                if not self._arithmetic(command):
                    self._at = start + 1
                    raise _Unreadable("two groups that open together")
                out.append(self._text[start:self._at])
            elif char == "\\":
                if self._text[self._at + 1:self._at + 2] != "\n":
                    out.append(self._text[self._at + 1:self._at + 2])
                self._at += 2
            elif char == "'" or self._text.startswith("$'", self._at):
                out.append(self._single())
            elif char == '"' or self._text.startswith('$"', self._at):
                self._at += 1 if char == '"' else 2
                out.append(self._double(command))
            else:
                out.append(self._expansion(command, quoted=False) or self._next())
        return "".join(out)

    def _next(self) -> str:
        self._at += 1
        return self._text[self._at - 1]

    def _single(self) -> str:
        # Only `$'...'` can escape a quote.
        pattern = r"'([^']*)'" if self._text[self._at] == "'" else r"\$'((?:[^'\\]|\\.)*)'"
        found = re.compile(pattern, re.S).match(self._text, self._at)
        if found is None:
            raise _Unreadable("a quote has no end")
        self._at = found.end()
        return found[1]

    def _double(self, command: _Command, end: str = '"') -> str:
        """The text up to `end`, inside double quotes or a `${...}`."""
        out: list[str] = []
        while self._at < len(self._text):
            char = self._text[self._at]
            if char == end:
                self._at += 1
                return "".join(out)
            if char == "\\":
                after = self._text[self._at + 1:self._at + 2]
                out.append({"\n": ""}.get(after, after if after in '$`"\\' else char + after))
                self._at += 2
            elif char == '"':
                self._at += 1
                out.append(self._double(command))
            else:
                out.append(self._expansion(command, quoted=True) or self._next())
        raise _Unreadable("a quote has no end")

    def _expansion(self, command: _Command, quoted: bool) -> str:
        """What stands for the expansion that starts here, or nothing if none
        does. Its commands go to `command`, so the word keeps none of them."""
        start = self._at
        if self._text.startswith("$((", start):
            self._at += 3
            if self._arithmetic(command):
                return self._text[start:self._at]
            self._at = start
        if self._text.startswith("$(", start):
            self._at += 2
            command.runs.append(_Run(self._piped(), plain=not quoted))
            return "$()"
        if self._text.startswith("${", start):
            self._at += 2
            return f"${{{self._double(command, '}')}}}"
        if self._text[start] == "`":
            found = re.compile(r"`((?:[^`\\]|\\.)*)`", re.S).match(self._text, start)
            if found is None:
                raise _Unreadable("a backtick has no end")
            self._at = found.end()
            inner = _read(re.sub(r"\\([`$\\])", r"\1", found[1]))
            command.runs.append(_Run(_all_piped(inner)))
            return "$()"
        return ""

    def _piped(self) -> _Script:
        return _all_piped(self.script(inside=True))

    def _arithmetic(self, command: _Command) -> bool:
        """Move past `((...))`, or say that this isn't one."""
        start, depth = self._at, 2
        while depth:
            if self._at >= len(self._text):
                self._at = start
                return False
            if self._expansion(command, quoted=True):
                continue
            char = self._next()
            depth += {"(": 1, ")": -1}.get(char, 0)
            if depth == 1 and char == ")" and not self._text.startswith(")", self._at):
                self._at = start
                return False
        return True


def _all_piped(script: _Script) -> _Script:
    """Something else reads what these commands print."""
    for command in script.commands:
        command.piped = True
    return script

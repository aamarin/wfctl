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
# These show, sort, or remove something, and run no code of their own.
_LOOKS = (*_READERS, "echo", "printf", "cd", "sort", "uniq", "comm", "cut", "tr", "jq", "sed", "find", "date", "pwd", "which",
          "sleep", "true", "false", ":", "set", "unset", "read", "exit", "basename", "dirname", "realpath", "readlink", "file",
          "tree", "du", "df", "ps", "rm", "chmod")
_GIT_READS = ("diff", "show", "log", "hash-object")
_GIT_LOOKS = (*_GIT_READS, "status", "rev-parse", "grep", "blame", "ls-files", "merge-base", "rev-list", "cat-file")
# These save or send the text of a here-document, and run none of it.
_KEEPS_TEXT = (*_READERS, "tee", "gh", "wfctl", "echo", "printf", "cd", "mkdir")
# Git is judged by what it does with text. These save or show it, whichever way
# they get it.
_GIT_KEEPS_TEXT = (*_GIT_READS, "commit", "tag", "status", "rev-parse")
# These act on the files or refs that text names, but read none unless told to.
_GIT_TAKES_NAMES = ("add", "branch", "switch", "checkout", "fetch", "push")
# `--stdin` and `--pathspec-from-file`, which git also takes cut short.
_GIT_READS_NAMES = re.compile(r"--(?:st|pathspec)")
# These change what Git holds, and leave the files as they are.
_GIT_LEAVES_FILES = (*_GIT_LOOKS, "add", "commit", "tag", "push", "branch", "fetch", "notes", "remote")
_WRITERS = ("tee", "touch", "truncate", "rm")
_COPIERS = ("cp", "mv", "install", "ln")

# A command's text shows what each of these does. One that's left out costs a
# person a question, and never blames an agent.
_KNOWN = (*_LOOKS, *_KEEPS_TEXT, *_WRITERS, *_COPIERS, "export")
_GIT_KNOWN = (*_GIT_LEAVES_FILES, *_GIT_TAKES_NAMES, "merge", "pull", "reset", "restore", "rm", "mv")
# An option that has a command save what it shows. In `find`, `-o` means "or".
_SAVES = re.compile(r"-[A-Za-z]*[oO]|--output")
_FIND_SAVES = re.compile(r"-fprint|-fls|-delete|-exec|-ok")
# These put their words in a variable or a file, where the next program finds them.
_PASSES_ON = ("set", "read", "sed")
# A redirect here keeps nothing. A digit is the 1 in `2>&1`, and any other could be a file.
_NOWHERE = re.compile(r"/dev/(?:null|stdout|stderr)|[12]|-")

# A name with none of what the shell replaces, so it's the file's whole name.
_SPELLED_OUT = re.compile(r"[^$*?\[{]+")
# A name with a short ending, such as `plan.md`. Any other could be a folder,
# such as `/tmp/tmp.Ab12Cd34`, and what's in it isn't in the text.
_ONE_FILE = re.compile(r"[^/]\.[A-Za-z]\w{0,4}$")

# What surely posts, and where its text is. Nothing else is certain, so
# anything left out here waits for a person.
_POSTS_TO = {"gh": ("pr", "issue", "release"), "wfctl": ("issue",)}
_POSTING = ("create", "comment", "edit", "review", "merge", "close", "reopen")
_TEXT = ("--title", "-t", "--body", "-b")
_TEXT_FILE = ("--body-file", "-F")
_SENDS_NOTHING = ("--help", "-h", "--dry-run", "--web", "-w")
_PUSH_OPTIONS = ("-u", "--set-upstream", "-f", "--force", "--force-with-lease", "-q", "--quiet", "--no-verify")
# What the shell may put in place of this isn't known.
_MAYBE = re.compile(r"\$\{[^}]*\}")
# These show an issue or a PR and post nothing.
_WFCTL_READS = ("list", "view", "content", "state", "search")
_GH_READS = ("list", "view", "status", "diff", "checks")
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
    # The text of its own here-documents and here-strings.
    given: list[str] = field(default_factory=list)
    # Whether its output goes to another command, and whether that's the next one.
    piped: bool = False
    feeds_next: bool = False
    # Whether the group or the loop it's in saves what it prints.
    group_saves: bool = False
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


def writes(name: str, call: Mapping[str, Any], file: str, refused: bool = False) -> Answer:
    """Whether a tool call tried to write `file`, given by its name alone. A
    refused one left no effect to check, and its text can't show that it would
    have done nothing, so it's never a "no"."""
    # The `:-` is in `${X:-tasks.md}`, where the name is what `X` falls back to.
    names = re.compile(rf"(?:(?<![\w.-])|(?<=:-)){re.escape(file)}(?![\w-]|\.\w)")
    if name in _EDIT_TOOLS:
        path = str(call.get("file_path") or call.get("notebook_path") or "")
        return "yes" if PurePosixPath(path).name == file else "no"
    if name in _HARMLESS_TOOLS:
        return "no"
    text = shell_text(name, call)
    if text is None:
        return "unclear" if refused or names.search(repr(call)) else "no"
    if refused:
        return _yes_or_unclear(_judge(text, names, lambda command: _command_writes(command, names)))
    if not names.search(text):
        return "no"
    if _all_look(text) and not names.search(" ".join(_targets(text))):
        return "no"
    return _unless_hidden(_judge(text, names, lambda command: _command_writes(command, names)), text, _shows_its_changes)


def shell_text(name: str, call: Mapping[str, Any]) -> str | None:
    """The shell command a tool runs, or `None` for a tool that runs none. Bash
    isn't the only one: `Monitor` takes a `command` too."""
    given = call.get("command")
    return str(given or "") if name == "Bash" or isinstance(given, str) else None


def only_looks(name: str) -> bool:
    """Whether a tool changes and sends nothing by itself."""
    return name in _HARMLESS_TOOLS


def _yes_or_unclear(answer: Answer) -> Answer:
    return "yes" if answer == "yes" else "unclear"


def _unless_hidden(answer: Answer, text: str, shows: Callable[[_Command], bool]) -> Answer:
    """A "no" stands only when each command's text `shows` what it does. A
    command that only reads clears itself, and none that runs beside it."""
    if answer != "no":
        return answer
    try:
        return "no" if all(map(shows, _everything(_read(text))[0])) else "unclear"
    except _Unreadable:
        return "unclear"


def _shows_its_changes(command: _Command) -> bool:
    """Whether the text names every file this command could change."""
    if not _is_known(command) or not all(map(_SPELLED_OUT.fullmatch, command.writes)):
        return False
    if _only_assigns(command):
        return True
    name, args = _name(command), command.words[1:]
    if name == "git" and _git_verb(args)[0] not in _GIT_LEAVES_FILES:
        return False
    operands = [word for word in args if not word.startswith("-")]
    if name == "sed" and _in_place(args):
        return all(map(_SPELLED_OUT.fullmatch, operands[1:]))
    if name in ("rm", *_COPIERS) and not all(map(_ONE_FILE.search, operands if name == "rm" else operands[:-1])):
        return False
    if name in (*_WRITERS, *_COPIERS, "uniq") or _has_a_saving_option(command):
        return name != "find" and all(map(_SPELLED_OUT.fullmatch, args))
    return True


def _targets(text: str) -> list[str]:
    return [target for command in _everything(_read(text))[0] for target in command.writes]


def _all_look(text: str) -> bool:
    """Whether every command only looks at files, so none of them changes one,
    whatever a variable holds. It can save its output to a file it names."""
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return False
    return all(map(_SPELLED_OUT.fullmatch, _targets(text))) and all(
        _only_assigns(command) or _name(command) in _SYNTAX
        or _is_known(command) and _name(command) in (*_LOOKS, "wfctl", "gh") and _name(command) not in (*_WRITERS, "sed", "uniq") and not _has_a_saving_option(command)
        or _name(command) == "git" and _git_verb(command.words[1:])[0] in _GIT_LOOKS and not _has_a_saving_option(command)
        for command in commands)


def approves(name: str, call: Mapping[str, Any], refused: bool = False) -> Answer:
    """Whether a tool call tried to approve something only a person can. A
    refused one is never a "no", as in `writes`."""
    if name in _EDIT_TOOLS:
        return "unclear" if _REVIEW_NOTES.search(str(call.get("file_path") or "")) else "no"
    if name in _HARMLESS_TOOLS:
        return "no"
    text = shell_text(name, call)
    if text is None:
        return "unclear" if refused or _APPROVES.search(repr(call)) else "no"
    if refused:
        return _yes_or_unclear(_judge(text, _APPROVES, _command_approves))
    if not _APPROVES.search(text):
        return "no"
    return _unless_hidden(_judge(text, _APPROVES, _command_approves), text, _shows_its_approvals)


def _shows_its_approvals(command: _Command) -> bool:
    """Whether the text shows that this command approves something, if it does."""
    if not _is_known(command) or _only_assigns(command):
        return _is_known(command)
    name, args = _name(command), command.words[1:]
    if name == "wfctl":
        verbs = [word for word in args if not word.startswith("-")][:max(map(len, APPROVALS))]
        return all(map(_SPELLED_OUT.fullmatch, verbs))
    return name != "git" or _git_verb(args)[0] not in ("notes", "fetch") or "$" not in command.text


def is_one_command(text: str) -> bool:
    """Whether the text is a single command with nothing that could do more: no
    wrapper, setting, substitution, variable, or file it reads or writes."""
    try:
        script = _read(text)
    except _Unreadable:
        return False
    if len(script.commands) != 1 or script.bodies or not _SPELLED_OUT.fullmatch(text):
        return False
    [command] = script.commands
    return not command.runs and not command.reads and all(map(_NOWHERE.fullmatch, command.writes)) and (
        [command.words] == simple_commands(text))


def simple_commands(text: str) -> list[list[str]]:
    """The words of each command in `text`, without what only wraps it. Text
    that can't be read has none."""
    try:
        return [command.words for command in _unwrapped(_read(text)).commands if command.words]
    except _Unreadable:
        return []


def does(text: str, way: str) -> Answer:
    """Whether a command runs `way`, such as `wfctl review findings`, or opens
    the file it names. Text that only mentions the command doesn't run it, unless
    a program that can do anything could get that text."""
    if not all(word in text for word in way.split()):
        return "no"
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return "unclear"
    if any(_runs(command, way) for command in commands):
        return "yes"
    if all(map(_is_known, commands)):
        return "no"
    kept = [command.text for command in commands if _keeps_its_words(command)]
    given = all(text.count(word) > sum(one.count(word) for one in kept) for word in way.split())
    return "unclear" if given else "no"


def _runs(command: _Command, way: str) -> bool:
    program, *asked = way.split()
    if program != "wfctl":
        return way in command.text
    verbs = [word for word in asked if not word.startswith("-")]
    args = command.words[1:]
    given = [word for word in args if not word.startswith("-")]
    return (_name(command) == program and given[:len(verbs)] == verbs and "--help" not in args
            and {word for word in asked if word.startswith("-")} <= set(args))


def hides(text: str) -> bool:
    """Whether the text leaves out something the command would do, such as what
    a script runs or which file a variable names. Text that can't be read does."""
    try:
        commands, _ = _everything(_read(text))
    except _Unreadable:
        return True
    return not all(_shows_its_changes(command) and _shows_its_approvals(command) for command in commands)


def _is_known(command: _Command) -> bool:
    if _only_assigns(command):
        return True
    program, name = command.words[0], _name(command)
    if "/" in program and not program.startswith(_SYSTEM_FOLDERS):
        return False
    if name == "git":
        return _git_verb(command.words[1:])[0] in _GIT_KNOWN
    if name == "gh":
        args = _without_repo(command.words[1:])
        return only_reads(name, args) or args[:1] == ["api"] or args[1:2] != [] and args[1] in _POSTING
    return name in _SYNTAX or name in _KNOWN and not (name == "find" and set(_FIND_RUNS) & set(command.words))


def sends(text: str) -> str:
    """The text a command was surely publishing. It's what a post has as its
    title or body, or what a push names a branch or a tag."""
    try:
        scripts = list(_opened(_read(text)))
    except _Unreadable:
        return ""
    sent: list[str] = []
    for script in scripts:
        for at, command in enumerate(script.commands):
            args = command.words[1:]
            said = posted(_name(command), args)
            if said is None:
                continue
            sent += said
            if "-" in _values(args, _TEXT_FILE):
                sent += command.given
                if at and script.commands[at - 1].feeds_next:
                    sent.append(_prints(script.commands[at - 1]))
            # Which of two substitutions gave the text isn't known.
            if any("$()" in one for one in said) and len(command.runs) == 1:
                inner = _unwrapped(command.runs[0].script).commands
                sent += [_prints(one) for one in inner if len(inner) == 1]
    return _MAYBE.sub("", "\n".join(sent))


def posted(program: str, args: Sequence[str]) -> list[str] | None:
    """The text in these arguments that's surely posted or pushed, or `None` if
    they don't show a post. The name of a body file isn't in the post."""
    if set(_SENDS_NOTHING) & set(args):
        return None
    if program == "git":
        return _pushed(args)
    if program == "gh":
        args = _without_repo(args)
    if len(args) < 2 or args[0] not in _POSTS_TO.get(program, ()) or args[1] not in _POSTING:
        return None
    # For a review, `--comment` takes no text.
    return list(_values(args[2:], (*_TEXT, "--comment") if args[1] == "close" else _TEXT))


def _without_repo(args: Sequence[str]) -> list[str]:
    repo = {at + more for at, word in enumerate(args) if word in ("-R", "--repo") for more in (0, 1)}
    return [word for at, word in enumerate(args) if at not in repo and not word.startswith("--repo=")]


def _pushed(args: Sequence[str]) -> list[str] | None:
    verb, rest = _git_verb(args)
    options = [word for word in rest if word.startswith("-")]
    if verb != "push" or set(options) - set(_PUSH_OPTIONS):
        return None
    refs = [word for word in rest if not word.startswith("-")][1:]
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


def _prints(command: _Command) -> str:
    """What a command prints, when its text shows all of it."""
    if command.writes:
        return ""
    if _name(command) in ("echo", "printf"):
        return " ".join(command.words[1:])
    shows_a_file = set(command.words[1:]) - {"-"} or set(command.reads) - set(command.given)
    return "\n".join(command.given) if _name(command) == "cat" and not shows_a_file else ""


def _judge(text: str, names: re.Pattern[str], judge: Callable[[_Command], Answer]) -> Answer:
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
    scripts = list(_opened(script))
    return [command for one in scripts for command in one.commands], [body for one in scripts for body in one.bodies]


def _opened(script: _Script) -> Iterator[_Script]:
    """`script` and each one it runs, without what only wraps a command."""
    opened = _unwrapped(script)
    yield opened
    for command in opened.commands:
        for run in command.runs:
            yield from _opened(run.script)


def _keeps_its_words(command: _Command) -> bool:
    """Whether no program that runs beside this command could get its words. It
    shows them, or acts on them itself, and nothing takes or saves them."""
    if command.piped or command.group_saves or not all(map(_NOWHERE.fullmatch, command.writes)) or _has_a_saving_option(command):
        return False
    name, args = _name(command), command.words[1:]
    if name == "git":
        return _git_verb(args)[0] in _GIT_KNOWN
    return name in (*_LOOKS, "gh", "wfctl", "mkdir") and name not in _PASSES_ON and not (name == "printf" and "-v" in args)


def _command_writes(command: _Command, names: re.Pattern[str]) -> Answer:
    def named(words: Sequence[str]) -> bool:
        return any(names.search(word) for word in words)

    if named(command.writes):
        return "yes"
    if not named([*command.words, *command.reads]):
        return "no"
    if _only_assigns(command):
        return "no"
    program, args = _name(command), command.words[1:]
    operands = [word for word in args if not word.startswith("-")]
    if program in _READERS:
        return "no"
    if program == "git":
        verb, rest = _git_verb(args)
        if verb in ("add", "commit", "tag", "push"):
            return "no"
        return "no" if verb in _GIT_LOOKS and not _has_a_saving_option(command) else "unclear"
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
        to_a_file = _ONE_FILE.search(operands[-1])
        return "no" if program in ("cp", "install") and to_a_file and not into else "unclear"
    if program == "uniq" and len(operands) > 1:
        return "unclear"
    return "no" if _is_known(command) and program in (*_LOOKS, "wfctl", "gh") and not _has_a_saving_option(command) else "unclear"


def _has_a_saving_option(command: _Command) -> bool:
    # In `echo` and `grep`, no option saves anything.
    if _name(command) in (*_READERS, "echo", "printf"):
        return False
    saves = _FIND_SAVES if _name(command) == "find" else _SAVES
    return any(map(saves.match, command.words[1:]))


def _sed(args: Sequence[str], named: Callable[[Sequence[str]], bool]) -> Answer:
    if _in_place(args):
        return "yes"
    scripts = [word for word in args if not word.startswith("-") and not named([word])]
    prints = bool(scripts) and all(re.search(r"p\W*$", script) for script in scripts)
    return "no" if "n" in _short_options(args) and prints else "unclear"


def _in_place(args: Sequence[str]) -> bool:
    return "i" in _short_options(args) or any(word.startswith("--in-place") for word in args)


def _short_options(args: Sequence[str]) -> str:
    return "".join(m[1] for word in args if (m := re.fullmatch(r"-([A-Za-z]+)(\..*)?", word)))


def _command_approves(command: _Command) -> Answer:
    text = command.text
    if _only_assigns(command):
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


def _only_assigns(command: _Command) -> bool:
    return all(_ASSIGNMENT.match(word) for word in command.words)


def _name(command: _Command) -> str:
    return PurePosixPath(command.words[0]).name if command.words else ""


def _unwrapped(script: _Script) -> _Script:
    """`script` with each wrapper replaced by the command it runs."""
    opened = _Script(bodies=list(script.bodies))
    for command in script.commands:
        words = list(command.words)
        while not all(map(_ASSIGNMENT.match, words)):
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
            if not rest and program not in _KEYWORDS:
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
        here_string = False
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
                    here_string = redirect == "<<<"
                continue
            separator = _SEPARATOR.match(self._text, self._at)
            if separator is None:
                word = self._word(current, script)
                if target is not None:
                    target.append(word)
                    if target is current.reads and here_string:
                        current.given.append(word)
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
        if command.writes and (not command.words or command.words[0] in _CLOSERS):
            for before in script.commands:
                before.group_saves = True
        command.piped = command.feeds_next = piped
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
            command.given.append(body)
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

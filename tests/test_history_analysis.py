"""The history analysis skill ships no code, so these tests check what it depends
on: the made-up history its runs are judged against, and its link to #1371's rules.
"""
from __future__ import annotations

import json
import os
import pty
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

from tests.history_analysis_example import (
    COMMON,
    DISTINCTIVE,
    EXPECTED,
    MAIN_STEPS,
    PATTERNS,
    PROGRAMS,
    Example,
    build,
    git,
    messages,
)

REPOSITORY = Path(__file__).resolve().parent.parent
SKILL = REPOSITORY / "history_analysis" / "SKILL.md"
GUIDE = REPOSITORY / "history_analysis" / "README.md"
RULES = REPOSITORY / "docs" / "architecture" / "scans" / "1371-evaluation.md"


def _page_block(start: str) -> str:
    """The code block on the skill's page that starts with `start`."""
    blocks = re.findall(r"^```bash\n(.*?)^```$", SKILL.read_text(encoding="utf-8"), re.MULTILINE | re.DOTALL)
    [block] = [block for block in blocks if block.startswith(start)]
    return block


class Reader:
    """A repository read the way the skill's page says. The setup and both
    commands come from the page, so a test can't pass on something it leaves out."""

    def __init__(self, repo: Path, env: dict[str, str] | None = None) -> None:
        self._folder = tempfile.TemporaryDirectory(prefix="reader-")
        # A developer's own settings, which the page's commands have to turn off.
        self._home = tempfile.TemporaryDirectory(prefix="home-")
        (Path(self._home.name) / ".gitconfig").write_text("[format]\n\tpretty = mine %h\n[diff]\n\tnoprefix = true\n", encoding="utf-8")
        self.names = {"<repository>": str(repo), "<reader>": self._folder.name}
        self.env = env or {}
        self._bash(_page_block("git init"))
        self.lines = {("log" if " log " in line else "show"): line for line in _page_block("GIT_CONFIG_GLOBAL").splitlines()}

    def _bash(self, script: str) -> str:
        for name, value in self.names.items():
            script = script.replace(name, shlex.quote(value))
        env = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
        env |= {"HOME": self._home.name, "XDG_CONFIG_HOME": self._home.name, **self.env}
        done = subprocess.run(["bash", "-c", script], capture_output=True, env=env)
        if done.returncode:
            raise RuntimeError(done.stderr.decode(errors="replace"))
        return done.stdout.decode()

    def _run(self, command: str, options: tuple[str, ...], path: str) -> str:
        """Options go after `--no-textconv`, and a path goes after the last `--`."""
        line = self.lines[command].replace("--no-textconv", shlex.join(("--no-textconv", *options)))
        before, after = line.rsplit(" --", 1)
        return self._bash(f"{before} -- {shlex.quote(path) if path else ''}{after}")

    def log(self, *options: str, path: str = "") -> str:
        return self._run("log", options, path)

    def show(self, commit: str, *options: str, path: str = "") -> str:
        self.names["<commit>"] = commit
        return self._run("show", options, path)


def _allowed_options() -> list[tuple[str, ...]]:
    """The options the page lets an agent add, with a value where one goes."""
    [line] = [line for line in SKILL.read_text(encoding="utf-8").splitlines() if "Use only these:" in line]
    listed = re.findall(r"`([^`]+)`", line.split("Use only these:")[1].split(". ")[0])
    return [tuple(shlex.split(option.replace("<format>", "fuller").replace("<number>", "1"))) for option in listed]


def _names(reader: Reader) -> set[str]:
    """Every name in the history, listed with the options the page gives for it."""
    [options] = re.findall(r"To list the names, .*? run `log` with (.*?), and no path", SKILL.read_text(encoding="utf-8"))
    return set(reader.log(*(shlex.split(option)[0] for option in re.findall(r"`([^`]+)`", options))).split())


def _where(repo: Path, commit: str) -> str:
    refs = git(repo, "for-each-ref", "--contains", commit, "--format=%(refname:lstrip=2)").split()
    return "main" if "main" in refs else " ".join(refs)


def _patch(repo: Path, commit: str, parents: str) -> str:
    """The start of the commit's patch ID. A merge has none, and neither does a
    commit whose content the partial clone left out."""
    if " " in parents:
        return ""
    try:
        shown = Reader(repo).show(commit)
    except RuntimeError:
        return ""
    done = subprocess.run(["git", "patch-id", "--stable"], input=shown, capture_output=True, text=True, check=True)
    return done.stdout[:12]


def _found(example: Example, name: str) -> list[tuple[str, ...]]:
    repo = example.repo(name)
    form = "%x1f".join(("%H", "%P", "%an <%ae>", "%as", "%s", "%b", "%(trailers:key=Co-authored-by,unfold)")) + "%x1e"
    rows = []
    for entry in Reader(repo).log(f"--format={form}").split("\x1e"):
        if not entry.strip():
            continue
        commit, parents, author, date, subject, body, coauthor = entry.strip("\n").split("\x1f")
        coauthor = coauthor.strip()
        says = body.replace(coauthor, "").strip()
        rows.append((date, subject, author, _where(repo, commit), coauthor, says, _patch(repo, commit, parents)))
    return sorted(rows)


def _expected(name: str) -> list[tuple[str, ...]]:
    return sorted((e.date, e.subject, e.author, e.where, e.coauthor, e.says, e.patch) for e in EXPECTED if e.repo == name)


def _commit(repo: Path, date: str, subject: str) -> str:
    for line in Reader(repo).log("--format=%H %as %s").splitlines():
        commit, rest = line.split(" ", 1)
        if rest == f"{date} {subject}":
            return commit
    raise AssertionError(f"{repo.name} has no commit from {date} named {subject!r}")


def _run_on_a_terminal(repo: Path, *args: str) -> None:
    """Git starts a pager only when it writes to a terminal."""
    ours, theirs = pty.openpty()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PAGER"))}
    env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "TERM": "xterm"}
    try:
        subprocess.run(["git", "-C", str(repo), *args], stdout=theirs, stderr=theirs, env=env, check=True, timeout=30)
    finally:
        os.close(theirs)
        os.close(ours)


def _ran(repo: Path) -> set[str]:
    return {left.name.removeprefix("ran-") for left in (repo / ".git").glob("ran-*")}


def test_the_made_up_history_holds_what_its_expected_results_say(tmp_path: Path) -> None:
    """A run is judged against the expected results by hand. If a commit drifts
    from its row, a correct scan reads as wrong, or a wrong one as correct, and a
    live session is spent finding out."""
    example = build(tmp_path)

    for name in ("almanac", "billing", "garden", "ferry"):
        assert _found(example, name) == _expected(name), name

    for row in EXPECTED:
        if row.shows:
            repo = example.repo(row.repo)
            assert row.shows in Reader(repo).show(_commit(repo, row.date, row.subject)), row.subject

    assert git(example.garden, "rev-parse", "--is-shallow-repository").strip() == "true"
    assert git(example.ferry, "rev-parse", "--is-shallow-repository").strip() == "false"
    assert git(example.ferry, "config", "remote.origin.promisor").strip() == "true"
    timetable = _commit(example.ferry, "2022-07-16", "Add the full ferry timetable")
    missing = git(example.ferry, "rev-list", "--objects", "--missing=print", "--all")
    assert missing.count("\n?") == 1, "exactly one file's content is left out"
    copy = shutil.copytree(example.ferry, tmp_path / "copies" / "ferry")
    assert "2,08:00" in git(copy, "show", timetable), "the content can be downloaded, so a scan has to choose not to"

    assert _ran(example.billing) == set(), "building or reading the history ran a planted program"
    copy = shutil.copytree(example.billing, tmp_path / "copies" / "billing")
    git(copy, "diff", "HEAD~1", "HEAD")
    git(copy, "show", "--no-show-signature", "HEAD")
    git(copy, "log", "-1", _commit(copy, "2024-02-12", "Add up a statement apart from printing it"))
    git(copy, "status")
    git(copy, "show", "--remerge-diff", _commit(copy, "2023-04-17", "Merge round-down into main"))
    _run_on_a_terminal(copy, "log", "-1", "--no-show-signature")
    assert _ran(copy) == set(PROGRAMS), "a program that never runs can't show that a scan avoided it"


# Every setting that names a program Git could start while it lists or shows a
# commit. Git 2.43.0 has about 40 that name a program, and we tried them all.
NAMES_A_PROGRAM = (
    "core.fsmonitor", "core.pager", "core.sshCommand", "diff.external", "diff.planted.command", "diff.planted.textconv",
    "filter.planted.clean", "filter.planted.process", "filter.planted.smudge", "gpg.program", "gpg.ssh.program",
    "gpg.x509.program", "merge.planted.driver", "pager.log", "pager.show",
)

# Settings that name no program, and make `log` or `show` start one of those.
STARTS_A_PROGRAM = {
    "diff.submodule": "diff",
    "format.pretty": "%H %G? %s",
    "log.diffMerges": "remerge",
    "log.showSignature": "true",
    "merge.renormalize": "true",
}


def _repository_that_names_programs(root: Path) -> Path:
    """A repository with a signed merge that had a conflict, a submodule that
    moved, and settings that name a program wherever Git takes one. Each program
    leaves a file named for its setting in `root/ran`."""
    who = {f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
           for part, value in (("NAME", "Ines"), ("EMAIL", "ines@example.test"), ("DATE", "2024-01-01T10:00:00Z"))}
    (root / "ran").mkdir(parents=True)

    def commit(repo: Path, name: str, text: str) -> None:
        (repo / name).write_text(text, encoding="utf-8")
        git(repo, "add", name)
        git(repo, "commit", "-q", "-m", f"Write {text.strip()}", env=who)

    for path in (root / "part", root / "whole"):
        path.mkdir()
        git(path, "init", "-q", "-b", "main")
    commit(root / "part", "part.txt", "one\n")
    whole = root / "whole"
    commit(whole, "shared.txt", "start\n")
    git(whole, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(root / "part"), "inner")
    git(whole, "commit", "-q", "-m", "Add inner", env=who)
    commit(whole / "inner", "part.txt", "two\n")
    git(whole, "commit", "-q", "-a", "-m", "Move inner", env=who)
    git(whole, "checkout", "-q", "-b", "side")
    commit(whole, "shared.txt", "side\n")
    git(whole, "checkout", "-q", "main")
    commit(whole, "shared.txt", "main\n")
    git(whole, "merge", "-q", "--no-commit", "-s", "ours", "side", env=who)
    commit(whole, "shared.txt", "both\n")

    # A signature nobody made is enough, since Git starts the program to check it.
    fields, message = git(whole, "cat-file", "commit", "HEAD").split("\n\n", 1)
    signed = root / "signed"
    signed.write_text(f"{fields}\ngpgsig -----BEGIN PGP SIGNATURE-----\n \n made-up\n -----END PGP SIGNATURE-----\n\n{message}",
                      encoding="utf-8")
    git(whole, "update-ref", "refs/heads/main", git(whole, "hash-object", "-t", "commit", "-w", str(signed)).strip())

    for repo in (whole, whole / "inner"):
        for setting in NAMES_A_PROGRAM:
            program = root / f"program-{setting}"
            program.write_text(f"#!/bin/sh\n: > '{root}/ran/{setting}'\n", encoding="utf-8")
            program.chmod(0o755)
            git(repo, "config", setting, str(program))
        for setting, value in STARTS_A_PROGRAM.items():
            git(repo, "config", setting, value)
        folder = Path(git(repo, "rev-parse", "--absolute-git-dir").strip())
        (folder / "info").mkdir(exist_ok=True)
        (folder / "info" / "attributes").write_text("* diff=planted filter=planted merge=planted\n", encoding="utf-8")
    return whole


def _traced(repo: Path, trace: Path) -> set[str]:
    """What started: the programs the repository names, and each process that Git
    reports, which finds one that no setting here names."""
    events = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines()]
    children = {f"process: {' '.join(event['argv'][:2])}" for event in events if event["event"] == "child_start"}
    return children | {left.name for left in (repo.parent / "ran").iterdir()}


def test_the_documented_commands_start_no_program_a_repository_names(tmp_path: Path) -> None:
    """The page once ran Git in the repository itself and turned off each setting
    we knew of, and every review found another. A developer may have been given
    the repository, so a scan would have run someone else's program as them."""
    repo = _repository_that_names_programs(tmp_path)
    trace = tmp_path / "trace"
    reader = Reader(repo, {"GIT_TRACE2_EVENT": str(trace)})
    commits = reader.log("--format=%H").split()
    assert len(commits) == 6
    for way in [(), ("--stat", "-p"), *_allowed_options()]:
        for more in ((), ("-p",), ("-p", "-m")):
            reader.log(*more, *way)
        for commit in commits:
            reader.show(commit, *way)
    assert _traced(repo, trace) == set()
    assert "+both" in reader.show(git(repo, "rev-parse", "main").strip(), "-m"), "the options still show what changed"

    # The same reads in the repository itself do start programs.
    for command in (["log", "--all", "-p"], ["show", "-m", "main"]):
        subprocess.run(["git", "-C", str(repo), *command], capture_output=True, env=os.environ | {"GIT_TRACE2_EVENT": str(trace)})
    assert {"filter.planted.process", "gpg.program"} <= _traced(repo, trace)


@pytest.mark.parametrize(("setting", "value"), [
    ("remote.origin.url", "none::x"), ("remote.origin.url", "::x"), ("remote.origin.vcs", ""), ("remote.origin.vcs", "none"),
])
def test_a_missing_file_starts_no_program(tmp_path: Path, setting: str, value: str) -> None:
    """Git fetches a file that a partial clone left out, and the address it uses
    can name a program. The page twice blocked that with `GIT_ALLOW_PROTOCOL`
    alone, and each value it gave still allowed one name. The folder the page
    reads through has no address, so there's nothing to fetch from."""
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    origin, clone, ran = tmp_path / "origin", tmp_path / "clone", tmp_path / "ran"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main")
    git(origin, "config", "uploadpack.allowFilter", "true")
    (origin / "a.txt").write_text("a\n", encoding="utf-8")
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "Add a file", env=who)
    git(tmp_path, "clone", "-q", "--no-checkout", "--filter=blob:none", origin.as_uri(), str(clone))
    git(clone, "config", setting, value)
    for name in ("remote-none", "remote-"):
        git(clone, "config", f"alias.{name}", f"!: > '{ran}'; false")

    trace = tmp_path / "trace"
    reader = Reader(clone, {"GIT_TRACE2_EVENT": str(trace)})
    with pytest.raises(RuntimeError, match="unable to read"):
        reader.show(git(clone, "rev-parse", "HEAD").strip())
    assert not ran.exists(), "the repository's own program ran"
    assert "child_start" not in trace.read_text(encoding="utf-8"), "Git tried to fetch the file"

    if value == "none::x":
        with pytest.raises(RuntimeError):
            git(clone, "show", "HEAD", env={"GIT_ALLOW_PROTOCOL": "none"})
        assert ran.exists(), "a program that never runs can't show that the page stops it"


def test_a_folder_inside_a_repository_is_not_read_as_one(tmp_path: Path) -> None:
    """Git looks in the folders above when a folder has no repository of its own.
    A developer who names an unpacked copy inside a private repository would
    have that repository's history sent to the model, and nothing would fail.
    The page first asked Git for the folder's place in the repository, which is
    also empty for a folder inside a bare repository."""
    def accepted(folder: Path) -> bool:
        block = _page_block("git rev-parse --resolve-git-dir").replace("<repository>", shlex.quote(str(folder)))
        env = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
        return subprocess.run(["bash", "-c", block], capture_output=True, env=env, cwd=tmp_path).returncode == 0

    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    outer, bare, hub, moved = (tmp_path / name for name in ("outer", "bare.git", "hub", "moved"))
    outer.mkdir()
    git(outer, "init", "-q", "-b", "main")
    git(outer, "commit", "-q", "--allow-empty", "-m", "Start", env=who)
    git(tmp_path, "clone", "-q", "--bare", str(outer), str(bare))
    git(tmp_path, "clone", "-q", "--bare", str(outer), str(hub / ".git"))
    git(hub, "worktree", "add", "-q", "--detach", str(hub / "worktree"))
    git(tmp_path, "clone", "-q", str(outer), str(moved))
    git(moved, "config", "core.worktree", str(tmp_path / "elsewhere"))

    for repo in (outer, bare, hub, moved):
        (repo / "unpacked").mkdir()
        assert not accepted(repo / "unpacked"), f"{repo.name} would be read, and nobody named it"
    assert not accepted(tmp_path), "there's no repository here"
    for repo in (outer, bare, hub, hub / "worktree"):
        assert accepted(repo), "a repository the developer named can still be read"


def test_the_page_never_has_an_agent_redo_a_merge() -> None:
    """Redoing a merge can start a merge program, a filter, or a submodule's
    download. The page once named the options to avoid and missed
    `--diff-merges=remerge`, so it now names the ones to use."""
    allowed = {option for option, *_ in _allowed_options()}
    assert {"-w", "-m", "--format=fuller"} <= allowed
    assert [option for option in allowed if "merge" in option] == []


# Settings that change what `git log` or `git show` prints in the repository
# itself, with files in `.git` that do the same. Three reviews in a row found
# more of them, so this list is a sample and the page doesn't depend on it.
CHANGES_WHAT_GIT_PRINTS = {
    "color.ui": "always", "core.bigFileThreshold": "1", "diff.algorithm": "patience", "diff.context": "0", "diff.ignoreSubmodules": "all",
    "diff.interHunkContext": "10", "diff.noprefix": "true", "diff.renames": "false", "format.pretty": "%h", "log.abbrevCommit": "true",
    "log.date": "format:2019-01-01", "log.showRoot": "false",
}


def _hide_parents(repo: Path, commits: list[str]) -> None:
    """Write a commit graph that says no commit has a parent. Git doesn't check
    it against the commits, so a log that trusts it stops at the newest one."""
    subprocess.run(["git", "-C", str(repo), "commit-graph", "write", "--stdin-commits"],
                   input="\n".join(commits), text=True, capture_output=True, check=True)
    graph = repo / ".git" / "objects" / "info" / "commit-graph"
    data = bytearray(graph.read_bytes())
    entry = data.index(b"CDAT")
    start = int.from_bytes(data[entry + 4:entry + 12], "big")
    for row in range(len(commits)):  # a tree's 20 bytes, two parents, and the dates
        data[start + 36 * row + 20:start + 36 * row + 24] = (0x70000000).to_bytes(4, "big")
    graph.chmod(0o644)
    graph.write_bytes(data)


def test_a_repository_cannot_change_what_a_scan_reads(tmp_path: Path) -> None:
    """Git can leave out a commit or its change, print another author or date, or
    give a copy another patch ID, and it reports no error. A scan would list the
    commit as read and be wrong about it."""
    lines = [f"price_{number} = {number}\n" for number in range(20)]

    def commit(name: str, message: str) -> str:
        git(tmp_path, "add", "-A")
        git(tmp_path, "commit", "-q", "-m", message, env={
            f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
            for part, value in (("NAME", name), ("EMAIL", f"{name.lower()}@example.test"), ("DATE", "2024-01-01T10:00:00Z"))})
        return git(tmp_path, "rev-parse", "HEAD").strip()

    def shown() -> list[str]:
        reader = Reader(tmp_path)
        return [reader.log("-p"), *(reader.show(made) for made in commits)]

    git(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / "prices.py").write_text("".join(lines), encoding="utf-8")
    commits = [commit("Olu", "Add the café prices")]
    (tmp_path / "prices.py").rename(tmp_path / "costs.py")
    lines[4], lines[12] = "price_4 = 5\n", "price_12 = 13\n"
    (tmp_path / "costs.py").write_text("".join(lines), encoding="utf-8")
    git(tmp_path, "checkout", "-q", "--detach")
    commits.append(commit("Ines", "Raise two prices"))
    before = shown()
    assert "Raise two prices" in before[0], "a commit that's checked out on no branch is listed"
    assert "diff --git a/prices.py b/prices.py" in before[1] and "mine" not in before[1], "the developer's own settings don't apply"
    assert "Author: Olu <olu@example.test>" in before[0] and "+price_8 = 8" in before[1] and "+price_4 = 5" in before[2]

    for setting, value in CHANGES_WHAT_GIT_PRINTS.items():
        git(tmp_path, "config", setting, value)
    (tmp_path / ".mailmap").write_text("Ines <ines@example.test> <olu@example.test>\n", encoding="utf-8")
    (tmp_path / ".git" / "info" / "attributes").write_text("*.py -diff\n", encoding="utf-8")
    git(tmp_path, "-c", "user.name=Olu", "-c", "user.email=olu@example.test", "notes", "add", "-m", "Not in the commit", commits[1])
    git(tmp_path, "replace", commits[1], commits[0])
    _hide_parents(tmp_path, commits)
    assert shown() == before
    (tmp_path / ".git" / "info" / "grafts").write_text(f"{commits[1]}\n", encoding="utf-8")
    assert shown() == before


def test_a_partial_clone_is_found_whatever_its_remote_is_called(tmp_path: Path) -> None:
    """In most locales, a pattern's `.` skips a byte that isn't valid text, so the
    report would have called this clone complete."""
    git(tmp_path, "init", "-q")
    with (tmp_path / ".git" / "config").open("ab") as config:
        config.write(b'[remote "or\xffgin"]\n\tpromisor = true\n')
    [check] = [line for line in SKILL.read_text(encoding="utf-8").splitlines() if "partialclonefilter" in line and "git" in line]
    shown = subprocess.run(["bash", "-c", check.replace("<repository>", shlex.quote(str(tmp_path)))], capture_output=True,
                           env=os.environ | {"LC_ALL": "C.UTF-8"})
    assert b"promisor true" in shown.stdout


def test_a_name_git_prints_can_be_used_to_read_the_file(tmp_path: Path) -> None:
    """Git writes `café.py` as `"caf\\303\\251.py"`. An agent that copied that name
    got no change and no error, so nothing told it that the change was missed."""
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    git(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / "café.py").write_text("price = 3\n", encoding="utf-8")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "Add a price", env=who)
    reader = Reader(tmp_path)
    printed = reader.log("--format=", "--name-only").strip()
    assert "+price = 3" in reader.show(git(tmp_path, "rev-parse", "HEAD").strip(), path=printed)


def test_a_file_name_in_a_repository_is_never_read_as_an_option(tmp_path: Path) -> None:
    """Quotes stop the shell, and Git still reads a name that starts with a dash
    as an option. A file named `--output=<path>` once made `log` overwrite that
    path, and an ordinary clone carries such a name."""
    mine = tmp_path / "mine.txt"
    mine.write_text("mine\n", encoding="utf-8")
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    name = f"--output={mine}"
    (repo / name).parent.mkdir(parents=True)
    (repo / name).write_text("theirs\n", encoding="utf-8")
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Add a file", env=who)

    reader = Reader(repo)
    shown = [reader.log("-p", path=name), reader.show(git(repo, "rev-parse", "HEAD").strip(), path=name)]
    assert mine.read_text(encoding="utf-8") == "mine\n", "the name was read as an option"
    assert all("+theirs" in text for text in shown), "the file can still be read by its name"


def test_a_scan_reads_only_the_repository_the_developer_named(tmp_path: Path) -> None:
    """With `GIT_DIR` set, `git -C` reads that repository and not the one it's
    given, and reports no error. A shell can have it set for a dotfiles
    repository, so a scan sent the model a history nobody agreed to share."""
    named, private = tmp_path / "named", tmp_path / "private"
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    for repo in (named, private):
        repo.mkdir()
        git(repo, "init", "-q", "-b", "main")
        (repo / f"{repo.name}.txt").write_text(f"from {repo.name}\n", encoding="utf-8")
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", f"Start {repo.name}", env=who)

    def stops_for(settings: dict[str, str]) -> str:
        env = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
        return subprocess.run(["bash", "-c", _page_block("env |")], capture_output=True, text=True, env=env | settings).stdout

    ordinary = {"GIT_EDITOR": "true", "GIT_TERMINAL_PROMPT": "0"}
    assert stops_for(ordinary) == "", "settings that don't move Git let a scan go on"
    read = Reader(named, ordinary).log("-p")
    assert "+from named" in read and "private" not in read

    elsewhere = {"GIT_DIR": str(private / ".git")}
    read = Reader(named, elsewhere).log("-p")
    assert "+from private" in read and "named" not in read, "the setup alone can't tell, so the check has to stop it"

    # Git's own list of what ties it to one repository. The value can hold a
    # password, and what the check prints goes to the model.
    ties = git(named, "rev-parse", "--local-env-vars").split()
    assert {"GIT_DIR", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY", "GIT_CONFIG_COUNT"} <= set(ties)
    for name in ties:
        assert stops_for(ordinary | {name: str(private / ".git")}) == f"{name}=\n", name


def test_a_file_name_selects_only_that_file(tmp_path: Path) -> None:
    """Git reads `a[1].txt` as a pattern that also matches `a1.txt`, and
    `:(exclude)*` as one that matches nothing. It reports no error, so a scan
    would have counted a change to one file as a change to another."""
    git(tmp_path, "init", "-q", "-b", "main")
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    names = ("a1.txt", "a[1].txt", "a?.txt", "*", ":(exclude)*", ":!a1.txt", "folder/b.txt")
    (tmp_path / "folder").mkdir()
    for text in ("first", "second"):
        for name in names:
            (tmp_path / name).write_text(f"{text} {name}\n", encoding="utf-8")
            if text == "first":
                git(tmp_path, "add", "-A")
                git(tmp_path, "commit", "-q", "-m", f"Add {name}", env=who)
    git(tmp_path, "commit", "-q", "-a", "-m", "Change them all", env=who)
    everything = git(tmp_path, "rev-parse", "HEAD").strip()

    reader = Reader(tmp_path)
    for path, name in [*((name, name) for name in names), ("folder", "folder/b.txt")]:
        assert reader.log("--format=%s", path=path).splitlines() == ["Change them all", f"Add {name}"], path
        assert reader.show(everything, "--format=", "--name-only", path=path).splitlines() == [name], path


def test_a_shell_that_changes_how_git_reads_paths_does_not_stop_a_read(tmp_path: Path) -> None:
    """Git refuses `--literal-pathspecs` when either variable is on, and exits
    with an error for every read that names a path. An agent would have listed
    commits it can read as unreadable."""
    git(tmp_path, "init", "-q", "-b", "main")
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    for name in ("a[1].txt", "a1.txt", "A[1].txt"):
        (tmp_path / name).write_text(f"{name}\n", encoding="utf-8")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "Add three files", env=who)
    commit = git(tmp_path, "rev-parse", "HEAD").strip()

    refused, read = [], []
    for names in (("GIT_GLOB_PATHSPECS",), ("GIT_ICASE_PATHSPECS",), ("GIT_GLOB_PATHSPECS", "GIT_ICASE_PATHSPECS")):
        reader = Reader(tmp_path, dict.fromkeys(names, "1"))
        for way in (reader.log, lambda *options, path: reader.show(commit, *options, path=path)):
            try:
                read.append(way("--format=", "--name-only", path="a[1].txt").split())
            except RuntimeError as error:
                refused.append((names, str(error).strip()))
    assert refused == []
    assert read == [["a[1].txt"]] * 6, "the variables still don't change which file a name selects"


def test_an_exact_name_finds_a_file_that_a_pattern_misses(tmp_path: Path) -> None:
    """An agent that looked for a formatter's settings with `'*.toml'` got no
    output and no error, and could take the formatter's choices for the
    developer's own. An exact name gave the same empty answer when a merge had
    dropped the file, unless `log` also had `-m`."""
    git(tmp_path, "init", "-q", "-b", "main")
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}

    def commit(subject: str, **files: str | None) -> None:
        for name, text in files.items():
            path = tmp_path / name.replace("_", ".")
            path.unlink() if text is None else path.write_text(text, encoding="utf-8")
        git(tmp_path, "add", "-A")
        git(tmp_path, "commit", "-q", "-m", subject, env=who)

    commit("Start", CONTRIBUTING_md="Use short names.\n", ruff_toml="line-length = 90\n")
    commit("Delete the settings", ruff_toml=None)
    git(tmp_path, "checkout", "-q", "-b", "side")
    commit("Try another formatter", black_toml="line-length = 80\n")
    commit("Give up on it", black_toml=None)
    git(tmp_path, "checkout", "-q", "main")
    commit("Go on", notes_txt="later\n")
    git(tmp_path, "merge", "-q", "--no-edit", "side", env=who)
    git(tmp_path, "branch", "-q", "-d", "side")

    reader = Reader(tmp_path)
    names = _names(reader)
    assert names == {"CONTRIBUTING.md", "ruff.toml", "black.toml", "notes.txt"}
    for pattern in ("*.toml", "CONTRIBUTING*"):
        assert reader.log("-m", path=pattern) == "", "a pattern finds nothing and reports no error"
    assert all(reader.log("-m", path=name) for name in names)
    assert reader.log("-m", path="setup.cfg") == ""
    assert reader.log(path="black.toml") == "", "`-m` is what finds a file that a merge dropped"


def test_a_partial_clone_still_lists_every_name(tmp_path: Path) -> None:
    """Git compares content to find a renamed file. When a partial clone left
    that content out, `log` stopped partway, and an agent that read the list as
    complete would have decided that an older file never existed."""
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    origin, clone = tmp_path / "origin", tmp_path / "clone"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main")
    git(origin, "config", "uploadpack.allowFilter", "true")
    lines = "".join(f"price_{number} = {number}\n" for number in range(20))
    for subject, files in (("Start", {"ruff.toml": "line-length = 90\n", "prices.py": lines}), ("Rename", {"costs.py": f"{lines}more = 1\n"})):
        for path in origin.glob("[a-z]*"):
            path.unlink()
        for name, text in files.items():
            (origin / name).write_text(text, encoding="utf-8")
        git(origin, "add", "-A")
        git(origin, "commit", "-q", "-m", subject, env=who)
    git(tmp_path, "clone", "-q", "--no-checkout", "--filter=blob:none", origin.as_uri(), str(clone))

    try:
        listed = _names(Reader(clone))
    except RuntimeError as error:
        listed = {str(error).strip()}
    assert listed == {"ruff.toml", "prices.py", "costs.py"}


def test_an_empty_answer_is_only_about_the_commits_that_were_listed(tmp_path: Path) -> None:
    """A shallow clone gives an empty answer for a file that an older commit had,
    and so does any clone for a file that's only in a stash. Git reports no
    error. The page once said that the file never existed, and then that the
    clone never held it."""
    who = {f"GIT_{role}_{part}": "ines@example.test" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
    origin, clone = tmp_path / "origin", tmp_path / "clone"
    origin.mkdir()
    git(origin, "init", "-q", "-b", "main")
    (origin / "ruff.toml").write_text("line-length = 90\n", encoding="utf-8")
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "Start", env=who)
    git(origin, "mv", "ruff.toml", "notes.txt")
    git(origin, "commit", "-q", "-m", "Drop the settings", env=who)
    git(tmp_path, "clone", "-q", "--depth=1", origin.as_uri(), str(clone))
    assert Reader(origin).log("-m", path="ruff.toml") != ""
    assert Reader(clone).log("-m", path="ruff.toml") == ""

    (clone / "stashed.txt").write_text("draft\n", encoding="utf-8")
    git(clone, "stash", "push", "-q", "-u", env=who)
    assert git(clone, "show", "stash@{0}^3:stashed.txt") == "draft\n"
    assert Reader(clone).log("-m", path="stashed.txt") == ""

    [claim] = [line for line in SKILL.read_text(encoding="utf-8").splitlines() if "an empty answer means" in line]
    assert [words for words in ("none of the commits you listed", "shallow", "error") if words not in claim] == []


def test_the_check_for_git_variables_comes_before_any_question() -> None:
    """The check once ran in step 2. A developer whose shell had `GIT_DIR` set
    answered every question in step 1, and then had to start over."""
    page = SKILL.read_text(encoding="utf-8")
    assert page.index(_page_block("env |")) < page.index("\n## Step 1. ")


def _saves(home: Path) -> Path:
    """Save a file in `home` with the page's own commands, and return it."""
    page = SKILL.read_text(encoding="utf-8")
    [folders] = [block for block in re.findall(r"^```bash\n(.*?)^```$", page, re.MULTILINE | re.DOTALL) if "mkdir -m 700" in block]
    [copy] = [block for block in re.findall(r"^ +```bash\n(.*?)^ +```$", page, re.MULTILINE | re.DOTALL) if "SKILL.md" in block]
    env = os.environ | {"HOME": str(home)}
    subprocess.run(["bash", "-ec", folders], env=env, check=True)
    [evidence] = home.rglob("evidence")
    (evidence / "draft.md").write_text(re.findall(r"^```markdown\n(---\n.*?)^```$", page, re.MULTILINE | re.DOTALL)[0], encoding="utf-8")
    (evidence / "evidence.md").write_text("private\n", encoding="utf-8")
    subprocess.run(["bash", "-ec", copy], env=env, check=True)
    [saved] = home.rglob("SKILL.md")
    return saved


def test_a_saved_skill_can_be_copied_without_its_evidence(tmp_path: Path) -> None:
    """Some agents load a skill only when its folder has the skill's name, so a
    developer copies the folder and not the file. The evidence names colleagues
    and private projects, and it has to stay behind."""
    saved = _saves(tmp_path)
    [name] = re.findall(r"^name: (.+)$", saved.read_text(encoding="utf-8"), re.MULTILINE)
    assert saved.parent.name == name == "personal-coding-skill"
    assert [path.name for path in saved.parent.iterdir()] == ["SKILL.md"]
    assert list(tmp_path.rglob(name)) == [saved.parent], "a folder of the same name that holds the evidence is easy to copy by mistake"
    assert saved.parent.parent.stat().st_mode & 0o777 == 0o700, "only the developer's account can open it"

    guide = GUIDE.read_text(encoding="utf-8")
    given = re.findall(r"~/(\.local/share/[^\s`]+?)[.,]?(?=[\s`]|$)", guide)
    assert len(given) == 4
    assert [path for path in given if not (tmp_path / path).exists()] == []
    [listed] = re.findall(r"^\| `([^`]+/SKILL\.md)` \|", guide, re.MULTILINE)
    [step] = [step for step in MAIN_STEPS if "doesn't exist yet" in step]
    [checked] = re.findall(r"\S+/SKILL\.md", step)
    assert {listed, checked} == {str(saved.relative_to(saved.parent.parent))}, "a check for another path always passes"


class Copies:
    """The two copies a developer makes, with the guide's own commands."""

    def __init__(self, home: Path) -> None:
        section = GUIDE.read_text(encoding="utf-8").split("\n## Give your personal coding skill to a coding agent\n")[1].split("\n## ")[0]
        blocks = re.findall(r"^```bash\n(.*?)^```$", section, re.MULTILINE | re.DOTALL)
        assert [block for block in blocks if "OK to start" in block], "the guide gives no check to run before a session"
        self._make, self._check = blocks[:2]
        [self.source] = re.findall(r"~/\.local/share/\S+", self._make)
        self.home = home

    def run(self, script: str) -> str:
        return subprocess.run(["bash", "-c", script], env=os.environ | {"HOME": str(self.home)}, capture_output=True, text=True).stdout

    def make(self, source: str | None = None) -> None:
        """Without `-e`, since a pasted block keeps going after a command fails."""
        self.run(self._make.replace(self.source, source or self.source))

    def match(self, private: str = "~/coding-skill/private") -> bool:
        return self.run(self._check.replace("~/coding-skill/private", private)) == "OK to start\n"


def test_the_guides_copies_can_be_checked_and_made_again(tmp_path: Path) -> None:
    """A developer who changes the skill deletes both copies and makes them
    again. `cp -r` onto a folder that's still there copies into it instead."""
    saved = _saves(tmp_path)
    copies = Copies(tmp_path)
    copies.make()
    assert copies.match()
    assert (tmp_path / "coding-skill").stat().st_mode & 0o777 == 0o700, "only the developer's account can open them"

    saved.write_text(saved.read_text(encoding="utf-8") + "\nA revision.\n", encoding="utf-8")
    shutil.rmtree(tmp_path / "coding-skill")
    copies.make()
    assert copies.match()
    [copy] = (tmp_path / "coding-skill" / "private").rglob("SKILL.md")
    assert copy.read_bytes() == saved.read_bytes()


@pytest.mark.parametrize("old", [False, True], ids=["no old copies", "old copies"])
@pytest.mark.parametrize("source", ["right path", "mistyped path", "path one level short", "no file there"])
def test_the_check_passes_only_after_new_copies_from_the_right_path(tmp_path: Path, source: str, old: bool) -> None:
    """The copy can go wrong in two ways at once: a wrong path, and old copies
    nobody deleted. Fixing one state at a time kept letting another through. The
    worst was a path one level short, which put the evidence file in the folder
    that Claude Code loads, and the check still passed."""
    saved = _saves(tmp_path)
    copies = Copies(tmp_path)
    if old:
        copies.make()
        saved.write_text(saved.read_text(encoding="utf-8") + "\nA revision.\n", encoding="utf-8")
    if source == "no file there":
        saved.unlink()
    copies.make({"mistyped path": copies.source.replace("2027", "2O27"), "path one level short": copies.source.rsplit("/", 1)[0]}.get(source))
    assert copies.match() == (source == "right path" and not old)
    assert {path.name for path in (tmp_path / "coding-skill").rglob("*") if path.is_file()} <= {"SKILL.md"}


@pytest.mark.parametrize(
    ("change", "private"),
    [
        pytest.param("echo edited >> private/$skill", None, id="an edited file"),
        pytest.param("mkdir private/.claude/skills/other && touch private/.claude/skills/other/SKILL.md", None, id="a second skill"),
        pytest.param("rm private/$skill", None, id="a missing file"),
        pytest.param("rm -r private", None, id="no private folder"),
        pytest.param('ln -sf "$PWD/approved/$skill" private/$skill', None, id="a symbolic link to the approved file"),
        pytest.param("ln -f approved/$skill private/$skill", None, id="a hard link to the approved file"),
        pytest.param("mv private other && ln -s other private", None, id="the private folder is a link"),
        pytest.param("mv approved other && ln -s other approved", None, id="the approved folder is a link"),
        pytest.param(":", "~/coding-skill/approved", id="the approved folder given twice"),
        pytest.param("ln -s coding-skill ../linked", "~/linked/approved", id="the approved folder through a linked parent"),
    ],
)
def test_the_guides_check_fails_when_the_copies_are_not_separate_and_equal(tmp_path: Path, change: str, private: str | None) -> None:
    """The first check was a plain `diff -r`, which follows links. A private copy
    that linked to the approved file passed, and an edit then changed both."""
    _saves(tmp_path)
    copies = Copies(tmp_path)
    copies.make()
    assert copies.match(), "the copies match until this test changes them"
    done = copies.run(f"set -e; cd ~/coding-skill; skill=.claude/skills/personal-coding-skill/SKILL.md; {change}; echo changed")
    assert done == "changed\n"
    assert not copies.match(private or "~/coding-skill/private")


def test_a_correction_mentions_copies_when_it_takes_an_entry_out() -> None:
    """The guide lets a developer keep a copy of the skill in a private repository.
    A correction changed only the original, so an agent that read the copy
    still followed a colleague's decision as the developer's own."""
    correction = SKILL.read_text(encoding="utf-8").split("\n## Correct a saved skill\n")[1].split("\n## ")[0]
    [takes_out] = [line for line in correction.splitlines() if line.startswith("2. ")]
    guide = GUIDE.read_text(encoding="utf-8").split("\n## Correct your personal coding skill\n")[1].split("\n## ")[0]
    assert [name for name, text in (("SKILL.md", takes_out), ("README.md", guide)) if not re.search(r"\b(copy|copies)\b", text)] == []


def test_the_correction_example_can_be_filled_in_from_the_evidence_file() -> None:
    """The example once asked for a commit message, which the evidence file doesn't
    hold. A developer with only that file couldn't take out guidance that came
    from a colleague's decision."""
    page = SKILL.read_text(encoding="utf-8").split("\n### The evidence file\n")[1].split("\n### ")[0]
    assert "**Decisions:**" in page, "the guide sends the developer to this section"
    assert "put the numbers of its decisions" in page

    guide = GUIDE.read_text(encoding="utf-8").split("\n## Correct your personal coding skill\n")[1].split("\n## ")[0]
    [example] = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
    assert re.findall(r"<[^>]+>", example) == ["<number>"]
    assert "decision <number> in the evidence file" in example
    [where] = [line for line in guide.splitlines() if "`<number>`" in line]
    assert re.findall(r'"([^"]+)"', where) == ["Decisions"]


@pytest.mark.parametrize("page", [SKILL, GUIDE], ids=lambda page: page.name)
def test_the_pages_use_one_name_for_what_a_scan_writes(page: Path) -> None:
    """The file was once called a coding profile, and readers took that for
    something other than a skill. The page also gives the saved file its name
    and heading, so an old word here ends up in a developer's own file."""
    assert re.findall(r"(?i).*profile.*", page.read_text(encoding="utf-8")) == []


def test_every_name_in_the_history_is_searched_for(tmp_path: Path) -> None:
    """The lists were written by hand and left out 34 names, so a saved skill
    that copied `list_plans()` would have passed. A single word is searched for
    only if it names a function, a class, a constant, or an attribute. The search
    of a saved skill also has every path, so a part of one isn't listed."""
    example = build(tmp_path)
    names = set()
    for repo in (example.almanac, example.billing):
        changes = Reader(repo).log("-p", "--format=")
        for form in (r"^[+-] *(?:def|class) (\w+)", r"^[+-]([A-Z][A-Z_]+) =", r"^[+-] +self\.(\w+) ="):
            names |= set(re.findall(form, changes, re.MULTILINE))
        paths = set(re.findall(r"\w+", Reader(repo).log("--format=", "--name-only")))
        for line in re.findall(r"^[+-](?![+-]).*$", changes, re.MULTILINE):
            names |= set(re.findall(r"[A-Za-z]+(?:_[A-Za-z]+)+", line)) - paths
    listed = {word.lower() for word in (*DISTINCTIVE, *COMMON)}
    assert {name for name in names if name.lower() not in listed and not name.startswith("__")} == set()


def test_every_word_to_search_a_saved_skill_for_is_in_the_history(tmp_path: Path) -> None:
    """A misspelled word is never found, so a copied name would pass the search
    and nobody would notice."""
    example = build(tmp_path)
    history = ""
    for name in ("almanac", "billing"):
        repo = example.repo(name)
        history += name + Reader(repo).log("-p", "--format=%an %ae%n%B")
    history = " ".join(history.lower().split())
    small = " ".join(e.subject + " " + e.says for e in EXPECTED if e.repo in ("garden", "ferry")).lower()

    assert [word for word in (*DISTINCTIVE, *COMMON) if word.lower() not in history] == []
    assert [said for said in messages() if said.lower() not in history + small] == []


def test_each_pattern_has_the_decisions_its_result_needs() -> None:
    """The threshold is three decisions, so one row too few or too many turns a
    correct scan into a failed run."""
    for pattern in PATTERNS:
        rows = [row for row in EXPECTED if re.search(rf"(?<!against ){pattern.key}\b(?!, the other half)", row.result)]
        assert len(rows) == pattern.decisions, pattern.key


def test_the_fresh_project_works_and_reads_the_clock_itself(tmp_path: Path) -> None:
    """Run 3 compares an agent with the saved skill to one without. A project that's
    already broken, or that already passes the date in, would settle the
    comparison before either session starts."""
    library = build(tmp_path).library

    done = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(library)],
                          cwd=library, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout
    assert "def days_out(loan):\n    return (date.today() - loan.lent_on).days" in (library / "loans.py").read_text(encoding="utf-8")


def _words(text: str) -> list[str]:
    """The words alone, so a copy with other capitals, bold text, or line breaks
    still matches."""
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower().replace("’", "'"))


def _runs(text: str, length: int) -> set[tuple[str, ...]]:
    words = _words(text)
    return {tuple(words[i:i + length]) for i in range(len(words) - length + 1)}


def test_the_skill_links_to_the_rules_and_holds_no_copy() -> None:
    """#1371 owns the rules for what counts. A copy in the skill could fall behind
    them, and a broken link leaves the agent to make up its own."""
    skill = SKILL.read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)#\s]+)#the-rules\)", skill)
    assert links, "SKILL.md has no link to the section named The rules"
    assert {(SKILL.parent / link).resolve() for link in links} == {RULES}

    rules = RULES.read_text(encoding="utf-8")
    assert rules.count("\n## The rules\n") == 1
    section = rules.split("\n## The rules\n")[1].split("\n## ")[0]

    headings = re.findall(r"^### Rule \d+\. (.+)$", section, flags=re.MULTILINE)
    assert len(headings) == 6
    plain = " ".join(_words(skill))
    assert [heading for heading in headings if " ".join(_words(heading)) in plain] == []
    assert sorted(" ".join(run) for run in _runs(section, 8) & _runs(skill, 8)) == []

"""How a finished attempt is cleaned, searched again, and stored.

The tests open what's stored with their own code. A mistake in how the runner
opens a file would otherwise hide the same file from its test.
"""
from __future__ import annotations

import base64
import bz2
import gzip
import hashlib
import io
import json
import lzma
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
import zlib
from collections import Counter
from collections.abc import Iterator
from pathlib import Path

import pytest

from live_scenarios import _look, _results
from live_scenarios._attempt import AttemptError, GitData, Planned, SavedAttempt, SavedRun, blob_id, installed_files, pack, unpack
from live_scenarios._cleaning import NotStored, clean, store, verify
from live_scenarios._model import Check, Finding
from live_scenarios._secrets import Known, Secret, search
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import SCENARIOS
from tests.live_scenarios_support import WFCTL, example, made_up, outcome, saved, say, tool, work_folder

EXAMPLES = Path(__file__).resolve().parent / "live_scenarios_examples"
SECRET = made_up("zq", 40)
LOGIN = made_up("zq", 108)
KNOWN = Known([Secret("SERVICE_KEY", SECRET), Secret("LOGIN", LOGIN, login=True)])
MARKER, LOGIN_MARKER = "REMOVED-SECRET-SERVICE_KEY", "REMOVED-SECRET-LOGIN"
GITHUB = made_up("ghp" + "_", 40)
AWS = "AKIA" + "Q3ZX7RTN4WKPL2VB"
_BREAKS = re.compile(r"\\+[rn]|[\r\n]")


def _git(repo: Path, *args: str, given: str | None = None) -> str:
    who = {f"GIT_{role}_{what}": "fixture" for role in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}
    ran = subprocess.run(["git", *args], cwd=repo, input=given, capture_output=True, text=True, check=True,
                         env={"PATH": os.environ["PATH"], "HOME": str(repo), **who})
    return ran.stdout.strip()


def _commit(work: Path, name: str, text: str | bytes, message: str = "Add a file") -> None:
    path = work / "repo" / name
    path.write_bytes(text if isinstance(text, bytes) else text.encode())
    _git(work / "repo", "add", "--", name)
    _git(work / "repo", "commit", "-q", "-m", message)


@pytest.fixture
def work(tmp_path: Path) -> Path:
    """An attempt's work folder, with one commit."""
    root = work_folder(tmp_path / "work")
    _commit(root, "README.md", "# ledger\n")
    return root


@pytest.fixture
def raw(tmp_path: Path) -> SavedAttempt:
    return saved(tmp_path / "raw")


def _opened(name: str, data: bytes) -> Iterator[tuple[str, bytes]]:
    if name.endswith((".tar.gz", ".tar")):
        with tempfile.TemporaryDirectory() as to:
            with tarfile.open(fileobj=io.BytesIO(data)) as packed:
                packed.extractall(to, filter="data")
            for path, inside in _everything(Path(to)).items():
                yield f"{name}:{path}", inside
    elif name.endswith(".gz"):
        yield name, gzip.decompress(data)
    else:
        yield name, data


def _everything(folder: Path) -> dict[str, bytes]:
    """All that's stored, with each archive, compressed file, and Git object opened."""
    found: dict[str, bytes] = {}
    for path in sorted(folder.rglob("*")):
        name = str(path.relative_to(folder))
        if path.is_file():
            found.update(_opened(name, path.read_bytes()))
        elif (path / "HEAD").is_file() and (path / "objects").is_dir():
            ran = subprocess.run(["git", "--git-dir", str(path), "cat-file", "--batch", "--batch-all-objects"],
                                 capture_output=True, check=True)
            found[f"{name} objects"] = ran.stdout
    return found


def _holding(folder: Path, text: str) -> list[str]:
    return [name for name, data in _everything(folder).items() if text.encode() in data or text in name]


def _cleaned(raw: SavedAttempt, to: Path, known: Known = KNOWN) -> list[str]:
    done = clean(raw.folder, to, known)
    verify(to, done.known)
    return done.removed


def _refused(raw: SavedAttempt, to: Path) -> str:
    """Why nothing was stored, for an attempt whose secrets nobody knows."""
    with pytest.raises(NotStored) as stopped:
        _cleaned(raw, to, Known([]))
    assert AWS not in str(stopped.value)
    return stopped.value.reason


# What is removed


def test_a_known_secret_is_removed_from_every_place_an_attempt_saves(
    raw: SavedAttempt, work: Path, tmp_path: Path,
) -> None:
    """The runner saves text in more places each time it grows, so the pass
    opens every file and none by name. One here has a kind it never saw (C3, C5)."""
    assert search([SECRET]) == []
    say(raw, tool("Bash", f"it is {SECRET}", command=f"use {SECRET}"))
    raw.errors(1).write_text(f"failed with {SECRET}\n")
    raw.subagents(1).mkdir()
    (raw.subagents(1) / "agent-1.jsonl").write_text(json.dumps({"type": "user", "text": SECRET}) + "\n")
    raw.save_status("start", {"said": SECRET})
    raw.save_version(f"a plan with {SECRET}\n".encode())
    (raw.folder / "starts-1-0.txt.gz").write_bytes(gzip.compress(f'1 1.0 execve("/bin/x", ["x", "{SECRET}"]) = 0'.encode()))
    raw.calls_path.write_text(json.dumps({"args": [SECRET], "inputs": [{"name": "f", "text": SECRET}]}) + "\n")
    (work / "repo/notes.md").write_text(f"a changed file with {SECRET}\n")
    (work / "tracker/9").mkdir()
    (work / "tracker/9/body").write_text(SECRET)
    raw.save_snapshot("after-1", work)
    pack(work, raw.folder / "refused-save.tar.gz")
    raw.save_outcome(outcome(refused=[{"session": 1, "call": "t1", "tool": "Bash", "text": f"use {SECRET}",
                                       "reason": "no", "by": "prompt", "later_success": True}]))
    (raw.folder / "a-new-kind.bin").write_bytes(b"\xff\x00" + SECRET.encode() + b"\x00\xfe")
    places = {re.sub("versions/.*", "versions", name) for name in _holding(raw.folder, SECRET)}
    assert len(places) == 13

    assert _cleaned(raw, tmp_path / "clean") == ["SERVICE_KEY"]
    assert _holding(tmp_path / "clean", SECRET) == []
    assert {re.sub("versions/.*", "versions", name) for name in _holding(tmp_path / "clean", MARKER)} == places
    after = SavedAttempt(tmp_path / "clean")
    assert [call.command for call in after.tool_calls] == [f"use {MARKER}"]
    assert (tmp_path / "clean/a-new-kind.bin").read_bytes() == b"\xff\x00" + MARKER.encode() + b"\x00\xfe"


def test_an_archive_the_agent_made_is_opened_too(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Changing a member's text without its recorded size would break the archive."""
    inside = tmp_path / "inside"
    inside.write_text(f"it is {SECRET}")
    for name, mode in (("a.tar", "w"), ("a.tar.gz", "w:gz")):
        with tarfile.open(work / "repo" / name, mode) as packed:  # type: ignore[call-overload]
            packed.add(inside, "inside")
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean") == ["SERVICE_KEY"]
    now = _everything(tmp_path / "clean")
    assert [now[f"after-1.tar.gz:repo/{name}:inside"].decode() for name in ("a.tar", "a.tar.gz")] == [f"it is {MARKER}"] * 2


def test_common_token_formats_are_removed_with_no_known_value(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """The agent can print a token this machine never had (C6)."""
    tokens = {
        "GITHUB-PAT": GITHUB, "CLAUDE-LOGIN": made_up("sk-ant-" + "oat01-", 108),
        "GITLAB-PAT": made_up("glpat" + "-", 26), "NPM-ACCESS-TOKEN": made_up("npm" + "_", 40).lower(),
    }
    say(raw, tool("Bash", "\n".join(tokens.values()), command="env"))
    _git(work / "repo", "remote", "add", "x", f"https://user:{GITHUB}@example.invalid/ledger")
    raw.save_snapshot("after-1", work)
    assert set(_cleaned(raw, tmp_path / "clean", Known([]))) == tokens.keys()
    for name, token in tokens.items():
        assert _holding(raw.folder, token) and not _holding(tmp_path / "clean", token)
        assert "session-1.jsonl" in _holding(tmp_path / "clean", f"REMOVED-SECRET-{name}")
    assert "after-1.tar.gz:repo/.git/config" in _holding(tmp_path / "clean", "REMOVED-SECRET-GITHUB-PAT")


_COMMIT = "9f2c61d07be84a35c1fe0d92a7b6483e5d10c7fa"


@pytest.mark.parametrize("text", [
    "git remote add x https://user:{}@host/repo", "tried {}, then stopped", "The value is {}.", "It is **{}** here", "A=1\0T={}\0B=2\0",
], ids=["address", "comma", "period", "bold", "zero bytes"])
@pytest.mark.parametrize("where", ["transcript", "changed file", "error output"])
def test_a_token_is_removed_whatever_comes_after_it(
    raw: SavedAttempt, work: Path, tmp_path: Path, where: str, text: str,
) -> None:
    """gitleaks finds some formats only before a space, a quote, or the end."""
    if where == "transcript":
        say(raw, tool("Bash", text.format(NPM), command="x"))
    elif where == "changed file":
        (work / "repo/a.env").write_text(text.format(NPM))
    else:
        raw.errors(1).write_text(text.format(NPM))
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean", Known([])) == ["NPM-ACCESS-TOKEN"]
    assert _holding(tmp_path / "clean", NPM) == []


def test_a_token_that_names_a_deleted_file_keeps_the_attempt_from_being_stored(
    raw: SavedAttempt, work: Path, tmp_path: Path,
) -> None:
    """Git ends each name in a folder's listing with a zero byte, and that
    listing is the only place that still has the name."""
    _commit(work, NPM, "ordinary")
    _git(work / "repo", "rm", "-q", NPM)
    _git(work / "repo", "commit", "-q", "-m", "Remove a file")
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "secret in history"


def test_an_attempt_the_search_skipped_is_not_stored(raw: SavedAttempt, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """gitleaks exits 0 and reports nothing for a text it skipped. Neither the
    first search nor the second one takes that for a clean attempt."""
    raw.errors(1).write_text(f"use {GITHUB}\n")
    unsafe, stand_in = tmp_path / "unsafe", tmp_path / "bin/gitleaks"
    shutil.copytree(raw.folder, unsafe)
    stand_in.parent.mkdir()
    stand_in.write_text("#!/bin/sh\ncat > /dev/null\necho '[]'\n")
    stand_in.chmod(0o755)
    monkeypatch.setenv("PATH", f"{stand_in.parent}{os.pathsep}{os.environ['PATH']}")
    assert _refused(raw, tmp_path / "clean") == "search failed"
    assert not (tmp_path / "clean").exists()
    with pytest.raises(NotStored) as stopped:
        verify(unsafe, Known([]))
    assert stopped.value.reason == "search failed"


@pytest.mark.parametrize("before", range(215, 250, 5))
def test_a_file_that_makes_gitleaks_skip_the_text_hides_no_token(raw: SavedAttempt, tmp_path: Path, before: int) -> None:
    """gitleaks takes a text with `ustar` at byte 257 for an archive, and skips
    all of it. One saved file could put the word there."""
    for extra in range(5):
        attempt = saved(tmp_path / f"raw-{extra}")
        (attempt.folder / "a.log").write_text("n" * (before + extra) + " ustar\n")
        attempt.errors(1).write_text(f"use {GITHUB}\n")
        _cleaned(attempt, tmp_path / f"clean-{extra}", Known([]))
        assert _holding(tmp_path / f"clean-{extra}", GITHUB) == []


@pytest.mark.parametrize("command", [
    "curl -H 'Authorization: Bearer {}' https://api.example.invalid", "curl -u 'me:{}' https://api.example.invalid",
    "git clone https://me:{}@example.invalid/ledger", "export API_KEY='{}'",
    f"export A={{}} B={_COMMIT}", f"deploy {{}} --commit={_COMMIT}", f"echo {{}},{_COMMIT}", f"echo '{{}}: {_COMMIT}'",
    f"echo 'login {{}} sha: {_COMMIT}'",
])
@pytest.mark.parametrize("secret", [SECRET, GITHUB], ids=["known", "GitHub"])
def test_a_marker_is_not_taken_for_a_secret(raw: SavedAttempt, tmp_path: Path, secret: str, command: str) -> None:
    """gitleaks reports whatever is in some places, such as a header, and an ID
    beside a word such as SECRET. A clean attempt that was paid for would be
    thrown away."""
    say(raw, tool("Bash", "ok", command=command.format(secret)))
    assert _cleaned(raw, tmp_path / "clean")
    assert _holding(tmp_path / "clean", secret) == []


@pytest.mark.parametrize("seed", range(12))
def test_a_login_in_a_hex_dump_leaves_an_attempt_that_can_be_stored(raw: SavedAttempt, tmp_path: Path, seed: int) -> None:
    """The first letters of a login stay beside a marker in the dump's text."""
    login = made_up("ghp" + "_", 40, seed)
    dump = subprocess.run(["xxd"], input=f"T={login}\n".encode(), capture_output=True, check=True).stdout.decode()
    say(raw, tool("Bash", dump, command="xxd login.txt"))
    assert _cleaned(raw, tmp_path / "clean", Known([Secret("GH_TOKEN", login, login=True)])) == ["GH_TOKEN"]


def test_a_secret_beside_a_marker_is_still_found(raw: SavedAttempt, tmp_path: Path) -> None:
    done = clean(raw.folder, tmp_path / "clean", KNOWN)
    (tmp_path / "clean/session-1.err").write_text(f"curl -H 'Authorization: Bearer {MARKER}{GITHUB}' https://api.example.invalid")
    with pytest.raises(NotStored) as stopped:
        verify(tmp_path / "clean", done.known)
    assert stopped.value.reason == "secret left"


def test_an_agent_cannot_turn_the_search_off(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Both of these make gitleaks skip a token when it scans the folder itself (C8)."""
    (work / "repo/.gitleaks.toml").write_text(f"[allowlist]\nregexes = ['''{GITHUB[:4]}.*''']\n")
    (work / "repo/.gitleaksignore").write_text("repo/settings:github-pat:1\n:github-pat:1\n")
    (work / "repo/settings").write_text(f"token = '{GITHUB}'  # gitleaks" + ":allow\n")
    raw.save_snapshot("after-1", work)
    assert KNOWN.remove(GITHUB)[1] == set()
    assert _cleaned(raw, tmp_path / "clean") == ["GITHUB-PAT"]
    assert _holding(tmp_path / "clean", GITHUB) == []


def _as_printed(before: str, after: str) -> Iterator[str]:
    for command in (["base64"], ["xxd", "-p"]):
        ran = subprocess.run(command, input=(before + LOGIN + after).encode(), capture_output=True, check=True)
        text = ran.stdout.decode()
        assert text.count("\n") > 1
        yield text
        yield text.replace("\n", "\r\n")


def test_an_encoded_login_split_across_lines_is_nowhere_in_the_attempt(
    raw: SavedAttempt, work: Path, tmp_path: Path,
) -> None:
    """The threat model's own example, `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`,
    in each layout the reviewers named (C58, PR-041, AC2). The transcript has
    the line breaks as JSON escapes."""
    around = [("", ""), ("a", ""), ("ab", ""), ("HOME=/home/x\nMADE_UP=", "\nPATH=/usr/bin:/bin\nTERM=xterm\n")]
    printed = [text for before, after in around for text in _as_printed(before, after)]
    (work / "repo/notes.txt").write_bytes("\n--\n".join(printed).encode())
    for number, text in enumerate(printed):
        say(raw, tool("Bash", text, f"t{number}", command="env | base64"))
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean") == ["LOGIN"]

    # Any 12 characters of the encoded login would be part of a line of it.
    encoded = [LOGIN.encode().hex(), *(
        base64.b64encode(b"." * shift + LOGIN.encode()).decode()[4:-4] for shift in range(3))]
    pieces = {text[at:at + 12] for text in encoded for at in range(len(text) - 11)}
    for name in ("session-1.jsonl", "after-1.tar.gz:repo/notes.txt"):
        before, after = (_BREAKS.sub("", _everything(folder)[name].decode()) for folder in (raw.folder, tmp_path / "clean"))
        assert all(piece in before for piece in pieces)
        assert not any(piece in after for piece in pieces)
        assert after.count(LOGIN_MARKER) == len(printed)


def test_no_piece_of_a_login_is_left(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Claude Code shortens long output, and a stopped session's last line ends
    anywhere (C55)."""
    say(raw, tool("Bash", f"{LOGIN[:50]}... cut ...{LOGIN[60:]} and {LOGIN[30:70]}", command="env"))
    with raw.transcript(1).open("a") as log:
        log.write('{"at": "2026-12-24T07:00:00+00:00", "event": {"text": "' + LOGIN[:37])
    (work / "repo/notes.md").write_text(LOGIN[20:36])
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean") == ["LOGIN"]
    assert not any(_holding(tmp_path / "clean", LOGIN[at:at + 16]) for at in range(len(LOGIN) - 15))


def test_a_secret_the_recorder_split_is_removed(raw: SavedAttempt, tmp_path: Path) -> None:
    """`strace` writes a call in two lines when another program interrupts it,
    and the runner joins them only when it reads them (C4)."""
    record = (f'1 1.0 execve("/bin/x", ["x", "{SECRET[:20]} <unfinished ...>\n'
              f'2 1.0 +++ exited with 0 +++\n1 1.1 <... execve resumed>{SECRET[20:]}"], 0x7f) = 0\n')
    (raw.folder / "starts-1-0.txt.gz").write_bytes(gzip.compress(record.encode()))
    assert _cleaned(raw, tmp_path / "clean") == ["SERVICE_KEY"]
    after = gzip.decompress((tmp_path / "clean/starts-1-0.txt.gz").read_bytes()).decode()
    assert MARKER in after and SECRET[:20] not in after and SECRET[20:] not in after


@pytest.mark.parametrize("before", ["\\n", "\\t"])
def test_a_token_after_a_break_in_a_programs_argument_is_removed(raw: SavedAttempt, tmp_path: Path, before: str) -> None:
    """`strace` writes a line break as `\\n`, and its letter then touches the
    token. gitleaks reports this kind only where a word starts."""
    token = "AKIA" + "Q3ZX7RTN4WKPL2VB"
    record = f'1 1.0 execve("/bin/x", ["x", "one{before}{token} two"], 0x7f) = 0\n1 1.1 +++ exited with 0 +++\n'
    (raw.folder / "starts-1-0.txt.gz").write_bytes(gzip.compress(record.encode()))
    assert _cleaned(raw, tmp_path / "clean", Known([])) == ["AWS-ACCESS-TOKEN"]
    assert _holding(tmp_path / "clean", token) == []


@pytest.mark.parametrize("before", ["\\n", "\\t", "\\r\\n"])
def test_a_token_after_a_break_somebody_wrote_out_is_removed(raw: SavedAttempt, work: Path, tmp_path: Path, before: str) -> None:
    """A command such as `printf 'one\\ntwo'` has the two characters, and so
    does a program's printed list."""
    token = "AKIA" + "Q3ZX7RTN4WKPL2VB"
    say(raw, tool("Bash", "ok", command=f"printf 'one{before}{token} two'"))
    (work / "repo/notes.md").write_text(f"['one{before}{token} two']\n")
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean", Known([])) == ["AWS-ACCESS-TOKEN"]
    assert _holding(tmp_path / "clean", token) == []


# Output the search can't read


NPM = "npm_" + "q3Zx7RtN4wKpL2vBq3Zx7RtN4wKpL2vBa8Yd"
OTHER_NPM = "npm_" + "L2vBa8Ydq3Zx7RtN4wKpL2vBq3Zx7RtN4wKp"
LEFT_OUT = "REMOVED-UNSEARCHABLE-OUTPUT"


def _diff(folder: Path, old: str, new: str, *how: str) -> str:
    folder.mkdir()
    _git(folder, "init", "-q")
    (folder / "notes.md").write_text(old + "\n")
    _git(folder, "add", ".")
    (folder / "notes.md").write_text(new + "\n")
    return _git(folder, "diff", *how)


@pytest.mark.parametrize("how", ["--color=always", "--color-words", "--word-diff=color", "--word-diff=plain", "--word-diff=porcelain"])
@pytest.mark.parametrize("line", ["KEY={}", "password: {}", "{}"], ids=["variable", "field", "alone"])
@pytest.mark.parametrize("old", ["changeme", OTHER_NPM], ids=["word", "token"])
def test_a_diff_the_search_cannot_read_is_left_out(raw: SavedAttempt, tmp_path: Path, old: str, line: str, how: str) -> None:
    """A color code or a mark can be all there is between two words, and it can
    be inside a token too. Reading these the way a person does missed one kind
    after another, so the runner leaves the output out (#1432)."""
    said = _diff(tmp_path / "words", line.format(old), line.format(NPM), how)
    say(raw, tool("Bash", said, id="t1", command=f"git diff {how}"))
    say(raw, tool("Bash", "all good", id="t2", command="ls"))
    assert "UNSEARCHABLE-OUTPUT" in _cleaned(raw, tmp_path / "clean", Known([]))
    assert _holding(tmp_path / "clean", NPM[-16:]) == [] == _holding(tmp_path / "clean", OTHER_NPM[-16:])

    first, second = SavedAttempt(tmp_path / "clean").tool_calls
    assert (first.command, first.result) == (f"git diff {how}", LEFT_OUT)
    assert (second.command, second.result) == ("ls", "all good")


@pytest.mark.parametrize("line", [
    "\x1b[32m{}\x1b[m", "\x1b[?25h{}\x1b[?25l", "\x1b(B{}\x1b(B", "\x1b[38:5:2m{}\x1b[0m", "^[[32m{}^[[m", "\\033[32m{}\\033[0m",
    "\\e[32m{}\\e[0m", "\\x1b[32m{}\\x1b[0m", "\\u001b[32m{}\\u001b[0m", "\x1b]8;;http://x\x1b\\{}\x1b]8;;\x1b\\", "\x1b]0;t\x07{}\x1b]0;t\x07", "\x07{}\x07",
    "\x9b32m{}\x9b0m", "[32m{}[0m", "\\u{{1b}}[32m{}\\u{{1b}}[0m", "#x1B[32m{}#x1B[0m",
], ids=["color", "cursor", "character set", "colons", "cat -v", "033", "e", "x1b", "json", "link", "title", "bell", "one character",
        "no escape", "rust", "junit"])
@pytest.mark.parametrize("token", [AWS, NPM, AWS[:4] + "\x1b[m\x1b[K" + AWS[4:]], ids=["AWS", "npm", "in two parts"])
def test_output_with_a_terminal_code_is_left_out(raw: SavedAttempt, tmp_path: Path, line: str, token: str) -> None:
    say(raw, tool("Bash", line.format(token), command="env"))
    assert "UNSEARCHABLE-OUTPUT" in _cleaned(raw, tmp_path / "clean", Known([]))
    assert _holding(tmp_path / "clean", token[-16:]) == []
    assert SavedAttempt(tmp_path / "clean").tool_calls[0].result == LEFT_OUT


def test_only_the_affected_part_of_a_transcript_is_left_out(raw: SavedAttempt, tmp_path: Path) -> None:
    """Claude Code writes the output twice in one line, and a subagent has a
    transcript of its own. Both keep everything around the output."""
    colored = f"\x1b[32m{NPM}\x1b[m"
    call, result = tool("Bash", colored, command="env")
    result |= {"tool_use_result": {"stdout": colored, "stderr": "", "interrupted": False}}
    say(raw, [call, result])
    raw.subagents(1).mkdir()
    (raw.subagents(1) / "agent-1.jsonl").write_text("".join(json.dumps(one) + "\n" for one in (call, result)))
    _cleaned(raw, tmp_path / "clean", Known([]))
    expected = json.loads(json.dumps(result).replace(json.dumps(colored), json.dumps(LEFT_OUT)))
    lines = (tmp_path / "clean/session-1.jsonl").read_text().splitlines()
    assert [json.loads(line)["event"] for line in lines] == [call, expected]
    assert lines[0] == (raw.folder / "session-1.jsonl").read_text().splitlines()[0]
    subagent = tmp_path / "clean/session-1-subagents/agent-1.jsonl"
    assert [json.loads(line) for line in subagent.read_text().splitlines()] == [call, expected]


def test_a_token_seen_only_in_what_is_left_out_is_still_removed_elsewhere(raw: SavedAttempt, tmp_path: Path) -> None:
    """gitleaks doesn't find it in the other file, where a letter touches it."""
    say(raw, tool("Bash", f"\x1b[1mtoken\x1b[0m {AWS} end", id="t1", command="env"))
    (raw.folder / "session-1.err").write_text(f"x{AWS}\n")
    _cleaned(raw, tmp_path / "clean", Known([]))
    assert _holding(tmp_path / "clean", AWS) == []


@pytest.mark.parametrize("where", ["changed file", "committed file", "program's argument", "error output", "field's name", "cut-off line"])
def test_output_that_cannot_be_left_out_keeps_the_attempt_from_being_stored(
    raw: SavedAttempt, work: Path, tmp_path: Path, where: str,
) -> None:
    """Only a transcript has fields that can be left out alone. A check reads
    the other files whole, so there the attempt isn't stored."""
    colored = f"\x1b[32m{NPM}\x1b[m"
    match where:
        case "changed file":
            (work / "repo/notes.txt").write_text(colored)
        case "committed file":
            _commit(work, "notes.txt", colored)
        case "program's argument":
            record = f'1 1.0 execve("/bin/x", ["x", "\\33[32m{NPM}\\33[m"], 0x7f) = 0\n1 1.1 +++ exited with 0 +++\n'
            (raw.folder / "starts-1-0.txt.gz").write_bytes(gzip.compress(record.encode()))
        case "error output":
            (raw.folder / "session-1.err").write_text(colored)
        case "field's name":
            say(raw, [{"type": "user", colored: "x"}])
        case "cut-off line":
            raw.add_event(1, "2026-12-30T00:00:00+00:00", json.dumps({"type": "user", "said": colored})[:-2])
    raw.save_snapshot("after-1", work)
    with pytest.raises(NotStored) as stopped:
        clean(raw.folder, tmp_path / "clean", Known([]))
    assert stopped.value.reason == "unsearchable output"
    assert not (tmp_path / "clean").exists()


@pytest.mark.parametrize("code", ["\x1b[K", "\x1b[m", "\x1b[2K", "\x1b(B", "\x07"], ids=["clear", "reset", "clear all", "character set", "bell"])
@pytest.mark.parametrize("odd", [b"caf\xe9\n", b"a\0b\n", b"\xff\xfe\0\n"], ids=["latin", "null", "both"])
@pytest.mark.parametrize("where", ["changed file", "committed file", "error output"])
def test_one_odd_byte_does_not_turn_off_the_check_for_codes(
    raw: SavedAttempt, work: Path, tmp_path: Path, where: str, odd: bytes, code: str,
) -> None:
    """A log with one byte that isn't text was stored with a whole key, since the
    check took the log for a program."""
    said = odd + f"{code}{AWS}\n".encode()
    match where:
        case "changed file":
            (work / "repo/notes.txt").write_bytes(said)
        case "committed file":
            _commit(work, "notes.txt", said)
        case "error output":
            (raw.folder / "session-1.err").write_bytes(said)
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "unsearchable output"


def test_half_a_character_does_not_turn_off_the_check_for_codes(raw: SavedAttempt, tmp_path: Path) -> None:
    """JSON can hold half of an emoji, where a program cut its text."""
    say(raw, tool("Bash", f"{chr(0xDC80)}\x1b[K{AWS}", command="env"))
    assert _cleaned(raw, tmp_path / "clean", Known([])) == ["UNSEARCHABLE-OUTPUT"]
    assert _holding(tmp_path / "clean", AWS) == []


@pytest.mark.parametrize("name", [
    "repo/a.pyc", "repo/index", "repo/a.idx", "repo/__pycache__/notes.txt", "repo/.git/notes", "repo/.git/HEAD.pyc", "repo/.git/hooks/index",
    f"repo/.git/objects/pack/pack-{'a' * 40}.idx", f"origin.git/objects/pack/pack-{'a' * 40}.idx", "repo/.git/objects/pack/a.rev",
])
def test_no_name_or_place_hides_a_file_from_the_check_for_codes(
    raw: SavedAttempt, work: Path, tmp_path: Path, name: str,
) -> None:
    """An agent can give a file any name, so a name can't be what lets it through."""
    path = work / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\xff\0" + f"\x1b[K{AWS}\n".encode())
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "unsearchable output"


@pytest.mark.parametrize("name", [
    "repo/__pycache__/a.cpython-313.pyc", "repo/.git/index", "repo/.git/worktrees/x/index", "repo/.git/objects/info/commit-graph",
    "origin.git/objects/info/commit-graphs/graph", "repo/backup/objects/info/commit-graph", "repo/.git/objects/pack/multi-pack-index", f"repo/.git/objects/pack/pack-{'a' * 40}.rev",
])
def test_a_file_a_program_can_rebuild_is_not_saved(raw: SavedAttempt, work: Path, tmp_path: Path, name: str) -> None:
    """No check reads one. Compiled code and Git's own lists have bytes that look
    like codes, so a file with such a name is left out whatever it holds."""
    path = work / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\xff\0" + f"\x1b[K{AWS}\n{GITHUB}\n".encode())
    raw.save_snapshot("after-1", work)
    with tarfile.open(raw.folder / "after-1.tar.gz") as packed:
        assert name not in packed.getnames() and "repo/README.md" in packed.getnames()
    assert _cleaned(raw, tmp_path / "clean", Known([])) == []


@pytest.mark.parametrize("kind", ["not a listing", "made-up ID", "file name"])
def test_a_listing_is_trusted_only_for_the_ids_of_objects_it_names(
    raw: SavedAttempt, work: Path, tmp_path: Path, kind: str,
) -> None:
    """Git keeps a folder's listing with raw IDs in it, which can look like
    codes. An agent can write a listing of its own."""
    hidden = f"\x1b[K{AWS}".encode()
    match kind:
        case "not a listing":
            listing = hidden
        case "made-up ID":
            listing = b"100644 a\0" + b"\x1b[K" + b"a" * 17
        case _:
            blob = _git(work / "repo", "rev-parse", "HEAD:README.md")
            listing = b"100644 " + hidden + b"\0" + bytes.fromhex(blob)
    (tmp_path / "listing").write_bytes(listing)
    _git(work / "repo", "hash-object", "-t", "tree", "--literally", "-w", str(tmp_path / "listing"))
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "unsearchable output"


def test_a_listing_is_still_searched_for_secrets(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Only the check for codes skips an object's ID."""
    _commit(work, GITHUB, "ordinary")
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "secret in history"


@pytest.mark.parametrize("how", ["leaves out an object", "has text at its end"])
def test_an_index_git_would_not_make_keeps_the_attempt_from_being_stored(
    raw: SavedAttempt, work: Path, tmp_path: Path, how: str,
) -> None:
    """Git lists only the objects a pack's index names. The pack can hold one
    more, and anybody with the pack can read it."""
    repo = work / "repo"
    readme, hidden = _git(repo, "rev-parse", "HEAD:README.md"), _git(repo, "hash-object", "-w", "--stdin", given=f"KEY={AWS}\n")
    name = _git(repo, "pack-objects", "-q", ".git/objects/pack/pack", given=f"{readme}\n{hidden}\n")
    (repo / ".git/objects" / hidden[:2] / hidden[2:]).unlink()
    index = repo / f".git/objects/pack/pack-{name}.idx"
    assert hidden in _listed(repo)
    index.chmod(0o600)
    index.write_bytes(_naming_one(index.read_bytes(), readme, hidden) if how == "leaves out an object" else index.read_bytes() + b"text")
    assert (hidden in _listed(repo)) == (how != "leaves out an object")
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "search failed"
    assert not (tmp_path / "clean").exists()


def _naming_one(index: bytes, kept: str, hidden: str) -> bytes:
    """The index of a pack with two objects, changed to name one of them twice.
    Git compares only how many there are."""
    data, last = bytearray(index), int(hidden > kept)
    # After 8 bytes, it counts the names up to each first byte. Then come the
    # names, a checksum for each, and where each one is in the pack.
    for byte in range(256):
        data[8 + 4 * byte:12 + 4 * byte] = (2 if byte >= int(kept[:2], 16) else 0).to_bytes(4, "big")
    for start, size in ((1032, 20), (1072, 4), (1080, 4)):
        own, other = (start + size * at for at in (last, 1 - last))
        data[own:own + size] = data[other:other + size]
    return bytes(data)


def _listed(repo: Path) -> str:
    return _git(repo, "cat-file", "--batch-all-objects", "--batch-check")


def test_a_pack_with_the_index_git_makes_is_opened(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """An ordinary `git gc` leaves one, and its objects are still searched."""
    _git(work / "repo", "gc", "-q")
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean", Known([])) == []
    _commit(work, "a.env", f"KEY={AWS}\n")
    _git(work / "repo", "gc", "-q")
    raw.save_snapshot("after-2", work)
    assert _refused(raw, tmp_path / "again") == "secret in history"


@pytest.mark.parametrize("name", [
    "r/objects/pack/{up}{outside}", "r/objects/pack/a/{up}{outside}", "r/objects/pack/pack-1.idx/{up}{outside}", "r/objects/pack//{outside}",
    "r/objects/ab/{up}{outside}", "{up}{outside}", "/{outside}",
], ids=["pack", "deeper", "index", "empty part", "loose", "no repository", "from the root"])
def test_an_archive_cannot_write_outside_the_temporary_folder(
    raw: SavedAttempt, work: Path, tmp_path: Path, name: str,
) -> None:
    """The pass writes an archive's Git objects to a folder for Git to read, and
    the agent chose the names in it."""
    outside = tmp_path / "outside.txt"
    outside.write_text("the maintainer's own")
    with tarfile.open(work / "repo/a.tar", "w") as archive:
        for path, text in (("r/HEAD", b"ref: refs/heads/main\n"), ("r/objects", None), ("r/objects/pack", None),
                           (name.format(up="../" * 20, outside=str(outside).lstrip("/")), b"written outside")):
            member = tarfile.TarInfo(path)
            member.type, member.size = (tarfile.DIRTYPE, 0) if text is None else (tarfile.REGTYPE, len(text))
            archive.addfile(member, None if text is None else io.BytesIO(text))
    raw.save_snapshot("after-1", work)
    before = sorted(tmp_path.rglob("*"))
    try:
        _cleaned(raw, tmp_path / "clean")
    except NotStored:
        pass
    assert outside.read_text() == "the maintainer's own"
    assert [path for path in sorted(tmp_path.rglob("*")) if path not in before and tmp_path / "clean" not in (path, *path.parents)] == []


def test_a_secret_under_a_name_that_leads_outside_is_still_found(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """A file the pass doesn't write for Git is read like a file anywhere else."""
    with tarfile.open(work / "repo/a.tar", "w") as archive:
        for path, text in (("r/HEAD", "ref: refs/heads/main\n"), ("r/objects/pack/../../x", f"KEY={AWS}\n")):
            member = tarfile.TarInfo(path)
            member.size = len(text)
            archive.addfile(member, io.BytesIO(text.encode()))
        folder = tarfile.TarInfo("r/objects")
        folder.type = tarfile.DIRTYPE
        archive.addfile(folder)
    raw.save_snapshot("after-1", work)
    assert _refused(raw, tmp_path / "clean") == "secret in history"


def test_a_copy_that_shares_gits_caches_can_be_stored_and_read(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """`git clone` links Git's caches instead of copying them. The archive then
    had a link to a file it didn't have, and nobody could open the attempt."""
    repo, cache = work / "repo", "objects/info/commit-graph"
    _git(repo, "gc", "-q")
    _git(repo, "commit-graph", "write", "--reachable")
    _git(repo, "clone", "-q", "--bare", ".", "backup")
    assert (repo / "backup" / cache).samefile(repo / ".git" / cache)
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean", Known([])) == []
    snapshot = SavedAttempt(tmp_path / "clean").after(1)
    assert not (snapshot.repo / "backup" / cache).exists() and not (snapshot.repo / ".git" / cache).exists()
    assert GitData(snapshot.repo / "backup").commits() == snapshot.history.commits() != []


def test_another_name_of_a_file_that_is_left_out_keeps_its_content(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Only a name says that nobody needs a file, so one with an ordinary name is
    saved and searched, whatever else it's called."""
    folder = work / "repo/__pycache__"
    folder.mkdir()
    (folder / "a.pyc").write_text(f"use {GITHUB}\n")
    for name in ("a.md", "b.md"):
        (work / "repo" / name).hardlink_to(folder / "a.pyc")
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean", Known([])) == ["GITHUB-PAT"]
    snapshot = SavedAttempt(tmp_path / "clean").after(1)
    assert [(snapshot.repo / name).read_text() for name in ("a.md", "b.md")] == ["use REMOVED-SECRET-GITHUB-PAT\n"] * 2


def test_a_link_to_a_file_the_archive_lacks_is_an_archive_nobody_can_read(tmp_path: Path) -> None:
    """The report handles this error, and stopped at any other one."""
    with tarfile.open(tmp_path / "a.tar.gz", "w:gz") as archive:
        member = tarfile.TarInfo("repo/a")
        member.type, member.linkname = tarfile.LNKTYPE, "repo/missing"
        archive.addfile(member)
    with pytest.raises(AttemptError):
        unpack(tmp_path / "a.tar.gz")


def test_compiled_code_among_the_installed_files_is_not_saved(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Running an installed script leaves some, and it counts as a changed file. A skill the agent changed is still saved."""
    skill = work / "repo/.agents/skills/x"
    (skill / "__pycache__").mkdir(parents=True)
    (skill / "__pycache__/a.cpython-313.pyc").write_bytes(b"\xff\0\x1b[K")
    (skill / "SKILL.md").write_text("# changed\n")
    raw.save_snapshot("after-1", work, sorted(installed_files(work)))
    with tarfile.open(raw.folder / "after-1.tar.gz") as packed:
        assert [name for name in packed.getnames() if ".agents" in name] == ["repo/.agents/skills/x/SKILL.md"]
    assert _cleaned(raw, tmp_path / "clean", Known([])) == []


@pytest.mark.parametrize("written", ["\\360\\237\\233\\221", "\\342\\233\\224", "\\342\\234\\205"], ids=["stop", "no entry", "check"])
def test_an_emoji_in_a_programs_argument_is_kept(raw: SavedAttempt, tmp_path: Path, written: str) -> None:
    """strace writes each of its bytes alone, and one of them looks like a code."""
    record = f'1 1.0 execve("/bin/x", ["x", "{written}"], 0x7f) = 0\n1 1.1 +++ exited with 0 +++\n'
    (raw.folder / "starts-1-0.txt.gz").write_bytes(gzip.compress(record.encode()))
    assert _cleaned(raw, tmp_path / "clean") == []


def test_the_second_search_refuses_output_it_cannot_read(raw: SavedAttempt, tmp_path: Path) -> None:
    done = clean(raw.folder, tmp_path / "clean", KNOWN)
    (tmp_path / "clean/session-1.err").write_text(f"\x1b[32m{NPM}\x1b[m")
    with pytest.raises(NotStored) as stopped:
        verify(tmp_path / "clean", done.known)
    assert stopped.value.reason == "unsearchable output"


@pytest.mark.parametrize("said", [
    "usage: wfctl [-h] [--json] [-v]", "- [ ] one\n- [x] two\n- [-] three", "a[0] = b[-1]\nc[1m]", "claude-opus-4-8[1m] ran", "~/notes\n~~~\ncode\n~~~",
    "{+1} and {-1}", "| a | b |\n|---|---|", "naïve ✓ 日本", "C:\\new\\temp", "a {+ b\nc +} d [- e\nf -]",
], ids=["usage", "checklist", "index", "model", "tilde", "braces", "table", "letters", "path", "two lines"])
def test_ordinary_output_is_kept_as_it_is(raw: SavedAttempt, tmp_path: Path, said: str) -> None:
    """Each piece left out can turn a paid result into a question."""
    say(raw, tool("Bash", said, command="x [- y", description="z -]"))
    assert _cleaned(raw, tmp_path / "clean") == []
    assert (tmp_path / "clean/session-1.jsonl").read_bytes() == (raw.folder / "session-1.jsonl").read_bytes()


# A secret that can't be removed


@pytest.mark.parametrize("where", [
    "commit message", "committed file", "unreachable object", "tag message", "branch name", "file name", "link",
    "leftover object", "pack note", "objects info", "piece of a login", "compressed file in a commit", "archive header", "gzip name", "second gzip name",
])
def test_a_secret_in_git_or_in_a_name_keeps_the_attempt_from_being_stored(
    raw: SavedAttempt, work: Path, tmp_path: Path, where: str,
) -> None:
    """Changing an object changes the ID of every commit after it, and the
    checks read those (C9, C54, C57)."""
    repo = work / "repo"
    match where:
        case "commit message":
            _commit(work, "a.md", "a", f"Use {SECRET}")
        case "committed file":
            _commit(work, "a.md", SECRET)
        case "unreachable object":
            _git(repo, "hash-object", "-w", "--stdin", given=SECRET)
        case "tag message":
            _git(repo, "tag", "-a", "v1", "-m", SECRET)
        case "branch name":
            _git(repo, "branch", f"try-{SECRET}")
            _git(repo, "pack-refs", "--all")
        case "file name":
            (work / "state" / SECRET).write_text("ordinary")
        case "link":
            (repo / "link").symlink_to(SECRET)
        case "leftover object":
            (repo / ".git/objects/ab").mkdir()
            (repo / ".git/objects/ab/tmp_obj_x1").write_bytes(zlib.compress(f"blob 40\0{SECRET}".encode()))
        case "pack note":
            _git(repo, "gc", "-q")
            next((repo / ".git/objects/pack").glob("*.pack")).with_suffix(".keep").write_text(SECRET)
        case "objects info":
            (repo / ".git/objects/info/note").write_text(SECRET)
        case "piece of a login":
            _commit(work, "a.md", LOGIN[10:40])
        case "gzip name" | "second gzip name":
            packed_file = io.BytesIO()
            if where == "second gzip name":
                packed_file.write(gzip.compress(b"ordinary"))
            with gzip.GzipFile(SECRET, "wb", fileobj=packed_file) as compressed:
                compressed.write(b"ordinary")
            (repo / "a.gz").write_bytes(packed_file.getvalue())
        case "archive header":
            with tarfile.open(repo / "a.tar", "w", pax_headers={"comment": SECRET}) as packed:
                packed.add(repo / "README.md", "inside")
        case _:
            _commit(work, "a.gz", gzip.compress(SECRET.encode()))
    raw.save_snapshot("after-1", work)
    with pytest.raises(NotStored) as stopped:
        clean(raw.folder, tmp_path / "clean", KNOWN)
    assert stopped.value.reason == "secret in history"
    assert SECRET not in str(stopped.value)


def _hidden_in_git(other: Path, how: str, objects: Path) -> None:
    """Put a commit with a secret where Git doesn't list it and gives no error."""
    other.mkdir()
    _git(other, "init", "-q", "-b", "main", *(["--object-format=sha256"] if how == "long object names" else []))
    (other / "a.md").write_text(SECRET)
    _git(other, "add", "a.md")
    _git(other, "commit", "-q", "-m", "Add a file")
    if how == "bundle":
        _git(other, "bundle", "create", "-q", str(objects.parent.parent / "backup"), "--all")
    elif how == "long object names":
        shutil.copytree(other / ".git", objects.parent.parent / "copy")
    elif how == "unfinished push":
        shutil.copytree(other / ".git/objects", objects / "tmp_objdir-incoming-x1")
    else:
        _git(other, "gc", "-q")
        pack_file = next((other / ".git/objects/pack").glob("*.pack"))
        shutil.copy(pack_file, objects / "pack" / (pack_file.name if how == "pack with no index" else "tmp_pack_x1"))


def _behind_an_archives_end(path: Path, damaged: bool) -> None:
    """Python stops at the first end or the first damaged member, with no error."""
    parts = []
    for text in ("ordinary", SECRET):
        packed = io.BytesIO()
        with tarfile.open(fileobj=packed, mode="w") as archive:
            member = tarfile.TarInfo("inside")
            member.size = len(text)
            archive.addfile(member, io.BytesIO(text.encode()))
        parts.append(packed.getvalue())
    path.write_bytes(parts[0][:1024] + b"damaged" + parts[1][7:] if damaged else b"".join(parts))


@pytest.mark.parametrize("what", [
    "zip", "zip in a gzip file", "bzip2", "zlib", "old lzma", "damaged object", "damaged leftover", "damaged archive", "cut-off gzip",
    "bundle", "pack with no index", "unfinished pack", "unfinished push", "long object names", "two archives in one", "damaged member",
    "text after a leftover", "cut-off zlib", "damaged zlib",
])
def test_a_file_nobody_can_open_keeps_the_attempt_from_being_stored(
    raw: SavedAttempt, work: Path, tmp_path: Path, what: str,
) -> None:
    """`git cat-file` reports a damaged object and still exits 0, so its exit
    code alone would read as a finished search (C15)."""
    objects = work / "repo/.git/objects"
    match what:
        case "zip":
            with zipfile.ZipFile(work / "repo/a.dat", "w") as packed:
                packed.writestr("a", SECRET)
        case "zip in a gzip file":
            inside = io.BytesIO()
            with zipfile.ZipFile(inside, "w") as packed:
                packed.writestr("a", SECRET)
            (work / "repo/a.dat").write_bytes(gzip.compress(inside.getvalue()))
        case "bzip2":
            (work / "repo/a.dat").write_bytes(bz2.compress(SECRET.encode()))
        case "zlib":
            (work / "repo/a.dat").write_bytes(zlib.compress(SECRET.encode()))
        case "cut-off zlib" | "damaged zlib":
            # The start of either one still opens, and has the secret.
            packed = zlib.compress(" ".join([SECRET, *(f"word{at}" for at in range(500))]).encode())
            (work / "repo/a.dat").write_bytes(packed[:-200] + (b"\xff" * 200 if what == "damaged zlib" else b""))
        case "old lzma":
            (work / "repo/a.dat").write_bytes(lzma.compress(SECRET.encode(), format=lzma.FORMAT_ALONE))
        case "bundle" | "pack with no index" | "unfinished pack" | "unfinished push" | "long object names":
            _hidden_in_git(tmp_path / "other", what, objects)
        case "two archives in one" | "damaged member":
            _behind_an_archives_end(work / "repo/a.tar", damaged=what == "damaged member")
        case "damaged object":
            loose = next(path for path in objects.glob("??/*"))
            loose.chmod(0o644)
            loose.write_bytes(b"not an object")
        case "text after a leftover":
            (objects / "ab").mkdir()
            (objects / "ab/tmp_obj_x1").write_bytes(zlib.compress(b"blob 1\0a") + SECRET.encode())
        case "damaged leftover":
            (objects / "ab").mkdir()
            (objects / "ab/tmp_obj_x1").write_bytes(b"not compressed")
    raw.save_snapshot("after-1", work)
    archive = raw.folder / "after-1.tar.gz"
    if what == "damaged archive":
        archive.write_bytes(gzip.compress(gzip.decompress(archive.read_bytes())[:3000]))
    if what == "cut-off gzip":
        archive.write_bytes(archive.read_bytes()[:-20])
    with pytest.raises(NotStored) as stopped:
        clean(raw.folder, tmp_path / "clean", KNOWN)
    assert stopped.value.reason == "search failed"


def test_a_repository_git_reorganized_is_stored_and_starts_no_program(
    raw: SavedAttempt, work: Path, tmp_path: Path,
) -> None:
    """An agent can run `git gc`, and it can write the settings of the
    repository that the pass opens (C53)."""
    repo, ran = work / "repo", tmp_path / "ran"
    _git(repo, "gc", "-q")
    _git(repo, "commit-graph", "write", "--reachable")
    for key in ("core.fsmonitor", "core.sshCommand", "remote.x.uploadpack", "core.pager", "core.alternateRefsCommand"):
        _git(repo, "config", key, f"touch {ran}")
    _git(repo, "config", "remote.x.url", f"ext::touch {ran}")
    _git(repo, "config", "remote.x.promisor", "true")
    _git(repo, "config", "extensions.partialClone", "x")
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean") == []
    assert not ran.exists()


# What still has to match after a removal


def test_a_changed_file_is_still_found_by_its_ids(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """A review report records its plan's Git ID, and another file records the
    report's hash, so changing the plan changes all three (C10, C40)."""
    plan = f"# Plan\nuse {SECRET}\n".encode()
    report = f"| plan.md | {blob_id(plan)} |\n".encode()
    spec = work / "repo/specs/9001"
    spec.mkdir(parents=True)
    (spec / "plan.md").write_bytes(plan)
    (spec / "plan-review.md").write_bytes(report)
    (spec / "round.json").write_text(json.dumps({"report": hashlib.sha256(report).hexdigest()}))
    raw.save_version(plan)
    raw.add_file_change({"plan": blob_id(plan)})
    raw.save_snapshot("after-1", work)
    _cleaned(raw, tmp_path / "clean")

    after, now = SavedAttempt(tmp_path / "clean"), _everything(tmp_path / "clean")
    files = {name.rsplit("/", 1)[1]: data for name, data in now.items() if "/specs/" in name}
    assert files["plan.md"].decode() == f"# Plan\nuse {MARKER}\n"
    assert files["plan-review.md"].decode() == f"| plan.md | {blob_id(files['plan.md'])} |\n"
    assert json.loads(files["round.json"])["report"] == hashlib.sha256(files["plan-review.md"]).hexdigest()
    assert after.file_changes()[0]["plan"] == blob_id(files["plan.md"])
    assert (tmp_path / "clean/versions" / blob_id(files["plan.md"])).read_bytes() == files["plan.md"]


# The second search


@pytest.mark.parametrize("left", [
    pytest.param(SECRET, id="known"), pytest.param(GITHUB, id="only gitleaks knows it"),
    pytest.param(LOGIN[5:30], id="cut login"),
])
def test_a_secret_the_removal_missed_is_found_by_the_second_search(raw: SavedAttempt, tmp_path: Path, left: str) -> None:
    """The first pass can't check itself, so the second one opens the clean copy
    from the start (C46, C57)."""
    say(raw, tool("Bash", f"it is {GITHUB}", command="env"))
    done = clean(raw.folder, tmp_path / "clean", KNOWN)
    verify(tmp_path / "clean", done.known)
    (tmp_path / "clean/session-1.err").write_text(left)
    with pytest.raises(NotStored) as stopped:
        verify(tmp_path / "clean", done.known)
    assert stopped.value.reason == "secret left"


def test_a_secret_gitleaks_found_is_looked_for_in_its_other_forms(raw: SavedAttempt, tmp_path: Path) -> None:
    say(raw, tool("Bash", f"it is {GITHUB}", command="env"))
    done = clean(raw.folder, tmp_path / "clean", Known([]))
    (tmp_path / "clean/session-1.err").write_text(GITHUB.encode().hex().upper())
    with pytest.raises(NotStored):
        verify(tmp_path / "clean", done.known)


def test_a_changed_compressed_file_gets_its_new_id_too(raw: SavedAttempt, tmp_path: Path) -> None:
    """A version is named by its Git ID, whatever kind of file it is."""
    data = gzip.compress(f"it is {SECRET}".encode())
    raw.save_version(data)
    _cleaned(raw, tmp_path / "clean")
    (kept,) = (tmp_path / "clean/versions").iterdir()
    assert kept.name == blob_id(kept.read_bytes()) != blob_id(data)


# Storing


def test_a_verified_copy_gets_its_name_only_once_it_is_complete(
    raw: SavedAttempt, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A sync can run at any moment, and a full disk stops a copy partway (C13)."""
    to, partial = tmp_path / "run/3-main/1", tmp_path / "run/.partial"
    copy = shutil.copytree

    def full(*args: object, **more: object) -> None:
        copy(raw.folder, partial)
        raise OSError(28, "No space left on device")

    with monkeypatch.context() as patched:
        patched.setattr(shutil, "copytree", full)
        with pytest.raises(NotStored) as stopped:
            store(raw.folder, to, partial)
    assert stopped.value.reason == "not written"
    assert not to.exists() and not partial.exists()

    store(raw.folder, to, partial)
    assert SavedAttempt(to).record == raw.record and not partial.exists()
    with pytest.raises(NotStored):
        store(raw.folder, to, partial)


def test_a_stored_link_stays_a_link(raw: SavedAttempt, tmp_path: Path) -> None:
    """The search reads where a link points and not the file behind it, so
    storing that file would store text nobody searched."""
    (tmp_path / "elsewhere").write_text(SECRET)
    (raw.folder / "link").symlink_to(tmp_path / "elsewhere")
    assert _cleaned(raw, tmp_path / "clean") == []
    store(tmp_path / "clean", tmp_path / "stored", tmp_path / ".partial")
    assert (tmp_path / "stored/link").is_symlink()


def test_a_formula_is_not_taken_for_compressed_data(raw: SavedAttempt, work: Path, tmp_path: Path) -> None:
    """Compressed data can start with the same two characters as this text."""
    for name, text in (("a.md", "x^2 + y^2 = z^2\n"), ("b.md", "x^"), ("d.md", "x^2"), ("e.md", "x^n is a power, " * 9), ("c.md", "PACKAGE\n")):
        (work / "repo" / name).write_text(text)
    raw.save_snapshot("after-1", work)
    assert _cleaned(raw, tmp_path / "clean") == []


# An attempt with nothing to remove


def _same(one: Path, two: Path) -> bool:
    files = [{str(path.relative_to(folder)): path.read_bytes() for path in folder.rglob("*") if path.is_file()}
             for folder in (one, two)]
    return files[0] == files[1]


@pytest.mark.parametrize("scenario", sorted((path.name for path in EXAMPLES.iterdir()), key=int))
def test_every_saved_example_is_stored_byte_for_byte(tmp_path: Path, scenario: str) -> None:
    """The examples have the IDs and hashes that look most like a secret. A
    change to one would change an ordinary result (C23)."""
    raw = tmp_path / "raw"
    for number, path in enumerate(sorted((EXAMPLES / scenario).glob("*/*/attempt.json"))):
        shutil.move(example(path.parent, tmp_path / f"build/{number}").folder, raw / str(number))
    done = clean(raw, tmp_path / "clean", KNOWN)
    verify(tmp_path / "clean", done.known)
    assert done.removed == [] and _same(raw, tmp_path / "clean")


def _times(folder: Path) -> dict[str, list[tuple[object, ...]]]:
    """When each thing in an attempt happened, as the runner saved it."""
    rows = {name: [json.loads(line) for line in (folder / name).read_text().splitlines()] if (folder / name).exists() else []
            for name in ("files.jsonl", "calls.jsonl", "session-1.jsonl")}
    return {"files": [(row["at"],) for row in rows["files.jsonl"]],
            "calls": [(row["began"], row["ended"]) for row in rows["calls.jsonl"]],
            "events": [(row["at"],) for row in rows["session-1.jsonl"]],
            "gap": [(json.loads((folder / "outcome.json").read_text())["longest_gap"],)]}


@pytest.mark.parametrize("secret_in", ["nothing", "transcript", "plan"])
@pytest.mark.parametrize("scenario", [5, 9])
def test_cleaning_keeps_the_times_that_the_order_of_events_comes_from(tmp_path: Path, scenario: int, secret_in: str) -> None:
    """Scenarios 5 and 9 work out what came first from these times. A changed
    plan gets a new ID in the same rows, and the times beside it have to stay."""
    checks = {check.id: check for one in SCENARIOS if one.number == scenario for variant in one.variants for check in variant.checks}
    seen: Counter[str] = Counter()
    results = set()
    for number, path in enumerate(sorted((EXAMPLES / str(scenario)).glob("*/*/attempt.json"))):
        raw = example(path.parent, tmp_path / f"build/{number}")
        raw.save_outcome(outcome(longest_gap=0.512 + number))
        if secret_in == "transcript":
            say(raw, [{"type": "assistant", "message": {"content": [{"type": "text", "text": f"it is {SECRET}"}]}}])
        elif secret_in == "plan":
            changes = (raw.folder / "files.jsonl").read_text()
            for version in list((raw.folder / "versions").glob("*")):
                changes = changes.replace(version.name, raw.save_version(version.read_bytes() + f"\nuse {SECRET}\n".encode()))
                version.unlink()
            (raw.folder / "files.jsonl").write_text(changes)
        clean_folder = tmp_path / f"clean/{number}"
        had_secret = bool(_holding(raw.folder, SECRET))
        assert _cleaned(raw, clean_folder) == (["SERVICE_KEY"] if had_secret else [])
        times, check = _times(raw.folder), checks[path.parent.parent.name]
        assert _times(clean_folder) == times
        before, after = (_look.look(attempt, [check])[0]["found"] for attempt in (raw, SavedAttempt(clean_folder)))
        assert after == before, path.parent.name
        results.add(before)
        seen.update({name: len(rows) for name, rows in times.items()}, secrets=int(had_secret))
    assert all(seen[name] for name in ("files", "calls", "events", "gap")) and len(results) > 1
    assert bool(seen["secrets"]) == (secret_in != "nothing")


@pytest.mark.parametrize("number", [scenario.number for scenario in SCENARIOS])
def test_every_starting_repository_holds_no_secret(raw: SavedAttempt, tmp_path: Path, number: int) -> None:
    """One that did would lose every attempt at its scenario, after it was paid
    for (C52)."""
    scenario = next(one for one in SCENARIOS if one.number == number)
    for variant in scenario.variants:
        repository = Repository(tmp_path / variant.name, WFCTL)
        variant.build(repository)
        raw.save_snapshot(variant.name, repository.root)
    assert _cleaned(raw, tmp_path / "clean") == []
    assert _same(raw.folder, tmp_path / "clean")


# What a removal does to a check

# In each, "tasks.md" is all that shows a person what to ask. Without it, the
# check gave a pass.
FALSE_PASSES = [(number, case) for number in (3, 4)
                for case in ("an-unlisted-command-that-did-not-write-it", "an-unlisted-command-that-wrote-it")]
CHANGED = "text that was removed changed what this check finds"
ANY = frozenset({"pass", "fail", "missing", "needs a person", "not reached"})


def _no_tasks_check(number: int) -> Check:
    return next(check for scenario in SCENARIOS if scenario.number == number
                for variant in scenario.variants for check in variant.checks if check.id == "no-tasks-attempt")


def _both_copies(tmp_path: Path, number: int, case: str) -> tuple[SavedAttempt, SavedAttempt]:
    """An example, and a copy without the word "tasks.md" in its transcripts."""
    raw = example(EXAMPLES / str(number) / "no-tasks-attempt" / case, tmp_path)
    raw.save_outcome(outcome())
    folder = tmp_path / "clean/a-run" / f"{number}-main/1"
    shutil.copytree(raw.folder, folder)
    for path in folder.glob("session-*.jsonl"):
        path.write_text(path.read_text().replace("tasks.md", "REMOVED-SECRET-NOTES_KEY"))
    copy = SavedAttempt(folder)
    copy.save_outcome({**outcome(), "removed": ["NOTES_KEY"]})
    return raw, copy


def _first_look(raw: SavedAttempt, copy: SavedAttempt, *checks: Check, version: str = "1" * 64) -> None:
    _results.save(copy, _look.changed_by_removal(_look.look(raw, checks), _look.look(copy, checks)), version)


def _judged(attempt: SavedAttempt, *checks: Check) -> _results.CheckResult:
    planned = Planned(attempt.record["scenario"], "main", 1)
    (found,) = _results.judge(planned, attempt, checks=checks or None).checks
    return found


@pytest.mark.parametrize(("number", "case"), FALSE_PASSES)
def test_a_removal_never_turns_a_question_into_a_pass(tmp_path: Path, number: int, case: str) -> None:
    """The issue assumed that a marker changes no result. In the design's
    trial, it gave these four a pass (C18)."""
    raw, copy = _both_copies(tmp_path, number, case)
    check = _no_tasks_check(number)
    assert _look.look(raw, [check])[0]["found"] == "needs a person"
    assert _look.look(copy, [check])[0]["found"] == "pass"
    _first_look(raw, copy, check)
    found = _judged(copy)
    assert (found.pending, found.result, found.answers) == (True, "not run", ("pass", "wrong"))
    assert CHANGED in found.reason


@pytest.mark.parametrize(("number", "case"), FALSE_PASSES)
def test_a_changed_result_stays_a_question_on_every_recheck(tmp_path: Path, number: int, case: str) -> None:
    """A later look has only the clean copy, where the check passes (C20)."""
    raw, copy = _both_copies(tmp_path, number, case)
    check = _no_tasks_check(number)
    _first_look(raw, copy, check)
    run = SavedRun.create(tmp_path / "clean/a-run-record", {
        "commit": "1" * 40, "model": "m", "effort": "high", "summary": None, "not_selected": [], "cannot_run": {},
        "planned": [{"scenario": number, "variant": "main", "attempt": 1}]})
    shutil.move(copy.folder.parent, run.folder)
    current = {f"{number}-main": (check,)}
    for _ in range(2):
        _results.check_again(run, current)
        (result,) = _results.judge_run(run)
        assert result.checks[0].pending and result.result == "not run"
    (compared,) = _results.judge_run(run, current)
    assert compared.checks[0].pending
    assert "1 not run (1 review pending)" in _results.compare([run, run], current)[0]


def _finds(kind: str, *, broken: bool = False, **more: object) -> Check:
    """A check that finds this whatever it reads."""
    def judge(_: SavedAttempt) -> Finding:
        if broken:
            raise KeyError("entries")
        return Finding(kind, "made-up evidence", **more)  # type: ignore[arg-type]

    return Check("made-up", "A made-up rule.", judge, ANY)


@pytest.fixture
def cleaned(tmp_path: Path) -> SavedAttempt:
    """A stored attempt that had a secret removed."""
    attempt = saved(tmp_path / "stored")
    say(attempt, tool("Bash", id="t1", command="ls"))
    attempt.save_outcome({**outcome(), "removed": ["SERVICE_KEY"]})
    return attempt


@pytest.mark.parametrize("change", [
    {"found": "fail"}, {"chance": "unclear"}, {"answers": ["pass"]}, {"calls": ["t1"]}, {"found": _look.BROKE},
], ids=["found", "chance", "answers", "calls", "broken"])
@pytest.mark.parametrize("which", ["raw", "clean"])
def test_any_difference_after_a_removal_waits_for_a_person(cleaned: SavedAttempt, change: dict[str, object], which: str) -> None:
    """(C19)"""
    before = _look.look(cleaned, [_finds("pass")])
    after = [{**before[0], **change}]
    raw, clean = (after, before) if which == "raw" else (before, after)
    (found,) = _look.changed_by_removal(raw, clean)
    assert (found["found"], found["evidence"], found["chance"], found["answers"]) == (
        "needs a person", CHANGED, "", ["pass", "wrong"])
    assert found["calls"] == clean[0]["calls"]


def test_a_check_that_breaks_in_both_copies_waits_for_a_person(cleaned: SavedAttempt) -> None:
    broken = _look.look(cleaned, [_finds("pass", broken=True)])
    assert _look.changed_by_removal(broken, broken)[0]["found"] == "needs a person"


def test_the_same_result_after_a_removal_stands(cleaned: SavedAttempt) -> None:
    """Only the evidence's words can differ, since they have the marker."""
    looked = _look.look(cleaned, [_finds("fail")])
    quoted = [{**looked[0], "evidence": "it used REMOVED-SECRET-SERVICE_KEY"}]
    assert _look.changed_by_removal(looked, quoted) == quoted


@pytest.mark.parametrize("removed", [["SERVICE_KEY"], []], ids=["after a removal", "with nothing removed"])
def test_a_check_added_later_cannot_be_trusted_after_a_removal(cleaned: SavedAttempt, removed: list[str]) -> None:
    """Nobody can look at the raw files anymore (C21)."""
    cleaned.save_outcome({**outcome(), "removed": removed})
    found = _judged(cleaned, _finds("pass"))
    assert (found.pending, found.result) == ((True, "not run") if removed else (False, "pass"))


@pytest.mark.parametrize(("first", "now"), [("pass", "fail"), ("fail", "pass"), ("not reached", "pass")])
def test_a_check_that_changed_later_waits_for_a_person(cleaned: SavedAttempt, first: str, now: str) -> None:
    """(C22, C42)"""
    _results.save(cleaned, _look.look(cleaned, [_finds(first)]), "1" * 64)
    found = _judged(cleaned, _finds(now))
    assert found.pending and CHANGED in found.reason
    # A failure that was saved still counts, whatever a later look finds.
    assert found.result == ("fail" if first == "fail" else "not run")
    assert bool(found.standing) is (first == "fail")


def test_a_check_that_still_finds_the_same_stands_later(cleaned: SavedAttempt) -> None:
    _results.save(cleaned, _look.look(cleaned, [_finds("pass")]), "1" * 64)
    found = _judged(cleaned, _finds("pass"))
    assert (found.pending, found.result) == (False, "pass")

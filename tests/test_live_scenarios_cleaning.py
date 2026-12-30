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
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
import zlib
from collections.abc import Iterator
from pathlib import Path

import pytest

from live_scenarios._attempt import SavedAttempt, blob_id, pack
from live_scenarios._cleaning import NotStored, clean, store, verify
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


# A secret that can't be removed


@pytest.mark.parametrize("where", [
    "commit message", "committed file", "unreachable object", "tag message", "branch name", "file name", "link",
    "leftover object", "pack note", "objects info", "piece of a login", "compressed file in a commit",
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
        case _:
            _commit(work, "a.gz", gzip.compress(SECRET.encode()))
    raw.save_snapshot("after-1", work)
    with pytest.raises(NotStored) as stopped:
        clean(raw.folder, tmp_path / "clean", KNOWN)
    assert stopped.value.reason == "secret in history"
    assert SECRET not in str(stopped.value)


@pytest.mark.parametrize("what", ["zip", "zip in a gzip file", "bzip2", "damaged object", "damaged leftover", "damaged archive", "cut-off gzip"])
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
        case "damaged object":
            loose = next(path for path in objects.glob("??/*"))
            loose.chmod(0o644)
            loose.write_bytes(b"not an object")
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

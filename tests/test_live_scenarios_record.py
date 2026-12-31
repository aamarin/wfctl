"""What a run keeps on this machine, and what its record says (#1432).

Every session is the stand-in `claude`, and every login is made up.
"""
from __future__ import annotations

import base64
import fcntl
import json
import subprocess
from pathlib import Path

import pytest

from live_scenarios import _cli, _runner, _storage
from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding
from tests.fixtures.measure.builders import write_measurement
from tests.live_scenarios_support import Run, keep_in, made_up, passes, scenario, set_up, turn
from tests.test_measure_sync import sent_to, set_private_repo, with_remote
from wfctl.core import private_dir, record_checkout
from wfctl.evidence import sync_measurements

RESULTS_ROOT = _cli.results_root


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    made = Run(tmp_path, *set_up(tmp_path, monkeypatch), monkeypatch, capsys)
    keep_in(tmp_path, monkeypatch)
    monkeypatch.setattr(_cli, "results_root", RESULTS_ROOT)
    return made


@pytest.fixture
def private(run: Run) -> Path:
    """The folder this checkout's runs belong in."""
    return run.folder / "state/wfctl-private/.live-scenarios/checkout"


def files_with(text: str, *folders: Path) -> set[Path]:
    """Each file that has `text` in it. An archive's own files don't count."""
    found = set()
    for folder in folders:
        for path in folder.rglob("*"):
            if path.is_file() and text.encode() in path.read_bytes():
                found.add(path)
    return found


# The evidence


def test_evidence_is_saved_byte_for_byte(run: Run) -> None:
    """Each of these used to be left out, or kept the whole attempt from being
    saved, and a check can need any of them (C6)."""
    run.claude.will(turn("""
import base64, hashlib
tool("Bash", "\\x1b[32mall good\\x1b[m", command="git diff --color=always")
pathlib.Path("colors.log").write_bytes(b"\\x1b[32mall good\\x1b[m")
pathlib.Path("__pycache__").mkdir()
pathlib.Path("__pycache__/a.cpython-311.pyc").write_bytes(b"\\xa7\\r\\r\\n\\x1b[0m")
subprocess.run(["git", "add", "colors.log"], check=True)
blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], input=b"a file", capture_output=True, check=True).stdout.decode().strip()
damaged = pathlib.Path(".git/objects", blob[:2], blob[2:])
damaged.chmod(0o644)
damaged.write_bytes(b"not a Git object")
(here / "left.json").write_text(json.dumps({name: base64.b64encode(pathlib.Path(name).read_bytes()).decode() for name in (
    "colors.log", "__pycache__/a.cpython-311.pyc", ".git/index", str(damaged))}))
"""))
    run(scenario())
    left = {name: base64.b64decode(data) for name, data in json.loads((run.claude.folder / "left.json").read_text()).items()}
    attempt = run.attempt
    after = attempt.after(1).repo
    assert {name: (after / name).read_bytes() if (after / name).exists() else None for name in left} == left
    assert attempt.tool_calls[0].result == "\x1b[32mall good\x1b[m"


SECRET = made_up("zq", 40, 7)
# A secret in each place a session can write one.
LEAKS = f'''
tool("Bash", "the token is {SECRET}", command="echo {SECRET}")
tool("Bash", "Exit code 1\\n{SECRET}: not found", True, command="false")
denials.append({{"tool_use_id": tool("Bash", "Permission to use Bash has been denied.", True, command="rm {SECRET}")}})
pathlib.Path("notes.md").write_text("{SECRET}")
subprocess.run(["git", "add", "notes.md"], check=True)
subprocess.run(["git", "commit", "-qm", "say {SECRET}"], check=True)
folder = pathlib.Path(os.environ["HOME"], ".claude/projects/x") / flag("--session-id") / "subagents"
folder.mkdir(parents=True)
(folder / "a.jsonl").write_text(json.dumps({{"type": "user", "message": {{"content": "{SECRET}"}}}}) + "\\n")
reply = "{SECRET}"
'''


def breaks(attempt: SavedAttempt) -> Finding:
    raise ValueError(f"no reply, only {attempt.replies}")


def test_what_a_session_wrote_is_only_in_the_private_folder(run: Run, private: Path) -> None:
    """A search for secrets missed some in every review, so nothing a session
    wrote may be anywhere that syncs (C2)."""
    run.claude.will(turn(LEAKS))
    quotes = Check("quotes", "A rule.", lambda _: Finding("needs a person", f"it said {SECRET}"),
                   frozenset({"needs a person"}), needs_verdict=True)
    run(scenario(checks=(quotes, Check("breaks", "A rule.", breaks, frozenset({"pass"})))))
    name = next(run.results.iterdir()).name
    step = next((run.results / name / "5-main/1/steps/quotes").iterdir())
    row = json.loads(step.read_text())
    assert run.command("recommend", f"{name}/5-main/1", "quotes", f"{row['number']}-{row['id'][:8]}", "pass",
                       "--note", f"it's {SECRET}") == 0
    run.command("recheck", name)

    held = files_with(SECRET, run.folder / "state", run.folder / "spec")
    assert held and all(path.is_relative_to(private / name) for path in held)
    state = run.folder / "state/wfctl"
    assert [path for path in state.rglob("*") if path.is_file()] == []


def _in_the_state_repository(run: Run, private: Path) -> str:
    run.patch.setenv("WFCTL_STATE_DIR", str(run.folder / "state"))
    return "is inside the state repository"


def _in_a_repository_that_tracks_it(run: Run, private: Path) -> str:
    private.mkdir(parents=True)
    (private / "tracked").write_text("")
    top = run.folder / "state"
    subprocess.run(["git", "init", "-q", str(top)], check=True)
    subprocess.run(["git", "-C", str(top), "add", "-f", str(private / "tracked")], check=True)
    return "is in a Git repository that doesn't ignore it"


def _through_a_link(run: Run, private: Path) -> str:
    (run.folder / "elsewhere").mkdir()
    private.parent.parent.mkdir(parents=True)
    private.parent.symlink_to(run.folder / "elsewhere")
    return "a link takes wfctl's private folder out of"


@pytest.mark.parametrize("unsafe", [_in_the_state_repository, _in_a_repository_that_tracks_it, _through_a_link])
def test_a_folder_that_could_sync_starts_no_session(run: Run, private: Path, unsafe: object) -> None:
    """wfctl already decides this for reviews and measurements, so a run gives
    its reason and what to change (C3)."""
    assert callable(unsafe)
    reason = unsafe(run, private)
    assert run(scenario()) == 2
    assert run.claude.messages == [] and run.left == []
    assert reason in run.out and len(run.out.strip().splitlines()) == 2
    assert not list((run.folder / "state").rglob("run.json"))


def test_only_the_user_can_open_the_private_folder(run: Run, private: Path) -> None:
    """A folder someone made by hand has the mode their shell gives it (C4)."""
    root = run.folder / "state/wfctl-private"
    root.mkdir(parents=True, mode=0o755)
    run(scenario())
    assert list(private.glob("*/run.json"))
    assert root.stat().st_mode & 0o777 == 0o700


def test_the_measurement_sync_never_finds_evidence(run: Run, private: Path) -> None:
    """It sends every folder called `measurement` in a project's private folder,
    and an agent can make one with that name (C5)."""
    clone, remote = with_remote(run.folder, "private-notes")
    set_private_repo(_storage.CHECKOUT, clone)
    run.patch.setenv("WFCTL_SPEC_DIR", str(run.folder / "spec"))
    run(scenario())
    saved = list(private.glob("*/5-main/1"))
    assert len(saved) == 1
    write_measurement(saved[0] / "measurement", "an-agent")
    record_checkout(_storage.CHECKOUT, saved[0] / "measurement", has_reports=False)
    own = private_dir(_storage.CHECKOUT, "41-x") / "measurement"
    write_measurement(own, "41-x")
    record_checkout(_storage.CHECKOUT, own, has_reports=False)

    assert sync_measurements(_storage.CHECKOUT, []).state == "sent"
    assert {path.rpartition("/")[0] for path in sent_to(remote)} == {"measurements/checkout/41-x"}


def test_a_run_never_writes_over_another_one(run: Run) -> None:
    """Two runs that start in the same second get the same name (C43)."""
    run.patch.setattr(_runner, "run_name", lambda commit: "20261231T000000Z-same")
    run(scenario())
    before = {path: path.read_bytes() for path in run.results.rglob("*") if path.is_file()}
    assert before and run(scenario()) == 2
    assert "exists, and a run never replaces another one" in run.out
    assert {path: path.read_bytes() for path in run.results.rglob("*") if path.is_file()} == before


def test_a_run_that_is_still_going_cannot_be_checked_again(run: Run) -> None:
    """Two programs would write one record (C39)."""
    run(scenario(checks=(passes(),)))
    folder = next(run.results.iterdir())
    with (folder / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        assert run.command("recheck", folder.name) == 2
        assert run.out.strip() == f"{folder.name} is still going. Check it again once it ends"
    assert run.command("recheck", folder.name) == 0


def test_a_run_holds_its_lock_until_it_ends(run: Run) -> None:
    held: list[bool] = []

    def looks(attempt: SavedAttempt) -> Finding:
        with (attempt.folder.parent.parent / ".lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                held.append(False)
            except BlockingIOError:
                held.append(True)
        return Finding("pass", "it did")

    run(scenario(checks=(Check("looks", "A rule.", looks, frozenset({"pass"})),)))
    assert held == [True]

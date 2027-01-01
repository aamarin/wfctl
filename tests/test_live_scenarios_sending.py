"""Sending a run's record to the private repository the user names (#1432).

Every repository here is a real one with a bare remote under `tmp_path`, and
every session is the stand-in `claude`.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _record, _results, _storage
from live_scenarios._attempt import step_id
from live_scenarios._model import Check, Finding
from tests.live_scenarios_support import Run, passes, scenario, set_up, turn
from tests.test_live_scenarios_record import ASKS, LEAKS, SECRET, breaks, says
from tests.test_measure_sync import set_private_repo, with_remote
from wfctl.core import record_checkout

MANIFEST = ".wf-skills-manifest.json"


def git(folder: Path, *args: str) -> str:
    named = ("-c", "user.name=T", "-c", "user.email=t@example.com")
    return subprocess.run(["git", "-C", str(folder), *named, *args], check=True, capture_output=True, text=True).stdout


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(tmp_path / "spec"))
    return Run(tmp_path, *set_up(tmp_path, monkeypatch), monkeypatch, capsys)


@dataclass
class Notes:
    """A private repository that nothing names yet."""

    clone: Path
    remote: Path

    def name(self) -> None:
        set_private_repo(_storage.CHECKOUT, self.clone)

    @property
    def files(self) -> dict[str, str]:
        """Each run's file there, by its path under the project's folder."""
        listed = git(self.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        return {path.removeprefix("live-scenarios/checkout/"): git(self.remote, "show", f"main:{path}")
                for path in listed if path.startswith("live-scenarios/")}

    @property
    def commits(self) -> int:
        return int(git(self.remote, "rev-list", "--count", "main"))


@pytest.fixture
def notes(run: Run) -> Notes:
    return Notes(*with_remote(run.folder, "notes"))


def folder_of(run: Run) -> Path:
    (folder,) = run.results.iterdir()
    return folder


STAYS = "The record stays on this machine: "
UP_TO_DATE = "The private repository is up to date"


def test_a_run_sends_its_record_and_nothing_else(run: Run, notes: Notes) -> None:
    """(C10)"""
    notes.name()
    before = set(git(notes.remote, "ls-tree", "-r", "--name-only", "main").splitlines())
    assert run(scenario()) == 0
    assert run.out.splitlines()[-1] == "Sent 1 record to the private repository"
    name = folder_of(run).name
    assert notes.files == {f"{name}/record.json": (folder_of(run) / "record.json").read_text()}
    after = set(git(notes.remote, "ls-tree", "-r", "--name-only", "main").splitlines())
    assert after - before == {f"live-scenarios/checkout/{name}/record.json"} and notes.commits == 2
    assert git(notes.remote, "log", "-1", "--format=%s", "main").strip() == f"live scenarios: store checkout/{name}"
    assert run.command("recheck", name) == 0
    assert run.out.splitlines()[-1] == UP_TO_DATE and notes.commits == 2


def test_no_text_from_a_session_is_in_the_private_repository(run: Run, notes: Notes) -> None:
    """Git keeps every version, so its objects are searched too (C2)."""
    notes.name()
    run.claude.will(turn(LEAKS))
    quotes = Check("quotes", "A rule.", lambda _: Finding("needs a person", f"it said {SECRET}"),
                   frozenset({"needs a person"}), needs_verdict=True)
    run(scenario(checks=(quotes, Check("breaks", "A rule.", breaks, frozenset({"pass"})))))
    name = folder_of(run).name
    run.command("recheck", name)
    assert list(notes.files) == [f"{name}/record.json"]
    assert _record.read(notes.files[f"{name}/record.json"])
    for repository in (notes.clone, notes.remote):
        every = subprocess.run(["git", "-C", str(repository), "cat-file", "--batch-all-objects", "--batch"],
                               check=True, capture_output=True).stdout
        assert b"live scenarios: store" in every and SECRET.encode() not in every


@pytest.mark.parametrize("length", [40, 64], ids=["as long as a commit", "as long as an ID"])
def test_a_key_that_would_fit_a_field_is_not_sent(run: Run, notes: Notes, length: int) -> None:
    """A field that holds a hash would take a key written in the same form, so
    its rule can't refuse one. The runner has to work out each value itself, and
    take none from what the session wrote or a check quoted (C2)."""
    notes.name()
    (run.folder / "spec").mkdir()
    key = hashlib.sha256(b"a made-up key").hexdigest()[:length]
    run.claude.will(turn(LEAKS.replace(SECRET, key) + f'''
emit({{"type": "system", "subtype": "init", "model": "{key}", "claude_code_version": "{key}", "uuid": "{key}", "id": "{key}"}})
tool("Write", "{key}", file_path="{key}", id="{key}", number="{key}", checks="{key}")
pathlib.Path("{key}").write_text("{key}")
'''))
    seen = Finding("needs a person", key, limit=key, calls=(key,))
    asks = Check("quotes", key, lambda _: seen, frozenset({"needs a person"}), needs_verdict=True)
    run(scenario(checks=(asks, passes(key))))
    name = folder_of(run).name
    (shown,) = run.attempt.steps()["quotes"]
    assert run.command("recommend", f"{name}/5-main/1", "quotes", f"1-{shown['id'][:8]}", "pass", "--note", key) == 0
    run.command("recheck", name)

    assert key in json.dumps(shown)
    sent = _record.read(notes.files[f"{name}/record.json"])
    (attempt,) = sent["variants"][0]["attempts"]
    assert attempt["reason"] is None and attempt["digest"] == run.attempt.digest()
    for found in attempt["findings"]:
        (step,) = run.attempt.steps()[found["check"]]
        assert (found["number"], found["id"]) == (1, step_id(run.attempt.record, step))
        assert found["checks"] == _results.checks_hash()
    for repository in (notes.clone, notes.remote):
        every = subprocess.run(["git", "-C", str(repository), "cat-file", "--batch-all-objects", "--batch"],
                               check=True, capture_output=True).stdout
        assert b"live scenarios: store" in every and key.encode() not in every
    assert key not in (run.folder / "spec/live-scenarios.md").read_text()


def _owner(run: Run, which: str) -> Path:
    """The code, the spec store, or the state repository, with a remote."""
    if which == "code":
        git(_storage.CHECKOUT, "commit", "-q", "--allow-empty", "-m", "start the code")
        git(_storage.CHECKOUT, "remote", "add", "origin", "https://example.com/acme/app.git")
        return _storage.CHECKOUT
    clone, _ = with_remote(run.folder, which)
    run.patch.setenv({"spec store": "WFCTL_SPEC_DIR", "state repository": "WFCTL_STATE_DIR"}[which], str(clone))
    return clone


@pytest.mark.parametrize("how", ["is", "remote", "commits"])
@pytest.mark.parametrize("which", ["code", "spec store", "state repository"])
def test_a_repository_that_can_be_public_gets_no_record(run: Run, notes: Notes, which: str, how: str) -> None:
    """Measurements are refused there for the same reasons (C11)."""
    run(scenario())
    owner = _owner(run, which)
    if how == "is":
        reason = f"it's the {'code repository' if which == 'code' else which}"
        set_private_repo(_storage.CHECKOUT, owner)
    else:
        notes.name()
        reason = "its remote is the same repository as" if how == "remote" else "it shares commits with"
        if how == "remote":
            git(notes.clone, "remote", "add", "other", git(owner, "remote", "get-url", "origin").strip())
        else:
            git(notes.clone, "fetch", "-q", str(owner), "HEAD:refs/heads/copy")
    heads = git(owner, "rev-parse", "HEAD")
    assert run.command("recheck", folder_of(run).name) == 0
    assert run.out.splitlines()[-1].startswith(STAYS) and reason in run.out.splitlines()[-1]
    assert notes.commits == 1 and git(owner, "rev-parse", "HEAD") == heads


def test_a_repository_is_checked_again_on_every_send(run: Run, notes: Notes) -> None:
    """Its remote can change after it was named (C11)."""
    notes.name()
    specs = _owner(run, "spec store")
    git(notes.clone, "remote", "set-url", "origin", git(specs, "remote", "get-url", "origin").strip())
    assert run(scenario()) == 0
    assert "its remote is the same repository as the spec store's" in run.out.splitlines()[-1]
    assert notes.commits == 1


def test_a_send_from_a_git_hook_writes_nothing(run: Run, notes: Notes) -> None:
    """Git's variables there would send it to the hook's own repository (C11)."""
    notes.name()
    with run.patch.context() as patch:
        patch.setattr(_storage, "send", lambda: [])
        run(scenario())
    name = folder_of(run).name
    git(_storage.CHECKOUT, "commit", "-q", "--allow-empty", "-m", "start the code")
    run.patch.setenv("GIT_DIR", str(_storage.CHECKOUT / ".git"))
    run.command("recheck", name)
    run.patch.delenv("GIT_DIR")
    assert STAYS in run.out and "GIT_DIR is set" in run.out and notes.commits == 1


def test_a_setting_that_came_with_the_repository_is_refused(run: Run, notes: Notes) -> None:
    """Anyone who can commit there could choose where the results go (C12)."""
    notes.name()
    git(_storage.CHECKOUT, "add", "-f", MANIFEST)
    assert run(scenario()) == 0
    assert run.out.splitlines()[-1].startswith(f"{STAYS}Git tracks") and notes.commits == 1


def _unreachable(notes: Notes) -> Callable[[], None]:
    notes.name()
    moved = notes.remote.rename(notes.remote.with_name("moved.git"))
    return lambda: (moved.rename(notes.remote), None)[1]


def _refused(notes: Notes) -> Callable[[], None]:
    set_private_repo(_storage.CHECKOUT, notes.clone / "nowhere")
    return notes.name


@pytest.mark.parametrize("problem", [None, _refused, _unreachable])
@pytest.mark.parametrize(("found", "code"), [("pass", 0), ("fail", 1)])
def test_a_record_that_cannot_be_sent_stays_and_goes_next_time(
    run: Run, notes: Notes, problem: Callable[[Notes], Callable[[], None]] | None, found: str, code: int) -> None:
    """The results were paid for, and a network problem says nothing about the
    agent (C13)."""
    fix = problem(notes) if problem else notes.name
    checks = (Check("made-up", "A rule.", lambda _: Finding(found, "it did"), frozenset({"pass", "fail"})),)
    assert run(scenario(checks=checks)) == code
    name = folder_of(run).name
    assert (folder_of(run) / "record.json").exists()
    assert ("The next run or recheck sends it" in run.out) is (problem is not None)
    assert "Sent" not in run.out and UP_TO_DATE not in run.out
    fix()
    assert run.command("recheck", name) == code
    assert run.out.splitlines()[-1] == "Sent 1 record to the private repository" and list(notes.files) == [f"{name}/record.json"]


def test_the_summary_in_the_spec_folder_has_no_cost(run: Run) -> None:
    """The spec folder is published (C14)."""
    (run.folder / "spec").mkdir()
    run(scenario())
    summary = (run.folder / "spec/live-scenarios.md").read_text()
    assert "| 5 | pass | 1 of 1 finished |" in summary
    assert "$" not in summary and "cost" not in summary.lower() and "0.25" not in summary


def _change(folder: Path, change: Callable[[dict[str, Any]], object]) -> None:
    """Edit a run's record as wfctl would write it."""
    path = folder / "record.json"
    record = json.loads(path.read_text())
    change(record["variants"][0]["attempts"])
    path.write_text(json.dumps(record, indent=1) + "\n")


@pytest.mark.parametrize("missing", [
    lambda attempts: attempts.pop(), lambda attempts: attempts[0]["findings"].pop(),
    lambda attempts: attempts[0].update(costs=[None]), lambda attempts: attempts[0].update(digest="0" * 64)],
    ids=["a start", "a result", "a cost", "other evidence"])
def test_a_copy_that_has_more_stays(run: Run, notes: Notes, missing: Callable[[Any], object]) -> None:
    """Replacing it would lose what another machine has (C15)."""
    notes.name()
    run(scenario(), options=("--start", "--repeat", "2"))
    folder = folder_of(run)
    _change(folder, missing)
    assert _storage.send() == [
        f"The private repository's copy of {folder.name} has results this machine doesn't, so it stays"]
    assert notes.commits == 2


@pytest.mark.parametrize("theirs", [
    lambda record: json.dumps({**record, "wfctl_commit": "9" * 40}, indent=1) + "\n",
    lambda record: json.dumps({**record, "variants": [{**record["variants"][0], "planned": 2}]}, indent=1) + "\n",
    lambda record: json.dumps({**record, "format": 99}),
], ids=["another commit", "another plan", "a format nobody here reads"])
def test_a_copy_that_says_something_else_stays(run: Run, notes: Notes, theirs: Callable[[Any], str]) -> None:
    """Two records with one name aren't the same run, and one nobody here can
    read could hold results (C15)."""
    notes.name()
    run(scenario())
    git(notes.clone, "pull", "-q", "origin", "main")
    path = folder_of(run) / "record.json"
    copy = notes.clone / "live-scenarios/checkout" / folder_of(run).name / "record.json"
    copy.write_text(theirs(json.loads(path.read_text())))
    git(notes.clone, "commit", "-qam", "a copy from somewhere else")
    git(notes.clone, "push", "-q", "origin", "HEAD:main")
    before = notes.files
    run.command("recheck", folder_of(run).name)
    assert notes.files == before
    assert run.out.splitlines()[-1] == (
        f"The private repository's copy of {folder_of(run).name} has results this machine doesn't, so it stays")


def test_a_result_of_a_check_nobody_here_knows_counts(run: Run, notes: Notes) -> None:
    """It came from another branch, and a copy without it can't replace it (A11)."""
    run(scenario())
    folder = folder_of(run)
    _change(folder, lambda attempts: attempts[0]["findings"][0].update(check="from-another-branch"))
    notes.name()
    assert _storage.send() == ["Sent 1 record to the private repository"]
    assert "from-another-branch" in notes.files[f"{folder.name}/record.json"]
    _change(folder, lambda attempts: attempts[0]["findings"].pop())
    assert _storage.send()[0].endswith("so it stays") and notes.commits == 2


def test_a_run_another_checkout_marked_is_not_sent(run: Run, notes: Notes) -> None:
    """Two projects with the same name share a private folder (C15)."""
    run(scenario())
    notes.name()
    other, _ = with_remote(run.folder, "other")
    record_checkout(other, folder_of(run), has_reports=False)
    assert _storage.send() == [UP_TO_DATE] and notes.files == {}


def test_a_recheck_that_finds_more_sends_the_record_again(run: Run, notes: Notes) -> None:
    """(C31)"""
    notes.name()
    run(scenario())
    name = folder_of(run).name
    run.patch.setattr("live_scenarios._cli.SCENARIOS", (scenario(checks=(passes("it did, and here's how"),)),))
    run.command("recheck", name)
    assert "Sent 1 record" in run.out and notes.commits == 3
    (row,) = _record.read(notes.files[f"{name}/record.json"])["variants"]
    assert [finding["number"] for finding in row["attempts"][0]["findings"]] == [1, 2]


def test_a_known_cost_replaces_an_unknown_one(run: Run, notes: Notes) -> None:
    """(C31)"""
    run(scenario())
    folder = folder_of(run)
    _change(folder, lambda attempts: attempts[0].update(costs=[None]))
    notes.name()
    assert _storage.send() == ["Sent 1 record to the private repository"]
    _change(folder, lambda attempts: attempts[0].update(costs=[0.25]))
    assert _storage.send() == ["Sent 1 record to the private repository"]
    assert "0.25" in notes.files[f"{folder.name}/record.json"]


def test_a_run_with_a_bad_value_is_sent_with_its_other_results(run: Run, notes: Notes) -> None:
    """(A2)"""
    notes.name()
    check = Check("asked", "A rule.", lambda attempt: says(SECRET) if attempt.record["attempt"] == 1 else Finding("pass", "it did"),
                  ASKS, needs_verdict=True)
    run(scenario(checks=(check,)), options=("--start", "--repeat", "2"))
    name = f"{folder_of(run).name}/record.json"
    assert list(notes.files) == [name]
    (row,) = _record.read(notes.files[name])["variants"]
    assert [(one["reason"], one["costs"], len(one["findings"])) for one in row["attempts"]] == [
        ("bad field", [0.25], 0), (None, [0.25], 1)]


@pytest.mark.parametrize(("change", "why"), [
    (lambda attempts: attempts[0]["findings"][0].update(found=SECRET), "`found` isn't a value the record can hold"),
    (lambda attempts: attempts[0]["findings"][0].update(check=f"said {SECRET}"), "`check` isn't a value the record can hold"),
    (lambda attempts: attempts[0].update({SECRET: 1}), "it has a field that isn't listed")], ids=["value", "check", "field"])
def test_a_record_that_somebody_edited_is_not_sent(
    run: Run, notes: Notes, change: Callable[[Any], object], why: str) -> None:
    """(C44, A11, A12)"""
    run(scenario())
    edited = folder_of(run)
    _change(edited, change)
    notes.name()
    assert run(scenario()) == 0
    assert run.out.splitlines()[-2:] == [
        "Sent 1 record to the private repository", f"The record of {edited.name} wasn't sent, since {why}"]
    assert SECRET not in run.out
    (sent,) = notes.files
    assert not sent.startswith(edited.name)


def test_a_run_that_is_still_going_is_not_sent(run: Run, notes: Notes) -> None:
    """(C39)"""
    run(scenario())
    first = folder_of(run)
    with (first / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        notes.name()
        run.patch.setattr("live_scenarios._runner.run_name", lambda commit: "20270101T000000Z-second")
        run(scenario())
        assert list(notes.files) == ["20270101T000000Z-second/record.json"]
    # The system drops the lock when the program that holds it is killed.
    run.command("recheck", "20270101T000000Z-second")
    assert notes.files.keys() == {f"{first.name}/record.json", "20270101T000000Z-second/record.json"}


# The plan


def _plan(run: Run) -> list[str]:
    assert run(scenario(), options=()) == 0
    return run.out.splitlines()


def test_the_plan_says_where_the_results_go(run: Run, notes: Notes) -> None:
    """The maintainer says yes to it before any session starts (C36)."""
    stay = "Results and costs stay on this machine"
    assert f"{stay}. To keep a copy, name a private repository with `wfctl measurement-repo`" in _plan(run)
    notes.name()
    assert f"Results and costs go to the private repository at {notes.clone}, live-scenarios/checkout/" in _plan(run)
    set_private_repo(_storage.CHECKOUT, _storage.CHECKOUT)
    assert f"{stay}: {_storage.CHECKOUT}: it's the code repository" in _plan(run)
    assert notes.commits == 1 and not (run.folder / "state").exists()


def test_the_plan_names_the_folder_a_run_then_uses(run: Run) -> None:
    """(A6)"""
    said = "Evidence stays on this machine, in "
    named = [Path(line.removeprefix(said)) for line in _plan(run) if line.startswith(said)]
    run(scenario())
    assert named == [folder_of(run).parent] and (folder_of(run) / "record.json").exists()


@pytest.mark.parametrize("token", [None, "", "a-made-up-token"])
def test_the_plan_warns_about_a_login_with_no_end(run: Run, token: str | None) -> None:
    """(A9)"""
    if token is not None:
        run.patch.setenv("CLAUDE_CODE_OAUTH_TOKEN", token)
    warning = "warning: CLAUDE_CODE_OAUTH_TOKEN has no known end, and it can stay in the evidence"
    assert (warning in _plan(run)) is bool(token) and "a-made-up-token" not in run.out

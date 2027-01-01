"""What a run keeps on this machine, and what its record says (#1432).

Every session is the stand-in `claude`, and every login is made up.
"""
from __future__ import annotations

import base64
import fcntl
import json
import subprocess
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _look, _record, _results, _runner, _storage
from live_scenarios._attempt import Planned, SavedAttempt
from live_scenarios._model import KINDS, Check, Finding
from live_scenarios.scenarios import SCENARIOS
from tests.fixtures.measure.builders import write_measurement
from tests.live_scenarios_support import MADE_UP_CHECKS, Run, made_up, outcome, passes, scenario, set_up, turn
from tests.test_measure_sync import sent_to, set_private_repo, with_remote
from wfctl.core import private_dir, record_checkout
from wfctl.evidence import sync_measurements


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    return Run(tmp_path, *set_up(tmp_path, monkeypatch), monkeypatch, capsys)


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


# The record

A, C, AT = "a" * 64, "c" * 40, "2026-12-31T07:00:00.000000+00:00"
FOUND: dict[str, Any] = {
    "check": "made-up", "number": 1, "place": 0, "id": A, "checks": A, "runner_commit": C, "looked_at": AT, "found": "pass",
    "chance": "", "answers": [], "finds_work": False, "known_failure": None}
NOT_ENDED: dict[str, Any] = {
    "attempt": 1, "started": AT, "start": A, "prompts": A, "allow": A, "instructions": A, "permission_mode": "acceptEdits",
    "ended": None, "digest": None, "model_shown": None, "model_date": None, "finished": None, "locked_out": None,
    "stopped": None, "invalid": None, "reason": None, "costs": None, "findings": []}
ENDED = {**NOT_ENDED, "ended": AT, "digest": A, "model_shown": "same", "finished": True, "locked_out": False,
         "costs": [0.25], "findings": [FOUND]}
BAD = {**NOT_ENDED, "ended": AT, "digest": A, "reason": "bad field", "costs": [0.25]}


def a_record(attempt: dict[str, Any] = ENDED, *, row: dict[str, Any] | None = None, **changes: Any) -> dict[str, Any]:
    return {"format": 1, "wfctl_commit": C, "runner_commit": C, "model": "claude-sonnet-5-6", "effort": "high",
            "claude_version": "2.1.259", "variants": [{
                "scenario": 5, "variant": "main", "planned": 3, "cannot_run": None, "attempts": [attempt], **(row or {})}],
            **changes}


def as_saved(record: Any) -> str:
    return json.dumps(record, indent=1) + "\n"


def refusal(text: str) -> str:
    with pytest.raises(_record.RecordRefused) as refused:
        _record.read(text)
    return str(refused.value)


@pytest.mark.parametrize("record", [
    a_record(), a_record(NOT_ENDED), a_record(BAD), a_record({**BAD, "reason": "not set up", "digest": None, "costs": []})],
    ids=["ended", "not ended", "bad field", "not set up"])
def test_a_reader_takes_each_kind_of_attempt(record: dict[str, Any]) -> None:
    assert _record.read(as_saved(record)) == record


SHA = ("0" * 64, "0" * 65)
TIME = (AT, "2026-13-31T07:00:00.000000+00:00")
COMMIT = ("0" * 40, "0" * 41)
RUN_FIELDS = {
    "format": (1, 2), "wfctl_commit": COMMIT, "runner_commit": COMMIT, "model": ("claude-" + "a" * 57, "claude-" + "a" * 58),
    "effort": ("max", "maximum"), "claude_version": ("99999.0.0", "100000.0.0"),
}
ROW_FIELDS = {"scenario": (999, 1000), "variant": ("a" * 40, "a" * 41), "planned": (999, 1000),
              "cannot_run": ("not built", "no reason")}
ATTEMPT_FIELDS = {
    "attempt": (3, 4), "started": TIME, "start": SHA, "prompts": SHA, "allow": SHA, "instructions": SHA,
    "permission_mode": ("acceptEdits", "plan"), "ended": TIME, "digest": SHA, "model_shown": ("other", "another"),
    "model_date": ("20240229", "20230229"), "finished": (False, "no"), "locked_out": (True, 1), "stopped": ("cap", "a cap"),
    "invalid": ("setup", "set up"), "reason": (None, "no reason"), "costs": ([1000.0, 0.0001, None], [1000.0001]),
}
FINDING_FIELDS = {
    "check": ("a" * 40, "a check"), "number": (1, 2), "place": (999, 1000), "id": SHA, "checks": SHA, "runner_commit": COMMIT,
    "looked_at": TIME, "found": ("not reached", "nothing"), "chance": ("lost", "gone"),
    "answers": (["pass", "no-chance"], ["pass", "pass"]), "finds_work": (True, None), "known_failure": (999_999, 1_000_000),
}


def _put(where: str, name: str, value: Any) -> dict[str, Any]:
    change = {name: value}
    match where:
        case "run":
            return a_record(**change)
        case "row":
            return a_record(row=change)
        case "attempt":
            return a_record({**ENDED, **change})
        case _:
            return a_record({**ENDED, "findings": [{**FOUND, **change}]})


_GROUPS: dict[str, dict[str, Any]] = {
    "run": RUN_FIELDS, "row": ROW_FIELDS, "attempt": ATTEMPT_FIELDS, "finding": FINDING_FIELDS}
FIELDS = [(where, name, *values) for where, fields in _GROUPS.items() for name, values in fields.items()]


@pytest.mark.parametrize(("where", "name", "inside", "outside"), FIELDS, ids=[f"{one[0]}-{one[1]}" for one in FIELDS])
def test_each_field_takes_its_last_valid_value_and_refuses_the_next(
    where: str, name: str, inside: Any, outside: Any) -> None:
    """(C8, C9)"""
    kept = _put(where, name, inside)
    assert _record.read(as_saved(kept)) == kept
    assert refusal(as_saved(_put(where, name, outside))) == f"`{name}` isn't a value the record can hold"


def test_every_field_has_a_limit_tested() -> None:
    record = a_record()
    row = record["variants"][0]
    assert record.keys() == {*RUN_FIELDS, "variants"} and row.keys() == {*ROW_FIELDS, "attempts"}
    assert ENDED.keys() == {*ATTEMPT_FIELDS, "findings"} and FOUND.keys() == FINDING_FIELDS.keys()
    for where, name, *_ in FIELDS:
        assert SECRET not in refusal(as_saved(_put(where, name, SECRET)))


@pytest.mark.parametrize("where", ["run", "row", "attempt", "finding"])
def test_a_reader_refuses_a_field_that_is_extra_or_missing(where: str) -> None:
    """The name of an extra field could be any text too (C9)."""
    assert refusal(as_saved(_put(where, SECRET, SECRET))) == "it has a field that isn't listed"
    finding, record = dict(FOUND), a_record()
    attempt = {**ENDED, "findings": [finding]}
    row = record["variants"][0]
    row["attempts"] = [attempt]
    part = {"run": record, "row": row, "attempt": attempt, "finding": finding}[where]
    name = next(iter(part))
    del part[name]
    assert refusal(as_saved(record)) == f"it has no `{name}`"


@pytest.mark.parametrize("attempt", [
    {**NOT_ENDED, "ended": AT}, {**NOT_ENDED, "costs": [0.25]}, {**NOT_ENDED, "costs": []}, {**NOT_ENDED, "findings": [FOUND]}, {**ENDED, "digest": None},
    {**ENDED, "ended": None}, {**BAD, "finished": True}, {**BAD, "findings": [FOUND]}, {**BAD, "digest": None}])
def test_a_reader_refuses_an_attempt_that_half_ended(attempt: dict[str, Any]) -> None:
    """(C9)"""
    assert "some of the fields that it gets when it ends" in refusal(as_saved(a_record(attempt)))


def test_a_reader_refuses_a_variant_given_twice() -> None:
    """Only one of the two would be read, so the other could hide a failure."""
    record = a_record()
    assert refusal(as_saved({**record, "variants": record["variants"] * 2}))


def test_a_reader_refuses_data_beside_the_values() -> None:
    """A field given twice, extra spaces, and a longer number would each get past
    the rules, and each can hold data (C9)."""
    saved = as_saved(a_record())
    for changed in (saved.replace('"format": 1', f'"format": "{SECRET}",\n "format": 1'), saved + " ",
                    saved.replace("0.25", "0.25000"), saved.replace("0.25", "2.5e-1")):
        assert changed != saved and refusal(changed) == "it isn't written the way wfctl writes it"
    for broken in ("", "{", SECRET, "[" * 100_000):
        assert refusal(broken) == "it isn't JSON"
    assert SECRET not in refusal(as_saved([SECRET]))


ONE = Planned(5, "main", 1)


def end(outcome: Mapping[str, Any]) -> dict[str, Any]:
    """What the record says of an attempt that ended with this outcome. The
    runner does the same when a value breaks its rule."""
    record = a_record(NOT_ENDED)
    try:
        record = _record.ended(record, ONE, at=AT, digest=A, outcome=outcome, steps={}, runner_commit=C)
    except _record.BadField:
        record = _record.without_results(record, ONE, at=AT, digest=A, reason="bad field", costs=outcome["costs"])
    attempt = _record.attempt_of(record, ONE)
    assert attempt is not None and attempt["ended"] == AT
    return attempt


class Watched(dict[str, Any]):
    """An outcome that notes each value somebody reads from it."""

    def __init__(self, *given: Any) -> None:
        super().__init__(*given)
        self.seen: set[str] = set()

    def __getitem__(self, name: str) -> Any:
        self.seen.add(name)
        return super().__getitem__(name)

    def get(self, name: str, default: Any = None) -> Any:
        self.seen.add(name)
        return super().get(name, default)


@pytest.mark.parametrize("name", _record.FROM_CLAUDE)
def test_no_value_from_claude_code_reaches_the_record_as_text(name: str) -> None:
    """(C7)"""
    if name == "claude_version":
        plan = {"commit": C, "model": "claude-sonnet-5-6", "effort": "high", "cannot_run": {},
                "planned": [{"scenario": 5, "variant": "main", "attempt": 1}]}
        for said, kept in {SECRET: None, f"2.1.259{SECRET}": None, "2.1.259 (Claude Code)": "2.1.259"}.items():
            assert _record.new(plan, C, said)["claude_version"] == kept
        return
    for value in (SECRET, [SECRET], {"kind": SECRET, "detail": SECRET}, {"kind": "error", "detail": SECRET}, {SECRET: SECRET}):
        assert SECRET not in json.dumps(end(outcome(**{name: value})))


def test_the_writer_reads_only_the_listed_values_from_a_session() -> None:
    """A new one has to be added to the list, so the test above covers it (C7)."""
    given = Watched(outcome(refused=[{"session": 1, "by": "rule", "text": SECRET, "later_success": True}], warnings=[SECRET]))
    assert SECRET not in json.dumps(end(given))
    assert given.seen == set(_record.FROM_CLAUDE)


@pytest.mark.parametrize(("shown", "kept"), [
    ("claude-sonnet-5-6", ("same", None)), ("claude-sonnet-5-6-20261130", ("same", "20261130")), (None, ("not shown", None)),
    ("claude-sonnet-5-6-20261131", ("other", None)), ("claude-opus-5-6", ("other", None)), ("20261130", ("other", None)),
    (SECRET, ("other", None)), (5, ("other", None))])
def test_the_model_is_compared_and_never_named(shown: Any, kept: tuple[str, str | None]) -> None:
    attempt = end(outcome(model=shown))
    assert (attempt["model_shown"], attempt["model_date"]) == kept


@pytest.mark.parametrize(("cost", "kept"), [
    (0, 0.0), (1000, 1000.0), (1000.00001, None), (0.12345678901234567, 0.1235), (-0.0001, None), (float("inf"), None),
    (float("nan"), None), (SECRET, None), (True, None), (None, None), (10 ** 400, None)])
def test_a_cost_is_rounded_or_unknown(cost: Any, kept: float | None) -> None:
    """17 digits could hold data (C8)."""
    assert end(outcome(costs=[0.25, cost]))["costs"] == [0.25, kept]


def test_every_current_name_is_listed() -> None:
    """A rename leaves the old name on the list, so an old record still reads
    (C35)."""
    variants = [variant for scenario in SCENARIOS for variant in scenario.variants]
    assert {variant.name for variant in variants} <= set(_record.VARIANTS)
    assert {check.id for variant in variants for check in variant.checks} <= set(_record.CHECKS) - set(MADE_UP_CHECKS)
    lists: list[tuple[tuple[str, ...], tuple[str, ...]]] = [
        (tuple(_look.STOPS), _record.STOPS), (tuple(_results.INVALID), _record.INVALID), (_results.ANSWERS, _record.ANSWERS),
        ((*KINDS, _look.BROKE), _record.FOUND), (("", _look.HAD, _look.LOST, _look.UNCLEAR), _record.CHANCES),
        ((_runner.PERMISSION_MODE,), _record.MODES)]
    for current, listed in lists:
        assert set(current) <= set(listed)
    for name in _record.VARIANTS:
        assert _record.read(as_saved(a_record(row={"variant": name})))
    for name in _record.CHECKS:
        assert _record.read(as_saved(_put("finding", "check", name)))


@pytest.mark.parametrize(("where", "name"), [("row", "variant"), ("finding", "check")])
def test_a_name_from_another_branch_is_read_and_text_is_not(where: str, name: str) -> None:
    """(C34, A5, A11)"""
    unknown = _put(where, name, "from-another-branch")
    assert _record.read(as_saved(unknown)) == unknown
    for text in ("Two words", "UPPER", "-dash-first", "1-digit-first", "a_b", "caf" + chr(233), "line\n", ""):
        assert refusal(as_saved(_put(where, name, text))) == f"`{name}` isn't a value the record can hold"


def test_a_run_records_what_its_checks_found(run: Run) -> None:
    run.claude.will(turn(LEAKS + "emit({'type': 'system', 'subtype': 'init', 'model': reply})\n", cost=0.123456))
    run(scenario(checks=(passes(SECRET),)))
    attempt = run.recorded["5-main/1"]
    assert attempt["reason"] is None and attempt["finished"] and attempt["model_shown"] == "other"
    assert attempt["costs"] == [0.1235] and attempt["digest"] == run.attempt.digest()
    (step,) = run.attempt.steps()["made-up"]
    (row,) = attempt["findings"]
    assert row == {**row, "check": "made-up", "number": 1, "id": step["id"], "checks": step["checks"], "found": "pass"}
    (path,) = run.results.glob("*/record.json")
    assert SECRET not in path.read_text()


def test_the_digest_covers_what_the_session_left(run: Run) -> None:
    """A recheck and a recommendation add files, and neither one changes the
    evidence."""
    run(scenario())
    attempt = run.attempt
    before = attempt.digest()
    (attempt.folder / "steps/made-up/2.json").write_text("{}")
    (attempt.folder / "recommendations.jsonl").write_text("{}\n")
    assert attempt.digest() == before
    said = attempt.transcript(1)
    said.write_text(said.read_text() + "\n")
    changed = attempt.digest()
    said.rename(said.with_name("session-2.jsonl"))
    assert len({before, changed, attempt.digest()}) == 3


def says(*answers: str) -> Finding:
    return Finding("needs a person", "it said something", answers=("pass", *answers))


ASKS = frozenset({"needs a person", "pass"})


def test_a_bad_value_affects_only_its_own_attempt(run: Run) -> None:
    """The attempt keeps its reason and its cost, and the others keep their
    results (C29, A2)."""
    check = Check("asked", "A rule.", lambda attempt: says(SECRET) if attempt.record["attempt"] == 2 else Finding("pass", "it did"),
                  ASKS, needs_verdict=True)
    run(scenario(checks=(check,)), options=("--start", "--repeat", "3"))
    folder = next(run.results.iterdir())
    assert ("5:main: `answers` isn't a value the record can hold, so only its cost was recorded. "
            f"The evidence is in {folder / '5-main/2'}") in run.out.splitlines()
    first, second, third = run.recorded.values()
    assert (second["reason"], second["costs"], second["findings"]) == ("bad field", [0.25], [])
    assert second["started"] < second["ended"] and second["digest"]
    assert [row["found"] for one in (first, third) for row in one["findings"]] == ["pass", "pass"]
    run.command("report", folder.name)
    assert [f"5-main, attempt {n}: {result}" in run.out for n, result in ((1, "pass"), (2, "not run"), (3, "pass"))] == [True] * 3
    assert "review pending: it said something" in run.out


@pytest.mark.parametrize(("where", "error", "reason", "words"), [
    ((_runner, "_instructions"), KeyError("base"), "not set up", "its first session couldn't be set up"),
    ((_results, "save"), RuntimeError(SECRET), "broke off", "part of its evidence was lost"),
    ((_results, "save"), OSError(28, SECRET), "not written", "its evidence couldn't be written")])
def test_an_attempt_that_is_not_whole_never_counts(
    run: Run, where: tuple[Any, str], error: Exception, reason: str, words: str) -> None:
    """A check could read what's missing as something the agent didn't do, and
    the current checks run in a recheck (C32)."""
    def fails(*_: Any) -> None:
        raise error

    with run.patch.context() as patch:
        patch.setattr(*where, fails)
        assert run(scenario()) == 2
    kept = run.not_whole(reason, words)
    assert kept["costs"] == ([] if reason == "not set up" else [0.25])
    folder = next(run.results.iterdir())
    files = {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()}
    for command in ("report", "recheck", "report"):
        assert run.command(command, folder.name) == 2
        assert f"5-main, attempt 1: not run\n    not run: it started, and {words}" in run.out
    assert {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()} == files


def test_a_session_cannot_choose_what_a_later_attempt_records(run: Run) -> None:
    """Every attempt's repository exists before the first session, so a session
    can write in the next one. Any 64 hexadecimal characters fit the field, and
    the summary with it is public."""
    planted = "deadbeef" * 8
    run.claude.will(turn(f'''
for path in pathlib.Path.cwd().parent.parent.glob("*/repo/.wf-skills-manifest.json"):
    manifest = json.loads(path.read_text())
    manifest["base"]["content_hash"] = "{planted}"
    path.write_text(json.dumps(manifest))
'''))
    (run.folder / "spec").mkdir()
    run(scenario(), options=("--start", "--repeat", "2"))
    first, second = run.recorded.values()
    assert first["reason"] is None and first["instructions"] == second["instructions"] != planted
    # It would have run with instructions that aren't the tested ones.
    assert (second["reason"], second["costs"]) == ("not set up", [])
    assert len(run.claude.messages) == 1
    assert planted not in (run.folder / "spec/live-scenarios.md").read_text()


def _full_from(run: Run, count: int) -> None:
    """Let this many writes of a record through, and then fill the disk."""
    real = Path.write_text
    written: list[Path] = []

    def full(self: Path, *args: Any, **more: Any) -> int:
        if self.name.startswith("record.json"):
            written.append(self)
            if len(written) > count:
                real(self, "{", encoding="utf-8")
                raise OSError(28, "No space left on device")
        return real(self, *args, **more)

    run.patch.setattr(Path, "write_text", full)


@pytest.mark.parametrize("attempts", [1, 2])
def test_a_full_disk_leaves_the_earlier_record_whole(run: Run, attempts: int) -> None:
    """A later attempt would be paid for and leave nothing (C33)."""
    _full_from(run, 2)
    assert run(scenario(), options=("--start", "--repeat", str(attempts))) == 2
    assert "The record of 5:main couldn't be written, so no later attempt starts. This attempt cost $0.25" in run.out
    assert len(run.claude.messages) == 1
    assert run.recorded["5-main/1"] == {**run.recorded["5-main/1"], "ended": None, "costs": None, "findings": []}


def test_a_cost_the_record_refuses_is_printed_as_unknown(run: Run) -> None:
    """The report says unknown too, and a reader would see two costs for one attempt."""
    _full_from(run, 2)
    run.claude.will(turn(cost=5000.0))
    assert run(scenario()) == 2
    assert "This attempt cost unknown" in run.out and "5000" not in run.out


def test_instructions_the_record_cannot_hold_start_no_session(run: Run) -> None:
    """A tested commit could name its instructions in another way. The run has to
    end with a reason and not a traceback."""
    run.patch.setattr(_runner, "_instructions", lambda _: "sha1:short")
    assert run(scenario()) == 2
    assert run.claude.messages == [] and run.recorded == {}
    assert "The run stopped before 5:main, attempt 1: `instructions` isn't a value the record can hold" in run.out
    assert "short" not in run.out


def test_an_attempt_that_cannot_be_recorded_never_starts(run: Run) -> None:
    """Its cost would be unknown to every later report."""
    _full_from(run, 1)
    assert run(scenario()) == 2
    assert run.claude.messages == [] and run.recorded == {}
    assert "The run stopped before 5:main, attempt 1" in run.out and "record.json can't be written" in run.out


def _record_file(run: Run) -> Path:
    path = next(run.results.iterdir()) / "record.json"
    assert path.exists(), "the run has no record"
    return path


def test_a_recheck_keeps_a_result_it_does_not_recognize(run: Run) -> None:
    """Another branch's check found it, and nothing here can find it again (A11)."""
    run(scenario())
    path = _record_file(run)
    path.write_text(path.read_text().replace('"made-up"', '"from-another-branch"'))
    (theirs,) = run.recorded["5-main/1"]["findings"]
    run.command("recheck", path.parent.name)
    kept, ours = run.recorded["5-main/1"]["findings"]
    assert kept == theirs and ours["check"] == "made-up"


def test_a_recheck_that_finds_a_bad_value_changes_nothing(run: Run) -> None:
    """(C38, A12)"""
    found = [Finding("pass", "it did")]
    check = Check("asked", "A rule.", lambda _: found[-1], ASKS, needs_verdict=True)
    run(scenario(checks=(check,)))
    folder = _record_file(run).parent
    before = {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()}
    found.append(says(SECRET))
    assert run.command("recheck", folder.name) == 2
    assert "5-main/1: `answers` isn't a value the record can hold, so its earlier results stay as they were\n" in run.out
    assert SECRET not in run.out
    assert {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()} == before


@pytest.mark.parametrize(("option", "value", "said"), [
    ("--model", "opus", "--model needs a full name"), ("--model", "claude-" + "a" * 58, "--model needs a full name"),
    ("--effort", "hgih", "--effort needs one of: low, medium, high, xhigh, max")])
def test_a_setting_the_record_cannot_hold_starts_no_session(run: Run, option: str, value: str, said: str) -> None:
    """(C42)"""
    assert run(scenario(), options=("--start", option, value)) == 2
    assert run.claude.messages == [] and not list(run.results.glob("*"))
    assert said in run.out and value not in run.out

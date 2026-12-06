"""`wfctl fault run`, `probe`, and `list`, run end to end on the repository
`tests/fault_fixture.py` builds.

Each story's cases sit in one class, so `-k Us1` selects them. The pure rules
behind these outcomes are tested in `tests/test_fault_outcome.py`. The cases
here show the command reaches those rules through a real copy, a real
subprocess, and a real report.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, NamedTuple

import pytest
from typer.testing import CliRunner

from tests.fault_fixture import MOD, OTHER, build, fault, faults_key, git, new_file
from wfctl.cli import app


class TestFixture:
    def test_the_fixture_command_writes_a_report_with_every_case_passing(self, tmp_path: Path) -> None:
        """Every integration case reads this command's report, so a fixture
        whose baseline doesn't pass would make every outcome below wrong."""
        repo = build(tmp_path)
        report = tmp_path / "r.xml"
        result = subprocess.run(
            [sys.executable, "run_tests.py", f"--junitxml={report}"], cwd=repo, capture_output=True,
        )
        assert result.returncode == 0, result.stderr
        text = report.read_text()
        assert text.count("<testcase") == 3
        assert "<failure" not in text and "<error" not in text


runner = CliRunner()


class Env(NamedTuple):
    repo: Path
    state: Path
    tmp: Path

    @property
    def faults(self) -> Path:
        return self.state / "faults"

    def head(self) -> str:
        return git(self.repo, "rev-parse", "HEAD")

    def short(self) -> str:
        return self.head()[:7]

    def record(self, fid: str) -> dict:
        return json.loads((self.faults / f"{fid}.json").read_text())

    def patch(self, name: str, path: str, old: str, new: str) -> Path:
        return fault(self.repo, path, old, new, self.tmp / f"{name}.patch")


def make_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, **kw: Any) -> Env:
    repo = build(tmp_path, **kw)
    for name in ("WFCTL_BRANCH", "WFCTL_REPO_ROOT", "WFCTL_SPEC_DIR"):
        monkeypatch.delenv(name, raising=False)
    state = tmp_path / "state"
    monkeypatch.setenv("WFCTL_STATE_DIR", str(state))
    monkeypatch.chdir(repo)
    return Env(repo, state, tmp_path)


@pytest.fixture
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Env:
    return make_env(tmp_path, monkeypatch)


def fault_cmd(*args: str) -> tuple[int, list[str]]:
    result = runner.invoke(app, ["fault", *args])
    return result.exit_code, result.output.splitlines()


def snapshot(repo: Path) -> tuple[str, str]:
    """What the production worktree looks like to git: its status, with
    ignored files, and its worktree list."""
    return git(repo, "status", "--porcelain", "--ignored"), git(repo, "worktree", "list")


class TestUs1FaultOutcomes:
    # Outcomes (T011) ----------------------------------------------------

    def test_a_fault_a_test_catches_is_killed_and_names_the_test(self, env: Env) -> None:
        """C1."""
        p = env.patch("double", "src/mod.py", "x * 2", "x * 3")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == f"✓ F1 killed at {env.short()}: 1 of 3 selected tests failed with the fault"
        assert out[1] == "  tests.cases::test_double_multiplies"
        assert env.record("F1")["failed"] == ["tests.cases::test_double_multiplies"]

    def test_a_fault_no_test_catches_survives_and_names_the_reviewer(self, env: Env) -> None:
        """C2."""
        p = env.patch("other", "src/other.py", "'other'", "'Other'")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == f"⚠ F1 survived at {env.short()}: all 3 selected tests passed with the fault"
        assert out[1] == (
            "  A testing reviewer decides whether this is a gap, an equivalent fault, or an escalation."
        )
        assert out[-2] == f"1 fault at {env.short()}: 0 killed, 1 survived, 0 invalid, 0 inconclusive"
        assert out[-1] == "No threshold applies. A reviewer reads each survivor."

    def test_a_fault_that_breaks_the_build_is_invalid_and_never_reads_the_baseline_report(
        self, env: Env,
    ) -> None:
        """C3 and C30: the baseline wrote a passing report, and a fault that
        writes none must not be read against it."""
        p = env.patch("syntax", "src/mod.py", "VALUE = 1", "VALUE = 1  # SYNTAX(")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == "✗ F1 invalid: the run reported no test result (exit 4, no JUnit report)"
        assert out[1] == "  The fault broke the build or an import, so it says nothing about the tests."
        rec = env.record("F1")
        assert (rec["outcome"], rec["exit"], rec["report_file"]) == ("invalid", 4, None)
        assert not (env.faults / "F1.xml").exists()

    def test_errors_and_no_failure_are_invalid(self, env: Env) -> None:
        """C4: a failed setup isn't counted as a killed fault."""
        p = env.patch("setup", "src/mod.py", "VALUE = 1", "VALUE = 1  # ERROR_SETUP")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0].startswith("✗ F1 invalid: 3 tests reported errors and none failed")
        assert env.record("F1")["errored"] == [
            "tests.cases::test_value_is_one", "tests.cases::test_double_multiplies",
            "tests.other::test_other_is_defined",
        ]

    def test_a_failure_beside_an_error_is_killed(self, env: Env) -> None:
        """C26."""
        p = env.patch("both", "src/mod.py", "x * 2", "x * 3  # ERROR_OTHER")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0].startswith("✓ F1 killed")
        assert env.record("F1")["errored"] == ["tests.other::test_other_is_defined"]

    def test_exit_zero_with_no_report_is_inconclusive(self, env: Env) -> None:
        """C38."""
        p = env.patch("noreport", "src/mod.py", "VALUE = 1", "VALUE = 1  # EXIT0_NOREPORT")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == (
            "? F1 inconclusive: the run exited 0 and wrote no JUnit report, "
            "so the command may be missing its report flag"
        )

    @pytest.mark.parametrize("marker", ["TRUNCATE", "NOCASES"])
    def test_a_report_wfctl_cant_read_is_inconclusive(self, env: Env, marker: str) -> None:
        """C47: a truncated report, or one with no testcase, has no failures
        in it, and must not read as survived."""
        p = env.patch("bad", "src/mod.py", "VALUE = 1", f"VALUE = 1  # {marker}")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0].startswith("? F1 inconclusive: the JUnit report couldn't be read (")
        assert env.record("F1")["outcome"] == "inconclusive"

    # Refusals and rejections (T012) -----------------------------------

    @pytest.mark.parametrize(
        ("path", "old", "new"),
        [("tests/cases.json", "x * 2", "x * 3"), ("run_tests.py", "sys.exit(4)", "sys.exit(0)")],
        ids=["test-file", "configuration"],
    )
    def test_a_fault_that_changes_a_test_path_is_invalid_and_never_runs(
        self, env: Env, path: str, old: str, new: str,
    ) -> None:
        """C5 and C41."""
        p = env.patch("t", path, old, new)
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == f"✗ F1 invalid: the patch changes {path}, and a fault must leave the tests unchanged"
        assert env.record("F1")["exit"] is None
        assert not (env.faults / "F1.log").exists()

    def test_a_patch_that_doesnt_apply_is_invalid(self, env: Env) -> None:
        """C7."""
        p = env.patch("stale", "src/mod.py", "x * 2", "x * 3")
        (env.repo / "src" / "mod.py").write_text(MOD.replace("\n\ndef double", "\n# moved\ndef double"))
        git(env.repo, "commit", "-qam", "move on")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0] == f"✗ F1 invalid: the patch doesn't apply to {env.short()}"

    def test_a_failing_baseline_makes_every_fault_inconclusive(self, env: Env) -> None:
        """C8: a fault can't be judged against tests that already fail."""
        (env.repo / "src" / "mod.py").write_text(MOD.replace("VALUE = 1", "VALUE = 2"))
        git(env.repo, "commit", "-qam", "break a test")
        p1 = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        p2 = env.patch("b", "src/other.py", "'other'", "'Other'")
        code, out = fault_cmd("run", str(p1), str(p2))
        assert code == 0, out
        assert out[:3] == [
            "? F1 inconclusive: the selected tests failed without the fault (1 failure)",
            "? F2 inconclusive: the selected tests failed without the fault (1 failure)",
            "  Fix the baseline first, since a fault can't be judged against failing tests.",
        ]
        assert not (env.faults / "F1.log").exists()

    def test_uncommitted_tracked_changes_refuse_and_an_untracked_file_doesnt(self, env: Env) -> None:
        """C13 and C28: a run tests a commit, and the patch file itself is
        often untracked in the worktree."""
        p = fault(env.repo, "src/mod.py", "x * 2", "x * 3", env.repo / "F.patch")
        (env.repo / "src" / "other.py").write_text(OTHER + "# edit\n")
        git(env.repo, "add", "src/other.py")
        code, out = fault_cmd("run", str(p))
        assert code == 1
        assert out == ["✗ The worktree has uncommitted changes. A fault run tests a commit, so commit them first."]
        git(env.repo, "reset", "-q", "--hard")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[0].startswith("✓ F1 killed")

    def test_a_missing_patch_refuses_before_any_copy(self, env: Env) -> None:
        """C37."""
        missing = env.tmp / "F-mode.patch"
        code, out = fault_cmd("run", str(missing))
        assert code == 1
        assert out == [f"✗ Can't read {missing}: No such file or directory"]
        assert not (env.faults / "work").exists()

    # Isolation and reset (T013) ---------------------------------------

    def test_a_batch_leaves_the_worktree_as_it_was_and_removes_its_copy(self, env: Env) -> None:
        """C11."""
        before = snapshot(env.repo)
        p1 = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        p2 = env.patch("b", "src/other.py", "'other'", "'Other'")
        code, out = fault_cmd("run", str(p1), str(p2))
        assert code == 0, out
        assert snapshot(env.repo) == before
        assert list((env.faults / "work").iterdir()) == []

    def test_the_copy_is_back_at_the_commit_between_faults(
        self, env: Env, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """C29: the first fault changes a tracked file and creates an
        untracked one and an ignored one. The second fault's command sees only
        its own change and the environment the baseline built."""
        dump = env.tmp / "dump.txt"
        monkeypatch.setenv("FAULT_FIXTURE_DUMP", str(dump))
        first = env.tmp / "first.patch"
        first.write_text(
            fault(env.repo, "src/mod.py", "x * 2", "x * 3", env.tmp / "m.patch").read_text()
            + new_file("src/new.py", "NEW = 1", env.tmp / "n.patch").read_text()
            + new_file("src/x.local", "ignored", env.tmp / "l.patch").read_text()
        )
        second = env.patch("b", "src/other.py", "'other'", "'Other'  # DUMP_STATE")
        code, out = fault_cmd("run", str(first), str(second))
        assert code == 0, out
        assert out[0].startswith("✓ F1 killed")
        assert dump.read_text().splitlines() == [" M src/other.py", "!! env/"]

    @pytest.mark.parametrize("mode", ["import", "make"])
    def test_a_build_from_one_fault_isnt_reused_by_the_next(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, mode: str,
    ) -> None:
        """C42 and C44: the first fault is the same size as the source, and
        runs in the same second as the reset. A cache keyed on mtime and size,
        or on a whole-second mtime, would serve the first fault's build to the
        second fault and record it killed."""
        env = make_env(tmp_path, monkeypatch, mode=mode)
        p1 = env.patch("a", "src/mod.py", "VALUE = 1", "VALUE = 7")
        p2 = env.patch("b", "src/other.py", "'other'", "'Other'")
        code, out = fault_cmd("run", str(p1), str(p2))
        assert code == 0, out
        assert [line.split(" at ")[0] for line in out if line[:1] in "✓⚠✗?"] == [
            "✓ F1 killed", "⚠ F2 survived",
        ]

    # The trunk (T014) -------------------------------------------------

    def test_the_trunks_command_runs_and_a_branch_that_differs_is_named(self, env: Env) -> None:
        """C14 and C35: the branch is what the agent edits, so it can't choose
        the command."""
        branch_key = {**faults_key(), "command": ["python3", "run_tests.py", "-x", "--junitxml={report}"]}
        (env.repo / "wfctl.json").write_text(json.dumps({"faults": branch_key}))
        git(env.repo, "commit", "-qam", "branch key")
        p = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        code, out = fault_cmd("run", str(p))
        assert code == 0, out
        assert out[:3] == [
            "⚠ This branch's faults key differs from origin/main's, so wfctl runs origin/main's.",
            f"  this branch: {json.dumps(branch_key)}",
            f"  origin/main: {json.dumps(faults_key())}",
        ]
        rec = env.record("F1")
        assert rec["config_ref"] == "origin/main"
        assert "-x" not in rec["command"]

    def test_a_trunk_with_no_faults_key_refuses(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """C15."""
        env = make_env(tmp_path, monkeypatch, wfctl_json={})
        code, out = fault_cmd("run", str(env.patch("a", "src/mod.py", "x * 2", "x * 3")))
        assert code == 1
        assert out == [
            "✗ wfctl.json on origin/main has no faults key. Add one with the test command and its report flag."
        ]

    def test_a_malformed_trunk_key_refuses_with_the_check_config_finding(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """C22."""
        env = make_env(tmp_path, monkeypatch, wfctl_json={"faults": {"command": ["t", "{report}"]}})
        code, out = fault_cmd("run", str(env.patch("a", "src/mod.py", "x * 2", "x * 3")))
        assert code == 1
        assert out == ["✗ wfctl.json on origin/main: faults.tests is missing or empty"]

    def test_a_trunk_wfctl_json_that_isnt_json_refuses(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """C36."""
        env = make_env(tmp_path, monkeypatch, wfctl_text='{"faults": {"command": [] "tests": []}}\n')
        code, out = fault_cmd("run", str(env.patch("a", "src/mod.py", "x * 2", "x * 3")))
        assert code == 1
        assert len(out) == 1 and out[0].startswith("✗ can't read wfctl.json on origin/main (Expecting ")

    def test_no_trunk_refuses_with_the_review_message(self, env: Env) -> None:
        """C36."""
        p = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        git(env.repo, "remote", "remove", "origin")
        git(env.repo, "branch", "-D", "main")
        code, out = fault_cmd("run", str(p))
        assert code == 1
        assert out == ["✗ can't find the trunk branch; set trunk in wfctl.json"]

    # Records (T015) ---------------------------------------------------

    def test_the_record_names_the_commit_the_patch_and_the_command(self, env: Env) -> None:
        """C12."""
        p = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        code, out = fault_cmd("run", str(p), "--tests", "test_double_multiplies")
        assert code == 0, out
        rec = env.record("F1")
        report = str(env.faults / "F1.xml")
        assert {k: rec[k] for k in (
            "id", "kind", "outcome", "commit", "patch", "patch_file", "patch_sha256", "tests",
            "command", "config_ref", "report_file", "failed", "errored", "baseline", "exit",
        )} == {
            "id": "F1", "kind": "fault", "outcome": "killed", "commit": env.head(),
            "patch": str(p), "patch_file": "F1.patch",
            "patch_sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            "tests": ["test_double_multiplies"],
            "command": ["python3", "run_tests.py", f"--junitxml={report}", "test_double_multiplies"],
            "config_ref": "origin/main", "report_file": "F1.xml",
            "failed": ["tests.cases::test_double_multiplies"], "errored": [], "baseline": 1, "exit": 1,
        }
        assert rec["reason"] == "1 of 1 selected tests failed with the fault"
        assert isinstance(rec["seconds"], float)
        assert rec["started"] <= rec["finished"]
        assert rec["wfctl"]

    def test_the_kept_patch_reruns_to_the_same_outcome_after_the_original_is_gone(self, env: Env) -> None:
        """C33: a reviewer reruns a fault from the state directory, since the
        agent's patch may have been in `/tmp`."""
        p = env.patch("a", "src/mod.py", "x * 2", "x * 3")
        data = p.read_bytes()
        fault_cmd("run", str(p))
        p.unlink()
        kept = env.faults / "F1.patch"
        assert kept.read_bytes() == data
        code, out = fault_cmd("run", str(kept))
        assert code == 0, out
        assert env.record("F2")["outcome"] == env.record("F1")["outcome"] == "killed"
        assert env.record("F2")["patch_sha256"] == env.record("F1")["patch_sha256"]


def write_record(faults: Path, fid: str, **fields: Any) -> None:
    """A record as `fault run` writes one, with `fields` replacing any key."""
    record = {
        "id": fid, "kind": "fault", "outcome": "killed", "reason": "x", "commit": "0" * 40,
        "patch": "p", "patch_file": f"{fid}.patch", "patch_sha256": "0" * 64, "tests": [],
        "command": [], "config_ref": "origin/main", "report_file": None, "failed": ["t::a"],
        "errored": [], "baseline": 3, "exit": 1, "seconds": 0.1,
        "started": "2026-12-06T14:02:00Z", "finished": "2026-12-06T14:02:01Z", "wfctl": "0",
    }
    record.update(fields)
    faults.mkdir(parents=True, exist_ok=True)
    (faults / f"{fid}.json").write_text(json.dumps(record))


class TestUs4List:
    def test_a_branch_with_no_records_says_so(self, env: Env) -> None:
        code, out = fault_cmd("list")
        assert code == 0
        assert out == ["No faults or probes recorded for this branch."]

    def test_a_record_from_an_older_commit_names_its_commit_and_head(self, env: Env) -> None:
        """C19: a reviewer must not read a result from an earlier commit as
        one about HEAD."""
        fault_cmd("run", str(env.patch("a", "src/mod.py", "x * 2", "x * 3")))
        old = env.short()
        (env.repo / "src" / "other.py").write_text(OTHER + "# later\n")
        git(env.repo, "commit", "-qam", "later")
        fault_cmd("run", str(env.patch("b", "src/mod.py", "VALUE = 1", "VALUE = 1  # SYNTAX(")))
        fault_cmd("run", str(env.patch("c", "src/other.py", "'other'", "'Other'")))
        code, out = fault_cmd("list")
        assert code == 0
        new = env.short()
        assert out == [
            f"F1  killed        {old}  older commit, HEAD is now {new}",
            f"F2  invalid       {new}  the run reported no test result (exit 4, no JUnit report)",
            f"F3  survived      {new}  0 of 3 failed",
        ]

    def test_counts_and_probe_lines_follow_the_contract(self, env: Env) -> None:
        head = env.head()
        write_record(env.faults, "F1", commit=head, failed=["t::a", "t::b", "t::c", "t::d"])
        write_record(env.faults, "P1", kind="probe", outcome="failed", reason="1 probe test failed",
                     commit=head, baseline=None)
        write_record(env.faults, "F10", commit=head, failed=["t::a"])
        code, out = fault_cmd("list")
        assert out == [
            f"F1  killed        {head[:7]}  4 tests failed",
            f"F10 killed        {head[:7]}  1 test failed",
            f"P1  failed        {head[:7]}  candidate finding: 1 probe test failed",
        ]

    def test_an_interrupted_reservation_shows_as_never_finished(self, env: Env) -> None:
        """Lock content left with no run holding the lock means a run was
        killed, and its reserved IDs have no record yet."""
        head = env.head()
        env.faults.mkdir(parents=True)
        (env.faults / "run.lock").write_text(json.dumps({
            "pid": 1, "started": "2026-12-06T14:02:00Z", "run": "20261206T140200Z-1",
            "commit": head, "command": [], "config_ref": "origin/main",
            "pending": {"F8": {"kind": "fault", "patch": "p", "patch_file": "F8.patch",
                               "patch_sha256": "0", "tests": []}},
            "child_pgid": None, "child_started": None,
        }))
        code, out = fault_cmd("list")
        assert code == 0
        assert len(out) == 1
        assert out[0].startswith(f"F8  inconclusive  {head[:7]}  started ")
        assert out[0].endswith(", never finished, no outcome recorded")

    @pytest.mark.parametrize(
        ("fields", "why"),
        [
            ({"outcome": "equivalent"}, "outcome 'equivalent' isn't one wfctl records"),
            ({"kind": "probe", "outcome": "killed"}, "outcome 'killed' isn't one wfctl records"),
            ({"commit": None}, "it has no commit"),
        ],
        ids=["equivalent", "wrong-kind", "no-commit"],
    )
    def test_a_record_wfctl_doesnt_write_is_unreadable_not_shown(
        self, env: Env, fields: dict, why: str,
    ) -> None:
        """C25: `equivalent` is a reviewer's judgment in #879's report, never a
        wfctl record, so a record carrying it is never listed as an outcome."""
        write_record(env.faults, "F9", **fields)
        if fields.get("commit", "") is None:
            rec = json.loads((env.faults / "F9.json").read_text())
            del rec["commit"]
            (env.faults / "F9.json").write_text(json.dumps(rec))
        (env.faults / "F7.json").write_text("{not json")
        code, out = fault_cmd("list")
        assert code == 0
        assert out == [
            "✗ F7.json is unreadable: it isn't valid JSON",
            f"✗ F9.json is unreadable: {why}",
        ]

    @pytest.mark.parametrize("command", ["run", "probe"])
    def test_no_option_sets_an_outcome(self, command: str) -> None:
        """C25: wfctl reads every outcome from the test report, so the caller
        has no way to supply one."""
        result = runner.invoke(app, ["fault", command, "--help"])
        assert result.exit_code == 0, result.output
        options = set(re.findall(r"--[a-z][a-z-]*", result.output))
        assert options == {"--tests", "--help"}

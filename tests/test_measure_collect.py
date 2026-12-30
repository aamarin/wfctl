"""Automatic collection: the label history it reads, and the commands that run it."""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.fixtures.measure import builders as b
from tests.test_review import commit, git, report, review_repo
from wfctl.cli import app
from wfctl.core import private_dir
from wfctl.evidence._measure import _collect
from wfctl.tracker import _tracker

runner = CliRunner()
BRANCH = "637-x"
T = "2026-12-10T{:02d}:00:00Z"
SKIPPED = "⚠ measurement skipped: couldn't read #637's label history"
COMMANDS = ("review check", "end", "pre-open")

_FAKE_GH = r"""#!/usr/bin/env bash
expr=""
while [[ $# -gt 0 ]]; do
  if [[ "$1" == "--jq" ]]; then expr="$2"; shift; fi
  shift
done
[[ "${FAKE_EXIT:-0}" != 0 ]] && exit "$FAKE_EXIT"
printf '%s' "$FAKE_STDOUT" | jq -r "$expr"
"""

_needs_jq = pytest.mark.skipif(shutil.which("jq") is None, reason="needs jq to stand in for gh's --jq")


def _label_events(tmp_path: Path, timeline: list[dict], *, exit: int = 0) -> subprocess.CompletedProcess:
    gh = tmp_path / "gh"
    gh.write_text(_FAKE_GH)
    gh.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
           "FAKE_EXIT": str(exit), "FAKE_STDOUT": json.dumps(timeline)}
    script = _tracker.builtin_backend_dir() / "github-label-events.sh"
    return subprocess.run(["bash", str(script), "1143", "measure"],
                          capture_output=True, text=True, env=env)


def _event(event: str, at: str, label: str = "measure") -> dict:
    return {"event": event, "created_at": at, "label": {"name": label}}


@_needs_jq
def test_label_events_prints_each_change_to_the_named_label_with_its_time(tmp_path: Path) -> None:
    """An interval starts when the label was added, so another label's changes
    and the timeline's other events must not change it."""
    result = _label_events(tmp_path, [
        _event("labeled", "2026-12-10T01:31:55Z"),
        _event("labeled", "2026-12-10T02:00:00Z", label="bug"),
        {"event": "commented", "created_at": "2026-12-10T03:00:00Z"},
        _event("unlabeled", "2026-12-11T09:00:00Z"),
    ])
    assert result.returncode == 0
    assert result.stdout == "labeled\t2026-12-10T01:31:55Z\nunlabeled\t2026-12-11T09:00:00Z\n"


@_needs_jq
def test_label_events_fails_when_the_timeline_cannot_be_read(tmp_path: Path) -> None:
    """Exit 0 with no output means the label was never added, so a failed query
    has to exit non-zero."""
    result = _label_events(tmp_path, [], exit=1)
    assert result.returncode != 0
    assert result.stdout == ""


def test_the_github_backend_declares_label_events() -> None:
    config = json.loads((_tracker.builtin_backend_dir() / "github.json").read_text())
    assert config["verbs"]["label-events"] == [
        "bash", "{backend_dir}/github-label-events.sh", "{id}", "{label}"]
    assert _tracker.validate_config(config) == []


def test_a_label_events_template_without_the_label_is_a_finding() -> None:
    """Without `{label}`, the backend can't tell which label to report, and
    measurement would start at whichever label was added first."""
    errs = _tracker.validate_config({"verbs": {"label-events": ["true", "{id}"]}})
    assert any("['label'] missing" in e for e in errs)


# --- the commands that collect -------------------------------------------------


class Branch:
    def __init__(self, repo: Path, folder: Path, logs: Path, history: Path) -> None:
        self.repo, self.folder, self.logs, self.history = repo, folder, logs, history

    @property
    def measured(self) -> Path:
        """Where the branch's measurement goes, which is never the spec folder."""
        return private_dir(self.repo, BRANCH) / "measurement"

    def label(self, *changes: tuple[str, int]) -> None:
        self.history.write_text("".join(f"{event}\t{T.format(hour)}\n" for event, hour in changes))

    def call(self, message_id: str, hour: int, *, output: int = 4) -> None:
        b.write_session(self.logs, message_id,
                        [b.call(T.format(hour), message_id, branch=BRANCH, tokens=(1, 2, 3, output))])

    def backend(self, verbs: dict) -> None:
        folder = self.repo / ".agents" / "trackers"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "fake.json").write_text(json.dumps({"verbs": verbs}))
        (self.repo / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))

    def calls(self) -> set[str]:
        path = self.measured / "measurement-records.jsonl"
        if not path.exists():
            return set()
        rows = [json.loads(line) for line in path.read_text().splitlines()[1:]]
        return {row["id"] for row in rows if row["kind"] == "call"}

    def run(self, command: str) -> tuple[int, str]:
        if command == "review check":
            return self._review_check()
        if command == "end":
            runner.invoke(app, ["start"])
        result = runner.invoke(app, command.split())
        return result.exit_code, result.output

    def _review_check(self) -> tuple[int, str]:
        commit(self.repo, f"change-{len(git(self.repo, 'log', '--oneline').splitlines())}")
        started = runner.invoke(app, ["review", "start", "security"])
        assert started.exit_code == 0, started.output
        lines = started.output.splitlines()
        reports = Path(next(x for x in lines if x.startswith("reports: ")).removeprefix("reports: "))
        head = git(self.repo, "rev-parse", "HEAD")
        for reviewer in ("s1", "s2", "s3"):
            (reports / f"{reviewer}.md").write_text(report(head))
        result = runner.invoke(app, ["review", "check", "security"])
        return result.exit_code, result.output


@pytest.fixture
def branch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Branch:
    repo = review_repo(tmp_path, monkeypatch)
    commit(repo, "change")
    specs = tmp_path / "specs"
    (specs / BRANCH).mkdir(parents=True)
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(specs))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.chdir(repo)
    (repo / ".git" / "info" / "exclude").write_text(".agents/\n.wf-skills-manifest.json\n")
    logs = b.log_folder(tmp_path / "home" / ".claude" / "projects", repo.resolve())
    logs.mkdir(parents=True)
    found = Branch(repo, specs / BRANCH, logs, tmp_path / "history.tsv")
    found.backend({"label-events": ["sh", "-c", 'cat "$0"', str(found.history), "{id}", "{label}"]})
    found.label(("labeled", 1))
    found.call("m1", 2)
    return found


@pytest.mark.parametrize("command", COMMANDS)
def test_each_command_collects_for_a_labelled_issue_and_says_nothing(command: str, branch: Branch) -> None:
    """C20."""
    _, out = branch.run(command)

    assert branch.calls() == {"m1"}
    assert list(branch.folder.glob("measurement*")) == []
    assert "measure" not in out


@pytest.mark.parametrize("command", COMMANDS)
def test_nothing_is_collected_for_an_issue_that_never_had_the_label(command: str, branch: Branch) -> None:
    """C19. Measurement is opt-in."""
    branch.label()

    _, out = branch.run(command)

    assert [*branch.folder.glob("measurement*"), *branch.measured.glob("measurement*")] == []
    assert "measure" not in out


def test_removing_the_label_stops_collection_and_keeps_what_was_collected(branch: Branch) -> None:
    """C49."""
    branch.run("end")
    before = (branch.measured / "measurement-records.jsonl").read_bytes()
    branch.label(("labeled", 1), ("unlabeled", 3))
    branch.call("m2", 4, output=100)

    for command in COMMANDS:
        branch.run(command)
    assert (branch.measured / "measurement-records.jsonl").read_bytes() == before

    result = runner.invoke(app, ["measure"])
    assert result.exit_code == 0, result.output
    summary = json.loads((branch.measured / "measurement.json").read_text())
    assert (branch.measured / "measurement.md").is_file()
    assert [(i["source"], i["start"], i["end"]) for i in summary["intervals"]] == [
        ("label", T.format(1), T.format(3))]
    assert summary["values"]["tokens.output"]["value"] == 4


@pytest.mark.parametrize("command", COMMANDS)
@pytest.mark.parametrize("failure", ["tracker", "no-verb"])
def test_an_unreadable_label_history_skips_the_collection_with_one_warning(
    command: str, failure: str, branch: Branch,
) -> None:
    """C22 and C36. The command's own result has to stay the same."""
    branch.label()
    expected, _ = branch.run(command)
    if failure == "tracker":
        branch.history.unlink()
    else:
        branch.backend({"list": ["true"]})

    code, out = branch.run(command)

    assert code == expected
    assert out.count(SKIPPED) == 1, out
    assert [*branch.folder.glob("measurement*"), *branch.measured.glob("measurement*")] == []


@pytest.mark.parametrize("command", COMMANDS)
def test_a_collection_that_cannot_write_warns_once(command: str, branch: Branch) -> None:
    """C22."""
    branch.label()
    expected, _ = branch.run(command)
    branch.label(("labeled", 1))
    (branch.measured / "measurement-records.jsonl").mkdir(parents=True)

    code, out = branch.run(command)

    assert code == expected
    assert out.count("⚠ measurement skipped") == 1, out


def test_a_collection_commits_and_pushes_nothing_and_calls_no_model(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C21. It runs unattended, from the hook that restarts a session too."""
    from wfctl import evidence

    ran: list[list[str]] = []
    popen = subprocess.Popen

    def record(args, *rest, **options):
        ran.append([str(a) for a in args])
        return popen(args, *rest, **options)

    monkeypatch.setattr(subprocess, "Popen", record)

    assert evidence.collect_if_enrolled(branch.repo, BRANCH) is None

    assert branch.calls() == {"m1"}
    assert not [a for a in ran if a[0] in ("claude", "codex")]
    assert not [a for a in ran if a[0] == "git" and {"commit", "push"} & set(a)]


@pytest.mark.parametrize("stored", [True, False], ids=["stored-label", "nothing-stored"])
@pytest.mark.parametrize("failure", ["tracker", "no-verb"])
def test_a_run_by_hand_measures_without_the_label_history(
    failure: str, stored: bool, branch: Branch,
) -> None:
    """C50."""
    if stored:
        assert runner.invoke(app, ["measure"]).exit_code == 0
    if failure == "tracker":
        branch.history.unlink()
    else:
        branch.backend({"list": ["true"]})

    result = runner.invoke(app, ["measure"])

    assert result.exit_code == 0, result.output
    assert result.output.count(
        "⚠ couldn't read #637's label history; using the intervals already stored") == 1
    summary = json.loads((branch.measured / "measurement.json").read_text())
    assert [i["source"] for i in summary["intervals"]] == ["label" if stored else "recovery"]


def _rows(branch: Branch) -> list[dict]:
    path = branch.measured / "measurement-records.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()[1:]]


def _rewrite(branch: Branch, change) -> None:
    path = branch.measured / "measurement-records.jsonl"
    header, *rows = path.read_text().splitlines()
    path.write_text("".join(line + "\n" for line in [header, *change([json.loads(r) for r in rows])]))


def test_a_label_added_after_a_run_by_hand_limits_what_is_measured(branch: Branch) -> None:
    """The whole branch is measured only while it has never been labelled, as
    the `measure` contract says, so a run by hand before the label doesn't keep
    it measured for good."""
    branch.label()
    assert runner.invoke(app, ["measure"]).exit_code == 0
    branch.label(("labeled", 3))
    branch.call("m2", 4)

    assert runner.invoke(app, ["measure"]).exit_code == 0

    summary = json.loads((branch.measured / "measurement.json").read_text())
    assert [i["source"] for i in summary["intervals"]] == ["label"]
    assert summary["values"]["tokens.output"]["value"] == 4


def test_the_pr_keeps_the_time_it_was_first_seen(branch: Branch, monkeypatch: pytest.MonkeyPatch) -> None:
    """A run after the label comes off would otherwise move the PR outside the
    interval, and `pr_opened` would read unavailable."""
    from wfctl.evidence._measure import _sources
    monkeypatch.setattr(_sources, "read_text", lambda *args: ("#41 title", 0))
    assert runner.invoke(app, ["measure"]).exit_code == 0
    _rewrite(branch, lambda rows: [json.dumps({**r, "ts": T.format(2)} if r["id"] == "pr/41" else r,
                                              sort_keys=True) for r in rows])

    assert runner.invoke(app, ["measure"]).exit_code == 0

    assert [r["ts"] for r in _rows(branch) if r["id"] == "pr/41"] == [T.format(2)]


def test_stored_passes_are_rebuilt_on_each_collection(branch: Branch) -> None:
    """A pass is derived from records that are kept, so a pass an older rule
    inferred is dropped rather than published for good."""
    assert runner.invoke(app, ["measure"]).exit_code == 0
    _rewrite(branch, lambda rows: [json.dumps(r, sort_keys=True) for r in rows] + [json.dumps(
        {"kind": "review-pass", "id": "plan/stale", "ts": T.format(1), "source": "agent", "type": "plan",
         "session": None, "writer": None, "recorded": True, "attribution": "inferred", "verdict": None,
         "reason": None, "from_fixes": None, "inputs": None, "severities": None,
         "method": {"wfctl": None, "bundle": None, "trunk_config": None}})])

    assert runner.invoke(app, ["measure"]).exit_code == 0

    assert [r["id"] for r in _rows(branch) if r["kind"] == "review-pass"] == []


def test_a_label_change_whose_time_isnt_a_time_is_skipped(branch: Branch) -> None:
    """The time is stored and later parsed, so one bad line from a backend
    would otherwise fail every later run, even after the backend is fixed."""
    branch.history.write_text(f"labeled\tyesterday\nlabeled\t{T.format(1)}\n")

    result = runner.invoke(app, ["measure"])

    assert result.exit_code == 0, result.output
    assert [r["start"] for r in _rows(branch) if r["kind"] == "enrollment"] == [T.format(1)]


def test_logs_are_read_from_claude_config_dir_when_it_is_set(
    branch: Branch, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Claude Code writes its projects folder under `CLAUDE_CONFIG_DIR` when it is set."""
    moved = tmp_path / "config"
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(moved))
    logs = b.log_folder(moved / "projects", branch.repo.resolve())
    logs.mkdir(parents=True)
    b.write_session(logs, "m9", [b.call(T.format(2), "m9", branch=BRANCH)])

    assert runner.invoke(app, ["measure"]).exit_code == 0

    assert branch.calls() == {"m9"}


def test_a_branch_name_git_would_refuse_is_refused(branch: Branch, tmp_path: Path) -> None:
    """The name becomes a folder under the spec root, so `../` would write outside it."""
    result = runner.invoke(app, ["measure", "../outside"])

    assert result.exit_code != 0
    assert not (tmp_path / "outside").exists()
    assert not (tmp_path / "specs" / ".." / "outside").exists()


def test_a_merged_branch_counts_only_its_own_commits(branch: Branch) -> None:
    """After a merge the branch is an ancestor of the trunk, so excluding the
    trunk would exclude everything, and following first parents alone walks
    the trunk's history."""
    from wfctl.evidence._measure import _sources
    own = {git(branch.repo, "rev-parse", "HEAD")}
    git(branch.repo, "checkout", "-q", "main")
    commit(branch.repo, "on-main")
    git(branch.repo, "merge", "-q", "--no-ff", "-m", "merge", BRANCH)

    found = _sources.commit_records(branch.repo, BRANCH, "main")

    assert {r["sha"] for r in found} == own


def test_a_commit_time_is_kept_in_utc(branch: Branch, monkeypatch: pytest.MonkeyPatch) -> None:
    """Run times are UTC, and the two are compared, so a commit six hours west
    of UTC would otherwise sort as six hours earlier."""
    from wfctl.evidence._measure import _sources
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2026-12-10T01:00:00-06:00")
    west = commit(branch.repo, "west")

    found = _sources.commit_records(branch.repo, BRANCH, "main")

    assert [r["ts"] for r in found if r["sha"] == west] == ["2026-12-10T07:00:00Z"]


def test_a_branch_name_git_would_expand_is_refused(branch: Branch) -> None:
    """`check-ref-format --branch` expands `@{-1}` to the branch checked out
    before, so the folder written would belong to another branch."""
    result = runner.invoke(app, ["measure", "@{-1}"])

    assert result.exit_code != 0
    assert "isn't a branch name" in result.output


@pytest.mark.parametrize("name", ["HEAD", "@"])
def test_a_name_git_reads_as_another_ref_is_refused(branch: Branch, name: str) -> None:
    """Each passes the ref format check, and git reads each as the current
    commit, so the folder written would hold another branch's measurement."""
    result = runner.invoke(app, ["measure", name])

    assert result.exit_code != 0
    assert "isn't a branch name" in result.output


def test_a_tag_of_the_same_name_is_not_measured_as_the_branch(branch: Branch) -> None:
    """Git reads a bare name as a tag before a branch, so a tag sharing the
    branch's name would have given the measurement the tag's commits."""
    from wfctl.evidence._measure import _sources
    subprocess.run(["git", "-C", str(branch.repo), "tag", BRANCH, "main"], check=True, capture_output=True)
    own = commit(branch.repo, "own")

    found = _sources.commit_records(branch.repo, BRANCH, "main")

    assert own in {r["sha"] for r in found}


def test_a_tag_named_like_the_branchs_full_ref_is_not_measured_once_the_branch_is_deleted(
        branch: Branch) -> None:
    """`rev-parse` reads `refs/heads/<branch>` as `refs/tags/refs/heads/<branch>`
    when the branch is gone, so a tag of that name was measured in place of
    `origin/<branch>`."""
    from wfctl.evidence._measure import _sources
    own = commit(branch.repo, "own")
    for args in (["update-ref", f"refs/remotes/origin/{BRANCH}", "HEAD"], ["checkout", "-q", "main"],
                 ["branch", "-q", "-D", BRANCH], ["tag", f"refs/heads/{BRANCH}", "main"]):
        subprocess.run(["git", "-C", str(branch.repo), *args], check=True, capture_output=True)

    found = _sources.commit_records(branch.repo, BRANCH, "main")

    assert own in {r["sha"] for r in found}


def test_the_head_is_origins_once_the_local_branch_is_deleted(branch: Branch) -> None:
    """A branch is measured after its worktree is removed, and the local branch
    usually goes with it, so the head comes from `origin/<branch>`."""
    from wfctl.evidence._measure import _sources
    own = commit(branch.repo, "own")
    for args in (["update-ref", f"refs/remotes/origin/{BRANCH}", "HEAD"], ["checkout", "-q", "main"],
                 ["branch", "-q", "-D", BRANCH]):
        subprocess.run(["git", "-C", str(branch.repo), *args], check=True, capture_output=True)

    found = _sources.extraction_record(branch.repo, None, branch=BRANCH, cutoff="2026-12-10T01:00:00Z",
                                       extractor="wfctl", trunk_ref=None)

    assert found["head"] == own


def test_a_commit_id_is_not_measured_as_a_branch(branch: Branch) -> None:
    """A short commit ID passes the ref format check, and git reads it as that commit."""
    from wfctl.evidence._measure import _sources
    sha = commit(branch.repo, "own")

    assert _sources.commit_records(branch.repo, sha[:8], "main") == []


def test_a_name_starting_with_a_dash_is_refused(branch: Branch) -> None:
    """`check-ref-format refs/heads/-x` passes, and `git branch` refuses the name.
    The command line reads `-x` as an option, so the check is called directly."""
    from wfctl.evidence._measure import _collect

    with pytest.raises(ValueError, match="isn't a branch name"):
        _collect.collect(branch.repo, "-x")


def test_the_head_is_the_branchs_not_a_tags_of_the_same_name(branch: Branch) -> None:
    """The head was looked up by the bare name too, which git reads as a tag first."""
    from wfctl.evidence._measure import _sources
    subprocess.run(["git", "-C", str(branch.repo), "tag", BRANCH, "main"], check=True, capture_output=True)
    own = commit(branch.repo, "own")

    found = _sources.extraction_record(branch.repo, None, branch=BRANCH, cutoff="2026-12-10T01:00:00Z",
                                       extractor="wfctl", trunk_ref=None)

    assert found["head"] == own


def test_a_plan_review_section_stays_after_its_scan_is_gone(branch: Branch) -> None:
    """Passes are rebuilt on every collection, so a section that was never kept
    as a record lost its verdict and counts when the scan file went away.

    Two sections, because #1038 compares plan review rounds per branch before
    and after #1039, and a count that kept only the last section would read
    every branch as one round."""
    scan = branch.folder / "scans" / "plan-review.md"
    scan.parent.mkdir(parents=True)
    scan.write_text(
        "## Review 2026-12-10T01:00Z\n\n- Verdict: unsatisfied\n- Open: BLOCKER 1 · MAJOR 3\n\n"
        "## Review 2026-12-10T02:00Z\n\n- Verdict: satisfied\n- Open: BLOCKER 0 · MAJOR 2\n"
    )
    _collect.collect(branch.repo, BRANCH)
    before = [r for r in _collect.collect(branch.repo, BRANCH).summary["reviews"] if r["type"] == "plan"]
    scan.unlink()

    after = [r for r in _collect.collect(branch.repo, BRANCH).summary["reviews"] if r["type"] == "plan"]

    assert [(r["ended"], r["findings"]) for r in after] == [
        ("unsatisfied", {"blocker": 1, "major": 3}),
        ("satisfied", {"blocker": 0, "major": 2}),
    ]
    assert after == before


def test_a_scan_path_that_is_a_pipe_does_not_stall_a_collection(branch: Branch) -> None:
    """Opening a pipe with no writer waits forever, and no error is raised."""
    scan = branch.folder / "scans" / "plan-review.md"
    scan.parent.mkdir(parents=True)
    os.mkfifo(scan)

    def stalled(*_: object) -> None:
        raise AssertionError("the collection waited on the pipe")

    previous = signal.signal(signal.SIGALRM, stalled)
    signal.alarm(20)
    try:
        _collect.collect(branch.repo, BRANCH)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)


def test_a_scan_that_cant_be_read_does_not_end_a_collection(branch: Branch) -> None:
    scan = branch.folder / "scans" / "plan-review.md"
    scan.parent.mkdir(parents=True)
    scan.write_text("## Review 2026-12-10T01:00Z\n\n- Verdict: satisfied\n")
    scan.chmod(0)
    try:
        _collect.collect(branch.repo, BRANCH)
    finally:
        scan.chmod(0o644)


def test_an_unknown_trunk_counts_no_commits(branch: Branch) -> None:
    """With no trunk to exclude, the whole history was stored as this branch's
    work, and the records file never drops a record."""
    from wfctl.evidence._measure import _sources

    assert _sources.commit_records(branch.repo, BRANCH, None) == []


@pytest.mark.parametrize("committed", [True, False])
def test_measuring_specs_kept_in_the_repo_leaves_the_tree_clean(
        committed: bool, branch: Branch, monkeypatch: pytest.MonkeyPatch) -> None:
    """pre-open collects after it records its result. An older wfctl wrote the
    files in the spec folder, which made the result stale, and they can still
    be there."""
    from wfctl import _verify
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(branch.repo / "specs"))
    if committed:
        (branch.repo / "specs" / BRANCH).mkdir(parents=True)
        (branch.repo / "specs" / BRANCH / "spec.md").write_text("spec\n")
        git(branch.repo, "add", "specs")
        git(branch.repo, "commit", "-qm", "spec")

    leftover = branch.repo / "specs" / BRANCH / "measurement.json"
    leftover.parent.mkdir(parents=True, exist_ok=True)
    leftover.write_text("{}\n")

    result = runner.invoke(app, ["measure"])

    assert result.exit_code == 0, result.output
    assert _verify.code_identity(branch.repo)[1] is False


def test_a_measurement_file_name_outside_the_spec_folder_still_dirties_the_tree(
        branch: Branch, monkeypatch: pytest.MonkeyPatch) -> None:
    """Only wfctl's own output is ignored. A project's `measurement.json`
    elsewhere is its code."""
    from wfctl import _verify
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(branch.repo / "specs"))
    (branch.repo / "measurement.json").write_text("{}\n")

    assert _verify.code_identity(branch.repo)[1] is True


STATUS_LINE = "implement 27/27 done  light pass needed at 2cdae44 — run `wfctl verify --light`"
# A log from before #1180, with the IDs the collector gave it then. A new kept
# field in the ID would give every stored event a second record on the next
# collection, and count each verify run and sign-off twice.
OLD_LOG = [{"ts": "2026-12-10T01:01:00Z", "event": "verify", "kind": "full", "exit": 0, "sha": "f00",
            "seconds": 42},
           {"ts": "2026-12-10T01:02:00Z", "event": "end", "step": STATUS_LINE}]
OLD_IDS = ["2026-12-10T01:01:00Z/verify/8b7b8a76", "2026-12-10T01:02:00Z/end/c8a253f9"]


def test_a_verify_event_keeps_its_seconds_and_drops_one_that_is_not_a_number() -> None:
    """C14. The duration was dropped, since the allowlist named `duration`,
    which no event writes."""
    from wfctl.evidence._measure import _sources
    found = _sources.event_records([
        {"ts": "2026-12-10T01:01:00Z", "event": "verify", "exit": 0, "seconds": 42},
        {"ts": "2026-12-10T01:02:00Z", "event": "verify", "exit": 0, "seconds": "42"},
        {"ts": "2026-12-10T01:03:00Z", "event": "verify", "exit": 0, "seconds": float("nan")},
        {"ts": "2026-12-10T01:04:00Z", "event": "verify", "exit": 0, "seconds": -1},
        {"ts": "2026-12-10T01:05:00Z", "event": "verify", "exit": float("nan"), "seconds": 10**400}])

    assert [r.get("seconds") for r in found] == [42, None, None, None, 10**400]
    assert "exit" not in found[-1]


@pytest.mark.parametrize(("step", "kept"), [
    (STATUS_LINE, "implement"),
    ("pre-open 0/3 checks — run `wfctl pre-open`", "pre-open"),
    ("— run `wfctl status`", None),
], ids=["status line", "hyphenated step", "no step name"])
def test_an_end_event_keeps_only_the_step_name(step: str, kept: str | None) -> None:
    """C15. The `end` event's step is the status line, and that can hold a
    command, which the records must never hold."""
    from wfctl.evidence._measure import _sources
    (found,) = _sources.event_records([{"ts": "2026-12-10T01:02:00Z", "event": "end", "step": step}])

    assert found.get("step") == kept


def test_a_commit_says_whether_git_parses_a_corrects_trailer(branch: Branch) -> None:
    """C16. A fix commit names the rule it corrects in a trailer, and a body
    that only quotes one isn't a fix commit."""
    from wfctl.evidence._measure import _sources
    (branch.repo / "fix.txt").write_text("fix\n")
    git(branch.repo, "add", "fix.txt")
    git(branch.repo, "commit", "-q", "-m", "fix: a thing", "-m", "Corrects: some-rule")
    fixed = git(branch.repo, "rev-parse", "HEAD")
    (branch.repo / "quote.txt").write_text("quote\n")
    git(branch.repo, "add", "quote.txt")
    git(branch.repo, "commit", "-q", "-m", "docs: quote",
        "-m", "The line Corrects: some-rule is quoted here.\n\nMore text after it.")
    quoted = git(branch.repo, "rev-parse", "HEAD")

    found = {r["sha"]: r.get("corrects") for r in _sources.commit_records(branch.repo, BRANCH, "main")}

    assert (found[fixed], found[quoted]) == (True, False)


def test_a_corrects_trailer_folded_onto_two_lines_is_one_commit(branch: Branch) -> None:
    """C16. git prints a folded trailer's continuation on a line of its own,
    which the line parser read as another commit and ended the collection on."""
    from wfctl.evidence._measure import _sources
    (branch.repo / "fold.txt").write_text("fold\n")
    git(branch.repo, "add", "fold.txt")
    git(branch.repo, "commit", "-q", "-m", "fix: folded", "-m", "Corrects: some-rule\n continued here")
    folded = git(branch.repo, "rev-parse", "HEAD")

    found = {r["sha"]: r.get("corrects") for r in _sources.commit_records(branch.repo, BRANCH, "main")}

    assert found[folded] is True
    assert all(len(sha) == 40 for sha in found)


def test_an_event_keeps_the_id_the_collector_gave_it_before_this_change(tmp_path: Path) -> None:
    """C24. The ID hashes the fields kept before #1180, so a verify event's
    new `seconds` and the trimmed `end` step leave it where it was."""
    from wfctl.evidence._measure import _records as rec
    from wfctl.evidence._measure import _sources
    found = _sources.event_records(OLD_LOG)
    path = tmp_path / "measurement-records.jsonl"
    rec.write_records(path, rec.merge(rec.Records(), found))
    again = rec.merge(rec.read_records(path), _sources.event_records(OLD_LOG))

    assert [r["id"] for r in found] == OLD_IDS
    assert sorted(id_ for kind, id_ in again.by_id if kind == "event") == OLD_IDS


def test_a_step_event_keeps_its_task_counts() -> None:
    """Rule 8 reads the two counts. Anything that isn't a count is dropped, and
    both stay out of the ID so a stored event matches its re-read."""
    from wfctl.evidence._measure import _sources
    base = {"ts": "2026-12-10T01:01:00Z", "event": "resume", "step": "implement"}
    (kept,) = _sources.event_records([{**base, "tasks_total": 5, "tasks_incomplete": 2}])
    (bad,) = _sources.event_records([{**base, "tasks_total": "5", "tasks_incomplete": True}])
    (old,) = _sources.event_records([base])

    assert (kept["tasks_total"], kept["tasks_incomplete"]) == (5, 2)
    assert "tasks_total" not in bad and "tasks_incomplete" not in bad
    assert kept["id"] == old["id"]


@pytest.mark.parametrize("odd", [" ", "\x0c", "\x1e", "\r"])
def test_a_line_break_character_in_a_trailer_does_not_stop_collection(branch: Branch, odd: str) -> None:
    """`splitlines` breaks on each of these, leaving a line with no commit in it."""
    from wfctl.evidence._measure import _sources
    own = commit(branch.repo, f"fix\n\nCorrects: a{odd}b c")

    found = _sources.commit_records(branch.repo, BRANCH, "main")

    assert [r["corrects"] for r in found if r["sha"] == own] == [True]


# --- an epic's children share its spec folder (#1038) -----------------------------

PLAN, TESTING = "plan-review.md", "testing-review.md"


def _epic(branch: Branch) -> Path:
    """The epic's folder, which `delivery.md` gives to #637 and an earlier
    sibling, #636, once the branch has no folder of its own."""
    branch.folder.rmdir()
    epic = branch.folder.parent / "1-epic"
    epic.mkdir()
    (epic / "delivery.md").write_text(
        "## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n| #636 | T001 |\n| #637 | T002 |\n")
    return epic


def _scan(folder: Path, *sections: tuple[int, str]) -> None:
    scan = folder / "scans" / PLAN
    scan.parent.mkdir(parents=True, exist_ok=True)
    scan.write_text("".join(f"## Review 2026-12-10T{hour:02d}:00Z\n\n- Verdict: {verdict}\n\n"
                            for hour, verdict in sections))


def _round(folder: Path, review: str, number: int, hour: int, finding: str) -> None:
    """A round file holding one open finding, recorded at `hour`."""
    path = folder / "findings" / review.removesuffix(".md") / f"{number:03d}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "format": "findings 1", "group": review, "run": number, "recorded_at": T.format(hour),
        "reports": {review: "0" * 64},
        "entries": [{"id": f"{review}/{number:03d}/{finding}", "finding": finding,
                     "severity": "major", "status": "open"}]}))


def _plan_passes(summary: dict) -> list[str]:
    return [r["ended"] for r in summary["reviews"] if r["type"] == "plan"]


def test_an_epic_child_leaves_out_the_reviews_its_folder_held_before_it_started(branch: Branch) -> None:
    """C1, for O1 and O2. An epic child reads the epic's spec folder, so its
    measurement listed every plan review and round the folder held, including
    those from before the child's first event. The branch's first own record
    here is the call at 02:00, so the 01:00 section and both 01:00 rounds
    belong to the epic or #636, and the 03:00 section is the branch's own
    reviewer's."""
    epic = _epic(branch)
    _scan(epic, (1, "unsatisfied"), (3, "satisfied"))
    _round(epic, PLAN, 1, 1, "PR-001")
    _round(epic, TESTING, 1, 1, "TR-001")
    _round(epic, PLAN, 2, 3, "PR-002")
    b.write_subagent(branch.logs, "s1", "a1",
                     [b.call(T.format(3), "r1", branch=BRANCH, writes=str(epic / PLAN), write_id="w1"),
                      b.tool_result(T.format(3), "w1", branch=BRANCH)])

    collected = _collect.collect(branch.repo, BRANCH)
    summary = collected.summary

    assert collected.folder == branch.measured
    assert len(_plan_passes(summary)) == 1
    # Raised before #1038's ownership marks, and unknown after them, since no
    # event ties the 03:00 round to the branch.
    assert sum(summary["findings"]["groups"][PLAN].get(k, 0) for k in ("raised", "unknown")) == 1
    assert TESTING not in summary["findings"]["groups"]
    assert summary["inherited"] == {"passes": 1, "rounds": 2}
    assert summary["uncertain"] is False
    report = (collected.folder / "measurement.md").read_text()
    assert ("Left out: 1 review pass and 2 rounds recorded in the shared spec folder "
            "before this branch's first record.") in report.splitlines()


def test_an_epic_childs_review_nothing_ties_to_it_reads_unknown_and_isnt_uncertain(branch: Branch) -> None:
    """C2, for O20. A section after the branch started may be a sibling's
    working at the same time. Counting it as the branch's inflated the
    totals, and marking the whole summary uncertain hid which review was in
    doubt. The section stays listed with unknown ownership instead, and
    `uncertain` is left for records that may be another branch's."""
    epic = _epic(branch)
    _scan(epic, (3, "satisfied"))

    collected = _collect.collect(branch.repo, BRANCH)
    [review] = [r for r in collected.summary["reviews"] if r["type"] == "plan"]

    assert review.get("ownership", {}).get("review") == {"mark": "unknown", "reason": "no-own-write"}
    assert collected.summary["uncertain"] is False
    assert collected.summary["inherited"] == {"passes": 0, "rounds": 0}
    report = (collected.folder / "measurement.md").read_text()
    assert "Uncertain:" not in report


def test_an_epic_child_with_nothing_to_date_its_start_reads_every_review_as_unknown(
        branch: Branch) -> None:
    """C7, for O21. With no call, prompt, event, or commit of the branch's own,
    no review can be placed before or after its start, and nothing ties any of
    them to the branch. Counting them would read as measured, so each reads
    unknown and the possible review total starts at 0."""
    epic = _epic(branch)
    _scan(epic, (1, "unsatisfied"))
    _round(epic, PLAN, 1, 1, "PR-001")
    for log in branch.logs.glob("*.jsonl"):
        log.unlink()
    git(branch.repo, "reset", "-q", "--hard", "main")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert not any(kind in ("call", "prompt", "event", "commit")
                   for kind, _ in _collect._records.read_records(
                       _collect.measurement_folder(branch.repo, BRANCH) / _collect.RECORDS_FILE).by_id)
    assert [r.get("ownership", {}).get("review", {}).get("mark") for r in summary["reviews"]] == ["unknown"]
    assert [r.get("ownership", {}).get("mark") for r in summary.get("rounds", [])] == ["unknown"]
    assert summary.get("ownership", {}).get("range", {}).get("reviews") == [0, 1]
    assert summary["uncertain"] is False


@pytest.mark.parametrize("skill, sections", [("plan-review", ((3, "satisfied"),)), ("testing-review", ())],
                         ids=["plan", "testing"])
def test_a_reviewer_that_only_read_the_review_skill_confirms_no_review_in_a_shared_folder(
        branch: Branch, skill: str, sections: tuple) -> None:
    """C39, for O20 and O14. A branch's reviewer that read the skill and wrote
    nothing was paired by time with a sibling's section in the same window,
    or listed as an interrupted pass, and both read confirmed. A read shows
    the branch started a reviewer, not that it wrote a review, so the pass
    stays in the range and out of the confirmed total."""
    epic = _epic(branch)
    _scan(epic, *sections)
    b.write_subagent(branch.logs, "s1", "a9", [
        b.call(T.format(3), "r9", branch=BRANCH, reads=f".agents/skills/{skill}/SKILL.md")])

    summary = _collect.collect(branch.repo, BRANCH).summary

    kind = skill.removesuffix("-review")
    assert [r["ownership"]["review"]["mark"] for r in summary["reviews"] if r["type"] == kind] == ["unknown"]
    assert summary["ownership"]["confirmed"]["reviews"] == 0
    assert summary["ownership"]["range"]["reviews"] == [0, 1]


@pytest.mark.parametrize("wrote", [PLAN, TESTING], ids=["plan", "testing"])
def test_an_interrupted_reviewer_that_wrote_its_review_file_stays_confirmed_in_a_shared_folder(
        branch: Branch, wrote: str) -> None:
    """C40, for O14. A reviewer that wrote the review file and stopped before
    finishing left a write in the branch's own logs, which is the evidence a
    shared folder needs, so the fix for C39 keeps it confirmed."""
    epic = _epic(branch)
    b.write_subagent(branch.logs, "s1", "a9", [
        b.call(T.format(3), "r9", branch=BRANCH, writes=str(epic / wrote), write_id="w1"),
        b.tool_result(T.format(3), "w1", branch=BRANCH)])

    summary = _collect.collect(branch.repo, BRANCH).summary

    [review] = [r for r in summary["reviews"] if r["type"] == wrote.removesuffix("-review.md")]
    assert review["ownership"]["review"]["mark"] == "confirmed"
    assert summary["ownership"]["confirmed"]["reviews"] == 1


@pytest.mark.parametrize("outcome", ["succeeded", "failed", "interrupted", "missing"])
@pytest.mark.parametrize("wrote", [PLAN, TESTING], ids=["plan", "testing"])
def test_a_reviewers_write_confirms_its_review_only_when_the_write_succeeded(
        branch: Branch, wrote: str, outcome: str) -> None:
    """C71, for O14, FR-002, SC-001, and SC-002. CodeRabbit r5018424141. A
    write was read from the reviewer's tool call, before its result, so a
    write that failed, was refused, or was interrupted confirmed the review
    in a shared folder, and its tokens joined the confirmed totals. Only a
    result that reports success confirms it. A failed or interrupted write
    shows the review wasn't written, and a write with no result shows
    nothing, so both leave the review in the range and out of the confirmed
    total."""
    epic = _epic(branch)
    entries = [b.call(T.format(3), "r9", branch=BRANCH, writes=str(epic / wrote), write_id="w1")]
    if outcome != "missing":
        entries.append(b.tool_result(T.format(3), "w1", branch=BRANCH, outcome=outcome))
    b.write_subagent(branch.logs, "s1", "a9", entries)

    summary = _collect.collect(branch.repo, BRANCH).summary

    [review] = [r for r in summary["reviews"] if r["type"] == wrote.removesuffix("-review.md")]
    confirmed = outcome == "succeeded"
    assert review["ownership"]["review"]["mark"] == ("confirmed" if confirmed else "unknown")
    assert summary["ownership"]["confirmed"]["reviews"] == int(confirmed)
    assert summary["ownership"]["range"]["reviews"] == [int(confirmed), 1]
    if wrote == TESTING:
        assert review["ownership"]["results"]["mark"] == ("confirmed" if confirmed else "unknown")


@pytest.mark.parametrize("outcome, finished", [
    ("succeeded", True), ("failed", False), ("interrupted", False), ("missing", True)])
def test_a_testing_pass_finishes_only_on_a_test_plan_write_that_didnt_fail(
        branch: Branch, outcome: str, finished: bool) -> None:
    """C71, for O14 and FR-002. A testing pass finishes when its reviewer
    writes `test-plan.md` after `testing-review.md`, and a failed or
    interrupted write of `test-plan.md` counted as that finish. A write with
    no result finishes the pass as it did before results were read, so a
    measurement whose transcripts are gone keeps its passes. C71's shared
    folder case shows such a write confirms nothing there."""
    entries = [b.call(T.format(3), "r9", branch=BRANCH, writes=str(branch.folder / TESTING), write_id="w1"),
               b.tool_result(T.format(3), "w1", branch=BRANCH),
               b.call(T.format(4), "r10", branch=BRANCH, writes=str(branch.folder / "test-plan.md"),
                      write_id="w2")]
    if outcome != "missing":
        entries.append(b.tool_result(T.format(4), "w2", branch=BRANCH, outcome=outcome))
    b.write_subagent(branch.logs, "s1", "a9", entries)

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert [r["ended"] for r in summary["reviews"] if r["type"] == "testing"] == [
        "finished" if finished else "unrecorded"]


def test_a_stored_write_with_no_result_stays_unknown_once_its_transcript_is_gone(branch: Branch) -> None:
    """C71, for O14 and FR-002. A records file written before results were
    read keeps writes with no result. With the transcript gone, nothing
    shows the write succeeded, so the review stays unknown rather than
    taking the credit an older wfctl gave it."""
    epic = _epic(branch)
    b.write_subagent(branch.logs, "s1", "a9", [
        b.call(T.format(3), "r9", branch=BRANCH, writes=str(epic / PLAN), write_id="w1")])
    folder = _collect.collect(branch.repo, BRANCH).folder
    shutil.rmtree(branch.logs / "s1")

    summary = _collect.collect(branch.repo, BRANCH).summary

    records = [json.loads(line) for line in (folder / "measurement-records.jsonl").read_text().splitlines()[1:]]
    assert [r.get("result") for r in records if r["kind"] == "report-write"] == [None]
    [review] = [r for r in summary["reviews"] if r["type"] == "plan"]
    assert review["ownership"]["review"]["mark"] == "unknown"
    assert summary["ownership"]["confirmed"]["reviews"] == 0


def test_a_branch_with_its_own_folder_counts_a_review_from_before_its_first_record(
        branch: Branch) -> None:
    """C3, for O4. Only a shared folder holds another branch's reviews. A
    branch with its own folder keeps a section and a round dated before its
    first call, as before #1038."""
    _scan(branch.folder, (1, "unsatisfied"))
    _round(branch.folder, PLAN, 1, 1, "PR-001")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert _plan_passes(summary) == ["unsatisfied"]
    assert summary["findings"]["groups"][PLAN]["raised"] == 1
    assert summary["uncertain"] is False


def _own_folder_delivery(branch: Branch) -> None:
    """Two plan passes, each by its own reviewer and each followed by a round
    with a finding, and one `code` run whose reviewer's calls link to it."""
    from wfctl.core import resolve_agent_dir
    _scan(branch.folder, (3, "unsatisfied"), (5, "satisfied"))
    _round(branch.folder, PLAN, 1, 3, "PR-001")
    _round(branch.folder, PLAN, 2, 5, "PR-002")
    b.write_subagent(branch.logs, "s1", "a1", [
        b.call(T.format(3), "r1", branch=BRANCH, writes=str(branch.folder / PLAN), tokens=(1, 2, 3, 40))])
    b.write_subagent(branch.logs, "s1", "a2", [
        b.call(T.format(5), "r2", branch=BRANCH, writes=str(branch.folder / PLAN), tokens=(1, 2, 3, 60))])
    state = resolve_agent_dir(branch.repo, BRANCH)
    b.write_run(state, "code", 1, reviewers=[{"id": "c1", "model": "claude"}],
                started_at=T.format(6), completed_at=T.format(7), head="f00", commits=[])
    b.write_subagent(branch.logs, "s1", "c1", [
        b.call(T.format(6), "r3", branch=BRANCH, tokens=(1, 2, 3, 30),
               writes=str(state / "reviews" / "code" / "runs" / "001" / "c1.md"))])


def test_a_branch_with_its_own_folder_reports_what_it_did_before_with_every_mark_confirmed(
        branch: Branch) -> None:
    """C8, for O10. Only a shared folder holds another branch's reviews, so a
    branch with its own folder confirms every review and round without a
    `review-round` event, and its counts, findings, and tokens are the ones it
    reported before #1038."""
    _own_folder_delivery(branch)

    summary = _collect.collect(branch.repo, BRANCH).summary
    reviews = {r["name"]: r for r in summary["reviews"]}

    def round_of(number: int) -> dict:
        return {"availability": "measured", "round": number, "raised": 1, "distinct": 1, "repeated": 0,
                "duplicates": 0, "by_disposition": {}, "fixed": 0, "unknown_fixed": 0, "undecided": 1, "unknown_decisions": 0,
                "by_evidence": {}}

    assert {name: (r["tokens"]["value"], r["ended"], r["dispositions"]) for name, r in reviews.items()} == {
        "code 1": (30, "completed", {"availability": "unavailable", "reason": "not-recorded"}),
        "plan 1": (40, "unsatisfied", round_of(1)), "plan 2": (60, "satisfied", round_of(2))}
    group = summary["findings"]["groups"][PLAN]
    assert {k: v for k, v in group.items() if k != "unknown"} == {
        "raised": 2, "distinct": 2, "repeated": 0, "duplicates": 0, "by_disposition": {}, "fixed": 0,
        "unknown_fixed": 0, "undecided": 2, "unknown_decisions": 0, "unknown_effort": 0}
    confirmed = {"review": {"mark": "confirmed"}, "results": {"mark": "confirmed"}}
    assert [r.get("ownership") for r in summary["reviews"]] == [confirmed] * 3
    assert [r.get("ownership") for r in summary.get("rounds", [])] == [{"mark": "confirmed"}] * 2
    assert summary.get("ownership") == {
        "shared": False,
        "confirmed": {"reviews": 3, "rounds": 2, "findings": 2, "by_disposition": {},
                      "tokens": {"value": 130, "complete": True}},
        "unknown": {"reviews": 0, "rounds": 0},
        "range": {"reviews": [3, 3], "rounds": [2, 2], "findings": [2, 2]}}


def test_a_schema_1_summary_is_rebuilt_with_marks_from_the_records_it_kept(branch: Branch) -> None:
    """C22, for O26. A summary written before the ownership marks reads as
    unmarked, so the cost estimate can't use it until the next collection
    rebuilds it. The rebuild has to come from the stored records, since the
    logs it was first read from may be gone by then, and it must not drop one."""
    _own_folder_delivery(branch)
    collected = _collect.collect(branch.repo, BRANCH)
    before = set(_collect._records.read_records(collected.folder / _collect.RECORDS_FILE).by_id)
    old = {k: v for k, v in collected.summary.items() if k not in ("ownership", "rounds")}
    old |= {"schema": 1, "reviews": [{k: v for k, v in r.items() if k not in ("kind", "ownership")}
                                     for r in collected.summary["reviews"]]}
    (collected.folder / _collect.SUMMARY_FILE).write_text(json.dumps(old))
    for log in branch.logs.rglob("*.jsonl"):
        log.unlink()

    _collect.collect(branch.repo, BRANCH)

    summary = json.loads((collected.folder / _collect.SUMMARY_FILE).read_text())
    after = set(_collect._records.read_records(collected.folder / _collect.RECORDS_FILE).by_id)
    assert summary["schema"] == 2
    assert [(r["name"], r.get("kind"), r.get("ownership", {}).get("review")) for r in summary["reviews"]] == [
        ("code 1", "run", {"mark": "confirmed"}), ("plan 1", "pass", {"mark": "confirmed"}),
        ("plan 2", "pass", {"mark": "confirmed"})]
    assert [r.get("ownership") for r in summary.get("rounds", [])] == [{"mark": "confirmed"}] * 2
    assert before <= after
    assert any(kind == "call" for kind, _ in after)


SIBLING = "636-y"


def _log_round(repo: Path, branch: str, review: str, number: int, hour: int, folder: Path, *,
               created: bool = True) -> None:
    """The `review-round` event the round recorder appends to the branch's own
    log, with the checksum of the round file in `folder` as the save left it."""
    import hashlib
    from wfctl.core import resolve_agent_dir
    saved = folder / "findings" / review / f"{number:03d}.json"
    with (resolve_agent_dir(repo, branch) / "events.jsonl").open("a") as log:
        log.write(json.dumps({"ts": T.format(hour), "event": "review-round", "review": review,
                              "round": number, "created": created, "recorded_at": T.format(hour),
                              "checksum": hashlib.sha256(saved.read_bytes()).hexdigest()}) + "\n")


def _siblings(branch: Branch, *, fix_cites_a: bool = False) -> Path:
    """#637 and #636 share the epic's folder and take turns: #637 records plan
    and testing round 1 and plan round 3, #636 testing round 2 and plan rounds
    2 and 4, each with its own reviewer's section an hour apart. Each logs only
    its own rounds. The folder also holds a section and a round from before
    either started."""
    epic = _epic(branch)
    _scan(epic, (1, "unsatisfied"), (3, "unsatisfied"), (4, "unsatisfied"), (5, "unsatisfied"),
          (6, "satisfied"))
    _round(epic, TESTING, 9, 1, "TR-009")
    b.write_session(branch.logs, "m9", [b.call(T.format(2), "m9", branch=SIBLING)])
    for number, hour, owner in ((1, 3, BRANCH), (2, 4, SIBLING), (3, 5, BRANCH), (4, 6, SIBLING)):
        _round(epic, PLAN, number, hour, f"PR-00{number}")
        _log_round(branch.repo, owner, "plan-review", number, hour, epic)
        b.write_subagent(branch.logs, "s1" if owner == BRANCH else "s2", f"a{number}", [
            b.call(T.format(hour), f"r{number}", branch=owner, writes=str(epic / PLAN), write_id=f"w{number}"),
            b.tool_result(T.format(hour), f"w{number}", branch=owner)])
    for number, hour, owner in ((1, 3, BRANCH), (2, 4, SIBLING)):
        _round(epic, TESTING, number, hour, f"TR-00{number}")
        _log_round(branch.repo, owner, "testing-review", number, hour, epic)
    if fix_cites_a:
        path = epic / "findings" / "plan-review" / "004.json"
        table = json.loads(path.read_text())
        table["entries"][0] |= {"disposition": "applied", "evidence": {"kind": "test", "ref": "tests/test_x.py"},
                                "commits": [git(branch.repo, "rev-parse", "HEAD")]}
        path.write_text(json.dumps(table))
        _log_round(branch.repo, SIBLING, "plan-review", 4, 6, epic, created=False)
    return epic


def _marks(summary: dict) -> tuple[list, list]:
    plan = [r.get("ownership", {}).get("review", {}).get("mark") for r in summary["reviews"]
            if r["type"] == "plan"]
    rounds = [(r["review"], r["round"], r.get("ownership", {}).get("mark"))
              for r in summary.get("rounds", [])]
    return plan, rounds


@pytest.mark.parametrize("fix_cites_a", [False, True], ids=["siblings", "fix-on-branch-history"])
def test_a_siblings_rounds_between_the_branchs_own_read_unknown(branch: Branch, fix_cites_a: bool) -> None:
    """C13, for O15. Each sibling's round falls right after the other's pass,
    so pairing by time hands each branch the other's rounds. Only a branch's
    own log ties a round to it. A fix that cites a commit on the branch's
    history doesn't either, since the sibling's round decided it."""
    _siblings(branch, fix_cites_a=fix_cites_a)

    mine = _collect.collect(branch.repo, BRANCH).summary
    theirs = _collect.collect(branch.repo, SIBLING).summary

    assert _marks(mine) == (["confirmed", "unknown", "confirmed", "unknown"], [
        ("plan-review", 1, "confirmed"), ("plan-review", 2, "unknown"), ("plan-review", 3, "confirmed"),
        ("plan-review", 4, "unknown"), ("testing-review", 1, "confirmed"), ("testing-review", 2, "unknown")])
    assert _marks(theirs) == (["unknown", "confirmed", "unknown", "confirmed"], [
        ("plan-review", 1, "unknown"), ("plan-review", 2, "confirmed"), ("plan-review", 3, "unknown"),
        ("plan-review", 4, "confirmed"), ("testing-review", 1, "unknown"), ("testing-review", 2, "confirmed")])
    assert mine["findings"]["effort"] == []
    # #636 holds no commit of its own here, so its round can't show it made
    # the fix, and the fix's effort is unknown rather than counted.
    assert theirs["findings"]["effort"] == []
    assert theirs["findings"]["groups"][PLAN]["unknown_effort"] == (1 if fix_cites_a else 0)


def test_a_shared_folders_records_keep_every_review_whoever_ran_it(branch: Branch) -> None:
    """C28, for O32. A later evaluation may place the reviews differently, so
    the records keep every sibling pass, round, and finding, and the ones left
    out as before the start, while the summary lists each sibling review with
    its marks rather than dropping it."""
    _siblings(branch)

    collected = _collect.collect(branch.repo, BRANCH)
    stored = _collect._records.read_records(collected.folder / _collect.RECORDS_FILE).by_id

    tables = sorted(i for kind, i in stored if kind == "finding-table")
    assert tables == [f"{PLAN}/{n}" for n in (1, 2, 3, 4)] + [f"{TESTING}/{n}" for n in (1, 2, 9)]
    assert {i for kind, i in stored if kind == "finding"} >= {
        f"{PLAN}/00{n}/PR-00{n}" for n in (1, 2, 3, 4)} | {f"{TESTING}/009/TR-009"}
    assert len([1 for kind, _ in stored if kind == "scan-section"]) == 5
    logged = [(r["review"], r["round"]) for (kind, _), r in stored.items()
              if kind == "event" and r["event"] == "review-round"]
    assert sorted(logged) == [("plan-review", 1), ("plan-review", 3), ("testing-review", 1)]
    plan = [r for r in collected.summary["reviews"] if r["type"] == "plan"]
    assert len(plan) == 4 and collected.summary["inherited"] == {"passes": 1, "rounds": 1}
    assert [r.get("ownership", {}).get("review", {}).get("mark") for r in plan].count("unknown") == 2


@pytest.mark.parametrize("delivery, shared", [
    pytest.param(None, False, id="no-delivery-plan"),
    pytest.param("| #637 | T001 |\n", False, id="claims-only-its-own-issue"),
    pytest.param("| #637 | T001 |\n| #638 | T002 |\n", True, id="claims-a-child"),
    pytest.param("| Wave 0 | T001 |\n", True, id="map-it-cant-read"),
])
def test_an_epic_reading_its_own_folder_confirms_only_the_rounds_its_log_ties_to_it(
        branch: Branch, delivery: str | None, shared: bool) -> None:
    """Gap 2. An epic's children save their rounds into the epic's folder, and
    a branch with its own folder confirmed every round in it, so the epic
    counted its children's reviews and fixes as its own. A folder whose
    delivery plan gives issues to other branches is shared, and so is one
    whose plan can't be read, so each round there needs the branch's own
    event, historical rounds included. A folder only the branch uses keeps
    confirming every round."""
    if delivery is not None:
        (branch.folder / "delivery.md").write_text(
            "## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n" + delivery)
    _round(branch.folder, PLAN, 1, 3, "PR-001")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert summary["ownership"]["shared"] is shared
    assert [r["ownership"]["mark"] for r in summary["rounds"]] == ["unknown" if shared else "confirmed"]


@pytest.mark.parametrize("second, shared", [
    pytest.param(None, False, id="only-branch-on-the-issue"),
    pytest.param("637-second-delivery", True, id="second-branch-on-the-issue"),
    pytest.param("638-other-issue", False, id="branch-on-another-issue"),
])
def test_a_folder_another_branch_of_the_same_issue_uses_is_shared(
        branch: Branch, second: str | None, shared: bool) -> None:
    """C60, for O42. Security run 009 s2 F3. Two branches on one issue, such as
    a second delivery, find the same spec folder by its key, and each read the
    other's rounds as its own. A state folder beside the branch's with the
    same key shows another branch writes there."""
    from wfctl.core import resolve_agent_dir
    if second is not None:
        resolve_agent_dir(branch.repo, second)
    _round(branch.folder, PLAN, 1, 3, "PR-001")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert summary["ownership"]["shared"] is shared


@pytest.mark.parametrize("others, shared", [
    pytest.param((), False, id="only-branch-on-the-issue"),
    pytest.param(("640-next/other",), True, id="sibling-in-the-same-namespace"),
    pytest.param(("640-y",), True, id="top-level-branch-on-the-issue"),
    pytest.param(("640-deep/a/b",), True, id="branch-two-levels-down"),
])
def test_a_branch_name_with_a_slash_shares_its_folder_only_with_another_branch(
        branch: Branch, others: tuple[str, ...], shared: bool) -> None:
    """C69, for O42. CodeRabbit r5018424135. A branch named `640-next/phase`
    keeps its state in `640-next/phase/`, and the check listed one level, so
    it read the bare `640-next/` folder above it as a second branch on the
    issue. The branch's only folder then read as shared, its rounds went
    unknown, and its measurement moved to a subfolder. A folder that holds
    nothing but other folders names no branch, and a branch below it is
    still found by its whole name."""
    from wfctl.core import resolve_agent_dir
    measured = "640-next/phase"
    folder = branch.folder.parent / "640-z"
    folder.mkdir()
    git(branch.repo, "checkout", "-q", "-b", measured)
    resolve_agent_dir(branch.repo, measured)
    b.write_session(branch.logs, "m2", [b.call(T.format(2), "m2", branch=measured, tokens=(1, 2, 3, 4))])
    for other in others:
        resolve_agent_dir(branch.repo, other)
    _round(folder, PLAN, 1, 3, "PR-001")

    summary = _collect.collect(branch.repo, measured).summary

    assert summary["ownership"]["shared"] is shared
    assert [r["ownership"]["mark"] for r in summary["rounds"]] == ["unknown" if shared else "confirmed"]
    assert (private_dir(branch.repo, measured) / "measurement" / "measurement.json").exists()


def test_a_branch_on_the_same_issue_with_its_own_spec_folder_shares_nothing(branch: Branch) -> None:
    """C64, for O42. Security run 010 s1 F2. Sharing was read from the issue
    number alone, so two branches on one issue that each have their own spec
    folder, as #1181's and #1065's do, read each other's folder as shared.
    Their exclusive figures went unknown, and each measurement moved to a
    subfolder. The second branch shares the folder only when it resolves to
    the same one, which C60's second delivery does."""
    from wfctl.core import resolve_agent_dir
    second = "637-second-delivery"
    (branch.folder.parent / second).mkdir()
    resolve_agent_dir(branch.repo, second)
    _round(branch.folder, PLAN, 1, 3, "PR-001")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert summary["ownership"]["shared"] is False
    assert [r["ownership"]["mark"] for r in summary["rounds"]] == ["confirmed"]
    assert (branch.measured / "measurement.json").exists()


def test_an_issue_key_written_with_leading_zeros_is_the_same_issue(branch: Branch) -> None:
    """C61, for O42. Security run 009 s1 F3. The keys were compared as text, so
    a folder whose delivery map names `#637` read as another issue's for a
    branch whose key is written `0637`, and the branch's own rounds read
    unknown."""
    (branch.folder / "delivery.md").write_text(
        "## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n| #0637 | T001 |\n")
    _round(branch.folder, PLAN, 1, 3, "PR-001")

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert summary["ownership"]["shared"] is False

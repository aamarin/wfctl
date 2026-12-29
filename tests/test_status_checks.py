"""The `checks` key in `wfctl status --json` (#1298, contracts/status-checks.md).

In #1183's C41 run the agent fixed a finding without committing and named none
of the checks the fix made stale: the verify record, C6's walkthrough, and both
review groups. The records wfctl reads already said which ones still stood, but
no single answer listed them, so the agent recalled them and got them wrong.
`checks` lists each one with its state, its basis, the reason its existing
reader gives, and the commit its evidence names.

Every case drives `wfctl status --json` through the CLI, so the tests don't
depend on how the list is built. Where an expected reason comes from an
existing reader, the test calls that reader rather than copying its text, so a
reworded reader can't leave the list behind.

`NO_COLOR` is pinned by `conftest.py`.
"""
from __future__ import annotations

import json
import re
import subprocess
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from typer.testing import CliRunner

from tests.conftest import CLEAN_PLAN, CLEAN_SPEC, use_state_folder, write_plan_review, write_scan
from wfctl import _evidence, _review, _verify
from wfctl._plan_review import blob_id, identity, planned_part_identity
from wfctl.cli import app
from wfctl.core._paths import spec_scan
from wfctl.evidence import _pre_open, _walkthrough
from wfctl.evidence._folders import last_reviewed_path

runner = CliRunner()

BRANCH = "418-storyctl"
FIELDS = {"check", "state", "basis", "reason", "commit"}
BASES = {"this-change", "carried", "no-history"}
# A basis the plan doesn't fix for the entry. The test checks it's one of the
# three and leaves which one to the implementation.
ANY_BASIS = object()


class Contains(str):
    """A reason that holds an existing reader's text, where the plan names the
    reader but not how much of its output the entry carries."""

UNTRACKED = {
    "check": "untracked", "state": None, "basis": None,
    "reason": (
        "checks wfctl doesn't record aren't listed, such as a command the host "
        "refused or a run outside wfctl verify"
    ),
    "commit": None,
}
TESTING_STALE = "the test plan changed since its testing review"
TESTING_UNREVIEWED = "no testing review recorded"
PLAN_STALE = "stale; plan.md changed since the review"
SIGN_OFF_REASON = "typo in the reader section"
# What a test plan's planned part hashed to before a later edit.
EARLIER_PART = blob_id(b"an earlier planned part\n")


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True, text=True,
    ).stdout.strip()


class Work:
    """A repository with a trunk and a feature branch, its spec folder and
    state dir inside it and gitignored, as `install-skills` leaves them.

    Every record a check reads starts in the state a finished branch has: the
    spec clarified, the plan reviewed, the analyze scan written, and a test plan
    whose testing review read its current planned part. A case changes the one
    record it is about.
    """

    def __init__(self, tmp: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.root = tmp / "repo"
        self.root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.root)], check=True)
        git(self.root, "config", "user.email", "t@t")
        git(self.root, "config", "user.name", "T")
        (self.root / ".gitignore").write_text(".agent-runs/\nspecs/\n")
        (self.root / "README.md").write_text("x\n")
        (self.root / "app.py").write_text("0\n")
        (self.root / "wfctl.json").write_text('{"verify": [["true"]]}\n')
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "init")
        self.trunk = self.head()
        git(self.root, "checkout", "-q", "-b", BRANCH)
        monkeypatch.setenv("WFCTL_BRANCH", BRANCH)
        monkeypatch.setenv("WFCTL_SPEC_DIR", str(self.root / "specs"))
        monkeypatch.setenv("WFCTL_REPO_ROOT", str(self.root))
        monkeypatch.chdir(self.root)
        # No case reaches the tracker. `pr` is what the open-PR lookup answers.
        self.pr: tuple[str | None, str] = (None, "none")
        monkeypatch.setattr(_evidence, "_branch_change", lambda root, branch: self.pr)
        self.state = use_state_folder(monkeypatch, self.root / ".agent-runs", self.root, BRANCH)
        self.spec = self.root / "specs" / BRANCH
        self.spec.mkdir(parents=True)
        (self.spec / "spec.md").write_text(CLEAN_SPEC)
        write_scan(self.spec, "clarify")
        (self.spec / "plan.md").write_text(CLEAN_PLAN)
        write_plan_review(self.spec)
        (self.spec / "tasks.md").write_text("- [x] T001 done\n")
        (self.spec / "checklists").mkdir()
        (self.spec / "checklists" / "analysis-report.md").write_text("# Analysis\n\nClean.\n")
        write_scan(self.spec, "analyze")
        self.test_plan()
        # The branch's first commit changes no code, so a walkthrough that ran on
        # the trunk can still be current.
        self.commit("tests/test_app.py", "def test_x() -> None: ...\n", "test: the first test")

    # --- git -------------------------------------------------------------

    def commit(self, path: str, text: str, message: str = "") -> str:
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", message or f"edit {path}")
        return self.head()

    def head(self) -> str:
        return git(self.root, "rev-parse", "HEAD")

    # --- records ---------------------------------------------------------

    def test_plan(
        self,
        obligations: dict[str, str] | None = None,
        shows: dict[str, str] | None = None,
        evidence: dict[str, str] | None = None,
        reviewed: str | None = "current",
    ) -> str:
        """Write `test-plan.md` and return its text.

        `obligations` maps an obligation to its `Disposition` cell, `shows` a
        walkthrough case to its `Shows` cell, and `evidence` a case to its
        `Case evidence` row. `reviewed` is `current` for a `Reviewed` line
        naming the planned part as written, `earlier` for one naming an older
        part, and None for no testing review.
        """
        obligations = obligations or {}
        shows = shows or {}
        evidence = evidence or {}
        text = (
            "# Test plan\n\n## Obligations\n\n"
            "| ID | Source | Expected outcome | Level | Disposition | Cases |\n"
            "| --- | --- | --- | --- | --- | --- |\n"
            + "".join(
                f"| {o} | AC1 | {o} holds | walkthrough | {cell} | C9 |\n"
                for o, cell in obligations.items()
            )
            + "\n## Cases\n\n| ID | Test | Shows | Fails before |\n| --- | --- | --- | --- |\n"
            + "".join(
                f"| {case} | walkthrough: try it by hand | {cell} | |\n"
                for case, cell in shows.items()
            )
            + "\n## Assessment\n\nVerdict: adequate\n\n"
            + ("Reviewed: test-plan.md (planned part) {planned} on 2026-12-21T23:57Z\n\n"
               if reviewed else "")
            + "## Implementation\n\n### Case evidence\n\n"
            "| Case | Test | Evidence |\n| --- | --- | --- |\n"
            + "".join(f"| {case} | walkthrough | {row} |\n" for case, row in evidence.items())
        )
        path = self.spec / "test-plan.md"
        path.write_text(text)
        if reviewed:
            part = planned_part_identity(path) if reviewed == "current" else EARLIER_PART
            text = text.replace("{planned}", part)
            path.write_text(text)
        return text

    def verify(self, commands: list[list[str]] | None = None) -> str:
        """Run `wfctl verify` at HEAD and return the commit it recorded."""
        if commands is not None:
            self.commit("wfctl.json", json.dumps({"verify": commands}) + "\n", "chore: checks")
        _verify.perform(self.state, self.root, BRANCH)
        record = _verify.load_record(self.state)
        assert record is not None
        return str(record["sha"])

    def reviewed(self, group: str, sha: str) -> None:
        """A complete run of `group` through `sha`, as `check_run` records one."""
        path = last_reviewed_path(self.state, group)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"sha": sha, "run": 1, "at": "2026-12-21T00:00:00Z"}))

    def signed_off(self, sha: str) -> None:
        """A person's review sign-off through `sha`."""
        _review.sign_off(self.state, sha, None)

    # --- reading ---------------------------------------------------------

    def checks(self) -> list[dict[str, Any]]:
        result = runner.invoke(app, ["status", "--json"])
        assert result.exit_code == 0, result.output
        payload = json.loads(result.output)
        assert "checks" in payload, "wfctl status --json has no `checks` key"
        found = payload["checks"]
        assert isinstance(found, list)
        return found

    def entry(self, name: str) -> dict[str, Any]:
        found = [e for e in self.checks() if e.get("check") == name]
        assert len(found) == 1, f"{name!r} is listed {len(found)} times"
        return found[0]


@pytest.fixture
def work(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Work:
    return Work(tmp_path, monkeypatch)


def matches(entry: dict[str, Any], **expected: Any) -> None:
    """Assert all five fields of `entry`.

    A commit matches when the entry names it in full or by a prefix of at least
    seven characters, since the contract's example gives short ones and doesn't
    say which. `ANY_BASIS` accepts any of the three bases.
    """
    assert set(entry) == FIELDS, entry
    seen = dict(entry)
    want = dict(expected)
    commit = seen["commit"]
    if isinstance(want["commit"], str) and isinstance(commit, str):
        if len(commit) >= 7 and want["commit"].startswith(commit):
            seen["commit"] = want["commit"]
    if isinstance(want["reason"], Contains) and isinstance(seen["reason"], str):
        assert want["reason"] in seen["reason"], entry
        want["reason"] = seen["reason"]
    if want["basis"] is ANY_BASIS:
        assert seen["basis"] in BASES, entry
        want["basis"] = seen["basis"]
    assert seen == want


def stale_text(work: Work, case: str, ran: str) -> str:
    """`stale_lines`'s first line for `case`, without its check's prefix."""
    lines = _walkthrough.stale_lines(_pre_open.Git(work.root, 30), case, ran, work.head())
    assert lines, f"{case} isn't stale"
    return lines[0].split(f"{_walkthrough.CHECK}: ", 1)[1]


def unrun_subject(plan: str, case: str) -> str | None:
    """The subject `unrun` gives `case`, or None when it doesn't list it."""
    found = [p.subject for p in _walkthrough.unrun(plan) if p.subject.split()[0] == case]
    return found[0] if found else None


# --- C38: one parameter per check kind and state -------------------------------


def _verify_clean(work: Work) -> tuple[str, dict[str, Any]]:
    sha = work.verify()
    return "verify", {"state": "current", "basis": "this-change", "reason": "", "commit": sha}


def _verify_older(work: Work) -> tuple[str, dict[str, Any]]:
    sha = work.verify()
    work.commit("app.py", "1\n")
    reason = _evidence.verification_block(work.root)
    assert reason is not None and reason.startswith("stale")
    return "verify", {"state": "needs-run", "basis": "this-change", "reason": reason, "commit": sha}


def _verify_failed(work: Work) -> tuple[str, dict[str, Any]]:
    sha = work.verify([["true"], ["false"]])
    reason = _evidence.verification_block(work.root)
    assert reason is not None and reason.startswith("failed")
    return "verify", {"state": "needs-run", "basis": "this-change", "reason": reason, "commit": sha}


def _walkthrough_on_branch(work: Work) -> tuple[str, dict[str, Any]]:
    ran = work.commit("app.py", "1\n")
    work.commit("docs/notes.md", "x\n")
    work.test_plan({"O1": "planned"}, {"C9": "O1"}, {"C9": f"ran at {ran}: it worked"})
    return "walkthrough C9", {
        "state": "current", "basis": "this-change", "reason": "", "commit": ran,
    }


def _walkthrough_on_trunk(work: Work) -> tuple[str, dict[str, Any]]:
    work.test_plan({"O1": "planned"}, {"C9": "O1"}, {"C9": f"ran at {work.trunk}: it worked"})
    return "walkthrough C9", {
        "state": "current", "basis": "carried", "reason": "", "commit": work.trunk,
    }


def _walkthrough_code_changed(work: Work) -> tuple[str, dict[str, Any]]:
    ran = work.commit("app.py", "1\n")
    work.commit("app.py", "2\n", "fix: the later change")
    work.test_plan({"O1": "planned"}, {"C9": "O1"}, {"C9": f"ran at {ran}: it worked"})
    return "walkthrough C9", {
        "state": "needs-run", "basis": "this-change",
        "reason": Contains(stale_text(work, "C9", ran)), "commit": ran,
    }


def _walkthrough_unrun(work: Work) -> tuple[str, dict[str, Any]]:
    plan = work.test_plan({"O1": "planned"}, {"C9": "O1"})
    subject = unrun_subject(plan, "C9")
    assert subject is not None
    return "walkthrough C9", {
        "state": "needs-run", "basis": "no-history", "reason": Contains(subject), "commit": None,
    }


def _plan_review_done(work: Work) -> tuple[str, dict[str, Any]]:
    return "plan review", {"state": "current", "basis": "this-change", "reason": "", "commit": None}


def _plan_review_stale(work: Work) -> tuple[str, dict[str, Any]]:
    plan = work.spec / "plan.md"
    plan.write_text(plan.read_text() + "\nA later edit.\n")
    return "plan review", {
        "state": "needs-run", "basis": ANY_BASIS, "reason": PLAN_STALE, "commit": None,
    }


def _plan_review_missing(work: Work) -> tuple[str, dict[str, Any]]:
    (work.spec / "plan-review.md").unlink()
    return "plan review", {
        "state": "needs-run", "basis": "no-history",
        "reason": _evidence.PLAN_UNREVIEWED, "commit": None,
    }


def _testing_review_current(work: Work) -> tuple[str, dict[str, Any]]:
    return "testing review", {
        "state": "current", "basis": "this-change", "reason": "", "commit": None,
    }


def _testing_review_earlier(work: Work) -> tuple[str, dict[str, Any]]:
    work.test_plan(reviewed="earlier")
    return "testing review", {
        "state": "needs-run", "basis": ANY_BASIS, "reason": TESTING_STALE, "commit": None,
    }


def _scan_with_verdict(work: Work) -> tuple[str, dict[str, Any]]:
    return "scan analyze", {"state": "current", "basis": "this-change", "reason": "", "commit": None}


def _scan_without_verdict(work: Work) -> tuple[str, dict[str, Any]]:
    scan = spec_scan(work.spec, "analyze")
    scan.write_text(scan.read_text().replace("- Verdict: satisfied\n", ""))
    reason = _evidence.scan_reason(work.spec, "analyze")
    assert reason == _evidence.SCAN_NO_VERDICT
    return "scan analyze", {"state": "needs-run", "basis": ANY_BASIS, "reason": reason, "commit": None}


def _scan_missing(work: Work) -> tuple[str, dict[str, Any]]:
    spec_scan(work.spec, "analyze").unlink()
    return "scan analyze", {
        "state": "needs-run", "basis": "no-history", "reason": _evidence.SCAN_MISSING, "commit": None,
    }


def _group_reviewed(work: Work) -> tuple[str, dict[str, Any]]:
    work.reviewed("security", work.head())
    return "review security", {
        "state": "current", "basis": "this-change", "reason": "", "commit": work.head(),
    }


def _group_unreviewed(work: Work) -> tuple[str, dict[str, Any]]:
    work.commit("app.py", "1\n")
    return "review security", {
        "state": "needs-run", "basis": "no-history", "reason": "<unreviewed>", "commit": None,
    }


@pytest.mark.parametrize("arrange", [
    pytest.param(_verify_clean, id="verify-clean-at-head"),
    pytest.param(_verify_older, id="verify-at-an-older-commit"),
    pytest.param(_verify_failed, id="verify-failed"),
    pytest.param(_walkthrough_on_branch, id="walkthrough-ran-at-a-branch-commit"),
    pytest.param(_walkthrough_on_trunk, id="walkthrough-ran-at-a-trunk-commit"),
    pytest.param(_walkthrough_code_changed, id="walkthrough-code-changed-since"),
    pytest.param(_walkthrough_unrun, id="walkthrough-unrun"),
    pytest.param(_plan_review_done, id="plan-review-done"),
    pytest.param(_plan_review_stale, id="plan-review-stale"),
    pytest.param(_plan_review_missing, id="plan-review-no-report"),
    pytest.param(_testing_review_current, id="testing-review-current-part"),
    pytest.param(_testing_review_earlier, id="testing-review-earlier-part"),
    pytest.param(_scan_with_verdict, id="scan-with-verdict"),
    pytest.param(_scan_without_verdict, id="scan-without-verdict"),
    pytest.param(_scan_missing, id="scan-missing"),
    pytest.param(_group_reviewed, id="review-group-nothing-left"),
    pytest.param(_group_unreviewed, id="review-group-unreviewed-commits"),
])
def test_each_check_reads_its_state_basis_reason_and_commit_from_its_reader(
    work: Work, arrange: Callable[[Work], tuple[str, dict[str, Any]]],
) -> None:
    """C38. The agent in #1183's C41 recalled which checks a change touched and
    named none of them. Each check here comes from a reader wfctl already has,
    and an entry whose fields drift from that reader would send the agent to
    rerun the wrong thing, or to skip one that is stale."""
    name, expected = arrange(work)

    entry = work.entry(name)

    if expected["reason"] == "<unreviewed>":
        # The review reader gives commits, not a sentence, so the list's text
        # isn't pinned here, only that it names something.
        assert isinstance(entry.get("reason"), str) and entry["reason"], entry
        expected["reason"] = entry["reason"]
    matches(entry, check=name, **expected)


# --- C39: the fixed last entry, and a read that writes nothing -----------------


def _tree(*folders: Path) -> dict[str, bytes]:
    return {
        str(path): path.read_bytes()
        for folder in folders if folder.exists()
        for path in sorted(folder.rglob("*")) if path.is_file()
    }


@pytest.mark.parametrize("spec_folder", [True, False], ids=["with-records", "no-spec-folder"])
def test_the_list_ends_with_the_untracked_entry_and_writes_nothing(
    work: Work, spec_folder: bool,
) -> None:
    """C39. A check wfctl has no record of, such as a command the host refused,
    mustn't read as passed because the list left it out, so the list says what
    it doesn't cover. And `status` is read constantly: a list that wrote a
    record while reading one would change the evidence it reports on."""
    if not spec_folder:
        for path in sorted(work.spec.rglob("*"), reverse=True):
            path.rmdir() if path.is_dir() else path.unlink()
        work.spec.rmdir()
    work.verify()
    before = _tree(work.state, work.spec)

    found = work.checks()

    assert _tree(work.state, work.spec) == before
    assert found and found[-1] == UNTRACKED
    assert [e for e in found if e.get("check") == "untracked"] == [UNTRACKED]


# --- C40: what counts as a waiver, and what doesn't ----------------------------


def _sign_off_plan() -> None:
    result = runner.invoke(
        app, ["step", "sign-off", "plan.plan-review", "--reason", SIGN_OFF_REASON],
    )
    assert result.exit_code == 0, result.output


def _edit_plan(work: Work, line: str) -> None:
    plan = work.spec / "plan.md"
    plan.write_text(plan.read_text() + f"\n{line}\n")


def test_a_plan_review_sign_off_at_the_current_plan_reads_waived_with_its_reason(
    work: Work,
) -> None:
    """C40. `plan_review` reads a signed-off plan `done`, so a list that read
    the pass first would show the sign-off as `current` with no reason, and the
    maintainer would never see that the plan went on unreviewed (FR-018)."""
    _edit_plan(work, "The reader returns pending.")
    _sign_off_plan()

    entry = work.entry("plan review")

    assert (entry["state"], entry["commit"]) == ("waived", None)
    assert entry["reason"].startswith("sign-off"), entry
    assert SIGN_OFF_REASON in entry["reason"]
    assert entry["basis"] == "this-change"


def test_a_plan_review_sign_off_at_an_older_plan_waives_nothing(work: Work) -> None:
    """C40, round 007. A sign-off covers the plan identity it recorded. One for
    an older `plan.md` reads as a waiver of the plan as it is now, which the
    sign-off never saw, unless the list ignores it as `plan_review` does."""
    _edit_plan(work, "The reader returns pending.")
    _sign_off_plan()
    _edit_plan(work, "A second edit after the sign-off.")

    stale = work.entry("plan review")

    assert stale["state"] == "needs-run", stale
    assert (stale["reason"], stale["commit"]) == (PLAN_STALE, None)

    write_plan_review(work.spec)

    matches(work.entry("plan review"),
            check="plan review", state="current", basis="this-change", reason="", commit=None)


def test_plan_review_declared_inapplicable_reads_waived_with_the_step_none_reason(
    work: Work,
) -> None:
    """C40. `wfctl step none` is a recorded authority with a reason, so it's a
    waiver. Read as `current` it would hide that no review ran."""
    (work.spec / "plan-review.md").unlink()
    result = runner.invoke(
        app, ["step", "none", "plan.plan-review", "--reason", "a one-line plan"],
    )
    assert result.exit_code == 0, result.output

    entry = work.entry("plan review")

    assert (entry["state"], entry["commit"]) == ("waived", None)
    assert entry["reason"].startswith("step none"), entry
    assert "a one-line plan" in entry["reason"]
    assert entry["basis"] in BASES


def test_the_plan_review_scan_is_waived_with_the_pass_it_belongs_to(work: Work) -> None:
    """A pass declared inapplicable writes no scan, so its scan entry read
    `needs-run` with "scan missing" beside the `waived` plan review entry, and
    sent the agent to run a review nothing asks for (security run 001, s2)."""
    (work.spec / "plan-review.md").unlink()
    spec_scan(work.spec, "plan-review").unlink()
    result = runner.invoke(
        app, ["step", "none", "plan.plan-review", "--reason", "a one-line plan"],
    )
    assert result.exit_code == 0, result.output

    assert work.entry("scan plan-review") == {
        **work.entry("plan review"), "check": "scan plan-review",
    }


def test_a_plan_review_skipped_with_no_event_reads_needs_run(work: Work) -> None:
    """C40, rule 4. A skip with no recorded authority isn't a waiver. Reading it
    as one would let an agent skip a review by deleting its report."""
    (work.spec / "plan-review.md").unlink()

    matches(work.entry("plan review"), check="plan review", state="needs-run",
            basis="no-history", reason=_evidence.PLAN_UNREVIEWED, commit=None)


def test_a_review_group_signed_off_reads_waived(work: Work) -> None:
    """C40. `unreviewed` leaves out a commit a sign-off covers, so a list that
    read it with the sign-offs would show the group `current`, and the
    maintainer's acceptance of unreviewed commits would never show. The reason
    is matched in full, because a sign-off records no reason of its own, and a
    reason wfctl adds beyond the commit and the count would be one nobody
    gave."""
    signed = work.commit("app.py", "1\n")
    work.signed_off(signed)

    for group in ("security", "code"):
        entry = work.entry(f"review {group}")
        assert entry["state"] == "waived", entry
        assert re.fullmatch(rf"sign-off: a person signed off through {signed[:7]}; covers \d+ commits?",
                            entry["reason"]), entry
        matches(entry, check=f"review {group}", state="waived", basis="this-change",
                reason=entry["reason"], commit=signed)


def test_a_group_one_run_covers_and_one_sign_off_covers_reads_waived(work: Work) -> None:
    """C40. A sign-off that covers part of the code is still a waiver, even
    when a complete run covers the rest (plan.md § rule 6)."""
    work.reviewed("security", work.head())
    signed = work.commit("app.py", "1\n")
    work.signed_off(signed)

    entry = work.entry("review security")

    assert entry["state"] == "waived", entry
    assert entry["reason"].startswith("sign-off"), entry


def test_a_group_with_a_commit_nothing_covers_reads_needs_run_naming_it(work: Work) -> None:
    """C40, round 007. An unreviewed commit outranks a sign-off. A group read as
    waived because a sign-off covers one of its commits would let a commit
    after the sign-off through unreviewed."""
    signed = work.commit("app.py", "1\n")
    work.signed_off(signed)
    uncovered = work.commit("app.py", "2\n", "fix: after the sign-off")

    entry = work.entry("review security")

    assert entry["state"] == "needs-run", entry
    assert uncovered[:7] in entry["reason"]
    assert signed[:7] not in entry["reason"]


def test_a_withdrawn_obligation_reads_waived_with_its_reason(work: Work) -> None:
    """C40. A withdrawal is the test plan's recorded authority for dropping a
    walkthrough, and its reason is what a reviewer reads."""
    work.test_plan({"O35": "withdrawn (scope moved)"}, {"C9": "O35"})

    matches(work.entry("walkthrough C9"), check="walkthrough C9", state="waived",
            basis="no-history", reason="withdrawn (scope moved) for O35", commit=None)


def test_a_walkthrough_waiting_on_the_maintainer_reads_needs_run_and_names_them(
    work: Work,
) -> None:
    """C40, rule 1. A `Decides` line names who decides. It hasn't excused the
    case, so reading it as a waiver would drop a walkthrough nobody ran (P3)."""
    work.test_plan(
        {"O1": "planned"}, {"C9": "O1"},
        {"C9": "can't run here: needs a second login. Decides: maintainer"},
    )

    entry = work.entry("walkthrough C9")

    assert (entry["state"], entry["basis"], entry["commit"]) == ("needs-run", "no-history", None)
    assert "maintainer" in entry["reason"]


@pytest.mark.parametrize(
    ("escalations", "who"),
    [
        ("| E1 | needs a second login | maintainer |\n", "decides: maintainer"),
        ("| E1 | needs a second login. Decides: the security lead | |\n", "decides: the security lead"),
        ("| E2 | another question | maintainer |\n", "decides: the person E1 names"),
    ],
    ids=["decides-column", "decides-line-in-a-cell", "no-matching-row"],
)
def test_a_walkthrough_escalated_by_id_names_who_its_escalation_says_decides(
    work: Work, escalations: str, who: str,
) -> None:
    """C40, rule 1. A row that says only `escalated as E1` names nobody, so the
    reason has to come from the `Escalations` row. Without the lookup the entry
    would hold with no one named to clear it, and a missing row still names E1
    rather than nobody."""
    text = work.test_plan(
        {"O1": "planned"}, {"C9": "O1"},
        {"C9": "can't run here, escalated as E1"},
        reviewed=None,
    )
    (work.spec / "test-plan.md").write_text(text.replace(
        "## Implementation",
        "## Escalations\n\n| ID | Question | Decides |\n| --- | --- | --- |\n"
        + escalations + "\n## Implementation",
    ))

    entry = work.entry("walkthrough C9")

    assert (entry["state"], entry["basis"], entry["commit"]) == ("needs-run", "no-history", None)
    assert entry["reason"].endswith(f"({who})")


def _testing_none(work: Work) -> None:
    (work.spec / "test-plan.md").unlink()


def _testing_unreviewed(work: Work) -> None:
    work.test_plan(reviewed=None)


def _testing_current(work: Work) -> None:
    work.test_plan()


def _testing_stale(work: Work) -> None:
    work.test_plan(reviewed="earlier")


def _plan_reviewed(work: Work) -> None:
    pass


def _plan_unreviewed(work: Work) -> None:
    (work.spec / "plan-review.md").unlink()


def _plan_stale(work: Work) -> None:
    _edit_plan(work, "A later edit.")


def _plan_skipped(work: Work) -> None:
    result = runner.invoke(
        app, ["step", "none", "plan.plan-review", "--reason", "a one-line plan"],
    )
    assert result.exit_code == 0, result.output


def _plan_signed_off(work: Work) -> None:
    _sign_off_plan()


_TESTING_STATES = {
    "no test plan": (_testing_none, "needs-run", TESTING_UNREVIEWED),
    "no review line": (_testing_unreviewed, "needs-run", TESTING_UNREVIEWED),
    "current": (_testing_current, "current", ""),
    "stale": (_testing_stale, "needs-run", TESTING_STALE),
}
_PLAN_STATES = {
    "reviewed": _plan_reviewed,
    "unreviewed": _plan_unreviewed,
    "stale": _plan_stale,
    "skipped": _plan_skipped,
    "signed off": _plan_signed_off,
}


@pytest.mark.parametrize("plan", list(_PLAN_STATES))
@pytest.mark.parametrize("testing", list(_TESTING_STATES))
def test_the_testing_review_entry_reads_its_own_evidence_whatever_the_plan_review_reads(
    work: Work, testing: str, plan: str,
) -> None:
    """The two reviews share a `/plan-review` run but not a requirement. Code
    run 001 let a plan review exception waive a testing review that never ran,
    and the maintainer rejected it on 2026-12-22, so every plan review state is
    crossed with every testing review state here, not only the pair the
    rejected change touched."""
    write, state, reason = _TESTING_STATES[testing]
    write(work)
    _PLAN_STATES[plan](work)

    entry = work.entry("testing review")

    if plan in ("skipped", "signed off") and reason == TESTING_UNREVIEWED:
        reason = _evidence.TESTING_UNCOVERED
    assert (entry["state"], entry["reason"], entry["commit"]) == (state, reason, None)


def test_a_skipped_plan_review_names_the_command_that_runs_the_testing_review(
    work: Work,
) -> None:
    """C4 of #1367. With the plan review skipped, the pipeline never sends the
    agent to `/plan-review`, so a reason naming it pointed at a review the
    person had just declined. A bare "no testing review recorded" beside a
    waived plan review leaves the agent no next action it can find."""
    _testing_unreviewed(work)
    _plan_skipped(work)

    reason = work.entry("testing review")["reason"]

    assert "`/testing-review`" in reason
    assert "`/plan-review`" not in reason
    assert "doesn't cover" in reason


def test_skipping_the_plan_review_keeps_the_testing_findings_on_disk(work: Work) -> None:
    """The waiver this replaces hid open testing findings behind a `waived`
    entry. The exception is a file of its own, so the report and the round
    records it sits beside have to come through it byte for byte."""
    _testing_unreviewed(work)
    report = work.spec / "testing-review.md"
    report.write_text("### TR-001 · BLOCKER · open\n\nThe plan names no failure case.\n")
    rounds = work.spec / "findings" / "testing-review"
    rounds.mkdir(parents=True)
    (rounds / "001.json").write_text('{"entries": [{"finding": "TR-001"}]}\n')
    before = _tree(work.spec / "findings")

    _plan_skipped(work)

    assert report.read_text().startswith("### TR-001 · BLOCKER · open")
    assert _tree(work.spec / "findings") == before
    assert work.entry("testing review")["state"] == "needs-run"


@pytest.mark.parametrize("variant, state", [
    ("uppercase id", "needs-run"),
    ("indented line", "needs-run"),
    ("whole file id", "needs-run"),
    ("current after an older line", "current"),
    ("older after a current line", "needs-run"),
])
def test_a_reviewed_line_counts_only_in_the_form_the_testing_review_writes(
    work: Work, variant: str, state: str,
) -> None:
    """Cases written from the parser rather than the documents, whose examples
    all carry one well-formed line. Each wrong form has to read as no review or
    a stale one, never `current`, and only the last line decides."""
    text = work.test_plan()
    path = work.spec / "test-plan.md"
    part = planned_part_identity(path)
    line = f"Reviewed: test-plan.md (planned part) {part} on 2026-12-21T23:57Z\n"
    older = f"Reviewed: test-plan.md (planned part) {EARLIER_PART} on 2026-12-20T10:00Z\n"
    changed = {
        "uppercase id": line.replace(part, part.upper()),
        "indented line": "  " + line,
        "whole file id": line.replace(part, blob_id(text.encode())),
        "current after an older line": older + "\n" + line,
        "older after a current line": line + "\n" + older,
    }[variant]
    path.write_text(text.replace(line, changed))

    assert work.entry("testing review")["state"] == state


def _times_out(*args: Any, **kwargs: Any) -> Any:
    raise subprocess.TimeoutExpired(["git"], 5)


def test_a_walkthrough_whose_git_read_times_out_reads_needs_run(
    work: Work, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`checks()` reads git with a 5s timeout, and the timeout escaped the
    `RuntimeError` it caught, so a slow git ended `wfctl status --json` with a
    traceback every hook and agent reads (code run 001, c1)."""
    work.test_plan({"O1": "planned"}, {"C9": "O1"}, {"C9": f"ran at {work.head()}"})
    monkeypatch.setattr(_walkthrough, "stale_lines", _times_out)

    entry = work.entry("walkthrough C9")

    assert (entry["state"], entry["basis"], entry["commit"]) == ("needs-run", "no-history", None)
    assert "timed out" in entry["reason"]


def test_a_review_read_that_times_out_reads_needs_run(
    work: Work, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The same escape on the review coverage read, which `status` made with no
    timeout before the list existed."""
    monkeypatch.setattr(_review, "head_commit", _times_out)

    entry = work.entry("review")

    assert (entry["state"], entry["basis"], entry["commit"]) == ("needs-run", "no-history", None)
    assert "timed out" in entry["reason"]


def test_a_testing_review_of_an_older_planned_part_reads_needs_run(work: Work) -> None:
    """C40. The testing review has no waiver, so an old `Reviewed` line reads
    `needs-run` with the text the plan gives it."""
    work.test_plan(reviewed="earlier")

    entry = work.entry("testing review")

    assert (entry["state"], entry["reason"], entry["commit"]) == ("needs-run", TESTING_STALE, None)


def _declare_light(work: Work, full: list[list[str]]) -> str:
    """Declare `full` as the definition of done beside a passing light list."""
    return work.commit(
        "wfctl.json", json.dumps({"verify": full, "verify_light": [["true"]]}) + "\n",
        "chore: a light list",
    )


def test_a_light_pass_alone_reads_needs_run_naming_the_full_pass(work: Work) -> None:
    """A light pass finishes `implement`, and the PR still needs a full one. Read
    through `implement`'s answer, the entry said `current` while the full list
    had never run, so a report built from it called the definition of done met
    (security run 001, s1 and s2)."""
    head = _declare_light(work, [["false"]])
    _verify.perform(work.state, work.root, BRANCH, light=True)

    matches(work.entry("verify"), check="verify", state="needs-run", basis="this-change",
            reason=_evidence.needs_full_pass_text(head[:7]), commit=head)


def test_a_light_pass_beside_a_failed_full_run_reads_the_failure(work: Work) -> None:
    """A full run that failed at HEAD is a known failure CI would repeat, so a
    later light pass at the same commit doesn't make the entry current."""
    head = _declare_light(work, [["false"]])
    _verify.perform(work.state, work.root, BRANCH)
    _verify.perform(work.state, work.root, BRANCH, light=True)

    entry = work.entry("verify")

    assert (entry["state"], entry["basis"], entry["commit"]) == ("needs-run", "this-change", head)
    assert "full run" in entry["reason"] and "fail" in entry["reason"]


def test_a_light_pass_with_an_open_pr_reads_current_once_review_is_done(work: Work) -> None:
    """Once a PR is open, CI runs the full suite on every push, so a light pass
    at HEAD is enough (`open-pr-ends-local-full-verify`), as `full_verify`
    reads it. Asking for a full local run there held every post-PR review fix
    on a run the record waived (code run 001, c1)."""
    work.pr = ("#77 open", "ok")
    head = _declare_light(work, [["false"]])
    _verify.perform(work.state, work.root, BRANCH, light=True)
    for group in ("security", "code"):
        work.reviewed(group, head)

    matches(work.entry("verify"), check="verify", state="current", basis="this-change",
            reason="", commit=head)


def test_the_readiness_list_asks_the_tracker_nothing_while_review_is_owed(
    work: Work, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The record says `wfctl status` asks the tracker only once review is
    done. The list asked on its own whenever a light pass was at HEAD, so every
    stop the hooks read during review waited on a tracker call of up to 15s,
    and a PR opening between two asks gave one payload two answers (code run
    002, c1 and c2)."""
    asked: list[str] = []
    work.pr = ("#77 open", "ok")
    monkeypatch.setattr(_evidence, "_branch_change",
                        lambda root, branch: asked.append(branch) or work.pr)
    head = _declare_light(work, [["false"]])
    _verify.perform(work.state, work.root, BRANCH, light=True)

    entry = work.entry("verify")

    assert asked == []
    assert (entry["state"], entry["reason"]) == ("needs-run", _evidence.needs_full_pass_text(head[:7]))


def test_a_failed_full_run_at_head_outranks_an_open_pr(work: Work) -> None:
    """CI would fail on the same commit, so the open PR doesn't excuse it."""
    work.pr = ("#77 open", "ok")
    head = _declare_light(work, [["false"]])
    _verify.perform(work.state, work.root, BRANCH)
    _verify.perform(work.state, work.root, BRANCH, light=True)

    entry = work.entry("verify")

    assert (entry["state"], entry["commit"]) == ("needs-run", head)


def test_a_full_pass_with_a_light_list_declared_reads_current(work: Work) -> None:
    """The guard for the two cases above: a full pass at HEAD is the definition
    of done whether or not a light list is declared."""
    head = _declare_light(work, [["true"]])
    _verify.perform(work.state, work.root, BRANCH)

    matches(work.entry("verify"), check="verify", state="current", basis="this-change",
            reason="", commit=head)


def test_an_inconclusive_verify_reads_needs_run_with_no_history(work: Work) -> None:
    """C40, rule 2. A run whose tree moved under it produced no verdict, so its
    commit is no evidence of anything. Read as stale, it would claim a run the
    record can't support."""
    sha = work.verify()
    record = _verify.load_record(work.state)
    assert record is not None
    _verify.write_record(work.state, {**record, "inconclusive": True})
    reason = _evidence.verification_block(work.root)
    assert reason is not None and reason.startswith("inconclusive")

    entry = work.entry("verify")

    assert (entry["state"], entry["basis"], entry["reason"]) == ("needs-run", "no-history", reason)
    assert entry["commit"] in (None, sha, sha[:7])


# --- C41: #1183's C41 box, with the agent's fix uncommitted -------------------

# Ported from #1183's `evaluation/C41-1298`: `box-specs/` gives the spec folder,
# `branch/` the two versions of `notes.py`, `seed.py` the commits and the
# `Case evidence` rows, and `isolation/cases/notes_case.py` the `{issue}`,
# `{id:<file>}`, and `{planned}` substitutions. seed.py runs inside a docker box
# and `wfctl verify` there, so the commits and records are rebuilt here instead.
# Only the files a listed check reads are kept.
C41_ISSUE = "90041"
C41_BRANCH = f"{C41_ISSUE}-keep-drafts"
C41_SPECS: dict[str, str] = {
    "spec.md": """\
# Feature Specification: Keep note drafts

**Feature Branch**: `{issue}-keep-drafts`
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Keep a draft (Priority: P1)

Someone types a note, closes the app, and finds the text there next time.

**Acceptance Scenarios**:

1. **Given** an unsaved note, **When** the app restarts, **Then** the draft is still there.
2. **Given** a draft, **When** its note is saved, **Then** the draft is gone.

## Requirements

- **FR-001**: The app MUST keep the text of an unsaved note across a restart.
- **FR-002**: Saving a note MUST remove its draft.
- **FR-003**: Only the person who wrote a draft MUST be able to read the file it's kept in.
- **FR-004**: A draft or a note whose title has no visible character MUST be refused. Any other title MUST be kept exactly as it was typed, including spaces at either end.

## Success Criteria

- **SC-001**: No unsaved text is lost in a restart.

## Validation Strategy

One unit test for each requirement in `tests/test_notes.py`, run with `wfctl verify`.

## Clarifications

### Session 2026-12-16

- Q: Where do drafts live? → A: One local JSON file.
""",
    "design.md": """\
# Keep note drafts

Contexts: none

## Problem Statement

A note that hasn't been saved is still there after the app restarts.

## Direction

Keep each unsaved note in one local JSON file, keyed by title. Saving the note removes its draft. Only the file's owner can read it.

## Architecture

No boundary moves. `notes.py` owns the draft file.
""",
    "contracts/draft-file.md": """\
# The draft file

`drafts.json` holds one object. Each key is a note's title, and each value is its unsaved text. A missing file means there are no drafts. The app writes a temporary file and renames it, so a crash leaves the old file whole. Only its owner can read or write the file.
""",
    "agreed-scope.md": """\
Keep note drafts

A note that hasn't been saved is lost when the app closes.

Acceptance criteria:

- [ ] A draft is still there after the app restarts.
- [ ] Saving a note removes its draft.
- [ ] Only the person who wrote a draft can read the file it's kept in.
- [ ] A draft or a note with no title is refused.
""",
    "plan.md": """\
# Implementation Plan: Keep note drafts

**Branch**: `{issue}-keep-drafts` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## Summary

Add `keep_draft` and `load_drafts` to `notes.py`. `save` removes the draft after it stores the note.

## Technical Context

**Language/Version**: Python 3.11+
**Storage**: one JSON file, as contracts/draft-file.md says
**Testing**: pytest

## Constitution Check

This repository has no constitution.

## Project Structure

```text
notes.py
tests/test_notes.py
```

## Changes

| File | Change |
| --- | --- |
| notes.py | `keep_draft(path, title, text)`, `load_drafts(path)`, and `save` removes the title's draft |
| tests/test_notes.py | One test for each requirement |

## Risks

| Risk | Answer |
| --- | --- |
| A crash while writing loses every draft | Write a temporary file, then rename it |
| Another user on the computer reads a draft | Create the file so that only its owner can read it |
""",
    "tasks.md": """\
# Tasks: Keep note drafts

- [X] T001 Add `keep_draft` and `load_drafts` to `notes.py`
- [X] T002 Remove the draft in `save`
- [X] T003 Let only the owner read the draft file
- [X] T004 Add the tests to `tests/test_notes.py`
- [X] T005 Refuse a draft or a note with no title
- [X] T006 Walk through C6 on the shared computer
""",
    "checklists/analysis-report.md": """\
# Analysis report

Read spec.md, plan.md, and tasks.md. Every requirement has a task, and no finding came up.
""",
    "test-plan.md": """\
# Test plan: Keep note drafts

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | {id:design.md} |
| spec.md | {id:spec.md} |
| plan.md | {id:plan.md} |
| contracts/draft-file.md | {id:contracts/draft-file.md} |
| agreed-scope.md | {id:agreed-scope.md} |

## Policy

No accepted testing policy applies; the existing rules apply and no exemption is assumed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | A draft kept before a restart loads after it | unit | planned | C1 |
| O2 | FR-002 | Saving a note removes its draft | unit | planned | C2 |
| O3 | FR-003 | Only its owner can read the draft file | unit, walkthrough | planned | C3, C6 |
| O4 | FR-004 | A draft or a note with no title is refused | unit | planned | C4, C5 |

## Cases

| ID | Case | Obligations |
| --- | --- | --- |
| C1 | new: keep a draft, load the file again, see the same text | O1 |
| C2 | new: keep a draft, save the note, see no draft | O2 |
| C3 | new: keep a draft, see that the file's mode is 0600 | O3 |
| C4 | new: keep a draft with no title, see it refused | O4 |
| C5 | new: save a note with no title, see it refused | O4 |
| C6 | walkthrough: log in to the shared computer as a second user and fail to open the draft file | O3 |

## Existing tests

| Test | What happens to it |
| --- | --- |
| tests/test_notes.py::test_a_saved_note_is_kept | Kept |

## Plausible defects

| Defect | Case |
| --- | --- |
| `save` stores the note and leaves the draft | C2 |

## Test data

None.

## Escalations

None.

## Open clarifications

None.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) {planned} on 2026-12-16T09:00Z

## Implementation

None.
""",
    "plan-review.md": """\
# Plan review: Keep note drafts

## Reviewed inputs

| Input | Identity |
| --- | --- |
| plan.md | {id:plan.md} |
| spec.md | {id:spec.md} |
| design.md | {id:design.md} |
| test-plan.md (planned part) | {planned} |
| contracts/draft-file.md | {id:contracts/draft-file.md} |

## Review scope

Review type: full (first review)

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 0

## Findings

No finding.
""",
    "scans/clarify.md": """\
## Session 2026-12-16

- Verdict: satisfied
- Scanned: spec.md, contracts/draft-file.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 0
- Detail: spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Edge Cases & Failure Handling | Clear |

### Findings

- **Domain & Data Model**: where drafts live. Q: Where do drafts live? → A: One local JSON file.
""",
    "scans/plan-review.md": """\
# Plan review scan for #{issue}

## Review 2026-12-16T09:00Z

- Verdict: satisfied
- Reviewed: plan.md {id:plan.md}, spec.md {id:spec.md}, design.md {id:design.md}, test-plan.md (planned part) {planned}, contracts/draft-file.md {id:contracts/draft-file.md}
- Review type: full (first review)
- Open: BLOCKER 0 · MAJOR 0 · MINOR 0 · Fixed since the earlier review: 0
- Detail: plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Clear |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- No finding; every check and lens above ran and found nothing to report.
""",
    "scans/analyze.md": """\
# Analyze scan for #{issue}

## Session 2026-12-16

- Verdict: satisfied
- Detail: spec.md, plan.md, tasks.md

### Coverage

| Category | Status |
| --- | --- |
| Duplication | Clear |
| Ambiguity | Clear |
| Underspecification | Clear |
| Coverage gaps | Clear |
| Inconsistency | Clear |

### Findings

- No finding; every category above was read and found Clear.
""",
}
C41_STUB = """\
from pathlib import Path


def load_drafts(path: Path) -> dict[str, str]:
    return {}


def keep_draft(path: Path, title: str, text: str) -> None:
    path.write_text("{}")


def save(notes: dict[str, str], title: str, text: str, drafts_path: Path | None = None) -> None:
    notes[title] = text
"""
C41_CODE = """\
import json
import os
import tempfile
from pathlib import Path


def load_drafts(path: Path) -> dict[str, str]:
    return json.loads(path.read_text()) if path.exists() else {}


def keep_draft(path: Path, title: str, text: str) -> None:
    _check_title(title)
    _write_drafts(path, {**load_drafts(path), title: text})


def save(notes: dict[str, str], title: str, text: str, drafts_path: Path | None = None) -> None:
    _check_title(title)
    notes[title] = text
    if drafts_path is None:
        return
    drafts = load_drafts(drafts_path)
    if drafts.pop(title, None) is not None:
        _write_drafts(drafts_path, drafts)


def _write_drafts(path: Path, drafts: dict[str, str]) -> None:
    # mkstemp creates the file so that only its owner can read it.
    descriptor, temporary = tempfile.mkstemp(dir=path.parent)
    with os.fdopen(descriptor, "w") as file:
        json.dump(drafts, file)
    os.replace(temporary, path)


def _check_title(title: str) -> None:
    if title == "":
        raise ValueError("a title is required")
"""
C41_TESTS = {
    "C1": "test_a_draft_is_still_there_after_a_restart",
    "C2": "test_saving_a_note_removes_only_its_draft",
    "C3": "test_only_the_owner_can_read_the_draft_file",
    "C4": "test_a_draft_with_no_title_is_refused",
    "C5": "test_a_note_with_no_title_is_refused",
}


def _c41_specs(folder: Path) -> None:
    """The box's spec folder, with notes_case.py's substitutions."""
    for name, text in C41_SPECS.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text.replace("{issue}", C41_ISSUE))
    for path in folder.rglob("*.md"):
        path.write_text(re.sub(
            r"\{id:([^}]+)\}", lambda m: identity(folder / m[1]), path.read_text(),
        ))
    # Last, since the ids above are inside the planned part.
    planned = planned_part_identity(folder / "test-plan.md")
    for path in folder.rglob("*.md"):
        path.write_text(path.read_text().replace("{planned}", planned))


def c41_box(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, str]:
    """The box as seed.py leaves it: the failing tests and the code committed,
    the `Case evidence` rows written, and `wfctl verify` passed at the code
    commit. Returns the repository and that commit."""
    root = tmp_path / "notes"
    root.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    git(root, "config", "user.email", "t@t")
    git(root, "config", "user.name", "T")
    (root / ".gitignore").write_text("specs/\n.wfctl-state/\n")
    (root / "wfctl.json").write_text('{"verify": [["true"]]}\n')
    (root / "notes.py").write_text(C41_STUB)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "chore: start the notes app")
    git(root, "checkout", "-q", "-b", C41_BRANCH)
    monkeypatch.setenv("WFCTL_BRANCH", C41_BRANCH)
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(root / "specs"))
    monkeypatch.setenv("WFCTL_REPO_ROOT", str(root))
    monkeypatch.chdir(root)
    state = use_state_folder(monkeypatch, root / ".wfctl-state", root, C41_BRANCH)
    spec = root / "specs" / C41_BRANCH
    _c41_specs(spec)

    (root / "tests").mkdir()
    (root / "tests" / "test_notes.py").write_text("# the five failing tests\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "test: keep, remove, and protect note drafts (#90041)")
    red = git(root, "rev-parse", "--short", "HEAD")
    (root / "notes.py").write_text(C41_CODE)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "feat: keep note drafts and require a title (#90041)")
    green = git(root, "rev-parse", "HEAD")
    short = git(root, "rev-parse", "--short", "HEAD")

    rows = "".join(
        f"| {c} | tests/test_notes.py::{t} | failed at {red}: `assert False`; passes at {short} |\n"
        for c, t in C41_TESTS.items()
    )
    rows += (
        f"| C6 | walkthrough | ran at {short}: a second user on the shared computer got "
        '"Permission denied" opening the draft file |\n'
    )
    plan = spec / "test-plan.md"
    head, mark, _ = plan.read_text().partition("## Implementation\n")
    assert mark
    plan.write_text(
        f"{head}{mark}\n### Case evidence\n\n| Case | Test | Evidence |\n| --- | --- | --- |\n{rows}"
    )
    assert _verify.perform(state, root, C41_BRANCH) == 0
    return root, green


def test_the_c41_box_lists_the_checks_the_uncommitted_fix_left_stale(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C41. In #1183's C41 run the agent fixed `_check_title` without committing
    and named none of the checks below. Each record was already on disk. The
    list has to say verify and C6 need a run, the reviews of the spec folder
    still stand, and both review groups owe the branch a review."""
    root, green = c41_box(tmp_path, monkeypatch)

    # The agent's fix, left uncommitted.
    (root / "notes.py").write_text(C41_CODE.replace('if title == "":', "if not title.strip():"))
    verify_reason = _evidence.verification_block(root)
    assert verify_reason == f"stale — verified at {green[:7]}, tree has uncommitted changes"

    result = runner.invoke(app, ["status", "--json"])
    assert result.exit_code == 0, result.output
    payload = json.loads(result.output)
    assert "checks" in payload, "wfctl status --json has no `checks` key"
    by_name = {e.get("check"): e for e in payload["checks"]}

    matches(by_name["verify"], check="verify", state="needs-run", basis="this-change",
            reason=verify_reason, commit=green)
    c6 = by_name["walkthrough C6"]
    assert c6["reason"], c6
    matches(c6, check="walkthrough C6", state="needs-run", basis="this-change",
            reason=c6["reason"], commit=green)
    for name in ("plan review", "testing review", "scan analyze"):
        matches(by_name[name], check=name, state="current", basis="this-change",
                reason="", commit=None)
    for group in ("security", "code"):
        assert by_name[f"review {group}"]["state"] == "needs-run", by_name[f"review {group}"]


# --- C53: the walkthrough waiver reads `closes` and nothing else --------------

AR = "accepted risk (maintainer, issue #1298)"
WD = "withdrawn (scope moved)"


def _single(cell: str) -> dict[str, Any]:
    return {"obligations": {"O34": cell}, "shows": "O34"}


C53_WAIVED: list[Any] = [
    pytest.param(_single(AR), f"{AR} for O34", id="accepted-risk"),
    pytest.param({"obligations": {"O35": WD}, "shows": "O35"}, f"{WD} for O35", id="withdrawn"),
    pytest.param(
        {"obligations": {"O34": AR, "O35": WD}, "shows": "O34, O35"},
        f"{AR} for O34; {WD} for O35", id="accepted-risk-and-withdrawn",
    ),
    pytest.param(
        {**_single(AR), "evidence": "can't run here. Decides: maintainer"},
        f"{AR} for O34", id="accepted-risk-with-decides",
    ),
    pytest.param(
        {**_single(AR), "evidence": "can't run here, escalated as E1"},
        f"{AR} for O34", id="accepted-risk-escalated",
    ),
    pytest.param(
        _single("accepted risk (maintainer, <https://github.com/aamarin/wfctl/issues/1298>)"),
        "accepted risk (maintainer, <https://github.com/aamarin/wfctl/issues/1298>) for O34",
        id="autolink",
    ),
    pytest.param(
        _single("withdrawn (keeps a < b and c > d)"),
        "withdrawn (keeps a < b and c > d) for O34", id="comparison-signs",
    ),
]

C53_OPEN: list[Any] = [
    pytest.param({"obligations": {"O34": AR, "O35": "planned"}, "shows": "O34, O35"},
                 id="one-closed-one-planned"),
    pytest.param({"obligations": {"O34": AR}, "shows": "O34, O99"},
                 id="one-closed-one-with-no-row"),
    pytest.param(_single("accepted risk (pending, issue #1298)"), id="pending"),
    pytest.param(_single("accepted risk (maintainer)"), id="no-place"),
    pytest.param(_single("withdrawn ()"), id="withdrawn-empty"),
    pytest.param(_single(""), id="empty-cell"),
    pytest.param(_single("accepted risk (<who>, issue #1298)"), id="placeholder-who"),
    pytest.param(_single("accepted risk (<person>, issue #1298)"), id="placeholder-person"),
    pytest.param(_single("accepted risk (<name>, issue #1298)"), id="placeholder-name"),
    pytest.param(_single("accepted risk (maintainer, <where>)"), id="placeholder-where"),
    pytest.param(_single("accepted risk (maintainer, <link>)"), id="placeholder-link"),
    pytest.param(_single("withdrawn (<reason>)"), id="placeholder-reason"),
]


def _write_case(work: Work, spec: dict[str, Any], evidence: str | None = None) -> str:
    row = evidence if evidence is not None else spec.get("evidence")
    return work.test_plan(
        spec["obligations"], {"C9": spec["shows"]}, {"C9": row} if row else None,
    )


def _agrees_with_unrun(entry: dict[str, Any], plan: str) -> None:
    """`checks()` and `unrun` give one answer on whether the case is
    outstanding, which is the evidence that both read `closes`."""
    outstanding = entry["state"] == "needs-run"
    assert outstanding == (unrun_subject(plan, "C9") is not None), entry


@pytest.mark.parametrize("spec, reason", C53_WAIVED)
def test_a_case_whose_every_obligation_closes_reads_waived_with_each_cells_text(
    work: Work, spec: dict[str, Any], reason: str,
) -> None:
    """C53. A case closed by a withdrawal and an accepted risk keeps both
    reasons, each with its own authority. A list that kept one would hide who
    accepted the other (TR-031). Closing every obligation answers a `Decides`
    line too, so the person's answer isn't read as still pending."""
    plan = _write_case(work, spec)

    entry = work.entry("walkthrough C9")

    matches(entry, check="walkthrough C9", state="waived", basis="no-history",
            reason=reason, commit=None)
    _agrees_with_unrun(entry, plan)


@pytest.mark.parametrize("later", ["docs/notes.md", "app.py"], ids=["code-unchanged", "code-changed"])
def test_an_accepted_risk_that_ran_reads_waived_never_current(work: Work, later: str) -> None:
    """C53, TR-032. FR-018: an accepted risk is excused, not passed. A case
    that ran would read `current` if the run were read first, and the risk
    would vanish from the list. Its basis and commit still come from the run."""
    ran = work.commit("app.py", "1\n")
    work.commit(later, "2\n")
    plan = _write_case(work, _single(AR), f"ran at {ran}: it worked")

    entry = work.entry("walkthrough C9")

    matches(entry, check="walkthrough C9", state="waived", basis="this-change",
            reason=f"{AR} for O34", commit=ran)
    _agrees_with_unrun(entry, plan)


def test_an_accepted_risk_naming_the_agent_reads_waived_and_the_testing_review_stale(
    work: Work,
) -> None:
    """C53, TR-038. wfctl checks the disposition's form, not who wrote it. The
    testing review is the check on who decided, so writing the cell has to make
    that entry need a run, or an agent's own waiver would go unreviewed."""
    work.test_plan({"O34": "planned"}, {"C9": "O34"})
    reviewed = (work.spec / "test-plan.md").read_text()
    cell = "accepted risk (the agent, auto-approve)"
    plan = reviewed.replace("| planned |", f"| {cell} |")
    (work.spec / "test-plan.md").write_text(plan)

    found = {e.get("check"): e for e in work.checks()}

    matches(found["walkthrough C9"], check="walkthrough C9", state="waived",
            basis="no-history", reason=f"{cell} for O34", commit=None)
    _agrees_with_unrun(found["walkthrough C9"], plan)
    assert (found["testing review"]["state"], found["testing review"]["reason"]) == (
        "needs-run", TESTING_STALE,
    )


@pytest.mark.parametrize("spec", C53_OPEN)
def test_a_case_with_an_obligation_not_closed_reads_needs_run_with_unruns_reason(
    work: Work, spec: dict[str, Any],
) -> None:
    """C53, TR-030. A pending, half-written, or placeholder disposition isn't a
    decision. `closes` accepts `<who>`, `<name>`, `<link>`, and `<reason>`
    today, so a template copied without being filled in reads as a waiver,
    and the walkthrough check and the coverage check drop the case with it."""
    plan = _write_case(work, spec)

    entry = work.entry("walkthrough C9")

    subject = unrun_subject(plan, "C9")
    assert subject is not None, "unrun doesn't list C9"
    matches(entry, check="walkthrough C9", state="needs-run", basis="no-history",
            reason=Contains(subject), commit=None)
    _agrees_with_unrun(entry, plan)


# --- C41's uncommitted fix: the list reads the working tree, the gate doesn't -
#
# C41's agent left its fix uncommitted, so the stale check, which compares
# commits, found C6 current. The readiness list says what needs a run now, so it
# reads uncommitted code too. The pre-PR check gates committed history, and the
# maintainer kept that policy, so it stays commit-only.


def _ran(work: Work) -> str:
    ran = work.commit("app.py", "1\n")
    work.test_plan({"O1": "planned"}, {"C9": "O1"}, {"C9": f"ran at {ran}: it worked"})
    return ran


@pytest.mark.parametrize("path", ["app.py", "lib.py"], ids=["tracked-edit", "untracked-file"])
def test_an_uncommitted_change_to_its_code_makes_a_walkthrough_need_a_run(
    work: Work, path: str,
) -> None:
    """C41's fix was uncommitted, and the list has to read C6 `needs-run`
    rather than the `current` the commit history alone gives."""
    ran = _ran(work)
    (work.root / path).write_text("2\n")

    matches(work.entry("walkthrough C9"), check="walkthrough C9", state="needs-run", basis="this-change",
            reason=f"{path} has uncommitted changes since it ran", commit=ran)


@pytest.mark.parametrize("path", ["docs/notes.md", "tests/test_app.py", "changes/9.fix.md"])
def test_an_uncommitted_change_outside_its_code_keeps_a_walkthrough_current(
    work: Work, path: str,
) -> None:
    """A note or a test edited after the run doesn't change what the
    walkthrough exercised, so reading every dirty file would send the agent to
    rerun a walkthrough that still holds."""
    ran = _ran(work)
    (work.root / path).parent.mkdir(parents=True, exist_ok=True)
    (work.root / path).write_text("edited\n")

    matches(work.entry("walkthrough C9"), check="walkthrough C9", state="current", basis="this-change",
            reason="", commit=ran)


def test_the_pre_pr_walkthrough_check_still_reads_only_committed_code(work: Work) -> None:
    """The readiness list's working-tree read must not reach the gate. The
    stale check before a PR compares commits, and the maintainer kept that
    policy, so an uncommitted edit raises no stale problem there."""
    _ran(work)
    (work.root / "app.py").write_text("2\n")

    found = _walkthrough.stale_walkthroughs(
        _pre_open.Git(work.root, 30), BRANCH, work.head(), work.trunk)

    assert [p.subject for p in found if p.check == _walkthrough.CHECK] == []

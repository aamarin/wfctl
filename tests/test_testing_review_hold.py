"""wfctl holds implementation until a testing review reads the current test plan.

An exception for the plan review (using `wfctl step none plan.plan-review`) used
to let an unattended agent start code on a test plan nobody had reviewed. The
readiness list said the review was owed, and `next_command` still said
`/speckit.implement`, so the agent followed the command (#1367).

Every case reads what wfctl prints, through the CLI, so the tests don't depend on
which module sets the hold. The reasons are written out rather than imported,
since an agent reads them to decide what to run. The case IDs are the ones in
the change's `test-plan.md`.
"""
from __future__ import annotations

import json
import types
from pathlib import Path
from typing import Any

import pytest
from click.testing import Result
from typer.testing import CliRunner

from tests.conftest import BRANCH_ID, CLEAN_PLAN
from wfctl import _design_exceptions
from wfctl._evidence import build_evidence
from wfctl._plan_review import COPY_NAME, REPORT_NAME, blob_id, planned_part_identity
from wfctl._stall import digest
from wfctl.cli import app
from wfctl.core import append_event
from wfctl.evidence import grant_auto_approve, record_blocked
from wfctl.session import _auto_continue

runner = CliRunner()

BRANCH = "418-storyctl"
SESSION = "sess-a"
OPEN_TASKS = "- [x] T001 done\n- [ ] T002 not yet\n"
DONE_TASKS = "- [x] T001 done\n- [x] T002 done\n"
# What a planned part hashed to before a later edit.
EARLIER_PART = blob_id(b"an earlier planned part\n")

NO_PLAN = "no test plan to review; run `/test-planning`"
UNCOVERED = (
    "no testing review recorded, and waiving the plan review doesn't cover it; "
    "run `/testing-review`"
)
STALE = "the test plan changed since its testing review"
UNREADABLE = "can't read the findings in testing-review.md; run `/testing-review`"


def _blockers(*ids: str) -> str:
    return f"the testing review left a BLOCKER open: {', '.join(ids)}"


# What a test plan can hold when the agent asks what to run next.
STATES = (
    "missing", "empty", "not utf-8", "pending", "older line", "outdated",
    "outdated last", "current", "current last",
)
HELD = {
    "missing": (NO_PLAN, "/test-planning"),
    "empty": (NO_PLAN, "/test-planning"),
    "not utf-8": (UNCOVERED, "/testing-review"),
    "pending": (UNCOVERED, "/testing-review"),
    "older line": (UNCOVERED, "/testing-review"),
    "outdated": (STALE, "/testing-review"),
    "outdated last": (STALE, "/testing-review"),
}


class Branch:
    """A branch whose steps through `decompose` are done, with one task open."""

    def __init__(self, made: types.SimpleNamespace) -> None:
        self.root: Path = made.repo_root
        self.spec: Path = made.spec_dir
        self.state: Path = made.agent_dir
        self.plan = self.spec / "test-plan.md"
        self.report = self.spec / "testing-review.md"
        made.stage_upstream_of("tasks", tasks=OPEN_TASKS)

    def skip_plan_review(self) -> None:
        _design_exceptions.write(self.spec, "plan.plan-review", "a small change")

    def auto_approve(self, on: bool) -> None:
        grant_auto_approve(self.state, on, BRANCH_ID)

    def tasks(self, text: str) -> None:
        (self.spec / "tasks.md").write_text(text)

    def test_plan(self, state: str, obligation: str = "it stops") -> None:
        """Write `test-plan.md` in `state`, and a clean report beside a review."""
        head = f"# Test plan\n\n## Obligations\n\n{obligation}\n\n"
        if state == "missing":
            self.plan.unlink(missing_ok=True)
            return
        if state == "empty":
            self.plan.write_text("")
            return
        if state == "not utf-8":
            self.plan.write_bytes(head.encode() + b"\xff\xfe\n\n## Assessment\n\nPending.\n")
            return
        self.plan.write_text(head + "## Assessment\n\n")
        now = f"Reviewed: test-plan.md (planned part) {planned_part_identity(self.plan)} on X\n"
        before = f"Reviewed: test-plan.md (planned part) {EARLIER_PART} on X\n"
        body = {
            "pending": "Pending: plan review hasn't assessed this plan yet.\n",
            "older line": f"Reviewed: plan.md {EARLIER_PART} on X\n",
            "outdated": before,
            "outdated last": now + "\n" + before,
            "current": now,
            "current last": before + "\n" + now,
        }[state]
        self.plan.write_text(head + "## Assessment\n\n" + body)
        if state not in ("pending", "older line"):
            self.findings()

    def findings(self, *found: tuple[str, str, str]) -> None:
        """Write `testing-review.md` with these (ID, priority, status) findings."""
        listed = "".join(
            f"### {i} · {priority} · {status}\n\nThe plan names no failure case.\n\n"
            for i, priority, status in found
        )
        self.report.write_text("# Testing review\n\n## Findings\n\n" + (listed or "none\n"))

    def answer(self, *ids: str) -> None:
        """Record a person's answer below the part the review read."""
        lines = "".join(f"- {i} answered: maintainer: defer it to #9 (session of today)\n" for i in ids)
        self.plan.write_text(
            self.plan.read_text().split("\n## Open clarifications\n")[0]
            + "\n## Open clarifications\n\n" + lines
        )

    # --- reading ---------------------------------------------------------

    def status(self) -> dict[str, Any]:
        result = runner.invoke(app, ["status", "--json"])
        assert result.exit_code == 0, result.output
        payload: dict[str, Any] = json.loads(result.output)
        return payload

    def implement(self) -> dict[str, Any]:
        step: dict[str, Any] = next(s for s in self.status()["steps"] if s["name"] == "implement")
        return step

    def route(self) -> tuple[Any, ...]:
        """What decides the agent's next move, as one value to compare."""
        payload = self.status()
        step = next(s for s in payload["steps"] if s["name"] == "implement")
        return (
            payload["current"], payload["next_command"], payload["auto"],
            payload["attention"], step["state"], step["reason"],
        )

    def digest(self) -> str:
        return digest(build_evidence(self.spec, self.root, self.state))


@pytest.fixture
def branch(storyctl_dir: types.SimpleNamespace) -> Branch:
    return Branch(storyctl_dir)


FREE = ("implement", "/speckit.implement", True, None, "in_progress", None)


def _held(reason: str, command: str = "/testing-review") -> tuple[Any, ...]:
    return ("implement", command, True, None, "in_progress", reason)


def _asked(*ids: str) -> tuple[Any, ...]:
    """The hold on an open BLOCKER, which waits for a person."""
    attention = {
        "kind": "approval", "step": "implement",
        "detail": f"tell the agent how to settle {', '.join(ids)}, described in testing-review.md",
    }
    return ("implement", "/testing-review", False, attention, "in_progress", _blockers(*ids))


# --- C1, C2, C22: when the hold stands -----------------------------------------


@pytest.mark.parametrize("auto_approve", [True, False])
@pytest.mark.parametrize("state", STATES)
def test_an_exception_for_the_plan_review_leaves_the_testing_review_owed(
    branch: Branch, state: str, auto_approve: bool,
) -> None:
    """C1 [O1, O2, O3, O4, O5, O6, O9]. The next command was `/speckit.implement`
    in every one of these states, so an unattended run wrote code against a plan
    nobody had read. The run stays automatic, since the agent can clear each of
    these holds itself."""
    branch.skip_plan_review()
    branch.auto_approve(auto_approve)
    branch.test_plan(state)

    payload = branch.status()
    entry = next(c for c in payload["checks"] if c["check"] == "testing review")

    if state in HELD:
        reason, command = HELD[state]
        assert branch.route() == _held(reason, command)
        assert branch.implement()["annotation"] == f"1/2 done  {reason}"
        assert entry["state"] == "needs-run"
    else:
        assert branch.route() == FREE
        assert branch.implement()["annotation"] == "1/2 done"
        assert entry["state"] == "current"


def test_a_task_list_with_no_boxes_is_held_without_a_tally(branch: Branch) -> None:
    """C24 [O1]. A `tasks.md` with no checkbox proves no work done, so it reads
    open, and there's no count to show. The run is still at `tasks`, and the
    held step below it shows the reason alone rather than `None` beside it."""
    branch.skip_plan_review()
    branch.test_plan("pending")
    branch.tasks("# Tasks\n\nWrite the code.\n")

    assert branch.status()["next_command"] == "/speckit.tasks"
    assert branch.implement()["annotation"] == UNCOVERED


def test_a_plan_refined_after_its_review_is_held_again(branch: Branch) -> None:
    """C2 [O1, O18]. A review covers the plan it read. A plan refined partway
    through the tasks holds obligations nobody reviewed, so the hold returns
    until a review reads them."""
    branch.skip_plan_review()

    branch.test_plan("pending")
    assert branch.route() == _held(UNCOVERED)
    branch.test_plan("current")
    assert branch.route() == FREE
    branch.plan.write_text(branch.plan.read_text().replace("it stops", "it stops twice"))
    assert branch.route() == _held(STALE)
    branch.test_plan("current", "it stops twice")
    assert branch.route() == FREE


def test_an_answer_alone_never_lifts_the_hold(branch: Branch) -> None:
    """C22 [O28]. The reviewer closes a finding, not the person's answer and not
    the agent that wrote it down. Answering one of two BLOCKERs, or both, leaves
    the hold on both, and closing one leaves it on the other. This is the
    deferral case, where the plan never changes."""
    branch.skip_plan_review()
    branch.test_plan("current")
    branch.findings(("TR-001", "BLOCKER", "open"), ("TR-004", "BLOCKER", "open"))
    assert branch.route() == _asked("TR-001", "TR-004")

    branch.answer("TR-001")
    assert branch.route() == _asked("TR-001", "TR-004")
    branch.answer("TR-001", "TR-004")
    assert branch.route() == _asked("TR-001", "TR-004")

    branch.findings(("TR-001", "BLOCKER", "fixed"), ("TR-004", "BLOCKER", "open"))
    assert branch.route() == _asked("TR-004")
    branch.findings(("TR-001", "BLOCKER", "fixed"), ("TR-004", "BLOCKER", "fixed"))
    assert branch.route() == FREE


def test_a_closed_blocker_needs_a_review_of_the_plan_as_it_is_now(branch: Branch) -> None:
    """C22 [O28]. An answer that changes the plan leaves a review of the older
    plan. A report with every BLOCKER `fixed` doesn't lift the hold until the
    `Reviewed` line names the refined plan too."""
    branch.skip_plan_review()
    branch.test_plan("current")
    branch.findings(("TR-001", "BLOCKER", "open"))
    assert branch.route() == _asked("TR-001")

    branch.plan.write_text(branch.plan.read_text().replace("it stops", "it stops and says why"))
    assert branch.route() == _held(STALE)
    branch.findings(("TR-001", "BLOCKER", "fixed"))
    assert branch.route() == _held(STALE)
    branch.test_plan("current", "it stops and says why")
    branch.findings(("TR-001", "BLOCKER", "fixed"))
    assert branch.route() == FREE


# --- C21, C23: what the review left --------------------------------------------


@pytest.mark.parametrize("auto_approve", [True, False])
def test_an_open_blocker_waits_for_a_person(branch: Branch, auto_approve: bool) -> None:
    """C21 [O3, O9, O27]. The agent can't answer a BLOCKER, so the run isn't
    automatic and `attention` names each one, whatever the approval mode. The
    detail says to tell the agent rather than to edit the report, since only the
    reviewer writes that file (PR-042). The readiness entry still reads
    `current`, because the review did read this plan."""
    branch.skip_plan_review()
    branch.auto_approve(auto_approve)
    branch.test_plan("current")

    branch.findings(("TR-001", "BLOCKER", "open"))
    assert branch.route() == _asked("TR-001")
    branch.findings(
        ("TR-001", "BLOCKER", "open"), ("TR-002", "MAJOR", "open"), ("TR-004", "BLOCKER", "open"),
    )
    assert branch.route() == _asked("TR-001", "TR-004")
    assert branch.implement()["annotation"] == f"1/2 done  {_blockers('TR-001', 'TR-004')}"
    entry = next(c for c in branch.status()["checks"] if c["check"] == "testing review")
    assert entry["state"] == "current"


@pytest.mark.parametrize("found", [
    (("TR-001", "MAJOR", "open"), ("TR-002", "MINOR", "open")),
    (("TR-001", "BLOCKER", "fixed"),),
], ids=["major and minor", "fixed blocker"])
def test_only_an_open_blocker_holds_after_a_current_review(
    branch: Branch, found: tuple[tuple[str, str, str], ...],
) -> None:
    """C21 [O3]. A BLOCKER is the one priority that stops code
    (`pre-code-testing-review`). Holding on a MAJOR would ask a person about a
    gap the agent is allowed to go on past."""
    branch.skip_plan_review()
    branch.test_plan("current")
    branch.findings(*found)

    assert branch.route() == FREE


def test_an_open_blocker_adds_nothing_where_the_hold_doesnt_apply(branch: Branch) -> None:
    """C21 [O11]. With no exception, `/plan-review` settles the BLOCKER, and a
    finished branch isn't reopened for one. A host block says something else is
    in the way, and it comes first."""
    branch.test_plan("current")
    branch.findings(("TR-001", "BLOCKER", "open"))
    assert branch.route() == FREE

    branch.tasks(DONE_TASKS)
    before = branch.route()
    branch.skip_plan_review()
    assert branch.route() == before

    branch.tasks(OPEN_TASKS)
    record_blocked(branch.state, BRANCH, "push", "host refused", "implement")
    blocked = {"kind": "blocked", "step": "implement", "detail": "push"}
    assert branch.route() == (
        "implement", "/speckit.implement", False, blocked, "in_progress", "host refused",
    )


@pytest.mark.parametrize("report", [
    None,
    b"# Testing review\n\n## Findings\n\n### TR-001 BLOCKER open\n\nNo dots.\n",
    b"# Testing review\n\n## Findings\n\n### TR-001 \xff BLOCKER \xff open\n\nBad bytes.\n",
    "# Testing review\n\n### TR-001 · BLOCKER · open\n\nNo section.\n".encode(),
    "# Testing review\n\n## Findings\n\n```text\n### TR-001 · BLOCKER · open\n".encode(),
    "# Testing review\n\n## Findings\n\n### TR-001 · CRITICAL · open\n\nNo such priority.\n".encode(),
    b"# Testing review\n\nReview state: not run\n\n## Findings\n\nnone\n",
    "# Testing review\n\n## Findings\n\n### Missing case · BLOCKER · open\n\nNo ID.\n".encode(),
    ("# Testing review\n\n## Findings\n\n### TR-001 · MAJOR · open\n\nOne.\n\n"
     "### TR-001 · MAJOR · fixed\n\nTwo.\n").encode(),
], ids=["missing", "refused heading", "bytes that break a heading", "no findings section",
        "code block that never closes", "unknown priority", "review that didn't run",
        "heading with no ID", "ID with two headings"])
def test_a_report_wfctl_cant_read_holds_the_step(branch: Branch, report: bytes | None) -> None:
    """C23 [O6, O9, O29]. The `Reviewed` line says a review ran, but a report
    that can't be read might hold an open BLOCKER. wfctl asks for the review
    again rather than taking silence as none, and the agent can run it without a
    person."""
    branch.skip_plan_review()
    branch.test_plan("current")
    if report is None:
        branch.report.unlink()
    else:
        branch.report.write_bytes(report)

    assert branch.route() == _held(UNREADABLE)


def _record(branch: Branch, tmp_path: Path) -> Result:
    """Save the current report's round with nothing decided, as the agent does
    before a reviewer overwrites the report."""
    table = tmp_path / "round-table.json"
    table.write_text("[]")
    return runner.invoke(
        app, ["review", "findings", "--report", "testing-review", "--file", str(table)])


@pytest.mark.parametrize(("status", "route"), [
    ("open", _asked("TR-001")), ("fixed", FREE),
], ids=["open blocker", "fixed blocker"])
def test_a_damaged_report_is_recovered_by_correcting_its_heading(
    branch: Branch, tmp_path: Path, status: str, route: tuple,
) -> None:
    """CodeRabbit on PR #1430. `/testing-review` has the agent record the
    earlier round before a reviewer overwrites the report, and wfctl refuses to
    record a damaged one. The refusal keeps the report and writes no round, so
    the findings survive until the heading is corrected. Only then does the
    step read what the report says, and an open BLOCKER still holds it."""
    branch.skip_plan_review()
    branch.test_plan("current")
    branch.findings(("TR-001", "BLOCKER", status))
    readable = branch.report.read_text()
    damaged = readable.replace(f"TR-001 · BLOCKER · {status}", f"TR-001 BLOCKER {status}")
    assert damaged != readable
    branch.report.write_text(damaged)
    rounds = branch.spec / "findings" / "testing-review"

    refused = _record(branch, tmp_path)

    assert refused.exit_code == 1
    assert "TR-001" in refused.output and "Correct the report's format" in refused.output
    assert branch.report.read_text() == damaged
    assert not list(rounds.glob("*.json"))
    assert branch.route() == _held(UNREADABLE)

    branch.report.write_text(readable)
    recorded = _record(branch, tmp_path)

    assert recorded.exit_code == 0, recorded.output
    entries = json.loads((rounds / "001.json").read_text())["entries"]
    assert [(e["finding"], e["severity"], e["status"]) for e in entries] == [
        ("TR-001", "blocker", status)]
    assert branch.route() == route


def test_a_bad_byte_in_a_findings_prose_changes_nothing(branch: Branch) -> None:
    """C23 [O29], PR-040. `load_report` replaces a byte it can't decode, so the
    round records already read a report like this one. A second rule here would
    hold a branch whose findings are all readable."""
    branch.skip_plan_review()
    branch.test_plan("current")
    head = b"# Testing review\n\n## Findings\n\n### TR-001 "
    branch.report.write_bytes(head + "· MAJOR · open\n\nCaf".encode() + b"\xe9 is misspelled.\n")
    assert branch.route() == FREE

    branch.report.write_bytes(head + "· BLOCKER · open\n\nCaf".encode() + b"\xe9 is missing.\n")
    assert branch.route() == _asked("TR-001")


# --- C3, C7: routing that stays as it was --------------------------------------


@pytest.mark.parametrize("state", STATES)
def test_with_no_exception_the_testing_review_holds_nothing(branch: Branch, state: str) -> None:
    """C3 [O10]. `/plan-review` runs the testing review on this route and holds
    the plan step itself. A second hold here would stop branches that were
    reviewed before this check shipped."""
    branch.test_plan(state)

    assert branch.route() == FREE


@pytest.mark.parametrize("state", STATES)
def test_a_signed_off_plan_review_isnt_an_exception(branch: Branch, state: str) -> None:
    """C3 [O10]. A sign-off accepts an edit to a plan that was reviewed, and the
    testing review ran in that same round. Reading it as an exception would hold
    every branch whose plan had a typo fixed (family P6)."""
    plan = branch.spec / "plan.md"
    (branch.spec / COPY_NAME).write_bytes(plan.read_bytes())
    plan.write_text(CLEAN_PLAN + "\nA later edit.\n")
    signed = runner.invoke(app, ["step", "sign-off", "plan.plan-review", "--reason", "typo"])
    assert signed.exit_code == 0, signed.output
    branch.test_plan(state)

    assert branch.route() == FREE


def test_a_testing_review_on_its_own_doesnt_stand_in_for_the_plan_review(branch: Branch) -> None:
    """C3 [O19]. `/testing-review` can be run with no exception recorded. It
    reviews the test plan and leaves `plan.md` unread, so the plan review is still
    owed."""
    (branch.spec / REPORT_NAME).unlink()
    branch.test_plan("current")

    payload = branch.status()

    assert (payload["current"], payload["next_command"]) == ("plan", "/plan-review")


def test_a_change_with_no_spec_routes_as_before(storyctl_dir: types.SimpleNamespace) -> None:
    """C7 [O11]. The no-spec route has no task list and runs its testing review
    from the design passes, so this hold has nothing to say about it."""
    _design_exceptions.write(storyctl_dir.spec_dir, "spec", "a typo fix")

    def route() -> tuple[Any, ...]:
        payload = json.loads(runner.invoke(app, ["status", "--json"]).output)
        return payload["current"], payload["next_command"], payload["auto"], payload["attention"]

    before = route()
    assert before[0] == "implement"
    _design_exceptions.write(storyctl_dir.spec_dir, "plan.plan-review", "a small change")

    assert route() == before


def test_finished_tasks_route_as_before(branch: Branch) -> None:
    """C7 [O11]. #1367 asks for a stop before implementation starts. Holding a
    finished branch would reopen work that shipped before this check."""
    branch.tasks(DONE_TASKS)
    before = branch.route()
    assert before[4] == "done"
    branch.skip_plan_review()

    assert branch.route() == before


def test_a_completion_record_with_no_copy_keeps_its_own_reason(branch: Branch) -> None:
    """C7 [O22]. That reason means the work may already be done and only a person
    checking the tree can tell. Sending the agent to review a test plan instead
    would hide it."""
    record = branch.spec / "checklists" / "implement-complete.md"
    record.write_text("Implementation complete: 2026-09-01\n")
    before = branch.route()
    assert "holds no copy of tasks.md" in before[5]
    branch.skip_plan_review()

    assert branch.route() == before


@pytest.mark.parametrize("state", ["missing", "pending"])
def test_a_host_block_comes_before_the_hold(branch: Branch, state: str) -> None:
    """C7 [O11]. A refused action needs a person whatever the test plan says, so
    its reason and its route stay in front."""
    branch.test_plan(state)
    record_blocked(branch.state, BRANCH, "push", "host refused", "implement")
    before = branch.route()
    assert before[3]["kind"] == "blocked"
    branch.skip_plan_review()

    assert branch.route() == before


# --- C5: every view names one command ------------------------------------------


@pytest.mark.parametrize(("state", "blocker"), [
    ("missing", False), ("pending", False), ("outdated", False), ("current", True),
])
def test_every_view_names_the_command_that_clears_the_hold(
    branch: Branch, state: str, blocker: bool,
) -> None:
    """C5 [O7]. `next-step.md` is the file an agent acts on, and `next` and
    `resume` both write it. If either one missed the hold, the agent would start
    the code `status` says to wait for."""
    assert runner.invoke(app, ["start"]).exit_code == 0
    branch.skip_plan_review()
    branch.test_plan(state)
    if blocker:
        branch.findings(("TR-001", "BLOCKER", "open"))
    payload = branch.status()
    command, auto = payload["next_command"], "false" if blocker else "true"
    assert command == ("/test-planning" if state == "missing" else "/testing-review")

    for verb in ("next", "resume"):
        result = runner.invoke(app, [verb])
        assert result.exit_code == 0, result.output
        written = (branch.state / "next-step.md").read_text()
        assert written.startswith(f"Next step: {command}\nauto: {auto}\nwhy: "), verb
        assert branch.implement()["reason"] in written, verb


# --- C6, C18: the auto-continue hook -------------------------------------------


def _stop(branch: Branch, session: str = SESSION) -> dict[str, Any] | None:
    """What the Stop hook prints when the agent ends its turn here."""
    stdin = json.dumps({
        "session_id": session, "cwd": str(branch.root), "transcript_path": "/dev/null",
        "background_tasks": [],
    }).encode()
    out = _auto_continue.run_hook(stdin, {}, read_status=lambda _root: branch.status())
    return None if out is None else json.loads(out)


@pytest.mark.parametrize(("state", "command"), [
    ("missing", "/test-planning"), ("pending", "/testing-review"), ("outdated", "/testing-review"),
])
def test_the_auto_continue_hook_sends_the_agent_to_the_review(
    branch: Branch, state: str, command: str,
) -> None:
    """C6 [O8]. This hook is what moves an unattended run between turns, so it is
    where the skipped review did its damage."""
    branch.skip_plan_review()
    branch.auto_approve(True)
    append_event(branch.state, "prompt", session=SESSION, kind="pipeline")
    branch.test_plan(state)

    out = _stop(branch)

    assert out is not None and out["decision"] == "block"
    assert command in out["reason"]


def test_the_auto_continue_hook_lets_an_open_blocker_wait(branch: Branch) -> None:
    """C6 [O27]. Sending the agent back to a question only a person can answer
    would spend its three sends and end with "didn't move"."""
    branch.skip_plan_review()
    branch.auto_approve(True)
    append_event(branch.state, "prompt", session=SESSION, kind="pipeline")
    branch.test_plan("current")
    branch.findings(("TR-001", "BLOCKER", "open"))

    out = _stop(branch)

    assert out is not None and "decision" not in out
    assert out["systemMessage"].startswith("Stopped: approval at implement: ")
    assert "TR-001" in out["systemMessage"]


def test_a_restart_after_an_insufficient_answer_starts_nothing(branch: Branch) -> None:
    """C22 [O28], C6 [O27]. The reviewer read the answer, quoted it, and left the
    BLOCKER open. A new session with nothing new to go on gets the same hold, so
    wfctl never gives it the implement command, and the Stop hook lets it wait
    instead of sending it back to run the review again. The quoted line names a
    finding inside the report, which must not make the report unreadable."""
    branch.skip_plan_review()
    branch.auto_approve(True)
    branch.test_plan("current")
    branch.answer("TR-001")
    answer = branch.plan.read_text().splitlines()[-1]
    assert answer.startswith("- TR-001 answered: ")
    branch.findings(("TR-001", "BLOCKER", "open"))
    branch.report.write_text(
        branch.report.read_text()
        + f'- Answers read: "{answer}". Still unresolved: which outcome the test shows.\n'
    )
    plan, report = branch.plan.read_bytes(), branch.report.read_bytes()

    for session in (SESSION, "sess-after-restart"):
        append_event(branch.state, "prompt", session=session, kind="pipeline")
        assert branch.route() == _asked("TR-001")
        out = _stop(branch, session)
        assert out is not None and "decision" not in out
        assert "TR-001" in out["systemMessage"]
    assert (branch.plan.read_bytes(), branch.report.read_bytes()) == (plan, report)


@pytest.mark.parametrize(("prompt", "goes_on"), [
    ("/testing-review", True), ("/test-planning", True), ("/end-session", False),
])
def test_a_turn_started_with_a_hold_command_goes_on_to_the_next_one(
    branch: Branch, prompt: str, goes_on: bool,
) -> None:
    """C18 [O23]. The hook lets a stop through when no pipeline command started
    the turn. Neither hold command belongs to a step, so a run started with one
    would have ended in silence after its review. `/end-session` closes a session
    and still doesn't count."""
    branch.skip_plan_review()
    branch.auto_approve(True)
    branch.test_plan("current")
    typed = json.dumps({"session_id": SESSION, "prompt": prompt})
    assert runner.invoke(app, ["hook", "user-prompt"], input=typed).exit_code == 0

    out = _stop(branch)

    if goes_on:
        assert out is not None and out.get("decision") == "block"
        assert "/speckit.implement" in out["reason"]
    else:
        assert out is None or "decision" not in out


# --- C11: no waiver of its own -------------------------------------------------


@pytest.mark.parametrize("verb", ["none", "sign-off"])
def test_the_testing_review_has_no_waiver(branch: Branch, verb: str) -> None:
    """C11 [O16]. The maintainer ruled out a waiver for this review. Either
    command accepting its name would be one."""
    before = sorted(branch.spec.rglob("*"))

    result = runner.invoke(app, ["step", verb, "plan.testing-review", "--reason", "small change"])

    assert result.exit_code == 1
    assert sorted(branch.spec.rglob("*")) == before


# --- C16: the stall count sees the hold move -----------------------------------


def test_the_stall_digest_moves_when_the_held_plan_does(branch: Branch) -> None:
    """C16 [O21]. The digest covers the spec, plan, and tasks, and none of them
    changes while the agent writes and reviews a test plan. Without the hold in
    it, wfctl would call that work stalled and stop the run."""
    branch.skip_plan_review()
    seen = [branch.digest()]
    assert branch.digest() == seen[0]

    branch.test_plan("pending")
    seen.append(branch.digest())
    branch.test_plan("pending", "it stops twice")
    seen.append(branch.digest())
    branch.test_plan("current", "it stops twice")
    branch.findings(("TR-001", "BLOCKER", "open"), ("TR-002", "BLOCKER", "open"))
    seen.append(branch.digest())
    branch.findings(("TR-001", "BLOCKER", "fixed"), ("TR-002", "BLOCKER", "open"))
    seen.append(branch.digest())
    branch.findings(("TR-001", "BLOCKER", "fixed"), ("TR-002", "BLOCKER", "fixed"))
    seen.append(branch.digest())

    assert len(set(seen)) == len(seen), seen
    assert branch.digest() == seen[-1]

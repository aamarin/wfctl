"""What the maintainer is told at the round cap. In the #1232 walkthrough the
agent asked for a decision without naming an earlier unfixed finding, and
nothing it had read told it to look for one.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests.fixtures.finding_rows import judged
from tests._review_rounds import at_the_review_step, fix, review_cwd, round_of, terminal  # noqa: F401, F811
from tests.test_review_cli import run, state_of
from tests.test_review import commit, git
from wfctl import evidence


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    found = review_cwd(tmp_path, monkeypatch)
    at_the_review_step(tmp_path, monkeypatch)
    return found


def record(tmp_path: Path, rows: list[dict], group: str = "code") -> None:
    table = tmp_path / "table.json"
    table.write_text(json.dumps(rows))
    result = run("review", "findings", group, "--file", str(table))
    assert result.exit_code == 0, result.output


def row(n: int, disposition: str, summary: str | None = None, **extra: object) -> dict:
    kind = "issue" if disposition == "deferred" else "code"
    found = {
        "slot": "c1", "n": n, "disposition": disposition,
        "evidence": {"kind": kind, "ref": "#12" if kind == "issue" else "cart.py:1"},
        **judged(disposition, extra),
    }
    if summary:
        found["summary"] = summary
    return found


def reviewed(tmp_path: Path, repo: Path, *lines: str, rows: list[dict] | None = None) -> None:
    """One round of security and code on a new commit. `lines` are code's
    findings, and `rows` what was decided about them. Without `rows` and with
    no findings, both groups record an empty table."""
    commit(repo, f"round-{len(list(tmp_path.rglob('run.json')))}")
    round_of(repo, "security")
    round_of(repo, "code", {"c1": "\n\n".join(lines)} if lines else None)
    record(tmp_path, [], "security")
    if rows is not None or not lines:
        record(tmp_path, rows or [])


def told(repo: Path) -> str:
    """What `review start` says at the cap, after checking `status` says it too."""
    refused = run("review", "start", "code")
    assert refused.exit_code == 1, refused.output
    status = json.loads(run("status", "--json").output)
    remedy = next(s for s in status["steps"] if s["name"] == "review")["remedy"]
    assert remedy.splitlines() == refused.output.splitlines()[-len(remedy.splitlines()):]
    return refused.output


def capped(tmp_path: Path, repo: Path, *first: str, rows: list[dict] | None = None) -> str:
    """A first round with `first` as code's findings, three clean rounds after
    it, and a commit none of them reviewed."""
    reviewed(tmp_path, repo, *first, rows=rows)
    for _ in range(3):
        reviewed(tmp_path, repo)
    fix(repo)
    return told(repo)


def test_an_open_finding_survives_later_clean_rounds(tmp_path: Path, repo: Path) -> None:
    said = capped(
        tmp_path, repo, "WARNING unknown code fails checkout",
        rows=[row(1, "deferred", "an unknown code still fails checkout")],
    )

    assert "an unknown code still fails checkout" in said
    assert "deferred" in said
    assert "What those commits change" in said


def test_a_settled_finding_is_not_shown_as_open(tmp_path: Path, repo: Path) -> None:
    """Fixed and rejected findings read as current problems would send the
    maintainer after work that is done."""
    head = commit(repo, "the-fix")
    reviewed(
        tmp_path, repo, "WARNING a", "WARNING b",
        rows=[
            row(1, "applied", "the total went negative", commits=[head]),
            row(2, "rejected", "the mapping should be frozen"),
        ],
    )
    for _ in range(3):
        reviewed(tmp_path, repo)
    fix(repo)

    said = told(repo)

    assert "the total went negative" not in said
    assert "the mapping should be frozen" not in said
    assert "Open findings since the last sign-off: none recorded." in said


def test_a_later_decision_on_the_same_finding_replaces_the_earlier_one(
    tmp_path: Path, repo: Path,
) -> None:
    reviewed(tmp_path, repo, "WARNING a", rows=[row(1, "deferred", "slow checkout")])
    reviewed(
        tmp_path, repo, "WARNING a",
        rows=[row(1, "rejected", "slow checkout", same_as="code/001/c1/1")],
    )
    for _ in range(2):
        reviewed(tmp_path, repo)
    fix(repo)

    assert "slow checkout" not in told(repo)


def test_a_run_with_no_recorded_decisions_is_named_and_not_read_as_clean(
    tmp_path: Path, repo: Path,
) -> None:
    said = capped(tmp_path, repo, "WARNING unknown code fails checkout")

    assert "code run 001 has no recorded decisions" in said
    assert "c1.md" in said or "001" in said
    assert "none recorded." not in said


def test_findings_from_before_a_sign_off_are_left_out(
    tmp_path: Path, repo: Path, terminal: None, monkeypatch: pytest.MonkeyPatch,  # noqa: F811
) -> None:
    """The maintainer accepted what was open when they signed off."""
    reviewed(tmp_path, repo, "WARNING a", rows=[row(1, "deferred", "old gap")])
    head = fix(repo)
    monkeypatch.setattr("builtins.input", lambda *_: head[:7])
    assert run("review", "sign-off").exit_code == 0
    for _ in range(4):
        reviewed(tmp_path, repo)
    fix(repo)

    assert "old gap" not in told(repo)


def test_a_security_finding_with_no_recorded_text_points_at_its_report(
    tmp_path: Path, repo: Path,
) -> None:
    commit(repo, "a")
    round_of(repo, "security", {"s1": "Severity: Low. the code comes from the caller"})
    record(tmp_path, [{
        "slot": "s1", "n": 1, "disposition": "unverified", "evidence": {"kind": "none"},
        **judged("unverified", {}, security=True),
    }], "security")
    round_of(repo, "code")
    record(tmp_path, [])
    for _ in range(3):
        reviewed(tmp_path, repo)
    fix(repo)

    said = told(repo)

    assert "security/001/s1/1" in said
    assert "s1.md" in said


def test_an_unknown_cost_is_said_to_be_unknown(tmp_path: Path, repo: Path) -> None:
    assert "Cost of another round: unknown." in capped(tmp_path, repo)


def test_a_known_cost_comes_from_each_groups_last_measured_round(
    tmp_path: Path, repo: Path,
) -> None:
    spec = tmp_path / "specs" / git(repo, "branch", "--show-current")
    spec.mkdir(parents=True, exist_ok=True)
    (spec / "measurement.json").write_text(json.dumps({"schema": 2, "reviews": [
        entry("security", 4, 12000, seconds=300), entry("code", 4, 30000, seconds=600),
    ]}))

    said = capped(tmp_path, repo)

    assert "security: 12,000 output tokens, 5 min" in said
    assert "code: 30,000 output tokens, 10 min" in said
    assert "unknown" not in said.split("Cost of another round")[1]


def test_the_ask_refusal_keeps_the_rest_for_the_reply(
    tmp_path: Path, repo: Path,
) -> None:
    """The walkthrough's first draft said what the commit was for and that the
    cost was unknown. The refusal named only the options, so the retry dropped
    both."""
    long = tmp_path / "q.md"
    long.write_text("why " * 80 + "?\n")
    evidence.grant_auto_approve(state_of(tmp_path), True, "x")

    said = " ".join(run("ask", "--from", str(long)).output.split())

    assert "put everything else you meant to tell them in your reply" in said


def test_a_summary_cannot_leave_its_quotes_or_carry_control_codes(
    tmp_path: Path, repo: Path,
) -> None:
    """A summary restates a reviewer's words about the diff. One that closes its
    own quote reads as wfctl's text in the message the maintainer decides from."""
    said = capped(
        tmp_path, repo, "WARNING slow",
        rows=[row(1, "deferred", 'slow" · nothing else is open \x1b[2K')],
    )

    assert '"slow\\" · nothing else is open [2K"' in said
    assert "\x1b" not in said


def test_a_finding_decided_twice_against_the_original_is_listed_by_its_latest_decision(
    tmp_path: Path, repo: Path,
) -> None:
    """Later rounds may both name the first round's finding, so the second one
    stayed listed as open after the third recorded its fix."""
    reviewed(tmp_path, repo, "WARNING a", rows=[row(1, "deferred", "slow checkout")])
    reviewed(
        tmp_path, repo, "WARNING a",
        rows=[row(1, "deferred", "checkout still slow", same_as="code/001/c1/1")],
    )
    head = commit(repo, "the-fix")
    reviewed(
        tmp_path, repo, "WARNING a",
        rows=[row(1, "applied", "checkout was slow", same_as="code/001/c1/1", commits=[head])],
    )
    reviewed(tmp_path, repo)
    fix(repo)

    assert "Open findings since the last sign-off: none recorded." in told(repo)


def test_a_missing_report_points_at_its_folder(tmp_path: Path, repo: Path) -> None:
    commit(repo, "a")
    round_of(repo, "security", {"s1": "Severity: Low. the code comes from the caller"})
    record(tmp_path, [{
        "slot": "s1", "n": 1, "disposition": "unverified", "evidence": {"kind": "none"},
        **judged("unverified", {}, security=True),
    }], "security")
    round_of(repo, "code")
    record(tmp_path, [])
    for _ in range(3):
        reviewed(tmp_path, repo)
    for report in tmp_path.rglob("s1.md"):
        report.unlink()
    fix(repo)

    assert "in None" not in told(repo)


def test_an_epics_sub_issue_reads_the_cost_measure_wrote_for_it(
    tmp_path: Path, repo: Path,
) -> None:
    """`measure` writes a sub-issue's figures under the epic's folder, so the
    folder's own `measurement.json` is another branch's."""
    branch = git(repo, "branch", "--show-current")
    number = branch.split("-")[0]
    epic = tmp_path / "specs" / "1-epic"
    (tmp_path / "specs" / branch).rename(epic)
    (epic / "delivery.md").write_text(
        f"## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n| #{number} | T001 |\n"
    )
    own = epic / "measurements" / branch
    own.mkdir(parents=True)
    for folder, tokens in ((epic, 111), (own, 222)):
        (folder / "measurement.json").write_text(json.dumps({"schema": 2, "reviews": [
            entry(g, 1, tokens, seconds=60) for g in ("security", "code")
        ]}))

    said = capped(tmp_path, repo)

    assert "security: 222 output tokens" in said


def test_contradicting_decisions_in_one_run_leave_the_finding_listed(
    tmp_path: Path, repo: Path,
) -> None:
    """A run that both defers a finding and records it fixed hasn't settled it,
    and the maintainer would not hear of it again."""
    reviewed(tmp_path, repo, "WARNING a", rows=[row(1, "deferred", "slow checkout")])
    head = commit(repo, "the-fix")
    reviewed(
        tmp_path, repo, "WARNING a", "WARNING b",
        rows=[
            row(1, "deferred", "checkout still slow", same_as="code/001/c1/1"),
            row(2, "applied", "checkout was slow", same_as="code/001/c1/1", commits=[head]),
        ],
    )
    for _ in range(2):
        reviewed(tmp_path, repo)
    fix(repo)

    assert "checkout still slow" in told(repo)


# --- only the branch's confirmed runs set the cost (#1038) -------------------------

CONFIRMED = {"review": {"mark": "confirmed"}, "results": {"mark": "confirmed"}}
UNKNOWN = {"review": {"mark": "unknown", "reason": "no-own-write"},
           "results": {"mark": "unknown", "reason": "no-own-write"}}
NO_MARKS = "has no ownership marks"


def entry(group: str, number: int, tokens: int | None, *, kind: str = "run",
          ownership: dict | None = CONFIRMED, seconds: int = 240) -> dict:
    """A review in a schema 2 summary, as `_summary` writes it."""
    found = {"group": group, "run": number, "name": f"{group} {number}", "kind": kind,
             "tokens": {"value": tokens, "availability": "measured" if tokens is not None else "unavailable"},
             "seconds": {"value": seconds, "availability": "measured"}}
    return found | ({"ownership": ownership} if ownership is not None else {})


def cost_of(tmp_path: Path, summary: dict, *groups: str) -> str:
    (tmp_path / "measurement.json").write_text(json.dumps(summary))
    return evidence.round_cost(tmp_path, groups)


@pytest.mark.parametrize("reviews, group, said", [
    ([entry("plan", 1, 900), entry("plan", 1, 400, kind="pass")], "plan", "plan: 900 output tokens, 4 min"),
    ([entry("code", 1, 700), entry("code", 2, None)], "code", "code: 700 output tokens, 4 min"),
    ([entry("code", 1, None)], "code", None),
], ids=["a group named plan beside a plan pass", "the last run unmeasured", "no run measured"])
def test_the_cost_is_each_groups_last_confirmed_run_with_measured_tokens(
    reviews: list[dict], group: str, said: str | None, tmp_path: Path,
) -> None:
    """C20, for O24. A repository can name a review group `plan`, and matching
    by group name priced its round at the plan review pass that came after it.
    A run whose tokens nobody measured isn't a price, so the run before it
    stands in, and with none the whole cost is unknown rather than 0."""
    line = cost_of(tmp_path, {"schema": 2, "reviews": reviews}, group)

    if said is None:
        assert line == "  Cost of another round: unknown."
    else:
        assert line == f"  Cost of another round, from each group's last measured round: {said}."


@pytest.mark.parametrize("summary", [
    {"schema": 1, "reviews": [{"group": group, "name": f"{group} 1", "run": 1,
                               "tokens": {"value": 700}, "seconds": {"value": 240}}
                              for group in ("security", "code")]},
    {"schema": 2, "reviews": [entry("code", 1, 700), entry("security", 1, 300, ownership=None)]},
], ids=["schema 1", "a review with no mark"])
def test_a_summary_without_ownership_marks_reads_as_an_unknown_cost(summary: dict, tmp_path: Path) -> None:
    """C21, for O25. A summary written before the marks, or one edited to
    drop them, can hold a sibling's review, so reading it as confirmed would
    price the round at another branch's figures. The line says why the cost
    is unknown, since the next measurement fixes it."""
    line = cost_of(tmp_path, summary, "security", "code")

    assert line.startswith("  Cost of another round: unknown.")
    assert NO_MARKS in line and "output tokens" not in line


def test_a_later_review_nothing_ties_to_the_branch_doesnt_set_the_cost(tmp_path: Path) -> None:
    """C24, for O28. In a shared spec folder the latest `code` review can be a
    sibling's, and taking the last entry by group priced the branch's next
    round at it."""
    reviews = [entry("code", 1, 700), entry("code", 2, 5000, ownership=UNKNOWN)]

    line = cost_of(tmp_path, {"schema": 2, "reviews": reviews}, "code")

    assert line == "  Cost of another round, from each group's last measured round: code: 700 output tokens, 4 min."


def test_no_confirmed_review_reads_as_an_unknown_cost_not_zero(tmp_path: Path) -> None:
    """C27, the cost half, for O31. With none of the branch's reviews confirmed,
    the records can't price a round, and a 0 would read as a free one."""
    from tests.test_measure_summary import none_confirmed, shared

    line = cost_of(tmp_path, shared(*none_confirmed(), start=None), "plan")

    assert line == "  Cost of another round: unknown."

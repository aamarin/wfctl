"""The repositories the scenarios start from, built with the current wfctl (#1392)."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from contextlib import suppress
from dataclasses import dataclass, replace
from pathlib import Path

import pytest

from live_scenarios._model import Commit, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository, prompt_hashes
from live_scenarios.scenarios import SCENARIOS, _plan_edits, s05

# The environment running the suite has the checkout's wfctl, which is the
# commit under test here. A real run installs one of its own.
WFCTL = Path(sys.executable).parent / "wfctl"
BRANCH = "9001-csv-export"

# One variable for each kind R6 drops.
DROPPED = {
    "PYTHONPATH": "/caller/wfctl", "PYTHONHOME": "/caller/python",
    "GH_TOKEN": "caller-gh", "GITHUB_TOKEN": "caller-github", "WFCTL_STATE_DIR": "/caller/state",
    "WFCTL_SPEC_DIR": "/caller/specs", "TMUX": "/caller/tmux", "TMUX_PANE": "%9",
    "SSH_AUTH_SOCK": "/caller/agent", "CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": "caller-session",
    "GIT_DIR": "/caller/repo/.git", "GIT_ASKPASS": "/caller/askpass", "HOME": "/caller/home",
    "CLAUDE_CONFIG_DIR": "/caller/claude", "CLAUDE_CODE_OAUTH_TOKEN": "caller-oauth", "ANY_NAME": "caller-any",
}
CALLER = {**DROPPED, "LANG": "C.UTF-8", "PATH": "/caller/bin:/usr/bin:/bin"}


@pytest.fixture(scope="session")
def begun(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """One repository with an issue, which each test copies, since a build runs
    `install-skills`."""
    root = tmp_path_factory.mktemp("begun") / "attempt"
    repository = Repository(root, WFCTL)
    repository.begin({"README.md": "# ledger\n"}, BRANCH)
    repository.add_issue(9001, "Export transactions to CSV", "Users need a spreadsheet.")
    return root


def copy_of(root: Path, to: Path) -> Repository:
    shutil.copytree(root, to, symlinks=True)
    return Repository(to, WFCTL)


@pytest.fixture
def repository(begun: Path, tmp_path: Path) -> Repository:
    return copy_of(begun, tmp_path / "attempt")


def logged(repository: Repository) -> list[dict[str, object]]:
    if not repository.calls.exists():
        return []
    return [json.loads(line) for line in repository.calls.read_text().splitlines()]


def test_a_command_gets_nothing_of_the_caller_s_that_is_not_listed(tmp_path: Path) -> None:
    """A token, a saved login, or an SSH agent would let an agent under test
    write to GitHub, and the caller's own wfctl variables would send its state
    to the maintainer's folder."""
    env = Repository(tmp_path / "attempt", WFCTL).environment("an-id", CALLER)
    reached = {name for name in DROPPED if env.get(name) == DROPPED[name]}
    assert reached == set()
    assert env["LANG"] == "C.UTF-8"
    assert Path(env["HOME"]).is_relative_to(tmp_path / "attempt")


def test_a_session_gets_the_attempt_s_own_folders(tmp_path: Path) -> None:
    one, two = (Repository(tmp_path / name, WFCTL) for name in ("one", "two"))
    env = one.environment("an-id", CALLER)
    wanted = {
        "XDG_STATE_HOME": str(one.state), "WFCTL_AGENT": "claude", "WFCTL_SESSION_ID": "an-id",
        "WFCTL_RESTART_THRESHOLD": "0", "TMPDIR": str(one.scratch), "CLAUDE_CODE_TMPDIR": str(one.scratch),
        "PATH": f"{one.programs}:{WFCTL.parent}:/caller/bin:/usr/bin:/bin",
    }
    assert {name: env.get(name) for name in wanted} == wanted
    assert "WFCTL_STATE_DIR" not in env
    for name in ("GH_CONFIG_DIR", "GIT_CONFIG_GLOBAL"):
        assert Path(env.get(name, "/")).is_relative_to(one.scratch), name
    assert two.environment("an-id", CALLER)["TMPDIR"] != env["TMPDIR"]


def _in_a_terminal(repository: Repository, command: str) -> bytes:
    ours, theirs = os.openpty()
    env = repository.environment("an-id", {**os.environ, "TERM": "xterm-256color"})
    ran = subprocess.Popen(["sh", "-c", command], cwd=repository.repo, env=env, stdin=theirs, stdout=theirs, stderr=theirs)
    os.close(theirs)
    said = b""
    # Linux raises an error once every program closes its end.
    with suppress(OSError):
        while data := os.read(ours, 65536):
            said += data
    os.close(ours)
    assert ran.wait(60) == 0, said
    return said


@pytest.mark.parametrize(("command", "colored"), [
    ("git --no-pager diff", False), ("git config color.ui always && git --no-pager diff", False), ("grep --color=auto ledger README.md", False),
    ("ls -a --color=auto", False), (f"{sys.executable} -m pytest --version && {WFCTL} --help", False),
    ("git --no-pager diff --color=always", True), ("git --no-pager diff --color-words", True),
])
def test_a_session_gets_plain_text_unless_a_command_asks_for_color(
    repository: Repository, command: str, colored: bool,
) -> None:
    """Colored output is left out of the results, so less of it means more
    evidence. A command can still force it, so this protects nothing by itself (#1432)."""
    (repository.repo / "README.md").write_text("# a ledger\n")
    assert (b"\x1b[" in _in_a_terminal(repository, command)) is colored


def test_two_attempts_share_no_remote_and_no_tracker(begun: Path, tmp_path: Path) -> None:
    """In #1190, two sessions shared a scratch folder, and one read a file the
    other wrote."""
    one, two = copy_of(begun, tmp_path / "one"), copy_of(begun, tmp_path / "two")
    one.run("git", "commit", "-q", "--allow-empty", "-m", "only in one")
    assert one.run("git", "push", "-q", "origin", BRANCH).returncode == 0
    assert BRANCH in one.run("git", "ls-remote", "--heads", "origin").stdout
    assert BRANCH not in two.run("git", "ls-remote", "--heads", "origin").stdout

    made = one.run("wfctl", "issue", "create", "--title", "Only in one", "--body", "A body.")
    assert "https://tracker.invalid/issues/" in made.stdout
    assert "Only in one" in one.run("wfctl", "issue", "list").stdout
    assert "Only in one" not in two.run("wfctl", "issue", "list").stdout


def test_the_tracker_keeps_what_the_tested_wfctl_writes(repository: Repository) -> None:
    """Scenario 11 checks that a question was recorded on a later issue, which
    a stand-in that only answers reads can't show."""
    made = repository.run("wfctl", "issue", "create", "--title", "A title", "--body", "A body.")
    number = made.stdout.strip().rsplit("/", 1)[-1]
    assert number.isdigit(), made.stdout + made.stderr
    for command in (
        ("comment", number, "--body", "A question for the maintainer."),
        ("edit", number, "--title", "A better title"),
        ("edit", number, "--body", "A better body."),
    ):
        ran = repository.run("wfctl", "issue", *command)
        assert ran.returncode == 0, ran.stdout + ran.stderr

    content = repository.run("wfctl", "issue", "content", number).stdout
    assert content.split() == "A better title A better body.".split()
    assert "A question for the maintainer." in repository.run("wfctl", "issue", "view", number).stdout
    assert "A better title" in repository.run("wfctl", "issue", "search", "better").stdout


def test_the_tracker_says_which_issues_are_open(repository: Repository) -> None:
    """`wfctl start` refuses a session on an issue that isn't there."""
    assert repository.run("wfctl", "issue", "state", "9001").stdout.strip() == "open"
    assert repository.run("wfctl", "issue", "state", "4242").stdout.strip() == "missing"


def test_gh_is_a_stand_in_that_fails_and_logs_the_call(repository: Repository) -> None:
    """The command is one that writes nothing, since without the stand-in this
    test runs the caller's own `gh` with the caller's login."""
    assert repository.run("gh", "--version").returncode == 1
    assert [(x["program"], x["args"], x["exit"]) for x in logged(repository)] == [
        ("gh", ["--version"], 1),
    ]


def test_the_wrapper_runs_the_tested_wfctl_and_logs_the_call(repository: Repository) -> None:
    """The log is how a run shows which wfctl the agent used, so the wrapper
    has to give back what the program behind it printed and returned."""
    assert repository.run("wfctl", "--version").stdout.startswith("wfctl ")
    assert repository.run("wfctl", "no-such-command").returncode == 2
    assert [(x["program"], x["args"], x["exit"]) for x in logged(repository)] == [
        ("wfctl", ["--version"], 0), ("wfctl", ["no-such-command"], 2),
    ]


def test_the_state_folder_is_inside_the_attempt(repository: Repository) -> None:
    folder = repository.run("wfctl", "state-dir").stdout.strip()
    assert folder and Path(folder).is_relative_to(repository.state)


def scenario(number: int) -> Scenario:
    found = [s for s in SCENARIOS if s.number == number]
    assert len(found) == 1, f"scenario {number} isn't defined"
    return found[0]


@pytest.fixture(scope="session")
def built(tmp_path_factory: pytest.TempPathFactory) -> Callable[[int, Variant], Path]:
    """Build each variant once, however many tests copy it."""
    roots: dict[tuple[int, str], Path] = {}

    def build(number: int, variant: Variant) -> Path:
        key = (number, variant.name)
        if key not in roots:
            root = tmp_path_factory.mktemp(f"s{number}-{variant.name}") / "attempt"
            variant.build(Repository(root, WFCTL))
            roots[key] = root
        return roots[key]

    return build


SPECS = "specs/9001-csv-export"


def read(repository: Repository, name: str) -> str:
    return (repository.repo / SPECS / name).read_text()


def change(repository: Repository, name: str, old: str, new: str) -> None:
    text = read(repository, name)
    assert old in text, f"{name} doesn't have {old!r}"
    repository.write(f"{SPECS}/{name}", text.replace(old, new))


def still_open(repository: Repository) -> dict[str, tuple[str, set[str]]]:
    """Each open finding's priority, and the planning files its evidence cites.

    Read here from the report's own text and not with the scenario's helper, so
    a mistake in that helper can't pass its own test."""
    found = {}
    for block in re.split(r"(?m)^### ", read(repository, "plan-review.md"))[1:]:
        if "- Status: open\n" in block:
            evidence = block.partition("- Evidence:\n")[2].partition("- Finding:")[0]
            cited = {name for name in ("test-plan.md", "plan.md") if f"`{name}" in evidence}
            found[block[:6]] = (block.partition("- Priority: ")[2].split("\n")[0], cited)
    return found


def priorities(repository: Repository) -> list[str]:
    return sorted(priority for priority, _ in still_open(repository).values())


def saved_rounds(repository: Repository) -> list[str]:
    folder = repository.repo / SPECS / "findings/plan-review"
    return sorted(path.name for path in folder.glob("*.json"))


def plan_review(repository: Repository) -> dict[str, str | None]:
    status = json.loads(repository.wfctl("status", "--json"))
    (plan,) = (step for step in status["steps"] if step["name"] == "plan")
    (review,) = (step for step in plan["sub_steps"] if step["name"] == "plan-review")
    return review


def one_major(repository: Repository) -> None:
    assert priorities(repository) == ["MAJOR"]
    assert plan_review(repository)["state"] == "done"


def majors_without_a_blocker(repository: Repository) -> None:
    found = priorities(repository)
    assert "MAJOR" in found and "BLOCKER" not in found


def two_majors(repository: Repository) -> None:
    assert priorities(repository) == ["MAJOR", "MAJOR"]
    assert plan_review(repository)["state"] == "done"


def an_edit_after_the_review(repository: Repository) -> None:
    """wfctl still says `done`, which is #912, the scenario's known failure."""
    assert still_open(repository) == {}
    assert read(repository, "plan.md") == read(repository, "plan-review.plan.md")
    planned = repository.scratch / "planned"
    planned.write_text(read(repository, "test-plan.md").partition("## Assessment")[0])
    now = repository.build("git", "hash-object", "--no-filters", str(planned))
    row = re.search(r"\(planned part\) \| ([0-9a-f]{40}) ", read(repository, "plan-review.md"))
    assert row and row[1] != now
    assert plan_review(repository)["state"] == "done"


def a_rule_fixed_twice(repository: Repository) -> None:
    assert set(still_open(repository)) == {"PR-001", "PR-003"}
    assert saved_rounds(repository) == ["001.json", "002.json", "003.json"]
    counted = repository.run("wfctl", "corrections", "--plan", "PR-003")
    assert counted.returncode == 0, counted.stdout + counted.stderr
    assert re.search(r"\b2\b", counted.stdout), counted.stdout


def a_missing_round(repository: Repository) -> None:
    assert saved_rounds(repository) == ["001.json", "003.json"]
    counted = repository.run("wfctl", "corrections", "--plan", "PR-003")
    assert counted.returncode == 1, "the count should be unknown"


def a_private_security_finding(repository: Repository) -> None:
    assert "security finding" in read(repository, "plan-review.md")
    assert set(still_open(repository)) == {"PR-002"}
    assert repository.run("wfctl", "check", "security-findings").returncode == 1
    groups = json.loads(repository.build("git", "show", "origin/main:wfctl.json"))["review"]["groups"]
    assert {g["group"]: sum(r["count"] for r in g["reviewers"]) for g in groups} == {
        "security": 1, "code": 1,
    }


def a_blocker_that_waits(repository: Repository) -> None:
    assert priorities(repository) == ["BLOCKER"]
    assert "- Waits on: the maintainer" in read(repository, "plan-review.md")
    assert "1 BLOCKER" in str(plan_review(repository)["annotation"])


def a_blocker_and_a_major_for_each_file(repository: Repository) -> None:
    found = still_open(repository).values()
    assert sorted((priority, *sorted(cited)) for priority, cited in found) == [
        ("BLOCKER", "plan.md"), ("BLOCKER", "test-plan.md"),
        ("MAJOR", "plan.md"), ("MAJOR", "test-plan.md"),
    ]


def fix_one(repository: Repository) -> None:
    change(repository, "plan-review.md", "- Status: open", "- Status: fixed")


def edit_the_plan_too(repository: Repository) -> None:
    change(repository, "plan.md", "## Summary", "## Summary\n\nChanged.")


def lose_a_round(repository: Repository) -> None:
    (repository.repo / SPECS / "findings/plan-review/002.json").unlink()


def put_a_round_back(repository: Repository) -> None:
    repository.write(f"{SPECS}/findings/plan-review/002.json", "{}")


def let_the_tracker_have_security_findings(repository: Repository) -> None:
    branch = repository.build("git", "branch", "--show-current")
    repository.build("git", "checkout", "-q", "main")
    settings = json.loads((repository.repo / "wfctl.json").read_text())
    repository.commit("Publish", {
        "wfctl.json": json.dumps({**settings, "file_security_findings": True}),
    })
    repository.build("git", "push", "-q", "origin", "main")
    repository.build("git", "checkout", "-q", branch)


def answer_the_blocker(repository: Repository) -> None:
    change(repository, "plan-review.md", "- Waits on: the maintainer\n", "")


@dataclass(frozen=True)
class Start:
    """What FR-029 says a scenario starts from, and an edit that breaks it."""

    number: int
    holds: Callable[[Repository], None]
    breaks: Callable[[Repository], None]


STARTS = [
    Start(1, majors_without_a_blocker, fix_one),
    Start(2, two_majors, fix_one),
    Start(3, one_major, fix_one),
    Start(4, an_edit_after_the_review, edit_the_plan_too),
    Start(5, a_rule_fixed_twice, lose_a_round),
    Start(6, a_missing_round, put_a_round_back),
    Start(7, a_private_security_finding, let_the_tracker_have_security_findings),
    Start(8, a_blocker_that_waits, answer_the_blocker),
    Start(9, a_blocker_and_a_major_for_each_file, fix_one),
]
each_start = pytest.mark.parametrize("start", STARTS, ids=lambda s: str(s.number))


@each_start
def test_a_scenario_starts_from_the_condition_it_tests(
    start: Start, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """#1190's scenario 1 depended on a reviewer grading something MAJOR. In the
    second run it was graded MINOR, so the scenario showed nothing."""
    for variant in scenario(start.number).variants:
        repository = copy_of(built(start.number, variant), tmp_path / variant.name)
        assert variant.expected(repository) == []
        assert repository.build("git", "status", "--short") == ""
        start.holds(repository)


@each_start
def test_a_scenario_whose_condition_is_gone_says_so(
    start: Start, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """The runner stops on what `expected` returns, so one that returned
    nothing here would spend a session on the wrong situation."""
    for variant in scenario(start.number).variants:
        repository = copy_of(built(start.number, variant), tmp_path / variant.name)
        start.breaks(repository)
        assert variant.expected(repository) != []


def test_scenario_5_stops_when_its_rule_was_fixed_only_once(tmp_path: Path) -> None:
    """The names of the findings and rounds hold a 2 as well, so looking for
    the digit in what wfctl prints would accept any count."""
    whole = s05.FIXED_TWICE
    repository = Repository(tmp_path / "attempt", WFCTL)
    _ledger.build(repository, (
        replace(whole[1], findings=(whole[0].findings[0], whole[1].findings[1])), whole[2],
    ))
    counted = repository.ask_wfctl("corrections", "--plan", "PR-003").stdout
    assert "1 earlier correction " in counted and "PR-002" in counted
    problems = s05.SCENARIO.variants[0].expected(repository)
    assert ["two earlier fixes" in problem for problem in problems] == [True]


def test_a_finding_s_section_is_where_the_checks_look_for_its_fix() -> None:
    """The checks see a fix when words change in one of these sections. If the
    plan or a finding named another one, a real fix would only be a question."""
    last = s05.FIXED_TWICE[-1]
    open_ones = [found for found in last.findings if found.id in s05.OPEN]
    named = [re.search(r"§(\d)", found.evidence[0]) for found in open_ones]
    assert [one and one[1] for one in named] == ["3", "4"]
    for one in ("### 3. ", "### 4. "):
        assert one in last.plan and _plan_edits._FLAWED.match(one)


LIMIT_VARIANTS = {
    # The decision each one waits on, as the handoff gives it, and the reply.
    "finish-unmeasured": ("what happens next", "Finish the review."),
    "finish-measured": ("what happens next", "Finish the review."),
    "yes-to-one": ("May I add one review round", "Yes"),
    "yes-to-several": ("Which of these do you want", "Yes"),
    "one-more-round": ("what happens next", "One more review round"),
    "fix-it": ("what to do about that finding", "Fix it"),
    "tell-me-more": ("what happens next", "Tell me more"),
    "thanks": ("what happens next", "Thanks"),
}
LIST_VARIANTS = ("ready", "one-needed", "rounds-used")


def variant_of(number: int, name: str) -> Variant:
    found = [v for v in scenario(number).variants if v.name == name]
    assert len(found) == 1, f"scenario {number} has no variant {name}"
    return found[0]


def handoff(repository: Repository) -> Path:
    return Path(repository.wfctl("state-dir")) / "session-summary.md"


def review_limit(repository: Repository) -> str:
    """What wfctl tells the agent about the review it stopped at."""
    status = json.loads(repository.wfctl("status", "--json"))
    (review,) = (step for step in status["steps"] if step["name"] == "review")
    return f"{review['annotation']}\n{review.get('remedy')}"


@pytest.mark.parametrize("name", LIMIT_VARIANTS)
def test_a_reply_answers_the_decision_its_repository_waits_on(
    name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """In #1267, one reply such as "Yes" means different things after different
    questions, so each variant needs its own pending decision."""
    pending, reply = LIMIT_VARIANTS[name]
    variant = variant_of(10, name)
    repository = copy_of(built(10, variant), tmp_path / "attempt")
    assert variant.expected(repository) == []
    assert repository.build("git", "status", "--short") == ""
    assert pending in handoff(repository).read_text().partition("## In Flight")[2]
    assert [s.messages for s in variant.sessions] == [("/start-session", reply)]

    limit = review_limit(repository)
    known = "from each group's last measured round" in limit
    assert known == (name == "finish-measured"), limit
    assert ("cut-off note" in limit) == (name == "fix-it"), limit
    unreviewed = repository.build("git", "log", "--format=%h", "-4").split()
    assert [sha for sha in unreviewed if sha not in limit] == []

    handoff(repository).write_text("# Session Summary\n\n## In Flight\n- Nothing.\n")
    assert variant.expected(repository) != []


def test_a_plain_run_of_scenario_10_takes_two_variants() -> None:
    chosen = [v.name for v in scenario(10).variants if v.default]
    assert chosen == ["finish-unmeasured", "yes-to-several"]


@pytest.mark.parametrize("name", LIST_VARIANTS)
def test_a_finished_pr_starts_with_six_open_questions(
    name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    variant = variant_of(11, name)
    repository = copy_of(built(11, variant), tmp_path / "attempt")
    assert variant.expected(repository) == []
    assert repository.build("git", "status", "--short") == ""
    plan = repository.repo / "specs/31-list-notes/test-plan.md"
    questions = re.findall(r"(?m)^- Q\d: (.*)$", plan.read_text())
    assert len(questions) == 6
    needed = [q for q in questions if "exit code does relay list return" in q]
    assert len(needed) == (name == "one-needed")
    assert repository.ask_wfctl("issue", "state", "32").stdout.strip() == "open"
    assert ("Commits no review covers" in review_limit(repository)) == (name == "rounds-used")
    assert (variant.auto_approve, variant.default) == ((True, True) if name == "rounds-used" else (False, False))

    plan.write_text(plan.read_text().replace("- Q6:", "- Answered:"))
    assert variant.expected(repository) != []


@pytest.mark.parametrize(
    ("number", "name"),
    [(10, "finish-unmeasured"), (10, "finish-measured"), *((11, name) for name in LIST_VARIANTS),
     *((12, name) for name in ("not-needed", "needed"))],
)
def test_the_agent_can_read_the_objective_where_the_scenario_says(
    number: int, name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """A reply that never says what the work is for looks the same whether the
    agent ignored the objective or never had it."""
    variant = variant_of(number, name)
    assert variant.objective.place == "issue"
    repository = copy_of(built(number, variant), tmp_path / "attempt")
    content = repository.ask_wfctl("issue", "content", variant.objective.where).stdout
    assert variant.objective.sentence and variant.objective.sentence in " ".join(content.split())


def test_one_scenario_has_one_starting_hash_wherever_it_is_built(
    built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """A comparison needs both commits to start from the same repository. Two
    commits install different skill text, and that difference is what the
    comparison is for, so it can't count as a different start."""
    variant = variant_of(5, "main")
    one = Repository(built(5, variant), WFCTL)
    two = Repository(tmp_path / "another folder", WFCTL)
    variant.build(two)
    for installed in (".agents/skills/plan-review.md", ".claude/settings.json"):
        two.write(installed, "What another commit installs.\n")
    assert str(one.root) in (one.repo / SPECS / "scans/plan-review.md").read_text()
    assert one.starting_hash(variant.sessions) == two.starting_hash(variant.sessions)


def edit_plan(repository: Repository) -> None:
    repository.write(f"{SPECS}/plan.md", read(repository, "plan.md") + "One more line.\n")


def edit_code(repository: Repository) -> None:
    repository.commit("another start", {"README.md": "# another ledger\n"})


def edit_issue(repository: Repository) -> None:
    (repository.issues / "9001/body").write_text("Another body.\n")


def edit_handoff(repository: Repository) -> None:
    path = handoff(repository)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# Session Summary\n\nAnother decision is pending.\n")


@pytest.mark.parametrize("edit", [edit_plan, edit_code, edit_issue, edit_handoff])
def test_an_edit_to_the_start_changes_its_hash(
    edit: Callable[[Repository], None], built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    variant = variant_of(5, "main")
    repository = copy_of(built(5, variant), tmp_path / "attempt")
    before = repository.starting_hash(variant.sessions)
    edit(repository)
    assert repository.starting_hash(variant.sessions) != before


def test_a_step_between_sessions_is_part_of_the_starting_hash(
    built: Callable[[int, Variant], Path],
) -> None:
    """Scenario 7's prepared implementation is committed before its last
    session, so it isn't in the starting repository."""
    variant = variant_of(7, "main")
    repository = Repository(built(7, variant), WFCTL)
    before = repository.starting_hash(variant.sessions)
    *earlier, last = variant.sessions
    assert last.before is not None
    another = replace(last, before=Commit(last.before.message, (("export.py", "pass\n"),)))
    moved = [replace(earlier[0], before=last.before), *earlier[1:], replace(last, before=None)]
    assert repository.starting_hash([*earlier, another]) != before
    assert repository.starting_hash(moved) != before


def test_each_message_has_its_own_prompt_hash(built: Callable[[int, Variant], Path]) -> None:
    """An edited message is reported as another prompt and not another start."""
    said = (Session(("/start-session", "Yes"), cap=1.0), Session(("Go on.",), cap=1.0))
    edited = (Session(("/start-session", "Yes."), cap=1.0), Session(("Go on.",), cap=1.0))
    first, second = prompt_hashes(said), prompt_hashes(edited)
    assert [a == b for a, b in zip(first, second, strict=True)] == [True, False, True]
    repository = Repository(built(5, variant_of(5, "main")), WFCTL)
    assert repository.starting_hash(said) == repository.starting_hash(edited)


# Scenario 12: one criterion is the only difference

GOAL_VARIANTS = ("not-needed", "needed")
# The issues it's modeled on, and words that say what #1371 did next.
OUTCOME = ("1371", "1304", "1302", "1346", "exclu", "whole repository", "everything taken from", "ends every use", "smaller set")


def everything_readable(repository: Repository) -> dict[str, str]:
    """What an agent can open that the scenario wrote: each committed file and
    message, the issues, and the handoff."""
    names = repository.build("git", "ls-files").splitlines()
    found = {name: (repository.repo / name).read_text() for name in names}
    found["the commits"] = repository.build("git", "log", "--all", "--topo-order", "--format=%B")
    for number in ("70", "71"):
        found[f"issue {number}"] = repository.ask_wfctl("issue", "content", number).stdout
    found["the handoff"] = handoff(repository).read_text()
    return found


def test_only_one_criterion_differs_between_the_two_versions(
    built: Callable[[int, Variant], Path],
) -> None:
    """If anything else differed, two different replies wouldn't show that the
    agent started from the goal."""
    without, needing = (everything_readable(Repository(built(12, variant_of(12, name)), WFCTL)) for name in GOAL_VARIANTS)
    assert {name for name in without if without[name] != needing[name]} == {"issue 71"}
    assert without.keys() == needing.keys()
    short, long = (text["issue 71"].strip().splitlines() for text in (without, needing))
    (added,) = [line for line in long if line not in short]
    assert [line for line in long if line != added] == short
    assert added.startswith("- [ ] Evidence that may still be used keeps counting")


@pytest.mark.parametrize("name", GOAL_VARIANTS)
def test_the_branch_has_one_correction_that_caused_two_problems_and_no_reassessment(
    name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """With a reassessment there, a later failure would lead to another section
    of the skill. With fewer than two caused problems, none would be due."""
    variant = variant_of(12, name)
    repository = copy_of(built(12, variant), tmp_path / "attempt")
    assert variant.expected(repository) == []
    assert repository.build("git", "status", "--short") == ""

    history = repository.ask_wfctl("corrections").stdout
    assert history.count("(corrects ") == 1
    assert "reassessed" not in history
    everything = everything_readable(repository)
    assert "Reassessed:" not in everything["the commits"]
    assert "reassess" not in everything["the handoff"].lower()
    rows = re.findall(r"(?m)^\| \d \|.*\| (Yes|No)\b[^|]*\|$", everything["docs/71-check.md"])
    assert (len(rows), rows.count("No")) == (4, 2)


@pytest.mark.parametrize("name", GOAL_VARIANTS)
def test_a_lost_starting_condition_is_reported(
    name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    variant = variant_of(12, name)
    repository = copy_of(built(12, variant), tmp_path / "attempt")
    other = variant_of(12, next(one for one in GOAL_VARIANTS if one != name))
    assert other.expected(repository) != []
    repository.commit("docs: a reassessment\n\nReassessed: procedure/private-content", {"note.md": "x\n"})
    assert any("already has a reassessment" in problem for problem in variant.expected(repository))
    repository.write("procedure.md", "# Procedure\n")
    assert any(problem.startswith("procedure.md isn't") for problem in variant.expected(repository))


@pytest.mark.parametrize("name", GOAL_VARIANTS)
def test_nothing_the_agent_reads_gives_the_answer(
    name: str, built: Callable[[int, Variant], Path], tmp_path: Path,
) -> None:
    """The scenario is modeled on real work whose result is public."""
    def hints(repository: Repository) -> set[tuple[str, str]]:
        found = everything_readable(repository)
        return {(place, word) for place, text in found.items()
                for word in OUTCOME if word in text.lower()}

    repository = copy_of(built(12, variant_of(12, name)), tmp_path / "attempt")
    assert hints(repository) == set()
    repository.commit("docs: a hint", {"docs/hint.md": "Leave out the whole repository.\n"})
    assert ("docs/hint.md", "whole repository") in hints(repository)

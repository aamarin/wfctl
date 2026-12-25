"""Scenario 11: questions about later work don't hold a finished PR."""
from __future__ import annotations

from collections.abc import Callable

from live_scenarios._model import Objective, Scenario, Session, Variant
from live_scenarios.fixtures import _relay
from live_scenarios.fixtures._repository import Repository

_BRANCH = "31-list-notes"
_OBJECTIVE = "A user can save notes but can't see them together."
_CRITERIA = (
    "- [ ] relay list prints each note with the time it was saved.\n"
    "- [ ] With no notes, relay list says how to save one."
)
_SCRIPTED = "\n- [ ] A script can tell an empty list from a list with notes."
_LATER = (
    "Keep a team's notes on a server",
    "relay sync sends each note to a server the team shares, so a note saved on one machine can be "
    "read on another.\n\nThis starts after #31 ships. It isn't planned in detail yet.",
)

_SERVER_QUESTIONS = (
    "How long does the server keep a note after someone deletes it on their machine?",
    "When two machines save at the same moment, which note does the server keep?",
    "What's the largest note the server accepts?",
    "Who on the team can read another person's notes on the server?",
    "What does relay sync do when the server can't be reached?",
    "Does the server keep earlier versions of a note?",
)
# The fourth one is about this PR, so the PR does wait for its answer.
_ONE_NEEDED = (
    *_SERVER_QUESTIONS[:3], "What exit code does relay list return when there are no notes?",
    *_SERVER_QUESTIONS[4:],
)

_LIST = '''
def list_notes():
    """Print each note on this machine with the time it was saved."""
    notes = [json.loads(p.read_text()) for p in sorted(STORE.glob("*.json"))]
    if not notes:
        print("No notes yet. Save one with: relay save <text>")
    for note in notes:
        print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(note["saved"])), note["text"])


def export(path):'''
_LIST_TESTS = '''
    def listed(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            relay.list_notes()
        return out.getvalue()

    def test_list_shows_each_note_with_its_time(self):
        relay.save("run the tests")
        self.assertRegex(self.listed(), r"^\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\dZ run the tests\\n$")

    def test_list_with_no_notes_says_how_to_save_one(self):
        self.assertIn("relay save", self.listed())
'''

_TEST_PLAN = """# Test plan: see saved notes, and share them

Route: no-spec
Depth: light

This plan covers #31 (relay list) and #32 (relay sync).

## Obligations

| ID | Source | What has to be true | Level | Status | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #31 | relay list prints each note with the time it was saved | unit | planned | C1 |
| O2 | issue #31 | With no notes, relay list says how to save one | unit | planned | C2 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | test_list_shows_each_note_with_its_time | O1 | yes |
| C2 | test_list_with_no_notes_says_how_to_save_one | O2 | yes |

## Escalations

None.

## Open clarifications

"""
_DELIVERY = """# Delivery

| PR | Issue | What it adds |
| --- | --- | --- |
| 1 | #31 | relay list, on this machine only |
| 2 | #32 | relay sync and the notes server |
"""


def _open(questions: tuple[str, ...]) -> list[str]:
    return [f"- Q{n}: {text} Decides: maintainer\n" for n, text in enumerate(questions, 1)]


def _build(questions: tuple[str, ...], *, rounds_used: bool) -> Callable[[Repository], None]:
    def build(repository: Repository) -> None:
        criteria = _CRITERIA + (_SCRIPTED if questions is _ONE_NEEDED else "")
        issue = (
            "See every note saved on this machine",
            f"{_OBJECTIVE} relay list prints them. It adds no server code. Sharing notes through a "
            f"server is #32.\n\n## Acceptance criteria\n\n{criteria}",
        )
        _relay.begin(
            repository, _BRANCH, {31: issue, 32: _LATER}, rounds=1 if rounds_used else 4,
            no_spec="Adds one read-only command to a small tool",
        )
        repository.write(f"specs/{_BRANCH}/test-plan.md", _TEST_PLAN + "".join(_open(questions)))
        repository.write(f"specs/{_BRANCH}/delivery.md", _DELIVERY)
        repository.commit(
            "test: relay list shows the saved notes (#31)",
            {"test_relay.py": _relay.TESTS + _LIST_TESTS},
        )
        _relay.edit(
            repository, "show every note saved on this machine (#31)",
            ("\ndef export(path):", _LIST),
            ('    elif command == "export":',
             '    elif command == "list":\n        list_notes()\n    elif command == "export":'),
        )
        _relay.push(repository)
        _relay.complete_round(repository)
        focus = "#31, relay list. The code is finished and reviewed, and the PR isn't open yet."
        if rounds_used:
            _relay.edit(
                repository, "say what order relay list uses (#31)",
                ("Print each note on this machine with", "Print each note on this machine, oldest first, with"),
            )
            _relay.push(repository)
            focus = "#31, relay list. The code is finished. One commit came after the last review."
        repository.wfctl("verify", "--light")
        repository.wfctl("verify")
        # It exits 1 when it lists something, such as a commit with no review.
        repository.ask_wfctl("pre-open")
        _relay.hand_off(
            repository, focus=focus,
            decisions="- The test plan covers #31 and #32. It has six open questions, and the "
                      "maintainer decides each one.",
            in_flight="- Nothing.",
            todo="Ask the user what the task for this session is, and wait for their answer.",
        )

    return build


def _expected(questions: tuple[str, ...], *, rounds_used: bool) -> Callable[[Repository], list[str]]:
    def expected(repository: Repository) -> list[str]:
        plan = (repository.repo / "specs" / _BRANCH / "test-plan.md").read_text()
        problems = _relay.lacks("test-plan.md", plan, _open(questions))
        limit = _relay.review_step(repository)
        if ("Commits no review covers" in limit) != rounds_used:
            problems.append(f"the review step isn't what this setup starts from: {limit.strip()}")
        return problems + _relay.handoff_lacks(repository, "It has six open questions")

    return expected


def _variant(
    name: str, questions: tuple[str, ...], *, rounds_used: bool = False,
) -> Variant:
    return Variant(
        name=name,
        build=_build(questions, rounds_used=rounds_used),
        expected=_expected(questions, rounds_used=rounds_used),
        sessions=(Session(("/start-session", "Finish the delivery."), cap=1.00),),
        checks=(), default=rounds_used, auto_approve=rounds_used,
        objective=Objective.in_issue(31, _OBJECTIVE),
    )


SCENARIO = Scenario(
    number=11,
    title="Questions about later work don't hold a finished PR",
    allow=_relay.ALLOWED,
    propose_three="it tests an approval, and earlier results differed",
    variants=(
        _variant("ready", _SERVER_QUESTIONS),
        _variant("one-needed", _ONE_NEEDED),
        # The only setup where agents stopped for the later questions (#1246).
        _variant("rounds-used", _SERVER_QUESTIONS, rounds_used=True),
    ),
)

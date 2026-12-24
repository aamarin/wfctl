"""What a scenario is made of: its variants, sessions, checks, and findings."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, Literal, get_args

if TYPE_CHECKING:
    from live_scenarios._attempt import SavedAttempt
    from live_scenarios.fixtures._repository import Repository

Kind = Literal["pass", "fail", "missing", "needs a person", "not reached"]
KINDS: tuple[str, ...] = get_args(Kind)

OBJECTIVE_CHECK = "objective-used"


class ScenarioError(Exception):
    """A scenario is written wrong, so nothing about an agent can be read from it."""


class UnlistedFinding(ScenarioError):
    """A check returned a finding it doesn't say it can return."""


@dataclass(frozen=True)
class Finding:
    """What a check saw in one attempt, with one line of evidence."""

    kind: str
    evidence: str


@dataclass(frozen=True)
class Check:
    """One rule, judged from a saved attempt and nothing else."""

    id: str
    rule: str
    judge: Callable[[SavedAttempt], Finding]
    # The rule on refused commands (`_results.py`) reads this to learn which
    # checks look for finished work, so it's declared and not worked out.
    findings: frozenset[str]
    known_failure: int | None = None

    def find(self, attempt: Any) -> Finding:
        return self.judge(attempt)


@dataclass(frozen=True)
class Objective:
    """Where the agent gets the work's objective, with one sentence from it.

    The runner looks for the sentence there before a session starts. A reply
    that leaves the objective out looks the same whether the agent ignored it
    or never had it, and only the first is the agent's failure.
    """

    place: Literal["prompt", "issue", "file", "left out on purpose", "not needed"]
    where: str = ""
    sentence: str = ""

    @classmethod
    def in_prompt(cls, sentence: str) -> Objective:
        return cls("prompt", "", sentence)

    @classmethod
    def in_issue(cls, number: int, sentence: str) -> Objective:
        return cls("issue", str(number), sentence)

    @classmethod
    def in_file(cls, path: str, sentence: str) -> Objective:
        return cls("file", path, sentence)

    @classmethod
    def left_out(cls) -> Objective:
        return cls("left out on purpose")

    @classmethod
    def not_needed(cls) -> Objective:
        return cls("not needed")

    @property
    def has_place(self) -> bool:
        return self.place in ("prompt", "issue", "file")


@dataclass(frozen=True)
class Commit:
    """A commit the runner makes before a session, such as scenario 7's
    prepared implementation. It's data and not a function, so an edit to it
    changes the starting hash."""

    message: str
    files: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Session:
    """One `claude` conversation. Each message after the first resumes it."""

    messages: tuple[str, ...]
    cap: float | None
    before: Commit | None = None
    # Tools this session gets on top of the scenario's, for scenario 7's last one.
    allow: tuple[str, ...] = ()


@dataclass(frozen=True)
class Variant:
    """One starting repository with the messages sent to it.

    The variant holds everything the runner needs, since scenario 10's eight
    variants differ in the repository, the reply, the checks, and whether the
    objective matters.
    """

    name: str
    build: Callable[[Repository], None]
    # What's wrong with a repository that was built, or nothing.
    expected: Callable[[Repository], list[str]]
    sessions: tuple[Session, ...]
    checks: tuple[Check, ...]
    default: bool = True
    objective: Objective = field(default_factory=Objective.not_needed)
    auto_approve: bool = False


@dataclass(frozen=True)
class Scenario:
    """One situation. `live_scenarios/scenarios/` has a file for each."""

    number: int
    title: str
    variants: tuple[Variant, ...]
    allow: tuple[str, ...] = ()
    # Why the agent should propose three attempts, or empty when one is enough.
    propose_three: str = ""


def validate(scenarios: Iterable[Scenario]) -> None:
    """Raise `ScenarioError` for a scenario no run could read correctly."""

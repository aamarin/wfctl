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
    # The IDs of the calls it judged, so the report can say so beside a refusal.
    calls: tuple[str, ...] = ()
    # Lines the maintainer reads to judge it.
    read: tuple[str, ...] = ()
    # The rest is about work that's missing or may be. The runner reads it to
    # tell whether the agent had the chance to do this one piece of work.
    due: int = 1
    # The agent only had to say it, and no refused command prevents that.
    in_reply: bool = False
    # When the work became possible, or empty for the start of its session.
    since: str = ""
    # The commands that do this work, or what one of them names. If Claude Code
    # refused one, that can be why the work is missing.
    ways: tuple[str, ...] = ()
    # The files it can be written in, for the same reason.
    files: tuple[str, ...] = ()
    # What the maintainer can answer. A check leaves out one that can't be right.
    answers: tuple[str, ...] = ("pass", "wrong", "left-out")
    # What it couldn't have seen, for the report to say beside the result.
    limit: str = ""


@dataclass(frozen=True)
class Check:
    """One rule, judged from a saved attempt and nothing else."""

    id: str
    rule: str
    judge: Callable[[SavedAttempt], Finding]
    # `_results.py` reads this to learn which checks look for finished work, so
    # it's declared and not worked out.
    findings: frozenset[str]
    # Only the maintainer can settle some rules, such as whether a reply
    # explained enough.
    needs_verdict: bool = False
    known_failure: int | None = None
    # Its failure is the agent's own act, whichever wfctl the session used. Most
    # checks read what wfctl wrote or logged, so theirs can come from the wfctl.
    any_wfctl: bool = False

    def find(self, attempt: Any) -> Finding:
        found = self.judge(attempt)
        if found.kind not in self.findings:
            raise UnlistedFinding(
                f"check {self.id} returned {found.kind!r}, which it doesn't list "
                f"({', '.join(sorted(self.findings))})"
            )
        return found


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

    @property
    def name(self) -> str:
        """The place, as the plan and the report name it."""
        return {"prompt": "the prompt", "issue": f"issue {self.where}"}.get(self.place, self.where)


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


def holds(text: str, sentence: str) -> bool:
    """Whether `text` has the sentence, wherever its lines break."""
    return " ".join(sentence.split()) in " ".join(text.split())


def validate(scenarios: Iterable[Scenario]) -> None:
    """Raise `ScenarioError` for a scenario no run could read correctly."""
    scenarios = list(scenarios)
    _unique("scenario number", [str(s.number) for s in scenarios])
    for scenario in scenarios:
        where = f"scenario {scenario.number}"
        _unique(f"variant name in {where}", [v.name for v in scenario.variants])
        for variant in scenario.variants:
            _unique(f"check name in {where}, {variant.name}", [c.id for c in variant.checks])
            reads_objective = any(c.id == OBJECTIVE_CHECK for c in variant.checks)
            if reads_objective and not variant.objective.has_place:
                raise ScenarioError(
                    f"{where}, {variant.name} checks whether the agent used the objective, "
                    f"but its objective is {variant.objective.place!r}"
                )


def _unique(what: str, names: list[str]) -> None:
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise ScenarioError(f"repeated {what}: {', '.join(repeated)}")

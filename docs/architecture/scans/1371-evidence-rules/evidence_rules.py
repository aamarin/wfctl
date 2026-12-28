"""The evidence rules from #1304's procedure, as a check that runs on made-up labels (#1371).

The procedure in `docs/architecture/scans/1304-evaluation.md` is the authority. This
module repeats its rules for one choice, so that every example can be run and every
combination of labels searched. It reads no repository or pull request, and imports
nothing that could. The caller supplies each label, such as `disputed="yes"`.

It covers the first evaluation only: the developer's own projects, before they used
AI, in one run. Any loss discards the whole run, and any disagreement about who wrote
something leaves it out, so nothing here works out what's left or who was right.

Usage: build the `Source`s and one `Choice`, call `start`, apply what happens with
`discard`, `crash`, `clean_up`, and `finish`, and call `evaluate`.

Every label is required. A label with a default would let a caller who forgot a
permission have it read as granted. For the same reason, a value outside the
listed ones raises `ValueError` instead of being read as the nearest one.

`DRAFT` holds the rules that #1304's draft at `149cfc0a` got wrong or didn't have, and
`CORRECTED` holds the ones in force. They differ only in the fields of `Rules`, so a
test can turn one rule off and see which example breaks.

Not covered: the threshold of three, what the skill may contain, and the limit on
how many runs reach a model.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, fields, replace
from typing import ClassVar

YES_NO = ("yes", "no")
STAYS_AFTER_FINISH = ("evidence_lost", "stopped")
"""Reasons that change nothing once a run has finished, since its evidence is already gone."""
REASONS = ("private_found", "out_of_scope_found", "permission_ended", "deletion_asked", *STAYS_AFTER_FINISH)
"""Why a run is discarded. `evidence_lost` means that something in the run's folder
can't be read. A change to the original project isn't a loss, because the run doesn't use it."""


@dataclass(frozen=True)
class Rules:
    """One field for each rule a test can turn off."""

    out_of_scope_left_out: bool  # step 1
    incomplete_or_undated_left_out: bool  # step 1
    only_work_from_before_ai: bool  # step 6
    agent_work_left_out: bool  # problem 4, step 6
    shared_commit_needs_a_part: bool  # problem 2, step 3
    disputed_work_left_out: bool  # step 3
    support_checked_for_each_record: bool  # problem 3, step 7
    any_loss_discards_the_run: bool  # problems 1 and 4, step 8
    temporary_evidence_deleted_at_finish: bool  # step 8
    failed_deletion_discards_the_run: bool  # step 8


DRAFT = Rules(*[False] * 10)
CORRECTED = Rules(out_of_scope_left_out=True, incomplete_or_undated_left_out=False, only_work_from_before_ai=False,
                  agent_work_left_out=False, shared_commit_needs_a_part=True, disputed_work_left_out=False,
                  support_checked_for_each_record=True, any_loss_discards_the_run=True,
                  temporary_evidence_deleted_at_finish=True, failed_deletion_discards_the_run=False)


class _Labels:
    """Refuses a value the procedure doesn't name."""

    ALLOWED: ClassVar[Mapping[str, tuple[str, ...]]] = {}

    def __post_init__(self) -> None:
        for name, allowed in self.ALLOWED.items():
            value = getattr(self, name)
            for one in value if isinstance(value, tuple) else (value,):
                if one not in allowed:
                    raise ValueError(f"{type(self).__name__}.{name}: {one!r} isn't one of {', '.join(allowed)}")
        for field in fields(self):  # type: ignore[arg-type]
            value = getattr(self, field.name)
            if str(field.type).startswith("tuple") != isinstance(value, tuple):
                raise ValueError(f"{type(self).__name__}.{field.name}: {value!r} has the wrong shape")


@dataclass(frozen=True, kw_only=True)
class Source(_Labels):
    """One entry on the developer's list. A `project` is a repository with all of its
    pull requests. `owner` is `client_or_employer` if the project ever held their
    material or they have a claim to it, and `someone_else` for any other project the
    developer doesn't own. `contributors` says whether everyone else who contributed
    agreed to the same things the developer did. `ai_start` is `known` if the developer
    gave the date they started using AI on it, or says they never have. `copied` is
    `incomplete` if any of it couldn't be copied, its pull requests included."""

    ALLOWED = {
        "kind": ("project", "transcript", "earlier_run"),
        "owner": ("developer", "client_or_employer", "someone_else"),
        "public": YES_NO, "contributors": ("none", "agreed", "not_agreed"), "permission": ("granted", "never_granted"),
        "ai_start": ("known", "unknown"), "copied": ("complete", "incomplete"),
    }
    id: str
    kind: str
    owner: str
    public: str
    contributors: str
    permission: str
    ai_start: str
    copied: str


@dataclass(frozen=True, kw_only=True)
class Change(_Labels):
    """A pull request with everything in it, or a commit that has none, along with any
    copies. `dated` compares the latest date on any of it with the project's AI start
    date. `agent` is `yes` if anything shows an agent worked on any of it, or the
    developer says so."""

    ALLOWED = {"dated": ("before", "on_or_after", "unknown"), "agent": YES_NO}
    id: str
    source: str
    dated: str
    agent: str


@dataclass(frozen=True, kw_only=True)
class Record(_Labels):
    """One piece of a change where a choice shows up. `names_developer` and
    `another_person` are about the commit or comment the piece is in, and the second
    is `yes` if anything there names someone else, or the developer says someone else
    worked on it or may have. `piece` is `part` when the developer pointed to a part of
    that commit. `answer` is what they said about who wrote the piece, and
    `conflicting` if they gave two different answers. `disputed` is `yes` if anything
    the run read says another person wrote any of the piece."""

    ALLOWED = {
        "kind": ("code", "words"), "names_developer": YES_NO, "another_person": YES_NO, "piece": ("all", "part"),
        "answer": ("wrote_it", "did_not", "none", "conflicting"), "disputed": YES_NO, "shows_choice": YES_NO,
    }
    kind: str
    change: Change
    names_developer: str
    another_person: str
    piece: str
    answer: str
    disputed: str
    shows_choice: str


@dataclass(frozen=True, kw_only=True)
class Choice(_Labels):
    """One decision about one problem."""

    ALLOWED = {
        "contributions": ("proposed", "reasoned", "turned_down", "accepted_only", "not_specified"),
        "shaping_conflict": YES_NO, "alternative": ("yes", "no", "unknown"),
        "constraint": ("none", "found", "unknown"), "independent": YES_NO,
    }
    records: tuple[Record, ...]
    contributions: tuple[str, ...]
    shaping_conflict: str
    alternative: str
    constraint: str
    independent: str

    def __post_init__(self) -> None:
        super().__post_init__()
        for record in self.records:
            if any(r.change.id == record.change.id and r.change != record.change for r in self.records):
                raise ValueError(f"Choice.records: two records disagree about change {record.change.id!r}")


@dataclass(frozen=True)
class State:
    """One run. `run` is `open`, `finished`, `interrupted` while a crash or a failed
    deletion has left evidence behind, or `discarded`. `evidence` says what's left of
    each source's temporary evidence. `set_aside` and `unreadable` come up only under
    the draft rules."""

    sources: tuple[Source, ...]
    evidence: tuple[str, ...]  # not_read, held, left_behind, deleted, set_aside, unreadable
    run: str
    reasons: frozenset[str]
    rules: Rules

    def index(self, source: str) -> int:
        for i, known in enumerate(self.sources):
            if known.id == source:
                return i
        raise ValueError(f"source {source!r} isn't in the source list")

    def of(self, source: str) -> str:
        return self.evidence[self.index(source)]

    @property
    def kept(self) -> bool:
        """Whether the report and the personalized skill exist and may be used."""
        return self.run == "finished"


@dataclass(frozen=True)
class Result:
    judgment: bool
    coding: bool
    covers: tuple[Record, ...]  # the pieces of code a coding claim is about, and nothing else
    about: tuple[str, ...]  # what the developer contributed, for the judgment claim


def permitted(source: Source, rules: Rules = CORRECTED) -> bool:
    """Step 1: every condition has to hold, or the whole project is left out."""
    if source.permission != "granted":
        return False
    if rules.incomplete_or_undated_left_out and (source.copied != "complete" or source.ai_start != "known"):
        return False
    if not rules.out_of_scope_left_out:
        return True
    in_scope = source.owner == "developer" and source.kind == "project"
    return in_scope and (source.public == "yes" or source.contributors in ("none", "agreed"))


def start(sources: Iterable[Source], earlier: State | None = None, rules: Rules = CORRECTED) -> State:
    """Start a run from nothing. Step 8: an earlier run has to be over, with nothing left behind."""
    if earlier is not None and earlier.run in ("open", "interrupted"):
        raise ValueError(f"the earlier run is {earlier.run}, so no evidence can be read yet")
    listed = tuple(sources)
    if len({s.id for s in listed}) != len(listed):
        raise ValueError("two sources share an ID")
    return State(listed, tuple("held" if permitted(s, rules) else "not_read" for s in listed), "open", frozenset(), rules)


def _all(state: State, run: str, evidence: str) -> State:
    """Move the run on, with the same thing happening to every source's evidence."""
    return replace(state, run=run, evidence=tuple(e if e == "not_read" else evidence for e in state.evidence))


def discard(state: State, reason: str, source: str, *, deleted: bool = True) -> State:
    """Step 8: something ended the run, or its results. `source` is where it happened.
    `deleted=False` means that the deletion failed, so evidence is left behind."""
    if reason not in REASONS:
        raise ValueError(f"reason: {reason!r} isn't one of {', '.join(REASONS)}")
    i = state.index(source)
    if not state.rules.any_loss_discards_the_run:
        left = {"evidence_lost": "unreadable", "stopped": state.evidence[i]}.get(reason, "set_aside")
        return replace(state, evidence=state.evidence[:i] + (left,) + state.evidence[i + 1:])
    if state.run in ("finished", "interrupted") and reason in STAYS_AFTER_FINISH:
        return state
    state = replace(state, reasons=state.reasons | {reason})
    if state.run == "discarded":
        return state
    return _all(state, "discarded", "deleted") if deleted else _all(state, "interrupted", "left_behind")


def crash(state: State) -> State:
    """Step 8: a crash, a forced kill, or a power loss. Nothing can clean up until the next start."""
    return _all(state, "interrupted", "left_behind") if state.run == "open" else state


def clean_up(state: State, *, deleted: bool = True) -> State:
    """Step 8: finish deleting an interrupted run. A failed deletion leaves the run where it was."""
    return _all(state, "discarded", "deleted") if state.run == "interrupted" and deleted else state


def finish(state: State, *, deleted: bool = True) -> State:
    """Step 8: the developer approved the report and the skill. Only those two stay. If
    the deletion fails, the run is discarded, and they go with the rest."""
    if state.run != "open":
        raise ValueError(f"a run that's {state.run} can't finish")
    if not state.rules.temporary_evidence_deleted_at_finish:
        return replace(state, run="finished")
    if deleted:
        return _all(state, "finished", "deleted")
    return _all(state, "interrupted" if state.rules.failed_deletion_discards_the_run else "finished", "left_behind")


def left_out(change: Change, rules: Rules = CORRECTED) -> bool:
    """Step 6: a change goes as a whole, with every comment in it."""
    return (rules.only_work_from_before_ai and change.dated != "before") or (rules.agent_work_left_out and change.agent == "yes")


def developers_own(record: Record, rules: Rules = CORRECTED) -> bool:
    """Step 3: the developer says they wrote the piece, and nothing says otherwise."""
    if left_out(record.change, rules) or record.change.agent == "yes":
        return False
    if record.names_developer != "yes" or record.answer != "wrote_it":
        return False
    if rules.shared_commit_needs_a_part and record.another_person == "yes" and record.piece == "all":
        return False
    return not (rules.disputed_work_left_out and record.disputed == "yes")


def _drafts_agent_work(record: Record, rules: Rules) -> bool:
    """The draft let work an agent wrote count toward judgment, so a sign of one could make a choice count."""
    return (not rules.agent_work_left_out and not left_out(record.change, rules) and record.change.agent == "yes"
            and record.names_developer == "yes" and record.answer in ("none", "did_not"))


def _shows_choice(state: State, record: Record) -> bool:
    """A finished run's results stand, although its evidence is gone."""
    evidence = state.of(record.change.source)
    return (evidence == "held" or (state.run == "finished" and evidence == "deleted")) and record.shows_choice == "yes"


def record_supported(state: State, choice: Choice, record: Record) -> bool:
    """Step 7: whether this piece shows the choice itself. The draft asked only
    whether something did, so a message could stand in for its code."""
    if state.rules.support_checked_for_each_record:
        return _shows_choice(state, record)
    return any(_shows_choice(state, r) for r in choice.records)


def evaluate(state: State, choice: Choice) -> Result:
    """Step 7: what this choice counts toward."""
    for record in choice.records:
        state.index(record.change.source)  # an unlisted source is a mistake, even in a choice that wouldn't count
    nothing = Result(False, False, (), ())
    if state.run not in ("open", "finished"):
        return nothing
    about = tuple(c for c in choice.contributions if c in ("proposed", "reasoned", "turned_down"))
    shaped = bool(about) and choice.shaping_conflict == "no"
    free = choice.alternative == "yes" and choice.constraint == "none" and choice.independent == "yes"
    if not (shaped and free):
        return nothing
    supported = [r for r in choice.records if record_supported(state, choice, r)]
    own = [r for r in supported if developers_own(r, state.rules)]
    if not own and not any(_drafts_agent_work(r, state.rules) for r in supported):
        return nothing
    code = tuple(r for r in own if r.kind == "code")
    return Result(True, bool(code), code, about)

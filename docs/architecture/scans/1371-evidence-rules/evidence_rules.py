"""The evidence rules from #1304's procedure, as a check that runs on made-up labels (#1371).

The procedure in `docs/architecture/scans/1304-evaluation.md` is the authority. This
module repeats steps 1, 3, 4, 5, 7, and 8 for one choice, so that every example
can be run and every combination of labels searched. It reads no repository or
pull request, and imports nothing that could. The caller supplies each label,
such as `another_person="yes"`.

It covers the first evaluation only: personal projects, in one run. Any loss
discards the whole run, so nothing here works out what's left after one.

Usage: build the `Source`s and one `Choice`, call `start`, apply what happens with
`discard`, `crash`, `clean_up`, and `finish`, and call `evaluate`.

Every label is required. A label with a default would let a caller who forgot a
permission have it read as granted. For the same reason, a value outside the
listed ones raises `ValueError` instead of being read as the nearest one.

The caller fills in what the developer said about who wrote what. Nothing here
works it out, and `git blame` or a line history isn't an answer.

`DRAFT` holds the rules that #1304's draft at `149cfc0a` got wrong, and `CORRECTED`
holds the ones in force. They differ only in the fields of `Rules`, so a test can
turn one rule off and see which example breaks.

Not covered: step 6's periods, step 7's threshold of three, and the limit of one restart.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, fields, replace
from typing import ClassVar

YES_NO = ("yes", "no")
STAYS_AFTER_FINISH = ("evidence_lost", "stopped")
"""Reasons that change nothing once a run has finished, since its evidence is already gone."""
REASONS = ("private_found", "out_of_scope_found", "permission_ended", "deletion_asked", *STAYS_AFTER_FINISH)
"""Why a run is discarded. `evidence_lost` means that the run's own copy can't be
read. A change to the original repository isn't a loss, because the run doesn't use it."""


@dataclass(frozen=True)
class Rules:
    """One field for each rule a test can turn off."""

    out_of_scope_left_out: bool  # step 1
    shared_authorship_needs_named_part: bool  # problem 2, step 3
    support_checked_for_each_record: bool  # problem 3, step 7
    any_loss_discards_the_run: bool  # problems 1 and 4, step 8
    temporary_evidence_deleted_at_finish: bool  # step 8


DRAFT = Rules(False, False, False, False, False)
CORRECTED = Rules(False, False, False, False, False)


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
    """One entry on the developer's list. `owner` is `client_or_employer` if the
    project ever held their material or they have a claim to it, and `someone_else`
    for any other project the developer doesn't own. `contributors` says whether
    everyone else who contributed agreed to the run."""

    ALLOWED = {
        "kind": ("repository", "pull_requests", "transcript", "earlier_run"),
        "owner": ("developer", "client_or_employer", "someone_else"),
        "public": YES_NO, "contributors": ("none", "agreed", "not_agreed"), "permission": ("granted", "never_granted"),
    }
    id: str
    kind: str
    owner: str
    public: str
    contributors: str
    permission: str


@dataclass(frozen=True, kw_only=True)
class Commit(_Labels):
    """Who a commit names, which covers its code and its message. `another_person`
    is `yes` if it names anyone besides the developer, or the developer says someone
    else wrote part of it, and `not_sure` if they can't rule that out. A review
    comment has an author of its own, so it gets its own `Commit`. `agent_sign` is
    `yes` for an agent's coauthor line, and in a commit with another person, for any
    sign of an agent."""

    ALLOWED = {"names_developer": ("yes", "no", "unidentified"), "another_person": ("yes", "no", "not_sure"),
               "agent_sign": YES_NO}
    id: str
    names_developer: str
    another_person: str
    agent_sign: str


@dataclass(frozen=True, kw_only=True)
class Record(_Labels):
    """One place a choice shows up. `named_part` is `yes` when the developer said
    which part of a shared commit they wrote, and that part is in this record.
    `settled` is `yes` when they saw both sides of a conflict and answered again.
    `shows_choice` is about the developer's own part."""

    ALLOWED = {
        "kind": ("code", "words"), "named_part": YES_NO, "agent_sign": YES_NO, "settled": YES_NO, "shows_choice": YES_NO,
        "writer": ("none", "wrote_themselves", "agent_wrote", "someone_else", "conflicting"),
    }
    kind: str
    source: str
    commit: Commit
    named_part: str
    writer: str
    agent_sign: str
    settled: str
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
            if any(r.commit.id == record.commit.id and r.commit != record.commit for r in self.records):
                raise ValueError(f"Choice.records: two records disagree about commit {record.commit.id!r}")


@dataclass(frozen=True)
class State:
    """One run. `run` is `open`, `finishing` while its deletion hasn't succeeded,
    `finished`, `interrupted` while a crash or a failed deletion has left evidence
    behind, or `discarded`. `evidence` says what's left of each source's temporary
    evidence. `set_aside` and `unreadable` come up only under the draft rules."""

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
    coding_scope: str  # whole_record, named_part, or none
    about: tuple[str, ...]  # what the developer contributed, for the judgment claim
    groups: tuple[str, ...]  # one for each record, in order, and empty for a run that doesn't count


def permitted(source: Source, rules: Rules = CORRECTED) -> bool:
    """Step 1: every condition has to hold, or the whole source is left out."""
    if source.permission != "granted":
        return False
    if not rules.out_of_scope_left_out:
        return True
    in_scope = source.owner == "developer" and source.kind in ("repository", "pull_requests")
    return in_scope and (source.public == "yes" or source.contributors in ("none", "agreed"))


def start(sources: Iterable[Source], earlier: State | None = None, rules: Rules = CORRECTED) -> State:
    """Start a run from nothing. Step 8: an earlier run has to be over, with nothing left behind."""
    if earlier is not None and earlier.run in ("open", "finishing", "interrupted"):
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
    return _all(state, "interrupted", "left_behind") if state.run in ("open", "finishing") else state


def clean_up(state: State, *, deleted: bool = True) -> State:
    """Step 8: what the next start does first. A failed deletion leaves the run where it was."""
    return _all(state, "discarded", "deleted") if state.run == "interrupted" and deleted else state


def finish(state: State, *, deleted: bool = True) -> State:
    """Step 8: the developer approved the report and the skill. Only those two stay,
    and neither may be used until the temporary evidence is gone."""
    if state.run not in ("open", "finishing"):
        raise ValueError(f"a run that's {state.run} can't finish")
    if not state.rules.temporary_evidence_deleted_at_finish:
        return replace(state, run="finished")
    return _all(state, "finished", "deleted") if deleted else _all(state, "finishing", "left_behind")


def group(state: State, record: Record) -> str:
    """Step 3: the first group that fits."""
    commit, says = record.commit, record.writer
    signs = "yes" in (record.agent_sign, commit.agent_sign)
    if state.rules.shared_authorship_needs_named_part and commit.another_person != "no" and commit.names_developer != "no":
        if says != "wrote_themselves" or record.named_part != "yes":
            return "unknown"

    disputed = says == "conflicting" or (says == "wrote_themselves" and signs)
    if commit.names_developer == "no" and says in ("wrote_themselves", "agent_wrote"):
        disputed = True
    if disputed and record.settled == "no":
        return "unknown_conflict"
    if commit.names_developer == "no" or says == "someone_else":
        return "third_party"
    if commit.names_developer == "unidentified" and says == "none":
        return "unknown_identity"
    if says == "wrote_themselves":
        return "human_authored"
    if says == "agent_wrote" or signs:
        return "ai_assisted"
    return "unknown"


def _shows_choice(state: State, record: Record) -> bool:
    """A finished run's results stand, although its evidence is gone."""
    readable = state.of(record.source) == "held" or (state.run == "finished" and state.of(record.source) == "deleted")
    return readable and record.shows_choice == "yes"


def record_supported(state: State, choice: Choice, record: Record) -> bool:
    """Step 7: whether this record shows the choice itself. The draft asked only
    whether something did, so a message could stand in for its code."""
    if state.rules.support_checked_for_each_record:
        return _shows_choice(state, record)
    return any(_shows_choice(state, r) for r in choice.records)


def evaluate(state: State, choice: Choice) -> Result:
    """Step 7: what this choice counts toward."""
    for record in choice.records:
        state.index(record.source)  # an unlisted source is a mistake, even in a choice that wouldn't count
    if state.run not in ("open", "finished"):
        return Result(False, False, "none", (), ())
    groups = tuple(group(state, r) for r in choice.records)
    about = tuple(c for c in choice.contributions if c in ("proposed", "reasoned", "turned_down"))
    shaped = bool(about) and choice.shaping_conflict == "no"
    free = choice.alternative == "yes" and choice.constraint == "none" and choice.independent == "yes"
    if not (shaped and free):
        return Result(False, False, "none", (), groups)

    supported = [(r, g) for r, g in zip(choice.records, groups) if record_supported(state, choice, r)]
    judgment = any(g in ("human_authored", "ai_assisted") for _, g in supported)
    own_code = [r for r, g in supported if g == "human_authored" and r.kind == "code"]
    scope = "none"
    if own_code:
        scope = "whole_record" if any(r.commit.another_person == "no" for r in own_code) else "named_part"
    return Result(judgment, bool(own_code), scope, about if judgment else (), groups)

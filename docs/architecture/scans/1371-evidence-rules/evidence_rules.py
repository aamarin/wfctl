"""The evidence rules from #1304's procedure, as a check that runs on made-up labels (#1371).

The procedure in `docs/architecture/scans/1304-evaluation.md` is the authority. This
module repeats its rules for one choice, so that every example can be run and every
combination of labels searched. It reads no repository or pull request, and imports
nothing that could. The caller supplies each label, such as `disputed="yes"`.

It covers the first evaluation only: projects where nobody but the developer wrote
anything and no AI helped, up to the end of 2022, in one run. Any loss discards the whole run, and any
disagreement about who wrote something leaves it out, so nothing here works out what's
left or who was right.

Usage: build the `Source`s and one `Choice`, call `start`, apply what happens with
`discard`, `crash`, `clean_up`, and `finish`, and call `evaluate`.

Every label is required. A label with a default would let a caller who forgot a
permission have it read as granted. For the same reason, the caller always says
whether there was an earlier run and whether a deletion worked, and a value outside
the listed ones raises `ValueError` instead of being read as the nearest one.

`DRAFT` holds the rules that #1304's draft at `149cfc0a` got wrong or didn't have, and
`CORRECTED` holds the ones in force. They differ only in the fields of `Rules`, so a
test can turn one rule off and see which example breaks.

Not covered: the threshold of three, what the skill may contain, the limit on how many
runs reach a model, and two problems that a `State` can't show:

1. A crash or a failed deletion while projects are being copied, such as a partial copy
   that can't be deleted. The copying happens before there's a `State`. Don't call
   `start` until everything that was left is deleted.
2. A failed deletion from an earlier run that's found after a new run has started. The
   earlier run's `State` stops, but the new one doesn't know. No run can start until the
   earlier evidence is gone, and `start` checks only the one run it's given. If the new
   run is still open, call `discard` with the reason `stopped` and `deleted=False`, and
   `clean_up` with `deleted=True` only once the evidence of both runs is gone. If it has
   already finished, don't call `start` until the earlier evidence is gone.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, fields, replace
from typing import ClassVar

YES_NO = ("yes", "no")
STAYS_AFTER_FINISH = ("evidence_lost", "stopped")
"""Reasons that change nothing once a run has finished, since its evidence is already gone."""
REASONS = ("private_found", "out_of_scope_found", "permission_ended", "deletion_asked", "wrongly_counted", "ai_help_found", *STAYS_AFTER_FINISH)
"""Why a run is discarded. `private_found` and `out_of_scope_found` also cover content
that may be private, or another person's, a client's, or an employer's. `evidence_lost`
means that something in the run's folder can't be read. A change to the original project
isn't a loss, because the run doesn't use it. `wrongly_counted` means that a choice
shouldn't count, and `ai_help_found` that AI helped, or may have, with a project's work
from before the cutoff. Both end a finished run's results. During a run, the second takes
out the project. The first is refused, because only the choice's own labels can take it out."""


@dataclass(frozen=True)
class Rules:
    """One field for each rule a test can turn off."""

    out_of_scope_left_out: bool  # step 1
    solo_projects_only: bool  # problem 2, step 1
    incomplete_left_out: bool  # step 1
    only_work_from_before_the_cutoff: bool  # step 6
    agent_work_left_out: bool  # problem 4, step 6
    disputed_work_left_out: bool  # step 3
    support_checked_for_each_record: bool  # problem 3, step 7
    any_loss_discards_the_run: bool  # problems 1 and 4, step 8
    temporary_evidence_deleted_at_finish: bool  # step 8
    failed_deletion_discards_the_run: bool  # step 8
    wrong_credit_ends_a_finished_run: bool  # step 8
    ai_help_leaves_out_the_project: bool  # steps 1 and 6


DRAFT = Rules(*[False] * 12)
CORRECTED = Rules(*[True] * 12)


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
    developer doesn't own. `others` is `someone` if another person wrote anything in it,
    a comment included, or may have. Both hold what the developer answered before anything
    was copied. If the list of addresses and accounts shows another person later, report
    `out_of_scope_found` instead, which ends the run. `copied` is `incomplete` if any of it couldn't be
    copied, its pull requests included. `ai_help` is what the developer answered about work
    from before the cutoff. Help includes writing code or text, suggesting a solution, and
    giving a reason that influenced a decision. Help with no clear date counts too. `family`
    is the same for a project and all of its forks and copies, which are left out together."""

    ALLOWED = {
        "kind": ("project", "transcript", "earlier_run"),
        "owner": ("developer", "client_or_employer", "someone_else"),
        "others": ("none", "someone"), "permission": ("granted", "never_granted"), "copied": ("complete", "incomplete"),
        "ai_help": ("none", "helped", "not_sure"),
    }
    id: str
    kind: str
    owner: str
    others: str
    permission: str
    copied: str
    ai_help: str
    family: str


@dataclass(frozen=True, kw_only=True)
class Change(_Labels):
    """A pull request with everything in it, or a commit that has none, along with any
    copies. `dated` compares the latest date on any of it with the cutoff, the start of
    2023, and is `unknown` if a date is missing or anything shows it's wrong. `agent` is
    `ai` or `bot` if anything shows that one worked on any of it, or the developer says so,
    and `ai` if it isn't clear whether a bot uses AI. If it's `ai` and any of the work is
    from before the cutoff, or has no clear date, report `ai_help_found` too, whatever
    `dated` says."""

    ALLOWED = {"dated": ("before", "on_or_after", "unknown"), "agent": ("none", "bot", "ai")}
    id: str
    source: str
    dated: str
    agent: str


@dataclass(frozen=True, kw_only=True)
class Record(_Labels):
    """One piece of a change where a choice shows up. `answer` is what the developer said
    about who wrote it, and `conflicting` if they gave two different answers. `disputed`
    is `yes` if anything the run read says that someone else wrote any of the piece, such
    as a message that credits a tutorial."""

    ALLOWED = {
        "kind": ("code", "words"), "answer": ("wrote_it", "did_not", "none", "conflicting"),
        "disputed": YES_NO, "shows_choice": YES_NO,
    }
    kind: str
    change: Change
    answer: str
    disputed: str
    shows_choice: str


@dataclass(frozen=True, kw_only=True)
class Choice(_Labels):
    """One decision about one problem."""

    ALLOWED = {
        "contributions": ("proposed", "reasoned", "accepted_only", "not_specified"),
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
        if "accepted_only" in self.contributions and {"proposed", "reasoned"} & set(self.contributions) and self.shaping_conflict == "no":
            raise ValueError("Choice.contributions: `accepted_only` disagrees with the others, so shaping_conflict can't be `no`")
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
    if rules.incomplete_left_out and source.copied != "complete":
        return False
    if rules.solo_projects_only and source.others != "none":
        return False
    if rules.ai_help_leaves_out_the_project and source.ai_help != "none":
        return False
    return not rules.out_of_scope_left_out or (source.owner == "developer" and source.kind == "project")


def start(sources: Iterable[Source], *, earlier: State | None, rules: Rules = CORRECTED) -> State:
    """Start a run from nothing. Step 8: an earlier run has to be over, with nothing left
    behind. `earlier=None` means that there wasn't one."""
    if earlier is not None and earlier.run in ("open", "interrupted"):
        raise ValueError(f"the earlier run is {earlier.run}, so no evidence can be read yet")
    listed = tuple(sources)
    if len({s.id for s in listed}) != len(listed):
        raise ValueError("two sources share an ID")
    left_out = {s.family for s in listed if not permitted(s, rules)}
    return State(listed, tuple("not_read" if s.family in left_out else "held" for s in listed), "open", frozenset(), rules)


def _all(state: State, run: str, evidence: str) -> State:
    """Move the run on, with the same thing happening to every source's evidence."""
    return replace(state, run=run, evidence=tuple(e if e == "not_read" else evidence for e in state.evidence))


def _worked(deleted: bool) -> bool:
    """Whether a deletion worked. Text such as "no" counts as true in Python, so only a bool will do."""
    if not isinstance(deleted, bool):
        raise ValueError(f"deleted: {deleted!r} isn't True or False")
    return deleted


def _stopped(state: State, deleted: bool) -> State | None:
    """Step 8: if a deletion fails, everything stops until one works, whatever the run was
    doing. Every function that takes `deleted` asks this first, so no state can skip it."""
    if _worked(deleted) or not state.rules.failed_deletion_discards_the_run:
        return None
    return _all(state, "interrupted", "left_behind")


def discard(state: State, reason: str, source: str, *, deleted: bool) -> State:
    """Step 8: something ended the run, or its results. `source` is where it happened.
    `deleted=False` means that the deletion failed, so evidence is left behind."""
    if reason not in REASONS:
        raise ValueError(f"reason: {reason!r} isn't one of {', '.join(REASONS)}")
    i = state.index(source)
    if stopped := _stopped(replace(state, reasons=state.reasons | {reason}), deleted):
        return stopped
    if reason == "wrongly_counted" and state.run == "open":
        raise ValueError("during a run, correct the choice's labels instead, and the run goes on")
    if reason == "ai_help_found" and state.run == "open":
        family = state.sources[i].family
        return replace(state, sources=tuple(replace(s, ai_help="helped") if s.family == family else s for s in state.sources))
    if reason in ("wrongly_counted", "ai_help_found") and not (
            state.run == "finished" and state.rules.wrong_credit_ends_a_finished_run):
        return state
    if not state.rules.any_loss_discards_the_run:
        left = {"evidence_lost": "unreadable", "stopped": state.evidence[i]}.get(reason, "set_aside")
        return replace(state, evidence=state.evidence[:i] + (left,) + state.evidence[i + 1:])
    if state.run in ("finished", "interrupted") and reason in STAYS_AFTER_FINISH:
        return state
    state = replace(state, reasons=state.reasons | {reason})
    if state.run == "discarded":
        return state
    return _all(state, "discarded", "deleted")


def crash(state: State) -> State:
    """Step 8: a crash, a forced kill, or a power loss. Nothing can clean up until the next start."""
    return _all(state, "interrupted", "left_behind") if state.run == "open" else state


def clean_up(state: State, *, deleted: bool) -> State:
    """Step 8: finish deleting an interrupted run."""
    if stopped := _stopped(state, deleted):
        return stopped
    return _all(state, "discarded", "deleted") if state.run == "interrupted" else state


def finish(state: State, *, deleted: bool) -> State:
    """Step 8: the developer approved the report and the skill. Only those two stay. If
    the deletion fails, the run is discarded, and they go with the rest."""
    if stopped := _stopped(state, deleted):
        return stopped
    if state.run != "open":
        raise ValueError(f"a run that's {state.run} can't finish")
    if not state.rules.temporary_evidence_deleted_at_finish:
        return replace(state, run="finished")
    return _all(state, "finished", "deleted")


def left_out(change: Change, rules: Rules = CORRECTED) -> bool:
    """Step 6: a change goes as a whole, with every comment in it."""
    return (rules.only_work_from_before_the_cutoff and change.dated != "before") or (rules.agent_work_left_out and change.agent != "none")


def developers_own(record: Record, rules: Rules = CORRECTED) -> bool:
    """Step 3: the developer says they wrote the piece, and nothing says otherwise."""
    if left_out(record.change, rules) or record.change.agent != "none" or record.answer != "wrote_it":
        return False
    return not (rules.disputed_work_left_out and record.disputed == "yes")


def _drafts_agent_work(record: Record, rules: Rules) -> bool:
    """The draft let work an agent wrote count toward judgment, so a sign of one could make a choice count."""
    return (not rules.agent_work_left_out and not left_out(record.change, rules) and record.change.agent != "none"
            and record.answer in ("none", "did_not"))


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


def made_without_ai(state: State, choice: Choice, record: Record) -> bool:
    """Step 6: AI help before the cutoff leaves out everything from its project and its
    forks, whenever it turns up. A sign on one of this choice's own changes is enough. The
    caller still reports it with `ai_help_found`, since other choices don't hold that change."""
    def family(one: Record) -> str:
        return state.sources[state.index(one.change.source)].family

    source = state.sources[state.index(record.change.source)]
    signs = {family(r) for r in choice.records if r.change.agent == "ai" and r.change.dated != "on_or_after"}
    return not state.rules.ai_help_leaves_out_the_project or (source.ai_help == "none" and source.family not in signs)


def evaluate(state: State, choice: Choice) -> Result:
    """Step 7: what this choice counts toward."""
    for record in choice.records:
        state.index(record.change.source)  # an unlisted source is a mistake, even in a choice that wouldn't count
    nothing = Result(False, False, (), ())
    if state.run not in ("open", "finished"):
        return nothing
    about = tuple(c for c in choice.contributions if c in ("proposed", "reasoned"))
    shaped = bool(about) and choice.shaping_conflict == "no"
    free = choice.alternative == "yes" and choice.constraint == "none" and choice.independent == "yes"
    if not (shaped and free):
        return nothing
    supported = [r for r in choice.records if record_supported(state, choice, r) and made_without_ai(state, choice, r)]
    own = [r for r in supported if developers_own(r, state.rules)]
    if not own and not any(_drafts_agent_work(r, state.rules) for r in supported):
        return nothing
    code = tuple(r for r in own if r.kind == "code")
    return Result(True, bool(code), code, about)

"""The evidence rules from #1304's procedure, as a check that runs on made-up labels (#1371).

The procedure in `docs/architecture/scans/1304-evaluation.md` is the authority. This
module repeats steps 1, 3, 4, 5, 7, and 8 for one choice, so that every example
can be run and every combination of labels searched. It reads no repository,
transcript, or review host, and imports nothing that could. The caller supplies
each label, such as `another_person="yes"`.

Usage: build the `Source`s and one `Choice`, call `read`, apply what happens with
`find_private`, `lose`, `read_again`, and `end_run`, and call `evaluate`.

Permission belongs to a whole source. A source that holds someone else's private
content is read only if every owner allows it, and nothing here saves part of one.

Every label is required. A label with a default would let a caller who forgot a
permission have it read as granted. For the same reason, a value outside the
listed ones raises `ValueError` instead of being read as the nearest one.

The caller fills in what the developer said about who wrote what. Nothing here
works it out, and `git blame` or a line history isn't an answer.

`DRAFT` holds the rules as they read at `149cfc0a`, and `CORRECTED` holds the
ones in force. They differ only in the fields of `Rules`, so a test can turn one
correction off and see which example breaks.

Not covered: step 6's periods, step 7's threshold of three, a dropped choice that
contradicts a preference, and what a later run does with a dropped choice's records.
"""
from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, fields, replace
from typing import ClassVar

YES_NO = ("yes", "no")
LOSSES = ("access_withdrawn", "storage_ended", "gone")
"""What can happen to a source after it's read. The first two are lost permissions.
`storage_ended` covers a withdrawn storage permission and a storage time that ran
out. `gone` covers a source that expired, was deleted, or can't be read."""

# From least to most strict, so an item from several sources takes the strictest.
CONTENT = ("held", "set_aside", "deleted", "deleted_when_found", "not_read")


@dataclass(frozen=True)
class Rules:
    """One field for each rule a test can turn off."""

    private_content_deleted_when_found: bool  # problem 1, step 1
    shared_authorship_needs_named_part: bool  # problem 2, step 3
    support_checked_for_each_record: bool  # problem 3, steps 7 and 8
    lost_permission_drops_choice: bool  # problem 4, step 8
    lost_limit_drops_choice: bool  # step 8, for a source that's gone
    unsaid_basis_is_the_source_shown: bool  # known limit 17, step 1


DRAFT = Rules(False, False, False, False, False, False)
CORRECTED = Rules(True, True, True, True, True, True)


class _Labels:
    """Refuses a value the procedure doesn't name."""

    ALLOWED: ClassVar[Mapping[str, tuple[str, ...]]] = {}

    def __post_init__(self) -> None:
        for name, allowed in self.ALLOWED.items():
            value = getattr(self, name)
            if value not in allowed:
                raise ValueError(f"{type(self).__name__}.{name}: {value!r} isn't one of {', '.join(allowed)}")
        for field in fields(self):  # type: ignore[arg-type]
            value = getattr(self, field.name)
            if str(field.type).startswith("tuple") and not isinstance(value, tuple):
                raise ValueError(f"{type(self).__name__}.{field.name}: {value!r} isn't a tuple")


@dataclass(frozen=True, kw_only=True)
class Source(_Labels):
    """One entry on the developer's list. A repository is always one source.
    `owners_allow` is `not_needed` when the developer says that everything in it is
    theirs to share. An employer's source needs answers even when it's public."""

    ALLOWED = {
        "employer": YES_NO, "owners_allow": ("not_needed", "yes", "no", "unanswered"), "run_approved": YES_NO,
        "access": ("granted", "never_granted"), "storage": ("granted", "never_granted"),
    }
    id: str
    employer: str
    owners_allow: str
    run_approved: str
    access: str
    storage: str


@dataclass(frozen=True, kw_only=True)
class Shown(_Labels):
    """A source that shows something, and whether a stored excerpt shows it too."""

    ALLOWED = {"excerpt": YES_NO}
    source: str
    excerpt: str


@dataclass(frozen=True, kw_only=True)
class Answer(_Labels):
    """What the developer said, whether they said they remember it, and what they
    were shown before they said it."""

    ALLOWED = {"remembered": ("yes", "no", "not_said")}
    says: str
    remembered: str
    shown: tuple[Shown, ...]


WRITER_ANSWERS = ("none", "wrote_without_agent", "agent_wrote", "someone_else", "conflicting")
CONTRIBUTIONS = ("proposed", "reasoned", "turned_down", "accepted_only", "not_specified")


@dataclass(frozen=True, kw_only=True)
class Commit(_Labels):
    """Who a commit names, which covers its code and its message. `another_person`
    is `yes` if it names anyone besides the developer, or the developer says someone
    else wrote part of it. A review comment or a typed message has an author of its
    own, so it gets its own `Commit`. `signs` holds an agent's coauthor line, and in
    a commit with another person, every sign of an agent."""

    ALLOWED = {"names_developer": ("yes", "no", "unidentified"), "another_person": YES_NO}
    id: str
    names_developer: str
    another_person: str
    signs: tuple[Shown, ...]


@dataclass(frozen=True, kw_only=True)
class Record(_Labels):
    """One place a choice shows up. `named_part` is `yes` when the developer said
    which part of a shared commit they wrote, and that part is in this record.
    `settled` is `yes` when they saw both sides of a conflict and answered again."""

    ALLOWED = {
        "kind": ("code", "words"), "named_part": YES_NO, "settled": YES_NO, "shows_choice": YES_NO,
        "excerpt": ("none", "own_part", "other_part"),
    }
    kind: str
    source: str
    commit: Commit
    named_part: str
    writer: Answer
    signs: tuple[Shown, ...]
    settled: str
    shows_choice: str  # whether the developer's own part shows it
    excerpt: str

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.writer.says not in WRITER_ANSWERS:
            raise ValueError(f"Record.writer: {self.writer.says!r} isn't one of {', '.join(WRITER_ANSWERS)}")


@dataclass(frozen=True, kw_only=True)
class Choice(_Labels):
    """One decision about one problem. `limits` holds every source that showed
    something against the choice besides a sign of an agent, such as a constraint or
    a sign that someone else proposed it first."""

    ALLOWED = {
        "shaping_conflict": YES_NO, "alternative": ("yes", "no", "unknown"),
        "constraint": ("none", "found", "unknown"), "independent": YES_NO,
    }
    records: tuple[Record, ...]
    contributions: tuple[Answer, ...]
    limits: tuple[Shown, ...]
    shaping_conflict: str
    alternative: str
    constraint: str
    independent: str

    def __post_init__(self) -> None:
        super().__post_init__()
        for answer in self.contributions:
            if answer.says not in CONTRIBUTIONS:
                raise ValueError(f"Choice.contributions: {answer.says!r} isn't one of {', '.join(CONTRIBUTIONS)}")
        for record in self.records:
            if any(r.commit.id == record.commit.id and r.commit != record.commit for r in self.records):
                raise ValueError(f"Choice.records: two records disagree about commit {record.commit.id!r}")


@dataclass(frozen=True)
class State:
    """What's left of each source. `permission_lost` and `once_gone` only grow, so a
    dropped choice stays dropped after its source is read again."""

    sources: tuple[Source, ...]
    content: tuple[str, ...]
    readable: tuple[bool, ...]
    permission_lost: frozenset[str]
    once_gone: frozenset[str]
    rules: Rules

    def index(self, source: str) -> int:
        for i, known in enumerate(self.sources):
            if known.id == source:
                return i
        raise ValueError(f"source {source!r} isn't in the source list")

    def of(self, source: str) -> str:
        return self.content[self.index(source)]

    def supports(self, shown: Shown) -> bool:
        """Step 8: a source supports what it shows while its content is held, and
        once the original is gone, only through a stored excerpt."""
        i = self.index(shown.source)
        return self.content[i] == "held" and (self.readable[i] or shown.excerpt == "yes")


@dataclass(frozen=True)
class Result:
    judgment: bool
    coding: bool
    coding_scope: str  # whole_record, named_part, or none
    about: tuple[str, ...]  # what the developer contributed, for the judgment claim
    groups: tuple[str, ...]  # one for each record, in order, and empty for a dropped choice


def permitted(source: Source) -> bool:
    """Step 1: the developer's access, plus every owner's answers where they're needed."""
    if source.access != "granted":
        return False
    if source.employer == "yes":
        return source.owners_allow == "yes" and source.run_approved == "yes"
    return source.owners_allow in ("not_needed", "yes")


def read(sources: Iterable[Source], rules: Rules = CORRECTED) -> State:
    """Read every source that's allowed. One that isn't is left out as a whole."""
    listed = tuple(sources)
    if len({s.id for s in listed}) != len(listed):
        raise ValueError("two sources share an ID")
    content = tuple("held" if permitted(s) else "not_read" for s in listed)
    return State(listed, content, (True,) * len(listed), frozenset(), frozenset(), rules)


def _with_content(state: State, source: str, content: str) -> State:
    i = state.index(source)
    changed = state.content[:i] + (content,) + state.content[i + 1:]
    return replace(state, content=changed, permission_lost=state.permission_lost | {source})


def find_private(state: State, source: str) -> State:
    """Step 1: someone else's private content turned up in a source that was listed as
    the developer's to share. Everything from the source goes, whichever run took it."""
    if state.of(source) == "not_read":
        raise ValueError(f"source {source!r} was never read, so nothing can turn up in it")
    found = "deleted_when_found" if state.rules.private_content_deleted_when_found else "set_aside"
    return _with_content(state, source, found)


def lose(state: State, source: str, loss: str) -> State:
    """Apply one loss. Content that's already deleted stays deleted."""
    if loss not in LOSSES:
        raise ValueError(f"loss: {loss!r} isn't one of {', '.join(LOSSES)}")
    i = state.index(source)
    if loss == "gone":
        readable = state.readable[:i] + (False,) + state.readable[i + 1:]
        return replace(state, readable=readable, once_gone=state.once_gone | {source})
    if state.content[i] not in ("held", "set_aside"):
        return replace(state, permission_lost=state.permission_lost | {source})
    return _with_content(state, source, "deleted" if loss == "storage_ended" else "set_aside")


def end_run(state: State) -> State:
    """Step 8: content that storage never covered is deleted when the run ends."""
    for source in state.sources:
        if source.storage == "never_granted" and state.of(source.id) in ("held", "set_aside"):
            state = _with_content(state, source.id, "deleted")
    return state


def read_again(state: State, source: str) -> State:
    """The permission was granted again, or the source came back. New choices can use
    it, and the ones it dropped stay dropped."""
    i = state.index(source)
    if not permitted(state.sources[i]):
        raise ValueError(f"source {source!r} can't be read without its permissions")
    return replace(state, content=state.content[:i] + ("held",) + state.content[i + 1:],
                   readable=state.readable[:i] + (True,) + state.readable[i + 1:])


def item_content(state: State, sources: Iterable[str]) -> str:
    """What happens to an excerpt, a note, a copy, or an answer that came from these sources."""
    named = [state.of(s) for s in sources]
    if not named:
        raise ValueError("an item has to name the sources it came from")
    return max(named, key=CONTENT.index)


def judged_from(choice: Choice) -> Iterator[str]:
    """Every source that showed anything used to judge the choice, for it or against it."""
    for record in choice.records:
        yield record.source
        for shown in (*record.signs, *record.commit.signs, *record.writer.shown):
            yield shown.source
    for shown in (*choice.limits, *(s for a in choice.contributions for s in a.shown)):
        yield shown.source


def rests_on_source(state: State, answer: Answer) -> bool:
    """Step 1: an answer rests on what the developer was shown, unless they remember it."""
    if answer.remembered == "yes" or not answer.shown:
        return False
    return answer.remembered == "no" or state.rules.unsaid_basis_is_the_source_shown


def answer_lasts(state: State, answer: Answer) -> bool:
    """Step 8: a part of an answer lapses when everything it rests on is lost."""
    return not rests_on_source(state, answer) or any(state.supports(s) for s in answer.shown)


def dropped(state: State, choice: Choice) -> bool:
    """Step 8: whether a loss takes the whole choice out, for good."""
    if state.rules.lost_permission_drops_choice:
        if any(s in state.permission_lost for s in judged_from(choice)):
            return True
    if not state.rules.lost_limit_drops_choice:
        return False
    against = [*choice.limits]
    for record in choice.records:
        against += [*record.signs, *record.commit.signs]
        if rests_on_source(state, record.writer):
            against += record.writer.shown
    return any(s.source in state.once_gone and s.excerpt == "no" for s in against)


def group(state: State, record: Record) -> str:
    """Step 3: the first group that fits."""
    commit = record.commit
    signs = bool(record.signs or commit.signs)
    says = record.writer.says if answer_lasts(state, record.writer) else "none"
    if state.rules.shared_authorship_needs_named_part and commit.another_person == "yes" and commit.names_developer != "no":
        if says != "wrote_without_agent" or record.named_part != "yes":
            return "unknown"

    disputed = says == "conflicting" or (says == "wrote_without_agent" and signs)
    if commit.names_developer == "no" and says in ("wrote_without_agent", "agent_wrote"):
        disputed = True
    if disputed and record.settled == "no":
        return "unknown_conflict"
    if commit.names_developer == "no" or says == "someone_else":
        return "third_party"
    if commit.names_developer == "unidentified" and says == "none":
        return "unknown_identity"
    if says == "wrote_without_agent":
        return "human_authored"
    if says == "agent_wrote" or signs:
        return "ai_assisted"
    return "unknown"


def _shows_choice(state: State, record: Record) -> bool:
    i = state.index(record.source)
    held = state.content[i] == "held" and record.shows_choice == "yes"
    return held and (state.readable[i] or record.excerpt == "own_part")


def record_supported(state: State, choice: Choice, record: Record) -> bool:
    """Step 8: whether this record still shows the choice. The draft asked only
    whether its source did, so a message could stand in for lost code."""
    if state.rules.support_checked_for_each_record:
        return _shows_choice(state, record)
    return any(_shows_choice(state, r) for r in choice.records if r.source == record.source)


def evaluate(state: State, choice: Choice) -> Result:
    """Step 7: what this choice counts toward."""
    for source in judged_from(choice):
        state.index(source)  # an unlisted source is a mistake, even in a choice that wouldn't count
    if dropped(state, choice):
        return Result(False, False, "none", (), ())
    groups = tuple(group(state, r) for r in choice.records)
    about = tuple(a.says for a in choice.contributions
                  if a.says in ("proposed", "reasoned", "turned_down") and answer_lasts(state, a))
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

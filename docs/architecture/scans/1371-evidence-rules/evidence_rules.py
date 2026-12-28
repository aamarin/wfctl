"""The evidence rules from #1304's procedure, as a check that runs on made-up labels (#1371).

The procedure in `docs/architecture/scans/1304-evaluation.md` is the authority. This
module repeats steps 1, 3, 4, 5, 7, and 8 for one choice, so that every example
can be run and every combination of labels searched. It reads no repository,
transcript, or review host, and imports nothing that could. The caller supplies
each label, such as `other_human_author="yes"`.

Usage: build the `Part`s and one `Choice`, call `read`, apply losses with
`lose`, and call `evaluate`.

Every label is required. A label with a default would let a caller who forgot a
permission have it read as granted. For the same reason, a value outside the
listed ones raises `ValueError` instead of being read as the nearest one.

The caller fills in what the developer said about who wrote what. Nothing here
works it out, and `git blame` or a line history isn't an answer.

`DRAFT` holds the rules as they read at `149cfc0a`, and `CORRECTED` holds the
ones in force. They differ only in the fields of `Rules`, so a test can turn one
correction off and see which example breaks.

Not covered: step 6's periods, step 7's threshold of three, granting a permission
again after a loss, and deleting a limit (known limits 10 and 11).
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, fields
from typing import ClassVar

YES_NO = ("yes", "no")
LOSSES = ("access_withdrawn", "storage_ended", "gone")
"""What can happen to a part after it's read. `storage_ended` covers a withdrawn
storage permission and a storage time that ran out. `gone` covers a source that
expired, was deleted, or can't be read."""

# From least to most strict, so an item from several parts takes the strictest.
CONTENT = ("held", "set_aside", "deleted", "deleted_when_found", "not_read")


@dataclass(frozen=True)
class Rules:
    """One field for each rule a test can turn off."""

    never_permitted_deleted_when_found: bool  # problem 1, steps 1 and 8
    shared_authorship_needs_named_part: bool  # problem 2, step 3
    support_checked_for_each_record: bool  # problem 3, steps 7 and 8
    sign_supports_only_with_its_source: bool  # problem 4, steps 3 and 8
    words_beside_private_part_need_clearing: bool  # step 1, example 6
    held_back_covers_everything: bool  # step 1: code and stored items too, not only words
    coauthor_line_covers_whole_commit: bool  # step 3: the message too, not only the code
    items_name_their_part: bool  # known limit 13, step 1
    unsaid_basis_is_the_source_shown: bool  # known limit 17, step 1
    limits_outlive_their_source: bool  # step 8, unchanged since the draft


DRAFT = Rules(
    never_permitted_deleted_when_found=False,
    shared_authorship_needs_named_part=False,
    support_checked_for_each_record=False,
    sign_supports_only_with_its_source=False,
    words_beside_private_part_need_clearing=False,
    held_back_covers_everything=False,
    coauthor_line_covers_whole_commit=False,
    items_name_their_part=False,
    unsaid_basis_is_the_source_shown=False,
    limits_outlive_their_source=True,
)
CORRECTED = Rules(
    never_permitted_deleted_when_found=True,
    shared_authorship_needs_named_part=True,
    support_checked_for_each_record=True,
    sign_supports_only_with_its_source=True,
    words_beside_private_part_need_clearing=True,
    held_back_covers_everything=False,
    coauthor_line_covers_whole_commit=False,
    items_name_their_part=True,
    unsaid_basis_is_the_source_shown=True,
    limits_outlive_their_source=True,
)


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
class Part(_Labels):
    """Part of a source that has its own owner, such as a client's module."""

    ALLOWED = {
        "owner": ("developer", "employer", "other"), "private": YES_NO,
        "owner_allows": ("yes", "no", "unanswered"), "run_approved": YES_NO,
        "access": ("granted", "never_granted"), "storage": ("granted", "never_granted"),
        "known_before_read": YES_NO,
    }
    id: str
    source: str
    owner: str
    private: str
    owner_allows: str
    run_approved: str
    access: str
    storage: str
    known_before_read: str


BESIDE_PRIVATE_PART = ("no", "cleared", "gives_away", "not_answered")
"""Whether an item came from the same change or session as a never-permitted part,
and what the developer said after reading it. `no` means it came from another one."""


@dataclass(frozen=True, kw_only=True)
class Shown(_Labels):
    """A part that shows something, and whether a stored excerpt shows it too."""

    ALLOWED = {"excerpt": YES_NO, "beside_private_part": BESIDE_PRIVATE_PART}
    part: str
    excerpt: str
    beside_private_part: str


@dataclass(frozen=True, kw_only=True)
class Answer(_Labels):
    """What the developer said, whether they said they remember it, and what they
    were shown when they said it."""

    ALLOWED = {"remembered": ("yes", "no", "not_said")}
    says: str
    remembered: str
    shown: tuple[Shown, ...]


WRITER_ANSWERS = ("none", "wrote_without_agent", "agent_wrote", "someone_else", "conflicting")
CONTRIBUTIONS = ("proposed", "reasoned", "turned_down", "accepted_only", "not_specified")


@dataclass(frozen=True, kw_only=True)
class Commit(_Labels):
    """What a commit says about its authors, which covers its code and its message.
    A review comment or a typed message has an author of its own, so it gets its own
    `Commit`. `signs` holds an agent's coauthor line, and in a commit with another
    human author, every sign of an agent."""

    ALLOWED = {"other_human_author": YES_NO}
    id: str
    other_human_author: str
    signs: tuple[Shown, ...]


@dataclass(frozen=True, kw_only=True)
class Record(_Labels):
    """One place a choice shows up. `author` is `third_party` only when the commit
    doesn't name the developer at all. `named_part` is `yes` when the developer said
    what they wrote themselves in this record, and `no` when they said they wrote
    everything in a commit that names someone else."""

    ALLOWED = {
        "kind": ("code", "words"), "author": ("developer", "third_party", "unidentified"),
        "named_part": YES_NO,
        "settled": ("no", "after_seeing_source", "after_being_told"), "shows_choice": YES_NO,
        "excerpt": ("none", "own_part", "other_part"),
        "beside_private_part": BESIDE_PRIVATE_PART,
    }
    kind: str
    part: str
    commit: Commit
    author: str
    named_part: str
    writer: Answer
    signs: tuple[Shown, ...]
    settled: str
    shows_choice: str  # whether the developer's own part shows it
    excerpt: str
    beside_private_part: str

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.writer.says not in WRITER_ANSWERS:
            raise ValueError(f"Record.writer: {self.writer.says!r} isn't one of {', '.join(WRITER_ANSWERS)}")


@dataclass(frozen=True, kw_only=True)
class Choice(_Labels):
    """One decision about one problem."""

    ALLOWED = {
        "shaping_conflict": YES_NO, "alternative": ("yes", "no", "unknown"),
        "constraint": ("none", "found", "unknown"), "independent": YES_NO,
    }
    records: tuple[Record, ...]
    contributions: tuple[Answer, ...]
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
    """What's left of each part after the read and any losses."""

    parts: tuple[Part, ...]
    content: tuple[str, ...]
    readable: tuple[bool, ...]
    run_over: bool
    rules: Rules

    def index(self, part: str) -> int:
        for i, known in enumerate(self.parts):
            if known.id == part:
                return i
        raise ValueError(f"part {part!r} isn't in the source list")

    def of(self, part: str) -> str:
        return self.content[self.index(part)]

    def supports(self, shown: Shown) -> bool:
        """Step 8: a source supports what it shows while its content is held, and
        once the original is gone, only through a stored excerpt."""
        i = self.index(shown.part)
        if self.rules.held_back_covers_everything and shown.beside_private_part not in ("no", "cleared"):
            return False
        return self.content[i] == "held" and (self.readable[i] or shown.excerpt == "yes")

    def was_seen(self, shown: Shown) -> bool:
        return self.of(shown.part) != "not_read"


@dataclass(frozen=True)
class Result:
    judgment: bool
    coding: bool
    coding_scope: str  # whole_record, named_part, or none
    about: tuple[str, ...]  # what the developer contributed, for the judgment claim
    groups: tuple[str, ...]  # one for each record, in order


def permitted(part: Part) -> bool:
    """Step 1: the developer's access, plus the owner's answers where they're needed."""
    if part.access != "granted":
        return False
    if part.owner == "employer":
        return part.owner_allows == "yes" and part.run_approved == "yes"
    if part.owner == "other" and part.private == "yes":
        return part.owner_allows == "yes"
    return True


def read(parts: Iterable[Part], rules: Rules = CORRECTED) -> State:
    """Read every part that's allowed, and deal with the ones that aren't."""
    listed = tuple(parts)
    if len({p.id for p in listed}) != len(listed):
        raise ValueError("two parts share an ID")
    return State(listed, tuple(_first_content(p, rules) for p in listed), (True,) * len(listed), False, rules)


def _first_content(part: Part, rules: Rules) -> str:
    if permitted(part):
        return "held"
    if part.known_before_read == "yes":
        return "not_read"
    return "deleted_when_found" if rules.never_permitted_deleted_when_found else "set_aside"


def lose(state: State, part: str, loss: str) -> State:
    """Apply one loss. Content that's already deleted stays deleted."""
    if loss not in LOSSES:
        raise ValueError(f"loss: {loss!r} isn't one of {', '.join(LOSSES)}")
    i = state.index(part)
    content, readable = list(state.content), list(state.readable)
    if loss == "gone":
        readable[i] = False
    elif content[i] in ("held", "set_aside"):
        content[i] = "deleted" if loss == "storage_ended" else "set_aside"
    return State(state.parts, tuple(content), tuple(readable), state.run_over, state.rules)


def end_run(state: State) -> State:
    """Step 8: content that storage never covered is deleted when the run ends."""
    content = tuple(
        "deleted" if c in ("held", "set_aside") and p.storage == "never_granted" else c
        for p, c in zip(state.parts, state.content)
    )
    return State(state.parts, content, state.readable, True, state.rules)


def find_in_later_run(state: State, part: Part) -> State:
    """A later run finds a part nobody permitted. An earlier run may have stored it
    without knowing whose it was, and that copy goes too. Records from the same
    change need a new `beside_private_part` label from here on."""
    if permitted(part) or part.known_before_read == "yes":
        raise ValueError(f"part {part.id!r} has to be one that nobody permitted and nobody had listed")
    kept = [(p, c, r) for p, c, r in zip(state.parts, state.content, state.readable) if p.id != part.id]
    kept.append((part, _first_content(part, state.rules), True))
    parts, content, readable = zip(*kept)
    return State(parts, content, readable, False, state.rules)


def item_content(state: State, parts: Iterable[str]) -> str:
    """What happens to an excerpt, a note, a copy, or an answer that came from these
    parts. The draft listed only the whole source, so an item followed whatever was
    left of it."""
    named = [state.index(p) for p in parts]
    if not named:
        raise ValueError("an item has to name the parts it came from")
    if state.rules.items_name_their_part:
        return max((state.content[i] for i in named), key=CONTENT.index)
    sources = {state.parts[i].source for i in named}
    whole = [c for p, c in zip(state.parts, state.content) if p.source in sources]
    return min(whole, key=CONTENT.index)


def record_content(state: State, record: Record) -> str:
    """What happens to a record, including one found beside never-permitted content."""
    rules = state.rules
    if rules.words_beside_private_part_need_clearing and (record.kind == "words" or rules.held_back_covers_everything):
        if record.beside_private_part == "gives_away":
            return "deleted_when_found"
        if record.beside_private_part == "not_answered":
            held_back = "deleted" if state.run_over else "set_aside"
            return max(held_back, state.of(record.part), key=CONTENT.index)
    return state.of(record.part)


def answer_lasts(state: State, answer: Answer) -> bool:
    """Step 8: an answer lapses when everything it rests on is lost. Memory isn't lost."""
    if answer.remembered == "yes" or not answer.shown:
        return True
    if answer.remembered == "not_said" and not state.rules.unsaid_basis_is_the_source_shown:
        return True
    return any(state.supports(s) for s in answer.shown)


def group(state: State, record: Record) -> str:
    """Step 3: the first group that fits."""
    rules = state.rules
    from_commit = rules.coauthor_line_covers_whole_commit or record.kind == "code"
    shared = from_commit and record.commit.other_human_author == "yes" and record.author != "third_party"
    signs = [s for s in record.signs + (record.commit.signs if from_commit else ()) if state.was_seen(s)]
    live_signs = [s for s in signs if state.supports(s)]
    against = signs if rules.limits_outlive_their_source else live_signs
    for_ai = live_signs if rules.sign_supports_only_with_its_source else against
    says = record.writer.says if answer_lasts(state, record.writer) else "none"
    if record.writer.says == "conflicting":
        says = "conflicting"

    # Checked first, so what's left has the developer as its only human author.
    if rules.shared_authorship_needs_named_part and shared:
        if says != "wrote_without_agent" or record.named_part != "yes":
            return "unknown"

    # An answer given after seeing the sign's source rests on that source.
    settled = record.settled == "after_being_told" or (
        record.settled == "after_seeing_source" and all(state.supports(s) for s in signs))
    disputed = says == "conflicting" or (says == "wrote_without_agent" and bool(against))
    if record.author == "third_party" and says in ("wrote_without_agent", "agent_wrote"):
        disputed = True
    if disputed and not settled:
        return "unknown_conflict"
    if record.author == "third_party" or says == "someone_else":
        return "third_party"
    if record.author == "unidentified" and says == "none":
        return "unknown_identity"
    if says == "wrote_without_agent":
        return "human_authored"
    if says == "agent_wrote" or for_ai:
        return "ai_assisted"
    return "unknown"


def _shows_choice(state: State, record: Record) -> bool:
    i = state.index(record.part)
    held = record_content(state, record) == "held" and record.shows_choice == "yes"
    return held and (state.readable[i] or record.excerpt == "own_part")


def record_supported(state: State, choice: Choice, record: Record) -> bool:
    """Step 8: whether this record still shows the choice. The draft asked only
    whether its source did, so a message could stand in for lost code."""
    if state.rules.support_checked_for_each_record:
        return _shows_choice(state, record)
    return any(_shows_choice(state, r) for r in choice.records if r.part == record.part)


def evaluate(state: State, choice: Choice) -> Result:
    """Step 7: what this choice counts toward."""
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
        scope = "whole_record" if any(r.commit.other_human_author == "no" for r in own_code) else "named_part"
    return Result(judgment, bool(own_code), scope, about if judgment else (), groups)

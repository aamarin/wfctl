"""The evidence rules for #1305's first evaluation, run on made-up labels (#1371).

#1304 corrected its rules one at a time, and every correction broke another rule.
#1371 then corrected them together, and its independent checks kept finding cases
where the rules tried to save evidence: after a loss, when the evidence disagreed
about who wrote it, or in projects other people wrote in. In the first evaluation, a
loss discards the run, a disagreement leaves the work out, and a project counts only if
nobody else wrote in it and no AI helped with it before the cutoff. These tests run every rule together, and run the
draft beside them so that a check that can't fail shows up. No test reads a real history.
"""
from __future__ import annotations

import ast
import importlib.util
import itertools
import sys
from collections.abc import Callable, Iterator
from dataclasses import fields, replace
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

SCANS = Path(__file__).resolve().parent.parent / "docs" / "architecture" / "scans"
SCRIPT = SCANS / "1371-evidence-rules" / "evidence_rules.py"
PROCEDURE = SCANS / "1304-evaluation.md"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("evidence_rules", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["evidence_rules"] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    return module


er = _load()

# The examples' defaults live here and not in the script, where a caller who
# forgot a permission would get them without noticing.


def source(id: str = "project", **labels: str) -> Any:
    base = dict(kind="project", owner="developer", others="none", permission="granted", copied="complete",
                ai_help="none", family=id)
    return er.Source(id=id, **{**base, **labels})


def change(dated: str = "before", agent: str = "none", id: str = "change", source: str = "project") -> Any:
    return er.Change(id=id, source=source, dated=dated, agent=agent)


ALONE, WITH_AGENT, WITH_BOT = change(), change(agent="ai"), change(agent="bot")


def record(kind: str = "code", **labels: Any) -> Any:
    base: dict[str, Any] = dict(change=ALONE, answer="wrote_it", disputed="no", shows_choice="yes")
    return er.Record(kind=kind, **{**base, **labels})


def choice(*records: Any, **labels: Any) -> Any:
    base: dict[str, Any] = dict(contributions=("proposed",), shaping_conflict="no", alternative="yes", constraint="none",
                                independent="yes")
    return er.Choice(records=records, **{**base, **labels})


PROJECT, OTHER = source(), source("other")
SOURCES = (PROJECT, OTHER)
WITH_COLLEAGUE = (source(others="someone"), OTHER)
COMMENT = record("words")
ENDED, LOST, PRIVATE = (((reason, "project"),) for reason in ("permission_ended", "evidence_lost", "private_found"))

# Each example: its choice, what happens in order, the judgment and coding results,
# and what's left of the project's evidence, as issue #1371 lists them.
Example = tuple[Any, tuple, bool, bool, str]
EXAMPLES: dict[str, Example] = {
    "1a": (choice(record()), PRIVATE, False, False, "deleted"),
    "1b": (choice(record()), ENDED, False, False, "deleted"),
    "2a": (choice(record(answer="none")), (), False, False, "not_read"),
    "2b": (choice(record()), (), False, False, "not_read"),
    "3a": (choice(record(), COMMENT), LOST, False, False, "deleted"),
    "3b": (choice(record(), COMMENT), LOST, False, False, "deleted"),
    "4a": (choice(record(change=WITH_AGENT, answer="none")), ENDED, False, False, "deleted"),
    "4b": (choice(record(change=WITH_AGENT, answer="did_not")), ENDED, False, False, "deleted"),
    "4c": (choice(record(change=WITH_AGENT)), ENDED, False, False, "deleted"),
    "5": (choice(record(change=WITH_AGENT)), PRIVATE, False, False, "deleted"),
    "6": (choice(record(), COMMENT), PRIVATE, False, False, "deleted"),
    "7": (choice(record()), LOST, False, False, "not_read"),
    "8": (choice(record(change=WITH_AGENT, answer="none")), ENDED, False, False, "not_read"),
    "9": (choice(record(change=WITH_AGENT, answer="none"), record("words", change=WITH_AGENT, answer="none")),
          (*LOST, *ENDED), False, False, "deleted"),
    "10": (choice(record(change=WITH_AGENT)), (*PRIVATE, *LOST, *ENDED), False, False, "not_read"),
}
NAMES_A_COLLEAGUE = {"2a", "2b", "7", "8", "10"}
"""The examples whose commit names a human coauthor, so the project is never read."""

# Examples #1371 doesn't list. Each settles a point its examples leave open.
ADDED: dict[str, Example] = {
    "nothing happens": (choice(record(), COMMENT), (), True, True, "held"),
    "the message shows it, and the code doesn't": (choice(record(shows_choice="no"), COMMENT), (), True, False, "held"),
    "a permission ends for a project the choice never used": (
        choice(record()), (("permission_ended", "other"),), False, False, "deleted"),
    "client material or another person's comment turns up": (
        choice(record()), (("out_of_scope_found", "other"),), False, False, "deleted"),
    "someone asks for one item to be deleted": (choice(record()), (("deletion_asked", "project"),), False, False, "deleted"),
    "the developer stops the run": (choice(record()), (("stopped", "project"),), False, False, "deleted"),
    "a sign of an agent, and the developer says there was none": (choice(record(change=WITH_AGENT)), (), False, False, "held"),
    "an agent wrote it before the cutoff": (choice(record(change=WITH_AGENT, answer="did_not")), (), False, False, "held"),
    "a bot worked on it, and the developer says there was none": (choice(record(change=WITH_BOT)), (), False, False, "held"),
    "a bot wrote it": (choice(record(change=WITH_BOT, answer="did_not")), (), False, False, "held"),
    "an agent wrote only the message": (
        choice(record(change=WITH_AGENT), record("words", change=WITH_AGENT, answer="did_not")), (), False, False, "held"),
    "a message says the code came from a tutorial": (choice(record(disputed="yes")), (), False, False, "held"),
    "copied code, and the developer wrote only the message": (choice(record(answer="did_not"), COMMENT), (), True, False, "held"),
    "only the copied code shows it": (
        choice(record(shows_choice="no"), record(answer="did_not")), (), False, False, "held"),
    "two answers about who wrote it": (choice(record(answer="conflicting")), (), False, False, "held"),
    "from the cutoff or later": (choice(record(change=change("on_or_after"))), (), False, False, "held"),
    "no date to compare, or a wrong one": (choice(record(change=change("unknown"))), (), False, False, "held"),
}


def after(events: tuple = (), rules: Any = None, sources: tuple = SOURCES) -> Any:
    state = er.start(sources, earlier=None, rules=rules or er.CORRECTED)
    for reason, where in events:
        state = er.discard(state, reason, where, deleted=True)
    return state


def differences(name: str, rules: Any) -> list[str]:
    """What an example gives that differs from its listed result."""
    chosen, events, judgment, coding, evidence = {**EXAMPLES, **ADDED}[name]
    state = after(events, rules, WITH_COLLEAGUE if name in NAMES_A_COLLEAGUE else SOURCES)
    result = er.evaluate(state, chosen)
    found = [f"judgment {result.judgment}"] * (result.judgment != judgment)
    found += [f"coding {result.coding}"] * (result.coding != coding)
    return found + [f"evidence {state.of('project')}"] * (state.of("project") != evidence)


@pytest.mark.parametrize("name", [*EXAMPLES, *ADDED])
def test_each_example_gives_its_listed_result(name: str) -> None:
    """The examples are the agreed behavior. A failure names what came out instead."""
    assert differences(name, er.CORRECTED) == []


def test_the_draft_gets_the_four_reported_problems_wrong() -> None:
    """The check has to be able to fail. #1304's scripts passed the wording that held
    these four problems, because they tested only what their author thought of."""
    assert after(EXAMPLES["1a"][1], er.DRAFT).of("project") == "set_aside"  # problem 1 is about the content
    # Problem 2: the draft credits a shared commit to a developer who says they used no agent.
    assert er.evaluate(after(rules=er.DRAFT, sources=WITH_COLLEAGUE), choice(record())).coding
    # Problem 3: the message is still there, so it stands in for code that doesn't show the choice.
    assert er.evaluate(after(rules=er.DRAFT), choice(record(shows_choice="no"), COMMENT)).coding
    # Problem 4: nobody says who wrote it, and the sign alone makes it count.
    assert er.evaluate(after(rules=er.DRAFT), EXAMPLES["4a"][0]).judgment
    assert not er.evaluate(after(rules=er.DRAFT), choice(record(answer="none"))).judgment


@pytest.mark.parametrize("name", ["4a", "4b"])
def test_agent_work_doesnt_count_even_before_the_loss(name: str) -> None:
    """The maintainer changed these from Yes to No for judgment. The first evaluation
    reads only work from before 2023, in projects no AI helped with, so an agent's work never counts."""
    assert not er.evaluate(after(), EXAMPLES[name][0]).judgment


def test_only_a_complete_permitted_solo_project_is_read() -> None:
    """Every combination of a source's labels. A project that misses any condition is
    left out whole. The last check found that nobody could tell whether a person who
    only commented had to agree, so a project with anyone else's work isn't read."""
    read = set()
    for labels in itertools.product(*er.Source.ALLOWED.values()):
        state = after(sources=(source(**dict(zip(er.Source.ALLOWED, labels))),))
        if state.of("project") == "held":
            read.add(labels)
        else:
            assert not er.evaluate(state, choice(record())).judgment
    assert read == {("project", "developer", "none", "granted", "complete", "none")}


IN_OTHER = choice(record(change=change(source="other")))


@pytest.mark.parametrize("answer", ["helped", "not_sure"])
def test_a_project_that_ai_may_have_helped_with_isnt_read(answer: str) -> None:
    """The sixth check found that the rules asked about AI one piece at a time, so help
    nobody was asked about could stay hidden. No other project is affected."""
    state = after(sources=(source(ai_help=answer), OTHER))
    assert state.of("project") == "not_read"
    assert not er.evaluate(state, choice(record())).judgment
    assert er.evaluate(state, IN_OTHER).coding


@pytest.mark.parametrize("marked", [change(dated, "ai", id="marked") for dated in er.Change.ALLOWED["dated"]])
def test_ai_help_found_during_the_run_leaves_out_the_whole_project(marked: Any) -> None:
    """The sixth check's case was an agent's commit from 2022, merged in 2023. The date
    left out that change, and the project's other work still counted."""
    state = after((("ai_help_found", "project"),))
    assert state.run == "open"
    assert not er.evaluate(state, choice(record(), record(change=marked))).judgment
    assert not er.evaluate(state, choice(record())).judgment
    assert er.evaluate(state, IN_OTHER).coding


@pytest.mark.parametrize("clean", ["project", "fork"])
@pytest.mark.parametrize("where", ["project", "fork"])
@pytest.mark.parametrize("dated, agent, counts", [
    ("before", "ai", False), ("unknown", "ai", False), ("on_or_after", "ai", True),
    ("before", "bot", True), ("unknown", "bot", True)])
def test_an_ai_sign_on_one_change_leaves_out_its_project(dated: str, agent: str, counts: bool, where: str, clean: str) -> None:
    """The code review found that one label covered AI and other bots. A choice still
    counted through a clean change when another one, from before the cutoff, was AI's.
    A bot leaves out only its own change, and so does a date after the cutoff. The clean
    change is tried in the fork too. A project's ID is also its family's name here, so a
    script that confused the two passed while the clean change was always in the project."""
    marked = record(change=change(dated, agent, id="marked", source=where))
    state = after(sources=(PROJECT, FORK, OTHER))
    assert er.evaluate(state, choice(record(change=change(source=clean)), marked)).coding is counts
    assert er.evaluate(state, choice(record(change=change(source="other", id="clean")), marked)).coding


FORK = source("fork", family="project")
IN_FORK = choice(record(change=change(source="fork")))


@pytest.mark.parametrize("where", ["project", "fork"])
def test_ai_help_found_during_the_run_leaves_out_every_fork(where: str) -> None:
    """The security review found AI help in a project, and the same work still counted
    through its fork. Step 6 leaves out both, whichever one the sign is in."""
    state = after((("ai_help_found", where),), sources=(PROJECT, FORK, OTHER))
    assert not er.evaluate(state, choice(record())).judgment
    assert not er.evaluate(state, IN_FORK).judgment
    assert er.evaluate(state, IN_OTHER).coding


@pytest.mark.parametrize("labels", [dict(ai_help="not_sure"), dict(copied="incomplete"), dict(others="someone")])
def test_a_project_and_its_forks_are_left_out_together(labels: dict[str, str]) -> None:
    """Step 1 takes them on or off the list together, so a fork can't bring back a
    project that was left out."""
    for listed in ((source(**labels), FORK), (PROJECT, replace(FORK, **labels))):
        state = after(sources=(*listed, OTHER))
        assert (state.of("project"), state.of("fork"), state.of("other")) == ("not_read", "not_read", "held")
    assert set(after(sources=(PROJECT, FORK)).evidence) == {"held"}


def test_ai_help_found_after_the_run_ends_its_results() -> None:
    """Remembering it a week later can't leave the skill in use, even if the project it
    was in gave only one of the choices."""
    found = er.discard(er.finish(after(), deleted=True), "ai_help_found", "project", deleted=True)
    assert found.run == "discarded" and not found.kept
    assert not er.evaluate(found, IN_OTHER).judgment


def test_work_found_not_to_count_after_the_run_ends_its_results() -> None:
    """The last check found that the same discovery removed a choice during the run and
    did nothing a week later, so wrong credit could stay in the skill."""
    done = er.finish(after(), deleted=True)
    assert er.evaluate(done, choice(record())).judgment
    learned_later = er.discard(done, "wrongly_counted", "project", deleted=True)
    assert learned_later.run == "discarded" and not learned_later.kept
    assert not er.evaluate(learned_later, choice(record())).judgment


def test_a_choice_found_wrong_during_the_run_has_to_be_relabelled() -> None:
    """The code review reported a wrong choice during a run, and it still counted,
    because the script changed nothing and didn't say so. Only the choice's labels can
    take it out, and the run goes on."""
    with pytest.raises(ValueError, match="correct the choice's labels"):
        er.discard(after(), "wrongly_counted", "project", deleted=True)
    assert not er.evaluate(after(), choice(record(disputed="yes"))).judgment


def test_finishing_leaves_only_the_report_and_the_skill() -> None:
    """The maintainer asked for temporary evidence to go when the run completes, so
    that nothing waits on the machine for a later command."""
    done = er.finish(after(), deleted=True)
    assert done.kept and set(done.evidence) == {"deleted"}
    assert er.evaluate(done, choice(record())).judgment  # the results stand
    assert not after().kept


def test_a_failed_final_deletion_discards_the_run() -> None:
    """The fourth check found two results here: the approved report was kept or
    deleted once the deletion was fixed. A failure that looked like success would
    also leave evidence nobody knows about."""
    stuck = er.finish(after(), deleted=False)
    assert stuck.run == "interrupted" and not stuck.kept and set(stuck.evidence) == {"left_behind"}
    assert not er.evaluate(stuck, choice(record())).judgment
    with pytest.raises(ValueError, match="no evidence can be read"):
        er.start(SOURCES, earlier=stuck)
    fixed = er.clean_up(stuck, deleted=True)
    assert fixed.run == "discarded" and not fixed.kept and set(fixed.evidence) == {"deleted"}
    failed = er.discard(after(), "private_found", "project", deleted=False)
    assert failed.run == "interrupted" and failed.reasons == {"private_found"}
    assert er.clean_up(failed, deleted=False) == failed


DELETIONS: dict[str, Callable[[Any, bool], Any]] = {
    "clean_up": lambda s, worked: er.clean_up(s, deleted=worked), "finish": lambda s, worked: er.finish(s, deleted=worked),
    **{reason: (lambda s, worked, reason=reason: er.discard(s, reason, "project", deleted=worked)) for reason in er.REASONS}}
"""Every call that reports how a deletion went."""


def orders_that_ignore_a_failure(rules: Any) -> tuple[list[tuple], int]:
    """Every order of up to three events that goes on after a deletion failed, and how
    many orders had one."""
    ignored, tried = [], 0
    for seq in itertools.chain.from_iterable(
            itertools.product([("crash", None), *itertools.product(DELETIONS, (True, False))], repeat=n) for n in (1, 2, 3)):
        state, failed, stuck = er.start(SOURCES, earlier=None, rules=rules), False, False
        try:
            for name, worked in seq:
                state = er.crash(state) if name == "crash" else DELETIONS[name](state, worked)
                failed, stuck = failed or worked is False, worked is False or (stuck and worked is None)
        except ValueError:
            if worked:  # such as finishing twice. A failed deletion is never refused.
                continue
            stuck = failed = True
        if not failed:
            continue
        tried += 1
        # A later deletion that worked may end the run, and nothing brings its results back.
        over = {"interrupted"} if stuck else {"interrupted", "discarded"}
        left = {"left_behind"} if state.run == "interrupted" else {"deleted"}
        fixed = er.clean_up(state, deleted=True)
        if state.run not in over or set(state.evidence) != left or (fixed.run, set(fixed.evidence)) != ("discarded", {"deleted"}):
            ignored.append(seq)
    return ignored, tried


def test_a_failed_deletion_stops_everything_in_every_order() -> None:
    """Two security reviewers reported a failed deletion after a run was discarded, and
    the script still said that everything was deleted and let a new run start. Two earlier
    fixes had made the caller say how a deletion went, and no test tried one that failed
    in every state."""
    ignored, tried = orders_that_ignore_a_failure(er.CORRECTED)
    assert tried > 5000
    assert ignored == []
    off, _ = orders_that_ignore_a_failure(replace(er.CORRECTED, failed_deletion_discards_the_run=False))
    assert off  # the sweep can fail


@pytest.mark.parametrize("name", DELETIONS)
@pytest.mark.parametrize("was", ["open", "finished", "interrupted", "discarded"])
def test_a_failed_deletion_blocks_a_new_run_until_one_works(was: str, name: str) -> None:
    """Step 8: nothing from the run is used, and no other run starts until everything is
    deleted. That holds whichever call reports the failure, and whatever the run was."""
    before = {"open": after(), "finished": er.finish(after(), deleted=True), "interrupted": er.crash(after()),
              "discarded": after(PRIVATE)}[was]
    stuck = DELETIONS[name](before, False)
    assert not stuck.kept and not er.evaluate(stuck, choice(record())).judgment
    with pytest.raises(ValueError, match="no evidence can be read"):
        er.start(SOURCES, earlier=stuck)
    assert er.start(SOURCES, earlier=er.clean_up(stuck, deleted=True)).run == "open"


def test_after_a_crash_the_next_start_cleans_up_before_it_reads() -> None:
    """The one exception to cleaning up at once."""
    left = er.crash(after())
    assert set(left.evidence) == {"left_behind"} and not left.kept
    assert not er.evaluate(left, choice(record())).judgment
    with pytest.raises(ValueError, match="no evidence can be read"):
        er.start(SOURCES, earlier=left)
    clean = er.clean_up(left, deleted=True)
    assert set(clean.evidence) == {"deleted"} and not clean.kept
    assert er.start(SOURCES, earlier=clean).run == "open"


def test_a_new_run_keeps_nothing_from_the_one_before() -> None:
    """Known limit 24. The only sign of an agent was in a project that's now off the
    list, and no list of dropped choices is carried over. Only the developer's own
    answer keeps the commit from counting."""
    first = after(ENDED)
    second = er.start((PROJECT,), earlier=first)
    assert second.reasons == frozenset()
    assert er.evaluate(second, choice(record())).coding
    assert not er.evaluate(second, choice(record(change=WITH_AGENT, answer="did_not"))).judgment


def test_a_coding_claim_covers_only_the_developers_piece() -> None:
    """A commit can hold copied code beside the developer's. None of the copy is credited to them."""
    mine, copied = record(), record(answer="did_not")
    assert er.evaluate(after(), choice(mine, copied, COMMENT)).covers == (mine,)


# #1304's results table, rebuilt from its report since its scripts are gone. The last
# column says which results the maintainer gave up on 2026-12-28.
MARKED = dict(change=WITH_AGENT, answer="did_not")
FINDING_3 = [
    ("no sign, wrote it, proposed", choice(record()), True, True, ""),
    ("wrote it, not asked about shaping", choice(record(), contributions=()), False, False, ""),
    ("marked, agent wrote it, proposed", choice(record(**MARKED)), False, False, "was Yes for judgment"),
    ("marked, only accepted", choice(record(**MARKED), contributions=("accepted_only",)), False, False, ""),
    ("marked, and the agent went first", choice(record(**MARKED), shaping_conflict="yes"), False, False, ""),
    ("marked, turned down the queue", choice(record(**MARKED), contributions=("reasoned",)), False, False,
     "was Yes for judgment"),
    ("marked, says they wrote it", choice(record(change=WITH_AGENT)), False, False, ""),
    ("marked, then corrected", choice(record(change=WITH_AGENT)), False, False, "was Yes for both"),
    ("can't remember who wrote it", choice(record(answer="none")), False, False, ""),
    ("two answers about shaping", choice(record(), shaping_conflict="yes"), False, False, ""),
    ("words and the code they led to", choice(record("words", change=WITH_AGENT), record(**MARKED), shaping_conflict="yes"),
     False, False, ""),
    ("words: a correction, with a reason", choice(record("words"), contributions=("reasoned",)), True, False, ""),
    ("words: a review comment an agent drafted", choice(record("words", change=WITH_AGENT)), False, False, ""),
    ("words: go ahead", choice(record("words"), contributions=("accepted_only",)), False, False, ""),
    ("marked, unidentified address", choice(record(change=WITH_AGENT, answer="none")), False, False, ""),
    ("their old address, which they listed", choice(record()), True, True, ""),
    ("a third party's commit", choice(record(answer="did_not")), False, False, ""),
    ("a third party's commit, their own agent", choice(record(**MARKED)), False, False, ""),
]


@pytest.mark.parametrize("case", FINDING_3, ids=[c[0] for c in FINDING_3])
def test_finding_3s_results_change_only_where_the_maintainer_agreed(case: tuple) -> None:
    """Every change goes from Yes to No, so none credits the developer with more than before."""
    _, chosen, judgment, coding, given_up = case
    result = er.evaluate(after(), chosen)
    assert (result.judgment, result.coding) == (judgment, coding)
    assert not (given_up and judgment)


def test_a_judgment_claim_covers_only_what_the_developer_did() -> None:
    """Giving a reason for someone else's published solution isn't a claim that they came up with it."""
    assert er.evaluate(after(), choice(record(), contributions=("reasoned",))).about == ("reasoned",)


def test_finding_6s_six_problems_stay_fixed() -> None:
    """The six defects two earlier reviews found, in the order the report lists them."""
    def read(**labels: str) -> str:
        return after(sources=(source(**labels),)).of("project")

    assert read(owner="client_or_employer") == "not_read"  # 1. an employer's public repository
    lost = after(ENDED)
    assert er.evaluate(lost, choice(record())).about == ()  # 2. no answer outlives its source
    assert not er.evaluate(lost, choice(record(change=WITH_AGENT))).judgment  # 3. a lost sign doesn't free the choice
    assert read(others="someone") == "not_read"  # 4. someone else's answers are missing
    assert not er.evaluate(after(), choice(record(shows_choice="no"))).judgment  # 5. evidence for another choice
    assert read(owner="client_or_employer", permission="granted") == "not_read"  # 6. no approval opens an employer's


@pytest.mark.parametrize("other", ["proposed", "reasoned"])
def test_contributions_that_disagree_are_refused(other: str) -> None:
    """Following advice "with no reason of their own" can't be true of someone who
    proposed the solution or gave a reason. Step 4 says that such answers count toward
    nothing, and the code review found that they counted."""
    both = (other, "accepted_only")
    with pytest.raises(ValueError, match="shaping_conflict"):
        choice(record(), contributions=both)
    assert not er.evaluate(after(), choice(record(), contributions=both, shaping_conflict="yes")).judgment


def test_a_yes_that_doesnt_say_what_they_contributed_counts_for_nothing() -> None:
    """The code review removed this rule from step 4, and every test still passed."""
    assert not er.evaluate(after(), choice(record(), contributions=("not_specified",))).judgment


@pytest.mark.parametrize("labels", [dict(alternative="no"), dict(alternative="unknown"), dict(constraint="found"),
                                    dict(constraint="unknown"), dict(independent="no")])
def test_another_explanation_stops_a_choice_from_counting(labels: dict[str, str]) -> None:
    """Step 5 doesn't change, and an unknown constraint isn't the same as none."""
    assert not er.evaluate(after(), choice(record(), **labels)).judgment


# The sweep, over every order of up to two events and every combination of a record's labels.
Event = Callable[[Any], Any]
EVENTS: dict[tuple[str, str], Event] = {
    (reason, where): (lambda s, reason=reason, where=where: er.discard(s, reason, where, deleted=True))
    for reason in er.REASONS if reason != "wrongly_counted" for where in ("project", "other")}
EVENTS["crash", ""] = lambda s: er.crash(s)
SEQUENCES: list[tuple] = [(), *((e,) for e in EVENTS), *itertools.permutations(EVENTS, 2)]
NEVER_PERMITTED = {"private_found", "out_of_scope_found"}


def sweep_choices() -> Iterator[Any]:
    """The code and its message share one commit, so its date and any agent cover both."""
    answers = er.Record.ALLOWED["answer"]
    words = [None, *itertools.product(answers, ("no", "yes"), ("no", "yes"))]
    for dated, agent, answer, disputed, shows, message in itertools.product(
            er.Change.ALLOWED["dated"], er.Change.ALLOWED["agent"], answers, ("no", "yes"), ("no", "yes"), words):
        both = change(dated, agent)
        code = record(change=both, answer=answer, disputed=disputed, shows_choice=shows)
        if message is None:
            yield choice(code)
        else:
            said, doubted, visible = message
            yield choice(code, record("words", change=both, answer=said, disputed=doubted, shows_choice=visible))


def surely_theirs(one: Any) -> bool:
    """Whether a piece may count, from the raw labels and without the script's own rules."""
    return ((one.change.dated, one.change.agent, one.answer, one.disputed, one.shows_choice)
            == ("before", "none", "wrote_it", "no", "yes"))


def broken_statements(rules: Any, every: int = 1) -> tuple[dict[int, int], set[bool]]:
    """How many combinations break each of the issue's seven statements, and the
    judgment results that came up. `every` skips choices, for rules that are broken on
    purpose, where one combination is enough."""
    broken = dict.fromkeys(range(1, 8), 0)

    def run(seq: tuple) -> Any:
        state = er.start(SOURCES, earlier=None, rules=rules)
        for event in seq:
            state = EVENTS[event](state)
        return state

    states = {seq: run(seq) for seq in SEQUENCES}
    for seq, state in states.items():
        reasons = {reason for reason, _ in seq}
        broken[1] += bool(reasons & NEVER_PERMITTED) and set(state.evidence) != {"deleted"}
        if len(seq) == 2:
            broken[5] += er.clean_up(state, deleted=True).evidence != er.clean_up(states[seq[::-1]], deleted=True).evidence
        # Evidence is on the machine only in an open run, or after a crash until the next start.
        # Finding AI help takes out a project and doesn't end the run.
        broken[6] += bool(reasons - {"ai_help_found"}) and set(er.clean_up(state, deleted=True).evidence) != {"deleted"}
        broken[6] += "left_behind" in state.evidence and "crash" not in reasons
    broken[6] += set(er.finish(states[()], deleted=True).evidence) != {"deleted"}

    # A result depends only on the run and what's left, so each kind of state is evaluated once.
    kind = {seq: (s.run, s.evidence, tuple(one.ai_help for one in s.sources)) for seq, s in states.items()}
    kinds = {kind[seq]: s for seq, s in states.items()}
    # A copy that failed is a loss too, so the same choice is judged with part of its project missing.
    incomplete = er.start((replace(PROJECT, copied="incomplete"), OTHER), earlier=None, rules=rules)
    not_solo = er.start(WITH_COLLEAGUE, earlier=None, rules=rules)
    ai_helped = er.start((source(ai_help="helped"), OTHER), earlier=None, rules=rules)
    ai_found = {kind[seq] for seq in states if ("ai_help_found", "project") in seq}
    ended = {kind[seq] for seq in states if "permission_ended" in {reason for reason, _ in seq}}
    steps = {(kind[seq[:-1]], kind[seq]) for seq in states if seq}
    swapped = {(kind[seq], kind[seq[::-1]]) for seq in states if len(seq) == 2}
    seen: set[bool] = set()
    for chosen in itertools.islice(sweep_choices(), None, None, every):
        results = {key: er.evaluate(s, chosen) for key, s in kinds.items()}
        counts = {key: (r.judgment, r.coding) for key, r in results.items()}
        seen |= {judgment for judgment, _ in counts.values()}
        broken[2] += any(any(counts[key]) for key in ended)
        broken[3] += any(n and not b for before, now in steps for n, b in zip(counts[now], counts[before]))
        broken[3] += er.evaluate(incomplete, chosen).judgment
        broken[4] += any(c for _, c in counts.values()) and not any(surely_theirs(r) for r in chosen.records if r.kind == "code")
        broken[5] += any(counts[one] != counts[other] for one, other in swapped)
        broken[7] += any(j for j, _ in counts.values()) and not any(map(surely_theirs, chosen.records))
        broken[7] += er.evaluate(not_solo, chosen).judgment or er.evaluate(ai_helped, chosen).judgment
        broken[7] += any(any(counts[key]) for key in ai_found)
    return broken, seen


def test_the_seven_statements_hold_for_every_combination() -> None:
    """The examples check the cases someone thought of. This searches the rest. It
    covers one run, since a new one starts from nothing (known limit 24)."""
    broken, seen = broken_statements(er.CORRECTED)
    assert broken == dict.fromkeys(range(1, 8), 0)
    assert seen == {True, False}


def test_the_sweep_can_fail(monkeypatch: pytest.MonkeyPatch) -> None:
    """A sweep that passes whatever the rules are proves nothing."""
    draft, _ = broken_statements(er.DRAFT, every=7)
    assert all(draft[n] for n in (1, 2, 3, 4, 6, 7))
    real_discard = er.discard

    def last_one_wins(state: Any, reason: str, where: str, **how: Any) -> Any:
        lost = real_discard(state, reason, where, **how)
        return replace(lost, run="open", evidence=("held", "held")) if reason == "stopped" else lost

    monkeypatch.setattr(er, "discard", last_one_wins)
    reordered, _ = broken_statements(er.CORRECTED, every=7)
    assert reordered[5]


@pytest.mark.parametrize("rule", [f.name for f in fields(er.Rules)])
def test_turning_off_any_one_rule_breaks_something(rule: str) -> None:
    """A rule nothing depends on could be lost without a test failing."""
    broken = replace(er.CORRECTED, **{rule: False})
    read = {"out_of_scope_left_out": source(kind="transcript"), "incomplete_left_out": source(copied="incomplete"),
            "solo_projects_only": source(others="someone"), "ai_help_leaves_out_the_project": source(ai_help="not_sure")}
    if rule in read:
        assert er.start((read[rule],), earlier=None, rules=broken).of("project") == "held"
        assert er.start((read[rule],), earlier=None).of("project") == "not_read"
    elif rule == "temporary_evidence_deleted_at_finish":
        assert er.finish(er.start(SOURCES, earlier=None, rules=broken), deleted=True).of("project") == "held"
    elif rule == "failed_deletion_discards_the_run":
        assert er.finish(er.start(SOURCES, earlier=None, rules=broken), deleted=False).kept
        assert not er.finish(er.start(SOURCES, earlier=None), deleted=False).kept
    elif rule == "wrong_credit_ends_a_finished_run":
        assert er.discard(er.finish(er.start(SOURCES, earlier=None, rules=broken), deleted=True), "wrongly_counted", "project", deleted=True).kept
    else:
        assert [n for n in {**EXAMPLES, **ADDED} if differences(n, broken) and not differences(n, er.CORRECTED)]


YES = {"Yes": True, "No": False}


def table_rows(header: list[str]) -> list[list[str]]:
    """The rows under one header in the procedure, up to the first line that isn't a row."""
    lines = [[c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
             for line in PROCEDURE.read_text().splitlines()]
    assert lines.count(header) == 1, f"the procedure needs one table with the columns {header}"
    return list(itertools.takewhile(bool, lines[lines.index(header) + 2:]))


COUNT_HEADER = ["What shows the choice", "Judgment", "Coding"]
SHOWS = {"The developer's own code": [record()],
         "The developer's own words, such as a commit message or a review comment": [COMMENT],
         "Only something that isn't the developer's own": [
             record(k, **labels) for k in ("code", "words") for labels in (
                 dict(answer="did_not"), dict(disputed="yes"), dict(change=WITH_AGENT), dict(change=WITH_BOT))]}


def test_the_procedures_counting_table_matches_the_script() -> None:
    """Two copies of a rule drift. The table is what a person follows, and the script is what a tool can check itself against."""
    rows = {shows: (YES[judgment], YES[coding]) for shows, judgment, coding in table_rows(COUNT_HEADER)}
    assert set(rows) == set(SHOWS)
    for shows, records in SHOWS.items():
        for one in records:
            result = er.evaluate(after(), choice(one))
            assert (result.judgment, result.coding) == rows[shows], (shows, one)


OWN_HEADER = ["What the developer says about the piece", "What else is true", "It's theirs"]
SAID = {"They wrote all of it": ("wrote_it",), "They didn't, they aren't sure, or they didn't answer": ("did_not", "none"),
        "They gave two different answers": ("conflicting",)}
ALSO: dict[str, list[dict[str, str]]] = {
    "Nothing says otherwise": [{}],
    "Something says that someone else wrote any of it": [dict(disputed="yes")],
    "Anything": [{}, dict(disputed="yes")]}


def test_the_table_of_whose_work_it_is_matches_the_script() -> None:
    """The fourth check found a colleague's squashed work credited to the developer,
    because the text listed which signs could disagree with them."""
    rows = table_rows(OWN_HEADER)
    assert {said for said, _, _ in rows} == set(SAID) and {also for _, also, _ in rows} == set(ALSO)
    for said, also, theirs in rows:
        for answer, labels in itertools.product(SAID[said], ALSO[also]):
            assert er.developers_own(record(answer=answer, **labels)) == YES[theirs], (said, also)


RUN_HEADER = ["What happens", "During the run", "After it has finished"]
HAPPENS: dict[str, list[Event]] = {
    "Content turns up that is, or may be, another person's work, private and not permitted, or from a client or an employer":
        [EVENTS["private_found", "project"], EVENTS["out_of_scope_found", "other"]],
    "A permission ends or is withdrawn, or anyone asks for any of the evidence to be deleted":
        [EVENTS["permission_ended", "other"], EVENTS["deletion_asked", "project"]],
    "Anything in the run's folder can't be read": [EVENTS["evidence_lost", "project"]],
    "Something shows, or may show, that AI helped with a project's work from before the cutoff":
        [EVENTS["ai_help_found", "project"]],
    "Something shows, or may show, that a choice shouldn't count":
        [lambda s: s if s.run == "open" else er.discard(s, "wrongly_counted", "project", deleted=True)],
    "The developer stops the run, or closes the terminal": [EVENTS["stopped", "project"]],
    "A crash, a forced kill, or a power loss": [EVENTS["crash", ""]]}
NO_EVENT = "The original project changes or disappears"
"""The run reads only its own copies, so the script has nothing to call for this row."""
OUTCOME: dict[str, Callable[[Any, Any], bool]] = {
    "Everything from the run is deleted": lambda s, was: s.run == "discarded" and set(s.evidence) == {"deleted"},
    "The report and the skill are deleted": lambda s, was: s.run == "discarded" and not s.kept,
    "The next start deletes everything from the run before it does anything else":
        lambda s, was: set(s.evidence) == {"left_behind"} and set(er.clean_up(s, deleted=True).evidence) == {"deleted"},
    "That choice counts toward nothing, and the run goes on":
        lambda s, was: s == was and not er.evaluate(s, choice(record(disputed="yes"))).judgment,
    "That project counts toward nothing, and the run goes on":
        lambda s, was: (s.run, s.evidence) == (was.run, was.evidence) and er.evaluate(s, IN_OTHER).coding
        and not er.evaluate(s, choice(record())).judgment,
    "Nothing changes": lambda s, was: s == was}


def test_the_table_of_what_ends_a_run_matches_the_script() -> None:
    """The last check found no row for a mistake noticed after the run, and none for a
    developer who isn't sure whether something is private. The keys hold both."""
    rows = {what: (during, later) for what, during, later in table_rows(RUN_HEADER)}
    assert rows.pop(NO_EVENT) == ("Nothing changes", "Nothing changes")
    assert set(rows) == set(HAPPENS)
    for what, events in HAPPENS.items():
        for happens, (was, outcome) in itertools.product(events, list(zip((after(), er.finish(after(), deleted=True)), rows[what]))):
            assert OUTCOME[outcome](happens(was), was), (what, outcome)


def test_a_label_the_procedure_doesnt_name_is_refused() -> None:
    """A typo read as the nearest value could grant a permission."""
    for bad in ("Granted", "", None, True, ("granted",)):
        with pytest.raises(ValueError, match="Source.permission"):
            source(permission=bad)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="Record.answer"):
        record(answer="wrote")
    with pytest.raises(ValueError, match="Choice.contributions"):
        choice(record(), contributions=("agreed",))
    with pytest.raises(ValueError, match="wrong shape"):
        choice(record(), contributions="proposed")
    with pytest.raises(ValueError, match="disagree about change"):
        choice(record(), record("words", change=WITH_AGENT))
    with pytest.raises(ValueError, match="reason"):
        er.discard(after(), "expired", "project", deleted=True)
    with pytest.raises(ValueError, match="isn't in the source list"):
        er.evaluate(after(), choice(record(change=change(source="elsewhere"))))
    with pytest.raises(ValueError, match="share an ID"):
        er.start((PROJECT, PROJECT), earlier=None)
    with pytest.raises(ValueError, match="can't finish"):
        er.finish(after(PRIVATE), deleted=True)


@pytest.mark.parametrize("cls", ["Source", "Change", "Record", "Choice"])
def test_a_label_left_out_is_refused(cls: str) -> None:
    """A default would read a forgotten permission as granted, so no label has one."""
    whole = {"Source": PROJECT, "Change": ALONE, "Record": record(), "Choice": choice(record())}[cls]
    for left_out in fields(whole):
        labels = {f.name: getattr(whole, f.name) for f in fields(whole) if f is not left_out}
        with pytest.raises(TypeError, match=left_out.name):
            getattr(er, cls)(**labels)


@pytest.mark.parametrize("name, call", [
    ("earlier", lambda: er.start(SOURCES)),
    ("deleted", lambda: er.discard(after(), "private_found", "project")),
    ("deleted", lambda: er.clean_up(er.crash(after()))),
    ("deleted", lambda: er.finish(after()))])
def test_a_caller_cant_leave_out_how_a_deletion_went(name: str, call: Callable[[], Any]) -> None:
    """The security review found that forgetting the earlier run started a new one while
    its evidence was still on the machine, and that forgetting a failed deletion read as
    a deletion that worked."""
    with pytest.raises(TypeError, match=name):
        call()


@pytest.mark.parametrize("bad", ["no", "failed", None, 1])
def test_only_true_or_false_says_how_a_deletion_went(bad: Any) -> None:
    """The code review found that `deleted="no"` read as a deletion that worked, since
    any text counts as true in Python."""
    for call in (lambda: er.discard(after(), "private_found", "project", deleted=bad),
                 lambda: er.clean_up(er.crash(after()), deleted=bad), lambda: er.finish(after(), deleted=bad)):
        with pytest.raises(ValueError, match="deleted"):
            call()


def test_a_run_that_is_still_open_blocks_a_new_one() -> None:
    """The code review removed this rule, and every test still passed."""
    with pytest.raises(ValueError, match="no evidence can be read"):
        er.start(SOURCES, earlier=after())


@pytest.mark.parametrize("reason", ["stopped", "evidence_lost"])
def test_stopping_an_interrupted_run_leaves_its_cleanup_to_the_next_start(reason: str) -> None:
    """After a crash, nothing is running that could be stopped or could delete anything."""
    left = er.crash(after())
    assert er.discard(left, reason, "project", deleted=True) == left


SAFE_IMPORTS = {"__future__", "collections.abc", "dataclasses", "typing"}


def reaches_outside(source: str) -> list[str]:
    """Imports outside the allowed list, and built-ins that open or run something."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found += [a.name for a in node.names if a.name not in SAFE_IMPORTS]
        elif isinstance(node, ast.ImportFrom) and node.module not in SAFE_IMPORTS:
            found.append(str(node.module))
        elif isinstance(node, ast.Name) and node.id in {"open", "exec", "eval", "compile", "__import__", "__builtins__"}:
            found.append(node.id)
    return found


def test_the_script_reads_nothing() -> None:
    """The check takes labels only. Reading a repository or a transcript is a collector's job."""
    assert reaches_outside(SCRIPT.read_text()) == []
    for sample in ("import subprocess", "from pathlib import Path", "read = open"):
        assert reaches_outside(sample), sample

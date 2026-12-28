"""The evidence rules for #1305's first evaluation, run on made-up labels (#1371).

#1304 corrected its rules one at a time, and every correction broke another rule.
#1371 then corrected them together three times, and each version failed its
independent check on what's left after a loss. In the first evaluation, a loss
discards the run. These tests run every rule together, and run the draft beside
them so that a check that can't fail shows up. No test reads a real history.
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


def source(id: str = "repo", **labels: str) -> Any:
    base = dict(kind="repository", owner="developer", public="yes", contributors="none", permission="granted")
    return er.Source(id=id, **{**base, **labels})


def commit(another: str = "no", names: str = "yes", sign: str = "no", id: str = "commit") -> Any:
    return er.Commit(id=id, names_developer=names, another_person=another, agent_sign=sign)


ALONE, SHARED, NOT_THEIRS = commit(), commit("yes"), commit("yes", "no")


def record(kind: str = "code", **labels: Any) -> Any:
    base: dict[str, Any] = dict(source="repo", commit=ALONE, named_part="no", writer="wrote_themselves", agent_sign="no",
                                settled="no", shows_choice="yes")
    return er.Record(kind=kind, **{**base, **labels})


def choice(*records: Any, **labels: Any) -> Any:
    base: dict[str, Any] = dict(contributions=("proposed",), shaping_conflict="no", alternative="yes", constraint="none",
                                independent="yes")
    return er.Choice(records=records, **{**base, **labels})


REPO, PULLS = source(), source("pulls", kind="pull_requests")
SOURCES = (REPO, PULLS)
SIGN = dict(agent_sign="yes")
MESSAGE = record("words", source="pulls")
PULLS_ENDED = (("permission_ended", "pulls"),)
CODE_LOST, WORDS_LOST = (("evidence_lost", "repo"),), (("evidence_lost", "pulls"),)
PRIVATE_IN_REPO = (("private_found", "repo"),)
SHARED_SIGN = commit("yes", sign="yes")

# Each example: its choice, what happens in order, the judgment and coding results,
# and what's left of the repository's evidence, as issue #1371 lists them.
Example = tuple[Any, tuple, bool, bool, str]
EXAMPLES: dict[str, Example] = {
    "1a": (choice(record()), PRIVATE_IN_REPO, False, False, "deleted"),
    "1b": (choice(record()), (("permission_ended", "repo"),), False, False, "deleted"),
    "2a": (choice(record(commit=SHARED)), (), False, False, "held"),
    "2b": (choice(record(commit=SHARED, named_part="yes")), (), True, True, "held"),
    "3a": (choice(record(), MESSAGE), CODE_LOST, False, False, "deleted"),
    "3b": (choice(record(), MESSAGE), WORDS_LOST, False, False, "deleted"),
    "4a": (choice(record(writer="none", **SIGN)), PULLS_ENDED, False, False, "deleted"),
    "4b": (choice(record(writer="agent_wrote", **SIGN)), PULLS_ENDED, False, False, "deleted"),
    "4c": (choice(record(**SIGN)), PULLS_ENDED, False, False, "deleted"),
    "5": (choice(record(**SIGN)), (("private_found", "pulls"),), False, False, "deleted"),
    "6": (choice(record(), MESSAGE), PRIVATE_IN_REPO, False, False, "deleted"),
    "7": (choice(record(commit=SHARED, named_part="yes")), CODE_LOST, False, False, "deleted"),
    "8": (choice(record(writer="none", commit=SHARED_SIGN)), PULLS_ENDED, False, False, "deleted"),
    "9": (choice(record(writer="none", **SIGN), replace(MESSAGE, writer="none", agent_sign="yes")),
          (*CODE_LOST, *PULLS_ENDED), False, False, "deleted"),
    "10": (choice(record(commit=SHARED_SIGN, named_part="yes"), replace(MESSAGE, commit=SHARED_SIGN)),
           (*PRIVATE_IN_REPO, *CODE_LOST, *PULLS_ENDED), False, False, "deleted"),
}

# Examples #1371 doesn't list. Each settles a point its examples leave open.
ADDED: dict[str, Example] = {
    "nothing happens": (choice(record(), MESSAGE), (), True, True, "held"),
    "the message shows it, and the code doesn't": (choice(record(shows_choice="no"), MESSAGE), (), True, False, "held"),
    "a permission ends for a source the choice never used": (choice(record()), PULLS_ENDED, False, False, "deleted"),
    "client material turns up": (choice(record()), (("out_of_scope_found", "pulls"),), False, False, "deleted"),
    "someone asks for one item to be deleted": (choice(record()), (("deletion_asked", "repo"),), False, False, "deleted"),
    "the developer stops the run": (choice(record()), (("stopped", "repo"),), False, False, "deleted"),
    "a settled conflict": (choice(record(settled="yes", **SIGN)), (), True, True, "held"),
    "shared, and an agent wrote it": (choice(record(writer="agent_wrote", commit=SHARED)), (), False, False, "held"),
    "shared, beside a sign": (choice(record(writer="none", commit=SHARED_SIGN)), (), False, False, "held"),
    "shared, and the developer wrote only the message": (
        choice(record(commit=SHARED), record("words", commit=SHARED, named_part="yes")), (), True, False, "held"),
    "shared, and only the colleague's code shows it": (
        choice(record(commit=SHARED, named_part="yes", shows_choice="no")), (), False, False, "held"),
    "a squashed commit that may hold a contributor's work": (
        choice(record(commit=commit("not_sure"))), (), False, False, "held"),
    "the same, and the developer names their part": (
        choice(record(commit=commit("not_sure"), named_part="yes")), (), True, True, "held"),
    "a commit that doesn't name the developer": (
        choice(record(commit=NOT_THEIRS, named_part="yes", settled="yes")), (), False, False, "held"),
    "the developer's review of that commit": (choice(record("words", commit=commit(id="review"))), (), True, False, "held"),
}


def after(events: tuple = (), rules: Any = None, sources: tuple = SOURCES) -> Any:
    state = er.start(sources, rules=rules or er.CORRECTED)
    for reason, where in events:
        state = er.discard(state, reason, where)
    return state


def differences(name: str, rules: Any) -> list[str]:
    """What an example gives that differs from its listed result."""
    chosen, events, judgment, coding, evidence = {**EXAMPLES, **ADDED}[name]
    state = after(events, rules)
    result = er.evaluate(state, chosen)
    found = [f"judgment {result.judgment}"] * (result.judgment != judgment)
    found += [f"coding {result.coding}"] * (result.coding != coding)
    return found + [f"repo {state.of('repo')}"] * (state.of("repo") != evidence)


@pytest.mark.parametrize("name", [*EXAMPLES, *ADDED])
def test_each_example_gives_its_listed_result(name: str) -> None:
    """The examples are the agreed behavior. A failure names what came out instead."""
    assert differences(name, er.CORRECTED) == []


def test_the_draft_gets_the_four_reported_problems_wrong() -> None:
    """The check has to be able to fail. #1304's scripts passed the wording that held
    these four problems, because they tested only what their author thought of."""
    def counts_differ(name: str) -> bool:
        return any(d.startswith(("judgment", "coding")) for d in differences(name, er.DRAFT))

    assert after(EXAMPLES["1a"][1], er.DRAFT).of("repo") == "set_aside"  # problem 1 is about the content
    alone = ["2a", "2b", "3a", "3b", "4a", "4b", "4c"]
    # 3b and 4b are here because the maintainer changed their results to No.
    assert [n for n in alone if counts_differ(n)] == ["2a", "3a", "3b", "4a", "4b"]
    assert er.evaluate(after(CODE_LOST, er.DRAFT), EXAMPLES["3a"][0]).coding  # problem 3: the message stood in for code


def test_a_sign_counts_for_judgment_until_the_run_is_discarded() -> None:
    """Examples 4a and 4b before the permission ends. An agent's code can still show the developer's judgment."""
    for name in ("4a", "4b"):
        assert er.evaluate(after(), EXAMPLES[name][0]).judgment, name


KINDS, OWNERS = er.Source.ALLOWED["kind"], er.Source.ALLOWED["owner"]


def test_only_a_permitted_personal_project_is_read() -> None:
    """Every combination of a source's labels. Reading the developer's part of a mixed
    source is what kept failing the independent checks, so one that misses any
    condition is left out whole."""
    read = set()
    for kind, owner, public, contributors, permission in itertools.product(
            KINDS, OWNERS, ("yes", "no"), er.Source.ALLOWED["contributors"], er.Source.ALLOWED["permission"]):
        one = source(kind=kind, owner=owner, public=public, contributors=contributors, permission=permission)
        state = after(sources=(one,))
        if state.of("repo") == "held":
            read.add((kind, owner, public, contributors, permission))
        else:
            assert not er.evaluate(state, choice(record())).judgment
    assert read == {(kind, "developer", public, contributors, "granted") for kind in ("repository", "pull_requests")
                    for public, contributors in (("yes", "none"), ("yes", "agreed"), ("yes", "not_agreed"),
                                                 ("no", "none"), ("no", "agreed"))}


def test_finishing_leaves_only_the_report_and_the_skill() -> None:
    """The maintainer asked for temporary evidence to go when the run completes, so
    that nothing waits on the machine for a later command."""
    chosen = EXAMPLES["2b"][0]
    done = er.finish(after())
    assert done.kept and set(done.evidence) == {"deleted"}
    assert er.evaluate(done, chosen).judgment  # the results stand
    assert not after().kept


def test_the_report_isnt_usable_until_the_deletion_succeeds() -> None:
    """A failed deletion that looked like success would leave evidence nobody knows about."""
    stuck = er.finish(after(), deleted=False)
    assert not stuck.kept and set(stuck.evidence) == {"left_behind"}
    assert not er.evaluate(stuck, choice(record())).judgment
    with pytest.raises(ValueError, match="no evidence can be read"):
        er.start(SOURCES, stuck)
    assert er.finish(stuck).kept
    failed = er.discard(after(), "private_found", "repo", deleted=False)
    assert failed.run == "interrupted" and failed.reasons == {"private_found"}
    assert er.clean_up(failed, deleted=False) == failed


def test_after_a_crash_the_next_start_cleans_up_before_it_reads() -> None:
    """The one exception to cleaning up at once. A crash while the run is finishing is the same."""
    for state in (after(), er.finish(after(), deleted=False)):
        left = er.crash(state)
        assert set(left.evidence) == {"left_behind"} and not left.kept
        assert not er.evaluate(left, choice(record())).judgment
        with pytest.raises(ValueError, match="no evidence can be read"):
            er.start(SOURCES, left)
        clean = er.clean_up(left)
        assert set(clean.evidence) == {"deleted"} and not clean.kept
        assert er.start(SOURCES, clean).run == "open"


def test_a_new_run_keeps_nothing_from_the_one_before() -> None:
    """Known limit 24. The only sign of an agent was in a source that's now off the
    list, and no list of dropped choices is carried over. Only the developer's own
    answer keeps the commit from counting."""
    marked, unmarked = choice(record(**SIGN)), choice(record())
    first = after(PULLS_ENDED)
    assert not er.evaluate(after(), marked).judgment and not er.evaluate(first, marked).judgment
    second = er.start((REPO,), first)
    assert second.reasons == frozenset()
    assert er.evaluate(second, unmarked).coding
    assert not er.evaluate(second, choice(record(writer="agent_wrote"))).coding


def test_a_named_part_limits_what_a_coding_claim_covers() -> None:
    """Example 2b. Nothing from the colleague's part is credited to the developer."""
    assert er.evaluate(after(), EXAMPLES["2b"][0]).coding_scope == "named_part"
    assert er.evaluate(after(), choice(record())).coding_scope == "whole_record"


UNKNOWN_ADDRESS, COLLEAGUES = commit(names="unidentified"), commit(names="no")
FINDING_3 = [
    ("no sign, wrote it, proposed", choice(record()), ("human_authored",), True, True),
    ("wrote it, not asked about shaping", choice(record(), contributions=()), ("human_authored",), False, False),
    ("marked, agent wrote it, proposed", choice(record(writer="agent_wrote", **SIGN)), ("ai_assisted",), True, False),
    ("marked, only accepted", choice(record(writer="agent_wrote", **SIGN), contributions=("accepted_only",)),
     ("ai_assisted",), False, False),
    ("marked, and the agent went first", choice(record(writer="agent_wrote", **SIGN), shaping_conflict="yes"),
     ("ai_assisted",), False, False),
    ("marked, turned down the queue", choice(record(writer="agent_wrote", **SIGN), contributions=("turned_down",)),
     ("ai_assisted",), True, False),
    ("marked, says they wrote it", choice(record(**SIGN)), ("unknown_conflict",), False, False),
    ("marked, then corrected", choice(record(settled="yes", **SIGN)), ("human_authored",), True, True),
    ("can't remember who wrote it", choice(record(writer="none")), ("unknown",), False, False),
    ("two answers about shaping", choice(record(), shaping_conflict="yes"), ("human_authored",), False, False),
    ("words and the code they led to", choice(record("words"), record(writer="agent_wrote", **SIGN), shaping_conflict="yes"),
     ("human_authored", "ai_assisted"), False, False),
    ("words: a correction", choice(record("words"), contributions=("turned_down",)), ("human_authored",), True, False),
    ("words: a review comment an agent drafted", choice(record("words", **SIGN)), ("unknown_conflict",), False, False),
    ("words: go ahead", choice(record("words"), contributions=("accepted_only",)), ("human_authored",), False, False),
    ("marked, unidentified address", choice(record(commit=UNKNOWN_ADDRESS, writer="none", **SIGN)),
     ("unknown_identity",), False, False),
    ("their old address", choice(record(commit=UNKNOWN_ADDRESS)), ("human_authored",), True, True),
    ("a third party's commit", choice(record(commit=COLLEAGUES, writer="none")), ("third_party",), False, False),
    ("a third party's commit, their own agent", choice(record(commit=COLLEAGUES, writer="agent_wrote")),
     ("unknown_conflict",), False, False),
]


@pytest.mark.parametrize("rules", ["DRAFT", "CORRECTED"])
@pytest.mark.parametrize("case", FINDING_3, ids=[c[0] for c in FINDING_3])
def test_finding_3s_results_still_hold(case: tuple, rules: str) -> None:
    """#1304's results table, rebuilt from its report since its scripts are gone."""
    _, chosen, groups, judgment, coding = case
    result = er.evaluate(after(rules=getattr(er, rules)), chosen)
    assert (result.groups, result.judgment, result.coding) == (groups, judgment, coding)


def test_turning_a_proposal_down_supports_only_that_claim() -> None:
    """Finding 3's queue example. It isn't a claim that they prefer the cron job."""
    assert er.evaluate(after(), FINDING_3[5][1]).about == ("turned_down",)


@pytest.mark.parametrize("settled", ["yes", "no"])
def test_settling_a_conflict_never_credits_a_commit_that_doesnt_name_the_developer(settled: str) -> None:
    """The third check found the group unclear here. Once it's settled, the record is a third party's."""
    result = er.evaluate(after(), choice(record(commit=NOT_THEIRS, settled=settled)))
    assert result.groups == ("third_party" if settled == "yes" else "unknown_conflict",)
    assert not result.judgment


def test_finding_6s_six_problems_stay_fixed() -> None:
    """The six defects two earlier reviews found, in the order the report lists them."""
    def read(**labels: str) -> str:
        return after(sources=(source(**labels),)).of("repo")

    assert read(owner="client_or_employer", public="yes") == "not_read"  # 1. an employer's public repository
    lost = after(PULLS_ENDED)
    assert er.evaluate(lost, choice(record())).about == ()  # 2. no answer outlives its source
    assert not er.evaluate(lost, choice(record(**SIGN))).judgment  # 3. a sign that's lost doesn't free the choice
    assert read(public="no", contributors="not_agreed") == "not_read"  # 4. someone else's answers are missing
    assert not er.evaluate(after(), choice(record(shows_choice="no"))).judgment  # 5. evidence for another choice
    for public, contributors in itertools.product(("yes", "no"), ("none", "agreed")):  # 6. no approval opens an employer's
        assert read(owner="client_or_employer", public=public, contributors=contributors) == "not_read"


@pytest.mark.parametrize("labels", [dict(alternative="no"), dict(alternative="unknown"), dict(constraint="found"),
                                    dict(constraint="unknown"), dict(independent="no")])
def test_another_explanation_stops_a_choice_from_counting(labels: dict[str, str]) -> None:
    """Step 5 doesn't change, and an unknown constraint isn't the same as none."""
    assert not er.evaluate(after(), choice(record(), **labels)).judgment


# The sweep, over every order of up to two events and every combination of a record's labels.
Event = Callable[[Any], Any]
EVENTS: dict[tuple[str, str], Event] = {
    (reason, where): (lambda s, reason=reason, where=where: er.discard(s, reason, where))
    for reason in er.REASONS for where in ("repo", "pulls")}
EVENTS["crash", ""] = lambda s: er.crash(s)
SEQUENCES: list[tuple] = [(), *((e,) for e in EVENTS), *itertools.permutations(EVENTS, 2)]
NEVER_PERMITTED = {"private_found", "out_of_scope_found"}


def sweep_choices() -> Iterator[Any]:
    """The code and its message share one commit, so another author covers both."""
    writers = er.Record.ALLOWED["writer"]
    words = [None, *itertools.product(writers, ("no", "yes"), ("no", "yes"))]
    for another, names, sign, writer, named, settled, shows, message in itertools.product(
            ("no", "yes", "not_sure"), ("yes", "no", "unidentified"), ("no", "yes"), writers, ("no", "yes"), ("no", "yes"),
            ("no", "yes"), words):
        on = commit(another, names, sign)
        code = record(commit=on, writer=writer, named_part=named, settled=settled, shows_choice=shows)
        if message is None:
            yield choice(code)
        else:
            who, part, visible = message
            yield choice(code, record("words", source="pulls", commit=on, writer=who, named_part=part, settled=settled,
                                      shows_choice=visible))


def own_code_shows_it(chosen: Any) -> bool:
    """Statement 4 from the raw labels, without the script's own support rules."""
    return any(r.kind == "code" and r.writer == "wrote_themselves" and r.shows_choice == "yes" and r.commit.names_developer != "no"
               and (r.commit.another_person == "no" or r.named_part == "yes") for r in chosen.records)


def broken_statements(rules: Any, every: int = 1) -> tuple[dict[int, int], set[bool]]:
    """How many combinations break each of the issue's six statements, and the
    judgment results that came up. `every` skips choices, for rules that are broken on
    purpose, where one combination is enough."""
    broken = dict.fromkeys(range(1, 7), 0)

    def run(seq: tuple) -> Any:
        state = er.start(SOURCES, rules=rules)
        for event in seq:
            state = EVENTS[event](state)
        return state

    states = {seq: run(seq) for seq in SEQUENCES}
    for seq, state in states.items():
        reasons = {reason for reason, _ in seq}
        broken[1] += bool(reasons & NEVER_PERMITTED) and set(state.evidence) != {"deleted"}
        if len(seq) == 2:
            broken[5] += er.clean_up(state).evidence != er.clean_up(states[seq[::-1]]).evidence
        # Evidence is on the machine only in an open run, or after a crash until the next start.
        broken[6] += bool(seq) and set(er.clean_up(state).evidence) != {"deleted"}
        broken[6] += "left_behind" in state.evidence and "crash" not in reasons
    broken[6] += set(er.finish(states[()]).evidence) != {"deleted"}

    # A result depends only on the run and what's left, so each kind of state is evaluated once.
    kind = {seq: (s.run, s.evidence) for seq, s in states.items()}
    kinds = {kind[seq]: s for seq, s in states.items()}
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
        broken[4] += any(coding for _, coding in counts.values()) and not own_code_shows_it(chosen)
        broken[5] += any(counts[one] != counts[other] for one, other in swapped)
    return broken, seen


def test_the_six_statements_hold_for_every_combination() -> None:
    """The examples check the cases someone thought of. This searches the rest. It
    covers one run, since a new one starts from nothing (known limit 24)."""
    broken, seen = broken_statements(er.CORRECTED)
    assert broken == dict.fromkeys(range(1, 7), 0)
    assert seen == {True, False}


def test_the_sweep_can_fail(monkeypatch: pytest.MonkeyPatch) -> None:
    """A sweep that passes whatever the rules are proves nothing."""
    draft, _ = broken_statements(er.DRAFT, every=7)
    assert draft[1] and draft[2] and draft[4] and draft[6]

    real_group, real_discard = er.group, er.discard

    def forgets_a_lost_sign(state: Any, one: Any) -> str:
        """The hole an earlier version had: the sign goes with its source, and the choice starts counting."""
        if state.of("pulls") != "held":
            one = replace(one, agent_sign="no", commit=replace(one.commit, agent_sign="no"))
        return real_group(state, one)

    def last_one_wins(state: Any, reason: str, where: str, **how: Any) -> Any:
        lost = real_discard(state, reason, where, **how)
        return replace(lost, run="open", evidence=("held", "held")) if reason == "stopped" else lost

    with monkeypatch.context() as patch:
        patch.setattr(er, "group", forgets_a_lost_sign)
        forgetful, _ = broken_statements(replace(er.CORRECTED, any_loss_discards_the_run=False), every=7)
        assert forgetful[3]
    monkeypatch.setattr(er, "discard", last_one_wins)
    reordered, _ = broken_statements(er.CORRECTED, every=7)
    assert reordered[5]


@pytest.mark.parametrize("rule", [f.name for f in fields(er.Rules)])
def test_turning_off_any_one_rule_breaks_something(rule: str) -> None:
    """A rule nothing depends on could be lost without a test failing."""
    broken = replace(er.CORRECTED, **{rule: False})
    if rule == "out_of_scope_left_out":
        assert er.start((source(kind="transcript"),), rules=broken).of("repo") == "held"
    elif rule == "temporary_evidence_deleted_at_finish":
        assert er.finish(er.start(SOURCES, rules=broken)).of("repo") == "held"
    else:
        assert [n for n in {**EXAMPLES, **ADDED} if differences(n, broken) and not differences(n, er.CORRECTED)]


GROUPS = {"Human-authored": ("human_authored",), "AI-assisted": ("ai_assisted",),
          "Third party, or any Unknown group": ("third_party", "unknown", "unknown_conflict", "unknown_identity"),
          "Any group": ("human_authored", "ai_assisted", "third_party", "unknown", "unknown_conflict", "unknown_identity")}
CELLS = {"Yes": (True,), "No": (False,), "Yes or no": (True, False), "Code": ("code",), "Words": ("words",),
         "Code or words": ("code", "words")}
TABLE_HEADER = ["Who wrote the record", "The record shows the choice", "What it is", "Judgment", "Coding"]


def table_rows(header: list[str]) -> list[list[str]]:
    """The rows under one header in the procedure, up to the first line that isn't a row."""
    lines = [[c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
             for line in PROCEDURE.read_text().splitlines()]
    assert lines.count(header) == 1, f"the procedure needs one table with the columns {header}"
    return list(itertools.takewhile(bool, lines[lines.index(header) + 2:]))


def decision_table() -> dict[tuple[str, bool, str], tuple[bool, bool]]:
    """The table in step 7 of the procedure. An unknown cell raises, so a reworded row can't be skipped."""
    found: dict[tuple[str, bool, str], tuple[bool, bool]] = {}
    for row in table_rows(TABLE_HEADER):
        who, supported, kind, judgment, coding = row
        for key in itertools.product(GROUPS[who], CELLS[supported], CELLS[kind]):
            value = (CELLS[judgment][0], CELLS[coding][0])
            assert found.setdefault(key, value) == value, f"two rows disagree about {key}"
    return found


BY_GROUP: dict[str, dict[str, Any]] = {
    "human_authored": {}, "ai_assisted": dict(writer="agent_wrote"), "third_party": dict(commit=COLLEAGUES, writer="none"),
    "unknown": dict(writer="none"), "unknown_conflict": dict(writer="conflicting"),
    "unknown_identity": dict(commit=UNKNOWN_ADDRESS, writer="none")}


def test_the_procedures_decision_table_matches_the_script() -> None:
    """Two copies of a rule drift. The table is what a person follows, and the script is what #1438 calls."""
    table = decision_table()
    assert set(table) == set(itertools.product(BY_GROUP, (True, False), ("code", "words")))
    for (who, shows, kind), expected in table.items():
        result = er.evaluate(after(), choice(record(kind, shows_choice="yes" if shows else "no", **BY_GROUP[who])))
        assert result.groups == (who,)
        assert (result.judgment, result.coding) == expected, (who, shows, kind)


SHARED_HEADER = ["What the developer says they wrote themselves, without an agent", "It shows the choice",
                 "Judgment", "Coding"]
SAID = {"Nothing, or no answer": [record(k, commit=c, writer=w) for k in ("code", "words") for w in ("none", "agent_wrote")
                                  for c in (SHARED, commit("not_sure"))],
        "Everything in the commit": [record(k, commit=SHARED) for k in ("code", "words")],
        "Code they point out": [record(commit=SHARED, named_part="yes")],
        "The message": [record("words", commit=SHARED, named_part="yes")]}


def test_the_shared_commit_table_matches_the_script() -> None:
    """The first correction said it for judgment and left it out for coding, so the
    table credited a colleague's code to the developer."""
    seen = set()
    for said, shows, judgment, coding in table_rows(SHARED_HEADER):
        for one, visible in itertools.product(SAID[said], CELLS[shows]):
            result = er.evaluate(after(), choice(replace(one, shows_choice="yes" if visible else "no")))
            assert (result.judgment, result.coding) == (CELLS[judgment][0], CELLS[coding][0]), (said, shows)
            seen.add((said, visible))
    assert seen == set(itertools.product(SAID, (True, False)))


RUN_HEADER = ["What happens", "During the run", "After it has finished"]
HAPPENS: dict[str, Event] = {
    "Private content turns up that nobody permitted": EVENTS["private_found", "repo"],
    "Client or employer material turns up": EVENTS["out_of_scope_found", "repo"],
    "A permission ends or is withdrawn, for any source": EVENTS["permission_ended", "pulls"],
    "The developer or a contributor asks for any of the evidence to be deleted": EVENTS["deletion_asked", "pulls"],
    "The run's own copy of a source can't be read": EVENTS["evidence_lost", "repo"],
    "The developer stops the run, or closes the terminal": EVENTS["stopped", "repo"],
    "A crash, a forced kill, or a power loss": EVENTS["crash", ""],
    "The original project changes or disappears": lambda s: s}
OUTCOME: dict[str, Callable[[Any, Any], bool]] = {
    "Everything from the run is deleted": lambda s, was: s.run == "discarded" and set(s.evidence) == {"deleted"},
    "The report and the skill are deleted": lambda s, was: s.run == "discarded" and not s.kept,
    "The next start deletes everything from the run before it does anything else":
        lambda s, was: set(s.evidence) == {"left_behind"} and set(er.clean_up(s).evidence) == {"deleted"},
    "Nothing changes": lambda s, was: s == was}


def test_the_table_of_what_ends_a_run_matches_the_script() -> None:
    """One table replaced two, for lost permissions and for sources that are gone."""
    rows = {what: (during, later) for what, during, later in table_rows(RUN_HEADER)}
    assert set(rows) == set(HAPPENS)
    for what, happens in HAPPENS.items():
        for was, outcome in zip((after(), er.finish(after())), rows[what]):
            assert OUTCOME[outcome](happens(was), was), (what, outcome)


def test_a_label_the_procedure_doesnt_name_is_refused() -> None:
    """A typo read as the nearest value could grant a permission."""
    for bad in ("Granted", "", None, True, ("granted",)):
        with pytest.raises(ValueError, match="Source.permission"):
            source(permission=bad)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="Record.writer"):
        record(writer="wrote")
    with pytest.raises(ValueError, match="Choice.contributions"):
        choice(record(), contributions=("agreed",))
    with pytest.raises(ValueError, match="wrong shape"):
        choice(record(), contributions="proposed")
    with pytest.raises(ValueError, match="disagree about commit"):
        choice(record(), record("words", commit=SHARED))
    with pytest.raises(ValueError, match="reason"):
        er.discard(after(), "expired", "repo")
    with pytest.raises(ValueError, match="isn't in the source list"):
        er.evaluate(after(), choice(record(source="elsewhere")))
    with pytest.raises(ValueError, match="share an ID"):
        er.start((REPO, REPO))
    with pytest.raises(ValueError, match="can't finish"):
        er.finish(after(PRIVATE_IN_REPO))


@pytest.mark.parametrize("cls", ["Source", "Commit", "Record", "Choice"])
def test_a_label_left_out_is_refused(cls: str) -> None:
    """A default would read a forgotten permission as granted, so no label has one."""
    whole = {"Source": REPO, "Commit": ALONE, "Record": record(), "Choice": choice(record())}[cls]
    for left_out in fields(whole):
        labels = {f.name: getattr(whole, f.name) for f in fields(whole) if f is not left_out}
        with pytest.raises(TypeError, match=left_out.name):
            getattr(er, cls)(**labels)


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

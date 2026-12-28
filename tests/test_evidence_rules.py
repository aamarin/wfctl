"""The evidence rules #1371 corrects, run on made-up labels.

#1304 corrected its rules one at a time, and every correction broke another rule.
These tests run all of them together, and run the draft beside the corrected
rules so that a check that can't fail shows up. No test reads a real history.
"""
from __future__ import annotations

import ast
import importlib.util
import itertools
import sys
from collections.abc import Iterator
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
    base = dict(employer="no", owners_allow="not_needed", run_approved="no", access="granted", storage="granted")
    return er.Source(id=id, **{**base, **labels})


def shown(id: str, excerpt: str = "no") -> Any:
    return er.Shown(source=id, excerpt=excerpt)


def answer(says: str, remembered: str = "yes", *seen: Any) -> Any:
    return er.Answer(says=says, remembered=remembered, shown=seen)


def commit(*signs: Any, another: str = "no", names: str = "yes", id: str = "commit") -> Any:
    return er.Commit(id=id, names_developer=names, another_person=another, signs=signs)


ALONE, SHARED, NOT_THEIRS = commit(), commit(another="yes"), commit(another="yes", names="no")
WROTE, AGENT, SILENT = answer("wrote_without_agent"), answer("agent_wrote"), answer("none")


def record(kind: str = "code", **labels: Any) -> Any:
    base: dict[str, Any] = dict(source="repo", commit=ALONE, named_part="no", writer=WROTE, signs=(), settled="no",
                                shows_choice="yes", excerpt="none")
    return er.Record(kind=kind, **{**base, **labels})


def choice(*records: Any, **labels: Any) -> Any:
    base: dict[str, Any] = dict(contributions=(answer("proposed"),), limits=(), shaping_conflict="no",
                                alternative="yes", constraint="none", independent="yes")
    return er.Choice(records=records, **{**base, **labels})


REPO, TRANSCRIPT = source(), source("transcript")
BOTH = (REPO, TRANSCRIPT)
SIGN = (shown("transcript"),)
REPO_GONE, TRANSCRIPT_GONE = (("repo", "gone"),), (("transcript", "gone"),)
WITHDRAW_TRANSCRIPT = (("transcript", "access_withdrawn"),)
PRIVATE_IN_REPO = (("repo", "private_found"),)

# Each example: its sources, its choice, what happens in order, and the judgment,
# coding, and content results issue #1371 lists.
EXAMPLES: dict[str, tuple[tuple, Any, tuple, bool, bool, dict[str, str]]] = {
    "1a": ((REPO,), choice(record()), PRIVATE_IN_REPO, False, False, {"repo": "deleted_when_found"}),
    "1b": ((source(owners_allow="yes"),), choice(record()), (("repo", "access_withdrawn"),), False, False,
           {"repo": "set_aside"}),
    "2a": ((REPO,), choice(record(commit=SHARED)), (), False, False, {}),
    "2b": ((REPO,), choice(record(commit=SHARED, named_part="yes")), (), True, True, {}),
    "3a": ((REPO,), choice(record(), record("words", excerpt="own_part")), REPO_GONE, True, False, {}),
    "3b": ((REPO,), choice(record(excerpt="own_part"), record("words")), REPO_GONE, True, True, {}),
    "4a": (BOTH, choice(record(writer=SILENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "4b": (BOTH, choice(record(writer=AGENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False,
           {"transcript": "set_aside", "repo": "held"}),
    "4c": (BOTH, choice(record(signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "5": ((REPO,), choice(record(signs=(shown("repo"),))), PRIVATE_IN_REPO, False, False,
          {"repo": "deleted_when_found"}),
    "6": ((REPO,), choice(record(), record("words", excerpt="own_part")), PRIVATE_IN_REPO, False, False,
          {"repo": "deleted_when_found"}),
    "7": ((REPO,), choice(record(commit=SHARED, named_part="yes", excerpt="other_part")), REPO_GONE, False, False, {}),
    "8": (BOTH, choice(record(writer=SILENT, commit=commit(*SIGN, another="yes"))), WITHDRAW_TRANSCRIPT,
          False, False, {}),
    "9": (BOTH, choice(record(writer=SILENT, signs=SIGN), record("words", writer=SILENT, signs=SIGN, excerpt="own_part")),
          (*REPO_GONE, *WITHDRAW_TRANSCRIPT), False, False, {}),
    "10": (BOTH, choice(record(commit=commit(*SIGN, another="yes"), named_part="yes"),
                        record("words", commit=commit(*SIGN, another="yes"), excerpt="own_part")),
           (*PRIVATE_IN_REPO, *REPO_GONE, *WITHDRAW_TRANSCRIPT), False, False, {"repo": "deleted_when_found"}),
}

FROM_TRANSCRIPT = answer("wrote_without_agent", "not_said", shown("transcript"))
SETTLED = record(signs=SIGN, settled="yes")
KEPT_SIGN = (shown("transcript", "yes"),)

# Examples #1371 doesn't list. Each settles a point its examples leave open.
ADDED: dict[str, tuple[tuple, Any, tuple, bool, bool, dict[str, str]]] = {
    # A lost permission takes the choice with it, whatever else it had.
    "a remembered answer doesn't save a choice from a withdrawal": (
        BOTH, choice(record(writer=replace(FROM_TRANSCRIPT, remembered="yes"))), WITHDRAW_TRANSCRIPT, False, False, {}),
    "a choice judged only from the other source": (BOTH, choice(record()), WITHDRAW_TRANSCRIPT, True, True, {}),
    "a settled conflict, before the withdrawal": (BOTH, choice(SETTLED), (), True, True, {}),
    "a settled conflict, after it": (BOTH, choice(SETTLED), WITHDRAW_TRANSCRIPT, False, False, {}),
    "the storage time ran out": ((REPO,), choice(record(excerpt="own_part")), (("repo", "storage_ended"),),
                                 False, False, {"repo": "deleted"}),
    "a constraint was lifted, and its source is withdrawn": (
        BOTH, choice(record(), limits=SIGN), WITHDRAW_TRANSCRIPT, False, False, {}),
    "the permission is granted again": (BOTH, choice(record(writer=AGENT, signs=SIGN)),
                                        (*WITHDRAW_TRANSCRIPT, ("transcript", "read_again")), False, False,
                                        {"transcript": "held"}),
    "private content in the transcript": (BOTH, choice(record(signs=SIGN, settled="yes")),
                                          (("transcript", "private_found"),), False, False,
                                          {"transcript": "deleted_when_found", "repo": "held"}),
    # A source that's gone.
    "a sign expired": (BOTH, choice(record(writer=SILENT, signs=SIGN)), TRANSCRIPT_GONE, False, False, {}),
    "a sign expired, with an excerpt": (BOTH, choice(record(writer=SILENT, signs=KEPT_SIGN)), TRANSCRIPT_GONE,
                                        True, False, {}),
    "a sign expired, and the developer says they wrote it": (
        BOTH, choice(record(signs=SIGN)), TRANSCRIPT_GONE, False, False, {}),
    "a sign expired and came back": (BOTH, choice(record(writer=SILENT, signs=SIGN)),
                                     (*TRANSCRIPT_GONE, ("transcript", "read_again")), False, False, {}),
    "a constraint was lifted, and its source expired": (BOTH, choice(record(), limits=SIGN), TRANSCRIPT_GONE,
                                                        False, False, {}),
    "a constraint was lifted, and an excerpt still shows it": (BOTH, choice(record(), limits=KEPT_SIGN),
                                                               TRANSCRIPT_GONE, True, True, {}),
    "an answer the transcript prompted, and it expired": (BOTH, choice(record(writer=FROM_TRANSCRIPT)),
                                                          TRANSCRIPT_GONE, False, False, {}),
    "an answer they remember, and the transcript expired": (
        BOTH, choice(record(writer=replace(FROM_TRANSCRIPT, remembered="yes"))), TRANSCRIPT_GONE, True, True, {}),
    "a lapsed answer beside a sign in the commit": (
        BOTH, choice(record(writer=FROM_TRANSCRIPT, commit=commit(shown("repo")))), TRANSCRIPT_GONE, False, False, {}),
    "only the message is left, and the agent's coauthor line isn't": (
        (REPO,), choice(record(writer=AGENT, commit=commit(shown("repo"))),
                        record("words", commit=commit(shown("repo")), excerpt="own_part")), REPO_GONE, False, False, {}),
    # Shared authorship.
    "shared, beside a sign": (BOTH, choice(record(writer=SILENT, commit=commit(*SIGN, another="yes"))), (),
                              False, False, {}),
    "shared, and an agent wrote it": ((REPO,), choice(record(writer=AGENT, commit=SHARED)), (), False, False, {}),
    "shared, and the developer wrote only the message": (
        (REPO,), choice(record(commit=SHARED), record("words", commit=SHARED, named_part="yes")), (), True, False, {}),
    "shared, and only the colleague's code shows it": (
        (REPO,), choice(record(commit=SHARED, named_part="yes", shows_choice="no")), (), False, False, {}),
    "shared, and an agent worked on the colleague's lines": (
        BOTH, choice(record(commit=commit(*SIGN, another="yes"), named_part="yes")), (), False, False, {}),
    "a commit that doesn't name the developer": (
        (REPO,), choice(record(commit=NOT_THEIRS, named_part="yes", settled="yes")), (), False, False, {}),
    "the developer's review of that commit": (
        (REPO,), choice(record("words", commit=commit(id="review"))), (), True, False, {}),
}


def happen(state: Any, where: str, what: str) -> Any:
    if what in ("private_found", "read_again"):
        return {"private_found": er.find_private, "read_again": er.read_again}[what](state, where)
    return er.lose(state, where, what)


def after(sources: tuple, events: tuple = (), rules: Any = None) -> Any:
    state = er.read(sources, rules or er.CORRECTED)
    for where, what in events:
        state = happen(state, where, what)
    return state


def differences(name: str, rules: Any) -> list[str]:
    """What an example gives that differs from its listed result."""
    sources, chosen, events, judgment, coding, content = {**EXAMPLES, **ADDED}[name]
    state = after(sources, events, rules)
    result = er.evaluate(state, chosen)
    found = [f"judgment {result.judgment}"] * (result.judgment != judgment)
    found += [f"coding {result.coding}"] * (result.coding != coding)
    return found + [f"{s} {state.of(s)}" for s, c in content.items() if state.of(s) != c]


@pytest.mark.parametrize("name", [*EXAMPLES, *ADDED])
def test_each_example_gives_its_listed_result(name: str) -> None:
    """The examples are the agreed behavior. A failure names what came out instead."""
    assert differences(name, er.CORRECTED) == []


def test_the_draft_gets_the_four_reported_problems_wrong() -> None:
    """The check has to be able to fail. #1304's scripts passed the wording that held
    these four problems, because they tested only what their author thought of. The
    draft also counts 4b, which the maintainer changed to No on 2026-12-28."""
    alone = ["1a", "1b", "2a", "2b", "3a", "3b", "4a", "4b", "4c"]
    assert [n for n in alone if differences(n, er.DRAFT)] == ["1a", "2a", "3a", "4a", "4b"]


@pytest.mark.parametrize("rule", [f.name for f in fields(er.Rules)])
def test_turning_off_any_one_correction_breaks_something(rule: str) -> None:
    """A correction no example depends on could be lost without a test failing."""
    broken = replace(er.CORRECTED, **{rule: False})
    assert [n for n in {**EXAMPLES, **ADDED} if differences(n, broken) and not differences(n, er.CORRECTED)]


def test_withdrawn_content_is_set_aside_then_deleted_when_its_time_runs_out() -> None:
    """Example 1b's order. Content that was once permitted still follows step 8."""
    sources, _, events, *_ = EXAMPLES["1b"]
    state = after(sources, events)
    assert state.of("repo") == "set_aside"
    assert er.lose(state, "repo", "storage_ended").of("repo") == "deleted"


def test_a_sign_counts_for_judgment_until_its_source_is_withdrawn() -> None:
    """Examples 4a and 4b before the withdrawal. The sign is allowed support while its source lasts."""
    for name in ("4a", "4b"):
        sources, chosen, *_ = EXAMPLES[name]
        assert er.evaluate(after(sources), chosen).judgment, name


def test_private_content_takes_everything_from_its_source() -> None:
    """The copy, excerpts, and notes go, whichever run stored them. An item from two
    sources follows the stricter one, and the other source keeps its own items."""
    state = er.end_run(after(BOTH, REPO_GONE))
    assert er.item_content(state, ["repo"]) == "held"  # an earlier run stored it
    later = er.find_private(state, "repo")
    assert er.item_content(later, ["repo"]) == "deleted_when_found"
    assert er.item_content(later, ["repo", "transcript"]) == "deleted_when_found"
    assert er.item_content(later, ["transcript"]) == "held"
    with pytest.raises(ValueError, match="has to name"):
        er.item_content(later, [])


@pytest.mark.parametrize("labels", [dict(owners_allow="unanswered"), dict(owners_allow="no"), dict(access="never_granted"),
                                    dict(employer="yes", owners_allow="not_needed", run_approved="yes"),
                                    dict(employer="yes", owners_allow="yes", run_approved="no")])
def test_a_source_missing_any_answer_is_left_out_whole(labels: dict[str, str]) -> None:
    """Reading the developer's part of a mixed source is what kept failing the independent checks."""
    left_out = source(**labels)
    state = after((left_out,))
    assert state.of("repo") == "not_read"
    assert not er.evaluate(state, choice(record(excerpt="own_part"))).judgment
    with pytest.raises(ValueError, match="without its permissions"):
        er.read_again(state, "repo")
    with pytest.raises(ValueError, match="never read"):
        er.find_private(state, "repo")


def writers() -> Iterator[Any]:
    for says in ("none", "conflicting"):
        yield answer(says)
    for says in ("wrote_without_agent", "agent_wrote"):
        yield answer(says)
        yield answer(says, "not_said", shown("transcript"))


def test_only_a_named_part_of_a_shared_commit_can_count() -> None:
    """No sign, answer, or settled conflict stands in for the developer saying what
    they wrote, and nothing makes a commit count that doesn't name them."""
    states = [after(BOTH, seq) for seq in ((), WITHDRAW_TRANSCRIPT, TRANSCRIPT_GONE, REPO_GONE)]
    counted = 0
    for names, named, kind, writer, signs, settled, state in itertools.product(
            ("yes", "unidentified", "no"), ("no", "yes"), ("code", "words"), writers(), ((), SIGN), ("no", "yes"), states):
        one = record(kind, commit=commit(*signs, another="yes", names=names), named_part=named, writer=writer,
                     settled=settled, excerpt="own_part")
        result = er.evaluate(state, choice(one))
        assert (named == "yes" and names != "no") or (result.judgment, result.coding) == (False, False)
        counted += result.judgment
    assert counted


def test_a_source_without_storage_drops_its_choices_when_the_run_ends() -> None:
    """#1438 asked what such a source leaves behind. Nothing that counts, in any later run."""
    state = after((REPO, source("transcript", storage="never_granted")))
    silent = choice(record(writer=SILENT, signs=SIGN))
    assert er.evaluate(state, silent).judgment
    ended = er.end_run(state)
    assert ended.of("transcript") == "deleted" and ended.of("repo") == "held"
    for chosen in (silent, choice(record(signs=SIGN)), choice(SETTLED)):
        assert not er.evaluate(ended, chosen).judgment
        assert not er.evaluate(er.read_again(ended, "transcript"), chosen).judgment
    assert er.evaluate(ended, choice(record())).judgment


def test_a_named_part_limits_what_a_coding_claim_covers() -> None:
    """Example 2b. Nothing from the colleague's part is credited to the developer."""
    sources, chosen, *_ = EXAMPLES["2b"]
    assert er.evaluate(after(sources), chosen).coding_scope == "named_part"
    assert er.evaluate(after(sources), choice(record())).coding_scope == "whole_record"


MARKED = dict(signs=(shown("repo"),))  # the marker is on the commit
UNKNOWN_ADDRESS, COLLEAGUES = commit(names="unidentified"), commit(names="no")
FINDING_3 = [
    ("no sign, wrote it, proposed", choice(record()), ("human_authored",), True, True),
    ("wrote it, not asked about shaping", choice(record(), contributions=()), ("human_authored",), False, False),
    ("marked, agent wrote it, proposed", choice(record(writer=AGENT, **MARKED)), ("ai_assisted",), True, False),
    ("marked, only accepted", choice(record(writer=AGENT, **MARKED), contributions=(answer("accepted_only"),)),
     ("ai_assisted",), False, False),
    ("marked, transcript shows the agent went first", choice(record(writer=AGENT, **MARKED), shaping_conflict="yes"),
     ("ai_assisted",), False, False),
    ("marked, turned down the queue", choice(record(writer=AGENT, **MARKED), contributions=(answer("turned_down"),)),
     ("ai_assisted",), True, False),
    ("marked, says they wrote it", choice(record(**MARKED)), ("unknown_conflict",), False, False),
    ("marked, then corrected", choice(record(settled="yes", **MARKED)), ("human_authored",), True, True),
    ("can't remember who wrote it", choice(record(writer=SILENT)), ("unknown",), False, False),
    ("two answers about shaping", choice(record(), shaping_conflict="yes"), ("human_authored",), False, False),
    ("a message and the code it led to", choice(record("words"), record(writer=AGENT, **MARKED), shaping_conflict="yes"),
     ("human_authored", "ai_assisted"), False, False),
    ("words: a typed correction", choice(record("words"), contributions=(answer("turned_down"),)),
     ("human_authored",), True, False),
    ("words: a review comment an agent drafted", choice(record("words", **MARKED)), ("unknown_conflict",), False, False),
    ("words: go ahead", choice(record("words"), contributions=(answer("accepted_only"),)), ("human_authored",), False, False),
    ("marked, unidentified address", choice(record(commit=UNKNOWN_ADDRESS, writer=SILENT, **MARKED)),
     ("unknown_identity",), False, False),
    ("their old address", choice(record(commit=UNKNOWN_ADDRESS)), ("human_authored",), True, True),
    ("a third party's commit", choice(record(commit=COLLEAGUES, writer=SILENT)), ("third_party",), False, False),
    ("a third party's commit, their own agent", choice(record(commit=COLLEAGUES, writer=AGENT)),
     ("unknown_conflict",), False, False),
]


@pytest.mark.parametrize("rules", ["DRAFT", "CORRECTED"])
@pytest.mark.parametrize("case", FINDING_3, ids=[c[0] for c in FINDING_3])
def test_finding_3s_results_still_hold(case: tuple, rules: str) -> None:
    """#1304's results table, rebuilt from its report since its scripts are gone."""
    _, chosen, groups, judgment, coding = case
    result = er.evaluate(after((REPO,), rules=getattr(er, rules)), chosen)
    assert (result.groups, result.judgment, result.coding) == (groups, judgment, coding)


def test_turning_a_proposal_down_supports_only_that_claim() -> None:
    """Finding 3's queue example. It isn't a claim that they prefer the cron job."""
    turned_down = FINDING_3[5][1]
    assert er.evaluate(after((REPO,)), turned_down).about == ("turned_down",)


@pytest.mark.parametrize("rules", ["DRAFT", "CORRECTED"])
def test_finding_6s_six_problems_stay_fixed(rules: str) -> None:
    """The six defects two earlier reviews found, in the order the report lists them."""
    r = getattr(er, rules)
    employer = source("employer", employer="yes", owners_allow="unanswered", run_approved="yes")
    assert after((employer,), rules=r).of("employer") == "not_read"  # 1. public, answers missing

    prompted = answer("proposed", "no", shown("transcript"))
    lost = after(BOTH, WITHDRAW_TRANSCRIPT, r)
    assert not er.evaluate(lost, choice(record(), contributions=(prompted,))).judgment  # 2. the answer's only source

    assert not er.evaluate(lost, choice(record(signs=SIGN))).judgment  # 3. a sign that's lost doesn't free the choice
    assert er.evaluate(lost, choice(record(writer=answer("someone_else")))).groups == ("third_party",)

    assert after((source(owners_allow="unanswered"),), rules=r).of("repo") == "not_read"  # 4. a client's answers missing

    gone = after(BOTH, (*REPO_GONE, *TRANSCRIPT_GONE), r)
    assert not er.evaluate(gone, choice(record(shows_choice="no", excerpt="own_part"))).judgment  # 5. another choice's
    kept = answer("proposed", "no", shown("repo", "yes"))
    reason = answer("reasoned", "no", shown("transcript"))
    both = choice(record(excerpt="own_part"), contributions=(kept, reason))
    assert er.evaluate(gone, both).about == ("proposed",)  # 5. and one part of an answer lapses alone

    unapproved = replace(employer, owners_allow="yes", run_approved="no")
    assert after((unapproved,), rules=r).of("employer") == "not_read"  # 6. approval doesn't carry over
    assert after((replace(unapproved, run_approved="yes"),), rules=r).of("employer") == "held"


@pytest.mark.parametrize("labels", [dict(alternative="no"), dict(alternative="unknown"), dict(constraint="found"),
                                    dict(constraint="unknown"), dict(independent="no")])
def test_another_explanation_stops_a_choice_from_counting(labels: dict[str, str]) -> None:
    """Step 5 doesn't change, and an unknown constraint isn't the same as none."""
    assert not er.evaluate(after((REPO,)), choice(record(), **labels)).judgment


# The sweep. Content depends only on the sources and the events, so the states are
# built once and every choice is evaluated in each.
SINGLE = [(s, what) for s in ("repo", "transcript") for what in (*er.LOSSES, "private_found")]
SEQUENCES: list[tuple] = [(), *((s,) for s in SINGLE), *itertools.permutations(SINGLE, 2)]
PERMISSION_LOST = {"access_withdrawn", "storage_ended", "private_found"}


def sweep_choices() -> Iterator[Any]:
    """The code and its message share one commit, so another author covers both."""
    words: list[Any] = [None]
    for writer, kept, named in itertools.product((SILENT, WROTE, AGENT), ("none", "own_part"), ("no", "yes")):
        words.append(record("words", writer=writer, excerpt=kept, named_part=named))
    contributions = [(answer("proposed"),), (answer("proposed", "not_said", shown("transcript")),)]
    signs = [(), SIGN, KEPT_SIGN, (shown("repo"),)]
    for (another, named), writer, sign, kept, limits in itertools.product(
            (("no", "no"), ("yes", "no"), ("yes", "yes")), writers(), signs, ("none", "own_part", "other_part"), ((), SIGN)):
        for settled, message, given in itertools.product(("no", "yes") if sign else ("no",), words, contributions):
            on_commit = commit(*sign, another=another)
            code = record(commit=on_commit, writer=writer, named_part=named, settled=settled, excerpt=kept)
            both = (code,) if message is None else (code, replace(message, commit=on_commit))
            yield choice(*both, contributions=given, limits=limits)


def as_if_never_read(chosen: Any, lost: str) -> Any:
    """The same choice with everything the lost source showed taken out by hand, or
    `None` if no record is left."""
    def strip(a: Any) -> Any:
        rests_on_it = a.remembered != "yes" and any(s.source == lost for s in a.shown)
        return replace(a, says="none", shown=()) if rests_on_it else a

    def without(signs: tuple) -> tuple:
        return tuple(s for s in signs if s.source != lost)

    records = tuple(replace(r, writer=strip(r.writer), signs=without(r.signs),
                            commit=replace(r.commit, signs=without(r.commit.signs)))
                    for r in chosen.records if r.source != lost)
    given = tuple(a for a in chosen.contributions if a.remembered == "yes" or all(s.source != lost for s in a.shown))
    return replace(chosen, records=records, contributions=given, limits=without(chosen.limits)) if records else None


def code_backs_it(chosen: Any, events: tuple) -> bool:
    """Statement 4 from the raw labels, without the script's own support rules."""
    how = {what for where, what in events if where == "repo"}
    if how & PERMISSION_LOST:
        return False
    return any(r.kind == "code" and r.writer.says == "wrote_without_agent"
               and (r.commit.another_person == "no" or r.named_part == "yes")
               and ("gone" not in how or r.excerpt == "own_part") for r in chosen.records)


def broken_statements(rules: Any, every: int = 1) -> tuple[dict[int, int], set[bool]]:
    """How many combinations break each of the issue's five statements, and the
    judgment results that came up. `every` skips choices, for rules that are broken on
    purpose, where one combination is enough."""
    broken = dict.fromkeys(range(1, 6), 0)
    states = {seq: after(BOTH, seq, rules) for seq in SEQUENCES}
    for seq, state in states.items():
        broken[1] += any(what == "private_found" and state.of(where) != "deleted_when_found" for where, what in seq)
        broken[5] += len(seq) == 2 and state.content != states[seq[::-1]].content
    seen: set[bool] = set()
    for chosen in itertools.islice(sweep_choices(), None, None, every):
        cache: dict[Any, Any] = {}
        unread = {lost: as_if_never_read(chosen, lost) for lost in ("repo", "transcript")}

        def counts(seq: tuple) -> tuple[bool, bool]:
            state = states[seq]
            key = (state.content, state.readable)
            if key not in cache:
                result = er.evaluate(state, chosen)
                cache[key] = (result.judgment, result.coding)
            return cache[key]

        for seq in SEQUENCES:
            now = counts(seq)
            seen.add(now[0])
            broken[4] += now[1] and not code_backs_it(chosen, seq)
            if seq:
                before = counts(seq[:-1])
                broken[3] += any(n and not b for n, b in zip(now, before))
            if len(seq) == 2:
                broken[5] += now != counts(seq[::-1])
            for lost in {where for where, what in seq if what == "access_withdrawn"}:
                if any(now):
                    other = er.evaluate(states[seq], unread[lost]) if unread[lost] else None
                    broken[2] += other is None or (now[0] and not other.judgment) or (now[1] and not other.coding)
    return broken, seen


def test_the_five_statements_hold_for_every_combination() -> None:
    """The examples check the cases someone thought of. This searches the rest, over
    every order of up to two events. Known limits 10 and 11 are outside it, since
    nothing here deletes the list of dropped choices or a contrary choice."""
    broken, seen = broken_statements(er.CORRECTED)
    assert broken == dict.fromkeys(range(1, 6), 0)
    assert seen == {True, False}


def test_the_sweep_can_fail(monkeypatch: pytest.MonkeyPatch) -> None:
    """A sweep that passes whatever the rules are proves nothing."""
    draft, _ = broken_statements(er.DRAFT, every=11)
    assert draft[1] and draft[2] and draft[4]

    real_group, real_lose = er.group, er.lose

    def forgets_lost_signs(state: Any, one: Any) -> str:
        live = tuple(s for s in one.commit.signs if state.supports(s))
        return real_group(state, replace(one, commit=replace(one.commit, signs=live)))

    def brings_content_back(state: Any, where: str, what: str) -> Any:
        lost = real_lose(state, where, what)
        if what != "gone":
            return lost
        return replace(lost, content=tuple("held" if s.id == where else c for s, c in zip(state.sources, lost.content)))

    with monkeypatch.context() as patch:
        patch.setattr(er, "group", forgets_lost_signs)
        forgetful, _ = broken_statements(replace(er.CORRECTED, lost_limit_drops_choice=False), every=11)
        assert forgetful[3]
    monkeypatch.setattr(er, "lose", brings_content_back)
    reordered, _ = broken_statements(er.CORRECTED, every=11)
    assert reordered[5]


GROUPS = {"Human-authored": ("human_authored",), "AI-assisted": ("ai_assisted",),
          "Third party, or any Unknown group": ("third_party", "unknown", "unknown_conflict", "unknown_identity"),
          "Any group": ("human_authored", "ai_assisted", "third_party", "unknown", "unknown_conflict", "unknown_identity")}
CELLS = {"Yes": (True,), "No": (False,), "Yes or no": (True, False), "Code": ("code",), "Words": ("words",),
         "Code or words": ("code", "words")}
TABLE_HEADER = ["Who wrote the record", "The record still shows the choice", "What it is", "Judgment", "Coding"]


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


BY_GROUP = {"human_authored": {}, "ai_assisted": dict(writer=AGENT), "third_party": dict(commit=COLLEAGUES, writer=SILENT),
            "unknown": dict(writer=SILENT), "unknown_conflict": dict(writer=answer("conflicting")),
            "unknown_identity": dict(commit=UNKNOWN_ADDRESS, writer=SILENT)}


def test_the_procedures_decision_table_matches_the_script() -> None:
    """Two copies of a rule drift. The table is what a person follows, and the script is what #1438 calls."""
    table = decision_table()
    assert set(table) == set(itertools.product(BY_GROUP, (True, False), ("code", "words")))
    for (who, supported, kind), expected in table.items():
        chosen = choice(record(kind, **BY_GROUP[who]))
        result = er.evaluate(after((REPO,), () if supported else REPO_GONE), chosen)
        assert result.groups == (who,)
        assert (result.judgment, result.coding) == expected, (who, supported, kind)


SHARED_HEADER = ["What the developer says they wrote themselves, without an agent", "It shows the choice",
                 "Judgment", "Coding"]
SAID = {"Nothing, or no answer": [record(k, commit=SHARED, writer=w) for k in ("code", "words") for w in (SILENT, AGENT)],
        "Everything in the commit": [record(k, commit=SHARED) for k in ("code", "words")],
        "Code they point out": [record(commit=SHARED, named_part="yes")],
        "The message": [record("words", commit=SHARED, named_part="yes")]}


def test_the_shared_commit_table_matches_the_script() -> None:
    """The first correction said it for judgment and left it out for coding, so the
    table credited a colleague's code to the developer."""
    seen = set()
    for said, shows, judgment, coding in table_rows(SHARED_HEADER):
        for one, visible in itertools.product(SAID[said], CELLS[shows]):
            result = er.evaluate(after((REPO,)), choice(replace(one, shows_choice="yes" if visible else "no")))
            assert (result.judgment, result.coding) == (CELLS[judgment][0], CELLS[coding][0]), (said, shows)
            seen.add((said, visible))
    assert seen == set(itertools.product(SAID, (True, False)))


LOSS_HEADER = ["What happened to the source", "Every choice judged from it", "What the method took from it"]
UNSTORED = source("transcript", storage="never_granted")
HAPPENED = {
    "Content turned up in it without the permission it needs": lambda: after(BOTH, (("transcript", "private_found"),)),
    "The developer or an owner withdrew access, or the developer took it off the list": lambda: after(BOTH, WITHDRAW_TRANSCRIPT),
    "Storage was withdrawn, or its time ran out": lambda: after(BOTH, (("transcript", "storage_ended"),)),
    "Storage was never granted, and the run ended": lambda: er.end_run(after((REPO, UNSTORED))),
    "It expired, was deleted, or can't be read": lambda: after(BOTH, TRANSCRIPT_GONE)}
FATE = {"Deleted when it's found": "deleted_when_found", "Set aside, then deleted when the storage time runs out": "set_aside",
        "Deleted": "deleted", "Kept while storage lasts": "held"}


def test_the_loss_table_matches_the_script() -> None:
    """One table replaced the rules for each kind of loss. The last two rows change who
    may receive the content, which the script doesn't model."""
    rows = {what: (then, content) for what, then, content in table_rows(LOSS_HEADER)}
    assert {k: v[0] for k, v in rows.items() if k not in HAPPENED} == {
        "Model analysis was withdrawn": "Not affected", "Publication was withdrawn": "Not affected"}
    assert set(HAPPENED) <= set(rows)
    unharmed = choice(record(), limits=KEPT_SIGN)
    for what, state in HAPPENED.items():
        then, content = rows[what]
        assert state().of("transcript") == FATE[content], what
        assert er.evaluate(state(), unharmed).judgment == (then == "See the next table"), what
        assert er.evaluate(state(), choice(record())).judgment, what  # judged from the other source


GONE_HEADER = ["What that source showed", "What happens without a stored excerpt of it"]
GONE = {"A record of the choice": choice(record(), record("words", source="transcript")),
        "What the developer contributed, if they don't say they remember it and no other source shows it": choice(record(), contributions=(
            answer("proposed"), answer("reasoned", "not_said", shown("transcript")))),
        "A sign of an agent, or anything else against the choice or its period": choice(record(), limits=SIGN),
        "The developer's answer about who wrote a record, if they don't say they remember it": choice(record(writer=FROM_TRANSCRIPT))}


def test_the_table_for_a_source_thats_gone_matches_the_script() -> None:
    """Treating every loss the same way would drop a choice whenever a transcript expired."""
    rows = dict(table_rows(GONE_HEADER))
    assert set(rows) == set(GONE)
    for what, chosen in GONE.items():
        result = er.evaluate(after(BOTH, TRANSCRIPT_GONE), chosen)
        assert result.judgment == {"It stops counting, and the rest of the choice stays": True,
                                   "The choice is dropped": False}[rows[what]], what
        assert "reasoned" not in result.about


def test_a_label_the_procedure_doesnt_name_is_refused() -> None:
    """A typo read as the nearest value could grant a permission."""
    for bad in ("Granted", "", None, True):
        with pytest.raises(ValueError, match="Source.access"):
            source(access=bad)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="Record.writer"):
        record(writer=answer("wrote"))
    with pytest.raises(ValueError, match="Choice.contributions"):
        choice(record(), contributions=(answer("agreed"),))
    with pytest.raises(ValueError, match="isn't a tuple"):
        record(signs=shown("repo"))
    with pytest.raises(ValueError, match="disagree about commit"):
        choice(record(), record("words", commit=SHARED))
    state = after((REPO,))
    with pytest.raises(ValueError, match="loss"):
        er.lose(state, "repo", "expired")
    with pytest.raises(ValueError, match="isn't in the source list"):
        er.evaluate(state, choice(record(source="elsewhere")))
    with pytest.raises(ValueError, match="share an ID"):
        er.read((REPO, REPO))


@pytest.mark.parametrize("cls", ["Source", "Shown", "Answer", "Commit", "Record", "Choice"])
def test_a_label_left_out_is_refused(cls: str) -> None:
    """A default would read a forgotten permission as granted, so no label has one."""
    whole = {"Source": REPO, "Shown": shown("repo"), "Answer": WROTE, "Commit": ALONE, "Record": record(),
             "Choice": choice(record())}[cls]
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

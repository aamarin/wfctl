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


def part(id: str = "repo", **labels: str) -> Any:
    base = dict(source=id, owner="developer", private="yes", owner_allows="unanswered", run_approved="no",
                access="granted", storage="granted", known_before_read="yes")
    return er.Part(id=id, **{**base, **labels})


def client(id: str = "client", **labels: str) -> Any:
    """A client's private module in the developer's repository, found partway through a read."""
    return part(id, **{**dict(source="repo", owner="other", known_before_read="no"), **labels})


def shown(id: str, excerpt: str = "no", beside: str = "no") -> Any:
    return er.Shown(part=id, excerpt=excerpt, beside_private_part=beside)


def answer(says: str, remembered: str = "yes", *seen: Any) -> Any:
    return er.Answer(says=says, remembered=remembered, shown=seen)


def commit(other: str = "no", *signs: Any, id: str = "commit") -> Any:
    return er.Commit(id=id, other_human_author=other, signs=signs)


ALONE, COAUTHORED = commit(), commit("yes")
WROTE, AGENT, SILENT = answer("wrote_without_agent"), answer("agent_wrote"), answer("none")


def record(kind: str = "code", **labels: Any) -> Any:
    base: dict[str, Any] = dict(part="repo", commit=ALONE, author="developer", named_part="no", writer=WROTE,
                                signs=(), settled="no", shows_choice="yes", excerpt="none", beside_private_part="no")
    return er.Record(kind=kind, **{**base, **labels})


def choice(*records: Any, **labels: Any) -> Any:
    base: dict[str, Any] = dict(contributions=(answer("proposed"),), shaping_conflict="no", alternative="yes",
                                constraint="none", independent="yes")
    return er.Choice(records=records, **{**base, **labels})


REPO, CLIENT, TRANSCRIPT = part(), client(), part("transcript")
SIGN = (shown("transcript"),)
WITHDRAW_TRANSCRIPT = (("transcript", "access_withdrawn"),)

# Each example: its parts, its choice, its losses, and the judgment, coding, and
# content results issue #1371 lists.
EXAMPLES: dict[str, tuple[tuple, Any, tuple, bool, bool, dict[str, str]]] = {
    "1a": ((REPO, CLIENT), choice(record(part="client")), (), False, False,
           {"client": "deleted_when_found", "repo": "held"}),
    "1b": ((REPO, client(owner_allows="yes")), choice(record(part="client")),
           (("client", "access_withdrawn"),), False, False, {"client": "set_aside"}),
    "2a": ((REPO,), choice(record(commit=COAUTHORED)), (), False, False, {}),
    "2b": ((REPO,), choice(record(commit=COAUTHORED, named_part="yes")), (), True, True, {}),
    "3a": ((REPO,), choice(record(), record("words", excerpt="own_part")), (("repo", "gone"),), True, False, {}),
    "3b": ((REPO,), choice(record(excerpt="own_part"), record("words")), (("repo", "gone"),), True, True, {}),
    "4a": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "4b": ((REPO, TRANSCRIPT), choice(record(writer=AGENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, True, False, {}),
    "4c": ((REPO, TRANSCRIPT), choice(record(signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "5": ((REPO, CLIENT), choice(record(signs=(shown("client"),))), (), False, False,
          {"client": "deleted_when_found"}),
    "6": ((REPO, CLIENT), choice(record(part="client"), record("words", beside_private_part="cleared")), (),
          True, False, {"client": "deleted_when_found", "repo": "held"}),
    "7": ((REPO,), choice(record(commit=COAUTHORED, named_part="yes", excerpt="other_part")),
          (("repo", "gone"),), False, False, {}),
    "8": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, commit=commit("yes", *SIGN))),
          WITHDRAW_TRANSCRIPT, False, False, {}),
    "9": ((REPO, TRANSCRIPT),
          choice(record(writer=SILENT, signs=SIGN), record("words", writer=SILENT, signs=SIGN, excerpt="own_part")),
          (("repo", "gone"), *WITHDRAW_TRANSCRIPT), False, False, {}),
    "10": ((REPO, CLIENT, TRANSCRIPT),
           choice(record(commit=commit("yes", *SIGN), named_part="yes"),
                  record("words", commit=commit("yes", *SIGN), excerpt="own_part")),
           (("repo", "gone"), *WITHDRAW_TRANSCRIPT), False, False, {"client": "deleted_when_found"}),
}

FROM_TRANSCRIPT = answer("agent_wrote", "not_said", shown("transcript"))
SETTLED = record(signs=SIGN, settled="after_seeing_source")
REVIEW = record("words", part="review")

# Examples #1371 doesn't list. Each settles a point its examples leave open.
ADDED: dict[str, tuple[tuple, Any, tuple, bool, bool, dict[str, str]]] = {
    "coauthor beside a sign": ((REPO, TRANSCRIPT),
                               choice(record(writer=SILENT, commit=commit("yes", *SIGN))), (), False, False, {}),
    "coauthor, and an agent wrote it": ((REPO,), choice(record(writer=AGENT, commit=COAUTHORED)), (),
                                        False, False, {}),
    "sign expired": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, signs=SIGN)), (("transcript", "gone"),),
                     False, False, {}),
    "sign expired, excerpt kept": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, signs=(shown("transcript", "yes"),))),
                                   (("transcript", "gone"),), True, False, {}),
    "conflict settled": ((REPO, TRANSCRIPT), choice(SETTLED), (), True, True, {}),
    "conflict settled, then the sign's source withdrawn": ((REPO, TRANSCRIPT), choice(SETTLED), WITHDRAW_TRANSCRIPT,
                                                           False, False, {}),
    "conflict settled again from the limit": ((REPO, TRANSCRIPT),
                                              choice(replace(SETTLED, settled="after_being_told")), WITHDRAW_TRANSCRIPT,
                                              True, True, {}),
    "words not cleared": ((REPO, CLIENT), choice(record("words", beside_private_part="not_answered")), (),
                          False, False, {}),
    "words give it away": ((REPO, CLIENT), choice(record("words", beside_private_part="gives_away")), (),
                           False, False, {}),
    "answer prompted by the transcript": ((REPO, TRANSCRIPT), choice(record(writer=FROM_TRANSCRIPT)),
                                          WITHDRAW_TRANSCRIPT, False, False, {}),
    "answer remembered after the transcript": ((REPO, TRANSCRIPT),
                                               choice(record(writer=replace(FROM_TRANSCRIPT, remembered="yes"))),
                                               WITHDRAW_TRANSCRIPT, True, False, {}),
    "a review the developer wrote": ((part("review"),), choice(REVIEW), (), True, False, {}),
    # Shared authorship. The label in parentheses is the independent check's case.
    "coauthored, only the message left, and nobody said who wrote it": (
        (REPO,), choice(record(commit=COAUTHORED, named_part="yes"), record("words", commit=COAUTHORED, excerpt="own_part")),
        (("repo", "gone"),), False, False, {}),
    "coauthored, and the developer wrote the message": (
        (REPO,), choice(record(commit=COAUTHORED), record("words", commit=COAUTHORED, named_part="yes", excerpt="own_part")),
        (("repo", "gone"),), True, False, {}),
    "coauthored, and only the colleague's code shows it (O4)": (
        (REPO,), choice(record(commit=COAUTHORED, named_part="yes", shows_choice="no", excerpt="other_part"),
                        record("words", commit=COAUTHORED, named_part="yes", excerpt="own_part")),
        (("repo", "gone"),), True, False, {}),
    "coauthored, and an agent wrote the colleague's lines (O2)": (
        (REPO, TRANSCRIPT), choice(record(commit=commit("yes", *SIGN), named_part="yes")), (), False, False, {}),
    "a commit that names only other people": (
        (REPO,), choice(record(author="third_party", commit=COAUTHORED, named_part="yes")), (), False, False, {}),
    "an agent's coauthor line, and a message the developer typed (O5)": (
        (REPO,), choice(record(writer=AGENT, commit=commit("no", shown("repo"))),
                        record("words", commit=commit("no", shown("repo")), excerpt="own_part")),
        (("repo", "gone"),), False, False, {}),
    # What's beside a never-permitted part.
    "own code beside a private part, not cleared (O9)": (
        (REPO, CLIENT), choice(record(excerpt="own_part", beside_private_part="not_answered")), (("repo", "gone"),),
        False, False, {"client": "deleted_when_found"}),
    "own code beside a private part, cleared": (
        (REPO, CLIENT), choice(record(excerpt="own_part", beside_private_part="cleared")), (("repo", "gone"),),
        True, True, {"client": "deleted_when_found"}),
    "a record from another change isn't held back": (
        (REPO, CLIENT), choice(record(beside_private_part="not_answered"), record(commit=commit(id="other"))), (),
        True, True, {"client": "deleted_when_found", "repo": "held"}),
    "an answer that rests on a held-back message": (
        (REPO, CLIENT), choice(record(commit=commit(id="other")),
                               contributions=(answer("proposed", "no", shown("repo", beside="not_answered")),)), (),
        False, False, {}),
}


def after(parts: tuple, losses: tuple = (), rules: Any = None) -> Any:
    state = er.read(parts, rules or er.CORRECTED)
    for lost, how in losses:
        state = er.lose(state, lost, how)
    return state


def differences(name: str, rules: Any) -> list[str]:
    """What an example gives that differs from its listed result."""
    parts, chosen, losses, judgment, coding, content = {**EXAMPLES, **ADDED}[name]
    state = after(parts, losses, rules)
    result = er.evaluate(state, chosen)
    found = [f"judgment {result.judgment}"] * (result.judgment != judgment)
    found += [f"coding {result.coding}"] * (result.coding != coding)
    return found + [f"{p} {state.of(p)}" for p, c in content.items() if state.of(p) != c]


@pytest.mark.parametrize("name", [*EXAMPLES, *ADDED])
def test_each_example_gives_its_listed_result(name: str) -> None:
    """The examples are the agreed behavior. A failure names what came out instead."""
    assert differences(name, er.CORRECTED) == []


def test_the_draft_gets_exactly_the_four_reported_problems_wrong() -> None:
    """The check has to be able to fail. #1304's scripts passed the wording that held
    these four problems, because they tested only what their author thought of."""
    alone = ["1a", "1b", "2a", "2b", "3a", "3b", "4a", "4b", "4c"]
    assert [n for n in alone if differences(n, er.DRAFT)] == ["1a", "2a", "3a", "4a"]


CORRECTIONS = [f.name for f in fields(er.Rules) if f.name != "limits_outlive_their_source"]


@pytest.mark.parametrize("rule", CORRECTIONS)
def test_turning_off_any_one_correction_breaks_something(rule: str) -> None:
    """A correction no example depends on could be lost without a test failing."""
    broken = replace(er.CORRECTED, **{rule: False})
    if rule == "items_name_their_part":  # no example's judgment depends on a note, so check the note
        notes = [er.item_content(after((REPO, CLIENT), rules=r), ["client"]) for r in (er.CORRECTED, broken)]
        assert notes == ["deleted_when_found", "held"]
        return
    assert [n for n in {**EXAMPLES, **ADDED} if differences(n, broken) and not differences(n, er.CORRECTED)]


def test_withdrawn_content_is_set_aside_then_deleted_when_its_time_runs_out() -> None:
    """Example 1b's order. Content that was once permitted still follows step 8."""
    parts, _, losses, *_ = EXAMPLES["1b"]
    state = after(parts, losses)
    assert state.of("client") == "set_aside"
    assert er.lose(state, "client", "storage_ended").of("client") == "deleted"


def test_a_sign_counts_for_judgment_until_its_source_is_withdrawn() -> None:
    """Example 4a before the withdrawal. The sign is allowed support while its source lasts."""
    parts, chosen, _, *_ = EXAMPLES["4a"]
    assert er.evaluate(after(parts), chosen).judgment


def test_only_items_from_the_private_part_are_deleted() -> None:
    """The copy, excerpts, and notes each name their part, so deleting the client's
    leaves the developer's own. An item from both follows the stricter one."""
    state = after((REPO, CLIENT))
    for item in ("copy", "excerpt", "note"):
        assert er.item_content(state, ["client"]) == "deleted_when_found", item
        assert er.item_content(state, ["repo"]) == "held", item
    assert er.item_content(state, ["repo", "client"]) == "deleted_when_found"
    with pytest.raises(ValueError, match="has to name"):
        er.item_content(state, [])


def test_words_with_no_answer_are_deleted_when_the_run_ends() -> None:
    """Holding them back for good would keep a description nobody checked."""
    words = record("words", beside_private_part="not_answered")
    state = after((REPO, CLIENT))
    assert er.record_content(state, words) == "set_aside"
    assert er.record_content(er.end_run(state), words) == "deleted"
    assert er.record_content(state, record("words", beside_private_part="gives_away")) == "deleted_when_found"


def test_a_later_run_holds_back_what_an_earlier_one_stored() -> None:
    """The independent check's O3. The message was stored before anyone knew the change
    held a client's module, so which was read first decided whether it was kept."""
    first = er.end_run(after((REPO,), (("repo", "gone"),)))
    stored = record("words", excerpt="own_part")
    assert er.evaluate(first, choice(stored)).judgment

    later = er.find_in_later_run(first, CLIENT)
    assert later.of("client") == "deleted_when_found"
    for kind in ("words", "code"):
        held = record(kind, excerpt="own_part", beside_private_part="not_answered")
        assert not er.evaluate(later, choice(held)).judgment, kind
        assert er.record_content(later, held) == "set_aside", kind
        assert er.record_content(er.end_run(later), held) == "deleted", kind
        assert er.evaluate(later, choice(replace(held, beside_private_part="cleared"))).judgment, kind
    assert er.evaluate(er.end_run(later), choice(stored)).judgment  # it came from another change


def test_a_part_stored_before_anyone_knew_whose_it_was_is_deleted() -> None:
    """Immediate deletion covers earlier runs. A withdrawal is different, since that
    content was permitted once."""
    module = part("module", source="repo")
    first = er.end_run(after((REPO, module)))
    assert first.of("module") == "held"
    later = er.find_in_later_run(first, client("module"))
    assert later.of("module") == "deleted_when_found" and later.of("repo") == "held"
    assert er.item_content(later, ["module"]) == "deleted_when_found"
    assert er.lose(first, "module", "access_withdrawn").of("module") == "set_aside"
    for known in (REPO, client(known_before_read="yes")):
        with pytest.raises(ValueError, match="nobody permitted"):
            er.find_in_later_run(first, known)


def test_a_coauthored_commit_counts_for_nothing_until_a_contribution_is_named() -> None:
    """The maintainer's rule from 2026-12-28. No sign, answer, or settled conflict stands
    in for the developer saying what they wrote."""
    states = [after((REPO, TRANSCRIPT), seq) for seq in ((), WITHDRAW_TRANSCRIPT, (("repo", "gone"),))]
    counted = 0
    for named, kind, writer, signs, settled, state in itertools.product(
            ("no", "yes"), ("code", "words"), writers(), ((), SIGN),
            ("no", "after_seeing_source", "after_being_told"), states):
        one = record(kind, commit=commit("yes", *signs), named_part=named, writer=writer, settled=settled, excerpt="own_part")
        result = er.evaluate(state, choice(one))
        assert named == "yes" or (result.groups, result.judgment, result.coding) == (("unknown",), False, False)
        counted += result.judgment
    assert counted


def test_a_source_without_storage_stops_supporting_when_the_run_ends() -> None:
    """#1438 asked what such a source leaves behind. Its sign still counts against the choice."""
    unstored = part("transcript", storage="never_granted")
    remembered, silent = choice(record(signs=SIGN)), choice(record(writer=SILENT, signs=SIGN))
    state = after((REPO, unstored))
    assert er.evaluate(state, silent).judgment
    ended = er.end_run(state)
    assert ended.of("transcript") == "deleted" and ended.of("repo") == "held"
    assert not er.evaluate(ended, silent).judgment
    assert er.evaluate(ended, remembered).groups == ("unknown_conflict",)


def test_a_named_part_limits_what_a_coding_claim_covers() -> None:
    """Example 2b. Nothing from the colleague's part is credited to the developer."""
    parts, chosen, *_ = EXAMPLES["2b"]
    assert er.evaluate(after(parts), chosen).coding_scope == "named_part"
    hidden = choice(record(commit=COAUTHORED, named_part="yes", shows_choice="no"))
    assert er.evaluate(after(parts), hidden) == er.Result(False, False, "none", (), ("human_authored",))
    assert er.evaluate(after(parts), choice(record())).coding_scope == "whole_record"


MARKED = dict(signs=(shown("repo"),))  # the marker is on the commit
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
    ("marked, then corrected", choice(record(settled="after_seeing_source", **MARKED)), ("human_authored",), True, True),
    ("can't remember who wrote it", choice(record(writer=SILENT)), ("unknown",), False, False),
    ("two answers about shaping", choice(record(), shaping_conflict="yes"), ("human_authored",), False, False),
    ("a message and the code it led to", choice(record("words"), record(writer=AGENT, **MARKED), shaping_conflict="yes"),
     ("human_authored", "ai_assisted"), False, False),
    ("words: a typed correction", choice(record("words"), contributions=(answer("turned_down"),)),
     ("human_authored",), True, False),
    ("words: a review comment an agent drafted", choice(record("words", **MARKED)), ("unknown_conflict",), False, False),
    ("words: go ahead", choice(record("words"), contributions=(answer("accepted_only"),)), ("human_authored",), False, False),
    ("marked, unidentified address", choice(record(author="unidentified", writer=SILENT, **MARKED)),
     ("unknown_identity",), False, False),
    ("their old address", choice(record(author="unidentified")), ("human_authored",), True, True),
    ("a third party's commit", choice(record(author="third_party", writer=SILENT)), ("third_party",), False, False),
    ("a third party's commit, their own agent", choice(record(author="third_party", writer=AGENT)),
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
    employer = part("employer", owner="employer", private="no", run_approved="yes")
    assert after((employer,), rules=r).of("employer") == "not_read"  # 1. public, answers missing

    prompted = answer("proposed", "no", shown("transcript"))
    lost = after((REPO, TRANSCRIPT), WITHDRAW_TRANSCRIPT, r)
    assert not er.evaluate(lost, choice(record(), contributions=(prompted,))).judgment  # 2. the answer's only source

    assert not er.evaluate(lost, choice(record(signs=SIGN))).judgment  # 3. a limit outlives its source
    someone_else = choice(record(writer=answer("someone_else")))
    assert er.evaluate(lost, someone_else).groups == ("third_party",)

    known_client = client(known_before_read="yes")
    state = after((REPO, known_client), rules=r)
    assert (state.of("client"), state.of("repo")) == ("not_read", "held")  # 4. a client's part, answers missing

    gone = after((REPO, TRANSCRIPT), (("repo", "gone"), ("transcript", "gone")), r)
    assert not er.evaluate(gone, choice(record(shows_choice="no", excerpt="own_part"))).judgment  # 5. another choice's
    kept = answer("proposed", "no", shown("repo", "yes"))
    reason = answer("reasoned", "no", shown("transcript"))
    both = choice(record(excerpt="own_part"), contributions=(kept, reason))
    assert er.evaluate(gone, both).about == ("proposed",)  # 5. and one part of an answer lapses alone

    unapproved = replace(employer, owner_allows="yes", run_approved="no")
    assert after((unapproved,), rules=r).of("employer") == "not_read"  # 6. approval doesn't carry over
    assert after((replace(unapproved, run_approved="yes"),), rules=r).of("employer") == "held"


@pytest.mark.parametrize("labels", [dict(alternative="no"), dict(alternative="unknown"), dict(constraint="found"),
                                    dict(constraint="unknown"), dict(independent="no")])
def test_another_explanation_stops_a_choice_from_counting(labels: dict[str, str]) -> None:
    """Step 5 doesn't change, and an unknown constraint isn't the same as none."""
    assert not er.evaluate(after((REPO,)), choice(record(), **labels)).judgment


# The sweep. Content depends only on the parts and the losses, so the states are
# built once and every choice is evaluated in each.
SWEEP_PARTS = (REPO, CLIENT, TRANSCRIPT)
SINGLE = [(p, how) for p in ("repo", "transcript") for how in er.LOSSES]
SEQUENCES: list[tuple] = [(), *((s,) for s in SINGLE), *itertools.permutations(SINGLE, 2)]


def writers() -> Iterator[Any]:
    for says in ("none", "conflicting"):
        yield answer(says)
    for says in ("wrote_without_agent", "agent_wrote"):
        yield answer(says)
        yield answer(says, "not_said", shown("transcript"))


def sweep_choices() -> Iterator[Any]:
    """The code and its message share one commit, so a coauthor covers both."""
    words: list[Any] = [None]
    for writer, kept, beside, named in itertools.product((SILENT, WROTE, AGENT), ("none", "own_part"),
                                                         ("no", "cleared", "not_answered"), ("no", "yes")):
        words.append(record("words", writer=writer, excerpt=kept, beside_private_part=beside, named_part=named))
    contributions = [(answer("proposed"),), (answer("proposed", "not_said", shown("transcript")),)]
    for where, (other, named), writer, sign, kept in itertools.product(
            ("repo", "client"), (("no", "no"), ("yes", "no"), ("yes", "yes")), writers(),
            (None, "transcript", "client"), ("none", "own_part", "other_part")):
        settling = ("no",)
        if sign and writer.says == "wrote_without_agent":
            settling = ("no", "after_seeing_source", "after_being_told") if sign == "transcript" else ("no", "after_being_told")
        for settled, message, given in itertools.product(settling, words, contributions):
            if message is not None and (message.beside_private_part != "no") != (where == "client"):
                continue
            if message is not None and other == "no" and message.named_part == "yes":
                continue
            signs = (shown(sign),) if sign else ()
            made = commit(other, *(signs if other == "yes" else ()))
            code = record(part=where, commit=made, named_part=named, writer=writer,
                          signs=signs if other == "no" else (), settled=settled, excerpt=kept)
            yield choice(*((code,) if message is None else (code, replace(message, commit=made))), contributions=given)


def as_if_never_read(chosen: Any, lost: str) -> Any | None:
    """The same choice with everything one part showed taken out, or None with no record left."""
    def strip(a: Any) -> Any:
        rests_on_it = a.remembered != "yes" and any(s.part == lost for s in a.shown)
        return replace(a, says="none", shown=()) if rests_on_it else a
    def without(signs: tuple) -> tuple:
        return tuple(s for s in signs if s.part != lost)

    records = tuple(replace(r, writer=strip(r.writer), signs=without(r.signs),
                            commit=replace(r.commit, signs=without(r.commit.signs)))
                    for r in chosen.records if r.part != lost)
    given = tuple(a for a in chosen.contributions if a.remembered == "yes" or all(s.part != lost for s in a.shown))
    return replace(chosen, records=records, contributions=given) if records else None


def code_backs_it(chosen: Any, losses: tuple) -> bool:
    """Statement 4 from the raw labels, without the script's own support rules."""
    how = {loss for lost, loss in losses if lost == "repo"}
    if how & {"access_withdrawn", "storage_ended"}:
        return False
    return any(r.kind == "code" and r.part == "repo" and r.writer.says == "wrote_without_agent"
               and (r.commit.other_human_author == "no" or r.named_part == "yes")
               and ("gone" not in how or r.excerpt == "own_part") for r in chosen.records)


def broken_statements(rules: Any) -> tuple[dict[int, int], set[bool]]:
    """How many combinations break each of the issue's five statements, and the
    judgment results that came up."""
    broken = dict.fromkeys(range(1, 6), 0)
    states = {seq: after(SWEEP_PARTS, seq, rules) for seq in SEQUENCES}
    broken[1] = sum(s.of("client") != "deleted_when_found" for s in states.values())
    seen: set[bool] = set()
    for chosen in sweep_choices():
        cache: dict[Any, Any] = {}

        def counts(seq: tuple) -> tuple[bool, bool]:
            state = states[seq]
            key = (state.content, state.readable)
            if key not in cache:
                result = er.evaluate(state, chosen)
                cache[key] = (result.judgment, result.coding)
            return cache[key]

        unread: dict[str, Any] = {}
        for seq in SEQUENCES:
            now = counts(seq)
            seen.add(now[0])
            broken[4] += now[1] and not code_backs_it(chosen, seq)
            if seq:
                before = counts(seq[:-1])
                broken[3] += any(n and not b for n, b in zip(now, before))
            if len(seq) == 2:
                broken[5] += now != counts(seq[::-1])
            for lost in {p for p, how in seq if how == "access_withdrawn"}:
                if not any(now):
                    continue
                if lost not in unread:
                    unread[lost] = as_if_never_read(chosen, lost)
                other = er.evaluate(states[seq], unread[lost]) if unread[lost] else None
                broken[2] += other is None or (now[0] and not other.judgment) or (now[1] and not other.coding)
    return broken, seen


def test_the_five_statements_hold_for_every_combination() -> None:
    """The examples check the cases someone thought of. This searches the rest, over
    every order of up to two losses. Known limits 10 and 11 are outside it, since
    no loss here deletes a limit or a contrary choice."""
    broken, seen = broken_statements(er.CORRECTED)
    assert broken == dict.fromkeys(range(1, 6), 0)
    assert seen == {True, False}


def test_the_sweep_can_fail(monkeypatch: pytest.MonkeyPatch) -> None:
    """A sweep that passes whatever the rules are proves nothing."""
    draft, _ = broken_statements(er.DRAFT)
    assert draft[1] and draft[2] and draft[4]
    forgetful, _ = broken_statements(replace(er.CORRECTED, limits_outlive_their_source=False))
    assert forgetful[3]

    real = er.lose

    def restores_deleted_content(state: Any, lost: str, how: str) -> Any:
        after_loss = real(state, lost, how)
        if how != "gone" or state.of(lost) != "deleted":
            return after_loss
        content = tuple("held" if p.id == lost else c for p, c in zip(state.parts, after_loss.content))
        return er.State(state.parts, content, state.readable, state.run_over, state.rules)

    monkeypatch.setattr(er, "lose", restores_deleted_content)
    reordered, _ = broken_statements(er.CORRECTED)
    assert reordered[5]


GROUPS = {"Human-authored": ("human_authored",), "AI-assisted": ("ai_assisted",),
          "Third party, or any Unknown group": ("third_party", "unknown", "unknown_conflict", "unknown_identity"),
          "Any group": ("human_authored", "ai_assisted", "third_party", "unknown", "unknown_conflict", "unknown_identity")}
CELLS = {"Yes": (True,), "No": (False,), "Yes or no": (True, False), "Code": ("code",), "Words": ("words",),
         "Code or words": ("code", "words")}
TABLE_HEADER = ["Who wrote the record", "The record is still supported", "What it is", "Judgment", "Coding"]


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


BY_GROUP = {"human_authored": {}, "ai_assisted": dict(writer=AGENT), "third_party": dict(author="third_party", writer=SILENT),
            "unknown": dict(writer=SILENT), "unknown_conflict": dict(writer=answer("conflicting")),
            "unknown_identity": dict(author="unidentified", writer=SILENT)}


def test_the_procedures_decision_table_matches_the_script() -> None:
    """Two copies of a rule drift. The table is what a person follows, and the script is what #1438 calls."""
    table = decision_table()
    assert set(table) == set(itertools.product(BY_GROUP, (True, False), ("code", "words")))
    for (who, supported, kind), expected in table.items():
        chosen = choice(record(kind, **BY_GROUP[who]))
        result = er.evaluate(after((REPO,), () if supported else (("repo", "storage_ended"),)), chosen)
        assert result.groups == (who,)
        assert (result.judgment, result.coding) == expected, (who, supported, kind)


COAUTHORED_HEADER = ["What the developer says they wrote themselves, without an agent", "It shows the choice",
                     "Judgment", "Coding"]
SAID = {"Nothing, or no answer": [record(k, commit=COAUTHORED, writer=w) for k in ("code", "words") for w in (SILENT, AGENT)],
        "Everything in the commit": [record(k, commit=COAUTHORED) for k in ("code", "words")],
        "Code they point out": [record(commit=COAUTHORED, named_part="yes")],
        "The message": [record("words", commit=COAUTHORED, named_part="yes")]}


def test_the_coauthored_commit_table_matches_the_script() -> None:
    """The first correction said it for judgment and left it out for coding, so the
    table credited a colleague's code to the developer (the check's O4)."""
    seen = set()
    for said, shows, judgment, coding in table_rows(COAUTHORED_HEADER):
        for one, visible in itertools.product(SAID[said], CELLS[shows]):
            result = er.evaluate(after((REPO,)), choice(replace(one, shows_choice="yes" if visible else "no")))
            assert (result.judgment, result.coding) == (CELLS[judgment][0], CELLS[coding][0]), (said, shows)
            seen.add((said, visible))
    assert seen == set(itertools.product(SAID, (True, False)))


HELD_HEADER = ["What the developer says about the item", "During the run", "When the run ends"]
CLEARING = {"It gives nothing away about the part": "cleared", "It gives something away": "gives_away",
            "Nothing yet": "not_answered"}
FATE = {"Used": "held", "Kept as before": "held", "Deleted right away": "deleted_when_found",
        "Already deleted": "deleted_when_found", "Held back": "set_aside", "Deleted": "deleted"}


@pytest.mark.parametrize("kind", ["code", "words"])
def test_the_held_back_table_matches_the_script(kind: str) -> None:
    """The first correction held back words only, so a code comment about a client's
    module was kept (the check's O9)."""
    state, answers = after((REPO, CLIENT)), set()
    for says, during, at_the_end in table_rows(HELD_HEADER):
        item = record(kind, beside_private_part=CLEARING[says])
        assert er.record_content(state, item) == FATE[during], says
        assert er.record_content(er.end_run(state), item) == FATE[at_the_end], says
        assert er.evaluate(state, choice(item)).judgment == (during == "Used"), says
        answers.add(says)
    assert answers == set(CLEARING)


def test_a_label_the_procedure_doesnt_name_is_refused() -> None:
    """A typo read as the nearest value could grant a permission."""
    for bad in ("Granted", "", None, True):
        with pytest.raises(ValueError, match="Part.access"):
            part(access=bad)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="Record.writer"):
        record(writer=answer("wrote"))
    with pytest.raises(ValueError, match="Choice.contributions"):
        choice(record(), contributions=(answer("agreed"),))
    with pytest.raises(ValueError, match="isn't a tuple"):
        record(signs=shown("repo"))
    with pytest.raises(ValueError, match="disagree about commit"):
        choice(record(), record("words", commit=COAUTHORED))
    state = after((REPO,))
    with pytest.raises(ValueError, match="loss"):
        er.lose(state, "repo", "expired")
    with pytest.raises(ValueError, match="isn't in the source list"):
        er.evaluate(state, choice(record(part="elsewhere")))
    with pytest.raises(ValueError, match="share an ID"):
        er.read((REPO, REPO))


@pytest.mark.parametrize("cls, label", [("Part", "access"), ("Part", "owner_allows"), ("Part", "storage"),
                                        ("Record", "commit"), ("Commit", "other_human_author"), ("Record", "writer"), ("Answer", "remembered")])
def test_a_label_left_out_is_refused(cls: str, label: str) -> None:
    """A default would read a forgotten permission as granted, so no label has one."""
    whole = {"Part": REPO, "Record": record(), "Commit": ALONE, "Answer": WROTE}[cls]
    labels = {f.name: getattr(whole, f.name) for f in fields(whole) if f.name != label}
    with pytest.raises(TypeError, match=label):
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

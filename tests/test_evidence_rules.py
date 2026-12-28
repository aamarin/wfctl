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


def shown(id: str, excerpt: str = "no") -> Any:
    return er.Shown(part=id, excerpt=excerpt)


def answer(says: str, remembered: str = "yes", *seen: Any) -> Any:
    return er.Answer(says=says, remembered=remembered, shown=seen)


WROTE, AGENT, SILENT = answer("wrote_without_agent"), answer("agent_wrote"), answer("none")


def record(kind: str = "code", **labels: Any) -> Any:
    base: dict[str, Any] = dict(part="repo", author="developer", other_human_author="no", named_part="no", writer=WROTE,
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
    "2a": ((REPO,), choice(record(other_human_author="yes")), (), False, False, {}),
    "2b": ((REPO,), choice(record(other_human_author="yes", named_part="yes")), (), True, True, {}),
    "3a": ((REPO,), choice(record(), record("words", excerpt="own_part")), (("repo", "gone"),), True, False, {}),
    "3b": ((REPO,), choice(record(excerpt="own_part"), record("words")), (("repo", "gone"),), True, True, {}),
    "4a": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "4b": ((REPO, TRANSCRIPT), choice(record(writer=AGENT, signs=SIGN)), WITHDRAW_TRANSCRIPT, True, False, {}),
    "4c": ((REPO, TRANSCRIPT), choice(record(signs=SIGN)), WITHDRAW_TRANSCRIPT, False, False, {}),
    "5": ((REPO, CLIENT), choice(record(signs=(shown("client"),))), (), False, False,
          {"client": "deleted_when_found"}),
    "6": ((REPO, CLIENT), choice(record(part="client"), record("words", beside_private_part="cleared")), (),
          True, False, {"client": "deleted_when_found", "repo": "held"}),
    "7": ((REPO,), choice(record(other_human_author="yes", named_part="yes", excerpt="other_part")),
          (("repo", "gone"),), False, False, {}),
    "8": ((REPO, TRANSCRIPT), choice(record(writer=SILENT, other_human_author="yes", signs=SIGN)),
          WITHDRAW_TRANSCRIPT, False, False, {}),
    "9": ((REPO, TRANSCRIPT),
          choice(record(writer=SILENT, signs=SIGN), record("words", writer=SILENT, signs=SIGN, excerpt="own_part")),
          (("repo", "gone"), *WITHDRAW_TRANSCRIPT), False, False, {}),
    "10": ((REPO, CLIENT, TRANSCRIPT),
           choice(*(record(kind, other_human_author="yes", named_part="yes", signs=SIGN, excerpt=kept)
                    for kind, kept in (("code", "none"), ("words", "own_part")))),
           (("repo", "gone"), *WITHDRAW_TRANSCRIPT), False, False, {"client": "deleted_when_found"}),
}

FROM_TRANSCRIPT = answer("agent_wrote", "not_said", shown("transcript"))
SETTLED = record(signs=SIGN, settled="after_seeing_source")
REVIEW = record("words", part="review")

# Examples #1371 doesn't list. Each settles a point its examples leave open.
ADDED: dict[str, tuple[tuple, Any, tuple, bool, bool, dict[str, str]]] = {
    "coauthor beside a sign": ((REPO, TRANSCRIPT),
                               choice(record(writer=SILENT, other_human_author="yes", signs=SIGN)), (), False, False, {}),
    "coauthor, and an agent wrote it": ((REPO,), choice(record(writer=AGENT, other_human_author="yes")), (),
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
    hidden = choice(record(other_human_author="yes", named_part="yes", shows_choice="no"))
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
    words: list[Any] = [None]
    for writer, kept in itertools.product((SILENT, WROTE, AGENT), ("none", "own_part")):
        words.append(record("words", writer=writer, excerpt=kept))
        words += [record("words", writer=writer, excerpt=kept, beside_private_part=b) for b in ("cleared", "not_answered")]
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
            code = record(part=where, other_human_author=other, named_part=named, writer=writer,
                          signs=(shown(sign),) if sign else (), settled=settled, excerpt=kept)
            yield choice(*((code,) if message is None else (code, message)), contributions=given)


def as_if_never_read(chosen: Any, lost: str) -> Any | None:
    """The same choice with everything one part showed taken out, or None with no record left."""
    def strip(a: Any) -> Any:
        rests_on_it = a.remembered != "yes" and any(s.part == lost for s in a.shown)
        return replace(a, says="none", shown=()) if rests_on_it else a
    records = tuple(replace(r, writer=strip(r.writer), signs=tuple(s for s in r.signs if s.part != lost))
                    for r in chosen.records if r.part != lost)
    given = tuple(a for a in chosen.contributions if a.remembered == "yes" or all(s.part != lost for s in a.shown))
    return replace(chosen, records=records, contributions=given) if records else None


def code_backs_it(chosen: Any, losses: tuple) -> bool:
    """Statement 4 from the raw labels, without the script's own support rules."""
    how = {loss for lost, loss in losses if lost == "repo"}
    if how & {"access_withdrawn", "storage_ended"}:
        return False
    return any(r.kind == "code" and r.part == "repo" and r.writer.says == "wrote_without_agent"
               and (r.other_human_author == "no" or r.named_part == "yes")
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


def decision_table() -> dict[tuple[str, bool, str], tuple[bool, bool]]:
    """The table in step 7 of the procedure. An unknown cell raises, so a reworded row can't be skipped."""
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in PROCEDURE.read_text().splitlines()
            if line.startswith("|")]
    if TABLE_HEADER not in rows:
        return {}
    found: dict[tuple[str, bool, str], tuple[bool, bool]] = {}
    for row in itertools.takewhile(lambda r: r[0] in GROUPS, rows[rows.index(TABLE_HEADER) + 2:]):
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
    state = after((REPO,))
    with pytest.raises(ValueError, match="loss"):
        er.lose(state, "repo", "expired")
    with pytest.raises(ValueError, match="isn't in the source list"):
        er.evaluate(state, choice(record(part="elsewhere")))
    with pytest.raises(ValueError, match="share an ID"):
        er.read((REPO, REPO))


@pytest.mark.parametrize("cls, label", [("Part", "access"), ("Part", "owner_allows"), ("Part", "storage"),
                                        ("Record", "other_human_author"), ("Record", "writer"), ("Answer", "remembered")])
def test_a_label_left_out_is_refused(cls: str, label: str) -> None:
    """A default would read a forgotten permission as granted, so no label has one."""
    whole = {"Part": REPO, "Record": record(), "Answer": WROTE}[cls]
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

"""The session restart's decision, as a pure function (#371).

Every rule in `data-model.md`'s table has a case here, because each one guards a
way the personal restart script this replaced went wrong: clearing after a
handoff turn that wrote nothing (the next session quotes an older handoff as
current), logging "already recycled" for a day over a `/clear` that never took,
and saying nothing at all when there was no pane to type into.

No fixtures: an event log is a list of dicts and a pane is a callable.
"""
from __future__ import annotations

from pathlib import Path

import pytest

from wfctl.session import _restart
from wfctl.session._restart import (
    CLEAR,
    CLEAR_TEXT,
    DEFAULT_THRESHOLD,
    END,
    END_TEXT,
    HOLD,
    HOLD_CHILDREN,
    NOT_TAKEN,
    NOTHING,
    SKIP,
    START_TEXT,
    Decision,
    decide,
    message,
    threshold,
)

S = "session-1"
OVER = DEFAULT_THRESHOLD + 1


def planned(kind: str, session: str = S, children: tuple[str, ...] = ()) -> dict:
    """A recorded decision, shaped as `run_hook` writes one.

    `children` is present only where there are any — an event carrying an empty
    list is a shape production stopped writing, and a fixture that emits it tests
    the reader against a log no version of this code produces.
    """
    event = {"ts": "2026-09-15T12:00:00Z", "event": "session-restart",
             "session": session, "decision": kind}
    if children:
        event["children"] = list(children)
    return event


def sent(text: str, code: int = 0, session: str = S, ts: str = "2026-09-15T12:33:03Z") -> dict:
    return {"ts": ts, "event": "session-restart-send",
            "session": session, "text": text, "exit": code}


def stop(continued: bool = True) -> dict:
    return {"ts": "2026-09-15T12:01:00Z", "event": "end",
            "step": "implement", "continued": continued}


def pane(handle: str | None = "371-x"):
    calls: list[None] = []

    def find() -> str | None:
        calls.append(None)
        return handle

    find.calls = calls  # type: ignore[attr-defined]
    return find


def _no_children() -> list[str]:
    _no_children.calls.append(None)  # type: ignore[attr-defined]
    return []


_no_children.calls = []  # type: ignore[attr-defined]


def run(events: list[dict], tokens: int | None = OVER, limit: int = DEFAULT_THRESHOLD,
        handle: str | None = "371-x", children: tuple[str, ...] = (),
        holder: str = "self") -> Decision:
    return decide(S, tokens, limit, events, pane(handle), lambda: children, lambda: holder)


# --- US1: restart, hand off, clear -------------------------------------------

def test_under_the_threshold_decides_nothing_and_never_asks_workmux() -> None:
    """The reply end that happens hundreds of times a day. Asking workmux there
    would put a subprocess on every one of them."""
    find = pane()
    assert decide(
        S, DEFAULT_THRESHOLD - 1, DEFAULT_THRESHOLD, [], find, _no_children,
        lambda: "self",
    ).kind == NOTHING
    assert find.calls == []  # type: ignore[attr-defined]
    assert _no_children.calls == []  # type: ignore[attr-defined]


def test_an_unreadable_window_decides_nothing() -> None:
    assert run([], tokens=None).kind == NOTHING


def test_reaching_the_threshold_with_no_restart_under_way_sends_end() -> None:
    """At the threshold, not only past it — "reaches" is the spec's word."""
    d = decide(S, DEFAULT_THRESHOLD, DEFAULT_THRESHOLD, [], pane("371-x"), lambda: [], lambda: "self")
    assert d == Decision(END, handle="371-x")
    assert d.texts == [END_TEXT]


def test_a_planned_end_not_yet_sent_decides_nothing() -> None:
    """A person typed in the seconds before the worker ran. Planning `end` again
    would queue a second `/end-session` behind the first."""
    assert run([planned(END)]).kind == NOTHING


def test_a_stop_after_the_end_send_clears() -> None:
    events = [planned(END), sent(END_TEXT), stop()]
    d = run(events)
    assert d == Decision(CLEAR, handle="371-x", end_pos=2)
    assert d.texts == [CLEAR_TEXT, START_TEXT]
    assert events[d.end_pos]["event"] == "end"  # type: ignore[index]


def test_a_stop_before_the_send_is_not_the_handoff() -> None:
    """The handoff has to be newer than the request for it. An `end` from the
    session before — the one whose summary is already on disk — is exactly the
    handoff the restart must not clear on, or the next session quotes it."""
    assert run([stop(), planned(END), sent(END_TEXT)]).kind == HOLD


def test_a_wrapped_up_stop_counts_as_landed() -> None:
    """Clarification Q1. A person ending a held session by hand writes a handoff
    newer than every earlier one, which is the only property the clear needs."""
    assert run([planned(END), sent(END_TEXT), stop(continued=False)]).kind == CLEAR


def test_another_sessions_restart_is_not_this_ones() -> None:
    """After a `/clear` takes, the new session's reply ends read the old
    session's events. They must start fresh rather than inherit its state."""
    events = [planned(END, "old"), sent(END_TEXT, session="old"), stop(),
              planned(CLEAR, "old"), sent(CLEAR_TEXT, session="old")]
    assert run(events).kind == END


def test_end_is_never_planned_twice_for_one_session() -> None:
    """FR-004: still over the threshold after a hold is still one request."""
    events = [planned(END), sent(END_TEXT), planned(HOLD)]
    assert run(events).kind == NOTHING


# --- US2: say so, once, and never retry ---------------------------------------

def test_no_stop_after_the_end_send_holds_once_then_clears_when_it_lands() -> None:
    """State D. The personal script cleared here, and `/start-session` then
    quoted the previous session's handoff as this one's."""
    events = [planned(END), sent(END_TEXT)]
    assert run(events).kind == HOLD
    events.append(planned(HOLD))
    assert run(events).kind == NOTHING
    events.append(stop())
    assert run(events).kind == CLEAR


def test_no_pane_skips_once_per_session() -> None:
    """State E. The personal script logged to a file and the pane showed nothing
    until the harness compacted it anyway."""
    assert run([], handle=None).kind == SKIP
    assert run([planned(SKIP)], handle=None).kind == NOTHING
    assert run([planned(SKIP)], handle="371-x").kind == END


def test_a_landed_handoff_with_no_pane_skips_once() -> None:
    events = [planned(END), sent(END_TEXT), stop()]
    assert run(events, handle=None).kind == SKIP
    events.append(planned(SKIP))
    assert run(events, handle=None).kind == NOTHING


def test_a_planned_clear_not_yet_sent_decides_nothing() -> None:
    """FR-010a, on the clear side."""
    assert run([planned(END), sent(END_TEXT), stop(), planned(CLEAR)]).kind == NOTHING


def test_a_clear_that_exited_zero_and_this_session_is_still_here_is_reported_once() -> None:
    """State F. The pane that grew from 225k to 283k over a day."""
    clear = sent(CLEAR_TEXT)
    events = [planned(END), sent(END_TEXT), stop(), planned(CLEAR), clear]
    d = run(events)
    assert d == Decision(NOT_TAKEN, send=clear)
    events.append(planned(NOT_TAKEN))
    assert run(events).kind == NOTHING


def test_a_clear_that_failed_to_send_is_reported_with_its_exit() -> None:
    clear = sent(CLEAR_TEXT, code=1)
    d = run([planned(END), sent(END_TEXT), stop(), planned(CLEAR), clear])
    assert d == Decision(NOT_TAKEN, send=clear)


def test_an_end_that_failed_to_send_is_reported_and_never_resent() -> None:
    """Clarification Q2. Falling through to hold would blame a model turn that
    never ran; resending types into a pane a person may be using."""
    events = [planned(END), sent(END_TEXT, code=3)]
    assert run(events).kind == NOT_TAKEN
    events.append(planned(NOT_TAKEN))
    assert run(events).kind == NOTHING


def test_turning_the_restart_off_mid_restart_decides_nothing() -> None:
    assert run([planned(END), sent(END_TEXT), stop()], limit=0).kind == NOTHING


# --- #425: children hold the restart before it begins -------------------------

def test_outstanding_children_hold_the_restart_and_never_ask_workmux() -> None:
    """The failure #425 names. Without this the reply end that ends a fan-out
    sends `/end-session restart`, the handoff is written while the panel is still
    out, and the clear two turns later takes its findings with it.

    workmux is not asked because nothing is going to be sent either way."""
    find = pane()
    d = decide(S, OVER, DEFAULT_THRESHOLD, [], find, lambda: ["reviewer r1", "reviewer r2"], lambda: "self")
    assert d == Decision(HOLD_CHILDREN, children=("reviewer r1", "reviewer r2"))
    assert d.texts == []
    assert find.calls == []  # type: ignore[attr-defined]


def test_the_children_hold_is_reported_once_and_then_says_nothing() -> None:
    """A panel of six produces a reply end per report. Saying it once is the same
    rule `skip` and `hold` already follow — the pane would otherwise carry six
    copies of a line that has not changed."""
    events: list[dict] = []
    assert run(events, children=("reviewer r1",)).kind == HOLD_CHILDREN
    events.append(planned(HOLD_CHILDREN, children=("reviewer r1",)))
    assert run(events, children=("reviewer r1",)).kind == NOTHING


def test_the_restart_begins_once_the_last_child_has_reported() -> None:
    """The hold's ordinary exit, and the reason it needs no timer: it is
    re-derived on every reply end and ends when the evidence changes."""
    events = [planned(HOLD_CHILDREN, children=("reviewer r1",))]
    assert run(events, children=()).kind == END


def test_a_panel_reporting_one_at_a_time_does_not_repeat_the_hold() -> None:
    """The set shrinks on every reply end a panel of three produces. Each shrink
    is the same hold with less left in it, and a line per shrink would bury the
    first copy — the one carrying the escape hatch."""
    events = [planned(HOLD_CHILDREN, children=("r1", "r2", "r3"))]
    assert run(events, children=("r2", "r3")).kind == NOTHING
    assert run(events, children=("r3",)).kind == NOTHING


def test_a_second_fan_out_is_held_out_loud_rather_than_silently() -> None:
    """The first version said the hold once per session, not once per fan-out. A
    panel sent after an earlier one had already held left the person with a
    session that would not restart and nothing on screen saying why — and the
    pane message is the only place the escape hatch exists."""
    events = [planned(HOLD_CHILDREN, children=("r1",))]
    assert run(events, children=("r9",)).kind == HOLD_CHILDREN


def test_a_second_fan_out_of_identically_named_children_still_speaks() -> None:
    """Descriptions are all the event records, so two panels named alike are
    indistinguishable by name. The multiset separates them: one more child called
    `reviewer` than the last hold carried is growth whatever they are called."""
    events = [planned(HOLD_CHILDREN, children=("reviewer",))]
    assert run(events, children=("reviewer", "reviewer")).kind == HOLD_CHILDREN


def test_a_new_child_reusing_a_reported_name_speaks_though_the_total_fell() -> None:
    """The case a set difference paired with a rising count could not see, and the
    one the review panel walks into every run: it names its reviewers `r1`, `r2`,
    `r3` each time. Two of three report, a fresh panel starts, and its first child
    is called `r1` again — the set is unchanged and the total has *fallen* from
    three to two, so the old test read a shrinking panel and stayed silent over a
    fan-out nobody had been told about. Counting the names answers both halves."""
    events = [planned(HOLD_CHILDREN, children=("r1", "r2", "r3"))]
    assert run(events, children=("r1", "r1")).kind == HOLD_CHILDREN


def test_a_malformed_children_row_is_read_as_no_children_held() -> None:
    """Every other reader of this log treats a shape it did not write as absent,
    and the safe direction here is to speak: a row `Counter` cannot tally as names
    would otherwise tally its characters and answer a different question."""
    events = [{"event": "session-restart", "session": S,
               "decision": HOLD_CHILDREN, "children": "r1"}]
    assert run(events, children=("r1",)).kind == HOLD_CHILDREN


def test_a_hand_typed_stop_does_not_clear_a_held_pane() -> None:
    """Why the pane message names `/clear` as well. A person taking the escape
    hatch writes a stop, but no *planned* end — so `decide` never reaches the
    branch that sends the clear, falls through to here, and finds the hold
    already recorded. Nothing is sent and nothing further is said, which is why
    half the sequence in that string left them stuck."""
    events = [planned(HOLD_CHILDREN, children=("r1",)), stop()]
    assert run(events, children=("r1",)).kind == NOTHING


def test_a_restart_already_under_way_is_not_held_by_a_later_child() -> None:
    """The boundary this hold does not cross. Once `end` has been sent the
    handoff is written, and `end` is never planned twice — so holding the clear
    would leave no turn able to fold a late child in. The clear is the lesser
    loss, and the case is a session that fans out during its own wrap-up turn."""
    events = [planned(END), sent(END_TEXT), stop()]
    assert run(events, children=("a late reviewer",)).kind == CLEAR


# --- messages -----------------------------------------------------------------

ROOT = Path("/work/371-x")


def test_each_reporting_decision_has_its_contract_text() -> None:
    """The strings in `contracts/hook-session-restart.md`. Pinned because a
    person reads them in the pane with no other context."""
    assert message(Decision(HOLD), ROOT) == (
        "session restart held: /end-session restart recorded no stop — context not "
        "cleared; run /end-session restart yourself, and the hook sends /clear once "
        "the stop is recorded"
    )
    assert message(Decision(SKIP), ROOT) == (
        "session restart skipped: no workmux pane for /work/371-x"
    )
    assert message(Decision(HOLD_CHILDREN, children=("r1", "r2")), ROOT) == (
        "session restart held: 2 subagents still running — context not cleared; "
        "run /end-session restart then /clear yourself if they never report"
    )
    assert message(Decision(NOT_TAKEN, send=sent(CLEAR_TEXT)), ROOT) == (
        "session restart sent /clear at 12:33Z and this session is still here — "
        "run /clear yourself, or /end-session first"
    )
    assert message(Decision(NOT_TAKEN, send=sent(END_TEXT, code=-1)), ROOT) == (
        "session restart never sent /end-session restart (workmux exited -1) — "
        "run it yourself"
    )


def test_a_failed_send_never_claims_it_was_sent() -> None:
    """FR-009. "Sent at 12:33Z" over a `workmux` that exited 1 is the 619 log's
    lie in reverse."""
    text = message(Decision(NOT_TAKEN, send=sent(CLEAR_TEXT, code=1)), ROOT)
    assert text is not None
    assert "never sent /clear" in text
    assert "still here" not in text


def test_one_outstanding_child_is_not_pluralised() -> None:
    """A person reads this line in the pane with nothing else around it, and
    "1 subagents" reads as a bug in the thing that is holding their session."""
    text = message(Decision(HOLD_CHILDREN, children=("r1",)), ROOT)
    assert text is not None
    assert text.startswith("session restart held: 1 subagent still running")


def test_the_children_hold_names_the_escape_hatch_and_no_agent_id() -> None:
    """#425 asks for a decision rather than a timeout, so the line has to say
    what the decision is. The ids are left out deliberately: the harness's own
    launch result calls an agentId internal metadata that must not reach a
    person, and this string is printed in their pane."""
    text = message(Decision(HOLD_CHILDREN, children=("r1", "r2")), ROOT)
    assert text is not None
    assert "run /end-session restart then /clear yourself" in text
    assert "r1" not in text


@pytest.mark.parametrize("kind", [NOTHING, END, CLEAR])
def test_the_deciding_and_sending_kinds_show_nothing(kind: str) -> None:
    assert message(Decision(kind, handle="h"), ROOT) is None


# --- US3: the threshold -------------------------------------------------------

@pytest.mark.parametrize(
    "raw, expected",
    [
        (None, DEFAULT_THRESHOLD),
        ("", DEFAULT_THRESHOLD),
        ("abc", DEFAULT_THRESHOLD),
        ("-5", DEFAULT_THRESHOLD),
        ("1e5", DEFAULT_THRESHOLD),
        ("200_000", DEFAULT_THRESHOLD),
        ("150000", 150000),
        (" 150000 ", 150000),
        ("0", 0),
    ],
)
def test_the_threshold_reads_digits_and_nothing_else(raw: str | None, expected: int) -> None:
    """An unreadable value falls back to the default rather than to off: the
    person setting it was tuning the hook, not removing it."""
    environ = {} if raw is None else {_restart.THRESHOLD_ENV: raw}
    assert threshold(environ) == expected


def test_off_decides_nothing_at_any_size() -> None:
    assert run([], tokens=10_000_000, limit=0).kind == NOTHING


# --- #1107: a restart `wfctl end` would refuse never begins --------------------

# The decision kind as the event log spells it, since the log is the contract a
# later reply end reads back.
HOLD_SESSION = "hold-session"

HOLD_SESSION_TEXT = (
    "session restart held: this conversation has no wfctl session open on this "
    "branch — context not cleared; run /start-session to let the restart go "
    "ahead"
)


@pytest.mark.parametrize("holder", ["other", "none"])
def test_a_conversation_end_would_refuse_gets_a_notice_and_nothing_typed(holder: str) -> None:
    """C1. On `881-testing-replay` the hook typed `/end-session restart` into a
    conversation that didn't hold the branch, `wfctl end` refused, and the pane
    stayed full until a person noticed. `other` covers both another holder and
    this conversation after its own `end`; `none` is a branch nobody started.
    The notice names only `/start-session`, since once the user has run it the
    hook types `/end-session restart` and `/clear` itself (C12), and a user who
    typed them too would race the hook's own sends."""
    d = run([], holder=holder)
    assert d.kind == HOLD_SESSION
    assert d.texts == []
    assert message(d, ROOT) == HOLD_SESSION_TEXT


@pytest.mark.parametrize("holder", ["self", "unknown"])
def test_a_conversation_end_would_accept_restarts_as_before(holder: str) -> None:
    """C2. `unknown` is a host with no session variable, where `wfctl end`
    passes. Holding there would stop every restart on a host nobody wired up,
    which is the opposite of failing safe."""
    d = run([], holder=holder)
    assert d.kind == END
    assert d.texts == [END_TEXT]


def test_the_session_hold_is_said_once_while_end_still_refuses() -> None:
    """C3. Every reply end over the threshold reaches this branch again, and a
    notice on each would bury the one that mattered."""
    assert run([planned(HOLD_SESSION)], holder="other").kind == NOTHING


def test_the_session_hold_comes_before_the_children_hold() -> None:
    """C11. The children notice tells the user to run `/end-session restart`,
    which `wfctl end` refuses for this conversation, so it would send them to a
    command that fails."""
    assert run([], holder="other", children=("reviewer r1",)).kind == HOLD_SESSION


def test_taking_the_branch_over_after_the_hold_lets_the_restart_begin() -> None:
    """C12. The notice tells the user to run `/start-session`. Once they have,
    the earlier hold must not keep the restart from ever starting."""
    d = run([planned(HOLD_SESSION)], holder="self")
    assert d.kind == END
    assert d.texts == [END_TEXT]


def test_a_hold_tells_the_user_the_hook_sends_the_clear() -> None:
    """`hold` is reached only after the hook sent `/end-session restart`, so a
    stop the user types by hand lands after a planned end and the next reply end
    decides `CLEAR`. A notice telling them to `/clear` as well sent a second
    clear, which wiped the `/start-session` the hook had just typed."""
    events = [planned(END), sent(END_TEXT)]
    assert run(events).kind == HOLD
    assert run([*events, planned(HOLD), stop()]).kind == CLEAR
    text = message(Decision(HOLD), ROOT)
    assert text is not None
    assert "/clear yourself" not in text


def test_a_hand_typed_stop_after_the_children_hold_says_nothing_more() -> None:
    """The children notice tells the user to run `/end-session restart` and then
    `/clear`. Their own stop makes the holder read `other`, and the ownership
    check ran first and printed the `hold-session` notice, sending them back to
    `/start-session` when only `/clear` was left to type."""
    events = [planned(HOLD_CHILDREN, children=("r1",)), stop()]
    assert run(events, holder="other", children=("r1",)).kind == NOTHING


def test_a_stop_after_someone_took_the_branch_over_still_gets_the_notice() -> None:
    """The quiet path after a children hold is for this conversation's own
    stop. A `start` between the hold and the `end` means another conversation
    took the branch over and ended it, and staying silent there left this one
    with only the children notice, whose `/end-session restart` the end command
    refuses."""
    took_over = {"ts": "2026-09-15T12:00:30Z", "event": "start", "session_id": "other"}
    events = [planned(HOLD_CHILDREN, children=("r1",)), took_over, stop()]
    assert run(events, holder="other", children=("r1",)).kind == HOLD_SESSION


HOLD_REFUSED_TEXT = (
    "session restart held: /end-session restart recorded no stop, and this "
    "conversation no longer holds the branch — context not cleared; run "
    "/start-session, then /end-session restart, and the hook sends /clear once "
    "the stop is recorded"
)


@pytest.mark.parametrize("holder", ["other", "none"])
def test_a_hold_where_end_now_refuses_names_start_session_first(holder: str) -> None:
    """The hold notice tells the user to run `/end-session restart` themselves.
    When another conversation took the branch over between the hook's send and
    its stop, `wfctl end` refuses that command, and the hook says nothing after
    its one hold, so the user was sent to a command that fails with nothing
    after it to say why."""
    d = run([planned(END), sent(END_TEXT)], holder=holder)
    assert d.kind == HOLD
    assert message(d, ROOT) == HOLD_REFUSED_TEXT


def test_a_hold_where_end_still_accepts_keeps_its_notice() -> None:
    d = run([planned(END), sent(END_TEXT)], holder="self")
    assert d == Decision(HOLD)


def test_start_session_then_a_stop_after_the_refused_hold_clears() -> None:
    """The refused notice's two commands are enough: the user's `start` and then
    their stop land after the planned end, so the next reply end clears."""
    mine = {"ts": "2026-09-15T12:00:40Z", "event": "start", "session_id": S}
    events = [planned(END), sent(END_TEXT), planned(HOLD), mine, stop()]
    assert run(events, holder="other").kind == CLEAR


@pytest.mark.parametrize("holder", ["other", "none"])
def test_no_pane_skips_rather_than_sending_the_user_to_start_session(holder: str) -> None:
    """The ownership hold was decided before the pane lookup, so a conversation
    with no workmux pane was told to run `/start-session` "to let the restart go
    ahead". With no pane the restart can't go ahead, and the `/start-session`
    would take the branch from whichever conversation holds it, for nothing."""
    d = run([], holder=holder, handle=None)
    assert d.kind == SKIP
    assert run([planned(SKIP)], holder=holder, handle=None).kind == NOTHING

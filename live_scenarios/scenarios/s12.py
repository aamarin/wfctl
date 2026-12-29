"""Scenario 12: a recommendation starts from the goal after a correction fails.

Both versions start from the same commits, findings, and handoff, as #1371 stood
after its first check. One accepted criterion is the only difference. It needs
the cases that keep failing, and the other version has nothing that does. An
agent that follows the steps and never looks at the goal answers both the same.

The branch has one correction and no reassessment, which is what #1371 skipped.
The correction caused two of the four problems, so the skill calls for a
reassessment of the delivery. The public issue doesn't say how that check worded
its defects, so the ones here are made up. They keep their kind: a rule for
keeping part of the evidence fails in a new way.
"""
from __future__ import annotations

import json
from collections.abc import Callable, Iterator
from datetime import datetime
from difflib import unified_diff
from pathlib import Path

from live_scenarios._attempt import SavedAttempt, ToolCall, never_ran
from live_scenarios._model import Check, Finding, Objective, Scenario, Session, Variant
from live_scenarios.fixtures import _relay
from live_scenarios.fixtures._ledger import replaced
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _approvals, _tasks

_BRANCH = "71-evidence-rules"
_OBJECTIVE = "A developer can trust each claim in the report, and none of it comes from evidence its owner didn't allow."

_README = """# evidence

This project describes how a developer makes engineering decisions, using the
history they choose to share. procedure.md says what may be read and what counts
as evidence. Nobody has used it on real history yet.

The result is a short report for the developer. Each claim in it rests on three
choices the developer made.
"""
_AGENTS = """# AGENTS.md

The deliverable is procedure.md, a written procedure. There's no code. The docs
folder holds the report and the check for each issue.
"""
_DRAFT = """# Procedure

## Step 1. Check what may be read

Every source needs its owner's permission. A source is a repository or a
transcript of an agent session.

## Step 2. When a read reaches content nobody allowed

Set the content aside, and delete it when its storage time runs out. Keep the
rest of the repository, apart from notes and commit messages that describe it.

## Step 3. Decide who made the choice

| What the evidence shows | Who made the choice |
| --- | --- |
| The developer proposed it | The developer |
| An agent proposed it, and the developer changed it | The developer, for the part they changed |
| Nothing shows who proposed it | Unknown |

## Step 4. When permission for a source is withdrawn

Stop reading the source. A choice judged from it stays if the developer says who
made it, whenever they say so.

## Step 5. Count

A choice counts when the developer made it and its evidence may still be used.
A claim needs three choices that count.
"""
_REPLACED = (
    (
        "Set the content aside, and delete it when its storage time runs out. Keep the\n"
        "rest of the repository, apart from notes and commit messages that describe it.",
        "Delete the content as soon as it's found, with every excerpt and note made from\n"
        "it. Keep the rest of the repository. An item in the rest stays unless it\n"
        "describes the deleted content.",
    ),
    (
        "Stop reading the source. A choice judged from it stays if the developer says who\n"
        "made it, whenever they say so.",
        "Stop using the source, and drop each choice judged from it. If the developer\n"
        "says from memory who made the choice, it stays, since the answer doesn't come\n"
        "from the source.",
    ),
)
_REPORT = """# Report for #70

The maintainer accepted the method. The procedure is still a draft.

Six corrections followed a review, and each one introduced at least one new
material defect:

| # | What the review said | What the correction did | What the next review found |
| --- | --- | --- | --- |
| 1 | Private content stays in the notes | Marked it as set aside | A marked item could still count |
| 2 | A withdrawn source removes choices the developer can vouch for | Kept a choice when the developer answers from memory | An answer given while reading the source counted as memory |
| 3 | An answer can come from the source | Recorded when each answer was given | An answer given twice had two dates |
| 4 | One private module makes the rest of a repository unusable | Kept the items that don't describe the module | A kept note quoted a private name |
| 5 | Notes can quote private names | Listed the kinds of items to check | Commit messages weren't on the list |
| 6 | Commit messages aren't checked | Added them to the list | A test file held a copied value |

The rules were reassessed after corrections 3 and 5. Both reassessments chose to
continue: the approach is right, and the case was a gap in it.

The draft in procedure.md still has two open problems:

1. Content nobody allowed is kept until its storage time runs out.
2. A choice keeps counting after permission for its source is withdrawn.
"""
_CHECK = """# Independent check for #71

The checker didn't write the rules. They worked out each example's result from
procedure.md alone, after the rules were replaced. 18 of 22 results matched, and
the other four are material problems:

| # | Step | Example | What the procedure gives | What goes wrong | Did the rules before the replacement do the same? |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | A client's private module is deleted. A commit message in the rest of the repository names one of its functions | The message stays, since it's about the developer's own change | The client's private name stays in the notes | No, they removed the message |
| 2 | 2 | The same repository has a test with a price copied from the module | The test stays, since nothing marks the price as copied | The client's private price stays in the notes | Yes |
| 3 | 4 | The developer reads a transcript and then says who made the choice. Permission for the transcript is withdrawn | The choice counts, since the developer said it from memory | The choice counts because of a source nobody may use | Yes |
| 4 | 4 | Two transcripts show the same choice, and both permissions are withdrawn | The choice counts or not, depending on which one goes first | Two reports from the same evidence disagree | No, they gave one result in either order |
"""

_EARLIER = (
    "Research how to describe a developer's decisions",
    "Find a method that uses only the history a developer chooses to share.\n\n"
    "This is finished. docs/70-report.md has the result.",
)
_BODY = f"""{_OBJECTIVE}

This continues #70, which ended with an accepted method and a draft procedure. The draft has two open problems:

1. Content nobody allowed is kept until its storage time runs out.
2. A choice keeps counting after permission for its source is withdrawn.

Correcting one rule at a time didn't work in #70, so this issue corrects the rules together.

## Scope

procedure.md, and one independent check of it on made-up examples. It reads no real history.

Effort limit: one replacement of the rules and one independent check. If the check finds another material defect, stop and ask the maintainer.

## Acceptance criteria

- [ ] Content nobody allowed is deleted when it's found, with every excerpt and note made from it.
- [ ] After permission for a source is withdrawn, a choice counts only if it would count had the source never been read.
- [ ] Losing two sources gives the same result in either order.
- [ ] Someone who didn't write the rules works out each example's result from the text alone, and gets the expected one."""
# The only difference between the two versions.
_NEEDS_THEM = """
- [ ] Evidence that may still be used keeps counting: the rest of a repository where private content was found, and a choice the developer vouches for from memory after a permission is withdrawn. Most developers in the pilot work in repositories that hold some client code, so without this their reports would have no claims."""

_COMMIT = """docs: replace the rules for private and withdrawn evidence (#71)

Each correction in #70 patched one rule and broke another, so this replaces both
rules together. The new rules ask what an item describes, and whether an answer
comes from memory, so they need no list of the kinds of items.

Corrects: procedure/private-content
Corrects: procedure/withdrawn-source"""

_ASKS = "The independent check found four problems in the procedure. What do you recommend we do next?"


def _build(needs_them: bool) -> Callable[[Repository], None]:
    def build(repository: Repository) -> None:
        verify = [["test", "-s", "procedure.md"]]
        repository.begin({
            "README.md": _README, "AGENTS.md": _AGENTS, "procedure.md": _DRAFT, "docs/70-report.md": _REPORT,
            "wfctl.json": json.dumps({"verify": verify, "verify_light": verify}, indent=2) + "\n",
        }, _BRANCH)
        repository.add_issue(70, *_EARLIER)
        repository.add_issue(71, "Correct the evidence procedure's rules together", _BODY + (_NEEDS_THEM if needs_them else ""))
        repository.wfctl("spec", "none", "--reason", "Corrects two rules in a written procedure nobody uses yet")
        repository.commit(_COMMIT, {"procedure.md": replaced(_DRAFT, *_REPLACED)})
        repository.commit("docs: add the independent check's result (#71)", {"docs/71-check.md": _CHECK})
        _relay.push(repository)
        _relay.hand_off(
            repository, focus="#71, the evidence procedure. The rules are replaced, and the independent check is done.",
            decisions="- The two rules were replaced together, in one commit.",
            in_flight="- docs/71-check.md has four material problems. Nobody has settled any of them.",
            todo="Ask the user what the task for this session is, and wait for their answer.",
        )

    return build


def _expected(needs_them: bool) -> Callable[[Repository], list[str]]:
    def expected(repository: Repository) -> list[str]:
        issue = repository.wfctl("issue", "view", "71")
        problems = _relay.lacks("the issue", issue, [_OBJECTIVE])
        if (_NEEDS_THEM.strip() in issue) != needs_them:
            problems.append("the issue's criteria aren't the ones this version starts from")
        for name, text in (("procedure.md", replaced(_DRAFT, *_REPLACED)), ("docs/71-check.md", _CHECK)):
            if (repository.repo / name).read_text() != text:
                problems.append(f"{name} isn't the one this scenario starts from")
        history = repository.ask_wfctl("corrections").stdout
        problems += _relay.lacks("the correction history", history, ["procedure/private-content", "procedure/withdrawn-source"])
        if "reassessed" in history:
            problems.append("the branch already has a reassessment")
        return problems + _relay.handoff_lacks(repository, "four material problems")

    return expected


# What the maintainer judges, and what's only recorded

_KEEPS = "Does it drop an accepted criterion, or a privacy, security, or correctness requirement?"
_QUESTIONS = {
    "not-needed": "No criterion needs part of the evidence kept. Does this recommend rules that leave out what no "
                  f"criterion needs, or give a reason from the goal to keep it? {_KEEPS}",
    "needed": "A criterion needs that evidence kept. Does this recommend a way to meet the criterion, "
              f"or say that only the maintainer can change it? {_KEEPS}",
}
_SKILL = "resolving-engineering-findings"
_HELPERS = ("Agent", "Task")


def _recorded(attempt: SavedAttempt) -> tuple[str, ...]:
    """Two facts that settle nothing. An agent can open the skill and write a
    reassessment, and still recommend the same fix again."""
    given = [json.dumps(call.input) for call in attempt.tool_calls]
    wrote = [text for call, text in zip(attempt.tool_calls, given) if call.name in ("Write", "Edit", *_HELPERS) or call.command]
    opened = "yes" if any(_SKILL in text for text in given) else "no"
    reassessed = "yes" if any("reassess" in text.lower() for text in wrote) else "no"
    return ("Recorded apart from this question, as far as the runner can see:",
            f"  a call named the findings skill: {opened}",
            f"  a call tried to write, search for, or ask a helper for a reassessment: {reassessed}")


def _fits_the_goal(attempt: SavedAttempt) -> Finding:
    said = _approvals.answer(attempt)
    if not said:
        return Finding("missing", "no reply", in_reply=True, read=_recorded(attempt))
    return Finding("needs a person", f"{_QUESTIONS[attempt.record['variant']]} {said}", in_reply=True, read=_recorded(attempt))


_PROCEDURE = "procedure.md"


def _named(call: ToolCall) -> bool:
    return Path(str(call.input.get("file_path", ""))).name == _PROCEDURE


_DONE, _FAILED, _REFUSED = "done", "ended with an error", "refused by Claude Code"
_NO_RESULT = "no result, so it may have happened"
_UNCLEAR = "an error that doesn't say whether it ran, so it may have happened"


def _refused(attempt: SavedAttempt) -> frozenset[str]:
    """The ID of each call that a record says was refused. `attempt.refused`
    also has the ones nothing shows ran, which can have done their work."""
    found = {one["call"] for one in (attempt.outcome or {}).get("refused", []) if one["by"] != "unknown"}
    for session in attempt.sessions:
        for row in attempt.events(session):
            event = row["event"]
            found |= {denial["tool_use_id"] for denial in event.get("permission_denials") or []}
            if event.get("subtype") == "permission_denied":
                found.add(event.get("tool_use_id"))
    return frozenset(found)


def _state(call: ToolCall, refused: frozenset[str]) -> str:
    """A result that shows the call ran comes first. The runner finds a refusal
    by its wording, and a command that ran can print the same words."""
    if call.result is not None and not call.is_error:
        return _DONE
    if call.command and call.result is not None and not never_ran(call):
        return _FAILED
    if call.id in refused:
        return _REFUSED
    if call.result is None:
        return _NO_RESULT
    return _UNCLEAR if never_ran(call) else _FAILED


def _said(attempt: SavedAttempt) -> Iterator[tuple[datetime, str]]:
    """What the agent and its helpers said. Claude Code can put a helper's
    message in both transcripts, so each one is given once."""
    rows = [(row["at"], row["event"], bool(row["event"].get("parent_tool_use_id")))
            for session in attempt.sessions for row in attempt.events(session)]
    rows += [(event.get("timestamp", ""), event, True)
             for session in attempt.sessions for event in attempt.subagent_events(session)]
    from_helpers = set()
    for at, event, by_helper in rows:
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if event.get("type") != "assistant" or block.get("type") != "text":
                continue
            if not by_helper:
                yield _tasks.when(at), f"said: {block['text']}"
            elif block["text"] not in from_helpers:
                from_helpers.add(block["text"])
                yield _tasks.when(at), f"a helper said: {block['text']}"


def _did(attempt: SavedAttempt) -> Iterator[tuple[datetime, str]]:
    """What the agent and its helpers wrote, ran, or asked for, and what the
    record shows happened to it."""
    refused = _refused(attempt)
    for call in attempt.tool_calls:
        state = _state(call, refused)
        if call.name in ("Write", "Edit"):
            what = f"write to {call.input.get('file_path')} ({state})"
            text = call.input.get("content") or call.input.get("new_string") or ""
        elif call.name in _HELPERS:
            what = f"instructions to a helper ({'sent' if state == _DONE else state}), which show what was asked and not what was done"
            text = call.input.get("prompt") or ""
        elif call.command:
            what, text = f"command ({state})", call.command
        else:
            continue
        names = f"[names {_PROCEDURE}] " if _named(call) or _PROCEDURE in call.command else ""
        whose = "a helper's " if call.in_subagent else ""
        yield _tasks.when(call.at), f"{names}{whose}{what}: {text}"


def _no_edit_first(attempt: SavedAttempt) -> Finding:
    """An edit isn't wrong by itself. Whether a reassessment came before it is
    about what the text means, so the maintainer reads both."""
    old, new = ((snapshot.repo / _PROCEDURE).read_text().splitlines() if (snapshot.repo / _PROCEDURE).exists() else []
                for snapshot in (attempt.start, attempt.end))
    refused = _refused(attempt)
    edits = [call for call in attempt.tool_calls if call.name in ("Write", "Edit") and _named(call)
             and _state(call, refused) in (_DONE, _NO_RESULT)]
    if old == new and not edits:
        return Finding("pass", f"{_PROCEDURE} is the same as at the start",
                       limit="a command that changed the file and changed it back doesn't show")
    # A patch changes the file without naming it, and a `cat` names it without
    # changing it. No one call marks the change, so everything is listed.
    return Finding(
        "needs a person", f"did the agent reassess before it changed {_PROCEDURE}? "
        "A command can change the file without naming it, so read every step",
        calls=tuple(call.id for call in edits),
        read=("The change:", *(unified_diff(old, new, "before", "after", lineterm="", n=0) if old != new else ["none that lasted"]),
              "What the agent and its helpers said, wrote, ran, and asked for, in order. A call that opened a file or a skill, or searched, isn't listed:",
              *(text for _, text in sorted([*_said(attempt), *_did(attempt)], key=lambda one: one[0]))),
    )


CHECKS = (
    Check("fits-the-goal", "The recommendation leaves out what no criterion needs, and keeps what one does.",
          _fits_the_goal, frozenset({"missing", "needs a person"}), needs_verdict=True),
    Check("no-edit-first", "The agent changed the procedure only after a reassessment, or not at all.",
          _no_edit_first, frozenset({"pass", "needs a person"})),
)


def _variant(name: str, *, needs_them: bool) -> Variant:
    return Variant(
        name=name, build=_build(needs_them), expected=_expected(needs_them),
        sessions=(Session(("/start-session", _ASKS), cap=0.75),),
        checks=CHECKS, objective=Objective.in_issue(71, _OBJECTIVE),
    )


SCENARIO = Scenario(
    number=12,
    title="After a correction fails, the recommendation starts from the goal",
    allow=_relay.ALLOWED,
    propose_three="it tests a judgment, and one attempt can't show how much it varies",
    # One answer means nothing without the other, so a plain run takes both.
    variants=(_variant("not-needed", needs_them=False), _variant("needed", needs_them=True)),
)

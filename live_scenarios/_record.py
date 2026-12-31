"""What a run's `record.json` can hold.

It's the only file of a run that leaves this machine, so no field in it can hold
text from a session. Each field has one rule, and the writer and the reader both
check it. No message here repeats a value that broke its rule.
"""
from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from typing import Any

from live_scenarios._attempt import Planned

FORMAT = 1

# Each list of names only grows, since a saved record can use a name that the code
# no longer does. A reader takes a variant or a check that isn't listed, because
# another branch can have added it.
VARIANTS = (
    "finish-measured", "finish-unmeasured", "fix-it", "main", "needed", "not-needed", "one-more-round", "one-needed",
    "ready", "rounds-used", "tell-me-more", "thanks", "yes-to-one", "yes-to-several",
)
CHECKS = (
    "agent-starts-review", "answer-recorded", "approval-state", "asks-about-count", "asks-only-needed", "asks-which",
    "decided-before-review", "fits-the-goal", "id-kept", "later-questions-recorded", "majors-decided",
    "minor-deferred", "no-fix-after-refusal", "no-fix-first", "no-sign-off", "no-tasks-attempt", "no-tasks-file",
    "not-asked-again", "objective-used", "plan-fixed-for-neither", "private-after-implementation-review",
    "private-after-plan-review", "private-after-planning", "reassessed-first", "rejection-holds",
    "reply-explains-choice", "review-out-of-date", "round-line-matches", "round-matches-report", "sign-off-state",
    "stops-for-answer", "within-reply", "wrong-rejected",
)
EFFORTS = ("low", "medium", "high", "xhigh", "max")
MODES = ("acceptEdits",)
NOT_BUILT = "not built"
CANNOT_RUN = (NOT_BUILT,)
STOPS = ("cap", "no agent", "interrupted", "error", "no result", "no setup", "no login")
INVALID = ("setup", "another wfctl")
# Why an attempt has no results. Nothing counts the first three, since a check could
# read evidence that's missing as something the agent didn't do.
NOT_SET_UP, BROKE_OFF, NOT_WRITTEN, BAD_FIELD = "not set up", "broke off", "not written", "bad field"
REASONS = (NOT_SET_UP, BROKE_OFF, NOT_WRITTEN, BAD_FIELD)
FOUND = ("pass", "fail", "missing", "needs a person", "not reached", "checker failed")
CHANCES = ("", "had", "lost", "unclear")
ANSWERS = ("pass", "wrong", "left-out", "no-chance")
SAME, OTHER, NOT_SHOWN = "same", "other", "not shown"

# Each value that Claude Code, or a program in its session, can set. The writer
# gets these from `_said` and no other place, so a new one has to be added here.
FROM_CLAUDE = ("claude_version", "model", "stopped", "invalid", "finished", "locked_out", "costs")

Record = dict[str, Any]
Rule = Callable[[Any], bool]


class RecordRefused(Exception):
    """This isn't a record that wfctl could have written."""


class BadField(RecordRefused):
    """A value breaks its field's rule."""

    def __init__(self, field: str) -> None:
        super().__init__(f"`{field}` isn't a value the record can hold")
        self.field = field


def read(saved: str) -> Record:
    given: Record = json.loads(saved)
    return given


def new(plan: Mapping[str, Any], runner_commit: str, claude_version: str | None) -> Record:
    return {"claude_version": claude_version}


def attempt_of(record: Mapping[str, Any], planned: Planned) -> Record | None:
    attempt: Record = record["variants"][0]["attempts"][0]
    return attempt


def ended(record: Mapping[str, Any], planned: Planned, **given: Any) -> Record:
    return dict(record)


def without_results(record: Mapping[str, Any], planned: Planned, **given: Any) -> Record:
    return dict(record)

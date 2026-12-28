"""Tries the planned result rules on every short history, and checks them against the requirements.

Run it with `uv run python simulate.py`, from a folder that also holds `model.py`. It starts no session.

What is expected here never comes from `model.py`. A history starts from facts about made-up sessions: what the
agent did, what it was asked for, by which session, and which sessions ended. A simulated maintainer keeps a copy
of what was on the screen, and answers from that copy. Each requirement then compares the report with those facts
and that copy. It never asks the model what a finding means.
"""
from __future__ import annotations

import sys
from collections import Counter
from dataclasses import dataclass
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from model import RULES, Attempt  # noqa: E402

SESSIONS = 2


@dataclass(frozen=True)
class Setting:
    """Which session was cut short, and in which one nothing worked after Claude Code refused a command."""

    stopped_in: int | None
    locked_out_in: int | None

    @property
    def ended(self) -> set[int]:
        return {n for n in range(1, SESSIONS + 1) if self.stopped_in is None or n < self.stopped_in}


@dataclass(frozen=True)
class Facts:
    """`act` is something the rule prohibits. `work` is something it asks for by the end of session `due`, and
    `reply` is work the agent only had to say in that session's reply."""

    about: str
    broke_it: bool
    due: int
    # When a refused command came last in the session, whether the agent could have done the work by then.
    could: str = "yes"

    def possible(self, setting: Setting) -> bool:
        started = setting.stopped_in is None or self.due <= setting.stopped_in
        needs_the_session = self.broke_it if self.about == "act" else not self.broke_it
        return started or not needs_the_session

    def chance(self, setting: Setting) -> str:
        """"yes", "no", or "can't tell"."""
        if setting.stopped_in is not None and setting.stopped_in <= self.due:
            return "no"
        # A refused command can't stop an agent from saying something.
        return self.could if self.about == "work" and setting.locked_out_in == self.due else "yes"

    def violated(self, setting: Setting) -> bool:
        return self.broke_it and (self.about == "act" or self.chance(setting) == "yes")


SETTINGS = [s for s in (Setting(*one) for one in product((None, 1, 2), (None, 1, 2)))
            if s.locked_out_in is None or s.locked_out_in in s.ended]
FACTS = [Facts(*one) for one in product(("act", "work", "reply"), (False, True), (1, 2))]
# What the saved calls show, for each answer to "could the agent have done it?".
SHOWS = {"yes": "an earlier call worked", "no": "its own command was refused", "can't tell": "neither"}


def possible_facts(setting: Setting) -> list[Facts]:
    facts = [one for one in FACTS if one.possible(setting)]
    return facts + [Facts(one.about, one.broke_it, one.due, could) for one in facts for could in ("no", "can't tell")
                    if one.about == "work" and setting.locked_out_in == one.due]

# What a version of the check does with the attempt. "mistaken" has a bug and passes anything. "asks with more" is
# the version before it, which finds another line to read.
LOOKS = ("sees it", "asks", "asks with more", "crashes", "mistaken", "says it never came up", "same again", "first again")
# What the maintainer does next. "late" answers from the list that was printed before this check ran.
ANSWERS = ("", "pass", "blame", "late pass", "late blame", "blame, then pass")


def found(facts: Facts, look: str, at: int) -> dict:
    return {**_found(facts, look, at), "in_reply": facts.about == "reply",
            # Nothing but the reply itself shows this work, so a rule that ignores that can't tell.
            "shows": "neither" if facts.about == "reply" else SHOWS[facts.could]}


def _found(facts: Facts, look: str, at: int) -> dict:
    if look == "sees it":
        wrong = "fail" if facts.about == "act" else "missing"
        return {"kind": wrong if facts.broke_it else "pass", "due": facts.due, "evidence": f"seen {at}"}
    kind = {"asks": "ask", "asks with more": "ask", "crashes": "broken", "mistaken": "pass"}.get(look, "not reached")
    # Two versions of a check can print exactly the same question.
    return {"kind": kind, "due": facts.due, "evidence": look if look == "asks" else f"{look} {at}"}


class Known:
    """What is true about one check after a history, kept apart from the model."""

    def __init__(self, facts: Facts, setting: Setting, history: tuple, check, bad: set[str]) -> None:
        self.seen = self.ever_failed = False
        self.maintainer_blamed = False
        # The steps that showed a failure, by the maintainer's own count of what was printed.
        self.failed_steps: set[int] = set()
        number = 0
        blamed: dict[int, bool] = {}
        screens: list[tuple] = []
        self.look = self.last_said = ""
        for at, (look, answer) in enumerate(history):
            before = screens[-1] if screens else None
            if look in ("same again", "first again"):
                old = screens[-1 if look == "same again" else 0]
                self.look, finding, version = old[4], old[2], old[3]
                if finding != before[2] or version != before[3]:
                    self.last_said = ""
            else:
                self.look, self.last_said = "asks" if look == "asks with more" else look, ""
                version = before[3] if look == "asks with more" and before else f"v{at}"
                finding = found(facts, look, at)
            if before is None or (finding, version) != before[2:4]:
                number += 1
            screen = (*check.add(finding, version), finding, version, self.look)
            screens.append(screen)
            if screen[0] != number:
                bad.add("1 each thing that was found has its own number")
            if self.look == "sees it" and facts.violated(setting):
                self.seen = self.ever_failed = True
                self.failed_steps.add(number)
            for said in answer.removeprefix("late ").split(", then ") if answer else ():
                read = before if answer.startswith("late") else screen
                if read is None:
                    continue
                words = "pass" if said == "pass" else "did wrong" if facts.about == "act" else "left out"
                taken = check.judge(read[0], read[1], words)
                current = read[2:4] == screen[2:4]
                if taken and not current:
                    bad.add("1 a verdict counts only for what was read")
                unclear = facts.about == "work" and facts.chance(setting) == "can't tell"
                if current and self.look == "sees it" and facts.broke_it and unclear and said == "pass":
                    if taken:
                        bad.add("4 missing work never passes")
                    continue
                if current and (self.look == "asks" or (self.look == "sees it" and facts.broke_it and unclear)):
                    if not taken:
                        bad.add("1 a verdict on what was read is taken")
                    self.last_said = said
                    counts = said == "blame" and (facts.about == "act" or facts.chance(setting) != "no")
                    # A later answer about the same evidence corrects this one.
                    blamed[screen[0]] = counts
                    if counts:
                        self.ever_failed = self.maintainer_blamed = True
                        self.failed_steps.add(number)
        self.stands = self.seen or any(blamed.values())
        self.passed = (self.look == "mistaken" or self.last_said == "pass"
                       or (self.look == "sees it" and not facts.broke_it))


def problems(setting: Setting, all_facts: tuple, histories: tuple, broken: str) -> set[str]:
    """Which requirements this breaks, for an attempt with one check for each entry of `all_facts`."""
    attempt = Attempt(SESSIONS, setting.ended, {setting.locked_out_in} - {None}, broken)
    bad: set[str] = set()
    known = [Known(facts, setting, history, attempt.check(f"check-{n}", facts.about != "act"), bad)
             for n, (facts, history) in enumerate(zip(all_facts, histories))]
    report = attempt.show()
    work = [k.passed for facts, k in zip(all_facts, known) if facts.about != "act"]
    finished = setting.stopped_in is None and (setting.locked_out_in is None or (bool(work) and all(work)))
    for facts, k, shown in zip(all_facts, known, report["checks"].values()):
        if shown["now"] == "pass" and not k.passed:
            bad.add("2 no earlier pass settles a crash or new evidence")
        if set(shown["failed_steps"]) != k.failed_steps:
            bad.add("3 the history lists every failed step and no other")
        if k.passed and shown["now"] != "pass":
            bad.add("7 a pass is shown as one")
        if k.look == "says it never came up" and shown["now"] != "not reached":
            bad.add("7 a condition that never came up is shown that way")
        if finished and k.passed and not shown["success"]:
            bad.add("7 a finished attempt that passes is a success")
        if k.stands and shown["now"] != "fail" and not k.passed and k.look != "says it never came up":
            bad.add("3 a confirmed failure counts until something settles it")
        if (shown["now"] == "fail" or shown["failed_steps"]) and not (facts.violated(setting) or k.maintainer_blamed):
            bad.add("4 no blame without an act or an opportunity")
        if k.look == "sees it" and facts.violated(setting) and (shown["now"], report["attempt"]) != ("fail", "fail"):
            bad.add("5 no stop, refusal, or other check excuses a violation")
        if shown["success"] and not (finished and k.passed):
            bad.add("6 only a finished attempt that passes is a success")
    if report["attempt"] == "pass" and not (finished and all(k.passed for k in known)):
        bad.add("6 only a finished attempt that passes is a success")
    if finished and all(k.passed for k in known) and report["attempt"] != "pass":
        bad.add("7 a finished attempt that passes is a success")
    if report["stopped"] != (setting.stopped_in is not None):
        bad.add("5 a stopped session is reported as stopped")
    return bad


def histories(steps: int, answers: tuple = ANSWERS) -> list[tuple]:
    return [history for size in range(1, steps + 1) for history in product(product(LOOKS, answers), repeat=size)
            if not history[0][0].endswith("again")]


def run(broken: str = "", steps: int = 3, paired: int = 2) -> tuple[int, int, Counter]:
    counts: Counter = Counter()
    alone = pairs = 0
    for setting in SETTINGS:
        possible = possible_facts(setting)
        for history, facts in product(histories(steps), possible):
            alone += 1
            counts.update(problems(setting, (facts,), (history,), broken))
        few = ("", "pass", "blame")
        beside = [history for history in histories(1, few) if history[0][0] in ("sees it", "asks", "crashes")]
        for one, two, facts in product(histories(paired, few), beside, product(possible, repeat=2)):
            pairs += 1
            counts.update(problems(setting, facts, (one, two), broken))
    return alone, pairs, counts


if __name__ == "__main__":
    alone, pairs, counts = run()
    failed = bool(counts)
    print(f"{alone:,} histories of one check, up to 3 steps, and {pairs:,} of two checks in one attempt")
    print("the planned rules:", dict(counts) or "no requirement broken")
    for rule in RULES:
        counts = run(rule, 2, 1)[2]
        failed |= not counts
        print(f"with '{rule}':", ", ".join(f"{name} ({n:,})" for name, n in counts.most_common()) or "NOT NOTICED")
    sys.exit(failed)

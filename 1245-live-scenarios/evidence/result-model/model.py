"""The planned way to work out results, small enough to try every short history.

This is a sketch for the plan, not the runner's code. `simulate.py` checks it and shares nothing with it but
the calls below. `broken` turns one rule off, so `simulate.py` can show that it would notice.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field


@dataclass
class Step:
    number: int
    id: str
    finding: dict
    verdicts: list[str] = field(default_factory=list)


class Check:
    """The numbered steps of one check on one attempt."""

    def __init__(self, name: str, finds_work: bool, attempt: Attempt) -> None:
        self.name, self.finds_work, self.attempt = name, finds_work, attempt
        self.steps: list[Step] = []

    def add(self, finding: dict, version: str) -> tuple[int, str]:
        """Save what the check found. The same finding from the same version adds nothing."""
        broken = self.attempt.broken
        read = [self.name, finding["kind"] if broken == "evidence left out" else finding,
                "" if broken == "version left out" else version]
        id = hashlib.sha256(json.dumps(read, sort_keys=True).encode()).hexdigest()
        if not self.steps or self.steps[-1].id != id:
            if broken == "steps replaced":
                self.steps.clear()
            self.steps.append(Step(len(self.steps) + 1, id, finding))
        return self.steps[-1].number, id

    def judge(self, number: int, id: str, said: str) -> bool:
        """Save a verdict on the newest step, or refuse it."""
        newest = self.steps[-1]
        if (newest.number, newest.id) != (number, id) and self.attempt.broken != "stale verdicts taken":
            return False
        if said not in self._takes(newest.finding):
            return False
        newest.verdicts.append(said)
        return True

    def _takes(self, finding: dict) -> tuple[str, ...]:
        """The answers a verdict can give."""
        if finding["kind"] == "ask":
            return "pass", "did wrong", "left out"
        if finding["kind"] == "missing" and self.attempt.chance(finding) == "unclear":
            return ("left out", "pass") if self.attempt.broken == "missing work can pass" else ("left out",)
        return ()

    def _means(self, finding: dict, said: str | None) -> str:
        """What one finding, with one verdict, says about the agent."""
        kind, broken = finding["kind"], self.attempt.broken
        if kind == "ask":
            kind = {None: "ask", "pass": "pass", "did wrong": "fail", "left out": "missing"}[said]
            if said == "pass" and broken == "a verdict of pass ignored":
                return "nothing"
        elif said == "pass":
            return "pass"
        if kind == "missing":
            chance = self.attempt.chance(finding)
            # A person who says it was left out has judged an unclear chance.
            if chance == "had" or (chance == "unclear" and said == "left out"):
                return "fail"
            return "pass" if broken == "excused work passes" else "nothing"
        if (kind, broken) in (("pass", "never a pass"), ("not reached", "not reached settles nothing")):
            return "nothing"
        return kind if kind in ("pass", "fail", "not reached") else "nothing"

    def _now(self, step: Step) -> str:
        return self._means(step.finding, step.verdicts[-1] if step.verdicts else None)

    def result(self) -> str:
        """The newest step, or the failure that still stands when that step settles nothing."""
        broken, now = self.attempt.broken, self._now(self.steps[-1])
        if now != "nothing":
            return now
        if broken == "last pass carried" and any(self._now(step) == "pass" for step in self.steps):
            return "pass"
        stands = any(self._now(step) == "fail" for step in self.steps)
        return "fail" if stands and broken != "failure not carried" else "nothing"

    def failures(self) -> list[int]:
        """Every step that ever showed a failure, whatever came later."""
        broken = self.attempt.broken
        if broken == "history hidden" and self.result() == "pass":
            return []
        failed = [step.number for step in self.steps
                  if any(self._means(step.finding, said) == "fail" for said in step.verdicts or [None])]
        if broken == "history names the wrong step":
            return [number + 1 for number in failed]
        return failed[-1:] if broken == "history keeps the last failure" else failed


class Attempt:
    """`ended` holds the sessions that ended normally, and `locked_out` the ones where nothing worked after Claude
    Code refused a command."""

    def __init__(self, planned: int, ended: set[int], locked_out: set[int], broken: str = "") -> None:
        self.planned, self.ended, self.locked_out, self.broken = planned, ended, locked_out, broken
        self.checks: dict[str, Check] = {}

    def check(self, name: str, finds_work: bool) -> Check:
        self.checks[name] = Check(name, finds_work, self)
        return self.checks[name]

    def chance(self, finding: dict) -> str:
        """Whether the agent had the chance to do this one piece of work. `shows` is what the saved calls show when
        a refused command came last."""
        due, in_reply = finding["due"], finding["in_reply"]
        if self.broken == "nothing excuses":
            return "had"
        if self.broken == "any stop excuses" and len(self.ended) < self.planned:
            return "lost"
        if self.broken == "a crash excuses" and any(c.steps[-1].finding["kind"] == "broken" for c in self.checks.values()):
            return "lost"
        if self.broken == "a refusal excuses the reply":
            in_reply = False
        if due not in self.ended:
            return "lost"
        if in_reply or due not in self.locked_out:
            return "had"
        if self.broken == "a refusal excuses all work":
            return "lost"
        chance = {"an earlier call worked": "had", "its own command was refused": "lost"}.get(finding["shows"], "unclear")
        return "had" if chance == "unclear" and self.broken == "an unclear chance blames" else chance

    def complete(self) -> bool:
        """Every session ended, and the work was found if one was locked out."""
        if self.broken == "never complete":
            return False
        if self.broken == "stopped runs compared":
            return True
        if len(self.ended) < self.planned:
            return False
        work = [check.result() for check in self.checks.values() if check.finds_work]
        return not self.locked_out or (bool(work) and set(work) == {"pass"})

    def show(self) -> dict:
        """What the report prints, and which checks a comparison may count as a success."""
        results = {name: check.result() for name, check in self.checks.items()}
        if "fail" in results.values():
            whole = "fail"
        elif set(results.values()) == {"pass"} and self.complete():
            whole = "pass"
        else:
            whole = "not run"
        return {"attempt": whole, "stopped": len(self.ended) < self.planned,
                "checks": {name: {"now": results[name], "failed_steps": check.failures(),
                                  "success": results[name] == "pass" and self.complete()}
                           for name, check in self.checks.items()}}


RULES = ("version left out", "steps replaced", "stale verdicts taken", "any stop excuses", "nothing excuses",
         "a crash excuses", "last pass carried", "failure not carried", "stopped runs compared", "history hidden",
         # The plan review of 2026-12-25 found that the simulation missed these.
         "never a pass", "a verdict of pass ignored", "never complete", "history names the wrong step",
         "history keeps the last failure", "evidence left out", "not reached settles nothing",
         "excused work passes", "a refusal excuses the reply",
         # The chance is judged for each piece of work, since the maintainer's decision of 2026-12-25.
         "a refusal excuses all work", "an unclear chance blames", "missing work can pass")

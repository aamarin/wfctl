"""Count a branch's earlier corrections of one rule, for M2's trigger.

The `resolving-engineering-findings` skill asks for this count before every
fix, and stops a third correction of one rule until the approach is
reassessed (`fix-commit-names-corrected-rule`). The count reads three
trailers a fix commit carries: `Corrects`, `Reassessed`, and `Counted`.

This used to be a recipe of git commands the agent ran and combined by hand.
It broke eight times on #1167, each time on a case the recipe didn't cover,
and twice the agent running it miscounted. Three of those cases came from the
recipe's choice of `git log --grep`, which matches any line of a message, so
an example trailer quoted in a body reset the count. Reading git's parsed
trailers here, and testing the count against real repositories, closes that
class instead of adding a clause for each case.

The count blocks nothing. It reports the number, and the skill says what the
agent does with it.
"""
from __future__ import annotations

import re
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

# Unit and record separators. A message can carry either one, and `_read` refuses
# only the unit separator, since it would shift the fields.
_FIELD = "\x1f"
_VALUE = "\x1e"
_TRAILERS = ("corrects", "reassessed", "counted")
_FORMAT = _FIELD.join([
    "%H",
    "%P",
    "%s",
    "%(trailers:key=Corrects,valueonly,unfold,separator=%x1e)",
    "%(trailers:key=Reassessed,valueonly,unfold,separator=%x1e)",
    "%(trailers:key=Counted,valueonly,unfold,separator=%x1e)",
])
# One component and one rule. `code/003/c1/1` is a finding ID, which gives every
# fix a new name, so no count of it reaches two.
RULE_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*/[a-z0-9]+(?:-[a-z0-9]+)*")
_NONE = "none"
_SET_HEAD = "git remote set-head origin --auto"
_SET_HEAD_HINT = f"; run {_SET_HEAD}"


def _untrusted_line(text: str) -> str:
    # The skill runs the command on wfctl's own `run:` line, so text wfctl
    # didn't write, such as a trunk name from `wfctl.json`, git's stderr, or a
    # commit subject, is printed on one line and can't start a line of its own.
    # Stricter than `cli._one_line`: every whitespace character but the space
    # is also unprintable, so this one check turns line breaks such as U+2028
    # and control characters such as ESC into spaces.
    printable = "".join(ch if ch.isprintable() else " " for ch in text)
    return " ".join(printable.split())


class CountNotRun(Exception):
    """git couldn't show the branch's whole history, so there is no count.

    Never read as zero: a shallow clone or a missing trunk can hide an earlier
    correction while every git command still succeeds, and a zero there lets
    a third correction through with no reassessment.
    """

    def __init__(self, reason: str, remedy: str | None = None) -> None:
        reason = _untrusted_line(reason)
        super().__init__(reason)
        self.reason = reason
        self.remedy = remedy


class BadJudgment(Exception):
    """The `--counted` answer names a commit the count can't take."""

    def __init__(self, message: str) -> None:
        super().__init__(_untrusted_line(message))


@dataclass(frozen=True)
class Commit:
    sha: str
    subject: str
    parents: tuple[str, ...]
    corrects: tuple[str, ...]
    reassessed: tuple[str, ...]
    counted: tuple[str, ...]

    @property
    def short(self) -> str:
        return self.sha[:8]


@dataclass
class Count:
    """The earlier corrections of `names`, and what is still undecided.

    `tagged` are the commits whose `Corrects` trailer names the rule since
    the latest reassessment, which itself counts, since a reassessment
    restarts the count at one. `judged` are commits with no trailer that a
    `Counted` trailer, or this run's `--counted` answer, named, and
    `judged_by` maps each one to the commit whose trailer named it, or to
    nothing when this run's answer did. `pending` lists the commits still
    waiting on that judgment, and the count isn't final while it has any.
    `unlabeled_merges` are merges with no trailer. Each one could hold a
    correction, so while there are any, `total` is the lowest the count can be.
    `stale` is a commit whose `Counted` judgment names a commit the branch no
    longer has, such as after a rebase, so the judgment is asked for again.
    `answered` holds this run's judgment, which the fix commit records.
    """

    names: tuple[str, ...]
    reassessed_at: Commit | None = None
    tagged: list[Commit] = field(default_factory=list)
    judged: list[Commit] = field(default_factory=list)
    judged_by: dict[str, Commit | None] = field(default_factory=dict)
    pending: list[Commit] = field(default_factory=list)
    unlabeled_merges: list[Commit] = field(default_factory=list)
    stale: Commit | None = None
    answered: list[Commit] | None = None

    @property
    def total(self) -> int:
        return len({c.sha for c in (*self.tagged, *self.judged)})

    @property
    def due(self) -> bool:
        """Whether the next correction has to wait for a reassessment."""
        return self.total >= 2

    def counted_trailers(self) -> list[str]:
        """The `Counted` lines the fix commit records, one per name, when this
        run made a judgment rather than reading one. They restate every
        commit judged so far, so a later count reads the newest judgment as
        the whole record."""
        if self.answered is None:
            return []
        shas = [c.short for c in self.judged] or [_NONE]
        return [f"Counted: {name} {sha}" for name in self.names for sha in shas]


@dataclass(frozen=True)
class History:
    """The commits the branch has that its trunk doesn't, newest first, and the
    trunk they were compared against. Merge commits are included, since a
    conflict resolution can hold a fix and carry its trailer."""

    trunk: str
    commits: tuple[Commit, ...]

    def fixes_by_rule(self) -> list[tuple[str, int, list[Commit]]]:
        """Each rule a trailer names, how many commits name it, and the commits
        that reassessed it, with the most fixed rule first.

        This covers the whole branch and starts nothing again at a
        reassessment. `count_corrections` gives the number that decides the
        next step, since it also handles commits with no trailer and merges.
        A reassessing commit is a fix here because it is one there.
        """
        fixes: dict[str, int] = {}
        reassessing: dict[str, list[Commit]] = {}
        for c in self.commits:
            for rule in {*c.corrects, *c.reassessed}:
                fixes[rule] = fixes.get(rule, 0) + 1
            for rule in set(c.reassessed):
                reassessing.setdefault(rule, []).append(c)
        order = sorted(fixes, key=lambda rule: (-fixes[rule], rule))
        return [(rule, fixes[rule], reassessing.get(rule, [])) for rule in order]


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    # Replace refs and grafts can rewrite what history reads as, so the count
    # reads the history the commits record, through the call the trunk checks use.
    from wfctl import core

    return core.git_trusted(repo_root, *args)


def _values(raw: str) -> tuple[str, ...]:
    return tuple(line for v in raw.split(_VALUE) if (line := _untrusted_line(v)))


def _refuse_renamed_trailers(repo_root: Path) -> None:
    """`trailer.<alias>.key` renames a trailer as git reads it, and git then
    finds no `Corrects` line. An option can't turn off a setting whose alias
    wfctl doesn't know. git matches a trailer to an alias whose name or key
    starts with it, so only those are refused."""
    found = _git(repo_root, "config", "-z", "--get-regexp", r"^trailer\..*\.key$")
    for entry in found.stdout.split("\0"):
        setting, _, key = entry.partition("\n")
        alias = setting.removeprefix("trailer.").removesuffix(".key").lower()
        for ours in _TRAILERS:
            if key.lower() != ours and (alias.startswith(ours) or key.lower().startswith(ours)):
                raise CountNotRun(
                    f"the git setting {setting} renames the {ours.capitalize()} trailer, "
                    "so git can't show which commits corrected a rule"
                )


def _read(repo_root: Path, *revs: str) -> list[Commit]:
    # `log.showSignature` would print the signature check ahead of each record,
    # `i18n.logOutputEncoding` would print something other than UTF-8, and
    # `trailer.separators` could leave out the colon the trailers use.
    done = _git(repo_root, "-c", "trailer.separators=:", "log", "--no-show-signature", "--encoding=UTF-8", "--topo-order", "-z", f"--format={_FORMAT}", *revs, "--")
    if done.returncode:
        raise CountNotRun(f"git log failed: {done.stderr.strip()}")
    commits = []
    for record in done.stdout.split("\0"):
        record = record.strip("\n")
        if not record:
            continue
        fields = record.split(_FIELD)
        if len(fields) != _FORMAT.count(_FIELD) + 1:
            # git keeps the separator when a message holds it, and a guess at
            # which field it's in could drop a correction.
            raise CountNotRun(f"wfctl can't read commit {fields[0][:8]}, whose message holds a control character")
        sha, parents, subject, corrects, reassessed, counted = fields
        commits.append(Commit(
            sha, _untrusted_line(subject), tuple(parents.split()),
            _values(corrects), _values(reassessed), _values(counted),
        ))
    return commits


def _checked_out_branch(repo_root: Path) -> str:
    """The branch `HEAD` is on, when it's also the branch wfctl is working on.

    The commits are read from `HEAD`, so this asks git which branch that is.
    `core.resolve_branch` answers with `WFCTL_BRANCH` first, and that doesn't
    move `HEAD`. With no branch checked out, `HEAD` can hold part of a branch,
    such as during a rebase, and nothing in the history shows what's missing.
    """
    from wfctl import core

    head = _git(repo_root, "symbolic-ref", "--quiet", "HEAD")
    if head.returncode:
        raise CountNotRun(
            "no branch is checked out, such as during a rebase, "
            "so wfctl can't tell whether these are all of the branch's commits"
        )
    branch = head.stdout.strip().removeprefix("refs/heads/")
    named = core.resolve_branch(repo_root)
    if named != branch:
        raise CountNotRun(f"wfctl is working on {named}, but {branch} is checked out")
    return branch


def _trunk_refs(repo_root: Path) -> list[str]:
    """The trunk reviews measure against, refused where it's uncertain.

    A review warns and goes on when the branch and the default branch name
    different trunks, or when the default branch's `wfctl.json` can't be read.
    The count can't, since measuring from the wrong trunk gives the branch
    another branch's fixes. Naming the branch refuses the trunk itself, where
    every commit is left out and the count would read zero.
    """
    from wfctl import _review

    branch = _checked_out_branch(repo_root)
    try:
        refs = _review.trunk_refs(repo_root, branch=branch)
        warnings = _review.review_trunk(repo_root, branch=branch).warnings
    except _review.ReviewError as e:
        # A stale `origin/HEAD` names its fix at the end of the message. It
        # moves to the remedy, so the agent runs a command wfctl wrote on its
        # own `run:` line and never one taken from the `✗` line, which can
        # carry git's error text.
        message, remedy = str(e), None
        if message.endswith(_SET_HEAD_HINT):
            message, remedy = message.removesuffix(_SET_HEAD_HINT), _SET_HEAD
        raise CountNotRun(f"wfctl can't find the trunk: {message}", remedy) from e
    if warnings:
        raise CountNotRun(f"wfctl can't tell which trunk to use: {'; '.join(warnings)}")
    return refs


def _refuse_unrelated(repo_root: Path, refs: Sequence[str]) -> None:
    """With no commit in common, `HEAD --not <trunk>` is the branch's whole
    history, and the trunk's own fixes count as the branch's."""
    for ref in refs:
        if _git(repo_root, "merge-base", "HEAD", ref).returncode == 0:
            return
    # No remedy: `git remote set-head origin --auto` changes nothing for a
    # real orphan or a trunk declared in `wfctl.json`, and an agent that runs
    # it counts again in a loop. A person decides which branch is the trunk.
    raise CountNotRun(
        f"the branch shares no commit with the trunk ({', '.join(refs)}), "
        "so wfctl can't tell the branch's work from the trunk's",
    )


def _refuse_unpushed_trunk(repo_root: Path, refs: Sequence[str], commits: Sequence[Commit]) -> None:
    """The range leaves out what the local trunk holds as well as `origin`'s. A
    fix committed on a local `main` before the branch was cut is on no pushed
    trunk, and leaving it out would read as no earlier fix."""
    if len(refs) < 2:
        return
    held = len(_read(repo_root, "HEAD", "--not", refs[0])) - len(commits)
    if held:
        local = refs[1].removeprefix("refs/heads/")
        pushed = refs[0].removeprefix("refs/remotes/")
        noun = "commit" if held == 1 else "commits"
        raise CountNotRun(
            f"local {local} holds {held} {noun} in this branch that {pushed} doesn't have, "
            "so wfctl can't tell whose work they are"
        )


def _refuse_shallow(repo_root: Path) -> None:
    shallow = _git(repo_root, "rev-parse", "--is-shallow-repository")
    if shallow.returncode:
        raise CountNotRun(f"git can't say whether this clone is shallow: {shallow.stderr.strip()}")
    if shallow.stdout.strip() == "true":
        raise CountNotRun(
            "this clone is shallow, so git can't show every earlier correction",
            "git fetch --unshallow",
        )


def _counted(commit: Commit, names: Sequence[str]) -> list[str]:
    """The commits `commit`'s `Counted` lines name for one of `names`, or
    `none`. Empty when it judges none of them."""
    return [
        parts[1] for parts in (v.split() for v in commit.counted)
        if len(parts) == 2 and parts[0] in names
    ]


def _resolve(repo_root: Path, ref: str, among: dict[str, Commit]) -> Commit | None:
    found = _git(repo_root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    return among.get(found.stdout.strip()) if found.returncode == 0 else None


def _branch_commits(repo_root: Path) -> tuple[list[str], list[Commit]]:
    """The trunk's refs and every commit the branch adds to them, or
    `CountNotRun` when git can't show them all."""
    _refuse_shallow(repo_root)
    _refuse_renamed_trailers(repo_root)
    refs = _trunk_refs(repo_root)
    _refuse_unrelated(repo_root, refs)
    commits = _read(repo_root, "HEAD", "--not", *refs)
    _refuse_unpushed_trunk(repo_root, refs, commits)
    return refs, commits


def branch_history(repo_root: Path) -> History:
    """Every commit the branch adds, whatever rule it corrected.

    The count reads one rule, so a pattern spread over several rule names
    doesn't show in it. The findings skill reads this list before the first fix.
    """
    refs, commits = _branch_commits(repo_root)
    trunk = refs[0].removeprefix("refs/remotes/").removeprefix("refs/heads/")
    return History(_untrusted_line(trunk), tuple(commits))


def count_corrections(
    repo_root: Path,
    rule: str,
    aliases: Sequence[str] = (),
    answer: Sequence[str] | None = None,
) -> Count:
    """Count the branch's earlier corrections of `rule`, under any of its names.

    `answer` is the agent's judgment of the pending commits: the ones it read
    and found corrected the rule, or `["none"]`. Without one, a branch that
    adopted the trailers partway reports those commits as pending.
    """
    names = tuple(dict.fromkeys((rule, *aliases)))
    refs, branch = _branch_commits(repo_root)
    result = Count(names)

    result.reassessed_at = next(
        (c for c in branch if set(c.reassessed) & set(names)), None,
    )
    # The window the count reads: the branch's whole history, or after a
    # reassessment the reassessing commit and everything the branch added that
    # isn't behind it, so a fix merged in from a side branch after the
    # reassessment still counts.
    behind = (*refs, *result.reassessed_at.parents) if result.reassessed_at else refs
    window = _read(repo_root, "HEAD", "--not", *behind) if result.reassessed_at else branch
    result.tagged = [c for c in window if set(c.corrects) & set(names)]
    if result.reassessed_at is not None and result.reassessed_at.sha not in {
        c.sha for c in result.tagged
    }:
        # The reassessing commit is the first correction after it, with or
        # without its own `Corrects` trailer.
        result.tagged.append(result.reassessed_at)

    # Every commit in the window with no trailer at all, merged in or not,
    # since a fix made on a side branch can join the branch after a judgment
    # was made. A merge doesn't wait, since its change mixes two branches' work
    # and an answer about it would be a guess in the number. It's reported
    # beside the count instead. The reassessing commit already counts. The two
    # reads of history give different objects for one commit, so commits are
    # matched by id.
    reassessed = result.reassessed_at.sha if result.reassessed_at else None
    candidates = [
        c for c in window
        if not c.corrects and len(c.parents) < 2 and c.sha != reassessed
    ]
    waiting = candidates
    # Each judgment restates every earlier one, so the newest is the whole
    # record. A judgment that covered only the commits new since the last one
    # let a later `none` cover a commit an earlier judgment counted, once a
    # rebase made that judgment stale.
    judge = next((c for c in window if _counted(c, names)), None)
    if judge is not None:
        by_sha = {c.sha: c for c in window}
        named = [_resolve(repo_root, ref, by_sha) for ref in _counted(judge, names) if ref != _NONE]
        if any(c is None for c in named):
            # A rebase or an amend gives each commit a new id. Dropping the
            # ids the branch no longer has would lower the count, so every
            # commit is asked about again.
            result.stale = judge
        else:
            for c in named:
                if c is not None and c.sha not in result.judged_by:
                    result.judged.append(c)
                    result.judged_by[c.sha] = judge
            # A judgment covers only the commits behind the fix commit that
            # carries it. One made later, or merged in later, was never in
            # front of it.
            covered = {c.sha for c in _read(repo_root, judge.sha, "--not", *behind)}
            waiting = [c for c in candidates if c.sha not in covered]

    # Every merge with no trailer, edited or not. Working out which ones git
    # made on its own can fail, and the command the count prints shows nothing
    # for those anyway.
    result.unlabeled_merges = [
        c for c in window
        if not c.corrects and len(c.parents) > 1
        and c.sha != reassessed and c.sha not in result.judged_by
    ]

    if answer is None:
        result.pending = waiting
        return result
    if not waiting:
        raise BadJudgment("no commit is waiting on a judgment of this rule")
    allowed = {c.sha: c for c in waiting}
    result.answered = []
    if list(answer) != [_NONE]:
        for ref in answer:
            commit = _resolve(repo_root, ref, allowed)
            if commit is None:
                raise BadJudgment(f"{ref} isn't one of the commits waiting on a judgment")
            result.answered.append(commit)
    for commit in result.answered:
        if commit.sha not in result.judged_by:
            result.judged.append(commit)
            result.judged_by[commit.sha] = None
    return result

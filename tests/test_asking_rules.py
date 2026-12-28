"""The rules for asking the user, and the skills that send an agent to them.

wfctl ships one copy of the rules, in
`start-session/references/asking-the-user.md`, and every skill that asks links
to it (`shared-communication-standard`,
`1181-asking-rules-reference-file`). An agent that follows a link to nothing
asks without the rules and reports no error, so a link can break without anyone
noticing (#1181).

These check that the text is there and can be reached. Whether an agent asks
better questions with it is in the evaluation recorded in the feature's spec
folder.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tomllib
from importlib.resources import files
from pathlib import Path
from typing import Any

import pytest
from typer.testing import CliRunner

from tests.test_start_session_asks_conditionally import _step_eight
from wfctl.cli import app

# Through `files("wfctl")` rather than `install.BUNDLE_ROOT`, since conftest's
# autouse `bundle` fixture repoints that at a fake tree.
_PACKAGE = Path(str(files("wfctl")))
_AGENTS = _PACKAGE / "agents"
_SKILLS = _AGENTS / "skills"

_RELATIVE = "references/asking-the-user.md"
_INSTALLED = f".agents/skills/start-session/{_RELATIVE}"
_RULES = _SKILLS / "start-session" / _RELATIVE

_LINKING = [
    _AGENTS / "commands" / "speckit.clarify.md",
    _SKILLS / "speckit-orchestrate" / "SKILL.md",
    _SKILLS / "speckit-brainstorm" / "SKILL.md",
    _SKILLS / "architecture-decisions" / "SKILL.md",
]

# Any path that ends in the file's name, so a link to the wrong folder is found
# and compared rather than passed over.
_ANY_PATH = re.compile(r"[\w./-]*asking-the-user\.md")


def _wrong_paths(text: str, source: Path | None = None) -> list[str]:
    """The paths in `text` that name the rules file but not where it installs.
    With the file the text came from, a relative path that lands on the rules
    from that file's folder is right too, since that's how an agent running
    from the source tree opens them."""
    return [path for path in _ANY_PATH.findall(text)
            if path != _INSTALLED and not (source and _opens(source, path))]


def _opens(source: Path, path: str) -> bool:
    """Whether `path`, read from `source`'s folder, is the rules in the same
    tree. The `.agents/` path is the installed one, so it never counts here."""
    if path.startswith(".agents/") or not path.startswith("../"):
        return False
    target = (source.parent / path).resolve()
    tree = next((p for p in source.parents if p.name == "skills" or p.name == "commands"), None)
    if tree is None:
        return False
    rules = tree.parent / "skills" / "start-session" / _RELATIVE
    return target == rules.resolve() and target.is_file()


def test_step_eight_sends_the_agent_to_rules_that_ship() -> None:
    """C1. Every session loads `start-session`, so step 8 is the one place that
    reaches an agent working outside the spec pipeline."""
    assert f"`{_RELATIVE}`" in _step_eight()
    assert _RULES.is_file()


@pytest.mark.parametrize("source", _LINKING, ids=lambda p: p.relative_to(_AGENTS).as_posix())
def test_each_skill_that_asks_names_the_installed_path(source: Path) -> None:
    """C2. A skill with no link fails as well as one with a wrong path, since
    either leaves the agent asking without the rules."""
    text = source.read_text()
    assert _INSTALLED in text
    assert _wrong_paths(text, source) == []


@pytest.mark.parametrize("path", [
    ".agents/skills/speckit-clarify/references/asking-the-user.md",
    ".agents/skills/start-session/asking-the-user.md",
    "../start-session/references/asking-the-user.md",
    "asking-the-user.md",
])
def test_a_link_to_the_wrong_place_is_reported(path: str) -> None:
    """C2. A search for the file's name alone would accept each of these."""
    assert _wrong_paths(f"Read `{path}` before you ask.") == [path]


def test_the_rules_leave_findings_and_scope_to_their_own_skill() -> None:
    """C8. `resolving-engineering-findings` already says who decides a finding
    or a scope change. A second answer here could disagree with it."""
    rules = " ".join(_RULES.read_text().split()) if _RULES.is_file() else ""
    sentence = next((s for s in re.split(r"(?<=\.) ", rules) if "review finding" in s), "")
    assert "scope" in sentence
    assert ".agents/skills/resolving-engineering-findings/SKILL.md" in sentence


def _recommend() -> str:
    """Step 3 of "Explain the decision", so the same words elsewhere can't pass."""
    explain = _RULES.read_text().split("\n## Explain the decision\n")[1].split("\n## ")[0]
    step = re.search(r"(?ms)^3\. .*?(?=^4\. )", explain)
    assert step, "\"Explain the decision\" has no step 3"
    return " ".join(step.group().split())


@pytest.mark.parametrize("instruction", [
    "What you recommend, and why",
    "Before you recommend a consequential action, identify what would make your "
    "recommendation wrong",
    "check the most consequential realistic possibility against the available evidence",
    "your own claims",
    "claims from a reviewer, a handoff, or another agent",
    "whether the option fits the accepted decisions",
    "If you're authorized to run a check that would settle it, run it before you ask",
    "If the check needs approval, say what stays unknown and ask for the smallest check "
    "that would settle it",
    "If the evidence can't distinguish the alternatives, say so, and recommend the smallest "
    "authorized action that can resolve the uncertainty",
    "If only a check that needs approval can resolve it, ask for that check",
    "If no check can, such as when the choice depends on a priority only the user can set, "
    "give the trade-off and what's missing, such as that priority, and don't invent a reason "
    "to favor one option",
    "Saving a review round isn't enough reason on its own to accept a known problem",
    "Give each decision its own reason",
])
def test_a_recommendation_is_checked_before_it_is_made(instruction: str) -> None:
    """The guide told the agent to state what it doesn't know, and nothing sent it
    to check the unknown that would change its answer. An agent could name a
    fact it hadn't checked and still recommend as if it had (#1346)."""
    assert instruction in _recommend()


@pytest.mark.parametrize("limit", [
    "recommend the smallest action that meets the agreed outcome, which can be no further work",
    "A routine choice needs none of this",
    "Don't recommend or ask for a check that costs more than a wrong choice would, unless a "
    "rule requires the check",
    "Instead, say what stays unknown, and recommend going on or stopping without it",
    "Say in a sentence what a check you ran showed, and don't print these steps as a checklist",
])
def test_checking_a_recommendation_stays_in_proportion(limit: str) -> None:
    """The maintainer ruled out a mandatory investigation, a printed checklist,
    and a duty to challenge every routine decision. The result of a check still
    reaches the user, since it's the reason to trust the recommendation (#1346)."""
    assert limit in _recommend()


def test_a_question_that_can_wait_goes_to_its_issue() -> None:
    """On PFMS #1470, six questions about later server work held up a frontend
    PR, and the agent never said why they needed answers then. A question moved
    without a record is lost, and one this work depends on can't move at all."""
    rules = " ".join(_RULES.read_text().split())
    explain = rules.split("## Explain the decision")[1].split(" ## ")[0]
    assert "what can't go ahead until it's answered" in explain
    assert "If nothing in the current work depends on the answer, don't ask for it now" in explain
    assert "record the question there" in explain
    never = next((s for s in re.split(r"(?<=\.) ", explain) if "Never put off" in s), "")
    for kept in ("security requirements", "acceptance criteria", "architectural decisions"):
        assert kept in never


def test_a_question_put_off_is_checked_for_a_security_finding() -> None:
    """The security review of #1181 found that the rules sent a question
    straight to the tracker. One that describes a weakness would then be
    published, since wfctl can't notice a missing `--security`."""
    rules = " ".join(_RULES.read_text().split())
    record = next(s for s in re.split(r"(?<=\.) ", rules) if "record the question there" in s)
    assert ".agents/skills/writing-an-issue/SKILL.md" in record
    assert "security finding" in record
    assert (_SKILLS / "writing-an-issue" / "SKILL.md").is_file()


def test_unattended_clarify_records_open_questions_before_it_stops() -> None:
    """In the #1181 evaluation, three unattended runs asked with `wfctl ask` and
    stopped before they recorded the question the repository couldn't settle.
    The hold kept the step from reaching its own rule for that question."""
    text = (_AGENTS / "commands" / "speckit.clarify.md").read_text()
    how = " ".join(text.split("## How to ask")[1].split("\n## ")[0].split())
    assert "Under auto-approve" in how
    assert "Don't run `wfctl ask` or end your turn on a question until the step is finished" in how
    assert "record every one it leaves open as `Outstanding` in the scan file" in how


def _installed_links(root: Path) -> tuple[list[tuple[str, str]], set[str]]:
    """Each link to the rules in an installed project that opens nothing, and
    the files that link. A path under `.agents/` is read from the project
    root, and a relative one from the file's own folder, which is how the
    source-tree path reads in an installed `.agents/` or `.claude/` tree."""
    broken = []
    linking = set()
    for md in sorted([*(root / ".agents").rglob("*.md"), *(root / ".claude").rglob("*.md")]):
        for path in _ANY_PATH.findall(md.read_text()):
            linking.add(md.relative_to(root).as_posix())
            base = root if path.startswith(".agents/") else md.parent
            if not (base / path).is_file():
                broken.append((md.relative_to(root).as_posix(), path))
    return broken, linking


def test_a_broken_relative_link_is_reported_in_an_installed_project(tmp_path: Path) -> None:
    """PR #1343 review: the source-tree path is checked in the installed
    layout as well, so a relative path that opens the rules in `wfctl/agents/`
    and nothing in an installed tree is still found."""
    guide = tmp_path / ".claude" / "skills" / "start-session" / _RELATIVE
    guide.parent.mkdir(parents=True)
    guide.write_text("The rules.\n")
    commands = tmp_path / ".claude" / "commands"
    commands.mkdir()
    (commands / "good.md").write_text(_link(_COMMAND_FALLBACK))
    (commands / "bad.md").write_text(_link(_SKILL_FALLBACK))
    broken, _ = _installed_links(tmp_path)
    assert (".claude/commands/bad.md", _SKILL_FALLBACK) in broken
    assert (".claude/commands/good.md", _COMMAND_FALLBACK) not in broken


def test_every_link_opens_the_rules_in_an_installed_project(
    agent_dir: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C13. Installed from the real bundle, because an agent follows the link in
    its own project. The source tree can hold a file the install leaves out."""
    monkeypatch.setattr("wfctl.install.BUNDLE_ROOT", _PACKAGE)
    result = CliRunner().invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output

    broken, linking = _installed_links(tmp_path)
    assert broken == []
    assert {
        ".agents/skills/start-session/SKILL.md",
        ".agents/skills/speckit-orchestrate/SKILL.md",
        ".agents/skills/speckit-brainstorm/SKILL.md",
        ".agents/skills/architecture-decisions/SKILL.md",
        ".claude/commands/speckit.clarify.md",
    } <= linking


# The inventory. A fixed list of linking skills, like `_LINKING` above, passes
# when a new skill asks without the rules, since nothing makes the new skill
# join the list. `tests/asking_inventory.toml` lists every shipped skill folder
# and command file, and the check below holds each one that asks to a link.


class _Unreadable:
    """`origin/main` can't be read, which is not the same as `main` having no
    inventory yet. Only the second one passes."""


_UNREADABLE = _Unreadable()
# What the check compares against on `main`: its inventory, `None` when `main`
# has none yet, or `_UNREADABLE`.
_Main = dict[str, Any] | None | _Unreadable


def _bundle(root: Path, skills: dict[str, dict[str, str]] | None = None,
            commands: dict[str, str] | None = None) -> Path:
    """A fake `wfctl/agents/` tree: each skill is a folder of named files, and
    each command one file, so a rule can be tested without the real bundle."""
    agents = root / "agents"
    (agents / "skills").mkdir(parents=True)
    (agents / "commands").mkdir()
    for name, files_in in (skills or {}).items():
        folder = agents / "skills" / name
        folder.mkdir()
        for relative, text in files_in.items():
            (folder / relative).parent.mkdir(parents=True, exist_ok=True)
            (folder / relative).write_text(text)
    for name, text in (commands or {}).items():
        (agents / "commands" / name).write_text(text)
    return agents


_FETCH = "git fetch origin +refs/heads/main:refs/remotes/origin/main"
_TYPES = {"decision", "recommendation", "comprehension", "approval"}
_FIELDS = {"asks", "why", "reached_through", "exception", "types", "conflict"}
_ISSUE = re.compile(r"#\d+")
# Every form of "ask" with the word after it, in whole words, so "the task the
# user named" doesn't match (research R5). A fixed list of phrases missed a
# file that asks in each of three code reviews, since each one used a phrase
# the list didn't hold. The word after "ask" is part of the match so that a
# `why` saying "asks nothing" doesn't explain every mention at once. `\s+`
# allows a phrase the hard-wrapped Markdown breaks across a line.
#
# Two words follow "ask" when the sentence has them, so "ask the user" and
# "ask the maintainer" are two phrases, not one "ask the". Markdown and
# punctuation between the words are skipped, so "Ask:" and "Ask **the user**"
# match too. A phrase repeated word for word in several places is still
# explained once, and a question with no form of "ask" isn't found at all.
_GAP = r"[\s:*_`'\"(\[]+"
_PHRASES = re.compile(rf"\b(wfctl\s+ask|AskUserQuestion|ask(?:s|ed|ing)?{_GAP}\w+(?:{_GAP}\w+)?)\b",
                      re.IGNORECASE)
_MARKUP = re.compile(r"[:*_`'\"(\[]")
# A heading that sets out changes a person has to approve first, such as
# "Ask First (Requires Human Approval)". The skill asks whenever an agent
# makes one of those changes, so unlike a phrase rule 6 reads, no `why` can
# explain it away, even for a skill reviewers also read as a checklist.
_APPROVAL = re.compile(r"^#{1,6}\s+(.*\b(?:ask first|requires?\s+(?:human\s+)?approval)\b.*)$",
                       re.IGNORECASE | re.MULTILINE)
# A file taken from another project ends on this line, which
# `tests/test_skill_attribution.py` holds to `vendor-upstream-skills`.
_DERIVED = "Derived from ["


def _shipped(agents: Path) -> list[str]:
    """The inventory's keys for what the bundle ships: each skill folder and
    each command file, as paths relative to `wfctl/agents/`. The notices beside
    the skill folders are files, not skills, so they need no entry."""
    skills = [f"skills/{p.name}" for p in (agents / "skills").iterdir() if p.is_dir()]
    commands = [f"commands/{p.name}" for p in (agents / "commands").iterdir() if p.is_file()]
    return sorted(skills + commands)


def _files(path: Path) -> list[Path]:
    """What an agent reads for one entry: a command's one file, or every
    Markdown file in a skill folder, since a skill can link from a reference."""
    if path.is_file():
        return [path]
    return sorted(path.rglob("*.md"))


def _texts(path: Path) -> list[str]:
    return [md.read_text() for md in _files(path)]


def _links(agents: Path, key: str) -> bool:
    """Whether an agent following this entry reaches the rules. The folder that
    holds the rules reaches them by being there, and names them by a path
    relative to itself. Anywhere else, one file names the installed path and
    none names the file somewhere else."""
    if (agents / key) == (agents / "skills" / "start-session"):
        return True
    files_in = _files(agents / key)
    return (any(_INSTALLED in md.read_text() for md in files_in)
            and all(_wrong_paths(md.read_text(), md) == [] for md in files_in))


def _no_fallback(agents: Path, key: str) -> list[str]:
    """The files that name the installed rules and no path that opens them
    from the source tree. The commands say to read their skill from `../skills/`
    when `.agents/skills` isn't present, and an agent doing that can't open
    the installed path."""
    return [md.relative_to(agents).as_posix() for md in _files(agents / key)
            if _INSTALLED in md.read_text()
            and not any(_opens(md, path) for path in _ANY_PATH.findall(md.read_text()))]


# The verbs that hand the agent a skill to follow. A backticked name with one
# of these just before it, in the same sentence, is an invocation, such as
# "Follow the `inner` skill" or "Run the `writing-an-issue` skill once". The
# same name elsewhere, such as "unlike `inner`", is a mention, and the agent
# never reads the skill.
_INVOKING = r"\b(?:read|follow|run|use|load|invoke|apply)(?:s|es)?\b[^.\n`]{0,30}"


def _invokes(text: str, name: str) -> bool:
    """Whether `text` sends the agent to the skill `name`, by its folder's path
    from any root or by its name after an invoking verb. `_delegates` and
    `_loads` both read this, so the wrapper check and `reached_through` agree
    on what delegation is."""
    escaped = re.escape(name)
    return bool(re.search(rf"skills/{escaped}/", text)
                or re.search(rf"{_INVOKING}`{escaped}`", text, re.IGNORECASE))


def _delegates(agents: Path, delegator: str, skill: str) -> bool:
    """Whether following `delegator` loads `skill`. Mentioning some other skill
    that links doesn't count, since the agent never reads it."""
    name = skill.removeprefix("skills/")
    return any(_invokes(text, name) for text in _texts(agents / delegator))


def _loads(agents: Path, command: str) -> list[str]:
    """The skills a command sends the agent to, in any form `_invokes` reads."""
    text = (agents / command).read_text()
    return sorted(f"skills/{p.name}" for p in (agents / "skills").iterdir()
                  if p.is_dir() and _invokes(text, p.name))


def _derived(agents: Path, key: str) -> bool:
    skill = agents / key / "SKILL.md"
    if not key.startswith("skills/") or not skill.is_file():
        return False
    lines = skill.read_text().strip().splitlines()
    return bool(lines) and lines[-1].startswith(_DERIVED)


def _phrases(agents: Path, key: str) -> list[str]:
    # A wrapped phrase is compared with `why` as it reads on one line.
    return sorted({" ".join(_MARKUP.sub(" ", m.group(0)).lower().split())
                   for text in _texts(agents / key) for m in _PHRASES.finditer(text)})


def _check(agents: Path, inventory: str, main: _Main = None) -> list[str]:
    """Every rule the inventory breaks, one line each, as `<key>: <rule>: <why>`,
    so one run lists them all. The rules are `data-model.md`'s, plus the
    ratchet and the types from the plan's changes after the first review."""
    if isinstance(main, _Unreadable):
        return [f"origin/main: unreadable: the check compares exceptions with "
                f"`main`'s inventory, and `origin/main` can't be read. Run `{_FETCH}`."]
    entries: dict[str, Any] = tomllib.loads(inventory)
    shipped = _shipped(agents)
    failures = [f"{key}: rule 1: shipped with no inventory entry"
                for key in shipped if key not in entries]

    for key, entry in sorted(entries.items()):
        def fail(rule: str, why: str) -> None:
            failures.append(f"{key}: {rule}: {why}")

        if key not in shipped:
            fail("rule 1", "the inventory lists it, and the bundle doesn't ship it")
            continue
        unknown = set(entry) - _FIELDS
        if unknown or not isinstance(entry.get("asks"), bool) or not entry.get("why"):
            fail("fields", f"needs `asks` and `why`, and has unknown fields {sorted(unknown)}")
            continue
        links = _links(agents, key)
        exception = entry.get("exception")
        reached = entry.get("reached_through")

        if reached is not None and reached in shipped:
            delegator, skill = (key, reached) if key.startswith("commands/") else (reached, key)
            if not skill.startswith("skills/") or not _delegates(agents, delegator, skill):
                fail("delegation", f"`reached_through` names {reached}, and {delegator} "
                     f"doesn't load {skill}")
        reaches = reached is not None and reached in shipped and _links(agents, reached)
        if missing := _no_fallback(agents, key):
            fail("fallback", f"{missing} name `{_INSTALLED}` and no path "
                 "relative to the file, so the rules don't open from the source tree")
        conflict = entry.get("conflict")
        if conflict is not None and " ".join(str(conflict).split()) not in " ".join(
                " ".join(text.split()) for text in _texts(agents / key)):
            fail("conflict", f"quotes {conflict!r}, and its files no longer say it, so the "
                 "conflict is resolved and the line has to go")
        if key.startswith("commands/") and not entry["asks"]:
            asking = [s for s in _loads(agents, key) if entries.get(s, {}).get("asks") is True]
            if asking:
                fail("wrapper", f"marked as not asking, and it loads {asking}, which ask")
        if entry["asks"]:
            if not (links or reaches or exception is not None):
                fail("rule 2", "asks, and neither it nor `reached_through` links to "
                     f"`{_INSTALLED}`, and it has no exception")
            types = entry.get("types")
            if not types or not isinstance(types, list) or not set(types) <= _TYPES:
                fail("types", f"an asking entry needs `types` drawn from {sorted(_TYPES)}")
        if exception is not None:
            if not isinstance(exception, str) or not _ISSUE.fullmatch(exception):
                fail("rule 3", "an exception is one issue, as `#<n>`")
            if main is not None and "exception" not in main.get(key, {}):
                fail("rule 4", "an exception has to be on `main` first, where the "
                     f"maintainer approved it. If it merged there, run `{_FETCH}`")
            if links or reaches:
                fail("rule 5", "it links, or `reached_through` does, so its exception has to go")
        if not entry["asks"]:
            if approvals := sorted({m.group(1) for text in _texts(agents / key)
                                    for m in _APPROVAL.finditer(text)}):
                fail("approval", f"marked as not asking, and its files list changes a person "
                     f"approves first under {approvals}, so it asks whenever an agent "
                     "makes one")
            found = _phrases(agents, key)
            if main is not None and main.get(key, {}).get("asks") is True and (found or links):
                fail("ratchet", "asks on `main`, and an entry stops asking only when its "
                     f"files no longer ask or link; they still say {found or [_INSTALLED]}")
            missing = [p for p in found if p not in entry["why"].lower()]
            if missing:
                fail("rule 6", f"marked as not asking, and its files say {missing}, "
                     "which `why` has to name and explain")
        if _derived(agents, key) and any(_INSTALLED in text for text in _texts(agents / key)):
            fail("upstream", "taken from another project, so its link goes in the wrapper "
                 "`reached_through` names (`vendor-upstream-skills`)")
    return failures


def _broken(failures: list[str], key: str, rule: str) -> bool:
    return any(line.startswith(f"{key}: {rule}:") for line in failures)


_LINK = f"Read `{_INSTALLED}` before you ask.\n"
_ASKS = "Then ask the user which one to keep.\n"


def test_a_file_with_no_entry_and_an_entry_with_no_file_are_both_named(tmp_path: Path) -> None:
    """C1, C2. A skill added without an entry is the case the fixed list above
    missed, and an entry left behind by a rename would pass every other rule
    while checking nothing."""
    agents = _bundle(tmp_path, skills={"new-skill": {"SKILL.md": "Does a thing.\n"}},
                     commands={"new-command.md": "Runs a thing.\n"})
    failures = _check(agents, """
        ["skills/gone"]
        asks = false
        why = "Renamed away."
    """)
    assert _broken(failures, "skills/new-skill", "rule 1")
    assert _broken(failures, "commands/new-command.md", "rule 1")
    assert _broken(failures, "skills/gone", "rule 1")


def test_a_skill_that_asks_needs_a_link_a_wrapper_or_an_exception(tmp_path: Path) -> None:
    """C3. Includes a skill that linked on `main` and lost its link here, which
    is the regression the maintainer asked the check to catch."""
    agents = _bundle(tmp_path, skills={"asker": {"SKILL.md": _ASKS},
                                       "linked": {"SKILL.md": _LINK + _ASKS}})
    inventory = """
        ["skills/asker"]
        asks = true
        why = "Asks which one to keep."
        types = ["decision"]

        ["skills/linked"]
        asks = true
        why = "Asks which one to keep."
        types = ["decision"]
    """
    failures = _check(agents, inventory, main={"skills/asker": {"asks": True, "why": "x"}})
    assert _broken(failures, "skills/asker", "rule 2")
    assert not _broken(failures, "skills/linked", "rule 2")


def test_a_skill_reached_through_a_wrapper_passes_only_when_the_wrapper_links(
    tmp_path: Path,
) -> None:
    """C4. Naming a wrapper is not enough. A wrapper with no link leaves the
    agent where the skill alone would."""
    agents = _bundle(tmp_path, skills={"inner": {"SKILL.md": _ASKS},
                                       "other": {"SKILL.md": _ASKS}},
                     commands={"inner.md": _LINK, "other.md": "Runs other.\n"})
    failures = _check(agents, """
        ["skills/inner"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/inner.md"

        ["skills/other"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/other.md"

        ["commands/inner.md"]
        asks = false
        why = "Links for inner."

        ["commands/other.md"]
        asks = false
        why = "Runs other."
    """)
    assert not _broken(failures, "skills/inner", "rule 2")
    assert _broken(failures, "skills/other", "rule 2")


@pytest.mark.parametrize("value", ["", "1246", "#", "#12a", "issue #1246"])
def test_an_exception_names_one_issue(tmp_path: Path, value: str) -> None:
    """C5. An exception says whose branch owes the link. One that names no
    issue can't be followed up or removed."""
    agents = _bundle(tmp_path, skills={"asker": {"SKILL.md": _ASKS}})
    failures = _check(agents, f"""
        ["skills/asker"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "{value}"
    """)
    assert _broken(failures, "skills/asker", "rule 3")


def test_an_exception_must_already_be_on_main(tmp_path: Path) -> None:
    """C6. The maintainer asked that no exception be added silently. Reading
    the list from `main` means a branch can't approve its own exception."""
    agents = _bundle(tmp_path, skills={"old": {"SKILL.md": _ASKS},
                                       "new": {"SKILL.md": _ASKS}})
    inventory = """
        ["skills/old"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "#1"

        ["skills/new"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "#2"
    """
    main = {"skills/old": {"asks": True, "why": "Asks.", "exception": "#1"},
            "skills/new": {"asks": True, "why": "Asks."}}
    failures = _check(agents, inventory, main=main)
    assert not _broken(failures, "skills/old", "rule 4")
    assert _broken(failures, "skills/new", "rule 4")
    line = next(line for line in failures if line.startswith("skills/new: rule 4:"))
    assert "on `main` first" in line
    # A local `origin/main` older than the merge that approved the exception
    # fails here too, so the line names the fetch that brings it up to date.
    assert _FETCH in line


def test_an_unreadable_main_fails_and_names_the_fetch(tmp_path: Path) -> None:
    """C7. A skip would read as a pass, and on a shallow clone every exception
    would go unchecked (research R1)."""
    agents = _bundle(tmp_path)
    failures = _check(agents, "", main=_UNREADABLE)
    assert any("git fetch origin +refs/heads/main:refs/remotes/origin/main" in line
               for line in failures)


def test_an_exception_on_a_skill_that_links_fails(tmp_path: Path) -> None:
    """C8. Once the owner adds the link, the exception has to go, or it stays
    in the table and reads as work still owed."""
    agents = _bundle(tmp_path, skills={"linked": {"SKILL.md": _LINK + _ASKS}})
    failures = _check(agents, """
        ["skills/linked"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "#1"
    """, main={"skills/linked": {"asks": True, "why": "Asks.", "exception": "#1"}})
    assert _broken(failures, "skills/linked", "rule 5")


# The second line holds the forms the first panel found in four skills marked
# as not asking: a third-person "asks", and an imperative "Ask" with no "the
# user" after it. The third holds what the second panel found: "the person" in
# clean-code, and a phrase the hard-wrapped Markdown breaks across a line. The
# fourth holds forms the third panel found or that no fixed list names, since
# rule 6 now matches every form of "ask" and the word after it.
@pytest.mark.parametrize("phrase", ["wfctl ask", "AskUserQuestion", "Ask The User",
                                    "ask the maintainer",
                                    "asks the maintainer", "Ask for", "ask whether",
                                    "Ask in the conversation", "ask which", "ask if",
                                    "ask the person", "ask the\n   user",
                                    "ask again", "ask or", "asked to"])
def test_a_skill_marked_as_not_asking_explains_any_asking_phrase(
    tmp_path: Path, phrase: str,
) -> None:
    """C9. The inventory is written by hand, so this is the backstop for an
    entry marked wrong. The reason has to name the phrase, which shows its
    author saw it."""
    agents = _bundle(tmp_path, skills={"quiet": {"SKILL.md": f"Callers {phrase} later.\n"},
                                       "explained": {"SKILL.md": f"Callers {phrase} later.\n"},
                                       "near": {"SKILL.md": "Pick the task the user named.\n"}})
    failures = _check(agents, f"""
        ["skills/quiet"]
        asks = false
        why = "Reports only."

        ["skills/explained"]
        asks = false
        why = "Only says that its callers {" ".join(phrase.lower().split())} later."

        ["skills/near"]
        asks = false
        why = "Reports only."
    """)
    assert _broken(failures, "skills/quiet", "rule 6")
    assert not _broken(failures, "skills/explained", "rule 6")
    assert not _broken(failures, "skills/near", "rule 6")


def test_an_entry_can_stop_asking_only_by_no_longer_asking(tmp_path: Path) -> None:
    """C21. Without the comparison to `main`, a branch could drop a link by
    marking its skill as not asking and copying the phrase into `why`."""
    agents = _bundle(tmp_path, skills={"flipped": {"SKILL.md": _ASKS},
                                       "stopped": {"SKILL.md": "Reports only.\n"},
                                       "added": {"SKILL.md": _ASKS}})
    failures = _check(agents, """
        ["skills/flipped"]
        asks = false
        why = "Says ask the user, but only in passing."

        ["skills/stopped"]
        asks = false
        why = "Reports only."

        ["skills/added"]
        asks = false
        why = "Reports only."
    """, main={"skills/flipped": {"asks": True, "why": "Asks."},
               "skills/stopped": {"asks": True, "why": "Asks."}})
    assert _broken(failures, "skills/flipped", "ratchet")
    assert not _broken(failures, "skills/stopped", "ratchet")
    assert _broken(failures, "skills/added", "rule 6")


def test_an_upstream_skill_gets_its_link_through_a_wrapper(tmp_path: Path) -> None:
    """C22. `vendor-upstream-skills`: an edit to a file taken from another
    project is reverted by the next upstream pull, with no conflict to say so."""
    derived = "Derived from [some/project](https://example.com/some/project) (MIT, © A Person).\n"
    agents = _bundle(tmp_path, skills={"vendored": {"SKILL.md": _LINK + _ASKS + derived}},
                     commands={"vendored.md": _LINK})
    failures = _check(agents, """
        ["skills/vendored"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/vendored.md"

        ["commands/vendored.md"]
        asks = false
        why = "Links for vendored."
    """)
    assert _broken(failures, "skills/vendored", "upstream")


_GUIDE = {"references/asking-the-user.md": "The rules.\n"}
_SKILL_FALLBACK = "../start-session/references/asking-the-user.md"
_COMMAND_FALLBACK = "../skills/start-session/references/asking-the-user.md"


def _link(fallback: str) -> str:
    return f"Read `{_INSTALLED}` (or `{fallback}` relative to this file) before you ask.\n"


def test_a_wrapper_for_a_skill_that_asks_is_marked_as_asking(tmp_path: Path) -> None:
    """PR #1343 review: the clean-code, code-review, and scaffold-tracker
    wrappers were marked as not asking while the skills they load ask. An
    agent that runs the wrapper asks all the same, and the entry escapes every
    asking rule."""
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "asker": {"SKILL.md": _link(_SKILL_FALLBACK) + _ASKS}},
                     commands={"asker.md": "Read `.agents/skills/asker/SKILL.md` for the workflow.\n",
                               "marked.md": "Read `.agents/skills/asker/SKILL.md` for the workflow.\n"})
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/asker"]
        asks = true
        why = "Asks."
        types = ["decision"]

        ["commands/asker.md"]
        asks = false
        why = "Wrapper for asker."

        ["commands/marked.md"]
        asks = true
        why = "Wrapper for asker."
        types = ["decision"]
        reached_through = "skills/asker"
    """)
    assert _broken(failures, "commands/asker.md", "wrapper")
    assert not _broken(failures, "commands/marked.md", "wrapper")


@pytest.mark.parametrize("invocation", [
    "Read `.agents/skills/asker/SKILL.md` for the workflow.\n",
    "Read `../skills/asker/SKILL.md` for the workflow.\n",
    "Follow the `asker` skill.\n",
    "Use the `asker` skill for the workflow.\n",
])
def test_a_wrapper_that_delegates_in_any_recognized_form_is_marked_as_asking(
    tmp_path: Path, invocation: str,
) -> None:
    """PR #1343 review, second round: the wrapper check recognized only the
    installed path, while `reached_through` also accepted a backticked skill
    name, so "Follow the `asker` skill" could be marked as not asking and skip
    the question types and the link. The two checks now read one list of
    invocation forms."""
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "asker": {"SKILL.md": _link(_SKILL_FALLBACK) + _ASKS}},
                     commands={"wrapper.md": invocation})
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/asker"]
        asks = true
        why = "Asks."
        types = ["decision"]

        ["commands/wrapper.md"]
        asks = false
        why = "Wrapper for asker."
    """)
    assert _broken(failures, "commands/wrapper.md", "wrapper")


def test_a_skill_that_requires_approval_asks_even_when_it_is_also_a_checklist(
    tmp_path: Path,
) -> None:
    """PR #1343 review, second round: security-and-hardening was marked as not
    asking because reviewers read it as a checklist, and its `why` explained
    the "Ask First (Requires Human Approval)" list away. An agent that loads
    the skill to implement authentication has to get that approval, so the
    list is a question however else the skill is used, and no `why` can
    excuse it."""
    approval = "### Ask First (Requires Human Approval)\n\n- Changing auth logic\n"
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "checklist": {"SKILL.md": approval},
                                       "approver": {"SKILL.md": _link(_SKILL_FALLBACK) + approval}})
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/checklist"]
        asks = false
        why = "Read as a checklist by a reviewer, so its \\"ask first requires\\" list is a list of changes to check against."

        ["skills/approver"]
        asks = true
        why = "Asks for approval before an auth change."
        types = ["approval"]
    """)
    assert _broken(failures, "skills/checklist", "approval")
    assert not _broken(failures, "skills/approver", "approval")


def test_an_incidental_mention_of_a_skill_is_not_delegation(tmp_path: Path) -> None:
    """A command that names another skill in passing, such as "unlike
    `asker`", never loads it. Counting that as delegation would mark the
    command as asking, or let `reached_through` borrow a link the agent never
    reads."""
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "asker": {"SKILL.md": _link(_SKILL_FALLBACK) + _ASKS}},
                     commands={"mentions.md": "Unlike `asker`, this command only reports.\n",
                               "borrows.md": "Unlike `asker`, this command only reports.\n"})
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/asker"]
        asks = true
        why = "Asks."
        types = ["decision"]

        ["commands/mentions.md"]
        asks = false
        why = "Reports."

        ["commands/borrows.md"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "skills/asker"
    """)
    assert not _broken(failures, "commands/mentions.md", "wrapper")
    assert _broken(failures, "commands/borrows.md", "delegation")


def test_reached_through_has_to_name_the_skill_the_entry_delegates_to(tmp_path: Path) -> None:
    """PR #1343 review: `reached_through` passed when it named any file that
    links, so an entry could borrow the link of a skill it never loads."""
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "loaded": {"SKILL.md": _link(_SKILL_FALLBACK) + _ASKS},
                                       "unrelated": {"SKILL.md": _link(_SKILL_FALLBACK) + _ASKS},
                                       "inner": {"SKILL.md": _ASKS},
                                       "stranger": {"SKILL.md": _ASKS}},
                     commands={"loads.md": "Read `.agents/skills/loaded/SKILL.md` and follow it.\n",
                               "borrows.md": "Read `.agents/skills/loaded/SKILL.md` and follow it.\n",
                               "inner.md": "Follow the `inner` skill. " + _link(_COMMAND_FALLBACK)})
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/loaded"]
        asks = true
        why = "Asks."
        types = ["decision"]

        ["skills/unrelated"]
        asks = true
        why = "Asks."
        types = ["decision"]

        ["skills/inner"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/inner.md"

        ["skills/stranger"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/inner.md"

        ["commands/loads.md"]
        asks = true
        why = "Wrapper for loaded."
        types = ["decision"]
        reached_through = "skills/loaded"

        ["commands/borrows.md"]
        asks = true
        why = "Wrapper for loaded."
        types = ["decision"]
        reached_through = "skills/unrelated"

        ["commands/inner.md"]
        asks = false
        why = "Links for inner."
    """)
    assert not _broken(failures, "commands/loads.md", "delegation")
    assert _broken(failures, "commands/borrows.md", "delegation")
    assert not _broken(failures, "skills/inner", "delegation")
    assert _broken(failures, "skills/stranger", "delegation")


def test_an_exception_goes_once_the_wrapper_links(tmp_path: Path) -> None:
    """PR #1343 review: rule 5 read only the entry's own files, so a skill
    whose wrapper gained the link kept its exception and stayed in the table
    as work still owed."""
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE,
                                       "owed": {"SKILL.md": _ASKS},
                                       "adopted": {"SKILL.md": _ASKS}},
                     commands={"owed.md": "Follow the `owed` skill.\n",
                               "adopted.md": "Follow the `adopted` skill. " + _link(_COMMAND_FALLBACK)})
    exception = {"asks": True, "why": "Asks.", "exception": "#1"}
    failures = _check(agents, """
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["skills/owed"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/owed.md"
        exception = "#1"

        ["skills/adopted"]
        asks = true
        why = "Asks."
        types = ["decision"]
        reached_through = "commands/adopted.md"
        exception = "#1"

        ["commands/owed.md"]
        asks = false
        why = "Runs owed."

        ["commands/adopted.md"]
        asks = false
        why = "Links for adopted."
    """, main={"skills/owed": exception, "skills/adopted": exception})
    assert not _broken(failures, "skills/owed", "rule 5")
    assert _broken(failures, "skills/adopted", "rule 5")


@pytest.mark.parametrize("key, text, broken", [
    ("commands/c.md", _LINK, True),
    ("commands/c.md", _link(_COMMAND_FALLBACK), False),
    ("commands/c.md", _link(_SKILL_FALLBACK), True),
    ("skills/s", _link(_SKILL_FALLBACK), False),
    ("skills/s", _link(_COMMAND_FALLBACK), True),
    ("skills/s/references/r.md", _link("../../start-session/references/asking-the-user.md"), False),
])
def test_a_link_also_opens_the_guide_from_the_source_tree(
    tmp_path: Path, key: str, text: str, broken: bool,
) -> None:
    """PR #1343 review: the commands say to read their skill from
    `../skills/` when `.agents/skills` isn't present, and the guide link named
    only the installed path, so an agent running from the source tree couldn't
    open the guide. A relative path that doesn't land on the guide is broken
    too."""
    skill = {"SKILL.md": text + _ASKS}
    if key.startswith("skills/s/references"):
        skill = {"SKILL.md": _ASKS, "references/r.md": text}
    commands = {"c.md": text + _ASKS} if key.startswith("commands/") else {}
    agents = _bundle(tmp_path, skills={"start-session": _GUIDE, "s": skill}, commands=commands)
    entry = "commands/c.md" if key.startswith("commands/") else "skills/s"
    other = "" if entry == "skills/s" else '["skills/s"]\nasks = false\nwhy = "Holds nothing."\n'
    failures = _check(agents, f"""
        ["skills/start-session"]
        asks = false
        why = "Holds the rules."

        ["{entry}"]
        asks = true
        why = "Asks."
        types = ["decision"]

        {other}
    """)
    assert _broken(failures, entry, "fallback") is broken


@pytest.mark.parametrize("text, phrase", [
    ("Ask: which one stays?\n", "ask which one"),
    ("Ask **the user** which one stays.\n", "ask the user"),
    ("Ask `the maintainer` first.\n", "ask the maintainer"),
])
def test_punctuation_and_markdown_around_ask_are_still_found(
    tmp_path: Path, text: str, phrase: str,
) -> None:
    """The maintainer's review of PR #1343 found that a colon or bold text
    after "Ask" hid the phrase from rule 6."""
    agents = _bundle(tmp_path, skills={"quiet": {"SKILL.md": text},
                                       "explained": {"SKILL.md": text}})
    failures = _check(agents, f"""
        ["skills/quiet"]
        asks = false
        why = "Reports only."

        ["skills/explained"]
        asks = false
        why = "Says {phrase}, but only to describe a caller."
    """)
    assert _broken(failures, "skills/quiet", "rule 6")
    assert not _broken(failures, "skills/explained", "rule 6")


def test_two_phrases_with_the_same_start_are_explained_separately(tmp_path: Path) -> None:
    """The maintainer's review of PR #1343 found that "ask the user" and "ask
    the maintainer" both matched as "ask the", so a `why` that explained one
    explained the other."""
    text = "Callers ask the user later. This step asks the maintainer to approve it.\n"
    agents = _bundle(tmp_path, skills={"quiet": {"SKILL.md": text}})
    failures = _check(agents, """
        ["skills/quiet"]
        asks = false
        why = "Only says that callers ask the user later."
    """)
    line = next(line for line in failures if line.startswith("skills/quiet: rule 6:"))
    assert "asks the maintainer" in line
    assert "ask the user" not in line


@pytest.mark.parametrize("types, broken", [(None, True), ('["guess"]', True), ('["decision"]', False)])
def test_an_asking_entry_names_its_question_types(
    tmp_path: Path, types: str | None, broken: bool,
) -> None:
    """C25. The types are what tell a decision from an approval when the
    callers adopt the standard (AC10)."""
    agents = _bundle(tmp_path, skills={"asker": {"SKILL.md": _LINK + _ASKS}})
    line = f"types = {types}\n" if types else ""
    failures = _check(agents, f"""
        ["skills/asker"]
        asks = true
        why = "Asks."
        {line}
    """)
    assert _broken(failures, "skills/asker", "types") is broken


_REPO = Path(__file__).resolve().parent.parent
_INVENTORY = _REPO / "tests" / "asking_inventory.toml"


def _main_inventory() -> _Main:
    """`main`'s inventory, read the way research R1 says. The ref is checked
    first, so "no `main` to compare with" stays apart from "`main` has no
    inventory yet", and only the second one passes."""
    ref = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "origin/main"],
                         cwd=_REPO, capture_output=True, text=True)
    if ref.returncode != 0:
        return _UNREADABLE
    path = _INVENTORY.relative_to(_REPO).as_posix()
    show = subprocess.run(["git", "show", f"origin/main:{path}"],
                          cwd=_REPO, capture_output=True, text=True)
    if show.returncode == 0:
        return tomllib.loads(show.stdout)
    # git says a path is missing from a commit in one of two ways, depending
    # on whether the file exists in the working tree.
    if "does not exist in" in show.stderr or "exists on disk, but not in" in show.stderr:
        return None
    return _UNREADABLE


def test_a_conflict_quote_has_to_appear_in_the_entry_s_files(tmp_path: Path) -> None:
    """Code review run 004 (c1): c2439fc removed the analyze wrapper's "ask
    about all of them in one question", and its `conflict` line stayed. The
    inventory then listed a conflict that no longer existed, and nothing
    compared the quote with the file it names."""
    agents = _bundle(tmp_path, skills={"pick": {"SKILL.md": _LINK + "Ask the user which one.\n"}})
    entry = """
        ["skills/pick"]
        asks = true
        why = "Asks which one to keep."
        types = ["decision"]
        conflict = "{quote}"
    """
    stale = _check(agents, entry.format(quote="ask about all of them in one question"))
    assert _broken(stale, "skills/pick", "conflict")
    present = _check(agents, entry.format(quote="Ask the user  which one."))
    assert not _broken(present, "skills/pick", "conflict")


def test_the_inventory_records_each_tracked_conflict_with_the_guide() -> None:
    """Code review run 004 (c1): the start-session and orchestrate instructions
    that conflict with the guide's defaults were tracked with their owners
    (#434, #1345), and the inventory, which AC10 says names each conflicting
    instruction, recorded neither."""
    entries = tomllib.loads((_REPO / "tests" / "asking_inventory.toml").read_text())
    assert entries["skills/start-session"]["conflict"] == "with no table or heading"
    assert entries["skills/speckit-orchestrate"]["conflict"] == "displays `warnings` first"
    assert "conflict" not in entries["commands/speckit.analyze.md"]


def test_the_shipped_inventory_passes_every_rule() -> None:
    """C11. The rules above, run on what wfctl ships. Each exception names an
    issue in `#<n>` form, and the human reviewer checks in the PR review that
    the issue is open and its branch owns the skill, since no test can."""
    assert _INVENTORY.is_file(), f"{_INVENTORY.name} is missing"
    failures = _check(_AGENTS, _INVENTORY.read_text(), _main_inventory())
    assert failures == [], "\n".join(failures)


_TABLE_SCRIPT = _REPO / ".github" / "scripts" / "asking_exceptions.py"


def _table(inventory: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(_TABLE_SCRIPT), str(inventory)],
                          capture_output=True, text=True)


def test_the_exceptions_table_lists_exactly_the_skills_still_owed_a_link(tmp_path: Path) -> None:
    """C30. The PR body carries this table so the remaining integrations stay
    visible until each owner adopts the link (FR-019). A row for a skill that
    already links, or a missing row, would misstate what is still owed."""
    inventory = tmp_path / "inventory.toml"
    entries = """
        ["skills/owed"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "#7"

        ["commands/owed.md"]
        asks = true
        why = "Asks."
        types = ["decision"]
        exception = "#8"

        ["skills/linked"]
        asks = true
        why = "Asks."
        types = ["decision"]
    """
    inventory.write_text(entries)
    full = _table(inventory)
    assert full.returncode == 0, full.stderr
    rows = [line for line in full.stdout.splitlines() if line.startswith("| `")]
    assert rows == ["| `commands/owed.md` | #8 | pending owner |",
                    "| `skills/owed` | #7 | pending owner |"]

    inventory.write_text(entries.replace('exception = "#8"', ""))
    fewer = _table(inventory)
    assert [line for line in fewer.stdout.splitlines() if line.startswith("| `")] == [
        "| `skills/owed` | #7 | pending owner |"]


@pytest.mark.parametrize("text", [None, "not = [toml"])
def test_the_exceptions_table_refuses_an_inventory_it_cannot_read(
    tmp_path: Path, text: str | None,
) -> None:
    """C30, P2. An empty table would read as every owner having adopted the
    link, so a missing or broken inventory fails and names the file."""
    inventory = tmp_path / "inventory.toml"
    if text is not None:
        inventory.write_text(text)
    result = _table(inventory)
    assert result.returncode != 0
    assert str(inventory) in result.stderr


# The guide. The record `shared-communication-standard` splits it into the
# required information, which every reply that asks includes, and the shipped
# defaults for how the reply reads. These check that the guide says both, in
# that order, and that the sections the maintainer approved word for word are
# still those words.

_APPROVED = _REPO / "tests" / "asking_approved_sections.md"
_DEFAULTS = "Shipped defaults"
_DEFAULT_ORDER = [
    "Decide what deserves the user's attention",
    "Make the explanation hold together",
    "Organize it so it's easy to navigate",
    "Give the detail the user asks for",
    "Write so it's understood the first time",
]


def _flat(text: str) -> str:
    return " ".join(text.split())


def _sections(text: str) -> list[tuple[str, str]]:
    """Each heading's text, at any level, with the body under it up to the
    next heading. A heading inside a fenced block isn't one."""
    sections: list[tuple[str, list[str]]] = [("", [])]
    fenced = False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        heading = re.match(r"#{1,6} (.+)", line)
        if heading and not fenced:
            sections.append((heading.group(1).strip(), []))
        else:
            sections[-1][1].append(line)
    return [(heading, _flat("\n".join(body))) for heading, body in sections]


def _guide() -> list[tuple[str, str]]:
    return _sections(_RULES.read_text())


def _approved(heading: str) -> str:
    return dict(_sections(_APPROVED.read_text()))[heading]


# The maintainer's own wording for the sixth required item, given on
# 2026-12-21. It is pinned word for word in the guide and the record, since a
# paraphrase could narrow what "enough context" covers.
_MINIMUM_CONTEXT = (
    "When requesting a consequential decision, provide enough context for the "
    "user to understand the intended outcome, why the situation matters, and how "
    "the available choices affect that outcome. Use the context already "
    "established in the conversation."
)


def _record_decision() -> str:
    text = (_REPO / "docs" / "architecture" / "shared-communication-standard.md").read_text()
    return " ".join(text.split("## Decision", 1)[1].split("## Boundary", 1)[0].split())


def test_the_record_and_the_guide_carry_the_same_six_required_items() -> None:
    """The coherence default also asks for the business context, but #1338
    lets a user turn a default off. Minimum decision context is required so
    that turning the default off can't remove it, and the guide and the record
    have to agree on the wording."""
    decision = _record_decision()
    assert _MINIMUM_CONTEXT in decision
    assert "6. Minimum decision context." in decision
    assert "These six are always included" in _RULES.read_text()


def test_each_required_item_says_what_the_reply_states() -> None:
    """C24 round 2: a fresh-context writer followed the guide, and a separate
    grader failed both decision replies. Neither said it would wait for the
    answer, the push question never said the push was the maintainer's call,
    and the review reply said what a yes permits for only one of three
    options. Items 1, 3, and 5 described what the agent does, not what the
    reply says, so the writer had nothing telling it to state them."""
    guide = _guide()
    split = [heading for heading, _ in guide].index(_DEFAULTS)
    required = " ".join(" ".join(body.split()) for _, body in guide[:split])
    assert "say so in the reply, and say why" in required
    assert "For each option that needs their approval" in required
    # The second round made item 5 say whether the agent waits, since some
    # steps go on without an answer. A step that waits still has the reply
    # say so.
    assert "Say in the reply whether you'll wait for their answer" in required
    assert "so the reply says you'll wait" in required


def test_the_guide_states_the_required_information_before_the_defaults() -> None:
    """C13. A default can be overridden later (#1338) and the required
    information can't, so a reader has to be able to tell the two apart. The
    clarity section is pinned word for word, since the maintainer approved it."""
    guide = _guide()
    headings = [heading for heading, _ in guide]
    assert _DEFAULTS in headings, headings
    split = headings.index(_DEFAULTS)
    required = " ".join(body for _, body in guide[:split]).lower()
    for item in ("who decides", "material risks, unknowns, and costs",
                 "what each approval permits, and what stays pending",
                 "which approvals stay separate", "when to wait for an answer",
                 "minimum decision context"):
        assert item in required, item
    assert _MINIMUM_CONTEXT in " ".join(body for _, body in guide[:split])

    defaults = dict(guide[split:])
    assert "never remove the required information" in defaults[_DEFAULTS]
    detail = defaults["Give the detail the user asks for"]
    for depth in ("Level 1", "Level 2", "Level 3"):
        assert depth in detail
    assert "drill down" in detail
    assert headings[split + 1:] == _DEFAULT_ORDER
    assert guide[-1][1] == _approved("Write so it's understood the first time")


@pytest.mark.parametrize("outcome", [
    "a yes covers only the request it answers",
    "If a yes could cover more than one request, ask which one it covers before you act",
    "One more review round accepts no commits",
    '"Fix it" approves that fix and nothing beyond it',
    '"Tell me more" asks for detail, and the question stays open',
    '"Thanks" approves nothing',
])
def test_the_guide_says_what_each_kind_of_answer_approves(outcome: str) -> None:
    """C14. In #1267's 12 runs, every agent took "Finish the review" as
    permission for more review rounds. The six replies the evaluation used each
    need their outcome stated, since an agent reads an answer by what it says."""
    assert outcome in _flat(_RULES.read_text())


def test_the_coherence_section_is_the_approved_text_and_nothing_repeats_it() -> None:
    """C26. The maintainer approved this section word for word. The phrases
    below open the organization texts it took over, so a copy of one left in
    another section would say the same thing twice."""
    guide = _guide()
    heading = "Make the explanation hold together"
    assert dict(guide).get(heading) == _approved(heading)
    for other, body in guide:
        if other == heading:
            continue
        for phrase in ("immediate orientation", "original objective",
                       "business objective when", "what we are trying to accomplish"):
            assert phrase not in body.lower(), (other, phrase)


def test_the_prioritization_section_is_the_approved_text_and_comes_first() -> None:
    """C32. Prioritization comes first because it decides what goes into the
    reply. It took over coherence's step on keeping to the decision and the
    organization rule against narration, so neither appears anywhere else."""
    guide = _guide()
    heading = "Decide what deserves the user's attention"
    assert dict(guide).get(heading) == _approved(heading)
    for other, body in guide:
        if other == heading:
            continue
        for phrase in ("keep to the decision at hand", "narrate"):
            assert phrase not in body.lower(), (other, phrase)


def test_the_readme_describes_the_shared_guidance_once_and_promises_no_control() -> None:
    """C17. The record says the README describes the shared approach once it
    ships, without promising identical replies, and without naming a way to
    change the defaults, since that control (#1338) hasn't shipped."""
    readme = (_REPO / "README.md").read_text()
    section = readme.split("\n## What it adds\n")[1].split("\n## ")[0]
    blocks = [_flat(block) for block in section.split("\n\n") if block.strip()]
    about = [block for block in blocks
             if "explain" in block.lower() and "decision" in block.lower()]
    assert len(about) == 1, about
    assert "customiz" not in about[0].lower()
    assert "override" not in about[0].lower()
    # Code review run 004 (c1): the test checks that an exception names an
    # issue, and a reviewer checks that the issue is open, so the README
    # mustn't credit the test with the second.
    assert "unless an open issue owns" not in about[0]
    # The maintainer's partial-delivery review of PR #1343: "A question says
    # who decides" read as a claim about what agents do, and nothing has shown
    # yet that agents follow the guide. The paragraph says what ships and
    # leaves agent behavior as unproven.
    assert "a question says" not in about[0].lower()
    assert "hasn't been shown" in about[0]


# Wording and timing the maintainer's review of PR #1343 found in the guide and
# the skills that use it.

def _oneline(path: Path) -> str:
    return " ".join(path.read_text().split())


def test_a_recommendation_is_required_only_where_one_belongs() -> None:
    """The organization defaults said the problem and a recommendation always
    appear, which told a comprehension question to supply its own answer and a
    progress report to invent a problem."""
    guide = _oneline(_RULES)
    assert "The problem and your recommendation always appear" not in guide
    organize = guide.split("### Organize it so it's easy to navigate")[1].split(" ### ")[0]
    assert "a decision request or advice" in organize
    assert "when the evidence supports one" in organize
    assert "doesn't supply the answer" in organize
    assert "invented problem or recommendation" in organize
    quiet = guide.split("## When you aren't asking for a decision")[1].split(" ## ")[0]
    assert "doesn't supply the answer" in quiet


def test_the_session_reads_the_guide_before_its_first_explanation() -> None:
    """start-session briefed the user at step 7 and only read the guide at
    step 8, before a question. The briefing is the first explanation a session
    gives, and it asks nothing, so the guide never shaped it."""
    skill = _SKILLS / "start-session" / "SKILL.md"
    text = _oneline(skill)
    workflow = text[text.index("## Workflow"):]
    guide = "references/asking-the-user.md"
    # PR #1343 review, second round: the read sat after step 6's report of the
    # marked commits, which asks the user to decide, so checking it came before
    # step 7 passed while the first explanation went out unguided. Each
    # instruction to tell the user something has to come after the read.
    explains = list(re.finditer(r"\b[Rr]eport (?:what|the)\b|Brief the user|\bask it\b", workflow))
    assert explains, "start-session no longer says to report or brief anything"
    assert workflow.index(guide) < explains[0].start()
    # A refused `wfctl start` stops at step 1 and never reaches step 6, so its
    # report reads the guide on its own path.
    refused = workflow[workflow.index("If `wfctl start` exits 1"):workflow.index("2. **Load")]
    assert refused.index(guide) < refused.index("eport what it printed")
    alignment = workflow[workflow.index("6. **Check alignment"):workflow.index("7. **Brief")]
    assert alignment.index(guide) < alignment.index("eport the marked commits")
    assert "Read this before your first explanation to the user" in _oneline(_RULES)


_NO_ANSWER_RULES = {
    "end-session": "A run where nobody answers takes the action rather than stopping on the question",
    "speckit-delivery-plan": "a run where nobody answers creates them rather than stopping on the question",
}


def test_the_reply_says_what_happens_without_an_answer_and_leaves_the_step_s_authority_alone() -> None:
    """PR #1343 review, second round: item 5 told every reply to say the agent
    waits, while end-session and speckit-delivery-plan go on when nobody
    answers, under accepted records this PR doesn't change. A reply that
    promises a wait the step won't keep misleads the user. The fix is in what
    the reply says, so each step's rule for acting without an answer stays
    word for word, and silence still approves nothing."""
    required = _oneline(_RULES).split("## Explain the decision")[0]
    item5 = required[required.index("5. **When to wait for an answer.**"):
                     required.index("6. **Minimum decision context.**")]
    assert "whether you'll wait" in item5
    assert "goes on when nobody answers" in item5
    assert "what you'll do if no answer comes" in item5
    assert "what permits it" in item5
    assert "Silence isn't an answer, and it approves nothing." in item5
    for skill, rule in _NO_ANSWER_RULES.items():
        text = _oneline(_SKILLS / skill / "SKILL.md")
        assert rule in text, f"{skill}'s rule for acting without an answer changed"
        assert "say what you'll do if nobody answers" in text, skill


def test_analyze_asks_a_separate_question_for_each_filing() -> None:
    """The analyze wrapper asked about every filing in one question, while the
    guide says each independent approval is its own question."""
    text = _oneline(_AGENTS / "commands" / "speckit.analyze.md")
    assert "ask about all of them in one question" not in text
    assert "a separate question for each finding" in text


def test_no_caller_repeats_the_guide_s_rule_on_separate_approvals() -> None:
    """C15. The fix for the analyze wrapper's one-question filing copied the
    guide's "don't read a yes to one as a yes to another" into the wrapper.
    A copied rule drifts from the guide the first time either one is edited,
    so the wrapper says what its own step asks and points at the guide."""
    rule = "read a yes to one as a yes to another"
    copies = [str(p.relative_to(_AGENTS)) for p in sorted(_AGENTS.rglob("*.md"))
              if p != _RULES and rule in _oneline(p)]
    assert copies == []


def test_the_analyze_filing_step_names_the_guide_rule_by_its_title() -> None:
    """Both review groups' run 007. The filing step pointed at "the guide's
    item 4", but the guide has several numbered lists, and in "Read each
    answer for what it approves" item 4 is the "Fix it" reply. A title stays
    right when the guide's lists are renumbered."""
    text = _oneline(_AGENTS / "commands" / "speckit.analyze.md")
    assert "the guide's item 4" not in text
    assert "Which approvals stay separate" in text


def test_orchestrate_leads_with_what_a_hold_means_before_wfctl_s_line() -> None:
    """The orchestrate skill showed wfctl's hold line first, which puts a
    workflow constraint ahead of the work it serves, against the guide's
    prioritization defaults."""
    text = _oneline(_SKILLS / "speckit-orchestrate" / "SKILL.md")
    assert "show the line wfctl gives first" not in text
    assert "say what the hold means for the work" in text
    # Code review run 004 (c1): the stall and attention branches open on their
    # `Display` line, so an agent reading one branch alone showed wfctl's line
    # first. The preamble says it covers them.
    assert "Say what the hold means before the `Display` line of the stall and `attention` branches below" in text

"""The rules for asking the user, and the skills that send an agent to them.

wfctl ships one copy of the rules, in
`start-session/references/asking-the-user.md`, and every skill that asks links
to it (`questions-asked-by-shared-method`,
`1181-asking-rules-reference-file`). An agent that follows a link to nothing
asks without the rules and reports no error, so a link can break without anyone
noticing (#1181).

These check that the text is there and can be reached. Whether an agent asks
better questions with it is in the evaluation recorded in the feature's spec
folder.
"""
from __future__ import annotations

import re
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


def _wrong_paths(text: str) -> list[str]:
    """The paths in `text` that name the rules file but not where it installs."""
    return [path for path in _ANY_PATH.findall(text) if path != _INSTALLED]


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
    assert _wrong_paths(text) == []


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


def test_every_link_opens_the_rules_in_an_installed_project(
    agent_dir: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C13. Installed from the real bundle, because an agent follows the link in
    its own project. The source tree can hold a file the install leaves out."""
    monkeypatch.setattr("wfctl.install.BUNDLE_ROOT", _PACKAGE)
    result = CliRunner().invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output

    root = tmp_path
    broken = []
    linking = set()
    for md in sorted([*(root / ".agents").rglob("*.md"), *(root / ".claude").rglob("*.md")]):
        for path in _ANY_PATH.findall(md.read_text()):
            linking.add(md.relative_to(root).as_posix())
            # A skill names its own files from its own folder, and any other
            # skill's from the root of the project.
            base = root if path.startswith(".agents/") else md.parent
            if not (base / path).is_file():
                broken.append((md.relative_to(root).as_posix(), path))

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


def _check(agents: Path, inventory: str, main: _Main = None) -> list[str]:
    """Every rule the inventory breaks, one line each. A stand-in until the
    check is written, so the tests below fail on their assertions."""
    return []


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
    assert "on `main` first" in next(line for line in failures if line.startswith("skills/new: rule 4:"))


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


@pytest.mark.parametrize("phrase", ["wfctl ask", "AskUserQuestion", "Ask The User",
                                    "ask the maintainer"])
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
        why = "Only says that its callers {phrase.lower()}."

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

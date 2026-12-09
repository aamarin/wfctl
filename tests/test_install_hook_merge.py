"""Filesystem round-trip for the merge install mode, through the CLI.

`test_settings_merge.py` proves `_settings`'s dict-in/dict-out rules; this file
proves the commands that call it — install writes only on change, uninstall
restores what it didn't own, doctor reports drift — against a real settings
file on a real repo. `agent_dir` (conftest) is a git repo with
`WFCTL_REPO_ROOT` pointed at it; `bundle` (autouse) fakes the installed tree so
nothing here depends on wf-skills' real content.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from typer.testing import CliRunner

from wfctl.evidence import PROMPTED
from wfctl.install import _settings
from wfctl.cli import (
    ASK_RULES,
    AUTO_CONTINUE_HOOK_COMMAND,
    DENY_RULE,
    GUARD_HOOK_COMMAND,
    HOOK_COMMAND,
    MANAGED_HOOKS,
    RESTART_HOOK_COMMAND,
    _managed_permissions,
    app,
)

runner = CliRunner()

# These tests are about what a change to an existing settings file does, so the
# user at the terminal says yes. `test_settings_ask.py` covers the no and the
# missing terminal.
pytestmark = pytest.mark.usefixtures("settings_yes")

# Every `ask` rule install writes: #407's auto-approve rules, then one per
# spelling in `PROMPTED` (#833).
_ALL_ASK = (*ASK_RULES, *(f"Bash({e.text}:*)" for e in PROMPTED))

# The literal `Stop` command a wfctl before #476 installed for the reply-shape
# checker. Hand-typed rather than imported, because this wfctl no longer defines
# a constant for it — a settings file installed by that wfctl still carries this
# string verbatim, and the merge has to recognize and prune it as a wfctl row it
# no longer ships, the same way it prunes any other renamed or retired one.
_OLD_RESPONSE_SHAPE_COMMAND = "wfctl hook response-shape 2>/dev/null || true"


def test_managed_hooks_ships_no_response_shape_row() -> None:
    """#476 retired the reply-shape checker. A `response-shape` row back in
    `MANAGED_HOOKS` is the checker returning — this is the regression pin, not
    the mechanism: `test_a_repo_with_the_old_reply_check_on_stop_gets_it_pruned_…`
    below covers what an existing settings file does about it."""
    subcommands = {_settings.subcommand_of(command) for _, command in MANAGED_HOOKS}
    assert "response-shape" not in subcommands


def _settings_path(repo_root: Path) -> Path:
    return repo_root / ".claude" / "settings.json"


def _named_source(root: Path) -> Path:
    """A bundle other than the running one, for a run given `--from`."""
    (root / "agents" / "skills" / "test-skill").mkdir(parents=True)
    (root / "agents" / "skills" / "test-skill" / "SKILL.md").write_text("# s\n")
    (root / "agents" / "commands").mkdir(parents=True)
    (root / "agents" / "commands" / "test-cmd.md").write_text("# c\n")
    return root


def _manifest(repo_root: Path) -> dict:
    return json.loads((repo_root / ".wf-skills-manifest.json").read_text())


# --- US1: install merges without disturbing what's already there -----------

def test_install_preserves_foreign_permissions_and_hooks_and_adds_its_own(
    agent_dir: Path,
) -> None:
    """The acceptance criterion for the whole mode: everything the consumer had
    is where they left it, and wfctl added only its own rows.

    A managed mirror would have replaced the file. The diff excluding wfctl's
    entries has to be empty, or the mode has cost the consumer the settings it
    exists to preserve. Their `PreToolUse` group matters most here — it is the
    event wfctl now writes to as well, so theirs has to survive beside it rather
    than be adopted or replaced."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    foreign = {
        "permissions": {"allow": ["Bash(git status:*)"]},
        "hooks": {
            "UserPromptSubmit": [
                {"hooks": [{"type": "command", "command": "./scripts/mine.sh"}]}
            ],
            "PreToolUse": [
                {"matcher": "Bash", "hooks": [{"type": "command", "command": "./guard.sh"}]}
            ],
        },
    }
    settings_path.write_text(json.dumps(foreign, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output

    after = json.loads(settings_path.read_text())
    assert after["permissions"]["allow"] == foreign["permissions"]["allow"]
    assert after["permissions"]["deny"] == [DENY_RULE]
    # Their guard script keeps its own group, its matcher and its position.
    assert after["hooks"]["PreToolUse"][0] == foreign["hooks"]["PreToolUse"][0]
    assert after["hooks"]["UserPromptSubmit"][0] == foreign["hooks"]["UserPromptSubmit"][0]
    managed = [
        h["command"]
        for g in after["hooks"]["UserPromptSubmit"]
        for h in g["hooks"]
        if h["command"] == HOOK_COMMAND
    ]
    assert managed == [HOOK_COMMAND]
    assert after["hooks"]["PreToolUse"][1] == {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": GUARD_HOOK_COMMAND}],
    }


def test_install_creates_a_valid_settings_file_when_none_exists(agent_dir: Path) -> None:
    """A consumer who has never written a settings file gets a valid one, not a
    fragment the harness rejects — and `created` is recorded so uninstall knows
    the file is wfctl's to delete rather than theirs to edit."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    assert not _settings_path(repo_root).exists()

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output

    after = json.loads(_settings_path(repo_root).read_text())
    assert after == {
        "hooks": {
            "UserPromptSubmit": [
                {"hooks": [{"type": "command", "command": HOOK_COMMAND}]}
            ],
            "Stop": [
                {"hooks": [{"type": "command", "command": RESTART_HOOK_COMMAND}]},
                {"hooks": [{"type": "command", "command": AUTO_CONTINUE_HOOK_COMMAND}]},
            ],
            "PreToolUse": [
                {
                    "matcher": "Bash",
                    "hooks": [{"type": "command", "command": GUARD_HOOK_COMMAND}],
                }
            ],
        },
        "permissions": {"deny": [DENY_RULE], "ask": list(_ALL_ASK)},
    }


def test_install_warns_on_invalid_json_and_still_completes_every_other_target(
    agent_dir: Path,
) -> None:
    """One malformed settings file must not cost the consumer the whole install.
    A refusal here would trade a working skills tree for a file they have to fix
    before they can have either — FR-010.

    The file is reported once, and checked below on the bytes as well, where
    "left unchanged" is a fact rather than a claim in a sentence."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text("{not valid json")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert result.output.count("settings.json: ") == 1, result.output
    assert "can't read it, so it was left unchanged" in result.output
    # Untouched means untouched: the malformed bytes are exactly what was there.
    assert settings_path.read_text() == "{not valid json"
    # Every other target still lands.
    assert (repo_root / ".agents" / "skills" / "test-skill" / "SKILL.md").exists()
    assert (repo_root / ".claude" / "commands" / "test-cmd.md").exists()


def test_agents_without_hook_support_do_not_merge_hooks(agent_dir: Path) -> None:
    """An agent without hook support (like `codex`) does not merge hooks into a file."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])

    result = runner.invoke(app, ["install-skills", "--agent", "codex"])
    assert result.exit_code == 0, result.output
    assert not _settings_path(repo_root).exists()
    assert not (repo_root / ".bob" / "settings.json").exists()
    manifest = _manifest(repo_root)
    assert "merged" not in manifest.get("codex", {})


def test_install_merges_hooks_for_bob_agent(agent_dir: Path) -> None:
    """`install-skills --agent bob` merges PreToolUse, UserPromptSubmit, and Stop
    hooks into `.bob/settings.json` with ^(execute_command|run_shell_command)$ matcher."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    bob_settings_path = repo_root / ".bob" / "settings.json"
    assert not bob_settings_path.exists()

    result = runner.invoke(app, ["install-skills", "--agent", "bob"])
    assert result.exit_code == 0, result.output

    after = json.loads(bob_settings_path.read_text())
    assert after["hooks"]["UserPromptSubmit"] == [
        {"hooks": [{"type": "command", "command": HOOK_COMMAND}]}
    ]
    assert after["hooks"]["Stop"] == [
        {"hooks": [{"type": "command", "command": RESTART_HOOK_COMMAND}]}
    ]
    assert after["hooks"]["PreToolUse"] == [
        {
            "matcher": "^(execute_command|run_shell_command)$",
            "hooks": [{"type": "command", "command": GUARD_HOOK_COMMAND}],
        }
    ]
    manifest = _manifest(repo_root)
    assert "merged" in manifest.get("bob", {})
    # Every managed hook but auto-continue, which only Claude Code gets (#1009).
    assert len(manifest["bob"]["merged"]) == len(MANAGED_HOOKS) - 1


def test_doctor_reports_drift_when_bob_managed_hook_has_wrong_matcher(agent_dir: Path) -> None:
    """When Bob's PreToolUse matcher is altered, doctor lists the hook as a
    pending update, and leaves the exit code alone since only the user can
    apply it (#859)."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    bob_settings_path = repo_root / ".bob" / "settings.json"

    runner.invoke(app, ["install-skills", "--agent", "bob"])
    settings = json.loads(bob_settings_path.read_text())
    settings["hooks"]["PreToolUse"][0]["matcher"] = "Bash"
    bob_settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "⚠ .bob/settings.json needs these changes:" in result.output
    assert "~ hook  PreToolUse wfctl hook worktree-guard" in result.output
    assert "Run in your terminal: wfctl install-skills --agent bob" in result.output


# --- US2: reinstalling converges, never duplicates --------------------------

def test_reinstall_with_a_current_entry_does_not_reopen_the_file(agent_dir: Path) -> None:
    """A rewrite reflows the consumer's file, losing key order and array layout.
    That cost is acceptable once, on the install that adds the entry; paying it
    again on every reinstall that changes nothing is not."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    before_mtime = settings_path.stat().st_mtime_ns
    before_text = settings_path.read_text()

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert settings_path.stat().st_mtime_ns == before_mtime
    assert settings_path.read_text() == before_text


def test_reinstall_replaces_a_hand_edited_stale_entry_in_place(agent_dir: Path) -> None:
    """Converge on exactly one managed entry. Appending instead of replacing
    would leave the consumer running two wfctl hooks per turn, one of them a
    command that no longer exists."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"] = "wfctl hook old-name"
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output

    after = json.loads(settings_path.read_text())
    groups = after["hooks"]["UserPromptSubmit"]
    assert len(groups) == 1
    assert groups[0]["hooks"][0]["command"] == HOOK_COMMAND


def _with_command(command: str):
    """Rewrite the managed entry's command, for the "behind" drift case."""

    def rewrite(settings: dict) -> dict:
        settings["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"] = command
        return settings

    return rewrite


def test_doctor_is_silent_on_the_managed_hook_when_current(agent_dir: Path) -> None:
    """doctor reports drift, not presence — a correct entry must produce no line,
    or every clean run carries noise about a hook that is fine."""
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    result = runner.invoke(app, ["doctor"])
    assert "settings.json" not in result.output


@pytest.mark.parametrize(
    "break_it, expected_state",
    [
        (lambda s: {}, "+ hook  UserPromptSubmit wfctl hook user-prompt"),
        (_with_command("wfctl hook old-name"), "- hook  UserPromptSubmit wfctl hook old-name"),
    ],
    ids=["removed-by-hand", "installed-by-an-older-wfctl"],
)
def test_doctor_names_which_way_the_managed_hook_drifted(
    agent_dir: Path, break_it, expected_state: str
) -> None:
    """Missing and behind are different repairs — one says the consumer deleted
    the entry, the other that wfctl renamed the command underneath it. Asserted
    on the differing text because two tests checking only the shared exit code,
    path and fix command left the branch that picks between them uncovered.

    Exit 0 in both: since #859 only the user can apply the change, at their own
    terminal, so it's a warning rather than a finding.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings_path.write_text(
        json.dumps(break_it(json.loads(settings_path.read_text())), indent=2) + "\n"
    )

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "⚠ .claude/settings.json needs these changes:" in result.output
    assert "Run in your terminal: wfctl install-skills --agent claude" in result.output
    assert expected_state in result.output


# --- US3: uninstall removes only what wfctl owns -----------------------------

def test_uninstall_prunes_the_group_when_wfctls_entry_was_alone(agent_dir: Path) -> None:
    """wfctl's entry was the only content — install created the file, so an
    uninstall that empties it deletes it rather than leaving a `{}` scaffold
    wfctl invented (data-model.md's `created` field).

    Two managed events share this one file since #212, and that is the failure
    this now catches: sampling `created` per target rather than per pass, the
    second event sees the file the first one just created, records `created:
    False`, and uninstall — which unlinks only when the record clearing the last
    entry says the file is wfctl's — leaves the `{}` behind."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert _settings_path(repo_root).exists()

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output

    assert not _settings_path(repo_root).exists()


def test_uninstall_keeps_a_foreign_hook_sharing_the_same_group(agent_dir: Path) -> None:
    """The prune is per-entry, not per-group. A consumer who put their own hook
    in the same group as wfctl's must keep it — FR-006."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["UserPromptSubmit"].append(
        {"hooks": [{"type": "command", "command": "./my-hook.sh"}]}
    )
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output

    after = json.loads(settings_path.read_text())
    commands = [h["command"] for g in after["hooks"]["UserPromptSubmit"] for h in g["hooks"]]
    assert commands == ["./my-hook.sh"]


def test_uninstall_with_no_managed_entry_does_not_open_the_file(agent_dir: Path) -> None:
    """Uninstall touches nothing it does not own. A consumer who removed the
    entry by hand has a file wfctl has no reason to rewrite, and rewriting it
    would reflow their formatting for no change at all."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    # Simulate the consumer already having removed wfctl's entries by hand —
    # every one of them, hooks and the deny rule alike. Clearing only the hooks
    # would leave a rule wfctl still owns in the file, and removing that is work
    # uninstall is supposed to do.
    settings = json.loads(settings_path.read_text())
    settings["hooks"] = {}
    settings.pop("permissions", None)
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")
    before_mtime = settings_path.stat().st_mtime_ns

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert settings_path.stat().st_mtime_ns == before_mtime


# --- Failures during merge must not cost the consumer the install ----------

def test_a_failed_merge_keeps_the_prior_record_so_uninstall_still_finds_the_hook(
    agent_dir: Path,
) -> None:
    """The manifest layer is rewritten wholesale on every install, and the merge
    record was re-attached only when that install produced one. A single failed
    pass therefore dropped wfctl's claim on an entry that was still in the file:
    uninstall reported success, left the hook wired, and doctor said nothing.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    # A file the consumer already owns, so uninstall must edit it rather than
    # delete it — the case where a stranded entry actually stays stranded.
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(json.dumps({"permissions": {"allow": ["Bash(ls:*)"]}}))
    assert runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"]).exit_code == 0
    assert HOOK_COMMAND in settings_path.read_text()

    settings_path.chmod(0o000)
    try:
        runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    finally:
        settings_path.chmod(0o644)

    assert _manifest(repo_root)["claude"].get("merged"), "ownership was dropped"

    runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    remaining = settings_path.read_text()
    assert HOOK_COMMAND not in remaining
    assert "Bash(ls:*)" in remaining, "uninstall took the consumer's own settings"


def test_a_settings_write_that_fails_is_reported_not_raised(
    agent_dir: Path, monkeypatch
) -> None:
    """`_write_settings` was the one call in the merge with no guard around it,
    so an OSError escaped after the skills were copied and before the manifest
    was saved. The copies then existed with nothing recording them, and
    uninstall answered "Nothing installed" — unreachable without a manual rm.

    Fault-injected rather than driven by permissions: a read-only `.claude`
    makes the *copy loop* raise first (#143, predating this feature), and the
    test would pass without the guard it exists to pin.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])

    def boom(*args: object, **kwargs: object) -> None:
        raise PermissionError(13, "Permission denied")

    monkeypatch.setattr("wfctl.cli._write_settings", boom)
    result = runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert result.exit_code == 0
    assert (repo_root / ".wf-skills-manifest.json").exists(), "install left no manifest"
    assert "settings.json" in result.output


# --- What the merge owes a file it does not own ----------------------------

def test_the_merge_leaves_non_ascii_in_the_consumers_file_as_they_wrote_it(
    agent_dir: Path,
) -> None:
    """`json.dumps` defaults to `ensure_ascii=True`, so an accented path or a
    checkmark in a consumer's own permission came back as `\\uXXXX`. The file is
    committed and reviewed by a human — a diff that escapes every non-ASCII byte
    in it is the churn this mode exists to avoid.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"allow": ["Bash(echo café ✓ 日本:*)"]}}, indent=2)
        + "\n",
        encoding="utf-8",
    )

    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert "café ✓ 日本" in settings_path.read_text(encoding="utf-8")


def test_the_merge_keeps_the_consumers_file_mode(agent_dir: Path) -> None:
    """The write goes through mkstemp + os.replace, which installs a fresh file
    carrying the temp file's 0600 rather than the mode the consumer chose. A
    settings file that was group-readable stopped being so after an install."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(json.dumps({}, indent=2) + "\n")
    settings_path.chmod(0o664)

    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert settings_path.stat().st_mode & 0o777 == 0o664


def test_a_symlinked_settings_file_is_written_through_not_replaced(
    agent_dir: Path,
) -> None:
    """`os.replace` onto a symlink swaps the link for a regular file. The
    consumer's real settings never received the hook, and the link they had
    deliberately set up was gone with nothing saying so."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    real = repo_root / "real-settings.json"
    real.write_text(json.dumps({"permissions": {"allow": ["Bash(ls:*)"]}}, indent=2))
    settings_path.symlink_to(real)

    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert settings_path.is_symlink(), "the consumer's symlink was replaced"
    assert HOOK_COMMAND in real.read_text()


def test_a_settings_file_with_a_utf8_bom_still_merges(agent_dir: Path) -> None:
    """A BOM made the file permanently unmergeable — every install reported
    "Unexpected UTF-8 BOM" and named no remedy, so the hook could never install
    into a file an editor on Windows had written."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text("﻿" + json.dumps({}, indent=2), encoding="utf-8")

    result = runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert result.exit_code == 0
    assert HOOK_COMMAND in settings_path.read_text(encoding="utf-8-sig")


def test_a_failed_merge_does_not_claim_no_hook_is_installed(
    agent_dir: Path, monkeypatch
) -> None:
    """The warning read "left untouched, no hook installed" on every merge
    problem, including a reinstall where the entry is already in the file. A
    consumer who trusted it would go looking for a hook that was there."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    assert HOOK_COMMAND in _settings_path(repo_root).read_text()

    def boom(*args: object, **kwargs: object) -> None:
        raise PermissionError(13, "Permission denied")

    monkeypatch.setattr("wfctl.cli._write_settings", boom)
    _settings_path(repo_root).write_text(json.dumps({}, indent=2))
    result = runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])

    assert "no hook installed" not in result.output


def test_uninstall_reports_a_settings_file_it_could_not_parse(agent_dir: Path) -> None:
    """Uninstall skipped an unparseable file and then deleted the record naming
    it, on the reasoning that a broken file holds nothing of wfctl's. It does —
    one stray comma leaves the entry in place, now with nothing recording it."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    settings_path = _settings_path(repo_root)
    settings_path.write_text('{"hooks": {,}')

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])

    assert "settings.json" in result.output


def test_a_broken_symlink_at_the_settings_path_is_still_the_consumers(
    agent_dir: Path,
) -> None:
    """`path.exists()` follows the link, so a symlink whose target does not exist
    yet read as "no file here" and wfctl recorded the file as one it created.
    Uninstall then unlinks what it created — which is the consumer's symlink, not
    the settings inside it.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    target = repo_root / "real-settings.json"
    settings_path.symlink_to(target)
    assert not target.exists()

    runner.invoke(app, ["install-skills", "--agent", "claude", "--yes"])
    assert HOOK_COMMAND in target.read_text()

    runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert settings_path.is_symlink(), "uninstall removed the consumer's symlink"


def test_the_stop_entry_cannot_block_a_stop_when_wfctl_cannot_run_it() -> None:
    """A non-zero exit means the opposite thing on `Stop` than on
    `UserPromptSubmit`: it blocks the stop, so the agent is told to keep going
    and stops again. A wfctl older than the settings file — or gone from PATH
    without `uninstall-skills` — would answer with a usage banner and exit 2, and
    turn that into a loop at the end of every turn.

    Pinned rather than left to the reader of the string, because the `|| true`
    looks like sloppiness until you know which event it is on."""
    assert RESTART_HOOK_COMMAND.endswith("|| true")


def test_uninstall_prunes_the_file_after_an_upgrade_added_a_second_event(
    agent_dir: Path,
) -> None:
    """The sequence every existing consumer takes: installed when wfctl managed
    one event, re-installed once it managed two. `created` answers "did wfctl
    bring this file into existence", which is a fact about the *file* — sampled
    per entry, the `Stop` record written on the upgrade says `False`, and
    uninstall, which unlinks on the record that empties the file, leaves the `{}`
    behind. The test above installs once and cannot see it."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])

    # Roll the install back to what the previous wfctl left: one entry, one
    # record. Editing the manifest rather than pinning a released wfctl, because
    # what is under test is how *this* install reads a record it did not write.
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["hooks"]["Stop"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["merged"] = [
        r for r in manifest["claude"]["merged"] if r["event"] != "Stop"
    ]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output

    assert not settings_path.exists(), settings_path.read_text()


def test_uninstall_counts_settings_files_not_managed_entries(agent_dir: Path) -> None:
    """Two events share one file. Counting records reported "2 settings file(s)"
    where there is one — the same bug the install summary was deduped for, on the
    half that did not get the pass."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True, exist_ok=True)
    # Pre-existing content, so uninstall reports the file rather than deleting it.
    settings_path.write_text(json.dumps({"permissions": {"allow": ["Bash"]}}) + "\n")
    runner.invoke(app, ["install-skills", "--agent", "claude"])

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert "from 1 settings file(s)" in result.output, result.output


def test_doctor_names_what_a_missing_stop_hook_costs(agent_dir: Path) -> None:
    """Each event loses something different, and "the managed hook is gone" tells
    the reader neither. Pinned per event because two assertions matching only the
    shared prefix leave the branch that picks between them uncovered."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["hooks"]["Stop"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert "no handoff written first" in result.output
    assert "decay again mid-session" not in result.output


def test_doctor_reports_a_managed_event_the_recorded_install_never_had(
    agent_dir: Path,
) -> None:
    """A repo installed when wfctl managed one event has no `Stop` record, so a
    record-driven check would never look for the entry — and the bundle hash
    cannot see it either, since the hook adds nothing under `wfctl/agents/`. The
    feature would ship to nobody who already had wfctl."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["hooks"]["Stop"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["merged"] = [
        r for r in manifest["claude"]["merged"] if r["event"] != "Stop"
    ]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert "+ hook  Stop wfctl hook session-restart" in result.output, result.output


def test_a_manifest_record_without_created_does_not_crash_the_install(
    agent_dir: Path,
) -> None:
    """The manifest is gitignored and hand-editable, so a record can arrive
    without every key an install expects. Reading `created` as a subscript turned
    that into a crash on the install path — and the safe answer when it is absent
    is that wfctl did not create the file, since that costs an empty `{}` left
    behind where the other guess costs a consumer's file."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True, exist_ok=True)
    settings_path.write_text(json.dumps({"permissions": {"allow": ["Bash"]}}) + "\n")
    runner.invoke(app, ["install-skills", "--agent", "claude"])

    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    for record in manifest["claude"]["merged"]:
        del record["created"]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    after = json.loads(manifest_path.read_text())
    assert all(r["created"] is False for r in after["claude"]["merged"]), after

    # And the consumer's file survives, which is what the safe side buys.
    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert settings_path.exists()


# --- The receipt: who added the rule that cannot say so itself --------------

def _permissions(repo_root: Path) -> list[dict]:
    return _manifest(repo_root)["claude"].get("permissions", [])


def test_a_rule_the_repo_already_had_is_recorded_as_not_wfctls(agent_dir: Path) -> None:
    """The entire reason a receipt exists. `Bash(cd:*)` in a repo that wrote it
    themselves is indistinguishable from one wfctl installed, so the only moment
    authorship is observable is the install that first looks."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert _permissions(repo_root) == [
        {"path": ".claude/settings.json", "rule": DENY_RULE, "kind": "deny", "added": False},
        *({"path": ".claude/settings.json", "rule": rule, "kind": "ask", "added": True}
          for rule in _ALL_ASK),
    ]


def test_uninstall_leaves_a_rule_the_repo_wrote_themselves(agent_dir: Path) -> None:
    """SC-004. Losing a security rule the repo wrote, to an uninstall that
    believed it was cleaning up after itself, is the failure the receipt is
    built to prevent."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )

    runner.invoke(app, ["install-skills", "--agent", "claude"])
    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert json.loads(settings_path.read_text())["permissions"]["deny"] == [DENY_RULE]


def test_uninstall_removes_a_rule_wfctl_added(agent_dir: Path) -> None:
    """The other half. A receipt that never licensed a removal would leave
    wfctl's own entry denying `cd` with nothing left to explain why."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"allow": ["Bash(npm test)"]}}, indent=2) + "\n"
    )

    runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert _permissions(repo_root)[0]["added"] is True

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    after = json.loads(settings_path.read_text())
    assert after == {"permissions": {"allow": ["Bash(npm test)"]}}


def test_uninstall_says_when_it_leaves_an_edited_rule_behind(agent_dir: Path) -> None:
    """FR-020. Silence here would leave "your own entries were left alone"
    standing over an entry descended from wfctl's, which is the one reading of
    that line this feature must not allow."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["permissions"]["deny"] = ["Bash(cd:/tmp/*)"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert "Bash(cd:/tmp/*)" in result.output
    assert DENY_RULE in result.output
    assert json.loads(settings_path.read_text())["permissions"]["deny"] == [
        "Bash(cd:/tmp/*)"
    ]


# --- The refusal -----------------------------------------------------------

def test_install_refuses_over_a_rule_the_repo_removed(agent_dir: Path) -> None:
    """FR-017. Re-adding it silently makes "you may remove this" theatre;
    stepping over it silently hides a decision someone made."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 1, result.output
    assert DENY_RULE in result.output
    assert "--force" in result.output
    assert "permissions" not in json.loads(settings_path.read_text())


def test_the_refusal_keeps_the_source_the_run_was_given(
    tmp_path_factory: pytest.TempPathFactory, agent_dir: Path
) -> None:
    """`--from` is one-shot, so a forced line without it does not fail. It
    succeeds, installs the running bundle over the one the reader named, and
    records the rule as wfctl's on the way.

    The source sits under a directory holding a space, because an unquoted one
    prints as two arguments and the second is rejected.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    source = _named_source(tmp_path_factory.mktemp("named source"))
    args = ["install-skills", "--agent", "claude", "--from", str(source), "--yes"]
    result = runner.invoke(app, args)
    assert result.exit_code == 0, result.output
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, args)

    assert result.exit_code == 1, result.output
    assert f"--agent claude --from '{source}' --force" in result.output


def test_the_refusal_copies_nothing(agent_dir: Path) -> None:
    """The placement is the risk, not the logic. `_merge_permissions` runs past
    the skill copies, so a check written beside it would refuse over a tree it
    had already half-installed."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    skill = repo_root / ".agents" / "skills" / "test-skill" / "SKILL.md"
    skill.write_text("edited by hand\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 1, result.output
    # Untouched, not merely unreported: a half-install would have overwritten it.
    assert skill.read_text() == "edited by hand\n"


def test_a_receipt_of_theirs_refuses_the_same_way(agent_dir: Path) -> None:
    """A receipt is wfctl's record that it looked at this entry, not a claim of
    ownership. The repo is equally entitled to delete a rule wfctl installed and
    one it merely noticed, and both are changes only a person can explain."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert _permissions(repo_root)[0]["added"] is False

    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 1, result.output


def test_force_reasserts_the_rule_and_records_it_as_wfctls(agent_dir: Path) -> None:
    """`--force` is the person answering the refusal. A run that re-asserted the
    rule did add it, so a receipt still reading `added: false` afterwards would
    have uninstall leave wfctl's own entry behind."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude", "--force"])
    assert result.exit_code == 0, result.output
    assert json.loads(settings_path.read_text())["permissions"]["deny"] == [DENY_RULE]
    assert _permissions(repo_root)[0]["added"] is True


def test_an_unreadable_settings_file_warns_rather_than_refusing(agent_dir: Path) -> None:
    """FR-014 outranks FR-017. Drift is not established by failing to read, and
    refusing here would hold the whole skills tree hostage to a stray comma."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings_path.write_text("{not valid json")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert settings_path.read_text() == "{not valid json"
    assert (repo_root / ".agents" / "skills" / "test-skill" / "SKILL.md").exists()


def test_a_fresh_install_never_trips_the_refusal(agent_dir: Path) -> None:
    """Two installs run with nobody watching — `post_create` on a new worktree,
    and `/start-session` refreshing a stale mirror with `--yes`. Neither may meet
    a refusal on a tree that has no receipt yet, and an exit code alone does not
    show that: a run can exit 0 having printed the ✗ for a different path. The
    receipt and the absence of a refusal are what this asserts."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert "no longer carries" not in result.output
    assert _permissions(repo_root) == [
        {"path": ".claude/settings.json", "rule": DENY_RULE, "kind": "deny", "added": True},
        *({"path": ".claude/settings.json", "rule": rule, "kind": "ask", "added": True}
          for rule in _ALL_ASK),
    ]
    # nit 4: the one line that ever explains where a blanket `cd` denial came
    # from. Nothing else in the suite reaches it, so deleting it stayed green.
    # A created file isn't asked about, so its change list carries the reason.
    assert "+ deny rule  Bash(cd:*)" in result.output
    assert "the guard reads a command as text" in result.output
    assert "✓ .claude/settings.json created" in result.output


# --- The two that would otherwise hold by omission -------------------------

def test_the_base_layer_installs_no_guard_entry_and_no_rule(agent_dir: Path) -> None:
    """FR-016. `PreToolUse` and `permissions` are Claude Code's schema, and the
    base layer is agent-agnostic. Nothing fails today if that stops being true,
    which is exactly why it is pinned."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    result = runner.invoke(app, ["install-skills"])
    assert result.exit_code == 0, result.output
    assert not _settings_path(repo_root).exists()
    assert "permissions" not in _manifest(repo_root).get("base", {})


def test_a_drifted_hook_is_still_corrected_without_refusing(agent_dir: Path) -> None:
    """FR-018. The refusal covers the entry that cannot say whose it is, and
    stops there. A managed hook announces itself with `wfctl hook `, so
    re-asserting one is wfctl correcting its own row — extending the refusal to
    hooks would change behaviour for every existing consumer."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["PreToolUse"][0]["matcher"] = "*"
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    after = json.loads(settings_path.read_text())
    assert after["hooks"]["PreToolUse"][0]["matcher"] == "Bash"


def test_uninstall_deletes_a_file_both_passes_emptied(agent_dir: Path) -> None:
    """`created` is one fact about the file, and the hook pass and the permission
    pass each hold only half of what is in it. Answered separately, whichever ran
    first saw entries the other had yet to remove and left an empty `{}` behind."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    assert "permissions" in json.loads(settings_path.read_text())

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert not settings_path.exists(), settings_path.read_text()


# --- doctor's second vocabulary --------------------------------------------

def test_doctor_warns_about_a_removed_rule_without_failing_the_run(
    agent_dir: Path,
) -> None:
    """The whole reason a second tier exists. A missing hook is breakage — the
    guard does not run at all. A missing deny rule narrows its reach and leaves a
    working guard, and `cd` is an ordinary command a repo may have decided it
    needs. Exiting 1 would turn their build red for as long as that decision
    stands, and `doctor` only reads."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert DENY_RULE in result.output
    assert "is gone" in result.output
    # The remedy is half the report: doctor is green here by design, so this is
    # the only place a reader learns that every install refuses meanwhile.
    assert "every install refuses until this is settled" in result.output
    assert "wfctl install-skills --agent claude --force" in result.output


def test_doctors_restore_line_keeps_the_source_the_layer_was_installed_from(
    tmp_path_factory: pytest.TempPathFactory, agent_dir: Path
) -> None:
    """The refusal's twin, one command later. A reader who meets the refusal
    runs `doctor` to see what is wrong, and a restore line without the recorded
    `--from` puts the running bundle over the one they named and succeeds."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    source = _named_source(tmp_path_factory.mktemp("named source"))
    result = runner.invoke(
        app, ["install-skills", "--agent", "claude", "--from", str(source), "--yes"]
    )
    assert result.exit_code == 0, result.output
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])

    assert f"--agent claude --from '{source}' --force" in result.output


def test_a_missing_hook_is_listed_as_pending_and_leaves_the_exit_code(
    agent_dir: Path,
) -> None:
    """A missing guard hook is a change the next attended install makes, so
    doctor lists it with its cost and the command. It no longer fails the run:
    only the user can apply it, at their own terminal, so a red doctor would
    stay red in every session the agent runs until they do (#859)."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["hooks"]["PreToolUse"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "+ hook  PreToolUse wfctl hook worktree-guard" in result.output
    assert "nothing stops a Bash call reaching into a sibling worktree" in result.output


def test_doctor_warns_about_a_removed_rule_of_theirs_without_claiming_it(
    agent_dir: Path,
) -> None:
    """A receipt of `added: false` is wfctl recording that the entry was the
    user's. Install still refuses when it's gone, the same as for a rule wfctl
    added, so doctor warns about it too. Silence sent the user into a refusal
    nothing had mentioned. The warning says the rule was theirs, since saying
    wfctl installed it is the claim `added: false` exists to deny."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert f"{DENY_RULE}, which wfctl recorded as already yours, is gone" in result.output
    assert f"{DENY_RULE}, which wfctl installed" not in result.output
    # A removed rule is the user's decision, not a pending change.
    assert f"+ deny rule  {DENY_RULE}" not in result.output


def test_a_committed_manifest_with_no_settings_file_installs(agent_dir: Path) -> None:
    """A fresh clone of a repo that commits its manifest: every receipt present,
    no `.claude/` yet, because that tree is what is gitignored. Reading the
    absent file as a removed rule refused the install and copied nothing — from
    `post_create`, with nobody watching, which is where this command runs."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    (repo_root / ".wf-skills-manifest.json").write_text(
        json.dumps(
            {
                "claude": {
                    "items": [],
                    "permissions": [
                        {
                            "path": ".claude/settings.json",
                            "rule": DENY_RULE,
                            "added": True,
                        }
                    ],
                }
            },
            indent=2,
        )
        + "\n"
    )
    assert not _settings_path(repo_root).exists()

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert (repo_root / ".agents" / "skills" / "test-skill" / "SKILL.md").exists()
    assert _settings_path(repo_root).exists()


def test_deleting_the_settings_file_outright_is_not_drift(agent_dir: Path) -> None:
    """The same gap from the other side, and the likelier route to it: someone
    who deletes `.claude/` to start clean. Nothing of wfctl's survives there to
    have drifted, so the install restores rather than refusing."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    import shutil

    shutil.rmtree(repo_root / ".claude")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert DENY_RULE in json.loads(
        _settings_path(repo_root).read_text()
    )["permissions"]["deny"]


def test_a_malformed_hooks_key_does_not_claim_the_file_was_left_alone(
    agent_dir: Path,
) -> None:
    """The two passes fail independently. A `hooks` key the consumer malformed
    stops the hook merge while the permission merge writes the same file — so a
    message saying the file was left untouched was untrue about exactly the runs
    that printed it, and the reflow it denied had already happened."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"hooks": "not a map", "model": "opusplan"}, indent=4) + "\n"
    )

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert "left untouched" not in result.output
    # Both halves say what they are about, and neither calls a rule a hook.
    assert "the managed hook was not added or updated" in result.output
    after = json.loads(settings_path.read_text())
    assert after["hooks"] == "not a map"
    assert after["model"] == "opusplan"
    assert after["permissions"]["deny"] == [DENY_RULE]


def test_a_malformed_permissions_key_is_not_reported_as_a_hook(
    agent_dir: Path,
) -> None:
    """The mirror case. Folding both problem lists into one loop produced a
    warning saying "the managed hook was not added" about something that is not
    a hook, which sends the reader to the wrong key in their own file."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": ["deny"]}, indent=2) + "\n"
    )

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert "the managed permission rule was not added" in result.output
    # The hooks still landed: only the permission half had anything to refuse.
    assert json.loads(settings_path.read_text())["hooks"]["PreToolUse"]


def test_the_refusal_says_whose_the_rule_was(agent_dir: Path) -> None:
    """"which wfctl installed" is the claim the `added` field was built to deny.
    A repo that wrote the rule themselves, told wfctl put it there, has been
    given the one piece of misinformation the receipt exists to prevent."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"deny": [DENY_RULE]}}, indent=2) + "\n"
    )
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 1
    assert "recorded as already yours" in result.output
    assert "which wfctl installed" not in result.output
    # And the reader is told what taking wfctl's version costs them.
    assert "records the rule as wfctl's" in result.output


def test_a_half_written_receipt_does_not_crash_doctor_or_uninstall(
    agent_dir: Path,
) -> None:
    """The manifest is gitignored and hand-editable, and `added` is already read
    defensively for that reason. `path` and `rule` were not, so a record missing
    either raised `KeyError` out of a command `/start-session` runs — and out of
    an uninstall, over wfctl's own bookkeeping rather than anything in the
    consumer's file."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["permissions"] = [{"rule": DENY_RULE, "added": True}]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    assert runner.invoke(app, ["doctor"]).exit_code in (0, 1)
    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output


def test_doctor_reports_a_guard_scoped_to_the_wrong_tool(agent_dir: Path) -> None:
    """A hook can be byte-correct and never fire. `managed_command` searches every
    group regardless of matcher, so an entry re-scoped to `Read` left doctor green
    over a guard that sees no Bash call — the same loss `_HOOK_GONE` names, by a
    route the command comparison cannot see. It is also the likelier route: the
    matcher is the one part of a managed entry a consumer can edit without
    touching a string that starts `wfctl hook `."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["PreToolUse"][0]["matcher"] = "Read"
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "~ hook  PreToolUse wfctl hook worktree-guard" in result.output
    assert "nothing stops a Bash call reaching into a sibling worktree" in result.output


def test_a_matcherless_event_is_never_reported_as_mis_scoped(agent_dir: Path) -> None:
    """Two of the three managed events have nothing to match on. Comparing their
    absent matcher against an expected one would report every clean install as
    drifted, on the events that have had no matcher since they were written."""
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "settings.json" not in result.output


def test_uninstall_says_nothing_about_a_rule_that_was_simply_deleted(
    agent_dir: Path,
) -> None:
    """FR-020 covers a rule left in place because its text no longer matches.
    A rule someone deleted leaves nothing in place and nothing to decline, and
    reporting it printed two contradicting lines — "nothing there matched" above
    "it has since been edited, so it was left in place". `doctor` already reports
    the absence."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert "left in place" not in result.output
    assert "nothing there matched" not in result.output


# --- Stop hook identity and pruning (#371, #476) -----------------------------
#
# #371 gave `Stop` a second wfctl feature (the reply-shape checker, beside the
# restart) and `a-managed-hook-is-owned-by-its-subcommand` keyed identity on the
# subcommand rather than the event so the two would not collapse into one on
# install. #476 retired the reply checker, which makes the subcommand identity
# the thing that prunes it: a settings file installed by an older wfctl still
# carries its literal command, and `_shipped_subcommands` no longer names
# `response-shape`, so this wfctl reads that row the same way it reads any other
# wfctl row it no longer ships.


def _stop_commands(repo_root: Path) -> list[str]:
    settings = json.loads(_settings_path(repo_root).read_text())
    return [h["command"] for g in settings["hooks"]["Stop"] for h in g["hooks"]]


def test_a_repo_with_the_old_reply_check_on_stop_gets_it_pruned_and_gains_the_restart(
    agent_dir: Path,
) -> None:
    """Every consumer installed before #476 is in this state: a `Stop` entry for
    the reply check this wfctl no longer ships. The subcommand identity prunes
    the stale row the same way it prunes any other renamed or retired wfctl row,
    and the restart still lands beside it rather than being read as a duplicate."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(json.dumps({"hooks": {"Stop": [
        {"hooks": [{"type": "command", "command": _OLD_RESPONSE_SHAPE_COMMAND}]}
    ]}}, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert _stop_commands(repo_root) == [RESTART_HOOK_COMMAND, AUTO_CONTINUE_HOOK_COMMAND]

    before = settings_path.read_text()
    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert settings_path.read_text() == before


def test_install_prunes_a_wfctl_row_on_stop_this_wfctl_no_longer_ships(
    agent_dir: Path,
) -> None:
    """What keeps a rename working now that the merge matches by subcommand. The
    personal restart script this feature replaced was never a `wfctl hook` row, so
    a `wfctl hook recycle` here stands for any predecessor wfctl itself renamed."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["Stop"].append(
        {"hooks": [{"type": "command", "command": "wfctl hook recycle"}]}
    )
    settings["hooks"]["Stop"].append(
        {"hooks": [{"type": "command", "command": "./mine.sh"}]}
    )
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output
    assert _stop_commands(repo_root) == [
        RESTART_HOOK_COMMAND, AUTO_CONTINUE_HOOK_COMMAND, "./mine.sh",
    ]


def test_doctor_reports_the_restart_missing(agent_dir: Path) -> None:
    """The one wfctl feature left on `Stop`. A missing row costs exactly one
    thing, and doctor names it."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["hooks"]["Stop"] = [
        g for g in settings["hooks"]["Stop"]
        if g["hooks"][0]["command"] != RESTART_HOOK_COMMAND
    ]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0, result.output
    assert "no handoff written first" in result.output


def test_uninstall_removes_the_stop_row_and_keeps_the_consumers(
    agent_dir: Path,
) -> None:
    """Uninstall stays event-wide: whatever wfctl put on `Stop` leaves, and a
    consumer's own row on the same event is untouched."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(json.dumps({"hooks": {"Stop": [
        {"hooks": [{"type": "command", "command": "./mine.sh"}]}
    ]}}, indent=2) + "\n")
    runner.invoke(app, ["install-skills", "--agent", "claude"])

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])
    assert result.exit_code == 0, result.output
    assert _stop_commands(repo_root) == ["./mine.sh"]


# --- #407: Claude Code asks before the agent turns auto-approve on ---------

def test_install_adds_the_ask_rules_and_records_their_kind(agent_dir: Path) -> None:
    """FR-015. Without the rules, the agent can turn auto-approve on with nobody asked.

    The kind is recorded so uninstall and `doctor` look in the list the rule
    went into. A rule looked for in `deny` would always read as gone.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])
    assert result.exit_code == 0, result.output

    after = json.loads(_settings_path(repo_root).read_text())
    assert after["permissions"]["ask"] == list(_ALL_ASK)
    assert after["permissions"]["deny"] == [DENY_RULE]
    kinds = {r["rule"]: r["kind"] for r in _permissions(repo_root)}
    assert kinds == {DENY_RULE: "deny", **{rule: "ask" for rule in _ALL_ASK}}


def test_a_deleted_ask_rule_refuses_the_next_install_without_mentioning_cd(
    agent_dir: Path,
) -> None:
    """The refusal is the deny rule's, and its words have to fit the ask rule.

    Telling someone who deleted an ask rule that `cd` is now invisible to the
    guard sends them to the wrong rule.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["permissions"]["ask"] = ["Bash(wfctl auto-approve on:--yes)", ASK_RULES[1]]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 1, result.output
    assert ASK_RULES[0] in result.output
    assert "it now asks for: Bash(wfctl auto-approve on:--yes)" in result.output
    assert "cd" not in result.output.replace("--force", "")


def test_doctor_warns_about_a_deleted_ask_rule_in_its_own_words(agent_dir: Path) -> None:
    """Each managed rule carries its own explanation of what losing it costs."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["permissions"]["ask"] = [ASK_RULES[1]]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    output = runner.invoke(app, ["doctor"]).output

    assert f"claude: {ASK_RULES[0]}, which wfctl installed, is gone from .claude/settings.json" in output
    assert "the agent can turn auto-approve on without Claude Code asking you" in output
    assert "cd ../sibling" not in output


def test_uninstall_removes_both_ask_rules(agent_dir: Path) -> None:
    """Uninstall returns the file to what the repo had, ask list included."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    settings_path = _settings_path(repo_root)
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(
        json.dumps({"permissions": {"allow": ["Bash(npm test)"]}}, indent=2) + "\n"
    )
    runner.invoke(app, ["install-skills", "--agent", "claude"])

    result = runner.invoke(app, ["uninstall-skills", "--agent", "claude", "--yes"])

    assert result.exit_code == 0, result.output
    assert json.loads(settings_path.read_text()) == {"permissions": {"allow": ["Bash(npm test)"]}}


def test_an_upgrade_announces_only_the_rules_it_added(agent_dir: Path) -> None:
    """An install from before #407 already has `Bash(cd:*)`.

    Listing it again on the upgrade that adds the ask rules would read as a
    new denial nobody asked about.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    del settings["permissions"]["ask"]
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["permissions"] = [
        {"path": ".claude/settings.json", "rule": DENY_RULE, "added": True}
    ]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 0, result.output
    assert all(f"+ ask rule  {rule}" in result.output for rule in _ALL_ASK)
    assert "deny rule" not in result.output
    assert f"updated ({len(_ALL_ASK)} changes)" in result.output


def test_a_receipt_with_no_kind_reads_as_deny(agent_dir: Path) -> None:
    """Manifests written before #407 carry no `kind`.

    Read as anything else, every existing install would report its `cd` rule
    gone and refuse the next install.
    """
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    for record in manifest["claude"]["permissions"]:
        if record["kind"] == "deny":
            record.pop("kind")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    assert runner.invoke(app, ["install-skills", "--agent", "claude"]).exit_code == 0
    assert "is gone from" not in runner.invoke(app, ["doctor"]).output


# --- #859: a rule Claude Code reads differently from how it's written -------

# The `--project` ask rule 0.31.0 shipped. Hand-typed rather than imported,
# because this wfctl no longer ships it, and a settings file installed by 0.31.0
# still carries this string verbatim.
_OLD_PROJECT_ASK_RULE = "Bash(uv run --project * wfctl auto-approve on:*)"
_NEW_PROJECT_ASK_RULE = "Bash(uv run --project * wfctl auto-approve on*)"


def _install_031_project_rule(repo_root: Path, *, added: bool) -> None:
    """Leave the repo as 0.31.0 left it: the old rule in the file, with a
    receipt, and no corrected rule. With the corrected rule left in, an
    upgrade that removed the old rule and never added its replacement passed."""
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    ask = settings["permissions"]["ask"]
    ask[ask.index(_NEW_PROJECT_ASK_RULE)] = _OLD_PROJECT_ASK_RULE
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["permissions"] = [
        r for r in manifest["claude"]["permissions"] if r.get("rule") != _NEW_PROJECT_ASK_RULE
    ]
    manifest["claude"]["permissions"].append({
        "path": ".claude/settings.json", "rule": _OLD_PROJECT_ASK_RULE,
        "kind": "ask", "added": added,
    })
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")


@pytest.mark.parametrize("rule", [m.rule for m in _managed_permissions("claude")])
def test_no_managed_rule_pairs_a_middle_star_with_a_trailing_colon_star(rule: str) -> None:
    """Claude Code reads a `*` in the middle of a rule literally when the rule
    also ends in `:*`, and warns about it every time a session starts. 0.31.0
    shipped `Bash(uv run --project * wfctl auto-approve on:*)`, so the prompt
    never fired for that form with an argument after `on`, and every project
    wfctl installed into showed the warning."""
    if rule.endswith(":*)"):
        assert "*" not in rule[: -len(":*)")], rule


def test_install_removes_a_rule_wfctl_added_and_no_longer_ships(agent_dir: Path) -> None:
    """Without this, an upgrade adds the corrected rule and leaves the old one
    in place, so the warning stays. The install also dropped the old rule's
    receipt, so no later uninstall or `doctor` run could find it again."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    _install_031_project_rule(repo_root, added=True)

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 0, result.output
    after = json.loads(_settings_path(repo_root).read_text())
    assert sorted(after["permissions"]["ask"]) == sorted(_ALL_ASK)
    receipts = {r["rule"]: r for r in _permissions(repo_root)}
    assert _OLD_PROJECT_ASK_RULE not in receipts
    assert receipts[_NEW_PROJECT_ASK_RULE]["added"] is True
    assert f"- ask rule  {_OLD_PROJECT_ASK_RULE}" in result.output
    assert "wfctl no longer ships this" in result.output


def test_install_leaves_an_unshipped_rule_the_repo_already_had(agent_dir: Path) -> None:
    """A receipt saying the rule was there before wfctl means the repo wrote
    it. Uninstall leaves such a rule alone, and retiring it has to as well."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    _install_031_project_rule(repo_root, added=False)

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 0, result.output
    after = json.loads(_settings_path(repo_root).read_text())
    assert _OLD_PROJECT_ASK_RULE in after["permissions"]["ask"]
    assert f"- ask rule  {_OLD_PROJECT_ASK_RULE}" not in result.output


@pytest.mark.parametrize("spelling", ["absolute", "dotdot", "dot-slash"])
def test_retiring_never_writes_a_file_a_receipt_names_outside_the_settings_path(
    agent_dir: Path, tmp_path: Path, spelling: str
) -> None:
    """The manifest can be committed or hand-edited, and `install-skills` runs
    unattended from `post_create` and `/start-session`. A receipt naming
    another file, such as the user's own `~/.claude/settings.json`, would
    otherwise have that install delete a rule the user wrote there."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    outside = tmp_path / "home" / ".claude" / "settings.json"
    outside.parent.mkdir(parents=True)
    original = json.dumps({"permissions": {"deny": ["Bash(rm -rf:*)"]}}, indent=2) + "\n"
    outside.write_text(original)
    rel = {
        "absolute": str(outside),
        "dotdot": os.path.relpath(outside, repo_root),
        "dot-slash": "./.claude/settings.json",
    }[spelling]
    rule = ASK_RULES[0] if spelling == "dot-slash" else "Bash(rm -rf:*)"
    manifest_path = repo_root / ".wf-skills-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["claude"]["permissions"].append(
        {"path": rel, "rule": rule, "kind": "ask" if spelling == "dot-slash" else "deny",
         "added": True}
    )
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 0, result.output
    assert outside.read_text() == original
    after = json.loads(_settings_path(repo_root).read_text())
    assert after["permissions"]["ask"] == list(_ALL_ASK)
    assert rel not in {r["path"] for r in _permissions(repo_root)}


def test_retiring_skips_a_symlinked_settings_file(agent_dir: Path, tmp_path: Path) -> None:
    """A settings file linked in from elsewhere belongs to whatever it points
    at, the same as a linked install path does for uninstall."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    _install_031_project_rule(repo_root, added=True)
    target = tmp_path / "elsewhere.json"
    settings_path = _settings_path(repo_root)
    target.write_text(settings_path.read_text())
    settings_path.unlink()
    settings_path.symlink_to(target)

    result = runner.invoke(app, ["install-skills", "--agent", "claude"])

    assert result.exit_code == 0, result.output
    ask = json.loads(target.read_text())["permissions"]["ask"]
    assert _OLD_PROJECT_ASK_RULE in ask
    assert _NEW_PROJECT_ASK_RULE in ask


@pytest.mark.parametrize("other", ["codex", "bob", "none"])
def test_installing_another_agent_leaves_claudes_rules_alone(
    agent_dir: Path, other: str
) -> None:
    """Only the `claude` layer ships permission rules, so to any other agent
    every Claude rule looks unshipped. Read that way, `install-skills --agent
    codex` would strip the Claude prompt from a repo that uses both."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    before = json.loads(_settings_path(repo_root).read_text())["permissions"]

    result = runner.invoke(app, ["install-skills", "--agent", other])

    assert result.exit_code == 0, result.output
    assert json.loads(_settings_path(repo_root).read_text())["permissions"] == before
    assert "permissions" not in _manifest(repo_root).get(other, {})
    assert len(_permissions(repo_root)) == 1 + len(_ALL_ASK)


def test_doctor_reports_a_rule_wfctl_added_and_no_longer_ships(agent_dir: Path) -> None:
    """The rule is wfctl's and out of date, which is the drift `doctor`
    exists to report, and `install-skills` is what removes it. A warning
    rather than a finding since #859, because install removes it only after
    the user's yes at their own terminal."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    _install_031_project_rule(repo_root, added=True)

    result = runner.invoke(app, ["doctor"])

    assert result.exit_code == 0, result.output
    assert f"- ask rule  {_OLD_PROJECT_ASK_RULE}" in result.output
    assert "wfctl no longer ships this" in result.output
    assert "Run in your terminal: wfctl install-skills --agent claude" in result.output
    assert "is gone from" not in result.output


def test_doctor_says_nothing_about_an_unshipped_rule_already_gone(agent_dir: Path) -> None:
    """A rule wfctl stopped shipping and the repo already removed needs no
    repair. Reporting it as gone, with a `--force` that restores nothing,
    sends the reader to fix something that is already right."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    _install_031_project_rule(repo_root, added=True)
    settings_path = _settings_path(repo_root)
    settings = json.loads(settings_path.read_text())
    settings["permissions"]["ask"].remove(_OLD_PROJECT_ASK_RULE)
    settings_path.write_text(json.dumps(settings, indent=2) + "\n")

    output = runner.invoke(app, ["doctor"]).output

    assert _OLD_PROJECT_ASK_RULE not in output


# --- #1009: the auto-continue Stop entry ------------------------------------------

# The installed command as `contracts/hook-auto-continue.md` gives it. Written
# out rather than imported, because the text is the interface a consumer's
# settings file holds.
_AUTO_CONTINUE = "wfctl hook auto-continue 2>/dev/null || true"


def _stop_entries(path: Path) -> list[str]:
    settings = json.loads(path.read_text())
    return [
        h["command"] for group in settings["hooks"].get("Stop", []) for h in group["hooks"]
    ]


def test_claude_gets_auto_continue_as_its_own_stop_entry_once(agent_dir: Path) -> None:
    """C17 [O16]. A tree an older wfctl installed has only the restart hook
    under `Stop`. The new hook is its own entry beside it, owned by its
    subcommand, and a second install leaves one of each."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    path = _settings_path(repo_root)
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"hooks": {"Stop": [
        {"hooks": [{"type": "command", "command": RESTART_HOOK_COMMAND}]},
    ]}}))

    for _ in range(2):
        result = runner.invoke(app, ["install-skills", "--agent", "claude"])
        assert result.exit_code == 0, result.output

    assert sorted(_stop_entries(path)) == sorted([RESTART_HOOK_COMMAND, _AUTO_CONTINUE])


def test_only_the_claude_layer_gets_the_auto_continue_hook(agent_dir: Path) -> None:
    """C18 [O16]. The block it prints is Claude Code's format. Bob Shell reading
    it differently could loop, so the bob layer gets no entry, and the base and
    codex layers get no hooks at all (research R6)."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    for agent in ("codex", "bob"):
        result = runner.invoke(app, ["install-skills", "--agent", agent])
        assert result.exit_code == 0, result.output

    assert _AUTO_CONTINUE not in _stop_entries(repo_root / ".bob" / "settings.json")
    assert RESTART_HOOK_COMMAND in _stop_entries(repo_root / ".bob" / "settings.json")
    assert not _settings_path(repo_root).exists()


def test_doctor_reports_a_claude_tree_missing_the_auto_continue_entry(
    agent_dir: Path,
) -> None:
    """C18 [O16]. Without the entry an unattended run stops between steps again,
    and nothing else would say why."""
    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    runner.invoke(app, ["install-skills", "--agent", "claude"])
    path = _settings_path(repo_root)
    settings = json.loads(path.read_text())
    settings["hooks"]["Stop"] = [
        g for g in settings["hooks"]["Stop"]
        if all(h["command"] != _AUTO_CONTINUE for h in g["hooks"])
    ]
    path.write_text(json.dumps(settings, indent=2) + "\n")

    result = runner.invoke(app, ["doctor"])

    assert "auto-continue" in result.output
    assert "stops between steps" in result.output


def test_the_installed_stop_command_runs_and_exits_0(agent_dir: Path) -> None:
    """C24 [O16, O9]. Run the entry the way Claude Code does, through a shell
    with a Stop input on stdin. A command the installed wfctl can't dispatch
    would print a usage banner, and the `|| true` is what keeps that from
    blocking every stop."""
    import subprocess

    repo_root = Path(os.environ["WFCTL_REPO_ROOT"])
    stdin = json.dumps({
        "session_id": "s", "cwd": str(repo_root), "transcript_path": "/dev/null",
        "background_tasks": [],
    })

    done = subprocess.run(
        ["sh", "-c", _AUTO_CONTINUE], input=stdin, capture_output=True, text=True,
        cwd=repo_root, timeout=30,
    )

    assert done.returncode == 0
    assert done.stdout == ""
    direct = subprocess.run(
        ["wfctl", "hook", "auto-continue"], input=stdin, capture_output=True, text=True,
        cwd=repo_root, timeout=30,
    )
    assert direct.returncode == 0, direct.stderr

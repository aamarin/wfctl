---
status: proposed
governs: design-method
---

# The testing-strategy skill always runs bare `wfctl`

## Context

An unattended `/testing-strategy` run stops on the first permission prompt,
since nobody is there to answer it. The skill's `allowed-tools` line
pre-approves four read-only commands, each written as a bare `wfctl` command.
If the agent types one of them through `uv run` instead, because the
repository's own docs run wfctl that way, the command prompts and the run
stops. The #876 quickstart reached this case against pfms.

The question is whether the skill should grant the `uv run wfctl` form as
well, or tell the agent to type the bare form it already grants.

## Verified

- `wfctl/agents/skills/testing-strategy/SKILL.md` line 4 grants
  `Bash(wfctl arch context*) Bash(wfctl arch-root) Bash(wfctl arch check*) Bash(wfctl status --json)`
  and no other wfctl form. `wfctl/agents/commands/testing-strategy.md` carries
  the same line.
- `wfctl/agents/skills/start-session/SKILL.md` line 4 grants `doctor` and
  `install-skills` in three forms each: bare, `uv run wfctl`, and
  `uv run --project * wfctl`. No other shipped skill grants a `uv run` form.
- `tests/test_testing_strategy_skill.py` asserts that the skill and the wrapper
  carry the same grant set (`_GRANTS`), and that no grant pattern matches
  `wfctl arch accept testing-policy`.
- `uv run wfctl` syncs the project's environment before it runs anything. In a
  uv project, that builds and runs whatever `pyproject.toml` and `uv.lock`
  name, and the skill grants `Write` and `Edit` with no path limit.
- pfms installs wfctl as a global tool, and the first pfms run used bare
  `wfctl` with no failure.

## Assumed

- Every repository that runs `/testing-strategy` has a bare `wfctl` on its
  `PATH`, since installing the skill takes a wfctl install. This would be
  false for a repository that installs wfctl only as a project dependency and
  never puts it on `PATH`. That repository gets a failed command rather than a
  prompt, and the fix is to install wfctl as a tool.

## Direct baseline

The skill keeps its bare grants and says nothing about how to type the
commands. The agent copies the form the repository's docs use, so in a
repository whose docs say `uv run wfctl`, every unattended run stops on its
first prompt, and the skill gives no hint why.

## Decision

The skill keeps its four bare grants and tells the agent to type each `wfctl`
command with nothing in front of it, even if the repository's own docs run
wfctl through a wrapper.

## Diagram

```
          baseline                          decision

stable    ┌──────────────────┐              ┌──────────────────┐
          │ wfctl read verbs │              │ wfctl read verbs │
          └──────────────────┘              └──────────────────┘
                 ▲                                 ▲
                 │ runs (bare, or prompts)         │ runs (bare only)
════ agent host permission check ═══════════════════════════════════
                 │                                 │
volatile  ┌──────┴──────────┐                ┌─────┴───────────┐
          │ skill grants    │                │ skill grants    │
          │ (bare only)     │                │ (bare only)     │
          └─────────────────┘                │ + rule: type    │
                                             │   bare wfctl    │
                                             └─────────────────┘
```

Both graphs have the same components and cross the host's permission check
once. The decision adds one instruction to the skill and no grant, so no new
boundary appears.

## Considered

- **Grant each command after `uv run` as well.** We didn't choose this because
  `uv run` syncs the project first, which builds and runs whatever the
  project's `pyproject.toml` and `uv.lock` name. The skill holds `Write` and
  `Edit` with no path limit, so with prompts turned off a run could edit those
  files and then run the result with no prompt. That holds in any uv project,
  not only in wfctl's own repository. `uv run --frozen` and `--no-sync` don't
  close it, since uv still runs edited source that is already installed in
  editable mode.
- **Grant `uv run --project * wfctl`, matching `start-session`.** We didn't
  choose this for the same reason, and because `--project *` also lets the
  agent run wfctl from any folder it names.
- **A `wfctl_command` key in `wfctl.json` that `install-skills` writes into
  each grant line.** We didn't choose this because it adds a config key and a
  rewrite step to the installer, and it changes every skill's grant line, not
  only this one.

## Consequences

A repository whose docs run wfctl through `uv run` gets an unattended run
that finishes, as long as wfctl is also on its `PATH`. The grant line and
`_GRANTS` stay as they were.

The skill's grants aren't on the list of this repository's security controls
in `architecture-decisions/references/threat-model.md`, and this decision
grants nothing new, so no threat model section is written.

## Verification

- `test_the_skill_and_wrapper_grant_the_same_commands_and_never_accept` passes
  with the four bare grants, and no pattern matches
  `wfctl arch accept testing-policy`.
- `test_no_shipped_file_names_the_wfctl_repository` forbids `uv run` anywhere
  in the skill folder again.
- `test_the_skill_tells_the_agent_to_type_wfctl_with_no_wrapper` finds the
  instruction in `SKILL.md`.
- An unattended `/testing-strategy` run in a checkout whose docs say
  `uv run wfctl` types bare `wfctl` and reaches its closing lines with no
  permission prompt.

## Log

- 2026-12-01  proposed  — #893, the fourth case the #876 quickstart reached against pfms
- 2026-12-01  revised   — the first draft granted `uv run wfctl`, and the security review found that it let a run with prompts off execute code it had edited. The maintainer chose to drop the grant.

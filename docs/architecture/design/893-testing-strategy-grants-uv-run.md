---
status: proposed
governs: design-method
---

# The testing-strategy skill pre-approves `uv run wfctl` too

## Context

An unattended `/testing-strategy` run stops on the first permission prompt,
since nobody is there to answer it. The skill's `allowed-tools` line
pre-approves four read-only commands, each written as a bare `wfctl` command.
If a repository runs wfctl through `uv run` instead, such as a Python project
that pins wfctl as a dev dependency, each of those commands prompts, and the
run stops on the first one. The #876 quickstart reached this case against pfms.

The question is where the knowledge of how a repository runs wfctl should
live: in the skill's grant line, or in something each repository sets.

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
- The four granted commands read state and write nothing: `wfctl arch context`,
  `wfctl arch-root`, `wfctl arch check` and `wfctl arch check-accept`, and
  `wfctl status --json`.

## Assumed

- Claude Code matches an `allowed-tools` pattern against the command as typed,
  so `Bash(uv run wfctl arch-root)` pre-approves `uv run wfctl arch-root` and
  nothing longer. This would be false if the host normalized a `uv run` prefix
  away, in which case the new entries are redundant but harmless.
- `uv run` is the only other way a wfctl user commonly runs it. A repository
  that runs it through another wrapper, such as `pipx run`, still gets a
  prompt. This would be false if the quickstart or an issue turns up a second
  common form.

## Direct baseline

The skill keeps its bare grants, and a repository that runs wfctl another way
adds its own allow rules to `.claude/settings.json`. The skill changes nothing.
The cost is that every such repository finds out on its first unattended run,
when the run stops, and the skill gives no hint why.

## Decision

The skill and its wrapper grant each of the four commands in two forms: the
bare `wfctl` form they have today, and the same command after `uv run`. For
example, `Bash(wfctl arch-root)` gains `Bash(uv run wfctl arch-root)`. This is
the form `start-session` already grants, minus `uv run --project *`.

## Diagram

```
          baseline                               decision

stable    ┌──────────────────┐                   ┌──────────────────┐
          │ wfctl read verbs │                   │ wfctl read verbs │
          └──────────────────┘                   └──────────────────┘
                 ▲                                 ▲            ▲
                 │ runs (bare)                     │ runs       │ runs (uv run)
════ agent host permission check ════════════════════════════════════════════
                 │                                 │            │
volatile  ┌──────┴──────────┐  ┌──────────────┐  ┌─┴────────────┴──┐
          │ skill grants    │  │ repo settings│  │ skill grants    │
          │ (bare only)     │  │ allow rules  │  │ bare + uv run   │
          └─────────────────┘  │ per repo     │  │ (new)           │
                               └──────────────┘  └─────────────────┘
```

The decision drops one component, the per-repository allow rules, and adds
one arrow from the skill's grants. A repository that adds a third way to run
wfctl touches the skill's grant line in the decision, and its own settings in
the baseline. Both graphs cross the host's permission check the same number of
times, so no new boundary appears.

## Considered

- **Leave the grants alone, and let each repository add allow rules
  (baseline).** We didn't choose this because the failure only shows up as a
  stopped unattended run, and the skill can't tell the maintainer which rule
  to add.
- **Grant `uv run --project * wfctl` as well, matching `start-session`.** We
  didn't choose this because `--project *` lets the agent run wfctl from any
  folder it names, including one a document in the repository pointed it at.
  The skill reads untrusted repository files and holds `Write`, so that form
  would pre-approve running code the agent just wrote. `start-session` reads
  no repository content beyond the issue, which is why the same form is
  acceptable there and not here.
- **A `wfctl_command` key in `wfctl.json` that `install-skills` writes into
  each grant line.** We didn't choose this because it adds a config key and a
  rewrite step to the installer for a problem two forms cover, and it changes
  every skill's grant line, not only this one.

## Consequences

A repository that runs wfctl through `uv run` gets an unattended run that
finishes, with no setup. The grant line is longer, and the test's `_GRANTS`
set doubles. A repository that runs wfctl another way still gets a prompt, and
the remedy is its own allow rule, as in the baseline.

The skill's grants aren't on the list of this repository's security controls
in `architecture-decisions/references/threat-model.md`. The new
entries reach the same four read-only commands, and `uv run` in the current
folder runs the wfctl that the repository itself pins, so no threat model
section is written.

This assumes the repository's own copy of wfctl is trusted. In a uv project,
`uv run wfctl` syncs the environment and runs the wfctl the project installs,
and the skill grants `Write` and `Edit` with no path limit. In an attended
run, the agent can already run code it edited, after a prompt, so there the
grant only skips the prompt for four read-only commands. With prompts turned
off, the grant lets a run execute a copy of wfctl it edited, which it couldn't
do otherwise. We accept that, because only wfctl's own repository and
repositories that vendor wfctl's source have a copy the agent can edit. We
didn't choose `uv run --frozen` or `--no-sync`, because neither stops uv from
running edited source that is already installed in editable mode. We didn't
choose granting no `uv run` form either, because that leaves every uv project
with an unattended run that stops on its first prompt.

## Verification

- `test_the_skill_and_wrapper_grant_the_same_commands_and_never_accept` passes
  with the doubled `_GRANTS` set, and still finds no pattern matching
  `wfctl arch accept testing-policy` or `uv run wfctl arch accept testing-policy`.
- An unattended run started with `/testing-strategy` in a checkout that runs
  wfctl through `uv run` reaches its closing lines with no permission prompt.

## Log

- 2026-12-01  proposed  — #893, the fourth case the #876 quickstart reached against pfms

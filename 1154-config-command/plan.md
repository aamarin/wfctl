# Implementation Plan: Local review overrides

**Branch**: `1154-config-command` | **Date**: 2026-12-12 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` and `design.md` in this folder

## Summary

`wfctl config review` shows and changes a review group's reviewers for one clone or one branch, without editing `wfctl.json`. The override is a file under the clone's shared `.git` directory. One function in the evidence context applies it to the groups wfctl already resolves, so every command that lists reviewers reports the same panel. The worktree guard asks the user before each write.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, already a runtime dependency. No new dependency.
**Storage**: `<git common dir>/wfctl/config.json`
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the import check, and two walkthroughs
**Target Platform**: macOS and Linux, under Claude Code, Bob Shell, Codex, or a plain terminal
**Project Type**: single CLI
**Performance Goals**: a guarded command that isn't about `config review` imports nothing new
**Constraints**: CI and the guard keep requiring the same groups. Reviewer commands and the round cap stay on the trunk.
**Scale/Scope**: one user per clone, a handful of groups

## Constitution Check

The repository has no constitution file, so these gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: the three `wfctl verify` commands, one command-line test per refusal, the import check, and the walkthroughs in `quickstart.md`.
- [x] Complexity is justified: one new module and one new command group. `design/1154-override-applied-once.md` records why one function applies the override.
- [x] Ownership is stated: the user chooses the override, wfctl computes the panel, the coordinating agent starts each reviewer, and only #1143 reads which model ran.

Rechecked after Phase 1: no new violation.

## Project Structure

### Documentation (this feature)

```text
specs/1154-config-command/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
└── tasks.md          # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                    # `config review`, completion, and the calls to the override function
├── _review_config.py         # Reviewer gains a requested model
├── _review.py                # run record holds the requested model and the override lines
├── evidence/
│   ├── __init__.py           # lazy exports
│   └── _overrides.py         # new: read, validate, write, and apply the override file
├── _review_gate.py           # finds a `config review` write or an override file write in a command
├── guard/_hook.py            # asks for a plain write, refuses the rest
└── agents/skills/fanning-out-code-review/SKILL.md   # start a reviewer on the requested model
docs/reference.md             # the command, and how to restore the committed panel
changes/1154.addition.md
tests/
```

**Structure Decision**: the new module goes in the `evidence` package, so it needs no new line in the import check's baseline. `cli.py` only routes.

## How the guard sees a write

`guard/_hook.py` imports `_review_gate` only for commands holding certain terms, and it returns early for a command with no `/`. A plain write has neither, so the hook gets one more term: the command, with quotes removed, holds `config` and also `review` or `wfctl`, or holds `.git` and `wfctl`. The second pair catches a write to the folder that doesn't name the file, such as `cp -r seed/. .git/wfctl/`. The check runs before the `/` exit.

`_review_gate.py` says whether the text is a config write, a write to the override file, or neither. For a plain config write, `_hook.py` returns `ask` when `_host_wont_ask` finds a mode that asks. It refuses in every other case.

## The panel skill

The skill starts a reviewer on the model its roster line names. If the host can't set a model, such as a Bob Shell or Codex coordinator, the skill tells the user before the review runs.

## Order of work

1. The override file and the apply function, with no command yet.
2. `wfctl config review` to read, then to write and unset.
3. `review start`, `review groups`, and `relay` use the applied panel, and the run record holds the requested model.
4. The guard asks or refuses.
5. Completion, the skill, the reference, and the release note.

The guard is in the same change as the writes, since a write command without it would let an agent lower its own panel.

## Design records

1 listed in `design.md`: `docs/architecture/design/1154-override-applied-once.md`

## Risks

1. A clone override for a group that only one branch lists stops `review start` on the other branches. This follows spec edge case 8, and the message names the command that removes it.
2. The guard reads command text, so a write built to hide gets through. `local-review-overrides` accepts this (E6).
3. The new guard check only runs once the installed `wfctl` has it, so this branch's own reviews aren't protected by it.

## Complexity Tracking

None.

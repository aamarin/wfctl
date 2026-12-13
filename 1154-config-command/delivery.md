# Delivery Plan: Local review overrides (1154)

**Feature**: `1154-config-command` | **Date**: 2026-12-12
**Source**: `specs/1154-config-command/tasks.md` (28 tasks)
**Parent issue**: #1154

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| 1 | T001 - T028 | `wfctl/cli.py`, `wfctl/_review_config.py`, `wfctl/_review.py`, `wfctl/_review_gate.py`, `wfctl/guard/_hook.py`, `wfctl/evidence/__init__.py` (modified); `wfctl/evidence/_overrides.py` (created); `fanning-out-code-review/SKILL.md`, `docs/reference.md` (modified); `changes/1154.addition.md` and three test files (created) | L | `wfctl verify` passes and every review group has reviewed HEAD |

**Rationale**: Single PR. The write command can't ship without its guard or without `--unset`, so no split leaves a safe half. The size is large, so the maintainer may want to look at it before review.

**PR closes**: `Closes #1154`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1154 | T001 - T028 (O1 - O25, O27 - O34) | Add a discoverable, scoped configuration command | L | PR 1 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001 - T005 | The override file and apply function come first |
| 2 | Parallel | T006, T007, T008 | Separate test sections |
| 3 | Sequential | T009 - T014 | Command, review start, guard, skill |
| 4 | Parallel | T015 - T017 | Read tests |
| 5 | Sequential | T018 - T024 | Read side, then branch and unset |
| 6 | Sequential | T025 - T028 | Docs, release note, walkthroughs, full verify |

**Single-agent order**: T001 through T028.

---

## Agent Fanning Instructions

A single agent is recommended, since most tasks edit `wfctl/cli.py`.

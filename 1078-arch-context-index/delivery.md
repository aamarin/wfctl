# Delivery Plan: Session start prints an index of the records (1078)

**Feature**: `1078-arch-context-index` | **Date**: 2026-12-13
**Source**: `specs/1078-arch-context-index/tasks.md` (20 tasks)
**Parent issue**: #1155

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(TBD)_ | T001 - T020 | `wfctl/arch/_contexts.py` (modified), `wfctl/arch/_records.py` (modified), `wfctl/arch/__init__.py` (modified), `wfctl/cli.py` (modified), `wfctl/agents/skills/start-session/SKILL.md` (modified), `wfctl/agents/skills/start-session/references/rationale.md` (modified), `docs/reference.md` (modified), `changes/1078.change.md` (created), `tests/test_contexts.py`, `tests/test_arch_records.py`, `tests/test_remaining_commands.py`, `tests/test_start_session_commands.py` (modified) | S | `wfctl verify` green, review groups reviewed HEAD |

**Rationale**: Single PR. The option, the skill step that uses it, and the docs only make sense together, and the whole change is a few hundred lines.

**PR closes**: `Closes #1078`

#1078 is one slice of the parent epic #1155, so the PR doesn't close the parent.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1078 | T001 - T020 · obligations O1 - O7, O9 - O17 | `[1078] arch context prints about 6,000 tokens at every session start` | S | Closes #1078 |

**Grouping pattern**: Single issue
**Rationale**: An S feature that one PR delivers. Every `planned` obligation in `test-plan.md` goes to #1078, and O8 is `reused`.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Sequential | T002 → T003 → T004 → T005 | each test commits failing before its code |
| 2 | Sequential | T006 → T007 → T008 → T009 → T010 → T011 | all CLI tests commit before T011 |
| 3 | Parallel | T012 ‖ T013 → T014 → T015 | T012 reads T011's output; T013 - T015 touch only the skill |
| 4 | Sequential | T016 → T017 → T018 → T019 → T020 | T020 is the fan-in gate |

**Single-agent order** (recommended for this S feature):
T001 → T002 → ... → T020

---

## Agent Fanning Instructions

Single agent recommended for this S feature. T018 fans out fresh agents for the comparison only.

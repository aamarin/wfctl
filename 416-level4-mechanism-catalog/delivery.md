# Delivery Plan: One pattern-selection skill for every language (416)

**Feature**: `416-level4-mechanism-catalog` | **Date**: 2026-12-06
**Source**: `tasks.md` (30 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| one PR, number assigned when opened | T001 - T030 | `wfctl/agents/skills/pattern-selection/` (renamed, 3 references created), `wfctl/agents/commands/pattern-selection.md` (renamed), `wfctl/agents/skills/design-levels/SKILL.md`, `design-passes/SKILL.md`, `python-package-layout/SKILL.md`, `model-the-domain/references/source-map.md` (modified), `wfctl/cli.py` (modified), `tests/test_skill_cross_references.py`, `tests/test_install_skills.py` (modified), `.gitignore`, `docs/references/README.md` (modified), `changes/416.change.md` (created) | M | `wfctl verify` green, every review group run, the user accepts `pattern-selection-routes-by-language` |

**Rationale**: Single PR. The rename, the route in `design-levels`, the mirror entry, and the tests must land together, since any one of them alone leaves a route that names a skill that doesn't exist.

**PR closes**: `Closes #416`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #416 | T001 - T030; obligations O1 - O10, O12 - O14 | `[416] One pattern-selection skill for every language` | M | this branch's PR |

**Grouping pattern**: Single issue
**Rationale**: an M feature whose parts depend on each other, so one issue and one PR.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | baseline green |
| 1 | Sequential | T002 - T010 | failing tests committed |
| 2 | Sequential | T011 → T012, T013 | rename before rewrite |
| 3 | Parallel | T014 ‖ T015 ‖ T020 | three separate reference files |
| 4 | Sequential | T016, T017, T018, T019, T022, T023 | each a separate file |
| 5 | Sequential | T021, T024, T025, T026, T027, T028, T029 | reviews and walkthroughs after the edits |
| 6 | Sequential | T030 | full checks last |

**Single-agent order** (recommended): T001 → T030 in order.

---

## Agent Fanning Instructions

Single agent recommended. The references are short and must read consistently
with the core, which one author keeps easier than three.

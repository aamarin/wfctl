# Delivery Plan: Judge review findings together before fixing them (1346)

**Feature**: `1346-engineering-judgment` | **Date**: 2026-12-24
**Source**: `tasks.md` (34 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001 - T034 | `resolving-engineering-findings/SKILL.md`, `references/delivery-convergence.md`, `references/reassessment.md`, `references/sources.md`, `commands/pre-open.md`, `design-passes/SKILL.md`, `findings-resolved-by-shared-method.md`, `tests/test_resolving_findings_skill.py`, `tests/test_delivery_convergence.py` (all modified), `changes/1346.change.md` (created) | L by file count | `wfctl verify` passes, every review group has read HEAD, and the maintainer has accepted the amended record |

**Rationale**: Single PR. The change touches 10 files, which the sizing table flags for discussion. We keep it as one PR because five of the files get one or a few lines each, both new sections link to each other, and one set of failing tests covers all of it. The maintainer approved a plan that names these files as one change.

**PR closes**: nothing. The PR refers to #1346, which stays open until AC2 to AC5 are delivered.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1346 | T001 - T034 | Judge review findings together before fixing them | One session | The PR references #1346 and doesn't close it |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers all the text and its tests. #1346 carries every planned obligation: O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O12, O14, O15, O16, O17, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O31, O32, O33, O34, O35, O36, O37, O38, O39, O40, O41, O42, O43, O44, O45, O46, O47, O48, O49, O50.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | Baseline recorded, no edits |
| 1 | Sequential | T003 → T010 | The failing tests are committed |
| 2 | Parallel | T013 ‖ T014 ‖ T015 ‖ T019 | Each edits its own file |
| 3 | Sequential | T011 → T012 → T016 → T017 → T018 → T020 → T021 → T022 → T023 → T024 → T025 | T011, T012, and T018 share a file, and so do T017 and T021 |
| 4 | Sequential | T026 → T034 | T034 waits on the maintainer |

**Single-agent order**: T001 → T034 in number order.

---

## Agent Fanning Instructions

One agent does all of it. The parallel tasks are one-line edits, so starting agents for them would cost more than it saves.

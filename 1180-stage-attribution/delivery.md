# Delivery Plan: wfctl measure labels each call's activity from evidence (1180)

**Feature**: `1180-stage-attribution` | **Date**: 2026-12-14
**Source**: `/home/pfms/wfctl-specs/1180-stage-attribution/tasks.md` (55 tasks)
**Parent issue**: #1180

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at pre-open) | T001 - T055 | `wfctl/evidence/_measure/_activity.py` (created), `_summary.py`, `_sources.py`, `_records.py`, `_claude.py`, `_render.py` (modified), `tests/test_measure_activity.py` (created), `tests/test_measure_summary.py`, `tests/test_measure_claude.py`, `tests/test_measure_collect.py`, `tests/test_measure_records.py`, `tests/test_measure_cli.py` (modified), `changes/1180.change.md` (created) | M | full `wfctl verify` green, every review group reviewed HEAD, #1159's contracts answered or the conflicts named in the PR |

**Rationale**: Single PR. The rules, the summary that calls them, and the record fields they read change one output contract (`classify 3`), so a partial merge would publish a rules version whose figures some readers can't produce.

**PR closes**: `Closes #1180`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1180 | T001 - T055; obligations O2 - O34 | `[1180] wfctl measure labels each call's activity from evidence` | M | Closes #1180 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and O1 stays escalated to the maintainer (E1), so no sub-feature carries rule 8.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | foundation merge gate |
| 1 | Parallel | T004 - T018 ‖ T025 ‖ T041 - T046 | failing tests, separate files per group |
| 2 | Sequential | T019 → T020 → T021 → T022 → T023 → T024 | one module, rule by rule |
| 3 | Parallel | T026 → T027 ‖ T047 - T050 | `_sources.py` edits wait on #1159 |
| 4 | Sequential | T028 - T034 → T035 - T040 | summary, then position and render |
| 5 | Sequential | T051 → T052 → T053 → T054 → T055 | comparison, release note, full verify |

**Single-agent order** (recommended):
T001 → T003 → T004 - T018 → T019 - T024 → T025 - T027 → T028 - T034 → T035 - T040 → T041 - T050 → T051 - T055

---

## Agent Fanning Instructions

Single agent recommended. Every rule and the summary share `_activity.py` and `_summary.py`, so parallel agents would edit the same files.

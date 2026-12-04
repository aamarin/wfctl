# Delivery Plan: Threat markers (947)

**Feature**: `947-threat-markers` | **Date**: 2026-12-03
**Source**: `947-threat-markers/tasks.md` (32 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at pre-open) | T001 - T032 | `wfctl/arch/_threat_codes.py` (created), `wfctl/arch/_records.py` (modified), `wfctl/arch/__init__.py` (modified), `wfctl/cli.py` (modified), `wfctl/agents/skills/architecture-decisions/references/threat-model.md` (modified), `wfctl/agents/skills/design-levels/references/drawing-style.md` (modified), `tests/test_arch_threat_codes.py` (created), `tests/test_arch_labels.py` (modified), `tests/test_arch_records.py` (modified), `tests/test_threat_model_skills.py` (modified), `tests/test_drawing_style_links.py` (modified), `changes/947.addition.md` (created) | L by file count, M by source | The six required checks pass, every review group has reviewed HEAD, and the PR body carries the two rendered PNGs |

**Rationale**: Single PR. The pages ship a rule that nothing enforces without the check, and the check has nothing to compare without the convention in the pages (`a-rule-is-expressed-as-a-check`). The file count reaches L, but five of the twelve files are tests and one is the release note, and only six carry source or shipped text.

**PR closes**: `Closes #947`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #947 | T001 - T032 | `[947] Mark threats on architecture drawings` | M | the single PR |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue covers it and no issue is created.

**Test plan obligations**: #947 carries every `planned` obligation, O1 to O29.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Parallel | T002 ‖ T003 ‖ T009 ‖ T010 ‖ T011 ‖ T012 ‖ T013 ‖ T014 ‖ T015 ‖ T016 | Tests first. Each `Fails before` case is run and seen to fail |
| 2 | Parallel | T004 ‖ T005 ‖ T018 | Pages and the new module touch different files |
| 3 | Sequential | T019 → T020 → T021 → T022 → T023 | All edit `wfctl/arch/_records.py` or depend on it, and T023 needs T022's export |
| 4 | Sequential | T006 → T007, T017 → T024, T008, T025 | Install the pages, render the PNGs, run C15, then the US1 and US2 gates |
| 5 | Parallel | T026 ‖ T027 | Quiet-behavior tests |
| 6 | Sequential | T028 → T029 → T030 → T031 → T032 | Fixes, doctor on this repo, the quickstart walkthrough, and the light verify |

**Single-agent order** (recommended):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 → T016 → T017 → T018 → T019 → T020 → T021 → T022 → T023 → T024 → T025 → T026 → T027 → T028 → T029 → T030 → T031 → T032

---

## Agent Fanning Instructions

Single agent recommended. Waves 1 and 3 both center on `wfctl/arch/_records.py` and `tests/test_arch_records.py`, so parallel agents would collide there, and the walkthrough tasks need the same installed tree. The wave table is kept for reference.

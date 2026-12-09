# Delivery Plan: PR descriptions lead with value and evidence (1109)

**Feature**: `1109-pr-value-evidence` | **Date**: 2026-12-09
**Source**: `specs/1109-pr-value-evidence/tasks.md` (30 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(to open)_ | T001-T030 | `.github/pull_request_template.md` (modified), `wfctl/agents/configs/github/.github/pull_request_template.md` (modified), `wfctl/agents/skills/opening-a-change/SKILL.md` (modified), `wfctl/agents/skills/test-planning/references/plan-contract.md` (modified), two test-planning examples (modified), `wfctl/_sections.py` (modified), `wfctl/cli.py` (modified), `wfctl/install/_pr_template.py` (created), `wfctl/install/__init__.py` (modified), `changes/1109.change.md` (created), and about 10 test files | L by file count, M by size | `wfctl verify` green, review groups done, pre-open clean |

**Rationale**: Single PR. The file count reaches L, but most edits are small,
and the stories depend on each other: the new templates collapse supporting
detail into `<details>`, which is safe only once `check-body` stops counting
hidden text, and the skill, the templates, and their tests name the same
sections. A split would merge a template whose collapsed blocks could hide a
required disclosure, or a check with no template using it.

**PR closes**: `Closes #1109`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1109 | T001-T030 | `[1109] PR descriptions focus on delivered value and evidence` | M | Closes #1109 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and #1109 already exists, so
no issue is created.

**Obligations**: #1109 carries every `planned` obligation in `test-plan.md`:
O1 to O14 and O17 to O29. O15 and O16 are `reused`.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T003 → T002 | failing helper tests before the helper |
| 1 | Parallel | T004 ‖ T005 ‖ T006 ‖ T007 ‖ T008 ‖ T015 ‖ T018 ‖ T019 ‖ T021 ‖ T022 ‖ T023 ‖ T024 | each test committed failing first |
| 2 | Parallel | T009 → T010 ‖ T011 ‖ T012 ‖ T016 → T017 ‖ T025 → T026 | T009 and T010 share the template tests |
| 3 | Sequential | T027 → T013 | `CURRENT` after the shipped template is final |
| 4 | Sequential | T014 → T020 → T028 → T029 → T030 | walkthroughs need `install-skills` |

**Single-agent order** (recommended):
T001 → T003 → T002 → T015 → T016 → T017 → T004 → T005 → T006 → T007 → T008 → T018 → T019 → T009 → T010 → T011 → T012 → T013 → T021 → T022 → T023 → T024 → T025 → T026 → T027 → T014 → T020 → T028 → T029 → T030

---

## Agent Fanning Instructions

Single agent recommended. The test-first commits have to land in order, and
the templates, skill, and tests share section names, so parallel agents would
conflict more than they save.

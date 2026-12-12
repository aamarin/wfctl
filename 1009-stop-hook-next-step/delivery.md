# Delivery Plan: A Stop hook keeps an autonomous run moving (1009)

**Feature**: `1009-stop-hook-next-step` | **Date**: 2026-12-08
**Source**: `tasks.md` in this folder (44 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened from `1009-stop-hook-next-step`) | T001 - T044 | `wfctl/session/_auto_continue.py` (created), `wfctl/session/__init__.py`, `wfctl/_entry.py`, `wfctl/cli.py`, `wfctl/arch/` (one module and `__init__.py`), `wfctl/_evidence.py`, `wfctl/_pipeline.py`, `wfctl/contracts/status-payload.json`, `wfctl/agents/skills/speckit-orchestrate/SKILL.md`, possibly `wfctl/agents/skills/fanning-out-code-review/SKILL.md` (T038), `AGENTS.md`, `changes/1009.addition.md` (modified), and 7 test files | L | `wfctl verify` passes at HEAD, every review group has reviewed HEAD, and the branch's proposed records are accepted |

**Rationale**: Single PR. The size is L by file count, but the signals all point to one change. US1 alone would send the agent back at a sign-off it can't give, so it can't merge without US2. US3 and US4 add checks to the same hook module that US1 creates, and the payload field and version bump in Phase 2 exist only for the hook. A split would land a payload change or a half-working hook on `main` with nothing using it.

**PR closes**: `Closes #1009`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1009 | T001 - T044 | `[1009] Block an unattended run's stop unless a review, planning, or human blocker holds it` | L | the branch's PR |

**Grouping pattern**: Single issue
**Rationale**: One PR closes exactly one issue, and #1009 already exists, so no issue is created.

**Test plan obligations**: #1009 delivers every `planned` obligation: O1 - O17 and O20 - O24. O18 and O19 are withdrawn.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001, T002 | T001 needs the user to add and remove a logging hook |
| 1 | Parallel | T003 → T004 ‖ T005 → T006 → T007 | `arch` and the payload touch different files; T007 follows T006 since both edit `_pipeline.py` |
| 1 gate | Sequential | T008 | Phase 2 merge gate |
| 2 | Parallel | US1 (T009 - T015) ‖ US3 prompt side (T026, T028, T029) ‖ US5 skill (T036, T037) | different files: `session/_auto_continue.py` and `test_install_hook_merge.py`, `_pipeline.py` and `cli.py`'s prompt hook, the orchestrate skill |
| 2 gate | Sequential | T016 | US1 merge gate |
| 3 | Parallel | US2 status side (T017 - T019, T021 - T023) ‖ US4 tests (T032, T033) | `_evidence.py` and `_pipeline.py` against `test_hook_auto_continue.py` |
| 4 | Sequential | T020 → T024 → T027 → T030 → T034 | each adds a step to `_auto_continue.py` in contract order |
| 4 gate | Sequential | T025, T031, T035 | story merge gates |
| 5 | Sequential | T038 → T039 → T040 | T038 needs T001's answer, and T039 needs every story and the user's accept |
| 6 | Parallel | T041 ‖ T042 ‖ T043 | |
| 6 gate | Sequential | T044 | `wfctl verify --light` |

**Single-agent order**: T001 → T044 in ID order, except T020 and T024 wait until T013 and T030 lands before T034.

---

## Agent Fanning Instructions

A single agent is recommended. Most waves share `wfctl/cli.py`, `wfctl/_pipeline.py`, or `wfctl/session/_auto_continue.py`, and the TDD rule wants each failing test committed before its code, which is simpler to keep in one session's history.

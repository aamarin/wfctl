# Delivery Plan: An amended record needs a new accept (255)

**Feature**: `255-records-amended-vs-skill` | **Date**: 2026-12-06
**Source**: `/home/pfms/wfctl-specs/255-records-amended-vs-skill/tasks.md` (46 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened from this branch) | T001 - T046 | `wfctl/arch/_records.py` (modified), `wfctl/arch/__init__.py` (modified), `wfctl/_record_gate.py` (modified), `wfctl/evidence/_pre_open.py` (modified), `wfctl/agents/skills/architecture-decisions/SKILL.md` (modified), `wfctl/agents/skills/architecture-decisions/references/threat-model.md` (modified), `wfctl/agents/skills/opening-a-change/SKILL.md` (modified), `wfctl/agents/skills/testing-strategy/SKILL.md` (modified), `wfctl/agents/skills/software-design-decisions/SKILL.md` (modified), `AGENTS.md` (modified), `changes/255.change.md` (created), `tests/test_amendment_records.py` (created), `tests/test_amendment_skill.py` (created), `tests/test_record_gate.py`, `tests/test_pre_open.py`, `tests/test_arch_accept.py`, `tests/test_threat_model_skills.py` (modified), plus `docs/architecture/amended-record-needs-new-accept.md` and its drawing, already committed | M | every review group has reviewed the head, the user has accepted `amended-record-needs-new-accept`, `wfctl verify` passes, and CI is green |

**Rationale**: Single PR. The file count reads as L, but it is 4 source files
and 5 skill files, with the rest tests paired to them and one release note. The
three signals that could justify a split all point to bundling:

1. Reviewability: a reviewer judges the gate, the accept, and the skills
   against one record, and the record's threat model covers all of them.
2. Mergeable increment: the skills without the code would tell authors that
   the guard holds an amendment it doesn't hold, and the code without the
   skills would refuse PRs the skills still describe the old way.
3. Story independence: US1 and US2 share `_record_changes` and the refusal's
   block order (C27), and US4 tests what US1 and US2 change.

**PR closes**: `Closes #255`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #255 | T001 - T046 | `[255] An amended record needs a new accept` | M | the PR from this branch |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue is the one issue, and nothing new is created.

**Obligations carried by #255**: every `planned` obligation in `test-plan.md`,
O1 - O12, O14 - O19, and O21 - O36. O13 is `reused` and O20 is withdrawn.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | baseline tests pass before any change |
| 1 | Parallel | T002 + T003 ‖ T029 ‖ T030 | different files; commit each failing |
| 2 | Sequential | T004 → T005 → T006 → T007 → T008 | one file, `_records.py`; gate: Phase 2 verification |
| 3 | Parallel | T009 ‖ T010 ‖ T011 ‖ T012 ‖ T013 | separate test functions; commit failing together |
| 4 | Sequential | T014 → T015 → T016 → T017 | `_record_gate.py`; gate: Phase 3 verification |
| 5 | Parallel | T018 ‖ T019 ‖ T020 ‖ T021 ‖ T022 ‖ T023 ‖ T024 | separate test functions; commit failing together |
| 6 | Sequential | T025 → T026 → T027 → T028 | gate: Phase 4 verification and the import check |
| 7 | Parallel | T031 → T032 ‖ T033 ‖ T034, then T035 → T036 → T037 | skill text; gate: Phase 5 verification and the walkthrough |
| 8 | Parallel | T038 ‖ T039 ‖ T040 ‖ T041, then T042 | regression cases |
| 9 | Sequential | T043 ‖ T044, then T045 → T046 | the full checks |

**Single-agent order** (recommended): T001 → T046 in order.

---

## Agent Fanning Instructions

Single agent recommended. Every wave edits `_records.py`, `_record_gate.py`, or
the same two test files, so parallel agents would contend for the same files,
and the skill text in wave 7 is short enough to write in sequence.

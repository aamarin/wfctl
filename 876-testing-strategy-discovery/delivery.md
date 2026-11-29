# Delivery Plan: Testing strategy discovery (876)

**Feature**: `876-testing-strategy-discovery` | **Date**: 2026-11-28
**Source**: `specs/876-testing-strategy-discovery/tasks.md` (30 tasks)
**Parent issue**: #876

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at review) | T001 to T030 | `docs/architecture/records-hold-testing-policy.md` (renamed, modified), `docs/architecture/drawings/records-hold-testing-policy-data-flow.svg` (renamed), `docs/architecture/design/876-skill-has-no-adapter.md` (modified), `tests/test_testing_strategy_skill.py` (created), `wfctl/agents/skills/testing-strategy/SKILL.md` (created), `wfctl/agents/skills/testing-strategy/policy-record-template.md` (created), `wfctl/agents/skills/testing-strategy/references/question-bank.md` (created), `wfctl/agents/commands/testing-strategy.md` (created), `wfctl/agents/skills/architecture-decisions/SKILL.md` (modified), `docs/architecture/testing-policy.md` (created by the run), `docs/architecture/domain/testing-strategy.md` (created by the run), `changes/876.addition.md` (created) | L | `records-hold-testing-policy` and `testing-policy` accepted by the maintainer (T022), the definition of done green (T030), and every review group run |

**Rationale**: Single PR. The 12 files are one change that can't be split into
mergeable parts:

1. wfctl's `testing-policy` is produced by running the skill (FR-019), so it
   can't merge before the skill does.
2. The test's records half fails until `testing-policy` is committed, so the
   skill can't merge before the policy does without a red suite.
3. The guard blocks any PR while `records-hold-testing-policy` is proposed, and
   that record is the decision the skill implements.

The size reads L on file count, which the skill flags for discussion. Seven of
the 12 files are Markdown under `wfctl/agents/` or the arch root, and one is a
rename, so the reviewable change is one skill, its test, and two records. We
didn't split it for the three reasons above.

**PR closes**: `Closes #876`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #876 | T001 to T030 | `[876] testing-strategy discovery skill` | L | the one PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so it closes the branch's own
issue, which is already open. Decompose creates no issue. The two follow-up
issues in plan §Follow-up issues carry no task here and are filed by T028.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 → T004 | The rename is committed before the test's glob exists |
| 1 | Sequential | T005 | The test fails as T005 describes |
| 2 | Parallel | T006 ‖ T007 | Different files under `wfctl/agents/skills/testing-strategy/` |
| 3 | Sequential, with two parallel | T008 → T009 → T010 → T011 → T015 → T017, with T012 ‖ T013 beside them | `SKILL.md` sections are written in story order. T014, T016, and T018 are the story gates |
| 4 | Sequential | T019 → T020 → T021 | The run on wfctl needs the maintainer's answers, so auto-approve goes off in T019 |
| 5 | Wait | T022 | The maintainer accepts both records in their own terminal. T023 gates on it |
| 6 | Sequential, with one parallel | T024 → T025 → T026 → T027, with T028 ‖ T029 | T026 needs T024's scratch copy |
| 7 | Sequential | T030 | Definition of done |

**Single-agent order** (recommended):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 →
T012 → T013 → T014 → T015 → T016 → T017 → T018 → T019 → T020 → T021 → T022 →
T023 → T024 → T025 → T026 → T027 → T028 → T029 → T030

---

## Agent Fanning Instructions

Single agent recommended. Most of the work is one `SKILL.md` written in order,
and the runs in waves 4 to 6 need one session holding the maintainer's answers.
The two parallel pairs (T006 ‖ T007, T012 ‖ T013) are small enough that fanning
them out costs more than it saves.

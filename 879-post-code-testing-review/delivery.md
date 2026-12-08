# Delivery Plan: Post-code testing review in the review panel (879)

**Feature**: `879-post-code-testing-review` | **Date**: 2026-12-06
**Source**: `specs/879-post-code-testing-review/tasks.md` (39 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened after review) | T001-T039 | `wfctl/agents/skills/testing-review/SKILL.md` (modified), `testing-review/references/post-code-rubric.md` (created), `testing-review/references/post-code-report.md` (created), `testing-review/examples/post-code-seeded-defects.md`, `post-code-clean.md`, `post-code-missing-plan.md` (created), `fanning-out-code-review/SKILL.md`, `opening-a-change/SKILL.md`, `test-planning/SKILL.md`, `test-planning/references/plan-contract.md`, `test-planning/references/implementing-the-plan.md` (modified), `docs/reference.md`, `AGENTS.md` (modified), `tests/test_testing_review_post_code.py`, `changes/879.addition.md` (created) | L | #878 merged; `wfctl verify` passes at HEAD; every review group has reviewed HEAD |

**Rationale**: Single PR. The change touches 15 files, which the sizing table
calls L, but 8 of them gain one paragraph or one sentence, and the new content
sits in one skill. The four stories depend on each other: the reconciliation
rules (US3) refer to the statuses and report (US1, US2), and the docs (US4)
point at a group that's useless without them. A reviewer needs all of it to
judge the testing review, and the handoff for this branch asks for one PR.

**PR closes**: `Closes #879`

#879 is package D2 of #623, and #623 has other packages open, so this PR
doesn't close the parent.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #879 | T001-T039 | `[879] Post-code testing review in the review panel` | L | the PR above |

**Grouping pattern**: Single issue
**Rationale**: #623's decomposition already made this package its own issue,
and one PR delivers it.

**Obligations**: every `planned` obligation in `test-plan.md` goes to #879:
O1, O2, O3, O5, O6, O7, O9, O10, O11, O12, O13, O15, O16, O17, O19, O20,
O21, O22, O23, O24, O25, O26, O27, O28, O29, O31, O32, O33, O34, O35, O36,
O37, O38, and O39. O4, O8, O14, and O18 are `reused`, and O30 is escalated
(E1, #880's evidence format), so none of them needs a task.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | #878's skill is on `origin/main`; stop and report the wait if it isn't |
| 1 | Sequential | T003 → T004 | Paths fitted to #878's layout before any file is written |
| 2 | Sequential | T005, T006 (failing tests) → T007 → T008 → T009 ‖ T010 → T011 → T012 → T013 | References before the `SKILL.md` section that links them |
| 3 | Sequential | T014 (failing) → T015 ‖ T016 → T017 → T018 → T019 | C4 runs again over the new examples |
| 4 | Sequential | T020, T021, T022 (failing) → T023 → T024 → T025 ‖ T026 → T027 → T028 | T023 needs T009's heading |
| 5 | Sequential | T029, T030, T031 (failing) → T032 ‖ T033 → T034 | Can run beside waves 2 to 4 |
| 6 | Sequential | T035 → T036 → T037 → T038 → T039 | Full suite, ruff, and mypy — merge gate |

**Single-agent order** (recommended):
T001 → T002 → … → T039, in task order.

---

## Agent Fanning Instructions

Single agent recommended. Every new test goes into one module, and each test
has to be committed failing before its content, so parallel agents would
contend for the same file and the same commit order. The walkthroughs share
one scratch repository's state from C10 step 1 onward.

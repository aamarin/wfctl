# Delivery Plan: Session briefing and the stale handoff check (434)

**Feature**: `434-session-briefing` | **Date**: 2026-12-15
**Source**: `specs/434-session-briefing/tasks.md` (69 tasks)

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001-T069 | `_session.py`, `_session_report.py`, and the `start-session` skill's `SKILL.md` and `rationale.md` (modified), five test files (two new), `changes/434.change.md` | M | `wfctl verify` passes, and the review groups have no open blocker |

**Rationale**: Single PR. The skill's steps 7 and 8 read the two blocks the
report prints, so neither half is useful without the other, and a reviewer needs
both to judge the change. The code changes sit in two modules, and the rest is
tests and skill text.

**PR closes**: `Closes #434`. The PR references #1172 without closing it, since
one PR closes one issue. The maintainer decides whether #1172 is done once the
walkthrough results are recorded on it.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #434 | T001-T069 | Session briefing and the stale handoff check | M | PR 1 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the feature, and the branch's own issue already exists, so no issue is created.

**Test plan obligations**: #434 carries every `planned` obligation in
`test-plan.md`, O1 to O51. O18 and O25 are reused, and O37, O46, and O49 are
withdrawn.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T003 | Baseline recorded |
| 1 | Sequential | T004 → T007 | Types and readers exist |
| 2 | Sequential | T008 → T015 | `Notices` prints |
| 3 | Sequential | T016 → T022, T060, then T023 → T027 | Every route prints its `Start` line |
| 4 | Sequential | T028 → T032, T053, T059, T061 → T064, then T033 → T035, T065, T036, T037 | T053 fails before `window_since` is written. T069 is already done |
| 5 | Sequential | T038 → T041, T055, T058, T066, T067, then T042 → T046 | Steps 7 and 8 rewritten and installed |
| 6 | Sequential | T047, T048, T054, T056, T068, T057, T049 | Walkthroughs recorded |
| 7 | Sequential | T050 → T052 | Full definition of done |

**Single-agent order**: waves 0 to 7, in order.

---

## Agent Fanning Instructions

We recommend a single agent. Waves 2 to 4 all edit `_session_report.py` and the
same two test files, so parallel agents would conflict.

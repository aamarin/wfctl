# Delivery Plan: Auto-approve signs off once the round cap ends the review (905)

**Feature**: `905-auto-sign-off-after-round-cap` | **Date**: 2026-12-04
**Source**: `specs/905-auto-sign-off-after-round-cap/tasks.md` (24 tasks)
**Parent issue**: #816

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T024 | `wfctl/_review_config.py`, `wfctl/_review.py`, `wfctl/_review_notes.py`, `wfctl/cli.py`, `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, `wfctl/agents/skills/opening-a-change/SKILL.md`, `AGENTS.md`, `changes/905.change.md` (created), and the review, notes, guard, and check-body test files | L | `wfctl verify` green; every review group has reviewed HEAD |

**Rationale**: Single PR. A split fails the threat model's review: the local checks (US2), the separate state file (US3), and CI's recount (US3) together are what `agent-signs-off-at-round-cap.md` accepted, and merging the command without CI's recount would ship a sign-off the `review` job can't check. The size is L by file count, so it's flagged here.

**PR closes**: `Closes #905`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #905 | T001 - T024 | Auto-approve signs off after four review rounds | L | the PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue is the only one, and it already exists.

---

## Obligations

Every `planned` obligation in `test-plan.md` (O1 to O18, O21 to O28) is delivered by this one PR.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | release note |
| 1 | Sequential | T002 → T003 | the default cap; many tests assume 3 |
| 2 | Sequential | T004 → T005 → T006 → T007 | state and blocker reader in `_review.py` |
| 3 | Sequential | T013 → T014 → T015 → T016 | notes recount, needed by the command |
| 4 | Sequential | T008 → T009 → T010 → T011 → T012 | the command, all in `cli.py` |
| 5 | Sequential | T017 → T018 → T019 → T020 → T021 → T022 | cap line, skills, check-body |
| 6 | Sequential | T023 → T024 | docs and light verify |

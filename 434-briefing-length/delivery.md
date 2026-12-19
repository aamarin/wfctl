# Delivery Plan: Session briefing says what matters (434)

**Feature**: `434-briefing-length` | **Date**: 2026-12-18
**Source**: `434-briefing-length/tasks.md` (23 tasks)

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001-T023 | the `start-session` skill's `SKILL.md` and `references/rationale.md`, `_session_report.py`, the record `session-briefing-covers-notices.md` (already committed), three test files, `changes/434.change.md` | S | `wfctl verify` passes, the review groups have no open blocker, and the maintainer has accepted the amended record |

**Rationale**: Single PR. The 2026-12-16 comment on #434 asks for the five
places that state the quoting rule to change together, and a split would leave
one of them telling the agent to quote again.

**PR closes**: nothing. The PR refers to #434 without closing it, since the
issue stays open until #1209 records the terminal checks (spec.md
Clarifications, 2026-12-18 item 2). T022 edits #1209's criterion after the PR
opens.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #434 | T001-T023 | Session briefing says what matters | S | PR 1, by reference only |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers this delivery, and the branch's own issue already exists, so no issue is created.

**Test plan obligations**: #434 carries every `planned` obligation in
`test-plan.md`: O1 to O5, O7, O8, O10, O11, and O14. O6, O9, and O13 are
reused, and O12 is withdrawn.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | Installed tree matches the worktree |
| 1 | Parallel | T002, T003, T006, then T004 → T005, then T007 | Failing tests committed |
| 2 | Sequential | T008 → T010, then T011 → T014 | Steps 7 and 8 rewritten, under 4424 bytes |
| 3 | Sequential | T015 → T018 | Walkthroughs wait on the user's approval of their cost (T016) |
| 4 | Sequential | T019 → T021, T023 | Full definition of done, then the maintainer's accept |
| 5 | Sequential | T022 | After the PR opens |

**Single-agent order**: waves 0 to 5, in order.

---

## Agent Fanning Instructions

We recommend a single agent. Most tasks edit `SKILL.md` or
`tests/test_start_session_briefing.py`, so parallel agents would conflict.

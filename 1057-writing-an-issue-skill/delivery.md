# Delivery Plan: Writing an issue (1057)

**Feature**: `1057-writing-an-issue-skill` | **Date**: 2026-12-08
**Source**: `/home/pfms/wfctl-specs/1057-writing-an-issue-skill/tasks.md` (76 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T076 | About 39 files. Code: `wfctl/tracker/_tracker.py`, `wfctl/tracker/__init__.py`, `wfctl/core/_paths.py`, `wfctl/core/__init__.py`, `wfctl/_review.py`, `wfctl/_shape.py`, `wfctl/cli.py` (modified), `wfctl/agents/trackers/github.json` (modified), `wfctl/agents/trackers/github-issue-search.sh` (created). Skills: `writing-an-issue/` with 7 files and `design-levels/references/choosing-a-drawing.md` (created); `drawing-style.md`, `opening-a-change`, `fanning-out-code-review`, `end-session`, `speckit-delivery-plan` and its grouping reference, `scaffold-tracker`, three command files, and the PR template (modified). Tests: `tests/test_issue_security.py` (created) and 9 existing test files (modified). `changes/1057.addition.md` (created) | XL | `wfctl verify` green, every review group has reviewed HEAD, and the maintainer has accepted `backend-tracker-searches-issues` and `security-findings-filing-opt-in` |

**Rationale**: Single PR. The size check flagged the feature as XL, and the user chose one PR over a two- or three-way split on 2026-12-08, so the skill ships with the commands it calls and both proposed records.

**PR closes**: `Closes #1057`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1057 | T001 - T076 | Add a skill for writing and filing issues | 2 - 3 sessions | the PR from `1057-writing-an-issue-skill` |

**Grouping pattern**: Single issue
**Rationale**: One PR closes exactly one issue, and #1057 already exists, so Step 7 creates nothing.

### Test plan obligations

Every obligation in `test-plan.md` whose disposition is `planned` goes to #1057: O1 - O31 and O34 - O60. O32 (SVG drawings) and O33 (Jira validation) are escalated to the maintainer as E1 and E2, and carry into the PR body as open if they're still unanswered.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | Release note. No dependencies. |
| 1 | Parallel | US1 search (T002 - T019) ‖ US2 files (T020 - T029) ‖ US3 wfctl code (T036 - T043) | Each test task is committed failing before its implementation task. US1 and US3 both edit `issue_cmd` in `wfctl/cli.py`, so T012 and T042 are committed one after the other. |
| 2 | Sequential | T030 - T035 | US2 walkthroughs on an installed tree. Needs wave 1's US2 files. |
| 3 | Sequential | T044 → T045 → T046 - T053 | US3 skill sections and walkthroughs. Needs the commands from US1 and US3 and the `SKILL.md` from US2. |
| 4 | Parallel | T054 - T057 tests, then T058 ‖ T059 ‖ T060 ‖ T061, then T062 - T065 | US4 filing sites. Needs the finished skill. T056, T057, T059, T060, and T061 edit different files. |
| 5 | Sequential | T066 → T067 → T068 → T069 - T071 | US5. Runs after US4's edit to `end-session`. |
| 6 | Sequential | T072 → T073 → T074 → T075 → T076 | Polish, then the full `wfctl verify` before the PR. |

**Single-agent order**: T001 → US1 (T002 - T019) → US3 wfctl code (T036 - T043) → US2 (T020 - T035) → T044 - T053 → US4 (T054 - T065) → US5 (T066 - T071) → T072 - T076.

---

## Agent Fanning Instructions

Wave 1 is the one wave where fanning saves time, since its three groups edit different modules apart from `issue_cmd` in `wfctl/cli.py`. The session runs attended, so a single agent in the order above is the default. Fan out wave 1 only if the user asks.

**Fan-in gate after wave 1:** `uv run wfctl verify --light`, then `uv run wfctl install-skills --agent claude --tracker github`.

# Delivery Plan: Agents judge review findings soundly and report them briefly (1298)

**Feature**: `1298-finding-judgment` | **Date**: 2026-12-21
**Source**: `/home/pfms/wfctl-specs/1298-finding-judgment/tasks.md` (59 tasks)
**Parent issue**: #1155

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(not open)_ | T001 - T059 | `wfctl/evidence/_findings.py`, `_rounds.py` (write side), `_scope.py` (modified); `references/finding-judgment.md` (created); `resolving-engineering-findings/SKILL.md`, `references/delivery-convergence.md`, `references/agreed-scope.md`, `fanning-out-code-review/SKILL.md`, `pre-open/SKILL.md`, `test-planning/SKILL.md`, `opening-a-change/SKILL.md`, `commands/plan-review.md`, `changes/1298.fix.md` (modified); `tests/fixtures/finding-rows.json` (created); `tests/conftest.py`, `test_findings.py`, `test_rounds.py`, `test_scope.py`, `test_resolving_findings_skill.py`, `test_scope_callers.py` (modified) | L | Full `uv run wfctl verify` green, every review group has reviewed HEAD, the maintainer has accepted `finding-records-beside-reports`, and the reruns passed or their evidence went to the maintainer |

**Rationale**: Single PR. The size is L by file count, but 3 of the 13 production files hold the code change, and the rest are short text edits to skills. The reruns grade the checks and the guidance together on one installed tree. That means a PR holding only the checks couldn't show that #1298's agreed outcome holds. All 16 agreed criteria belong to one issue, and the review round cap applies to one delivery. Splitting the change would give the maintainer two PRs to supervise for one outcome.

The scope refusal (T005 - T007) could merge on its own. We didn't split it out because it is one function and one test, and a PR of its own would cost a full review cycle for a 10-line change.

**PR closes**: `Closes #1298`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1298 | T001 - T059 | `[1298] Agents follow the review finding guidance in live runs` | L | PR _(not open)_, `Closes #1298` |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue covers it and no issue is created.

**Obligations**: #1298 delivers every `planned` obligation in test-plan.md: O1 - O5, O7, O8, O11 - O19, and O22 - O32. O9, O10, O20, and O21 are `reused`, and O6 is the maintainer's accepted risk, so none of them needs a task.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 → T004 | Fixture in place, cited code confirmed |
| 1 | Parallel | T005 - T007 ‖ T027 - T029 ‖ T033 - T039 ‖ T031 ‖ T032 | Different files. Each failing test commits before its code |
| 2 | Parallel tests, then sequential code | T008 - T021 → T022 → T023 ‖ T024 → T025 → T026 | `uv run wfctl verify --light` |
| 3 | Sequential | T030 → T040 → T041 | T030 needs T022's checks. T040's commit goes to the maintainer |
| 4 | Sequential | T053 → T054 → T055 → T056 | Installed tree read before the reruns |
| 5 | Sequential | T042 → T043 → T044 - T048 → T049 → T050 → T051 → T052 | Rubric identity recorded first, $15 cap with graders |
| 6 | Sequential | T057 → T058 → T059 | Full `uv run wfctl verify` |

**Single-agent order** (recommended): T001 → T059 in wave order above.

---

## Agent Fanning Instructions

Single agent recommended. Most of the work is one test then one change in the same two modules, and each failing test has to be committed before its code, so parallel agents would contend for `_findings.py` and the commit order. The reruns in wave 5 already run in their own evaluation boxes, each graded by a fresh-context grader, as plan.md § The rerun rubric says.

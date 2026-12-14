# Delivery Plan: Finding records and install history (1159)

**Feature**: `1159-finding-records` | **Date**: 2026-12-14
**Source**: `tasks.md` (54 tasks)
**Parent issue**: none. #1159 is the branch's issue, and #1125 is co-delivered with it.

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(this branch)_ | T001 to T054 | `wfctl/evidence/_findings.py` (created), `wfctl/evidence/__init__.py`, `wfctl/evidence/_measure/_sources.py`, `_collect.py`, `_records.py`, `_summary.py`, `wfctl/_review.py`, `wfctl/cli.py` (modified), `tests/test_findings.py`, `tests/test_findings_measure.py`, `tests/test_install_history.py` (created), `wfctl/agents/skills/code-review/SKILL.md`, `reviewing-security/SKILL.md`, `fanning-out-code-review/SKILL.md` (modified), `changes/1159.addition.md`, `changes/1125.addition.md` (created) | L | `wfctl verify` green, C17 and C49 walked through, #696's owner agreed to the contract |

**Rationale**: Single PR. The maintainer's delivery order on #1159 (2026-12-13) co-delivers #1159 and #1125 in one branch and PR, and C49 (O58) keeps each issue's tests passing with the other's code removed. The finding stories share `_findings.py` and its validator, so they don't split into mergeable increments either.

**PR closes**: `Closes #1125`. It references #1159 without closing it, since #1159's plan and testing review criteria ship in #1182, and #1182's PR closes #1159.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1159 | T001-T054 | `[1159] Code review finding records and install history` | L | this branch's PR: `Closes #1125`, references #1159. Obligations: every one of O1 to O69 whose disposition is `planned`, including O58, the split check |

**Grouping pattern**: Single issue
**Rationale**: The maintainer set one branch and one PR for both issues, and every `planned` obligation in `test-plan.md` is delivered by this branch's tasks, so none crosses a sub-feature.

### Follow-up

#1182 records plan review and testing review findings on the same shape, under the amended `finding-records-beside-reports`. It carries the three plan and testing review criteria on #1159, including the two #1039 added on 2026-12-14. It runs its own spec pipeline in its own worktree, so it's left out of the map above, which would otherwise hand it this feature's spec folder. It depends on this branch's PR merging.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | the suite is green on the branch |
| 1 | Parallel | T002 → T003 → T004 → T005 ‖ T042 → T043 → T044 → T045 → T046 | #1125's install history (Phase 7) touches no finding code |
| 2 | Sequential | T006 to T023 | the tasks share `_findings.py`, so they run in order; test tasks commit failing first |
| 3 | Sequential | T024 to T027 | `same_as` builds on the US1 validator |
| 4 | Sequential | T028 to T033 | measure reads the records; T026 passes here |
| 5 | Sequential | T034 to T041 | security rule; depends on T016 and T031 |
| 6 | Parallel | T047 ‖ T048 → T049 → T050 | skills; T050 needs the command from T022 |
| 7 | Sequential | T051 → T052 → T053 → T054 | polish and the full definition of done |

**Single-agent order** (recommended): T001 → T002 to T005 → T006 to T023 → T024 to T027 → T028 to T033 → T034 to T041 → T042 to T046 → T047 to T050 → T051 to T054

---

## Agent Fanning Instructions

Single agent recommended. Most tasks share `wfctl/evidence/_findings.py` and run in order. The one parallel lane, #1125's install history in Phase 7, is small enough that fanning out costs more context than it saves.

# Delivery Plan: Agents ask about behavior, not implementation (1181)

**Feature**: `1181-behavior-first-decisions` | **Date**: 2026-12-15
**Source**: `1181-behavior-first-decisions/tasks.md` (41 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| One PR for #1181 | T001-T041 | `wfctl/agents/skills/start-session/references/asking-the-user.md` (created), `wfctl/agents/skills/start-session/SKILL.md`, `wfctl/agents/skills/speckit-orchestrate/SKILL.md`, `wfctl/agents/skills/speckit-brainstorm/SKILL.md`, `wfctl/agents/skills/architecture-decisions/SKILL.md`, `wfctl/agents/commands/speckit.clarify.md` (modified), `tests/test_asking_rules.py` (created), `changes/1181.addition.md` (created) | M | #1182 and #1104 have merged, the maintainer has approved the rules, and the evaluation is reported |

**Rationale**: Single PR. The links have nothing to point to without the rules file, and the rules reach an agent only through the links, so neither part is useful alone. The branch also carries the two design records already committed.

**PR closes**: nothing. The PR says "Part of #1181", because the pilot criterion stays open until the pilot has happened in normal deliveries.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1181 | T001-T041 | Present maintainer decisions at the behavioral level | M | Part of #1181; the maintainer closes it after the pilot |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole change, so every planned obligation, O1 to O26, belongs to #1181. O27 reuses tests that already exist.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | Nothing to wait for |
| 1 | Sequential | T003 → T004 → T005 → T006 | One test file, committed failing |
| 2 | Sequential | T007 → T008 → T009 | #1182 has merged |
| 3 | Parallel | T010 ‖ T011 ‖ T012 ‖ T037 | Different files |
| 4 | Sequential | T013 → T014 → T015 → T016 | #1104 has merged, and the maintainer agrees to bring in `main` |
| 5 | Sequential | T017 → T018 → T019 → T020 | The maintainer approves the complete rules at T017 |
| 6 | Parallel | T021 ‖ T022 ‖ T023 ‖ T024 ‖ T026 ‖ T027 ‖ T028 ‖ T029 ‖ T030 ‖ T032 | Separate scratch repositories |
| 7 | Sequential | T025 → T031 → T033 | Every session in wave 6 has ended |
| 8 | Sequential | T034 → T035 → T036 → T038 → T039 → T040 → T041 | T036 applies only if a skill changes |

**Single-agent order**: T001 to T041 in order. T037 can move up to any point after T008.

---

## Agent Fanning Instructions

Single agent recommended. The only wave worth splitting is the evaluation, and its sessions are already separate Claude Code sessions.

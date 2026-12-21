# Delivery Plan: Decision communication (1181)

**Feature**: `1181-decision-communication` | **Date**: 2026-12-21
**Source**: `tasks.md` in this spec folder (50 tasks)
**Parent issue**: #1181

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(opened at pre-open)_ | T001 - T050 | `tests/asking_inventory.toml` (created), `tests/test_asking_rules.py` (modified), `.github/scripts/asking_exceptions.py` (created), `wfctl/agents/skills/start-session/references/asking-the-user.md` (modified), one link line in each unowned asking skill or wrapper under `wfctl/agents/` (modified), `README.md` (modified), `changes/1181.change.md` (created) | L by file count, M by review effort | Full `wfctl verify` green, every review group clean or signed off, the six required checks pass, and the human reviewer confirms each exception's owning issue |

**Rationale**: Single PR. The file count is past 8 because each unowned asking skill gets one link line, but those edits are mechanical and point at the guide this PR rewrites. The 4 boundary signals all favor one PR:

1. File conflict risk: US2, US3, and US4 all edit `tests/test_asking_rules.py`, and the tasks already sequence those edits.
2. Reviewability: the links are only right once the guide they point at says the approved standard, so the reviewer needs both together.
3. Mergeable increment: the links merged alone would send agents to the old guide, and the maintainer approves the method once at PR review (E1).
4. Story independence: the stories share the test file and the inventory, so they aren't independent.

**PR closes**: none. The PR names #1181 without a closing keyword, since AC3, AC6, AC8, and AC12 stay open by the maintainer's decision (E1 - E3, FR-020).

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1181 | T001 - T050 | `[1181] Link every asking skill to one shared decision guide` | M | Refs #1181, no closing keyword (FR-020). Obligations: O1 - O7, O9, O11 - O13, O15 - O18, O23 - O37 |

**Grouping pattern**: Single issue
**Rationale**: one PR delivers the whole feature, and the branch's own issue already exists, so nothing is created.

**Obligations**: every `planned` obligation in `test-plan.md` goes to #1181. O8, O10, O14, and O19 are `reused`, and O20 - O22 are escalated, so none of them needs a task here.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001, T002 | no edits; confirms `origin/main` and the file counts |
| 1 | Sequential | T003 → T014 | fixtures, then the US2 tests committed failing |
| 2 | Sequential | T015 → T018 | checker, C11, inventory, links |
| 3 | Parallel | T019 → T020 ‖ T022 - T026 | T020 edits only `.github/scripts/`, so it can run beside the guide tests once T019 is committed |
| 4 | Sequential | T021, T027 → T030 | US2 gate, guide rewrite, C15 and C20 reads, US3 gate |
| 5 | Parallel | T031 - T038 ‖ T039 → T041 | grading edits only the spec and state folders, and US4 edits the test file and `README.md` |
| 6 | Sequential | T042 → T050 | release note, install, full verify, pre-PR walkthroughs, store specs |

**Single-agent order** (recommended): T001 → T050 in order. Almost every code task edits `tests/test_asking_rules.py`, so fanning out gains little.

---

## Agent Fanning Instructions

Single agent recommended. The one useful split is wave 5, where the transcript grading (T031 - T038) runs in the spec and state folders while US4 (T039 - T041) edits the repository. C24's grading in T032 already uses a fresh-context subagent, as the test plan requires.

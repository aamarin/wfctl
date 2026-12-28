# Delivery Plan: Keep the live agent scenarios as regression tests (1245)

**Feature**: `1245-live-scenarios` | **Date**: 2026-12-24
**Source**: `tasks.md` in the branch's spec folder (94 tasks when this was written, and T095 - T105 since)
**Parent issue**: #1245

---

## PR Decomposition

| PR | Base | Tasks | Files Touched | Size | Merge Condition |
|----|------|-------|--------------|------|----------------|
| PR 1 _(merged)_ | `main`, from a branch that starts at `1245-live-scenarios` | T001 - T037, T078, T091 - T094 | `live_scenarios/` (created: `_cli.py`, `_runner.py`, `_attempt.py`, `_actions.py`, `_results.py`, `_model.py`, three files in `fixtures/`, `s01.py` to `s11.py`, `README.md`); `pyproject.toml`, `wfctl.json`, `.github/scripts/changed_tests.py`, `AGENTS.md`, `tests/test_changed_tests.py` (modified); `tests/live_scenarios_support.py`, `tests/test_live_scenarios_*.py`, `tests/live_scenarios_examples/5/`, and a release note (created) | L | T094 and the full `wfctl verify` pass, and both review groups have reviewed HEAD |
| PR 2 _(not open yet)_ | `main`, after PR 1 merges | T038 - T077, T079 - T090, T095 - T105 | `s01.py` to `s04.py`, `s06.py` to `s11.py`, `_runner.py`, `_results.py`, `_attempt.py`, `_cli.py`, `README.md`, and the same test files (modified); examples for the other ten scenarios and `changes/1245.none.md` (created) | L | T084 and the full `wfctl verify` pass, and both review groups have reviewed HEAD |

**Rationale**: two PRs. The maintainer agreed to the split on 2026-12-24, since 94 tasks is too much for one review. PR 1 merges on its own, because scenario 5 works from its plan to its result, and `--start` refuses everything that isn't built yet. A mistake in the shared base shows up before ten more scenarios depend on it. Both PRs change `_runner.py` and `_results.py`, so they run one after the other.

**PR closes**: PR 1 closes #1392. PR 2 refers to #1245 and doesn't close it while `unmet-criteria.md` lists an open criterion, unless the maintainer says otherwise.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1392 (Issue A) | T001 - T037, T078, T091 - T094 | `Run one live agent scenario from its plan to its result` | L | PR 1 |
| #1245 (Issue B) | T038 - T077, T079 - T090, T095 - T105 | `Keep the live agent scenarios as regression tests` | L | PR 2 |

**Grouping pattern**: sub-feature split. The second part stays on #1245, so one issue was created instead of two.

**Test plan obligations**: each `planned` obligation goes to one issue.

- #1392: O6, O7, O20, O21, O28, O30, O33, O35, O36, O37, O39, O44, O45, O47, O49, O50, O51, O55, O56, O57, O58, O59, O64
- #1245: O1, O2, O3, O4, O5, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O18, O19, O22, O23, O24, O25, O26, O27, O29, O31, O32, O34, O38, O40, O41, O42, O43, O46, O48, O52, O53, O54, O60, O61, O62, O63, O65 to O77
- PR 1 builds part of these, and PR 2 finishes them: O1, O3, O4, O5, O8, O9, O11, O12, O13, O14, O15, O16, O17, O22, O23, O34, O38, O46, O48, O52, O53, O60, O63

### Getting this spec into a sub-issue worktree

The spec folder is outside the working tree, so every worktree reads the same one. `wfctl feature-paths` on a `1392-*` branch prints this folder, because the table above names #1392.

---

## Parallelization Waves

**PR 1**

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | T003 is the gate |
| 1 | Sequential | T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 | If an old setup can't be built with the current wfctl, stop and tell the maintainer |
| 2 | Parallel | T015 ‖ T016, then T017 ‖ T018 | Gate: T019 |
| 3 | Sequential | T020 → T036, in order | Gate: T037. Most of these change `_runner.py` or its test file |
| 4 | Parallel | T078 ‖ T091 ‖ T092, then T093 → T094 | T094 is the gate |

**PR 2**

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 5 | Sequential | T038 → T063, in order | Gate: T064 |
| 6 | Sequential | T065 → T070, in order | Gate: T071 |
| 7 | Sequential | T072 → T075, in order | Gate: T076 |
| 8 | Parallel | T077 ‖ T079, then T080 → T083 | Gate: T084 |
| 9 | Sequential | T095 → T099, then T105 → T100 → T101 → T102 → T103 → T104 | Gate: T104. T105 comes first, since its tests have to fail on the code T100 changes |
| 10 | Sequential | T085 → T090 | Each live run waits for the maintainer's yes, and T090 also waits on #912 |

**Single-agent order** (recommended): each PR's waves in order.

---

## Agent Fanning Instructions

A single agent is recommended for each PR. Most tasks share `_runner.py`, `_results.py`, or the same test files, so parallel agents would conflict. The one useful split is wave 2, where `_attempt.py` and `_actions.py` are separate files with separate tests.

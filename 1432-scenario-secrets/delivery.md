# Delivery Plan: Live scenario results never save a secret (1432)

**Feature**: `1432-scenario-secrets` | **Date**: 2026-12-30
**Source**: `tasks.md` in this folder (66 tasks)
**Parent issue**: #1432

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001 - T066 | `live_scenarios/_secrets.py`, `_cleaning.py`, `gitleaks.toml` (created); `_runner.py`, `_cli.py`, `_look.py`, `_results.py`, `_attempt.py`, `_starts.py`, `fixtures/_repository.py`, `README.md` (modified); three test files (created); `tests/live_scenarios_support.py`, `.github/workflows/ci.yml` (modified); `changes/1432.none.md` (created) | L | T065 passes, both review groups have reviewed HEAD, and the code review confirms PR-038 and PR-041 and gives a result for PR-039 and PR-040 |

**Rationale**: one PR. The protection only works as a whole: until User Stories 2 to 4 are in, a result can pass wrongly, a killed run can leave raw files, and a run can go to a public repository. The later stories also change the same runner file, so separate PRs would review that file more than once. Phases 1 and 2 are the only part that could merge alone, since nothing uses them yet.

**Size**: this is over the 8 files where the workflow asks for a discussion. The maintainer is asked to approve one PR together with implementation.

**PR closes**: `Closes #1432` if all four acceptance criteria have evidence, and `Part of #1432` otherwise. `opening-a-change` Step 4 decides when the PR opens.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1432 | T001 - T066 | `Live scenario results never save a secret` | L | PR 1 |

**Grouping pattern**: Single issue. No new issue is needed.

**Test plan obligations**: PR 1 carries every planned obligation, O1 to O33. O24 stays open after the merge, since only the first paid run can show it, and that run needs the maintainer's yes.

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T005 | Waits for the maintainer to approve implementation. T002 waits for a separate yes to install gitleaks |
| 1 | Sequential | T006 → T018 | T012 shows the tests failing, and T018 is the gate |
| 2 | Sequential | T019 → T035 | T027 shows the tests failing, and T035 is the gate |
| 3 | Sequential | T036 → T041 | T041 is the gate |
| 4 | Sequential | T042 → T051 | T051 is the gate |
| 5 | Sequential | T052 → T059 | T059 is the gate |
| 6 | Sequential | T060 → T066 | T065 is the merge gate |

**Single-agent order** (recommended): the waves in order, since the tasks in each wave share files.

## Agent Fanning Instructions

One agent does the work. The runner, the cleaning module, and their test files are each changed by several tasks, so two agents would edit the same files.

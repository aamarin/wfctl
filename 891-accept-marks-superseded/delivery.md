# Delivery Plan: Accepting a revision marks the old record superseded (891)

**Feature**: `891-accept-marks-superseded` | **Date**: 2026-12-01
**Source**: `/workspaces/wfctl-specs/891-accept-marks-superseded/tasks.md` (32 tasks)
**Parent issue**: #891

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened after review) | T001 - T032 | `wfctl/arch/_records.py` (modified), `wfctl/arch/__init__.py` (modified), `wfctl/cli.py` (modified), `wfctl/agents/skills/testing-strategy/SKILL.md` (modified), `wfctl/agents/skills/architecture-decisions/SKILL.md` (modified), `wfctl/agents/skills/code-review/SKILL.md` (modified), `tests/test_arch_records.py` (modified), `tests/test_arch_accept.py` (modified), `tests/test_arch_accept_dry_run.py` (modified), `tests/test_testing_strategy_skill.py` (modified), `docs/architecture/accept-supersedes-predecessor.md` (modified), `changes/891.change.md` (created) | M | `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass, the review groups have reviewed HEAD, and the maintainer has accepted `accept-supersedes-predecessor` |

**Rationale**: Single PR. The PR changes 12 files, but the code change sits in three of them, and the other nine change by a few lines each. All five stories run through the `arch_accept_cmd` function, so none of them can merge without the others. The skill edits can't merge first either. If they did, the skills would stop telling the author to mark the old record before anything marks it.

**PR closes**: `Closes #891`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #891 (Issue A) | T001 - T032 | `[891] Accepting a revision marks the record it supersedes superseded` | M | the PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the feature, and #891 already exists, so this step creates no issue.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | The baseline tests pass before any edit |
| 1 | Sequential | T002 → T003 → T004 → T005 → T006 → T007 | All edit `_records.py` and `__init__.py`, and T007 is the gate |
| 2 | Sequential | T008 → T009 → … → T021 | Every story edits `arch_accept_cmd` in `cli.py`, so the stories run in order |
| 2 | Parallel | T022 ‖ T023 ‖ T024 ‖ T025 | The skill and docstring edits change no file the code tasks change, so they can run beside them |
| 3 | Sequential | T026 → T027 | Install the skills and read them back once T022 - T025 are done |
| 4 | Sequential | T028 → T029 → T030 → T031 → T032 | T030 is the definition of done, and T032 waits on the maintainer |

**Single-agent order** (recommended for this feature):
T001 → T002 → … → T032

---

## Agent Fanning Instructions

We recommend a single agent for this M feature. The code tasks all edit one function in `cli.py`, and the four skill edits that could run in parallel are a few lines each, so fanning out costs more than it saves.

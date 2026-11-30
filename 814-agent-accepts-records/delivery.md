# Delivery Plan: The agent accepts its own records under auto-approve (814)

**Feature**: `814-agent-accepts-records` | **Date**: 2026-11-30
**Source**: `specs/814-agent-accepts-records/tasks.md` (24 tasks)
**Parent issue**: #816

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at T024) | T001 - T024 | `wfctl/cli.py`, `wfctl/core/_paths.py`, `wfctl/core/__init__.py`, `wfctl/arch/_records.py`, `wfctl/arch/__init__.py`, `wfctl/_evidence.py` (modified); `tests/test_arch_agent_accept.py` (created); `tests/test_arch_records.py`, the `on_trunk_at_base` sibling test file, `tests/test_review_gate.py`, `tests/test_prompted.py` (modified); three skills, `wfctl/agents/commands/speckit.brainstorm.md`, `wfctl/agents/codex/rules/wfctl.rules`, `AGENTS.md`, `THREAT_MODEL.md` (modified); `changes/814.addition.md` (created); `docs/architecture/agent-accepts-own-records.md` and its drawing (already committed) | L by file count, M by code | The user accepts `agent-accepts-own-records`, the definition of done is green, and every review group has reviewed HEAD |

**Rationale**: Single PR. The file count reads L, but six of the files are one-paragraph skill, rule, or doc edits, and the code is one command and four helpers. The four signals all point to bundling: the command without the skill edits never runs in an unattended pipeline, the skill edits without the command name something missing, a reviewer needs the threat model and the refusal tests together to judge the control, and no subset merges as a working increment. The sizing table says to flag an L for discussion; this run is under auto-approve, so the flag is answered here and the user sees it at the PR.

**PR closes**: `Closes #814`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #814 | T001 - T024 | `[814] The agent accepts its own records under auto-approve` | M | the PR opened at T024 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so it closes its own branch's issue, which already exists. Nothing is created.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | The user accepts the record. Nothing else starts before it |
| 1 | Parallel | T002 ‖ T003 ‖ T006 | Failing tests for the helpers, and the no-change move of the accept body |
| 2 | Parallel | T004 ‖ T005 | Make T002 and T003 pass |
| 3 | Sequential | T007 → T008 → T009 | The command, test first |
| 4 | Parallel | T010 ‖ T011 ‖ T012 ‖ T013 ‖ T014 ‖ T015 ‖ T017 ‖ T018 ‖ T019 | Different files; T010 and the cli.py docstring in T009 share `cli.py`, so T009 finishes first |
| 5 | Sequential | T016 → T020 | Install skills, then the definition of done |
| 6 | Sequential | T021 → T022 → T023 → T024 | Exercise, review groups, auto-approve off, then the PR |

**Single-agent order** (recommended):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 → T016 → T017 → T018 → T019 → T020 → T021 → T022 → T023 → T024

---

## Agent Fanning Instructions

Single agent recommended. The code waves are short, and the parallel wave is mostly one-paragraph edits that cost more to brief than to make.

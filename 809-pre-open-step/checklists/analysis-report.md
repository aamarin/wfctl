## Specification Analysis Report

Post-remediation. Every finding below was fixed in `tasks.md` this run.

| ID | Category | Severity | Location(s) | Summary | Status |
| --- | --- | --- | --- | --- | --- |
| E1 | Coverage gap | MEDIUM | spec.md FR-002; tasks.md T009 | No test that the `pre-open` row reads pending until review is done | Fixed: T009 adds it |
| E2 | Coverage gap | MEDIUM | spec.md FR-001, Clarifications Q3; tasks.md T009 | No test that a "no spec" branch keeps the `pre-open` row | Fixed: T009 adds it |
| E3 | Coverage gap | LOW | spec.md FR-013; tasks.md T010 | `check-body`'s stale form had no test, only the not-run form | Fixed: T010 adds it |
| C1 | Underspecification | HIGH | tasks.md T001, T017, T009/T010, T030 | Verification paths named with globs or "or whatever", so a task's verify step had no single command | Fixed: each names the real file (`check_release_note.py`, `test_skill_cross_references.py`, `test_skill_commands.py`, `test_panel_stays_out_of_the_body.py`, `tests/test_pre_open.py`, `tests/test_stall.py`) |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T012, T016, T009 | T009 | no-spec test added (E2) |
| FR-002 | yes | T012, T009 | T009 | pending test added (E1) |
| FR-003 | yes | T014, T019 | T010, T018 | |
| FR-004 | yes | T004 | T002 | |
| FR-005 | yes | T004, T013, T014 | T002, T010 | |
| FR-006 | yes | T014, T021 | T010, T018, T020 | |
| FR-007 | yes | T012 | T009 | no completion command is added |
| FR-008 | yes | T011, T023 | T008, T022 | |
| FR-009 | yes | T023 | T022 | |
| FR-010 | yes | T021 | T020 | |
| FR-011 | yes | T005 | T003 | |
| FR-012 | yes | T005 | T003 | |
| FR-013 | yes | T015 | T010 | stale test added (E3) |
| FR-014 | yes | T015 | T010 | |
| FR-015 | yes | T016 | T009 (shipped command), T031 | |
| FR-016 | yes | T017 | T017, T031 | |
| FR-017 | yes | T024 | T024 | |

**Constitution Alignment Issues:** none. No constitution file; the plan's gates
come from `AGENTS.md` and the accepted records, and no task conflicts with
them.

**Design-record check (pass G):** `809-check-returns-every-result.md`
(proposed) read; its Decision and Consequences match T005, T013, and T003. The
level-2 `pre-open-is-pipeline-step.md` (proposed), cited by the plan, was read
as well; T005 keeps the guard's checks and T015 adds the PR-body check, as it
says. No task reverses either.

**Unmapped Tasks:** T001 (release note), T025 - T032 (docs, stall label,
verification), all cross-cutting and named in the plan.

**Verification Gaps:** none after remediation.

**Metrics:**

- Total Requirements: 17
- Total Tasks: 32
- Coverage: 100%
- Ambiguity Count: 1 (C1, fixed)
- Duplication Count: 0
- Critical Issues Count: 0

**Next Actions:** nothing stands. Proceed to `/speckit.decompose`.

Remediation: settled

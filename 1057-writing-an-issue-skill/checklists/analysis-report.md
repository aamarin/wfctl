# Specification Analysis Report

Feature: `1057-writing-an-issue-skill`. Analyzed on 2026-12-08 against `spec.md`, `plan.md`, `tasks.md`, and `test-plan.md`, with `research.md`, `data-model.md`, and `contracts/` as supporting design artifacts. The repository has no `.specify/memory/constitution.md`, so pass D checked the gates the plan takes from `AGENTS.md` and the accepted records.

The run found six findings, none critical, and fixed all six in the artifacts. Nothing was filed.

## Findings

| ID | Category | Severity | Location(s) | Summary | Remediation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | spec.md FR-001; research.md R3; contracts/tracker-search-verb.md; `wfctl/tracker/_tracker.py:131` | FR-001 said `tracker-check` refuses any placeholder in `search` other than `{query}` and `{limit}`. The contract and the code allow `{me}` on every verb, and research R3 makes `{query}` required, which FR-001 didn't say. | Fixed: FR-001 now says `search` uses `{query}`, may use `{limit}` and `{me}`, and is refused without `{query}` or with any other placeholder. |
| F2 | Inconsistency | LOW | tasks.md T010; `wfctl/tracker/_tracker.py:131` | T010 added `{me}` to `ALLOWED["search"]`. No verb lists `{me}`, since `_check_section` allows it everywhere. | Fixed: T010 adds only `{query}` and `{limit}` and says why `{me}` needs no entry. |
| F3 | Inconsistency | LOW | spec.md FR-003; research.md R3 rule 5; data-model.md Search outcome | FR-003 said wfctl prints each line as the backend gave it. Research and the data model drop blank lines and keep at most `limit` lines. | Fixed: FR-003 now says each non-blank line, up to the limit. |
| E1 | Coverage gap | MEDIUM | tasks.md T025; `1057-drawing-choice-shared-reference.md` Consequences | The record's Consequences ask that `choosing-a-drawing.md` and `drawing-style.md` each open with a line saying which question they answer. No task did that. | Fixed: T025 now writes the opening line of `choosing-a-drawing.md` and adjusts `drawing-style.md`'s. |
| E2 | Coverage gap | MEDIUM | tasks.md T044, T067; data-model.md Filing outcome | The data model reports a comment the host refuses as not commented and records it with `report-block issue-comment`. T044 named only a refused filing, and T067's comment section named neither. | Fixed: T044 and T067 both name the refused comment and its `issue-comment` block. |
| E3 | Coverage gap | MEDIUM | tasks.md T039; test-plan.md O49, C36; contracts/cli.md `install-skills` | The contract makes a `--security-findings` value other than `on` or `off` a usage error that installs nothing. No task or case tested it. | Fixed: T039, O49, and C36 now include `--security-findings maybe` exiting 2 before anything is installed. |

Two fixes changed `spec.md`, so the test plan's `spec.md` identity no longer matched. The run refined the test plan as `test-planning` step 4 says: O1 and O3 now match the new FR-001 and FR-003 wording, O49 and C36 carry E3, and the `spec.md` row holds the new blob id `b2828349b27d58de61fff781c0d7f136972fd2d2`.

## Pass G: design-record contradiction

Design records: 2 listed in design.md

- `docs/architecture/design/1057-issue-guidance-loads-by-type.md` (status `proposed`)
- `docs/architecture/design/1057-drawing-choice-shared-reference.md` (status `proposed`)

No task reverses either record's Decision or Consequences. E1 is a missing task for one Consequence, not a reversal, so it's reported under pass E.

## Test plan checks

- All 17 `Inputs` rows matched when the run started. After this run's fixes, the `spec.md` row was updated as described above.
- Every obligation with the disposition `planned` has a task naming it, and every case C1 - C47 appears in a task. O32 and O33 are escalated to the maintainer (E1 and E2 in the test plan) and need no task.

## Coverage Summary

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T002, T010 | C1 | |
| FR-002 | yes | T003, T012 | C2, C27 | |
| FR-003 | yes | T004, T011, T012 | C3 | |
| FR-004 | yes | T004, T011 | C3 | |
| FR-005 | yes | T004, T011 | C4 | |
| FR-006 | yes | T005, T011 | C5 | |
| FR-007 | yes | T008 | C9 | |
| FR-008 | yes | T014, T016 | C6 | |
| FR-009 | yes | T013, T015 | C7, C35 | |
| FR-010 | yes | T017, T018 | C8 | |
| FR-011 | yes | T020, T028 | C10 | |
| FR-012 | yes | T044, T052 | C43 | |
| FR-013 | yes | T028, T049 | C19 | |
| FR-014 | yes | T044, T050 | C28 | |
| FR-015 | yes | T044, T047, T058 | C17, C44 | |
| FR-016 | yes | T044, T048 | C18 | |
| FR-017 | yes | T037, T042, T044, T051 | C32, C39 | |
| FR-018 | yes | T022, T026, T034 | C42, C25 | |
| FR-019 | yes | T021, T027, T033 | C11, C24 | |
| FR-020 | yes | T027, T031 | C21 | |
| FR-021 | yes | T027, T032 | C22 | |
| FR-022 | yes | T027, T049 | C19 | |
| FR-023 | yes | T028, T033 | C24 | mermaid or ASCII only (test-plan E1) |
| FR-024 | yes | T066, T067, T069, T070 | C23, C40, C41 | |
| FR-025 | yes | T054, T059, T060 | C12 | |
| FR-026 | yes | T054, T058 | C12, C47 | |
| FR-027 | yes | T023, T025 | C13 | |
| FR-028 | yes | T024, T056, T061 | C14, C15 | |
| FR-029 | yes | T039, T043 | C30, C36 | |
| FR-030 | yes | T036, T040 | C31 | |
| SC-001 | yes | T073 | C29 | |
| SC-002 | yes | T046, T049, T052 | C16, C19, C43 | |
| SC-003 | yes | T032 | C22 | |
| SC-004 | yes | T030, T031 | C20, C21 | |
| SC-005 | yes | T046, T048, T051 | C16, C18, C39 | |

SC-006 is measured through #1055's periodic review after launch, so it needs no build task.

**Constitution Alignment Issues:** none. There is no constitution file; the plan's gates (import map, tests first, release note in T001) hold in `tasks.md`.

**Unmapped Tasks:** none. T001 and T074 - T076 are setup and branch-wide checks.

**Verification Gaps:** none after remediation.

## Metrics

- Total requirements: 35 (30 functional, 5 buildable success criteria)
- Total tasks: 76
- Coverage: 100% (35 of 35 with at least one task)
- Ambiguity count: 0
- Duplication count: 0
- Critical issues: 0

## Next Actions

No CRITICAL finding stands and no verification path is missing, so `/speckit.decompose` can run next. Nothing was filed, and nothing is left for a later step.

Remediation: settled

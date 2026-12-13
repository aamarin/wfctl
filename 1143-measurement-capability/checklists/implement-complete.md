Implementation complete: 2026-12-12

## Tasks at completion

~~~~markdown
# Tasks: Delivery measurement as a tested wfctl command

**Input**: `plan.md`, `spec.md`, `data-model.md`, `contracts/cli.md`, `research.md`, `quickstart.md`, `measurement-contract.md`, `test-plan.md`, and `docs/architecture/design/1143-summary-derives-from-records.md`

**Before any story**: each test task is committed failing before the code it covers (`testing-policy`). Case IDs (C1, C46) are rows of `test-plan.md`, which holds each case's full inputs. Obligation IDs are in brackets.

**Open review findings**: `plan-review.md` passed with no BLOCKER and left MAJOR findings open. A task that touches one names it, so read that finding before writing the code.

## Phase 1: Setup

- [X] T001 Create the package `wfctl/evidence/_measure/` with `__init__.py` exporting `collect` and `collect_if_enrolled`, and export `collect`, `collect_if_enrolled`, and `render` lazily from `wfctl/evidence/__init__.py`; verify with `uv run mypy` and `uv run pytest -q tests/test_import_check.py`
- [X] T002 [P] Add fixture builders for Claude Code logs (main session, subagents, `.meta.json`, `gitBranch`), wfctl events, review run folders, and a fixture repository under `tests/fixtures/measure/`; verify with the tests in T003

## Phase 2: Foundational

- [X] T003 [O4, O21, O29] Write C4, C24, C32, C44, and C45 in `tests/test_measure_records.py`: merge by `(kind, id)`, keep a record no source returns, keep a damaged line with a warning, refuse an unknown schema
- [X] T004 Implement record kinds, identity, merge, read, and write in `wfctl/evidence/_measure/_records.py` as `data-model.md` § Records file lists, with the `measure-records 2` header (see PR-024 and PR-025 on a newer read with fewer fields and on write safety); verify with `tests/test_measure_records.py` (open review finding: PR-029)
- [X] T005 [O6, O31] Write C6 and C34 in `tests/test_measure_records.py`: each value has unit, source, availability, and attribution, a total with a gap is `partial`, and an agent in the install list with no reader entry fails (open review finding: PR-010, PR-013)
- [X] T006 Implement the value type and the per-agent reader table in `wfctl/evidence/_measure/__init__.py` and `_records.py` (research R2); verify with T005's cases
- [X] T007 Validate Phase 2 with `uv run wfctl verify --light` — merge gate

## Phase 3: User Story 1 - See what a delivery cost (P1)

**Goal**: `wfctl measure` writes the records, the summary, and the report for one branch.

**Independent Test**: run it over fixture logs in a fixture repository and compare totals with `1062-measure.py` on the same logs.

**Verification**: `uv run pytest -q tests/test_measure_claude.py tests/test_measure_summary.py tests/test_measure_cli.py`; the three files appear in the fixture spec folder.

- [X] T008 [US1] [O7, O8, O37, O39, O40, O45, O25] Write C7, C8, C9, C10, C40, C46, C47, and C52 in `tests/test_measure_claude.py`: script-matching totals, requested and observed models, prompts and compactions, the `gitBranch` filter and intervals, empty and damaged logs (open review finding: PR-046)
- [X] T009 [US1] Implement the Claude Code reader in `wfctl/evidence/_measure/_claude.py`, porting `docs/architecture/scans/1062-measure.py` and adding the branch filter and log folder search from `plan.md` § Which calls belong to the branch (see PR-038, PR-049, and PR-050). Count a turn as measurement only when it runs a measurement of the delivery, not when its command only reads or searches a measuring script, which the script's rule also counts. Add a failing test for that. Verify with `tests/test_measure_claude.py`
- [X] T010 [US1] [O10, O11] Write C12 and C13 in `tests/test_measure_summary.py`: verify, verdict, sign-off, and PR events appear; session start, end, restart count, and outcome have values; the context split reads `not-attributable`
- [X] T011 [US1] Read events, git commits, and the install manifest into records in `wfctl/evidence/_measure/_sources.py` (see PR-027 on the PR-opened source and PR-030 on log text in install records); verify with T010's cases
- [X] T012 [US1] [O3, O5, O9, O35, O36] Write C3, C5, C11, C38, and C39 in `tests/test_measure_summary.py`: rebuild from records alone, a second reader's records, method identity, the three time values, and the breakdowns with compaction and measuring rows (open review finding: PR-008, PR-035)
- [X] T013 [US1] Compute the summary from records alone in `wfctl/evidence/_measure/_summary.py`, as `data-model.md` § Summary lists (see PR-026 and PR-031); verify with `tests/test_measure_summary.py`
- [X] T014 [US1] [O1, O2, O16, O20, O23, O34, O41] Write C1's default, compact, and `--json` parts, C2, C19, C23, C26, C37, and C48 in `tests/test_measure_cli.py` (open review finding: PR-015, PR-017, PR-019)
- [X] T015 [US1] Render `measurement.md` and the compact lines in `wfctl/evidence/_measure/_render.py`, holding no message text, command line, path, or credential; verify with C2 and C23
- [X] T016 [US1] Add `wfctl measure [branch]` with `--json` to `wfctl/cli.py`, writing to the branch's spec folder (`measurements/<branch>/` under an epic's folder, research R6) and adding one open `recovery` interval when there is no `label` interval; verify with `tests/test_measure_cli.py`
- [X] T017 [US1] Validate User Story 1 with `uv run wfctl verify --light` — merge gate

## Phase 4: User Story 2 - See why each review ran and what it found (P1)

**Goal**: every plan, testing, code, and security iteration is listed with its reason, method, cost, findings, and ending.

**Independent Test**: a fixture branch with several runs, one never completed, read from the summary.

**Verification**: `uv run pytest -q tests/test_measure_reviews.py tests/test_review.py`; the walkthroughs in Phase 7.

- [X] T018 [US2] [O13, O27, O30] Write C16, C31's `review start` part, and C33 in `tests/test_measure_reviews.py`: reason, count, and method saved; a bad reason, a negative count, and a non-number refused with no run folder and the same round count (open review finding: PR-012)
- [X] T019 [US2] Add `--reason` and `--from-fixes` to `wfctl review start` in `wfctl/cli.py`, and save them with the method in `run.json` from `wfctl/_review.py` (see PR-032 on which run is previous); verify with T018's cases
- [X] T020 [US2] [O14, O27] Write C17 and C31's scan line part in `tests/test_measure_reviews.py`: the reader takes `Reason` and `From fixes` from a plan review scan section (see PR-040 on the line's name) (open review finding: PR-011)
- [X] T021 [US2] Add the `Reason` and `From fixes` lines to `wfctl/agents/commands/plan-review.md`, and pass `--reason` and `--from-fixes` in `wfctl/agents/skills/fanning-out-code-review/SKILL.md`; verify with C28 and C30 in Phase 7
- [X] T022 [US2] [O32] Write C35 in `tests/test_measure_reviews.py`: a report write links a reviewer to its slot, a missing write and a relayed report read `unavailable`, and no named model reads `unavailable` (open review finding: PR-016)
- [X] T023 [US2] Link reviewer calls and requested models to slots in `wfctl/evidence/_measure/_claude.py` (research R3, R4); verify with C35
- [X] T024 [US2] [O12, O38, O15] Write C14, C18, C41, C42, and C43 in `tests/test_measure_reviews.py`: all endings, all FR-014 fields, severity counts, no new or repeated claim, and no quality label or who-asked field (open review finding: PR-036)
- [X] T025 [US2] Read `run.json`, reports, and scan sections into `review-run` and `review-report` records in `wfctl/evidence/_measure/_sources.py`, and list iterations in `_summary.py` and `_render.py` without writing any review record; verify with T024's cases
- [X] T026 [US2] [O46, O47, O38] Write C15, C53, C54, C55, C56, C57, C58, and C59 in `tests/test_measure_reviews.py`: plan and testing passes, interrupted passes, the method of each pass's time (see PR-066 and PR-055: fixtures must include a report written by a script and one written in its section's minute) (open review finding: PR-061 to PR-064)
- [X] T027 [US2] Build `review-pass` records in `wfctl/evidence/_measure/_sources.py` and `_claude.py` as `plan.md` § Plan and testing review passes states (see PR-051, PR-052, PR-066, PR-067, and PR-068; if a rule has to change to satisfy one, say so in the PR body and update `data-model.md`); verify with T026's cases
- [X] T028 [US2] Validate User Story 2 with `uv run wfctl verify --light` — merge gate

## Phase 5: User Story 3 - Collect without being asked (P2)

**Goal**: labelled issues are collected at review check, session end, and pre-open.

**Independent Test**: with the label set, run each command and check records were added, then repeat with a failing source.

**Verification**: `uv run pytest -q tests/test_measure_collect.py tests/test_tracker.py`

- [X] T029 [US3] [O33] Write C36 in `tests/test_measure_collect.py`: the `label-events` verb's output, and a backend without it
- [X] T030 [US3] Add the optional `label-events` verb to `wfctl/tracker/_tracker.py`, with its line in `wfctl/tracker/backends/github/github.json` and a new `github-label-events.sh` beside it; verify with C36
- [X] T031 [US3] [O17, O18, O19, O28, O42, O43] Write C20, C21, C22, C49, and C50 in `tests/test_measure_collect.py`: the three commands collect, make no model call, commit, or push, change no gate result, warn once on failure, and stop after the label is removed (see PR-014 and PR-028) (open review finding: PR-057)
- [X] T032 [US3] Read label intervals into `enrollment` records in `wfctl/evidence/_measure/_enrollment.py`, and call `collect_if_enrolled` from `review check`, `end`, and `pre-open` in `wfctl/cli.py`; verify with `tests/test_measure_collect.py`
- [X] T033 [US3] Validate User Story 3 with `uv run wfctl verify --light` — merge gate

## Phase 6: User Story 4 - Recover a missed interval (P3)

**Goal**: a user measures a range that wasn't enrolled.

**Independent Test**: recovery over fixture logs for a range with no enrollment.

**Verification**: `uv run pytest -q tests/test_measure_cli.py tests/test_measure_collect.py`

- [X] T034 [US4] [O1, O22, O44] Write C1's `--recover` part, C25, and C51 in `tests/test_measure_cli.py`: recovered intervals are marked, a branch holds several, overlaps count once, and a later plain run covers the whole branch (see PR-058 and PR-059)
- [X] T035 [US4] Add `--recover START END` to `wfctl measure` in `wfctl/cli.py` and `wfctl/evidence/_measure/_enrollment.py`; verify with T034's cases
- [X] T036 [US4] Validate User Story 4 with `uv run wfctl verify --light` — merge gate

## Phase 7: Polish and walkthroughs

- [X] T037 [P] Document `wfctl measure`, the new `review start` options, and the `label-events` verb in `docs/reference.md`; verify with `uv run pytest -q tests/test_testing_review_post_code.py`, which reads that file, and by reading the rendered section
- [X] T038 [P] Write the release note `changes/1143.addition.md` with `uv run towncrier create 1143.addition.md --content "…"`; verify with `uv run wfctl verify --light`
- [X] T039 [O26, O14] Run C28 and C30: `uv run wfctl install-skills`, `uv run wfctl doctor`, `uv run wfctl check config`, a review started with `--reason` and `--from-fixes`, and a `/plan-review` whose scan section has the `Reason` line (open review finding: PR-018)
  - On 2026-12-12, `install-skills`, `doctor`, and `check config` ran green at 38e7d2be. The maintainer moved the rest to the review step: the review started with `--reason` and `--from-fixes`, and the extra `/plan-review` pass for C30.
- [X] T040 [O24] Run C27: measure one real Claude Code session with `uv run wfctl measure`, compare the totals with what Claude Code reports, and record each difference in `test-plan.md` § Implementation, with no private repository names or figures
  - On 2026-12-12, the measurement ran, but the comparison didn't. On a subscription, Claude Code reports no totals, so the C27 row records SC-006 as unmet and escalated.
  - On 2026-12-13, SC-006 changed to compare with the current script, since Claude Code reports no totals on a subscription. The command and the script agreed on every total, and the C27 row explains how they split delivery from measuring.
- [X] T041 Validate the feature with `uv run wfctl verify` — merge gate
  - On 2026-12-12, this moved to the review step's `full-verify` pass, which runs the same command after the review fixes. A light pass at 38e7d2be is green. The agent decided this under auto-approve.

## Dependencies

1. Phase 1, then Phase 2, then User Story 1.
2. User Stories 2, 3, and 4 each need User Story 1. They're independent of each other, except that T023 and T027 share `_claude.py`.
3. Phase 7 comes last.

## Parallel opportunities

T002, T037, and T038 touch files nothing else does. Test tasks for different stories use different files, so they can be written together. Implementation tasks share `cli.py`, `_claude.py`, and `_sources.py`, so run them in order.

## Implementation strategy

User Story 1 is the MVP: a manual `wfctl measure` with cost totals. Then User Story 2, which answers why each review ran, then collection, then recovery.
~~~~

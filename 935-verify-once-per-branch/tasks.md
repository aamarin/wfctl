---
description: 'Task list for #935, run the full test suite once per branch'
---

# Tasks: Run the full test suite once per branch

**Input**: Design documents in this folder: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/cli.md`, and `quickstart.md`
**Prerequisites**: `plan.md` and `spec.md`. The design records are `docs/architecture/design/935-verify-kinds-in-separate-records.md` and `docs/architecture/design/935-light-list-matches-test-names.md`.

**Tests**: The repository's `testing-policy` record asks for a failing test committed before the code that makes it pass. So every story's test tasks come first, and each implementation task names the test that verifies it. Tests that touch console output pin `NO_COLOR`, and test names are sentences.

**Organization**: Tasks are grouped by user story. The whole feature ships as one PR on `935-verify-once-per-branch`, and each phase is one or two commits.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 to US5)

## Path Conventions

Single project: `wfctl/` and `tests/` at the repository root, plus `.github/scripts/`.

## Phase 1: Setup

**Purpose**: Confirm the baseline before any change.

- [x] T001 Run `uv run pytest -q tests/test_guard_entry.py tests/test_verify.py tests/test_status_facts.py tests/test_timings.py tests/test_shape.py tests/test_pipeline_commands.py tests/test_pipeline_needs_person.py tests/test_change_config.py` and record which tests fail before any change, since three tests in `tests/test_guard_entry.py` failed on `main` on 2026-12-01; verify by keeping the list of failures to compare against at T046.
- [x] T002 Create `changes/935.addition.md` with `uv run towncrier create 935.addition.md --content "…"`, saying in one sentence what a wfctl user notices; verify with `uv run python .github/scripts/check_release_note.py`.

---

## Phase 2: Foundational (blocking prerequisites)

**Purpose**: The light list loader and the second record file, which every story reads (`research.md` R3, R8).

- [x] T003 [P] Write failing tests in `tests/test_verify.py` for `load_light_config`: missing key returns `(None, [])`, `[]` returns `([], [])`, a valid list returns it, and a string entry, an empty entry, or a non-list value returns `None` with a problem naming `'verify_light'`. Verify by running them and watching them fail.
- [x] T004 [P] Write failing tests in `tests/test_verify.py` for the light record: `LIGHT_RECORD_NAME == "verify-light.json"`, `load_light_record` and `write_light_record` round-trip the same seven fields as `verify.json`, and a light record missing a field loads as `None`. Verify by running them and watching them fail.
- [x] T005 Add `load_light_config(repo_root) -> tuple[list[list[str]] | None, list[str]]`, `LIGHT_RECORD_NAME`, `light_record_path`, `load_light_record`, and `write_light_record` to `wfctl/_verify.py`, sharing the entry shape check with `load_config` rather than copying it; verify with the T003 and T004 tests.
- [x] T006 Write failing tests in `tests/test_verify.py` for `perform(..., light=False)`: the `verify` event now carries `kind: "full"`, and the record, output, and exit code are otherwise unchanged. Verify by running them and watching them fail.
- [x] T007 Give `perform` in `wfctl/_verify.py` a keyword `light: bool = False`, and write `kind` into the `verify` event; verify with the T006 tests and the rest of `tests/test_verify.py`.

**Checkpoint**: `uv run pytest -q tests/test_verify.py` passes, and nothing a user sees has changed.

---

## Phase 3: User Story 4 - A repository chooses whether to run light (Priority: P2)

**Goal**: The `verify_light` key is validated, the notice prints where it should, and `--light` handles a missing or empty key (FR-001, FR-002, FR-014, FR-015).

**Independent Test**: In a repository with no `verify_light` key, `wfctl verify` and `wfctl check config` both print the notice. With `"verify_light": []`, neither does, and `wfctl verify --light` runs the full list.

**Verification**: `tests/test_verify.py`, `tests/test_change_config.py`, and `uv run wfctl check config` on this repository.

This phase comes before US1 because it needs no change to what the pipeline reads (`plan.md` § Delivery order).

### Tests for User Story 4

- [x] T008 [P] [US4] Write failing CLI tests in `tests/test_verify.py` for `wfctl verify --light` with no `verify_light` key: it prints the notice from `contracts/cli.md`, writes neither record, appends no event, and exits 1. Add the same three checks for a malformed `verify_light`, which prints each problem as `✗ wfctl.json: 'verify_light' …` in place of the notice. Verify by running them and watching them fail.
- [x] T009 [P] [US4] Write failing CLI tests in `tests/test_verify.py` for `wfctl verify --light` with `"verify_light": []`: it prints `ℹ wfctl.json sets verify_light to [], so this repository runs the full list every round.`, runs the `verify` list, writes `verify.json`, writes no `verify-light.json`, and appends an event with `kind: "full"`. Verify by running them and watching them fail.
- [x] T010 [P] [US4] Write failing CLI tests in `tests/test_verify.py` for `wfctl verify`: the notice prints after the verdict only when `verify` is a valid non-empty list and `verify_light` is missing, a malformed `verify_light` prints its problems in its place, and the exit code doesn't change in any of those cases. Verify by running them and watching them fail.
- [x] T011 [P] [US4] Write failing tests in `tests/test_change_config.py` for `wfctl check config`: the notice as an `ℹ` line with exit 0 when the key is missing and `verify` is valid, nothing when `verify` is missing, a problem with exit 1 for a malformed `verify_light`, and a problem with exit 1 for `verify_light` declared with no `verify`. Verify by running them and watching them fail.
- [x] T012 [P] [US4] Write a failing test in `tests/test_verify.py` that `wfctl doctor` prints no part of the notice in a repository with no `verify_light`. Verify by running it and watching it fail, or, if it passes already, keep it as a guard and say so in the commit body.

### Implementation for User Story 4

- [x] T013 [US4] Add a `--light` option to `verify_cmd` in `wfctl/cli.py`, and in `wfctl/_verify.py` make `perform(light=True)` refuse with the notice when the key is missing, refuse with the problems when it's malformed, and run the full list as a full run when it's `[]`; verify with T008 and T009.
- [x] T014 [US4] Add a `light_notice(repo_root) -> list[str]` helper in `wfctl/_verify.py` returning the notice's lines, the malformed problems, or nothing, by the rules in `research.md` R9, and print it from `perform` after the verdict; verify with T010.
- [x] T015 [US4] Make `check_config_cmd` in `wfctl/cli.py` print `light_notice`'s notice as `ℹ` and add the malformed-list and no-`verify` problems to its problem list; verify with T011 and T012.

**Checkpoint**: `uv run pytest -q tests/test_verify.py tests/test_change_config.py` passes.

---

## Phase 4: User Story 1 - A light run after each review fix (Priority: P1) 🎯 MVP

**Goal**: `wfctl verify --light` records a light pass, a light or full pass at HEAD finishes `implement`, and status names `wfctl verify --light` when no pass is at HEAD (FR-003, FR-004, FR-006, FR-008, FR-012, FR-013).

**Independent Test**: In a repository with `verify_light` declared, commit a change, run `wfctl verify --light`, and read `wfctl status`. The definition of done reads `met` with `light pass at <sha>; no full pass at HEAD`.

**Verification**: `tests/test_verify_light_records.py`, `tests/test_status_facts.py`, `tests/test_verify.py`.

### Tests for User Story 1

- [x] T016 [P] [US1] Write failing CLI tests in `tests/test_verify.py` for `wfctl verify --light` with a non-empty list: it runs only the light list, writes `verify-light.json` with the HEAD sha and the light list as `command`, leaves `verify.json` untouched, appends an event with `kind: "light"`, and prints `✓ verified (light) — N of N passed at <sha>` or `✗ failed (light) — F of N at <sha>` with exit 0 or 1. Add one test that a tree that moves during the light run prints `✗ inconclusive — the tree changed while verifying; re-run`, exits 1, and leaves no light pass. Verify by running them and watching them fail.
- [x] T017 [P] [US1] Create `tests/test_verify_light_records.py` with failing tests for `verification_block`, one per row of the table in `data-model.md` § `verification_block` with a light list in use, plus: a full pass at HEAD wins over a failed light record, a light record whose `command` differs from `verify_light` counts as absent, and a repository with no usable light list gets today's reasons unchanged. Verify by running them and watching them fail.
- [x] T018 [P] [US1] Add failing tests to `tests/test_status_facts.py` for the definition of done fact: `full pass at <sha>` with a full pass, `light pass at <sha>; no full pass at HEAD` with only a light pass, `unmet` with `light pass needed at <sha> — run \`wfctl verify --light\`` with no pass, and today's text in a repository with no light list. Verify by running them and watching them fail.
- [x] T019 [P] [US1] Add failing tests to `tests/test_verify_light_records.py` that a held `implement` with no open task routes to `wfctl verify --light` with `auto: false` when a light list is in use, and to `wfctl verify` when it isn't. Verify by running them and watching them fail.

### Implementation for User Story 1

- [x] T020 [US1] Make `perform(light=True)` with a non-empty list run `verify_light`, write the light record, and print the `(light)` lines in `wfctl/_verify.py`; verify with T016.
- [x] T021 [US1] In `wfctl/_evidence.py`, move today's record checks into `_record_block(record, commands, sha, dirty)`, then rewrite `verification_block` to follow `research.md` R2's ordered list when a light list is in use and today's path otherwise; verify with T017 and the existing `tests/test_verify.py` and `tests/test_status_facts.py`.
- [x] T022 [US1] Add `light_declared: bool = False` to `Evidence` in `wfctl/_evidence.py`, set it in `build_evidence`, and update `fact_definition_of_done` to name the kind of pass, reading only the config and the two records (`research.md` R7); verify with T018.
- [x] T023 [US1] Give `next_step_content` in `wfctl/_pipeline.py` a `verify_command` keyword defaulting to `"wfctl verify"`, return it from the held-`implement` branch, and have `build_report` pass `"wfctl verify --light"` when `ev.light_declared`; verify with T019 and `tests/test_pipeline_commands.py`.

**Checkpoint**: `uv run pytest -q tests/test_verify.py tests/test_verify_light_records.py tests/test_status_facts.py tests/test_pipeline_commands.py` passes. Story 1 works on its own: a light pass finishes `implement`.

---

## Phase 5: User Story 2 - One full run before the PR opens (Priority: P1)

**Goal**: A `full-verify` substep under `review` asks for one full run through `/full-verify`, a later light run leaves the full pass in place, and `check-body` reports a branch with only a light pass (FR-007, FR-011, FR-012).

**Independent Test**: On a branch whose review groups have all reviewed HEAD, run a light pass and read `wfctl status`. It shows `full-verify` current and names `/full-verify`. Run the full list, then the light list again. The full pass is still reported.

**Verification**: `tests/test_full_verify_pass.py`, `tests/test_shape.py`, `tests/test_pipeline_commands.py`, `tests/test_pipeline_needs_person.py`.

### Tests for User Story 2

- [x] T024 [P] [US2] Create `tests/test_full_verify_pass.py` with failing tests for the `full-verify` reader, one per row of `data-model.md` § The `full-verify` substep except the open-PR row. Assert every reading carries its text in `display` and `reason` is `None`. Verify by running them and watching them fail.
- [x] T025 [P] [US2] Add failing tests to `tests/test_full_verify_pass.py` for the pipeline: `full-verify` reads `pending` until `review`'s own reading is done, then `review` rolls up to `in_progress`, `next_command` is `/full-verify` with `auto: true`, and no warning is raised for a `done` reading. Verify by running them and watching them fail.
- [x] T026 [P] [US2] Add a failing test to `tests/test_full_verify_pass.py` for SC-004: a full pass, then a light pass at the same HEAD, and `full-verify` still reads `done` with `full pass at <sha>`. Verify by running it and watching it fail.
- [x] T027 [P] [US2] Add failing tests to `tests/test_shape.py` for `check-body`'s `verification:` finding, following rules 1, 2, and 4 in `contracts/cli.md` § `wfctl check-body`, with a fake tracker that reports no open PR. Verify by running them and watching them fail.
- [x] T028 [P] [US2] Update the expected tables in `tests/test_pipeline_commands.py` and `tests/test_pipeline_needs_person.py` to carry `review.full-verify` with `/full-verify`. Verify by running them and watching them fail.

### Implementation for User Story 2

- [x] T029 [US2] Add `full_verification_block(repo_root)` to `wfctl/_evidence.py`, reading only `verify.json` through `_record_block`; verify with the T024 cases that need no light record.
- [x] T030 [US2] Add `full_verification` and `light_at_head` to `Evidence`, fill them in `build_evidence` once `review` reads done, and add the `full_verify(ev) -> Assessment` reader that follows `research.md` R4, with `open_pr` defaulting to `False` until Phase 6, in `wfctl/_evidence.py`; verify with T024 and T026.
- [x] T031 [US2] Add `SubStep("full-verify", "/full-verify", _AUTOMATIC, _evidence.full_verify)` to `_STEPS["review"]` in `wfctl/_pipeline.py`, with a comment saying why the substep sits under `review`; verify with T025 and T028.
- [x] T032 [US2] Write `wfctl/agents/commands/full-verify.md`, modeled on `store-specs.md`: it runs `wfctl verify`, reports the verdict, says that a failure is fixed and committed and then goes back through `wfctl verify --light` and the review groups, and hands back to `speckit-orchestrate`; verify with `tests/test_pipeline_commands.py` and by reading it through `uv run wfctl install-skills`.
- [x] T033 [US2] Change `_verification_finding` in `wfctl/cli.py` to read `full_verification_block`, and add the light-only finding text from `contracts/cli.md`; verify with T027.

**Checkpoint**: `uv run pytest -q tests/test_full_verify_pass.py tests/test_shape.py tests/test_pipeline_commands.py tests/test_pipeline_needs_person.py tests/test_pipeline_payload_snapshot.py` passes. If the snapshot test fails because a case reaches a finished review, regenerate `tests/pipeline_payload_snapshot.json` and say why in the commit body.

---

## Phase 6: User Story 3 - No local full run once the PR is open (Priority: P2)

**Goal**: With an open PR, a light pass at HEAD finishes `full-verify`, and the tracker is asked only when its answer can change something (FR-009, FR-010, FR-010a).

**Independent Test**: On a branch with an open PR, commit a fix, run the light list, and read `wfctl status`. The `full-verify` row reads done and says CI runs the full suite on the open PR.

**Verification**: `tests/test_full_verify_pass.py`, `tests/test_shape.py`.

### Tests for User Story 3

- [x] T034 [P] [US3] Add failing tests to `tests/test_full_verify_pass.py` with a fake tracker reader: an open PR with a light pass reads `done` with `light pass at <sha>; CI runs the full suite on the open PR`, and an open PR with a failed or inconclusive full record at HEAD still reads `in_progress`. Verify by running them and watching them fail.
- [x] T035 [P] [US3] Add failing tests to `tests/test_full_verify_pass.py` that the tracker is called only when `review` reads done, a light pass is at HEAD, and no full run happened at HEAD, and that each of the codes `none`, `no-tracker`, `unsupported`, `failed`, `timeout`, and `bad-config` reads as no open PR. Verify by running them and watching them fail.
- [x] T036 [P] [US3] Add failing tests to `tests/test_shape.py` for `check-body` rule 3: an open PR clears the light-only finding, and a failed full record at HEAD is reported without calling the tracker. Verify by running them and watching them fail.

### Implementation for User Story 3

- [x] T037 [US3] Add `open_pr: bool = False` to `Evidence`, and in `build_evidence` call `tracker.read_text(repo_root, "changes", "branch", {"branch": branch})` under the conditions in `research.md` R5, through a function the tests can replace, in `wfctl/_evidence.py`; verify with T034 and T035.
- [x] T038 [US3] Make `_verification_finding` in `wfctl/cli.py` ask the tracker in the rule 3 case only; verify with T036.

**Checkpoint**: `uv run pytest -q tests/test_full_verify_pass.py tests/test_shape.py` passes.

---

## Phase 7: Timings and the event kind (FR-005, FR-016)

**Goal**: `wfctl timings` reports light and full runs apart, and an old event reads as full. This belongs to no single story, so it carries no story label.

**Verification**: `tests/test_timings.py`.

- [x] T039 [P] Add failing tests to `tests/test_timings.py`: events with `kind: "light"` count only under `Verify (light)`, events with `kind: "full"` or no `kind` count under `Verify (full)`, and the light block is left out when the window holds no light run. Verify by running them and watching them fail.
- [x] T040 Split `collect` and the report in `wfctl/evidence/_timings.py` by kind, as `research.md` R10 says; verify with T039 and the rest of `tests/test_timings.py`.

---

## Phase 8: User Story 5 - wfctl's own light list picks tests by file name (Priority: P3)

**Goal**: This repository declares `verify_light`, and `changed_tests.py` picks tests by the five rules in `design/935-light-list-matches-test-names` (FR-018).

**Independent Test**: On a branch that changes only one skill's `SKILL.md`, `python .github/scripts/changed_tests.py --dry-run` lists only that skill's test files.

**Verification**: `tests/test_changed_tests.py`, `uv run wfctl check config`, and SC-002 measured on this branch.

### Tests for User Story 5

- [x] T041 [P] [US5] Create `tests/test_changed_tests.py` with failing tests that build a scratch git repository and run the script with `--dry-run --base <ref>`, one test per acceptance scenario in Story 5: a skill file selects `tests/test_<skill>*.py` with dashes turned to underscores, `wfctl/<path>/_<name>.py` (such as `wfctl/evidence/_timings.py`), `wfctl/_<name>.py`, and `wfctl/<name>.py` select `tests/test_<name>.py` and `tests/test_<name>_*.py`, a test file selects itself, `tests/conftest.py`, `pyproject.toml`, or `uv.lock` selects `whole suite`, and a docs-only change prints `no tests match the change`. Add one test that a deleted test file is left out. Verify by running them and watching them fail.

### Implementation for User Story 5

- [x] T042 [US5] Write `.github/scripts/changed_tests.py` as `research.md` R11 describes, annotated so `uv run mypy` checks it; verify with T041 and `uv run mypy`.
- [x] T043 [US5] Add the `verify_light` list from `research.md` R11 to `wfctl.json`; verify with `uv run wfctl check config` printing no notice and no problem.

---

## Phase 9: Polish and cross-cutting concerns

**Purpose**: The skill text (FR-017), the install check, and the definition of done.

- [x] T044 [P] Update step 9c in `wfctl/agents/commands/speckit.implement.md` to say it replaces the skill's step 9c and runs `wfctl verify --light`, then `wfctl verify` when that command refuses for a missing light list, and add `Bash(wfctl verify*)` coverage if the allowed-tools line needs it; verify by reading it after `uv run wfctl install-skills --agent claude`.
- [x] T045 [P] Update `wfctl/agents/skills/pre-open/SKILL.md` (the order after a fix that commits), `wfctl/agents/skills/opening-a-change/SKILL.md` (the `verification:` finding text and the full-pass rule), and `wfctl/agents/skills/fanning-out-code-review/SKILL.md` (a reviewer runs neither `wfctl verify` nor `wfctl verify --light`), each in the repository's writing style; verify with `uv run pytest -q tests/test_install_skills.py` and by reading each after `uv run wfctl install-skills`.
- [x] T046 Run `uv run pytest -q` in the background, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, and compare any failure with the T001 list; verify that every new failure is fixed and that every failure left is one T001 recorded.
- [x] T047 Run `uv run wfctl install-skills --prune --yes`, `uv run wfctl install-skills --agent claude --prune --yes`, `uv run wfctl doctor`, and `uv run wfctl check config`; verify each exits 0.
- [x] T048 Run `uv run wfctl verify --light` on this branch and time it; verify it finishes in under a minute after a skill-text change (SC-002), and read `uv run wfctl status` for the `light pass at <sha>; no full pass at HEAD` line.
- [x] T049 Run steps 4 to 7 of `quickstart.md` on this branch: two review rounds that each commit a fix and run the light list after it, then a last round that finds nothing and one `/full-verify`; verify that the branch's `verify` events in `events.jsonl` and `uv run wfctl timings` show exactly one full run (SC-001).
  - This branch can't show it, since PR #940 opened before review finished, so the open PR's CI ran the full suite and the log has two light runs and no full run. `tests/test_full_verify_pass.py` covers the case with no open PR.

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1) has no dependencies.
- Foundational (Phase 2) depends on Setup and blocks every story.
- US4 (Phase 3) depends on Phase 2.
- US1 (Phase 4) depends on Phase 2, and runs after US4 because both edit `perform` and `verify_cmd`.
- US2 (Phase 5) depends on US1, since `full_verify` and `_record_block` build on T021 and T022.
- US3 (Phase 6) depends on US2.
- Timings (Phase 7) depends only on Phase 2 and can run any time after it.
- US5 (Phase 8) depends on Phase 2 for the key and on US4 for `check config`, and its script has no dependency.
- Polish (Phase 9) depends on every phase.

### User Story Dependencies

- US4 stands alone once Phase 2 is done.
- US1 builds on US4's `--light` option (T013), which T016's tests call.
- US2 needs US1's verdict functions.
- US3 needs US2's reader.
- US5's script stands alone, and its `wfctl.json` change needs US4's validation.

### Within Each User Story

- Tests are written and seen failing before the code.
- `_verify.py` changes come before `_evidence.py` changes, and both come before `_pipeline.py` and `cli.py`.
- Commit at each checkpoint.

### Parallel Opportunities

- T003 and T004 touch different functions in one file, and can be drafted together.
- Every test task marked [P] in a phase can be written together.
- T039 to T040 (timings) and T041 to T042 (the script) can run beside US1 to US3.
- T044 and T045 touch different files.

---

## Logical PR Boundaries

One PR carries the whole feature, since the light run is only safe once the full-run substep exists. Inside it, the commits follow the phases:

1. Phase 2 with US4: the key, the loader, `--light`, and the notice.
2. US1: the light record finishes `implement`.
3. US2 and US3: the `full-verify` substep, `/full-verify`, and `check-body`.
4. Timings.
5. US5: `changed_tests.py` and this repository's `verify_light`.
6. The skill text.

---

## Parallel Example: User Story 2

```bash
# Write the failing tests together:
Task: "T024 full-verify reader tests in tests/test_full_verify_pass.py"
Task: "T027 check-body finding tests in tests/test_shape.py"
Task: "T028 expected tables in tests/test_pipeline_commands.py and tests/test_pipeline_needs_person.py"
```

---

## Implementation Strategy

### MVP First

US4 and US1 together are the smallest useful slice. A repository can declare a light list, and a review fix needs only a light run. On their own they would let a branch reach the PR with no full run, so they don't ship without US2.

### Incremental Delivery

1. Phase 2 and US4: nothing a user relies on changes, and the notice appears.
2. US1 and US2: light runs between rounds, and one full run before the PR.
3. US3: no local full run once the PR is open.
4. Timings and US5: this repository uses the feature itself.

---

## Notes

- `tests/conftest.py` stays untouched (#936).
- `speckit-implement/SKILL.md` stays untouched (`vendor-upstream-skills`).
- Rebase onto `main` once #924 merges, since it edits `pre-open`, `opening-a-change`, and the implement wrapper.

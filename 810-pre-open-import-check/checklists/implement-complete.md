Implementation complete: 2026-12-04

## Tasks at completion

~~~~markdown
# Tasks: The pre-open step runs the import check

**Input**: Design documents from `specs/810-pre-open-import-check/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/pre-open-output.md, quickstart.md, test-plan.md

**Tests**: required. Each test task carries the test plan's obligation IDs, and each is written and seen failing before the code that makes it pass (`testing-policy`).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependencies)
- **[Story]**: the user story the task belongs to

## Path Conventions

Source under `wfctl/`, tests under `tests/`, release notes under `changes/`, at the repository root.

## Phase 1: Setup

- [x] T001 Add the release note `changes/810.addition.md` with `uv run towncrier create 810.addition.md --content "…"`, saying that `wfctl pre-open` now runs the trunk's import check and lists a forbidden import to fix and an unapproved widening for a person. Verify: `uv run wfctl verify --light` passes the release note check.

## Phase 2: Foundational

**Purpose**: the module, the shared path, and the fixture every story's tests use.

- [x] T002 [O10] Write the failing test in `tests/test_pre_open.py` (C9): `wfctl._review_notes` has no `_CHECK` attribute, and the literal `.github/scripts/check_imports.py` appears in exactly one `.py` file under `wfctl/`.
- [x] T003 [O11] Write the failing test in `tests/test_guard_entry.py` (C10): a fresh interpreter imports `wfctl.evidence._pre_open`, and the only `wfctl` modules in `sys.modules` are the package `__init__` files, `wfctl.evidence._pre_open`, `wfctl.evidence._import_check`, and `wfctl._record_gate`, and neither `typer` nor `rich` is loaded.
- [x] T004 Create `wfctl/evidence/_import_check.py` with a module docstring, top-level imports from the standard library only, `IMPORT_CHECK_SCRIPT = ".github/scripts/check_imports.py"`, `SCRIPT_TIMEOUT = 60`, a `_shown(text)` escape copied from the script's own `_shown`, and a `_trunk_script(session, trunk) -> str | None` helper that runs `git ls-tree <trunk> -- <path>` and returns `None` on empty output, else the `git show <trunk>:<path>` text (research R1). Import `Problem` inside functions only, since `_pre_open` imports this module before `Problem` exists. Verify: T003 passes once T006 lands.
- [x] T005 Add `IMPORT_CHECK_SCRIPT` to the lazy exports in `wfctl/evidence/__init__.py` (the `TYPE_CHECKING` block and `_LAZY`), and in `wfctl/_review_notes.py` delete `_CHECK` and read `IMPORT_CHECK_SCRIPT` from `wfctl.evidence` inside `run_approve_imports`. Verify: T002 passes, and `uv run pytest tests/test_review_notes.py -q` passes unchanged (C14, [O16]).
- [x] T006 Add a `_run_script(repo_root, script_text, *args) -> subprocess.CompletedProcess[str]` helper to `wfctl/evidence/_import_check.py` that writes the text to `check_imports.py` in a `tempfile.TemporaryDirectory` and runs `[sys.executable, "-I", copy, *args]` with `cwd=repo_root`, `capture_output=True`, `text=True`, `timeout=SCRIPT_TIMEOUT`, reading `SCRIPT_TIMEOUT` from the module at call time so T018 can lower it (research R2). Verify: exercised by every story test.
- [x] T007 Add a fixture to `tests/test_pre_open.py`, `trunk_check`, that commits the real `.github/scripts/check_imports.py`, the real `docs/architecture/domain/wfctl.md`, an empty `.github/scripts/check_imports.baseline`, and a `.github/workflows/review.yml` to the `repos` fixture's `main`, pushes it, and rebases `604-x` onto it, the way `imports_repo` in `tests/test_review_notes.py` does. Add a `stub_check(repos, source)` helper that commits a given script text as the trunk's copy instead. Verify: used by T008 onward.

**Checkpoint**: the module exists and is stdlib-only; the path lives in one place.

## Phase 3: User Story 1 - A review fix that breaks the Context Map is found (Priority: P1) 🎯 MVP

**Goal**: an import through another context's module is a problem to fix.

**Independent Test**: on the `trunk_check` fixture, a branch that imports through a module gets `✗ to fix` with the script's output and exit 1.

**Verification**: T008, T009, and T010 pass; `uv run pytest tests/test_pre_open.py -q`.

### Tests for User Story 1

- [x] T008 [P] [US1] [O1, O12, O18] Write the failing test in `tests/test_pre_open.py` (C1): on `trunk_check`, the branch adds `wfctl/evidence/_bad.py` importing `wfctl.session._restart`, commits it, and `wfctl pre-open` exits 1; the output starts `✗ to fix\n  import check: an import breaks the Context Map\n`, the next lines are what the trunk's script prints for the same tree, indented, and the result holds one problem with check `import-rules`, kind `fix`, subject `import-rules`. Fixing the import and committing gives the `✓` line.
- [x] T009 [P] [US1] [O7] Write the failing test in `tests/test_pre_open.py` (C7): on `trunk_check`, the branch edits its own `.github/scripts/check_imports.py` so `violations` returns `[]`, and adds the forbidden import from T008; `wfctl pre-open` reports the `import-rules` problem and an `import-approval` problem listing `changed .github/scripts/check_imports.py`.

### Implementation for User Story 1

- [x] T010 [US1] Implement `import_rules(session, branch, sha, trunk) -> list[Problem]` in `wfctl/evidence/_import_check.py`: `None` from `_trunk_script` finds nothing; exit 0 finds nothing; exit 1 returns one `Problem("import-rules", "fix", "import-rules", ("import check: an import breaks the Context Map", *stdout lines indented two spaces))`; any other exit, or `subprocess.TimeoutExpired`, raises `RuntimeError("import-rules: <stdout or stderr, escaped>")`. Add `("import-rules", import_rules)` to `CHECKS` in `wfctl/evidence/_pre_open.py` after the two record checks. Verify: T008 passes.

**Checkpoint**: issue #810's Done when holds.

## Phase 4: User Story 2 - A widening nobody approved needs a person (Priority: P1)

**Goal**: an unapproved widening is a problem that needs a person; an approved one finds nothing.

**Independent Test**: on `trunk_check`, a branch that adds `wfctl/_new.py` and `_new.py evidence` in the baseline exits 1 attended and 0 under auto-approve.

**Verification**: T011 - T016 pass; `uv run pytest tests/test_pre_open.py -q`.

### Tests for User Story 2

- [x] T011 [P] [US2] [O2, O8, O12, O18] Write the failing test in `tests/test_pre_open.py` (C2): on `trunk_check`, the branch adds an empty `wfctl/_new.py` and the baseline line `_new.py evidence`; attended, `wfctl pre-open` prints exactly the contract's "auto-approve off" block and exits 1; with `grant_auto_approve`, it prints the auto-approve block, exits 0, and `assess()` reads `done` with `1 for the PR body`.
- [x] T012 [P] [US2] [O3, O12] Write the failing test in `tests/test_pre_open.py` (C3): the C2 branch with an approval note on HEAD for its digest, written with the helper `tests/test_review_notes.py` uses, and `wfctl pre-open` prints the `✓` line.
- [x] T013 [P] [US2] [O15] Write the failing test in `tests/test_pre_open.py` (C13): with the C2 result under auto-approve, `wfctl check-body` on a body without `approve-imports` reports `pre-open: the body doesn't mention approve-imports, which needs a person`, and a body that names it gets no pre-open finding.
- [x] T014 [P] [US2] [O18] Write the failing test in `tests/test_pre_open.py` (C17): a stub `--json` pass listing two additions gives a problem whose first line says `adds 2 lines` and `approved them`, and whose keep and drop lines say `them`.
- [x] T015 [P] [US2] [O19] Write the failing test in `tests/test_pre_open.py` (C18): a stub `--json` pass lists an addition containing `\x1b`, and the problem's line shows it as the four characters `\x1b`.

### Implementation for User Story 2

- [x] T016 [US2] Implement `import_approval(session, branch, sha, trunk) -> list[Problem]` in `wfctl/evidence/_import_check.py`: `None` from `_trunk_script` finds nothing; run `--approvals --base <trunk> --json`; a non-zero exit, a timeout, or output that isn't a JSON object with a list `additions` raises `RuntimeError("import-approval: …")`; an empty list finds nothing; otherwise run `--approvals --base <trunk>`, where exit 0 finds nothing, exit 1 returns one `Problem("import-approval", "person", "approve-imports", lines)` with the lines from research R5, and any other exit or a timeout raises. Add `("import-approval", import_approval)` to `CHECKS` after `import-rules`. Verify: T009, T011, T012, T013, T014, T015 pass.

## Phase 5: User Story 3 - A failure to run is an error (Priority: P2)

**Goal**: a failure never asks for an approval.

**Independent Test**: a stub whose `--json` pass exits 1 makes `wfctl pre-open` report that the checks couldn't finish.

**Verification**: T017 - T018 pass, and the existing `test_a_check_that_cannot_finish_records_its_error` still passes.

- [x] T017 [P] [US3] [O5] Write the test in `tests/test_pre_open.py` (C5): a stub script whose `--json` pass prints `✗ boom` and exits 1; the result's `error` starts with `import-approval: ` and contains `✗ boom`, `problems` is empty, and `wfctl pre-open` prints `✗ the pre-open checks couldn't finish: import-approval: ✗ boom`. Verify: passes against T016.
- [x] T018 [P] [US3] [O6] Write the tests in `tests/test_pre_open.py` (C6, C15): a stub that exits 2 in the rule mode records an error starting `import-rules: `; a stub that exits 2 in the plain approval mode after a valid `--json` records `import-approval: `; a stub whose `--json` pass prints `not json` records `import-approval: `; and with `SCRIPT_TIMEOUT` monkeypatched to 1, a stub that sleeps 5 seconds records an error naming its check. Verify: passes against T010 and T016.

## Phase 6: User Story 4 - A repository without the import check sees no change (Priority: P3)

**Goal**: no script on the trunk, nothing found.

**Independent Test**: the `repos` fixture without `trunk_check` prints `✓ pre-open: nothing found`.

**Verification**: T019 and T020 pass.

- [x] T019 [P] [US4] [O4] Write the test in `tests/test_pre_open.py` (C4): on the plain `repos` fixture, `wfctl pre-open` prints the `✓` line and the result's `checks` contains `import-rules` and `import-approval`. Verify: passes against T010 and T016.
- [x] T020 [US4] [O17] In `tests/test_pre_open.py::test_a_proposed_record_under_auto_approve_goes_in_the_pr_body`, change the `checks` assertion to the four names in `CHECKS` order (C16). Verify: fails before T016 and passes after.

## Phase 7: The trailer and the skill

**Goal**: one trailer for every person problem, and the skill says what to do with each import problem.

**Verification**: T021 - T024 pass, and C11's walkthrough is done.

- [x] T021 [O9] In `tests/test_pre_open.py::test_one_run_lists_a_contradiction_and_an_unaccepted_record`, change the expected trailer to `  ask the user about each one\n` (C8). Verify: fails before T023.
- [x] T022 [P] [O21] Write the failing test in `tests/test_pre_open.py` (C20): on `trunk_check`, a branch with a proposed record and the C2 widening, attended, prints both problems under one `⚠ needs a person` and exactly one `ask the user about each one` line.
- [x] T023 In `wfctl/cli.py` `_pre_open_report`, change `"  ask the user to accept or reject each one"` to `"  ask the user about each one"`. Verify: T021 and T022 pass.
- [x] T024 [O13] In `wfctl/agents/skills/pre-open/SKILL.md`, say in step 3 that an `import check` problem is fixed by moving the import into the importing context or importing the name from the package, then committing; and in step 4 that an `approve-imports` problem is kept only by the user running `wfctl arch approve-imports`, or dropped by reverting the widening. Verify: `uv run wfctl install-skills`, then read `.agents/skills/pre-open/SKILL.md` and check both checks and their actions are named (C11).

## Phase 8: Polish

- [x] T025 Run `uv run ruff check wfctl/ tests/` and `uv run mypy`, and fix what they report.
- [x] T026 Run `uv run wfctl verify --light`. Verify: green, including the branch's import check over `wfctl/evidence/_import_check.py`.
- [x] T027 [O16] Run `git diff main -- .github/scripts/check_imports.py .github/workflows/review.yml` and check it prints nothing (C14).
- [x] T028 [O20] Walk through `quickstart.md` steps 1 - 5 on this repository, including the timing in step 5 (C19), and revert every commit it makes.

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1 has no dependency.
- Phase 2 blocks every story: T004 and T006 build the module, T005 moves the path, T007 builds the fixture.
- Phase 3 (US1) and Phase 4 (US2) depend on Phase 2. US2's T016 needs `_run_script` from T006 and the fixture from T007, not US1's code.
- Phase 5 depends on T010 and T016.
- Phase 6 depends on T010 and T016.
- Phase 7 depends on T016 for T022.
- Phase 8 runs last.

### User Story Dependencies

- US1 and US2 are independent once Phase 2 is done. T009 shows both, so it passes only once both are implemented.
- US3 and US4 test the two checks' failure and absence paths.

### Within Each User Story

Tests first, seen failing, then the implementation task.

### Parallel Opportunities

T008, T009, T011 - T015 are separate tests in one file, so they can be written in one pass. T024 is independent of every code task.

## Logical PR Boundaries

One PR. The two checks, the trailer, and the skill ship together, since a check without the skill text sends the agent a problem the skill doesn't explain, and `pre-open-is-pipeline-step` adds the import check to the step as one item.

## Parallel Example: User Story 2

```text
Write T011, T012, T013, T014, T015 together in tests/test_pre_open.py, run them to see each fail, then implement T016.
```

## Implementation Strategy

### MVP First (User Story 1 Only)

Phases 1 - 3 meet issue #810's Done when on their own.

### Incremental Delivery

Then US2, which closes the gap nothing local covered, then the failure and absence paths, the trailer, and the skill.

### Parallel Team Strategy

Not needed; one agent works the tasks in order.

## Notes

- `wfctl/_pipeline.py` is not touched (#946 is editing it).
- `check_imports.py` is not touched; a change to it waits on `wfctl arch approve-imports`.
~~~~

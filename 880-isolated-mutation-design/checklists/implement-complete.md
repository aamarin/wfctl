Implementation complete: 2026-12-06

## Tasks at completion

~~~~markdown
---
description: 'Task list for isolated fault and probe runs'
---

# Tasks: Isolated fault and probe runs

**Input**: Design documents from `/home/pfms/wfctl-specs/880-isolated-mutation-design/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, quickstart.md, test-plan.md

**Tests**: `docs/architecture/testing-policy.md` applies. Every change that
alters behavior commits a failing test before the code that makes it pass, so
each story writes its tests first and commits them failing. Each test task
names the test-plan obligations it carries after its story label.

**Test selection**: `tests/test_fault_run.py` groups each story's cases in one
class, named `TestUs1FaultOutcomes`, `TestUs2Interruption`, `TestUs3Probes`,
and `TestUs4List`, with the fixture's smoke test in `TestFixture`. Test
function names stay sentences, as `AGENTS.md` asks, and `-k Us1` and the like
select a story. A selector that matches nothing makes pytest exit 5, so each
gate below fails rather than passing empty.

**Design records**: `docs/architecture/design/880-fault-copy-is-shared-clone.md`
(the copy is a `git clone --shared`, not a worktree) and the level-2 record
`docs/architecture/fault-outcome-from-test-report.md` (wfctl classifies, agents
choose faults and judge survivors). No task below reverses either.

**Carried from the third plan review (PR-028)**: these tasks place C24, C25,
and C44, split the plan's `C1 - C19` range by test file, and add `fcntl` to the
standard-library modules `_fault_copy.py` uses. `plan.md` is unchanged.

**Story order**: US4 (P2) comes before US2 (P1) because the interruption
cases read their result through `fault list`, which US4 builds. US3 comes last
because its timeout and signal cases need US2's handling.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story the task belongs to (US1 - US4)

---

## Phase 1: Setup

**Purpose**: The test fixture every integration case builds on.

- [X] T001 Create `tests/fault_fixture.py`: a function that builds a fixture repository under `tmp_path` with a bare `origin` whose `main` carries a `wfctl.json` `faults` key, a clone on a feature branch, a small source module, and a test command that is a Python script reading the source as text and writing JUnit XML to the `{report}` path. Parameters choose the command: sleeping, spawning a child, writing no report, writing errors, importing the module so CPython writes `__pycache__`, and rebuilding an output file only when its source is newer. Reuse `push_to_main` from `tests/test_review.py`. Add the story classes the Test selection note names to `tests/test_fault_run.py`; verify with a smoke test in `TestFixture` that builds the fixture and runs its command once.

**Checkpoint**: `uv run pytest -q tests/test_fault_run.py -k Fixture` passes.

---

## Phase 2: Foundational (blocking prerequisites)

**Purpose**: The pure parsing and classification, the `faults` key, and the
copy and lock that every story uses.

### Tests first (commit failing)

- [X] T002 [P] Write `tests/test_junit.py` for the report parser: passed, failed, errored, and skipped `testcase` elements; IDs as `<classname>::<name>` with the `file` and `name` fallbacks (C40); a truncated file and one with no `testcase` elements raise the unreadable-report error (C23); a report over 50 MB is unreadable. Tags [O19, O28].
- [X] T003 [P] Write `tests/test_fault_outcome.py` for the classification and the test-path rule: the fault table (C3 and C4 as pure inputs, C26 failure plus error is `killed`, C38 exit 0 with no report is `inconclusive`, an unreadable report is `inconclusive`), the test-path rule against renames, new files, `./` and `a/` `b/` prefixes, and a near-miss name (C5, C6), a configuration file in the patterns (C41), and the probe rules (C43). Tags [O1, O3, O4, O19, O27, O29, O33].
- [X] T004 [P] Write `tests/test_fault_config.py` for the `faults` key: each malformed shape in `data-model.md` is a `check config` finding, and `faults_config_problems` returns the same text (C22); `trunk_config()` in `wfctl/_review.py` returns what `_trunk_config` does. Tags [O18].

### Implementation

- [X] T005 [P] Implement `wfctl/evidence/_junit.py`: parse a JUnit XML report with `xml.etree.ElementTree` into per-test results and IDs (research R2, R3); verify with `uv run pytest -q tests/test_junit.py`.
- [X] T006 [P] Implement `wfctl/evidence/_fault_outcome.py`: the fault rules (research R3), the probe rules (research R12), and the test-path rule over paths from `git apply --numstat -z --summary` output (research R4); pure functions, no subprocess; verify with `uv run pytest -q tests/test_fault_outcome.py`.
- [X] T007 Add a public `trunk_config()` wrapper over `_trunk_config` in `wfctl/_review.py`, and implement the `faults` key parser and `faults_config_problems` in `wfctl/evidence/_faults.py`; wire `faults_config_problems` into `check_config_cmd` in `wfctl/cli.py`; verify with `uv run pytest -q tests/test_fault_config.py` and `uv run python .github/scripts/check_imports.py`.
- [X] T008 Implement `wfctl/evidence/_fault_copy.py` (stdlib `subprocess`, `os`, `signal`, `fcntl`, `time`): make the shared clone at `faults/work/<run>/` and check out the commit detached (research R1); reset it by deleting created paths, `git checkout -- .`, and `git clean -fd` (research R10); the mtime clock `t = max(ceil(now), last + 1)` applied to touched paths that still exist (research R10); the `run.lock` flock with the 2-second retry, in-place content writes (write from offset 0, then truncate), leftover cleanup, and `faults/orphans.json` (research R5, R6); starting the command in its own session, recording `child_pgid` and `child_started` with `LC_ALL=C TZ=UTC ps -o lstart=`, and killing a group only when the start time matches (research R5); verify with the integration tests that exercise it (T013, T025 - T029).
- [X] T009 Add lazy re-exports of `run_faults`, `run_probe`, `list_faults`, and `faults_config_problems` to `wfctl/evidence/__init__.py`, following `python-package-layout`; verify with `uv run python .github/scripts/check_imports.py` and `uv run mypy`.
- [X] T010 Validate Phase 2 with `uv run pytest -q tests/test_junit.py tests/test_fault_outcome.py tests/test_fault_config.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: The parser, the rules, the key, and the copy exist; no command
runs them yet.

---

## Phase 3: User Story 1 - Challenge the tests with a fault and trust the outcome (Priority: P1) 🎯 MVP

**Goal**: `wfctl fault run` runs patches in a copy of `HEAD` against a baseline
and records `killed`, `survived`, `invalid`, or `inconclusive` for each.

**Independent Test**: In the fixture repository, run one fault the tests catch,
one they miss, and one that breaks the import, and read three different
outcomes, with the production worktree unchanged.

**Verification**:

- Automated: `uv run pytest -q tests/test_fault_run.py -k Us1`
- Manual: none; C21 in Phase 7 runs the same flow on wfctl itself.
- Evidence: three records under `<state-dir>/faults/` with outcomes `killed`, `survived`, and `invalid`; `git status --porcelain` and `git worktree list` unchanged.

### Tests for User Story 1 (commit failing)

- [X] T011 [P] [US1] Write the outcome cases in `TestUs1FaultOutcomes`: C1 `killed` with failing test names, C2 `survived` with the reviewer line, C3 no report with nonzero exit is `invalid`, C4 errors with no failure is `invalid`, C26 failure plus error is `killed`, C30 a passing baseline then a no-report fault is `invalid` and never `survived`, C38 exit 0 with no report is `inconclusive`, and C47 a truncated report and one with no `testcase` elements are `inconclusive`. Tags [O1, O2, O3, O19, O23, O27].
- [X] T012 [P] [US1] Write the refusal and rejection cases in `TestUs1FaultOutcomes`: C5 and C41 a test or configuration path is `invalid` without running, C7 a patch that doesn't apply is `invalid`, C8 a failing baseline makes the batch `inconclusive`, C13 and C28 uncommitted tracked changes refuse while an untracked file doesn't, C37 a missing patch refuses before a copy. Tags [O4, O5, O6, O11, O27, O29].
- [X] T013 [P] [US1] Write the isolation and reset cases in `TestUs1FaultOutcomes`: C11 `git status --porcelain` and `git worktree list` unchanged after a batch and the copy gone, C29 the copy is back at the commit between faults with the ignored environment kept, C42 a same-size fault doesn't leave stale bytecode for the next fault, C44 a rebuild-when-newer command rebuilds every fault. Tags [O9, O22, O32].
- [X] T014 [P] [US1] Write the trunk cases in `TestUs1FaultOutcomes`: C14 and C35 the trunk's command runs and the branch-differs `⚠` line names both, C15 no `faults` key on the trunk refuses naming it, C22 a malformed `faults` key on the trunk makes `fault run` refuse with contract refusal 3 and the `check config` finding's text, C36 no trunk and an invalid trunk `wfctl.json` refuse with the contract's lines. Tags [O12, O18, O27].
- [X] T015 [P] [US1] Write the record cases in `TestUs1FaultOutcomes`: C12 a record's fields match the commit, the patch sha256, the selection, the command, `config_ref`, and the outcome, under the branch's state directory; C33 `patch_file` keeps the bytes and reruns to the same outcome after the original patch is deleted. Tags [O10, O25].

### Implementation for User Story 1

- [X] T016 [US1] Implement `run_faults` in `wfctl/evidence/_faults.py`: the refusals in `contracts/cli.md` order, ID reservation from `F<n>.json`, `F<n>.patch`, and lock content (research R6), copying each patch to `faults/<id>.patch`, the baseline with its report at `work/<run>.baseline.xml`, each fault's report at `faults/<id>.xml` deleted before the run (research R2), classification through `_fault_outcome`, and records written with `write_atomic` after each run; verify with `uv run pytest -q tests/test_fault_run.py -k Us1`.
- [X] T017 [US1] Add the `fault` typer group and `fault run PATCH... [--tests TEST]...` to `wfctl/cli.py`, printing the exact lines in `contracts/cli.md` and exiting 0 whatever the outcomes; verify with the output assertions in T011 - T015 under `NO_COLOR`.
- [X] T018 [US1] Validate Phase 3 with `uv run pytest -q tests/test_fault_run.py -k "Us1 or Fixture" tests/test_junit.py tests/test_fault_outcome.py tests/test_fault_config.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: A fault batch runs end to end and records trustworthy outcomes.

---

## Phase 4: User Story 4 - Read the outcomes later, tied to their commit (Priority: P2)

**Goal**: `wfctl fault list` shows every record with its commit, marks older
commits, shows interrupted IDs, and never shows an outcome wfctl doesn't record.

**Independent Test**: Run a fault, commit something else, and list the
outcomes: the record shows its commit and the older-commit marker.

**Verification**:

- Automated: `uv run pytest -q tests/test_fault_run.py -k Us4` and `uv run pytest -q tests/test_pipeline_payload_snapshot.py`
- Manual: none.
- Evidence: `fault list` output matches `contracts/cli.md`; the status payload snapshot is unchanged with records present.

### Tests for User Story 4 (commit failing)

- [X] T019 [P] [US4] Write C19 in `TestUs4List`: after `HEAD` moves, `fault list` shows the older record with its commit and the older-commit marker. Tags [O15].
- [X] T020 [P] [US4] Write C25 in `TestUs4List`: `fault run --help` and `fault probe --help` list no option that sets an outcome, and `fault list` reports a record whose outcome is `equivalent` as unreadable. Tags [O21].
- [X] T021 [P] [US4] Extend `tests/test_pipeline_payload_snapshot.py` for C20: with fault records present in the state directory, the `wfctl status --json` payload and the pipeline snapshot are unchanged. Tags [O16].

### Implementation for User Story 4

- [X] T022 [US4] Implement `list_faults` in `wfctl/evidence/_faults.py` and `fault list` in `wfctl/cli.py`: read records and the lock content with `LOCK_SH | LOCK_NB` released at once, mark older commits, show pending IDs as `inconclusive … never finished, no outcome recorded` per `contracts/cli.md`, and list a record that doesn't parse, lacks a field, or carries an outcome outside its kind as unreadable (data-model.md); verify with `uv run pytest -q tests/test_fault_run.py -k Us4` and `uv run pytest -q tests/test_pipeline_payload_snapshot.py`.
- [X] T023 [US4] Validate Phase 4 with `uv run pytest -q tests/test_fault_run.py -k "Us1 or Us4" tests/test_pipeline_payload_snapshot.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: Records can be read back, and nothing in the pipeline reads
them.

---

## Phase 5: User Story 2 - A broken or interrupted run never reads as success (Priority: P1)

**Goal**: A timeout, a signal, a hard kill, or a second concurrent run never
produces `killed` or `survived`, and no reserved fault disappears.

**Independent Test**: Kill a run after the fault is applied, then list the
branch's faults: the fault shows as never finished, and the next run records it
`inconclusive` and removes the leftover copy.

**Verification**:

- Automated: `uv run pytest -q tests/test_fault_run.py -k Us2`
- Manual: none.
- Evidence: no `killed` or `survived` record from any interrupted run; every reserved ID has a readable record; no test process outlives its run; the production worktree unchanged.

### Tests for User Story 2 (commit failing)

- [X] T024 [P] [US2] Write the timeout cases in `TestUs2Interruption`: C9 a command that sleeps past a 1s timeout and spawns a child is stopped with the child, and recorded `inconclusive`; C27 a baseline past the timeout makes the batch `inconclusive` and no fault command runs. Tags [O7].
- [X] T025 [P] [US2] Write the signal case C31 in `TestUs2Interruption` as a subprocess test: SIGTERM during a batch of two stops the command and its child, exits 143, writes `inconclusive` for both reserved IDs, `fault list` shows both, the next run numbers its fault F3, and `git status --porcelain` and `git worktree list` in the production worktree are unchanged. Tags [O24, O30, O9].
- [X] T026 [P] [US2] Write the hard-kill cases C10 and C32 in `TestUs2Interruption` as subprocess tests: after SIGKILL, `fault list` shows the fault as never finished; the next run kills the still-running command group, writes a complete `inconclusive` record that `fault list` reads back, and deletes the leftover copy, in that order; `git status --porcelain` and `git worktree list` are unchanged throughout. Tags [O8, O9, O24, O34].
- [X] T027 [P] [US2] Write the lock case C16 in `TestUs2Interruption`: while a run holds the flock, a second run waits up to 2 seconds and exits 1 naming the holder's PID and start time; once the holder exits, a run starts despite leftover content; a `fault list` holding the lock briefly doesn't make a starting run refuse. Tags [O13, O8].
- [X] T028 [P] [US2] Write the leftover case C34 in `TestUs2Interruption`: a mismatched `child_started` leaves the process running with no message; an exited leader with a live group prints the `⚠` line, keeps the copy, and keeps the group in `faults/orphans.json` until a later run finds it gone and deletes the copy; unparseable leftover content prints its `⚠` line, spares the orphans' copies, and the next ID still skips every `F<n>.patch`. Tags [O26, O31, O35].
- [X] T029 [P] [US2] Write C45 in `TestUs2Interruption`: SIGHUP with stdout closed still writes `inconclusive` for the reserved IDs, and a record write that fails leaves the lock's content for the next run, which records the ID. Tags [O36].

### Implementation for User Story 2

- [X] T030 [US2] Add the timeout, the SIGINT/SIGTERM/SIGHUP handler, and leftover handling to `run_faults` in `wfctl/evidence/_faults.py`, using `_fault_copy`: the handler kills the group, writes `inconclusive` for every pending ID with terminal output wrapped against `OSError`, clears the lock content only once every pending ID has a record, and exits 130 or 143; the next run writes records for a leftover's pending IDs with the field sources research R6 names (research R5, R6); verify with `uv run pytest -q tests/test_fault_run.py -k Us2`.
- [X] T031 [US2] Validate Phase 5 with `uv run pytest -q tests/test_fault_run.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: No interruption produces a false outcome or loses a reserved
fault.

---

## Phase 6: User Story 3 - Explore with probes without touching the shared tests (Priority: P2)

**Goal**: `wfctl fault probe` runs a test-only patch in a copy and records
`passed`, `failed`, `invalid`, or `inconclusive`.

**Independent Test**: Run a probe that adds a passing test, one that adds a
failing test, and one that changes source, and read `passed`, `failed` with the
candidate-finding line, and `invalid`.

**Verification**:

- Automated: `uv run pytest -q tests/test_fault_run.py -k Us3`
- Manual: none.
- Evidence: `P<n>.json` records with the four probe outcomes; the worktree's tests unchanged.

### Tests for User Story 3 (commit failing)

- [X] T032 [P] [US3] Write the probe cases in `TestUs3Probes`: C17 a passing probe is `passed` and a failing one is `failed` with the candidate-finding line, C18 a probe that changes source is `invalid`, C39 a probe with no report and a nonzero exit is `invalid` and one past the timeout is `inconclusive`, and C46 a probe stopped by SIGTERM is `inconclusive` with its copy and command group gone. Tags [O14, O27, O37].

### Implementation for User Story 3

- [X] T033 [US3] Implement `run_probe` in `wfctl/evidence/_faults.py` and `fault probe PATCH [--tests TEST]...` in `wfctl/cli.py`: the same lock, `P<n>` reservation from `P<n>.json`, `P<n>.patch`, and lock content, timeout, signal handling, and cleanup as `run_faults`; no baseline; the inverse path rule; the probe rules from `_fault_outcome`; the lines in `contracts/cli.md`; verify with `uv run pytest -q tests/test_fault_run.py -k Us3`.
- [X] T034 [US3] Validate Phase 6 with `uv run pytest -q tests/test_fault_run.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: Probes run beside faults with their own outcomes.

---

## Phase 7: Polish and cross-cutting concerns

- [X] T035 [P] Add the `wfctl fault` section to `docs/reference.md`: the three commands, the `faults` key with this repository's example, writing a fault without editing the worktree, replaying a mutmut mutant through `mutmut apply` and `git diff`, and listing test configuration files in `tests`; verify with C24 in T038.
- [X] T036 [P] Add the `faults` key to this repository's `wfctl.json` as in `data-model.md`; verify with `uv run wfctl check config`.
- [X] T037 [P] Write the release note with `uv run towncrier create 880.addition.md --content "…"` in `changes/880.addition.md`; verify with `wfctl verify --light`.
- [X] T038 Run C24: `uv run wfctl install-skills`, then follow `docs/reference.md`'s fault section command by command in the scratch fixture research R9 describes; record any command that fails and fix the doc. Tags [O20].
- [X] T039 Run C21 in the same scratch fixture: a batch of 5 faults on wfctl against a recent change, with one fault the tests catch, one survivor the #871 families suggest, one syntax error, one mutmut mutant replayed through `mutmut apply` and `git diff`, and one more operator fault from `design.md`'s list; record the outcomes, the batch time against SC-004's 2 minutes with the CPU count and `uv` cache state, and the limits, for the PR body. Tags [O17].
- [X] T040 Comment on #879 with `wfctl issue comment` describing the outcome record format (fields, the four outcomes per kind, where records live, and that `equivalent` is a reviewer judgment in #879's report, never a wfctl record), since #879 reads this branch's evidence; the user's handoff asks for this comment once the format is settled. Verify the comment appears with `wfctl issue view 879`.
- [x] T041 Validate the whole change with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl check config`, and `uv run wfctl doctor` — merge gate. The full `wfctl verify` before the PR is the pipeline's `full-verify` step, not a task here.

---

## Dependencies and execution order

- Phase 1 blocks everything, since every integration case builds the fixture.
- Phase 2 blocks every story. T002 - T004 run in parallel; T005 and T006 run in parallel after their tests; T007 needs T004; T008 needs T005 and T006 only for types; T009 needs T005 - T008.
- US1 (Phase 3) comes first. US4 (Phase 4) needs T016 for the record shape. US2 (Phase 5) needs T022, since its cases read results through `fault list`, and adds interruption handling to the `run_faults` US1 writes. US3 (Phase 6) needs T030 for the timeout and signal handling it shares.
- Phase 7 needs all four stories. T038 and T039 need T035 and T036. T040 needs the record format to be final, so it waits for T030 and T033.

## Parallel examples

- Phase 2 tests: T002, T003, and T004 in one batch, then T005 and T006.
- US1 tests: T011 - T015 touch different test functions in one class; write them in one sitting and commit them failing together.
- US2 tests: T024 - T029 in one sitting, committed failing together.
- Phase 7: T035, T036, and T037 together.

## Implementation strategy

The MVP is Phase 1 - 3: one fault batch with trustworthy outcomes. US4 and US2
follow in the same PR, since a run that can report a false `killed` after an
interruption isn't safe to use, and US2's cases read through `fault list`. US3
follows. The C21 walkthrough and the #879 comment come last, once the record
format can't change.
~~~~

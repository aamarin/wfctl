Implementation complete: 2026-12-01

## Tasks at completion

~~~~markdown
# Tasks: Accepting a revision marks the old record superseded

**Input**: Design documents from `/workspaces/wfctl-specs/891-accept-marks-superseded/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/accept-output.md, quickstart.md

**Tests**: Every acceptance scenario in stories 1 - 4 and the failed-write edge
case gets a test against a temp arch root. Story 5 is checked by grep, by the
existing skill tests, and by reading the installed skills.

**Design records**: none. `design.md` lists no level-3 record. The two level-2
records are `docs/architecture/accept-supersedes-predecessor.md` (proposed) and
`docs/architecture/records-hold-testing-policy.md`.

## Decisions these tasks carry from the plan review

The plan review (`plan-review.md`) left one MAJOR and seven MINOR findings open.
The tasks below settle the MINOR ones as follows:

1. PR-002: T024 and T025 fix `code-review/SKILL.md` line 53 and the two
   docstrings in `tests/test_testing_strategy_skill.py`.
2. PR-003: T022 lists every line in `testing-strategy/SKILL.md` that depends on
   section 7 (lines 71 - 73, 311, 324, and 351). Sections 8 - 12 keep their
   numbers. Renumbering would change about 15 references and three test
   constants, and it would collide with #893, which edits the same file. The
   gap at 7 costs a reader nothing.
3. PR-004: The supersedes refusal is appended to `blockers`, so it prints under
   the `✗ <slug> cannot be accepted yet.` header after the lines
   `accept_blockers` returned. `kind_refusals` lines still print after that
   block, as they do today. The location line still names the revision, since
   the refusal line names the older record. "After the revision's own
   problems" in the plan means after its blockers.
4. PR-005: The failed-write reason replaces the older record's absolute path
   with `_arch_location(old.path, repo_root)`, as the existing `ValueError`
   branch does for the revision. Tests force the failure by monkeypatching
   `wfctl.arch.supersede`, which the CLI calls through the package.
5. PR-006: The docstring of `predecessor_outcome` says `accept` never checks
   the older record, so only `arch_accept_cmd` makes the check.
6. PR-007: T028 amends the proposed record to match the clarified spec.
7. PR-008: Test fixtures end in a newline, as every record wfctl writes does,
   and the SC-002 test says so.

PR-001, the MAJOR finding about PR #907's `agent-accept`, is Andre's call. T032
raises it with him before the PR opens.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story the task belongs to

---

## Phase 1: Setup

**Purpose**: Confirm the starting point passes, so a later failure belongs to this change.

- [X] T001 Run `uv run pytest -q tests/test_arch_records.py tests/test_arch_accept.py tests/test_arch_accept_dry_run.py tests/test_testing_strategy_skill.py` and confirm it passes before any edit — merge gate

---

## Phase 2: Foundational

**Purpose**: The records-module pieces every story uses. No story can start before these exist.

- [X] T002 Split the line formatting out of `_append_log` in `wfctl/arch/_records.py` into `format_log_line(date, word, note) -> str`, and have `_append_log` call it; verify with the existing `uv run pytest -q tests/test_arch_records.py`
- [X] T003 Add the frozen dataclass `Predecessor(slug, record, kind, message)` to `wfctl/arch/_records.py`, per `data-model.md`
- [X] T004 Add `predecessor_outcome(record, records) -> Predecessor | None` to `wfctl/arch/_records.py` beside `supersede` and `superseded_by`. It checks the nine cases in the order of the table in `plan.md §predecessor_outcome`, uses `_log_bounds` for the `## Log` check, and uses `superseded_by` for the successor. Its docstring says `accept` never checks the older record, so callers other than `arch_accept_cmd` skip the check (PR-006); verify with T006
- [X] T005 Export `Predecessor`, `predecessor_outcome`, and `format_log_line` from `wfctl/arch/__init__.py`; verify with `uv run mypy` and `uv run python .github/scripts/check_imports.py`
- [X] T006 Add tests to `tests/test_arch_records.py`: one per row of the case table, plus `None` for a record with no `supersedes`. Each asserts `kind` and the exact `message`, and the `mark` case asserts `record` is the older `Record`
- [X] T007 Validate Phase 2 with `uv run pytest -q tests/test_arch_records.py` and `uv run mypy` — merge gate

**Checkpoint**: `predecessor_outcome` answers every case without touching a file.

---

## Phase 3: User Story 1 - The accept marks the older record (Priority: P1) 🎯 MVP

**Goal**: Accepting `new` with `supersedes: old` marks an accepted `old` superseded in the same run.

**Independent Test**: In a temp arch root with an accepted `old` and a proposed `new` naming it, accept `new`. `old` reads `status: superseded`, its `## Log` ends with the superseded line, and nothing else in `old` changed.

### Verification

- `tests/test_arch_accept.py`, the tests in T008 and T010.
- `uv run pytest -q tests/test_arch_accept.py`.

### Tests

- [X] T008 [US1] Add tests to `tests/test_arch_accept.py`, extending `_record` to write a `supersedes` frontmatter line:
  1. Scenario 1: `new` is accepted, and `old`'s diff is exactly the status line and one appended `Log` line (SC-002; the fixture ends in a newline, as every record wfctl writes does). The output ends with `✓ old is superseded by new` and `  Logged: - <date>  superseded  — by new`, with the same date as `new`'s `accepted` line.
  2. Scenario 2 (SC-004, FR-010): a record with no `supersedes` prints exactly the two lines it prints today and changes no other file in the root.
  3. Scenario 3: an accepted `new` whose last `Log` line is `amended` is accepted again, and `old` is marked.
  4. Scenario 4 (FR-008): a redraw sign-off of `new` leaves `old` byte-identical, with `needs_redraw` monkeypatched true as the existing redraw tests do.
  5. Scenario 5: an accepted `old` whose last `Log` line is `amended` is marked, and `wfctl arch accept` with no slug no longer lists it.

### Implementation

- [X] T009 [US1] In `arch_accept_cmd` in `wfctl/cli.py`, compute `pred = None if redraw else _arch.predecessor_outcome(record, records)` after `blockers` and `refusals`. After the existing `Logged:` line, when `pred.kind == "mark"`, call `_arch.supersede(pred.record, date, f"by {record.slug}")`, then print `✓ {old} is superseded by {new}` and `  Logged: {entry}`. Change nothing in `_refuse_unprotected`, the terminal check, or `accept`'s signature (FR-011); verify with T008
- [X] T010 [US1] Add the failed-write tests to `tests/test_arch_accept.py`. One monkeypatches `wfctl.arch.supersede` to raise `OSError`, and another raises `ValueError` carrying `old`'s absolute path. Each asserts exit 1, `new` accepted, `old` byte-identical, and the three lines from `contracts/accept-output.md §Failed write`, with `old`'s path shortened as `_arch_location` does
- [X] T011 [US1] Implement the failed-write branch in `wfctl/cli.py`. Catch `ValueError` and `OSError` around `supersede`, and replace `str(pred.record.path)` with `_arch_location(pred.record.path, repo_root)` in the reason. Print `✗ old could not be marked superseded: <reason>`, then `  Add this line to its ## Log and set its status to superseded:`, then the line `format_log_line(date, "superseded", f"by {record.slug}")` builds, and exit 1; verify with T010
- [X] T012 [US1] Validate Phase 3 with `uv run pytest -q tests/test_arch_accept.py tests/test_arch_records.py` — merge gate

**Checkpoint**: The MVP is in place. A revision of an accepted record leaves one record in force.

---

## Phase 4: User Story 2 - The accept refuses before writing (Priority: P1)

**Goal**: When wfctl can see the second write would fail, the accept refuses and writes nothing.

**Independent Test**: For each refusal, the accept exits 1 and every file in the root is byte-identical to before.

### Verification

- `tests/test_arch_accept.py`, the tests in T013.
- `uv run pytest -q tests/test_arch_accept.py`.

- [X] T013 [US2] Add tests to `tests/test_arch_accept.py`, one per scenario: a missing `ghost`, `new` naming itself, an accepted `old` with no `## Log`, and an `old` with no `status` line. Each asserts exit 1, every file in the root byte-identical (SC-003), and the exact line under `✗ new cannot be accepted yet.` One more test gives `new` a blocker of its own (no drawing) and a missing `ghost`, and asserts the revision's blocker prints first and the supersedes line second (PR-004)
- [X] T014 [US2] In `arch_accept_cmd` in `wfctl/cli.py`, when `pred.kind == "refuse"`, append `pred.message` to `blockers` before the `if blockers:` block. It then prints under the header after the lines from `accept_blockers` and before any `kind_refusals` lines; verify with T013
- [X] T015 [US2] Validate Phase 4 with `uv run pytest -q tests/test_arch_accept.py` — merge gate

**Checkpoint**: No accept leaves the two records disagreeing for a reason wfctl could see in advance.

---

## Phase 5: User Story 3 - The accept leaves an older record alone (Priority: P2)

**Goal**: An older record that isn't `accepted` stays unchanged, and wfctl says why.

**Independent Test**: For each status, `new` is accepted, `old` is byte-identical, and the `ℹ` line prints.

### Verification

- `tests/test_arch_accept.py`, the tests in T016.
- `uv run pytest -q tests/test_arch_accept.py`.

- [X] T016 [US3] Add tests to `tests/test_arch_accept.py`, parametrized over `proposed`, `rejected`, and `retired`, plus one each for `superseded` by `new`, by `other`, and with no successor named. Each asserts exit 0, `new` accepted, `old` byte-identical, and the matching `ℹ` line from `contracts/accept-output.md §Leave` after the usual two lines
- [X] T017 [US3] In `arch_accept_cmd` in `wfctl/cli.py`, print `ℹ {pred.message}` after the `Logged:` line when `pred.kind == "leave"`; verify with T016
- [X] T018 [US3] Validate Phase 5 with `uv run pytest -q tests/test_arch_accept.py` — merge gate

---

## Phase 6: User Story 4 - A dry run names the record it would mark (Priority: P2)

**Goal**: `check-accept` and `accept --dry-run` say what the real accept would do to the older record.

**Independent Test**: `check-accept new` prints the mark line, writes nothing, and exits 0.

### Verification

- `tests/test_arch_accept_dry_run.py`, the tests in T019.
- `uv run pytest -q tests/test_arch_accept_dry_run.py`.

- [X] T019 [US4] Add tests to `tests/test_arch_accept_dry_run.py`. The mark case prints `✓ new would be accepted — dry run, nothing written.` then `  old would be marked superseded.` A leave case prints the same `ℹ` line the real run prints. A refusal case exits 1 with the same lines the real run prints. Each asserts the root is unchanged, and one asserts `check-accept new` and `accept new --dry-run` print the same output
- [X] T020 [US4] In the `if dry_run:` branch of `arch_accept_cmd` in `wfctl/cli.py`, after the `✓` line, print `  {pred.message}` for a mark and `ℹ {pred.message}` for a leave; verify with T019
- [X] T021 [US4] Validate Phase 6 with `uv run pytest -q tests/test_arch_accept_dry_run.py tests/test_arch_accept.py` — merge gate

---

## Phase 7: User Story 5 - The skills stop marking the older record by hand (Priority: P3)

**Goal**: No skill tells an agent to change an accepted record's status.

**Independent Test**: Grep the skills for the removed instructions, then install them and read the edited sections.

### Verification

- `grep -n -e 'Mark a superseded' -e 'again to mark' -e 'Marked <old slug>' wfctl/agents/skills/testing-strategy/SKILL.md` prints nothing.
- `grep -n -e 'run marks it superseded' wfctl/agents/skills/code-review/SKILL.md` prints nothing.
- `uv run pytest -q tests/test_testing_strategy_skill.py`.
- `uv run wfctl install-skills` and `uv run wfctl install-skills --agent claude`, then read the edited sections under `.agents/skills/`.

- [X] T022 [P] [US5] Edit `wfctl/agents/skills/testing-strategy/SKILL.md`:
  1. Delete section 7, "Mark a superseded policy". Sections 8 - 12 keep their numbers.
  2. Delete item 2 of section 2's list (lines 71 - 73) and renumber that list.
  3. In section 6, after "Don't touch the old record while the revision is proposed", say that accepting the revision marks the old policy superseded. Keep the rule from section 7's last paragraph, that a reader who finds two accepted policies with the same scope follows the one whose `supersedes` names the other. A revision accepted before this change ships leaves both records accepted.
  4. Delete the closing line `After you accept <slug>, run /testing-strategy again ...` (line 311) and the line `Marked <old slug> superseded by <slug>.` (line 324) in section 12.
  5. Change "It never edits an accepted record, except to mark it superseded as section 7 says" (line 351) to "It never edits an accepted record."

  Leave every other rule alone, since #893 edits them. Verify with the grep above
- [X] T023 [P] [US5] Edit `wfctl/agents/skills/architecture-decisions/SKILL.md`. Delete the Verification checklist item "If this supersedes a record, that record's `status` was changed ..." (lines 318 - 319). Add one sentence to "An accepted record is immutable" saying `wfctl arch accept` makes the old record's change when it accepts the new one; verify by reading the installed section
- [X] T024 [P] [US5] Edit `wfctl/agents/skills/code-review/SKILL.md` line 53. The reason now says an old policy stays accepted when its revision was accepted before wfctl marked old records, instead of saying the next `/testing-strategy` run marks it; verify with `uv run pytest -q tests/test_testing_strategy_skill.py`, which asserts `supersedes` and `same scope` stay in that section
- [X] T025 [P] [US5] Update the docstrings at `tests/test_testing_strategy_skill.py` lines 352 - 357 and 502 - 507 so they no longer say `/testing-strategy` marks the old policy; verify with `uv run pytest -q tests/test_testing_strategy_skill.py`
- [X] T026 [US5] Run `uv run wfctl install-skills` and `uv run wfctl install-skills --agent claude`. Then read sections 2, 6, and 12 of `.agents/skills/testing-strategy/SKILL.md`, and the immutable section and checklist of `.agents/skills/architecture-decisions/SKILL.md`
- [X] T027 [US5] Validate Phase 7 with the greps above and `uv run pytest -q tests/test_testing_strategy_skill.py` — merge gate

---

## Phase 8: Polish and cross-cutting

- [X] T028 Amend `docs/architecture/accept-supersedes-predecessor.md`, which is still `proposed` (PR-007). The refusal bullet names a record "whose status wfctl can't read" in place of "no `status` line". The superseded bullet says wfctl names the successor only when the older record's `Log` names one. Verify with `uv run wfctl arch check`
- [X] T029 Create the release note with `uv run towncrier create 891.change.md --content "..."`. It says accepting a revision now marks the record it supersedes, and `/testing-strategy` no longer does; verify with `uv run wfctl verify`
- [ ] T030 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, then `uv run wfctl doctor` — merge gate
- [ ] T031 Run `wfctl store specs` to save the spec folder to `specs-trunk`
- [ ] T032 Before the PR, raise PR-001 with Andre. Once #907 merges, `wfctl arch agent-accept` reaches the same code, so an agent-run accept would mark a person-accepted record superseded, and the record's reason for needing no threat model no longer holds. Ask him to accept `accept-supersedes-predecessor`. Ask before any push or PR

---

## Dependencies and execution order

- Phase 1 runs first, then Phase 2. Phase 2 blocks stories 1 - 4.
- Story 1 (Phase 3) comes next, since stories 2 - 4 add branches to the same lines of `arch_accept_cmd`.
- Stories 2, 3, and 4 each depend on story 1 and edit the same function, so they run one after another.
- Story 5 (Phase 7) changes no code and can run any time after Phase 1.
- Phase 8 runs last. T032 waits for T030 and T031.

## Parallel opportunities

- T022, T023, T024, and T025 edit four different files.
- Story 5 can run beside stories 1 - 4.

## Implementation strategy

1. Phases 1 - 3 deliver the MVP: the accept marks the older record.
2. Phase 4 makes it safe, and lands in the same PR, since the MVP alone can write half the change.
3. Phases 5 and 6 finish the output.
4. Phase 7 removes the manual step, which is safe only once Phase 3 ships.
5. The whole feature is one PR.
~~~~

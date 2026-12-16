Implementation complete: 2026-12-16

## Tasks at completion

~~~~markdown
# Tasks: Accept several records with one approval

**Input**: `/Users/andremarin/Development/wfctl-specs/756-arch-accept-yes/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, test-plan.md

**Tests**: Each behavior change commits its failing test before the code that makes it pass (`docs/architecture/testing-policy.md`). A test task names the obligations it carries as `[O…]`, and the cases it writes as `C…`. A case marked `yes` under `Fails before` in `test-plan.md` is run and seen failing before its code is written.

**Open review findings**: PR-040 to PR-043 in `plan-review.md` are closed here, not in the plan. On 2026-12-16 the user said: "During implementation, address the remaining findings with failing tests first. Use targeted mutation testing to verify that the tests detect meaningful behavioral defects. Document the results and any justified coverage exceptions. Restore all intentional mutations before final verification." Each finding's test is a supplemental case, C44 onward, recorded under `Implementation` in `test-plan.md`. The reviewed part of `test-plan.md` and `plan.md` stay as they are.

**Order**: `plan.md § Order of work` writes the failing tests before the split. Here, the split comes first because it changes no behavior, and each story then commits its own failing tests before its code. User Story 2 comes before User Story 1, since both are P1 and every several-name test passes `--yes`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story from `spec.md`

## Phase 1: Setup

**Purpose**: protect what must not change before the code moves.

- [x] T001 Run `uv run pytest -q tests/test_arch_accept.py tests/test_arch_accept_dry_run.py tests/test_arch_accept_drawing.py tests/test_arch_drawing_fingerprint.py tests/test_arch_agent_accept.py tests/test_arch_records.py tests/test_arch_diagram_kinds.py tests/test_accept_check_threat_model.py tests/test_prompted.py tests/test_prompted_needs_ask_rule.py tests/test_review_gate.py` at the base commit, and record the count under `Implementation` in `test-plan.md`
- [x] T002 Add `["arch", "agent-accept", "a-decision"]` to `COMMANDS` in `tests/test_prompted_needs_ask_rule.py`, so the Claude Code test and the Bob Shell test both run it (C44 beside the reused C39, closes PR-040) [O17, O35]. Today's code already refuses, so the test passes at once. Show that it can fail with `wfctl fault run` on a patch that skips `_refuse_unprotected` for the agent, which survived every test before this one
- [x] T003 [P] Write C35 in `tests/test_arch_agent_accept.py`: the full output and exit code of one `agent-accept` that succeeds and one that's refused, taken from the base commit [O17]
- [x] T004 [P] Add C17's rows to the guard's mode tests in `tests/test_review_gate.py`: `wfctl arch accept a b --yes` and `wfctl arch accept --yes` reach the prompt in a mode that asks, and are refused in auto mode. Leave every `--agreed` row as it is (C37) [O18]
- [x] T005 Commit T002 to T004, then validate Setup with `uv run pytest -q tests/test_prompted_needs_ask_rule.py tests/test_arch_agent_accept.py tests/test_review_gate.py` and `uv run ruff check wfctl/ tests/` — merge gate

**Checkpoint**: `agent-accept` and the guard are covered before anything moves.

## Phase 2: Foundational

**Purpose**: split the check from the write, with no behavior change. Every story calls both.

- [x] T006 Split `_accept_record` in `wfctl/cli.py` into a check and a write, as `docs/architecture/design/756-accept-checks-before-writing.md` describes. The check prints today's refusals and returns a checked record (`data-model.md § What one run holds in memory`). The write returns `done`, `not written` with the reason, or `predecessor unmarked` (research R4). `arch_accept_cmd`, `arch_check_accept_cmd`, and `arch_agent_accept_cmd` call them for one record. The settings check stays ahead of every read for both accepts; verify with T007
- [x] T007 Run T001's command, and see the same tests pass with no test file changed
- [x] T008 Commit the split by itself, then validate Foundational with `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run python .github/scripts/check_imports.py` — merge gate

**Checkpoint**: the same output and the same files as before, from two functions.

## Phase 3: User Story 2 - Confirm without typing a citation (Priority: P1)

**Goal**: `--yes` replaces `--agreed` in the user's own terminal, and stays optional after Claude Code's prompt.

**Independent Test**: accept one record at a terminal with `--yes` and another under Claude Code without it, then compare the two `Log` lines.

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_accept.py tests/test_arch_drawing_fingerprint.py tests/test_arch_accept_drawing.py tests/test_testing_strategy_skill.py`
- Evidence: the two wordings in `data-model.md § The approval wording`

### Tests for User Story 2

- [x] T009 [US2] Change the tests in `tests/test_arch_accept.py` that C4, C11, C12, C14, C18, and C32 name, for one record and without the count. C18's failing-record row waits for T019. Add C13, `--agreed` refused with exit 2 at a terminal and under Claude Code [O11, O12, O13, O14, O15, O19, O31]
- [x] T010 [P] [US2] Change the two tests C25 names in `tests/test_arch_drawing_fingerprint.py` to accept with `--yes`, and add C20, `doctor`'s command run as printed [O21, O24]
- [x] T011 [P] [US2] Change the accept-line test in `tests/test_testing_strategy_skill.py` to expect `--yes` in the skill and its template (C21) [O21]
- [x] T012 [US2] Run T009 to T011, see each case marked `yes` fail for the reason it names, record the failure lines, and commit the tests

### Implementation for User Story 2

- [x] T013 [US2] In `wfctl/cli.py`, replace `--agreed` with `--yes` on `arch_accept_cmd`, delete every check on the citation's text (research R1), write the two wordings from `data-model.md`, refuse a missing `--yes` at a terminal before any record is checked (research R6), and print the new form in the help and the listing; verify with T009
- [x] T014 [P] [US2] Change `doctor`'s line for a changed drawing in `wfctl/arch/_records.py` to `wfctl arch accept --yes -- <slug>`; verify with T010
- [x] T015 [P] [US2] Change the closing lines in `wfctl/agents/skills/testing-strategy/SKILL.md` and `policy-record-template.md` to `wfctl arch accept <slug> --yes`; verify with T011
- [x] T016 [US2] Move the remaining `--agreed` uses to `--yes` in `tests/test_arch_accept.py`, `test_arch_accept_dry_run.py`, `test_arch_accept_drawing.py`, `test_arch_drawing_fingerprint.py`, `test_arch_records.py`, and `test_prompted.py`. Remove the tests about a blank, placeholder, multi-line, or flag-shaped citation, and the citation test in `test_arch_agent_accept.py`. Add C16's listing check there: no `--yes` in `agent-accept`'s listing [O17]
- [x] T017 [US2] Commit, then validate User Story 2 with T001's command and `uv run mypy` — merge gate

**Checkpoint**: one record is accepted with `--yes`, and no test or message outside the guard's section passes `--agreed`.

## Phase 4: User Story 1 - Accept several records at once (Priority: P1)

**Goal**: one command accepts every named record, or none of them if any fails its check.

**Independent Test**: create two proposed records, accept both in one command, and read both files.

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_accept_many.py tests/test_arch_accept.py tests/test_arch_accept_dry_run.py tests/test_arch_agent_accept.py`
- Evidence: the bytes of every record in the folder, and the count

### Tests for User Story 1

- [x] T018 [US1] Create `tests/test_arch_accept_many.py` with C1, C2, C3, C8, C9, C24, C26, C40, and C41. Name the records out of alphabetical order, and compare every file in the folder [O1, O2, O3, O4, O8, O9, O11, O13, O23, O25, O34, O36]
- [x] T019 [US1] Change C10's test, the count in C4's two tests and in C11, and C18's failing-record row in `tests/test_arch_accept.py`, and the four tests C42 names in `tests/test_arch_accept_dry_run.py` [O2, O4, O10, O11, O12, O19, O36]
- [x] T020 [P] [US1] Write C36 in `tests/test_arch_agent_accept.py`: two names are refused with exit 2, and neither is written [O17]
- [x] T021 [US1] Run T018 to T020, see each case marked `yes` fail for the reason it names, record the failure lines, and commit the tests

### Implementation for User Story 1

- [x] T022 [US1] In `wfctl/cli.py`, take several names on `arch_accept_cmd` and `arch_check_accept_cmd`, remove repeats (`plan.md § How the accept runs`, step 2), treat a blank name as `contracts/cli.md` says, print the missing `--yes` command with every name quoted (research R5), check every name before any write, and print `Nothing was accepted.` or the count; verify with T018 and T019
- [x] T023 [US1] Apply each passing record to an in-memory copy of the records, marking the older record only when `predecessor_outcome` returns `mark` (research R2), and refuse an accepted record named after its successor with the contract's two lines; verify with C9 and C26 in T018
- [x] T024 [US1] Read the records again before each write, and take the older record from that read (research R3); verify with C9 in T018
- [x] T025 [US1] Commit, then validate User Story 1 with T001's command, `uv run pytest -q tests/test_arch_accept_many.py`, and `uv run mypy` — merge gate

**Checkpoint**: several records are accepted in one run, and a failed check changes nothing.

## Phase 5: User Story 3 - Resume after a failed write (Priority: P2)

**Goal**: after a failed write, the user sees what's accepted and outstanding, and one printed command finishes the rest. wfctl accepts only the version of a record it checked.

**Independent Test**: make the second of three writes fail, then run the command wfctl prints.

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_accept_many.py tests/test_arch_records.py tests/test_arch_agent_accept.py`
- Evidence: the summary in `contracts/cli.md`, and each record's `Log`

### Tests for User Story 3

- [x] T026 [US3] Write C5, C6, C7, C27, C33, and C38 in `tests/test_arch_accept_many.py` [O5, O6, O7, O26, O32, O33]
- [x] T027 [US3] Write C45 beside C5: the second file is saved with bytes that aren't UTF-8 while the first record is written, with the same line and summary as C5's other rows (closes PR-041) [O5]
- [x] T028 [US3] Write C23, C29, C34, and C43 in `tests/test_arch_accept_many.py`. C34 also checks that both accepted names are listed in the order named, which closes the C5 part of PR-042. C29 also checks `✗ <name> cannot be accepted yet.` above the reason, which closes that part of PR-043 [O22, O28, O32, O37]
- [x] T029 [US3] Write C30's ten rows and C31 in `tests/test_arch_accept_many.py`. Make the edits just before the write inside a wrapper around `accept` or `redraw` [O29, O30]
- [x] T030 [US3] Run T026 to T029, see each one fail for the reason it names, record the failure lines, and commit the tests

### Implementation for User Story 3

- [x] T031 [US3] In `wfctl/arch/_records.py`, add `RecordChanged`, a `ValueError`, and raise it from `_refuse_if_changed`. Add `expect_drawings` to `accept` and `redraw`, compared before any other check, with the same fingerprints written on the `Log` line. Export `RecordChanged` from `wfctl/arch/__init__.py`. Let the lambda that replaces `redraw` in `test_a_redraw_of_the_revision_leaves_the_predecessor_alone` take the new argument; verify with T029
- [x] T032 [US3] In the write in `wfctl/cli.py`, compare the record's text and drawings with the checked ones for the user's accept, pass both to `accept` or `redraw`, and return the reason for each failure in `plan.md § What a failed write prints`. `agent-accept` keeps its own comparison, doesn't pass `expect_drawings`, and prints today's messages; verify with T026, T027, T029, and C35
- [x] T033 [US3] Skip `predecessor_outcome` for a record that only needs its drawing signed off, and treat a new refusal from it as a failed write (research R3); verify with C29 and C43 in T028
- [x] T034 [US3] Print the partial count, both lists, and the command for the outstanding records, and exit 1 (`contracts/cli.md`); verify with T026 and T028
- [x] T035 [US3] Commit, then validate User Story 3 with T001's command, `uv run pytest -q tests/test_arch_accept_many.py`, and `uv run mypy` — merge gate

**Checkpoint**: a failed or changed record never costs the user an earlier acceptance.

## Phase 6: User Story 4 - Check several records without accepting them (Priority: P3)

**Goal**: `check-accept` and `--dry-run` report on every named record and change nothing.

**Independent Test**: run the check on one good record and one bad one, and compare it with the accept's dry run.

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_accept_many.py tests/test_arch_accept_dry_run.py`
- Evidence: the same output from both commands, and unchanged files

- [x] T036 [US4] Write C15 in both of its settings and C28 in `tests/test_arch_accept_many.py` [O16, O27]. T022 and T023 may already make them pass, since the dry run uses the same check. If one does, record it as "can't fail before" with that reason, and show it can fail in T042
- [x] T037 [US4] Fix anything T036 finds in `arch_check_accept_cmd` and the dry run in `wfctl/cli.py`; verify with T036
- [x] T038 [US4] Commit, then validate User Story 4 with `uv run pytest -q tests/test_arch_accept_many.py tests/test_arch_accept_dry_run.py` — merge gate

**Checkpoint**: an agent can check every record before asking for approval.

## Phase 7: Polish, mutation testing, and final verification

- [x] T039 [P] Update the accept section of `docs/reference.md` with the new command, both `Log` wordings, and the output after a failed write, and keep the guard section's `--agreed` sentences as a flag the accept no longer takes (contracts/cli.md) [O21]
- [x] T040 [P] Add the release note with `uv run towncrier create 756.change.md --content "…"` in `changes/`; verify with `uv run python .github/scripts/check_release_note.py`
- [x] T041 Run branch coverage over the changed tests and read every changed line with a branch no test took, as `test-planning/references/implementing-the-plan.md` says. Record each gap with its choice under `Implementation` in `test-plan.md`
- [x] T042 Mutation testing. Commit first, since `wfctl fault run` patches a copy of `HEAD`. Write one patch for each step, command, and failure handler in the functions the change touches in `wfctl/cli.py` and `wfctl/arch/_records.py`. Include every code defect the `Promised outcomes` rows for C5, C15, C30, C41, and C43 name, the two that survived at 5aa59ae, and a defect C6 and C38 can detect: a failed write that leaves its `Log` line behind, and an interrupt that's caught so the second record is still written (closes the rest of PR-042)
- [x] T043 For each mutation that survives, add a test, see it pass, and run the mutation again until it's caught. If no test is owed, record why, such as a change that alters no behavior
- [x] T044 Record the results under `Implementation` in `test-plan.md`: each mutation, what it changes, the commit it ran at, and the test that caught it, or the justified exception
- [x] T045 Run `uv run wfctl install-skills --agent claude` and `uv run wfctl doctor`, then do C22's search of the installed skills, `docs/reference.md`, and the help. Check that the reference page shows both `Log` wordings and the output after a failed write, which closes the rest of PR-043 [O21]
- [x] T046 Confirm that no mutation is left: `git status --short` is clean, and `git diff main -- wfctl/` holds no line from a mutation patch
- [ ] T047 Validate the change with `uv run wfctl verify` on the final commit, which runs the whole suite, `ruff`, `mypy`, and both repository checks — merge gate

**Checkpoint**: every planned case passes, and the mutations that mattered were caught.

## Phase 8: With the user, before the PR

**Purpose**: an agent can't answer Claude Code's prompt, and the guard refuses the command in auto mode (`quickstart.md § The approval prompt`).

- [ ] T048 With the tool reinstalled from this branch, run the accept with two made-up names in a default-mode Claude Code session, and see the prompt show both (C19). In the same session, run the command from the installed `testing-strategy` skill's closing lines for a made-up policy name, and see wfctl report the name as unknown (the last part of C22) [O20, O21]

The implement step can finish while T048 is open, since the user has to be there for it. The PR body names it as outstanding until it's done. The user also accepts the two records this branch changes.

## Dependencies

- Setup, then Foundational, then User Story 2, User Story 1, User Story 3, and User Story 4, in that order. Each one edits `wfctl/cli.py`.
- T002 comes before T006, so the split is made with that check covered.
- T042 needs every story finished and committed. T046 comes after the last mutation and before T047.
- T048 needs T045's install and the user. Nothing else waits on it except the PR.

## Parallel opportunities

- T003 and T004 touch different test files.
- T010 and T011, and then T014 and T015, touch different files.
- T039 and T040 can run beside each other.

## Implementation strategy

One PR carries every phase. `--yes` without several names would ship a command the next PR changes again. Several names without User Story 3 could leave the user guessing which records were accepted.
~~~~

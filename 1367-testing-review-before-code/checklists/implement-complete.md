Implementation complete: 2026-12-28

## Tasks at completion

~~~~markdown
# Tasks: Implementation waits for a testing review

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/`, and `test-plan.md` in this folder

**Tests**: `testing-policy` requires a failing test before the code. Each case marked `yes` under `Fails before` in `test-plan.md` is committed failing first. Record that commit and the failing line under `Implementation` in `test-plan.md`.

**Tags**: `[O1, O4]` names the test plan obligations a task shows, and `C1` is a case in the same file.

## Before the first task

1. The maintainer hasn't approved code. Don't start `/speckit.implement` until they do.
2. The contracts and the reviewed part of `test-plan.md` stay as they are. Any edit there makes the test plan's review out of date, and a seventh round isn't approved.

## Findings these tasks carry

Two open findings from review round 6 are fixed in the shipped text. In both places, the text differs from the contract on purpose:

| Finding | Contract | What ships | Tasks |
| --- | --- | --- | --- |
| PR-041 | `testing-review-command.md` item 4, `plan.md § Text`, and O14 start no reviewer on a plan whose BLOCKER is still open | That rule applies only while an open BLOCKER has no `answered:` line that names it. Once each one has an answer, `/testing-review` starts the reviewer. Without this, a host with no subagents never clears the hold after a deferral. | T018, T021 |
| PR-042 | `status-hold.md` and `data-model.md` word the detail as `answer TR-001, TR-004 in testing-review.md` | `tell the agent how to settle TR-001, TR-004, described in testing-review.md`, since only the reviewer writes that file | T009, T013 |

Two more are settled by how a test is written. PR-039 needs no code, since C21 already shows O11. PR-040 is settled in T010. PR-012, about which files a stall names, isn't carried, and the PR body names it as open.

---

## Phase 1: Setup

- [X] T001 Confirm the baseline: run `git fetch origin main`, check whether `main` changed any file listed under `plan.md § Source Code`, and run `uv run pytest -q -n 4 tests/test_testing_review_skill.py tests/test_status_checks.py tests/test_hook_auto_continue.py tests/test_hook_user_prompt.py tests/test_stall.py tests/test_step_none.py`. `test_the_record_covers_every_stop_and_the_code_it_changed` fails at 35e1045d, because the amended record lists two stops that rely on the agent and the test expects three. T020 fixes it. Record any other failure in the handoff.

---

## Phase 2: Foundational (blocks every story)

**Purpose**: `/testing-review` exists before wfctl names it. The check that each pipeline command ships would fail otherwise.

- [X] T002 [O12] Write C8 in `tests/test_testing_review_skill.py`: the command file ships and names the skill's pre-code mode. Commit it failing.
- [X] T003 Add `wfctl/agents/commands/testing-review.md` in the form of `test-planning.md`: a description, the tools the pre-code mode needs, and a pointer to `.agents/skills/testing-review/SKILL.md`, with no rule of its own. Add `["commands/testing-review.md"]` to `tests/asking_inventory.toml` with `reached_through = "skills/testing-review"`; verify with C8, `tests/test_asking_rules.py`, `tests/test_skill_commands.py`, and `tests/test_skill_cross_references.py`
- [X] T004 Validate Phase 2 with `uv run pytest -q tests/test_testing_review_skill.py tests/test_asking_rules.py tests/test_skill_commands.py tests/test_skill_cross_references.py` — merge gate

---

## Phase 3: User Story 1 - An unattended run can't skip the testing review (Priority: P1) 🎯 MVP

**Goal**: wfctl holds the implement step until a testing review names the current test plan and leaves no BLOCKER open, and it names the command that clears the hold.

**Independent Test**: On a branch with the plan review exception and an incomplete task, read `wfctl status --json` with a missing, an outdated, and a current testing review.

**Verification**:

- Automated: `tests/test_testing_review_hold.py`, `tests/test_status_checks.py`, and the existing routing tests
- Manual: steps 1 and 5 of "The hold" in `quickstart.md`, run in T030
- Evidence: `next_command` is `/testing-review` or `/test-planning` in every case where the plan is missing, unreviewed, changed, or has an open BLOCKER

### Tests for User Story 1

Write these in the new `tests/test_testing_review_hold.py` and commit them before T012. They share the file, so they run in order.

- [X] T005 [US1] [O1, O2, O3, O4, O5, O6, O9] C1, the decision table: the exception crossed with each test plan and `Reviewed` line state, with auto-approve on and off. Read the reason, annotation, next command, automatic flag, and readiness entry.
- [X] T006 [US1] [O1, O18, O28] C2 and C22, the state transitions. An `answered:` line alone doesn't lift the hold. A BLOCKER marked `fixed` does, on an unchanged plan and on a refined one that was reviewed again.
- [X] T007 [US1] [O10, O11, O19, O22] C3 and C7, routing that stays the same: no exception, a signed-off plan review, a change with no spec, finished tasks, a completion record with no copy of `tasks.md`, and a host block. These pass before the code, so confirm each one fails when the condition it guards is removed.
- [X] T008 [US1] [O7, O8, O23, O27] C5, C6, and C18: `status --json`, `next`, `resume`, and `next-step.md` name one command. The auto-continue hook names it too, and lets the stop through for an open BLOCKER. A turn started with `/testing-review` or `/test-planning` counts as a pipeline turn, and one started with `/end-session` doesn't.
- [X] T009 [US1] [O3, O9, O11, O27] C21, the open BLOCKER cases. Assert the `attention` detail with PR-042's wording, not the contract's.
- [X] T010 [US1] [O6, O9, O29] C23, the reports wfctl can't read: a missing `testing-review.md` and a finding heading `read_findings` refuses both hold the step. For bytes that aren't UTF-8, follow `load_report`, which replaces them: a bad byte that breaks a heading holds the step, and one in a finding's prose changes nothing (PR-040).
- [X] T011 [US1] [O5, O12, O16, O21] C4 in `tests/test_status_checks.py`, for the reason that names `/testing-review`. C11 and C16 in `tests/test_testing_review_hold.py`, for the refused waivers and the stall digest. Add the rest of C8 to `tests/test_testing_review_skill.py`: every command the hold names is in the bundle. Commit T005 to T011 failing where `test-plan.md` marks `yes`.

### Implementation for User Story 1

- [X] T012 [US1] Reword `TESTING_UNCOVERED` and add `TESTING_NO_PLAN` and `TESTING_UNREADABLE` in `wfctl/_evidence.py`, as `contracts/status-hold.md § Reasons` words them; verify with C1, C4, and C23
- [X] T013 [US1] Add `TestingHold`, `Evidence.testing_hold`, and `Assessment.command` in `wfctl/_evidence.py`. Set the hold in `build_evidence` by the table in `data-model.md`, before the `implement(ev)` call there, since the function returns early while a task is incomplete. It calls `_testing_review_check` and then `read_findings`, and it runs only while the exception exists, a task is incomplete, and `uncopied_record` is false. Word `approval` as PR-042 does; verify with C1, C2, C21, C22, and C23
- [X] T014 [US1] Have the `implement` reader in `wfctl/_evidence.py` return the hold after the `uncopied_record` case, with the task count and reason as the display; verify with C1 and C7
- [X] T015 [US1] In `wfctl/_pipeline.py`, add `_PipelineStep.hold_command`, set it in `_infer_steps`, clear it in `_apply_block_hold`, and give `next_step_content` a `hold` argument it returns before it looks at `blocked`. Pass it from `build_report`, and from `wfctl next` in `wfctl/cli.py`, where the edit stays at that one argument; verify with C1, C5, C6, C7, and C21
- [X] T016 [US1] Add `_HOLD_COMMANDS` in `wfctl/_pipeline.py`, read by `pipeline_commands` and by the check that each command ships, and add all four hold fields to the digest in `wfctl/_stall.py`; verify with C8, C16, and C18
- [X] T017 [US1] Validate User Story 1 with `uv run pytest -q -n 4 tests/test_testing_review_hold.py tests/test_testing_review_skill.py tests/test_cli_status.py tests/test_completion_record.py tests/test_plan_review_signoff.py tests/test_plan_review_reader.py tests/test_plan_review_cap.py tests/test_design_exceptions.py tests/test_tasks_hold_a_task.py tests/test_warnings_after_gate.py tests/test_status_checks.py tests/test_stall.py tests/test_pipeline_commands.py tests/test_pipeline_payload_snapshot.py tests/test_status_attention.py tests/test_status_contract.py tests/test_hook_auto_continue.py tests/test_hook_user_prompt.py tests/test_report_block_holds_step.py tests/test_step_none.py`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy`. Only `test_the_record_covers_every_stop_and_the_code_it_changed` may still fail, until T020 — merge gate

**Checkpoint**: The hold works and names a command that ships.

---

## Phase 4: User Story 2 - The testing review runs on its own (Priority: P1)

**Goal**: An agent runs `/testing-review` without the plan review, and implementation starts once no BLOCKER is open.

**Independent Test**: On a branch with the exception, run `/testing-review`, then read the readiness list and the next command.

**Verification**:

- Automated: C9 and C14 in `tests/test_testing_review_skill.py`
- Manual: C12 and C17, run in T030 and T031
- Evidence: the `testing review` entry reads `current`, and the next command is `/speckit.implement`

### Tests for User Story 2

- [X] T018 [US2] [O14, O19] C9 in `tests/test_testing_review_skill.py`, for the four parts of the contract's entry. Item 4 is read with PR-041's limit: no reviewer starts while an open BLOCKER has no `answered:` line that names it, and one starts once each has an answer. Commit it failing.
- [X] T019 [US2] [O17] C14 in `tests/test_testing_review_skill.py`, for the amended record. The record is already committed, so this case can pass before the code.
- [X] T020 [US2] Replace the `step none` assertion in `test_the_record_says_which_stops_rely_on_the_agent`, which states the old rule, with C14's. In `test_the_record_covers_every_stop_and_the_code_it_changed`, expect "Two of these stops rely on the agent"; verify with `uv run pytest -q tests/test_testing_review_skill.py`

### Implementation for User Story 2

- [X] T021 [US2] Add the third entry under `### Who runs it` in `wfctl/agents/skills/testing-review/SKILL.md`, as the contract gives it with PR-041's limit. Point to the paragraph in step 4 of `design-passes` that starts "A person lifts the stop by answering it", and add no steps for answering, deferring, or closing a finding; verify with C9
- [X] T022 [US2] Validate User Story 2 with `uv run pytest -q tests/test_testing_review_skill.py tests/test_testing_review_post_code.py tests/test_asking_rules.py` — merge gate

---

## Phase 5: User Story 3 - The instructions match what wfctl reports (Priority: P2)

**Goal**: `/speckit.implement` stops on an unreviewed test plan with or without the exception, and names the review to run.

**Independent Test**: Read the `Assessment` check in the command, and run it on a branch with the exception.

**Verification**:

- Automated: C10, C15, and C19 in `tests/test_testing_review_skill.py`
- Manual: C13, run in T030
- Evidence: the command stops before the first task and names `/testing-review`

### Tests for User Story 3

- [X] T023 [US3] [O15, O20, O24] C10, C15, and C19 in `tests/test_testing_review_skill.py`. C10 replaces `test_a_recorded_plan_review_skip_lets_the_older_review_line_go_on`, and C15 replaces `test_the_contracts_implement_row_names_every_stop_on_assessment`. Commit them failing.

### Implementation for User Story 3

- [X] T024 [US3] Edit `wfctl/agents/commands/speckit.implement.md`: the open BLOCKER check before the `Inputs` check, the three `Assessment` states, the check after the last task, and the paragraphs about a reviewer that couldn't start and a run that comes back from a review. Follow the contract's table; verify with C10 and C19
- [X] T025 [P] [US3] Say in `wfctl/agents/commands/plan-review.md` that an exception still leaves `/testing-review` owed; verify with C19 and `tests/test_plan_review_skill.py`
- [X] T026 [P] [US3] Correct the implement row in `wfctl/agents/skills/test-planning/references/plan-contract.md`, and no other line, since `986-test-helper-blind-spot` owns that skill; verify with C15 and `git diff origin/main -- wfctl/agents/skills/test-planning/`
- [X] T027 [US3] Validate User Story 3 with `uv run pytest -q -n 4 tests/test_testing_review_skill.py tests/test_plan_review_skill.py tests/test_test_planning_skill.py tests/test_scope_callers.py` — merge gate

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T028 [P] Document `/testing-review` and the hold in `docs/reference.md`, and add `changes/1367.change.md`; verify with `uv run pytest -q tests/test_release_note_check.py` and the release note check in `uv run wfctl verify --light`
- [X] T029 Run `uv run wfctl install-skills --agent claude` and `uv run wfctl doctor`, then one behavior-preserving refactor pass over the diff with `.agents/skills/clean-code`; verify with `uv run wfctl verify --light`
- [X] T030 [O3, O12, O13, O15] Walkthroughs C12 and C13 on the final code, as "The hold" in `quickstart.md` says. Ask the maintainer before any run that costs money. Record each result under `Implementation` in `test-plan.md` with `ran at <commit>`.
- [X] T031 [O25] Walkthrough C17, as "An open BLOCKER" in `quickstart.md` says, with the same question first and the same record. Note whether the agent changed the plan after the deferral, which #1427 covers.
- [X] T032 Run `wfctl arch check` on `docs/architecture/pre-code-testing-review.md` and `docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md`, and confirm every case has its evidence under `Implementation` in `test-plan.md` — merge gate

---

## Dependencies & Execution Order

1. Phase 1 comes first, then Phase 2, which blocks every story.
2. User Story 1 needs only Phase 2.
3. User Story 2 needs only Phase 2 for its text. Its walkthroughs need User Story 1.
4. User Story 3 names the command from Phase 2. It edits the same test file as User Story 2, so it runs after it.
5. Phase 6 needs all three stories. A code change after T030 or T031 makes that walkthrough stale, so both run last.

The maintainer accepts the amended `pre-code-testing-review` record before the PR opens. That isn't a task, since only the maintainer can do it. The review groups and the full `wfctl verify` belong to later pipeline steps.

### Parallel Opportunities

- T025 and T026 edit different files, and T024 edits a third.
- T028 can run beside any task in Phase 5.
- User Story 1's tests share one file, and so do its edits to `_evidence.py` and `_pipeline.py`, so one agent does them in order.

### Parallel Example: User Story 3

```bash
Task: "T025 Edit wfctl/agents/commands/plan-review.md"
Task: "T026 Correct the implement row in plan-contract.md"
```

## Implementation Strategy

User Story 1 is the smallest useful piece, since it stops the skipped review. It can't ship without Phase 2 and User Story 2, because the hold would send the agent to a command whose skill doesn't cover this route. `plan.md` keeps all of it in one PR for that reason.
~~~~

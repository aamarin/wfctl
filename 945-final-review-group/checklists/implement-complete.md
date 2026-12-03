Implementation complete: 2026-12-03

## Tasks at completion

~~~~markdown
# Tasks: A first review group runs once, before the others

**Input**: Design documents from `/Users/andremarin/Development/wfctl-specs/945-final-review-group/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/review-config.md, quickstart.md

**Tests**: `testing-policy` applies. Each behavior change commits its failing test before the code that makes it pass, so every implementation task below follows a test task that fails first.

**Organization**: Tasks are grouped by user story. Paths are relative to the repository root.

Design records read before generating these tasks:

- `docs/architecture/design/945-first-group-rule-in-unreviewed.md` (level 3): the rule lives in `unreviewed`, with a `first` flag on `Group` that only the trunk sets. No task below filters the first group in a caller.
- `docs/architecture/first-review-group-sign-off.md` (level 2, accepted): its nine "Must keep catching" and five "Must let through" forms each get a test (SC-002, SC-003).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story the task belongs to (US1 - US4)

---

## Phase 1: Setup

**Purpose**: Confirm the review tests pass before any change, so a later failure belongs to this branch.

- [x] T001 Run `uv run pytest -q tests/test_review.py tests/test_review_config.py tests/test_review_notes.py tests/test_review_cli.py tests/test_review_gate.py` and record that it's green — merge gate

---

## Phase 2: Foundational

**Purpose**: The `first` flag on `Group` and the run order. Every story reads the flag.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [x] T002 [P] Add failing tests in `tests/test_review_config.py`: `parse` reads `"when": "first"` into `Group.first`; a group without `when` has `first=False`; `_resolve` puts the first group ahead of `security` and `code`, followed by the other groups in list order (FR-001, FR-012)
- [x] T003 Add `when` to `_GROUP_KEYS`, a `first: bool = False` field on `Group`, and the parsing in `parse` in `wfctl/_review_config.py`; verify with T002
- [x] T004 Make `_resolve` in `wfctl/_review_config.py` put the first group at the front of the run order (R-003); verify with T002
- [x] T005 Validate Phase 2 with `uv run pytest -q tests/test_review_config.py` and `uv run mypy` — merge gate

**Checkpoint**: a trunk group can carry `first`, and `review groups` lists it first.

---

## Phase 3: User Story 1 - The first group reviews once, and the panel reviews its fixes (Priority: P1) 🎯 MVP

**Goal**: Once the first group has reviewed a branch commit, later commits are unreviewed for the other groups only, and the guard, `wfctl status`, `wfctl review sign-off`, and the `review` job all say the same.

**Independent Test**: In a temporary repository whose trunk marks `rabbit` first, complete a `rabbit` run at commit A, add commit B, and ask `unreviewed` which commits each group still owes.

### Verification

- `tests/test_review.py`: `unreviewed` with coverage from the state directory.
- `tests/test_review_notes.py`: the same coverage read from the notes.
- `tests/test_review_gate.py`: the guard and `check_reviews_cmd` report the same groups (SC-004).
- `tests/test_review_cli.py`: `review sign-off` lists no commit under the first group after its review.

### Tests

- [x] T006 [P] [US1] Add failing tests in `tests/test_review.py` for `unreviewed`: `rabbit` at A and fix commit B leaves `security` and `code` owing A and B and `rabbit` owing nothing (Scenario 1, "Must let through" 1); an ordinary sign-off at B covers every group ("Must let through" 4); `rabbit` running again at C is allowed and counts a round ("Must let through" 3); a repository with no first group behaves as today (Scenario 4, "Must let through" 2, FR-010); a first group whose last reviewed commit has reached the trunk still owes the branch (R-001); a rebase that drops A makes `rabbit` owe the branch again (R-005)
- [x] T007 [P] [US1] Add failing tests in `tests/test_review.py` for "Must keep catching" 1 and 2: a branch `rabbit` never reviewed owes every commit, and fix commit B after `rabbit` at A is unreviewed for `security` until it reviews B
- [x] T008 [P] [US1] Add failing tests in `tests/test_review_gate.py`: for the coverage in T006 and T007, read once from the state directory and once from the notes, `pending_at_head` (the guard and `wfctl status`) and `check_reviews_cmd` (the `review` job) report the same unreviewed groups (Scenarios 2 and 3, SC-004)
- [x] T009 [P] [US1] Add a failing test in `tests/test_review_cli.py`: after `rabbit` at A and `security` and `code` at B, `review sign-off` reports nothing unreviewed and lists no commit under `rabbit` (R-007)

### Implementation

- [x] T010 [US1] In `unreviewed` in `wfctl/_review.py`, leave out a group whose `first` is set when its last reviewed commit or an ordinary signed-off commit is a branch commit that is the head or an ancestor of it (FR-004, R-001); verify with T006, T007, and T008
- [x] T011 [US1] In `review_sign_off_cmd` in `wfctl/cli.py`, skip `_review_notes.unlisted` for a first group that `unreviewed` left out, and leave `unlisted` itself unchanged (FR-005, R-007); verify with T009
- [x] T012 [US1] Validate Phase 3 with `uv run pytest -q tests/test_review.py tests/test_review_gate.py tests/test_review_cli.py` and `uv run mypy` — merge gate

**Checkpoint**: the rule works in every caller with no copy of its own.

---

## Phase 4: User Story 2 - The other groups wait for the first (Priority: P1)

**Goal**: `wfctl review start` refuses every other group until `unreviewed` stops listing the first group, and a person can sign off the first group alone when it can't run.

**Independent Test**: Start `security` on a branch where `rabbit` has no complete run, then again after it has one, then on a third branch after `wfctl review sign-off --group rabbit`.

### Verification

- `tests/test_review.py`: `start()` refusal, its place before the rounds cap, and the first-group sign-off in `unreviewed`.
- `tests/test_review_notes.py`: the `signed off for <group> by a person` line.
- `tests/test_review_cli.py`: the refusal text, and every `--group` outcome in `contracts/review-config.md`.
- `tests/test_review_gate.py`: the guard lets `--group` through as a plain spelling.

### Tests for the refusal

- [x] T013 [P] [US2] Add failing tests in `tests/test_review.py` for `start()`: `security` is refused with no run record and no round spent while `rabbit` has no complete run (Scenario 1, "Must keep catching" 6), and while `rabbit` has a run that isn't complete (Scenario 3); it starts once `rabbit` is complete (Scenario 2); `rabbit` itself starts again and counts a round (Scenario 4, FR-008); it's still refused when `rabbit`'s recorded commit has reached the trunk (R-004); a `security` group at its rounds cap gets the first-group refusal, not the cap refusal
- [x] T014 [P] [US2] Add a failing test in `tests/test_review_cli.py` that `wfctl review start security` prints the three-line refusal in `contracts/review-config.md`, including the line naming `wfctl review sign-off --group rabbit --head <sha>`, and exits 1

### Implementation of the refusal

- [x] T015 [US2] In `start()` in `wfctl/_review.py`, take the full group list from the caller, find the first group, and refuse another group while `unreviewed` (with coverage from `coverage_from_state`) lists the first group. Put the refusal before the `rounds >= cap` check and before `_tally_round`, so a refused start spends no round and a capped group gets this refusal (FR-006, R-004); verify with T013
- [x] T016 [US2] Pass the full group list from `review_start_cmd` in `wfctl/cli.py` and print the refusal text from the contract; verify with T014

### Tests for the first-group sign-off

- [x] T017 [P] [US2] Add failing tests in `tests/test_review.py`: `coverage_from_state` returns `reviews/first-sign-off.json` as a third value only when its `group` is the first group; `unreviewed` with a first-group sign-off at B leaves `rabbit` out and `security` and `code` owing A and B (Scenario 5, "Must let through" 5); it counts for no other group ("Must keep catching" 7); writing it leaves `sign-off.json` and every round window unchanged (FR-006a)
- [x] T018 [P] [US2] Add failing tests in `tests/test_review_notes.py`: `coverage_from_notes` reads `signed off for rabbit by a person` as the third value when `rabbit` is first, and ignores the line when it names a group that isn't first
- [x] T019 [P] [US2] Add failing tests in `tests/test_review_cli.py` for `wfctl review sign-off --group`: it signs off the trunk's first group and prints the contract's line; `--group security` refuses, names `rabbit`, and writes nothing (Scenario 6, "Must keep catching" 8); with no first group it refuses and writes nothing; a `--head` other than the branch's is refused before anything is written (R-009); with nothing owed it prints `rabbit has nothing unreviewed; no sign-off needed` and writes nothing; with `first-sign-off.json` at the head and no note, it writes the note again
- [x] T020 [P] [US2] Add failing tests in `tests/test_review_gate.py`: the guard lets `wfctl review sign-off --group rabbit --head <sha>` through as a plain spelling, under the existing `ask` rule; and for a first-group sign-off at B, read once from the state directory and once from the notes, `pending_at_head` and `check_reviews_cmd` report the same unreviewed groups (SC-004)

### Implementation of the first-group sign-off

- [x] T021 [US2] Add `first_sign_off()` writing `reviews/first-sign-off.json` (`sha`, `group`, `at`), and return it as the third value of `coverage_from_state`, in `wfctl/_review.py` (R-009); verify with T017
- [x] T022 [US2] Add the third value to `unreviewed` in `wfctl/_review.py`, read only for the first group (FR-004); verify with T017
- [x] T023 [US2] Read the `signed off for <group> by a person` line in `coverage_from_notes` in `wfctl/_review_notes.py`, only for a group in its list with `first` set; verify with T018
- [x] T024 [US2] Pass the third coverage value through every caller of `unreviewed`: `pending_at_head` in `wfctl/_review.py`, and `review_sign_off_cmd` and `check_reviews_cmd` in `wfctl/cli.py`; verify with `uv run mypy` and T008
- [x] T025 [US2] Add `--group` to `review_sign_off_cmd` in `wfctl/cli.py`: accept only the trunk's first group, run the same `named_head_refusal` before writing, write the state file and the note and push the note as an ordinary sign-off does, say so and write nothing when the first group owes nothing, and write the note again when `first-sign-off.json` is at the head (FR-006a, R-009); verify with T019 and T020
- [x] T026 [US2] Validate Phase 4 with `uv run pytest -q tests/test_review.py tests/test_review_notes.py tests/test_review_cli.py tests/test_review_gate.py` and `uv run mypy` — merge gate

**Checkpoint**: the order is enforced, and a person can release it without waiving security or code.

---

## Phase 5: User Story 3 - Only the trunk decides which group is first (Priority: P1)

**Goal**: A `when` key on the branch's or the working tree's `wfctl.json` changes nothing about what each group owes until it merges.

**Independent Test**: On a branch whose own `wfctl.json` marks `money-rules` first, while the trunk's doesn't, check that `money-rules` owes every commit and that `review start code` isn't refused.

### Verification

- `tests/test_review_config.py`: `required`.
- `tests/test_review_cli.py`: `_review_groups_or_exit` and `review start`.

The tests for Scenarios 1 and 2 use a trunk with no first group, since a branch that adds a second first group to a trunk that already has one fails `check config` (R-008).

### Tests

- [x] T027 [P] [US3] Add failing tests in `tests/test_review_config.py` for `required`: a group only the branch lists has `first=False` ("Must keep catching" 4, Scenario 2); a group both list takes the trunk's flag, so a branch that marks `money-rules` first leaves it owing every commit ("Must keep catching" 3, Scenario 1) and a branch that removes `when` from `rabbit` leaves it first (Scenario 3)
- [x] T028 [P] [US3] Add failing tests in `tests/test_review_cli.py`: a `"when": "first"` added in the working tree's `wfctl.json` doesn't make `review start` treat the group as first (R-002); and a branch that adds a group `extra` with `"when": "first"` doesn't make `review start code` refuse (Scenario 2)

### Implementation

- [x] T029 [US3] Clear `first` on every head-only group in `required` in `wfctl/_review_config.py` (FR-003); verify with T027
- [x] T030 [US3] Keep the trunk's `first` in `_review_groups_or_exit` in `wfctl/cli.py` when it swaps in the working tree's copy of a group, and clear it on a group only the working tree lists (R-002, FR-007); verify with T028
- [x] T031 [US3] Validate Phase 5 with `uv run pytest -q tests/test_review_config.py tests/test_review_cli.py` — merge gate

---

## Phase 6: User Story 4 - `wfctl check config` reports a bad `when` (Priority: P2)

**Goal**: The three `when` mistakes are `check config` findings in every copy `parse` reads.

**Independent Test**: Run `wfctl check config` on a `wfctl.json` with two first groups, then one with `"when": "last"`, then one with `"when": "first"` on `security`.

### Verification

- `tests/test_review_config.py`: each finding's text from `data-model.md` Validation, in the trunk's, the branch's, and the working tree's copy.

### Tests

- [x] T032 [P] [US4] Add failing tests in `tests/test_review_config.py`: two first groups give `review groups '<a>' and '<b>' are both first; only one group can run first` ("Must keep catching" 5, Scenario 1); `"when": "last"` gives `review group '<name>': when must be "first"` (Scenario 2); `when` on `security` or `code` gives `review group '<name>': security and code can't be first` ("Must keep catching" 9, Scenario 4); one first group gives no finding (Scenario 3); each finding is reported from every copy `parse` reads (R-008)

### Implementation

- [x] T033 [US4] Add the three checks to `parse` in `wfctl/_review_config.py` (FR-002, data-model Validation); verify with T032
- [x] T034 [US4] Validate Phase 6 with `uv run pytest -q tests/test_review_config.py` and `uv run wfctl check config` on this repository — merge gate

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Every place that states the run order or the sign-off follows the new behavior, and the definition of done.

- [x] T035 [P] Update `wfctl/agents/skills/fanning-out-code-review/SKILL.md`: the first group runs once, before `security` and `code`, and when it can't run the agent asks the user for `wfctl review sign-off --group <name> --head <sha>`, never an ordinary sign-off (FR-011, FR-012, PR-015); verify with T041
- [x] T036 [P] Update Step 1 of `wfctl/agents/skills/opening-a-change/SKILL.md`: the first group runs once, outside the loop that repeats each round, and when it can't run the agent asks for the `--group` sign-off. Lines 94 - 95, which say a sign-off gives each group `review.rounds` more rounds, say the `--group` sign-off doesn't (SC-001, PR-016); verify with T041
- [x] T037 [P] Update `AGENTS.md` § Declaring reviewers: the `when` key, the run order, and the `--group` sign-off. The sentence at line 402 about a sign-off giving every group its rounds again says the `--group` sign-off doesn't (FR-011, PR-016); verify by reading the section against `contracts/review-config.md`
- [x] T038 [P] Update `docs/reference.md`: line 306 states the new run order and the `when` key, lines 341 - 343 say the `--group` sign-off opens no new rounds, and the `review sign-off` row at line 404 names `--group` (FR-012, PR-004, PR-016); verify by reading the three places against `contracts/review-config.md`
- [x] T039 [P] Update the module docstring of `wfctl/_review_config.py` and the `review groups` docstring in `wfctl/cli.py` to the new run order (FR-012); verify with `uv run wfctl review groups --help`
- [x] T040 Create `changes/945.addition.md` with `uv run towncrier create 945.addition.md --content "…"`, saying a repository can mark one review group to run once first, that `when` needs this release on the trunk (R-006), and that a person can sign off the first group alone; verify with `uv run wfctl verify`
- [x] T041 Run `uv run wfctl install-skills --agent claude`, then `uv run wfctl doctor`, then quickstart step 8 against the installed `opening-a-change`
- [ ] T042 Run the rest of `quickstart.md` in a scratch repository with `uv run wfctl` from this worktree; the sign-off steps (7, 11, 12, 13) are a person's to run in their own terminal
- [ ] T043 Validate the branch with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl verify` — merge gate

---

## Dependencies & Execution Order

- Phase 1, then Phase 2, before any story.
- US1 (Phase 3) before US2 (Phase 4), since US2 adds a third value to the `unreviewed` that US1 changes, and `start()` asks `unreviewed`.
- US3 (Phase 5) and US4 (Phase 6) depend only on Phase 2, and can run beside US1 and US2. US3's `cli.py` task (T030) touches `_review_groups_or_exit`, which no other task edits.
- Phase 7 after every story, since the docs describe the finished behavior.

Within each story, the test tasks come first and must fail before the implementation tasks start.

## Parallel Opportunities

- Phase 2: T002 alone, then T003 and T004 in one file, one after the other.
- US1: T006 - T009 in four files, in parallel.
- US2: T013 and T014 in parallel, then T017 - T020 in parallel.
- US3 and US4: T027, T028, and T032 in parallel with each other and with US1.
- Phase 7: T035 - T039 in parallel.

## Implementation Strategy

1. MVP is Phases 1 - 3. The rule holds in every caller, so the first group is skipped correctly once it has reviewed.
2. Phase 4 adds the order and the release. Without it, an agent can run the first group last, which costs another round of the panel.
3. Phases 5 and 6 close the trunk-only control and the config mistakes. They ship with the rest, since the threat model in `first-review-group-sign-off.md` needs "Must keep catching" 3, 4, 5, and 9.
4. Phase 7 last. Each step commits its failing test first.

The PR body names `first-review-group-sign-off` as the record that replaces `first-review-group-runs-once`, carries the consumer-repo software-design exception reason, and shows `docs/architecture/drawings/945-first-group-run-order.svg` in Before / After through its `?raw=true` URL on the branch.
~~~~

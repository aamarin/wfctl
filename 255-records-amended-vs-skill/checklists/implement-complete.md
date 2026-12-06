Implementation complete: 2026-12-06

## Tasks at completion

~~~~markdown
# Tasks: An amended record needs a new accept

**Input**: Design documents from `/home/pfms/wfctl-specs/255-records-amended-vs-skill/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/guard-output.md, quickstart.md, test-plan.md

**Tests**: The testing policy (`docs/architecture/testing-policy.md`) asks for
each behavior change to commit its failing test before its code. Every test
task below marked with a case that `test-plan.md` lists as `Fails before: yes`
is committed failing, and the implementation task after it makes it pass.

**Organization**: Phase 2 builds the pure comparison in `wfctl/arch`, which
every story reads. Each story phase then wires one part of it into the record
gate, the accept, or the skills.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story from `spec.md` the task belongs to
- `[O…]`: the `test-plan.md` obligations a test task carries

---

## Phase 1: Setup

- [x] T001 Confirm the starting point: `uv run pytest -q tests/test_record_gate.py tests/test_pre_open.py tests/test_arch_accept.py tests/test_arch_records.py tests/test_threat_model_skills.py` passes on the branch before any change; verify with that command's exit code

---

## Phase 2: Foundational (the comparison in `wfctl/arch`)

**Purpose**: one pure function of two record texts, `amendment_problems(base, head)`, and the shared rule `_amended_since_accept`, which `needs_reaccept` and the gate both call (research R1, R3, R4, R6; data-model.md).

**⚠️ CRITICAL**: Phases 3 - 6 read these functions.

### Verification

- `uv run pytest -q tests/test_amendment_records.py tests/test_arch_records.py`
- `uv run mypy` and `uv run ruff check wfctl/ tests/`
- `uv run python .github/scripts/check_imports.py` reports no new import

### Tests (committed failing first)

- [x] T002 [P] Write `tests/test_amendment_records.py` with the unit cases for `amendment_problems` on two strings: C23 (parametrized over the `Log` tails `amended`, `amended implemented`, `amended redrawn`, expecting `awaiting` and `needs_reaccept` true on the head text), C24 (an `accepted` line inside an HTML comment after `amended` is still `awaiting`), C25 (an undated, unindented sentence added under `## Log` with no `amended` line is `unlogged`), and C28 (a wrapped `implemented` entry passes; a changed continuation line of a trunk entry is `log-rewritten`; an indented line added under the trunk's last entry is `log-rewritten`). Add string-level cases for each outcome in `data-model.md §Outcomes`, including `edited-superseded` for `superseded` and `retired`, and an empty tuple when the base isn't `accepted`. Commit it failing. [O27, O28, O29, O36]
- [x] T003 [P] Add C26 to `tests/test_amendment_records.py`: every `*.md` directly under `docs/architecture/`, read from the working tree, with `- 2026-12-06  implemented — #255` appended to its `Log`, and again with a wrapped two-line entry appended, gives an empty tuple from `amendment_problems`. Commit it with T002. [O30, O36]

### Implementation

- [x] T004 Implement `_amended_since_accept(words)` in `wfctl/arch/_records.py` (true when `words` has an `amended` word and no `accepted` word after the last one) and change `needs_reaccept` to call it on every `Log` word read through `_log_entries`; verify with `uv run pytest -q tests/test_arch_records.py tests/test_amendment_records.py -k reaccept`
- [x] T005 Implement `agreed_text(text)` in `wfctl/arch/_records.py`: the file without the frontmatter `status` line and without the `## Log` entries (a dated line plus the indented lines directly under it), each line stripped of trailing whitespace and `\r`, trailing blank lines dropped; use `_section_bounds` for the `Log` section. Name it so it isn't confused with `decision_text`; verify with T002's cases
- [x] T006 Implement `amendment_problems(base, head) -> tuple[str, ...]` in `wfctl/arch/_records.py` per `data-model.md §Outcomes` and research R4: the raw-line prefix check (and the continuation-line rule after the prefix), `edited-superseded`, `unlogged`, then `awaiting` from the added words read through `_log_entries`; return `()` when the base's status isn't `accepted`; verify with `uv run pytest -q tests/test_amendment_records.py`
- [x] T007 Re-export `amendment_problems` lazily from `wfctl/arch/__init__.py` through `_LAZY` and `__all__`, as `redraw_only` is; verify with `uv run python .github/scripts/check_imports.py` and `uv run mypy`
- [x] T008 Checkpoint: run the Phase 2 verification commands and confirm all pass

---

## Phase 3: User Story 1 - An amendment waits for the user's accept (Priority: P1) 🎯 MVP

**Goal**: an `amended` line the branch adds, with no `accepted` line after it, puts the record on the unaccepted list, and `wfctl arch accept` takes every record on that list.

**Independent Test**: on a branch that amends an accepted record and adds no accept, the guard's PR check and the pre-open step both list the record as `amended, not accepted since`; after an `accepted` line, both pass.

### Verification

- `uv run pytest -q tests/test_record_gate.py tests/test_arch_accept.py`
- The refusal text matches `contracts/guard-output.md` character for character

### Tests (committed failing first)

- [x] T009 [P] [US1] Add C4 to `tests/test_record_gate.py`: an edit with an `amended` line and nothing after it is one person problem reading `<slug> (amended, not accepted since)`, and the refusal's last line is the new one from `contracts/guard-output.md`. Change the two existing assertions on the old last line (lines near 109 and 567) to the new line. Commit failing. [O4, O14, O33]
- [x] T010 [P] [US1] Add C5 to `tests/test_record_gate.py`: `amended` followed by `implemented` is the same person problem. Commit failing. [O5]
- [x] T011 [P] [US1] Add C21 to `tests/test_record_gate.py`: an accepted trunk record set to `proposed` and edited is one fix problem and one person problem; with an `amended` line added too, the person problem is still the one `(proposed)` line. Commit failing. [O23, O35]
- [x] T012 [P] [US1] Add C22 to `tests/test_arch_accept.py`: `wfctl arch accept` on an accepted record whose `Log` ends `amended`, `implemented` writes an `accepted` line; on one ending `amended`, `accepted`, `implemented` it refuses as already accepted. Commit failing. [O26]
- [x] T013 [P] [US1] Add C9 and C20 to `tests/test_record_gate.py`: an edit with `amended` then `accepted` passes both checks (C9); a trunk record whose `Log` already ends in `amended` gets an `implemented` line on the branch and passes both checks (C20). [O9, O22]

### Implementation

- [x] T014 [US1] Add `_record_changes(session, trunk, head)` to `wfctl/_record_gate.py`: run `touched`, one `git merge-base`, and per record `git ls-tree --name-only <base> -- <path>` (empty output means added on the branch, a failure refuses) and `git show` at the base and the head; return each record's slug, path, and `amendment_problems` result. Verify with T009 - T013 and C17 in T021
- [x] T015 [US1] Change `unaccepted` in `wfctl/_record_gate.py` to also return a `person` problem `<slug> (amended, not accepted since)` for an `awaiting` record whose head status is ruled on, keeping only the status line for a record whose head status isn't ruled on; change the refusal's last line to the contract's. Verify with `uv run pytest -q tests/test_record_gate.py -k "amended or unaccepted or proposed"`
- [x] T016 [US1] Confirm `wfctl/cli.py`'s `arch accept` path reaches the widened `needs_reaccept` from T004 with no other change; verify with `uv run pytest -q tests/test_arch_accept.py tests/test_arch_agent_accept.py`
- [x] T017 [US1] Checkpoint: run the Phase 3 verification commands and confirm all pass

---

## Phase 4: User Story 2 - An unlogged edit is refused with the fix (Priority: P1)

**Goal**: an edit to an accepted record's agreed text with no `amended` line, a rewritten trunk `Log`, and an edit to a record the branch also supersedes or retires each refuse with the fix the contract prints, in the guard and in the pre-open step.

**Independent Test**: on a branch that edits an accepted record's Decision with no new `Log` line, the guard refuses with a fix that names the record and shows the `amended` line to append, and the pre-open result records it under `record-unlogged-edit`.

### Verification

- `uv run pytest -q tests/test_record_gate.py tests/test_pre_open.py`
- The three refusal blocks match `contracts/guard-output.md`, in its order

### Tests (committed failing first)

- [x] T018 [P] [US2] Add C1, C2, and C3 to `tests/test_record_gate.py`: a Decision edit with no `Log` line (C1), the same with an `implemented` line (C2), and a `governs` edit (C3) on an accepted trunk record are each one fix problem, and `refusal` prints the `unlogged` block. Commit failing. [O1, O2, O3]
- [x] T019 [P] [US2] Add C6 to `tests/test_record_gate.py`: deleting an earlier `amended` line from the trunk's `Log` is a fix problem with the `log-rewritten` block. Commit failing. [O6]
- [x] T020 [P] [US2] Add C7 to `tests/test_record_gate.py`, parametrized over `superseded` and `retired`: a Decision edit beside the new status and its `Log` line is a fix problem whose text names the status. Commit failing. [O7, O31]
- [x] T021 [P] [US2] Add C17 to `tests/test_record_gate.py`: a git failure reading the record at the merge base refuses, following `test_a_git_failure_reading_the_records_refuses`. Commit failing. [O18, O25]
- [x] T022 [P] [US2] Add C19 to `tests/test_record_gate.py`: a proposed trunk record edited on the branch is listed only as proposed, with no fix problem. [O21]
- [x] T023 [P] [US2] Add C14 to `tests/test_pre_open.py`: a branch with an unlogged edit records the fix problem under `record-unlogged-edit`, with the record's slug as its subject, and `refusal` on the same branch names the same record. Change the pinned four-name check list to the five names, and add `record-unlogged-edit` to `SHIPPED`. Commit failing. [O15, O24, O32, O33]
- [x] T024 [P] [US2] Add C27 to `tests/test_record_gate.py`: one branch with a contradiction, an unlogged edit, and an awaiting amendment prints the contradiction block, then the unlogged block, then the unaccepted list. Commit failing. [O32]

### Implementation

- [x] T025 [US2] Add the check `unlogged_edits(session, branch, head, trunk)` to `wfctl/_record_gate.py`, returning `fix` problems for `log-rewritten`, `edited-superseded`, and `unlogged` from `_record_changes`, with the exact text of `contracts/guard-output.md` (`<date>` is today); verify with T018 - T022
- [x] T026 [US2] Change `refusal` in `wfctl/_record_gate.py` to print the contradictions, then the unlogged-edit blocks, then the unaccepted list; verify with T024
- [x] T027 [US2] Add `("record-unlogged-edit", _record_gate.unlogged_edits)` to `CHECKS` in `wfctl/evidence/_pre_open.py`, between the contradiction and unaccepted checks; verify with T023
- [x] T028 [US2] Checkpoint: run the Phase 4 verification commands and `uv run python .github/scripts/check_imports.py`, and confirm all pass

---

## Phase 5: User Story 3 - The skill says when to amend and when to supersede (Priority: P2)

**Goal**: the installed skills say when an accepted record can be amended, keep the threat model, testing policies, and level-3 records on the supersede path with reasons that hold, and tell the agent what to do about each new refusal.

**Independent Test**: install the skills, read the installed `architecture-decisions` skill and its threat model reference, and confirm both paths are described and no sentence says an accepted record is never edited or immutable.

### Verification

- `uv run pytest -q tests/test_amendment_skill.py tests/test_threat_model_skills.py`
- `uv run wfctl install-skills`, then the C18 walkthrough
- `git grep -n -e "immutable" -e "isn't edited" -e "never edited" -- wfctl/agents` shows no sentence giving the old rule as a reason

### Tests (committed failing first)

- [x] T029 [P] [US3] Write `tests/test_amendment_skill.py` (C15): the `architecture-decisions` skill names the `amended` line, the user's accept, a new record for a changed decision, and a new record for a changed threat model, and no longer says the body is never edited; `opening-a-change` names the unlogged-edit refusal and an amended record; `testing-strategy` and `software-design-decisions` no longer give "an accepted record isn't edited" as the reason. Read the files the way `tests/test_threat_model_skills.py` does. Commit failing. [O16, O34]
- [x] T030 [P] [US3] Change C16 in `tests/test_threat_model_skills.py`: keep the "needs a superseding record" assertion and add assertions that the codes line names the security reviewers' bar and that "edits accepted text" and "immutable" are gone from the reference. Commit failing. [O17]

### Implementation

- [x] T031 [US3] Load the `writing-style` skill, then rewrite `wfctl/agents/skills/architecture-decisions/SKILL.md`'s section on an accepted record (around lines 270 - 310) and its line near 74: an amendment keeps the decision (a clarified scope, an added consequence or limit, a corrected fact or wording), appends an `amended` line saying what changed and why, and waits for the user's accept; a changed decision is a new record that supersedes the old one; an amendment doesn't change `## Threat model`; and the guard refuses each form the record lists. Verify with T029
- [x] T032 [US3] Change `wfctl/agents/skills/architecture-decisions/references/threat-model.md` item 2 (near line 251) and the codes line (near line 162) to keep a changed threat model, added codes included, on the supersede path, with the security reviewers' bar as the reason; verify with T030
- [x] T033 [P] [US3] Change `wfctl/agents/skills/opening-a-change/SKILL.md` § "When the guard refuses": add an entry for the three unlogged-edit refusals (append the `amended` line, restore the trunk's `Log` lines, undo the edit to a superseded or retired record), and an amended case in the unaccepted entry (the user accepts it with `wfctl arch accept`, since `agent-accept` refuses a trunk record); verify with T029
- [x] T034 [P] [US3] Change `wfctl/agents/skills/testing-strategy/SKILL.md` (near line 192 and §6) and `wfctl/agents/skills/software-design-decisions/SKILL.md` (near line 138) to keep the supersede path with the reasons in research R8; verify with T029
- [x] T035 [US3] Search the rest of `wfctl/agents/` for a sentence that still gives "an accepted record isn't edited" as a reason, and fix each one found the same way; verify with the `git grep` in this phase's Verification
- [x] T036 [US3] Run `uv run wfctl install-skills`, then the C18 walkthrough: read the installed `architecture-decisions`, `references/threat-model.md`, `opening-a-change`, `testing-strategy`, and `software-design-decisions`, and check each command and record they name exists. [O16, O34]
- [x] T037 [US3] Checkpoint: run the Phase 5 verification commands and confirm all pass

---

## Phase 6: User Story 4 - Ordinary record changes still pass (Priority: P2)

**Goal**: the accept of a successor, an appended `Log` entry, a record the branch adds, editor noise, and a redraw each pass both checks.

**Independent Test**: run the guard's PR check on a branch for each of these changes and confirm none is refused.

### Verification

- `uv run pytest -q tests/test_record_gate.py`

### Tests

- [x] T038 [P] [US4] Add C8 to `tests/test_record_gate.py`: the supersede that `wfctl arch accept` writes on a trunk record (status and one `Log` line) passes both checks. [O8]
- [x] T039 [P] [US4] Add C10 to `tests/test_record_gate.py`: an `implemented` line appended to an accepted trunk record passes both checks. [O10]
- [x] T040 [P] [US4] Add C11 to `tests/test_record_gate.py`: a record the branch adds as accepted and edits in a later commit gets no new problem. [O11, O25]
- [x] T041 [P] [US4] Add C12 to `tests/test_record_gate.py`: an accepted trunk record rewritten with CRLF line endings and trailing spaces passes both checks. [O12]
- [x] T042 [US4] Checkpoint: run this phase's verification, including the reused C13 (`test_a_redraw_alone_does_not_contradict_the_branchs_no_boundary_answer`), and confirm all pass

---

## Phase 7: Polish and cross-cutting

- [x] T043 [P] Update `AGENTS.md`'s guard paragraph (near line 618, "still `proposed`") to say the guard also refuses while an amended record waits for the user's accept, and lists the three unlogged-edit refusals; verify by reading it against `contracts/guard-output.md`
- [x] T044 [P] Create the release note with `uv run towncrier create 255.change.md --content "…"`, saying an existing user now sees the guard refuse a PR that edits an accepted record without an `amended` line, or amends one without a new accept; verify with `uv run wfctl verify --light`
- [x] T045 Walk `quickstart.md` on a scratch branch and confirm each case prints what it says; verify by comparing the output to `contracts/guard-output.md`
- [ ] T046 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, and confirm all three pass [O19]

---

## Dependencies and execution order

- Phase 1 has no dependency.
- Phase 2 depends on Phase 1 and blocks Phases 3, 4, and 6.
- Phase 3 depends on Phase 2. Phase 4 depends on Phase 3, since `_record_changes` (T014) is built there and C27 needs the awaiting listing.
- Phase 5 depends on nothing in code and can run beside Phases 3 and 4. T033's wording follows the contract, not the code.
- Phase 6 depends on Phase 4, since these tests guard against the new checks refusing ordinary work.
- Phase 7 depends on every earlier phase.

Within each phase, the test tasks come first and are committed failing; the implementation tasks then make them pass.

## Parallel opportunities

- T002 and T003 share one new file and are written together.
- T009 - T013 are separate test functions and can be written in parallel, then committed together.
- T018 - T024 likewise.
- T029, T030, T033, and T034 touch different files.
- T038 - T041 are separate test functions.

## Implementation strategy

1. Phase 2, then Phase 3: the MVP. An amendment nobody accepted no longer merges, and the user can clear every refusal it prints.
2. Phase 4: an edit with no `Log` line no longer merges silently.
3. Phase 5: the skills match the code.
4. Phase 6, then Phase 7: regression cases, the release note, and the full checks.
~~~~

Implementation complete: 2026-12-24

## Tasks at completion

~~~~markdown
# Tasks: Judge review findings together before fixing them

**Input**: `plan.md`, `spec.md`, `design.md`, `research.md`, `quickstart.md`, `test-plan.md`, and `contracts/failed-correction-section.md` in this folder
**Prerequisites**: the plan is signed off, and `test-plan.md` has no open BLOCKER or MAJOR

**Tests**: The change edits agent guidance, so its failing tests are committed before the text that makes them pass (`docs/architecture/testing-policy.md`).

**Organization**: Tasks are grouped by user story. Paths starting with `wfctl/`, `tests/`, `docs/`, and `changes/` are in the repository. "The contract" is `contracts/failed-correction-section.md`. "The findings skill" is `wfctl/agents/skills/resolving-engineering-findings`.

No task here runs a paid session, pushes, opens a PR, or stores the specs. Each of those needs the maintainer's approval.

## Format: `[ID] [P?] [Story] [Obligations] Description`

- **[P]**: can run in parallel, since it edits a different file and depends on nothing unfinished.
- **[Obligations]**: the `test-plan.md` IDs a test task carries.

---

## Phase 1: Setup

**Purpose**: Confirm the starting point before any edit.

- [X] T001 Record the baseline: run `uv run pytest -q tests/test_delivery_convergence.py tests/test_resolving_findings_skill.py` on the unchanged branch, confirm C5, C6, and C7 pass, and write the commit and result under `Implementation` in `test-plan.md`
- [X] T002 [O12] Do the C8 walkthrough at the baseline commit, as step 6 of `quickstart.md` says: check `decision-map.md` against the installed skills, git history, and `1304-history-selection/review-evidence.md` on `specs-trunk`, and recount the 37% baseline. Record the command, the PR range, and the result under `Implementation` in `test-plan.md`

---

## Phase 2: Foundational (failing tests first)

**Purpose**: Every new instruction has a test that fails for the missing text. All the tests are written before any guidance, because C37 compares the full set with the contract.

**⚠️ CRITICAL**: No guidance file changes until T010 is done.

- [X] T003 [O36, O37, O38, O39, O40, O41, O42, O43, O44, O45, O46] Write C28 to C34 in `tests/test_resolving_findings_skill.py`, for the new section between steps 3 and 4 and the naming sentence in step 4. Read each phrase only from its own section, and each response only from its own list item
- [X] T004 [O47] Write C35 in `tests/test_resolving_findings_skill.py`: each route that sends the agent to the findings skill to fix code allows `git log`, `wfctl corrections`, and `wfctl ask`. The test finds the routes itself, and leaves out `/plan-review` and `/end-session` by name with the reason
- [X] T005 [O1, O2, O3, O5, O6, O7, O8, O16, O17, O18, O19, O20, O21, O33, O34] Write C1, C11 to C15, C25, and C26 in `tests/test_delivery_convergence.py`, for the failed-correction section
- [X] T006 [O4, O32] Write C2 and C23 in `tests/test_delivery_convergence.py`, for stopping as an option and the unchanged stop at two material defects. C23 passes before and after the change
- [X] T007 [O22, O24, O25, O26, O27] Write C16 and C18 to C21 in `tests/test_delivery_convergence.py`, for the message facts, the handoff note, and the link to the communication guide. C20 also runs on a saved copy that repeats a guide sentence, and reports it
- [X] T008 [O9, O10, O50] Write C3, C4, and C38 in `tests/test_delivery_convergence.py`, for the paths into the section and its limit to corrections to code
- [X] T009 [O49] Do the C37 walkthrough: list every instruction in the contract's proposed text beside the test and parameter that check it. An instruction fails if it has no test, or if its test would still pass with that instruction removed. Add what's missing, and record the table under `Implementation` in `test-plan.md`
- [X] T010 Run `uv run pytest -q tests/test_delivery_convergence.py tests/test_resolving_findings_skill.py`, confirm that each case marked `yes` under `Fails before` fails for the missing text and everything else passes, then commit only the tests — merge gate

**Checkpoint**: The failing tests are committed, and no guidance has changed.

---

## Phase 3: User Story 1 - One rework instead of many patches (Priority: P1) 🎯 MVP

**Goal**: Before it fixes a set of code findings, the agent reads them together and decides whether they need separate fixes, one rework, or a redesign or a question.

**Independent Test**: Read the installed skill from step 1 with a branch that fixed a check once and a new finding about the same check. The text leads to one rework that covers every form.

**Verification**:

- Automated: C28 to C35 in `tests/test_resolving_findings_skill.py`
- Manual: the C10 and C17 walkthroughs in Phase 7
- Evidence: C28 to C35 pass, and steps 1 to 9 keep their headings

- [X] T011 [US1] Add "Before the first fix: read the findings together" between steps 3 and 4 of `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, from the contract; verify with C28 to C30 and C32 to C34
- [X] T012 [US1] Add the sentence on naming a rule to step 4 of `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`; verify with C31
- [X] T013 [P] [US1] Add `Bash(git log*)` and `Bash(wfctl corrections*)` to `allowed-tools` in `wfctl/agents/commands/pre-open.md`; verify with C35
- [X] T014 [P] [US1] Add `Bash(git log*)` and `Bash(wfctl corrections*)` to `allowed-tools` in `wfctl/agents/skills/design-passes/SKILL.md`; verify with C35
- [X] T015 [P] [US1] Add the sources `research.md` names to `wfctl/agents/skills/resolving-engineering-findings/references/sources.md`; verify by reading each entry against `research.md`, and with `uv run pytest -q tests/test_resolving_findings_skill.py`
- [X] T016 [US1] Validate User Story 1 with `uv run pytest -q tests/test_resolving_findings_skill.py` — merge gate

---

## Phase 4: User Story 2 - Advice that accounts for its own failures (Priority: P1)

**Goal**: When a correction to code fails after a reassessment, the agent reports it before it corrects anything else, and stops and asks under five conditions.

**Independent Test**: Read the installed text with a branch where a correction made after a reassessment caused a material defect. The text says to stop, ask, and give the count.

**Verification**:

- Automated: C1, C3, C4, C11 to C15, C25, C26, and C38 in `tests/test_delivery_convergence.py`
- Evidence: those cases pass, and C5 to C7 and C23 still pass

- [X] T017 [US2] Add "When a correction fails after a reassessment" to `wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md`, after "When corrections have caused two material defects", from the contract; verify with C1, C11 to C15, C25, C26, and C38
- [X] T018 [US2] Add situation 6 to step 1's list in `wfctl/agents/skills/resolving-engineering-findings/SKILL.md` (depends on T011 and T012, the same file); verify with C3 and C38
- [X] T019 [P] [US2] Add the pointer at the end of "Choose one" and at the end of reason 2 in `wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md`; verify with C4 and C38
- [X] T020 [US2] Validate User Story 2 with `uv run pytest -q tests/test_delivery_convergence.py`, and confirm that only the C2 cases from User Story 3 still fail — merge gate

---

## Phase 5: User Story 3 - Stopping never hides a risk (Priority: P1)

**Goal**: Stopping is an option the agent can recommend, and it never means accepting a defect or skipping required work.

**Independent Test**: Read the installed text with a failed history on work that does harm once it's used. The text leads to a different approach or holding the release.

**Verification**:

- Automated: C2, C14, and C23 in `tests/test_delivery_convergence.py`
- Evidence: the five existing options are unchanged (C5), and the sixth says it accepts no defect

- [X] T021 [US3] Change the sentence that introduces "Compare the options" and add stopping as the sixth option in `wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md` (depends on T017, the same file); verify with C2 and C5
- [X] T022 [US3] Validate User Story 3 with `uv run pytest -q tests/test_delivery_convergence.py` — merge gate

---

## Phase 6: User Story 4 - The first message is enough to decide from (Priority: P1)

**Goal**: The progress update and the decision brief carry the facts the maintainer needs, and link to the communication guide for the rest.

**Independent Test**: Write one message of each kind from the installed text. A reader can tell what failed, what could go wrong, whether a decision is needed, and what each answer permits.

**Verification**:

- Automated: C16 and C18 to C21 in `tests/test_delivery_convergence.py`
- Manual: the C22 walkthrough
- Evidence: both messages, recorded under `Implementation` in `test-plan.md`

The text for this story is "When you ask" and the progress update, which T017 adds.

- [X] T023 [US4] Check "When you ask" and the progress update in `wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md` against FR-018 to FR-024, and correct the text if one is missing; verify with C16 and C18 to C21
- [X] T024 [US4] [O28] Run `uv run wfctl install-skills`, then do the C22 walkthrough as step 4 of `quickstart.md` says: write the progress update for N8 and the decision brief for N10 from the installed text, and record both under `Implementation` in `test-plan.md`
- [X] T025 [US4] Validate User Story 4 with `uv run pytest -q tests/test_delivery_convergence.py tests/test_resolving_findings_skill.py` — merge gate

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: The amended record, the release note, the walkthroughs on the installed text, and the full checks.

- [X] T026 Change "five things" to "six things" and add the sixth item in `docs/architecture/findings-resolved-by-shared-method.md`, with an `amended` line in its `Log`; verify with `wfctl arch check-accept findings-resolved-by-shared-method` and `uv run wfctl arch check`
- [X] T027 Delete `exceptions/design-method/boundary.md` in this folder once `wfctl pre-open` prints the `rm` for it, since the amended record replaces that answer; verify with `uv run wfctl pre-open`
- [X] T028 [P] Add the release note in `changes/1346.change.md`; verify with `uv run --frozen --extra dev python .github/scripts/check_release_note.py`
- [X] T029 [O15, O26, O46, O50] Run `uv run wfctl install-skills`, then do the C10 walkthrough as step 2 of `quickstart.md` says, including one reading as `/plan-review` reaches the text. Fix the text if two rules disagree, and record the result under `Implementation` in `test-plan.md`
- [X] T030 [O23] Do the C17 walkthrough as step 3 of `quickstart.md` says: for every case, scenario, and edge case, record the sentence that settles it, the answer, and the expected answer, under `Implementation` in `test-plan.md`
- [X] T031 [O31] Do the C24 walkthrough: read `git diff "$(git merge-base origin/main HEAD)" -- wfctl/ wfctl.json` for a new review stage, checklist, pipeline step, or model call, and record the result in `test-plan.md`
- [ ] T032 Run `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, and `uv run wfctl verify --light` — merge gate
- [ ] T033 [O14, O35] Draft the PR body in the state folder from `.github/pull_request_template.md`, then do the C9 and C27 walkthroughs on it: AC6's validation stays open with its conditions, and nothing closes #1346. It carries the reasons in `exceptions/`, the plan sign-off, and the unrun cases
- [ ] T034 [O48] Do the C36 walkthrough: ask the maintainer to accept the amended record, and once they have, confirm the `Log` in `docs/architecture/findings-resolved-by-shared-method.md` shows it. This waits on a person and comes after the reviews

---

## Dependencies & Execution Order

- Phase 1, then Phase 2. T010 commits the failing tests, and every guidance task waits for it.
- Phases 3 to 6 run in order, because T011, T012, and T018 edit one file, and T017 and T021 edit another.
- T013, T014, T015, and T019 each edit their own file, so they can run in parallel with the task before them.
- Phase 7 comes last. T029 and T030 read the installed text, so they run after every guidance edit, and again if one of them changes the text.
- T034 waits on the maintainer. It holds only the PR.
- The full `wfctl verify` runs in the `full-verify` step, and the code and security reviews run in the `review` step.

## Parallel Example: User Story 1

```text
T013: allowed commands in wfctl/agents/commands/pre-open.md
T014: allowed commands in wfctl/agents/skills/design-passes/SKILL.md
T015: sources in references/sources.md
```

## Implementation Strategy

One PR. User Story 1 is the smallest useful part, but Stories 2 to 4 share one section and one set of tests, so splitting them would leave a PR whose tests fail. Everything is guidance text, and the maintainer reviews it as one change.

## Not in these tasks

- O13, O29, and O30 are escalated. The replays cost money and aren't approved, and normal deliveries come after the change ships. AC2 to AC5 stay open.
- O11 is reused, so C5 to C7 need no task beyond T001.
~~~~

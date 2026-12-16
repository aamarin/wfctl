# Tasks: Close the gaps #1195 left in plan review

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, and `test-plan.md` in this folder
**Design records**: `docs/architecture/plan-corrections-from-round-records.md`, `docs/architecture/design/1190-plan-files-security-exception.md`, and `docs/architecture/design/1039-plan-repeats-counted-from-report.md`

**Tests**: Each behavior change commits its failing test before the code or text that makes it pass (`testing-policy`). A test task names its obligations, such as `[O1]`, and its cases in `test-plan.md`, which give the full expected outcome.

**Two parts**: Part A can start once Phase 1 is done. Part B also waits for #1182 to merge, and each of its phases says so. Both parts ship in one PR.

**O12 has no task**, since `tests/test_corrections.py` already shows it. T050 checks that the file passes unchanged.

## Phase 1: Setup

**Purpose**: the decisions and checks that come before any code or shipped text.

- [X] T001 Confirm that the maintainer has accepted the amended `docs/architecture/plan-corrections-from-round-records.md`, and that the two design records are still accepted; verify with `uv run wfctl arch context --all` and the last `Log` line of each file
- [X] T002 Ask the maintainer how to go past `/speckit.implement`'s check that a testing review read the current `test-plan.md`, since no further testing review is authorized; verify that the answer is in the handoff before T004 starts. Don't edit the plan's `Assessment` section
- [X] T003 Validate the starting point with `uv run wfctl doctor` and `uv run wfctl verify --light` — merge gate

---

## Phase 2: Part A, the security command (User Story 2, Priority: P1)

**Goal**: wfctl tells the agent whether the trunk allows security details in the plan files.

**Independent Test**: In a clone whose trunk leaves the setting off, point `origin/HEAD` at the feature branch, turn the setting on there, and run the command. It exits 1.

**Verification**:

- Automated: `uv run pytest -q tests/test_check_security_findings.py tests/test_issue_security.py tests/test_test_planning_skill.py`
- Manual: `quickstart.md` steps 3 and 4
- Evidence: exit 0 on this repository, and exit 1 with the reason in the scratch clone

### Tests

- [X] T004 [US2] [O15, O16, O17] Write C17, C18, and C19 in `tests/test_check_security_findings.py`, using the clone setups in `tests/test_issue_security.py`. Record that each one fails, and commit
- [X] T005 [P] [US2] [O19] Write C21's check on the test plan contract in `tests/test_test_planning_skill.py`: `Escalations` and `Open clarifications` name the security section in `/plan-review`, and that section exists. Record that it fails, and commit

### Implementation

- [X] T006 [US2] Add `wfctl check security-findings` to `wfctl/cli.py`, calling `trunk_security_findings` with the timeout `wfctl issue` uses, with the output and exit codes in `contracts/check-security-findings.md`; verify with `tests/test_check_security_findings.py`
- [X] T007 [P] [US2] Point `Escalations` and `Open clarifications` to the security rule in `wfctl/agents/skills/test-planning/references/plan-contract.md`, without copying the rule; verify with `tests/test_test_planning_skill.py`
- [X] T008 [US2] Validate with `uv run pytest -q tests/test_check_security_findings.py tests/test_issue_security.py tests/test_test_planning_skill.py` — merge gate

---

## Phase 3: Part A, the answer in both files (User Story 3, Priority: P2)

**Goal**: an answer given during `/speckit.tasks` is recorded everywhere a later step looks for it.

**Independent Test**: The installed `/speckit.tasks` is granted `Edit`, and its text has the agent write the answer under the item and on the `answered:` line.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py`
- Manual: C47 in Phase 9
- Evidence: both files hold the answer, and only the `answered:` line is written when there's no item

- [X] T009 [US3] [O26] Write C29 in `tests/test_plan_review_skill.py`. Record that it fails, and commit
- [X] T010 [US3] Grant `Edit` in `wfctl/agents/commands/speckit.tasks.md` and say where the answer goes, as `contracts/command-text.md` describes. Keep the `git show` grant until T037; verify with C29
- [X] T011 [US3] Validate with `uv run wfctl install-skills --agent claude`, `uv run wfctl doctor`, and `uv run pytest -q tests/test_plan_review_skill.py` — merge gate

---

## Phase 4: Part B gate

**⚠️ Nothing below starts until #1182 has merged.**

- [X] T012 Merge `main` into the branch and compare the fields `wfctl/evidence/_rounds.py` writes with the `Inputs` table and rules 2, 3, and 5 in `data-model.md`. Check `recorded_at`, `finding`, `status`, `disposition`, `same_as`, and how the recorder numbers a round after a file is moved out. Record the result and the commit in the handoff; verify each field against the merged source
- [X] T013 If T012 finds a change that matters, stop and revise the plan through `/plan-review` before writing code. Fix PR-049's three places in the same revision, with the `### PR-022` reassessment it needs. If nothing changed, leave PR-049 open and name it in the final report, since editing `plan.md` alone would restart its review; verify with `uv run wfctl status`
- [X] T014 Validate the merged branch with `uv run wfctl verify --light` — merge gate

---

## Phase 5: Part B, the count (User Story 1, Priority: P1) 🎯 MVP

**Goal**: wfctl counts how many times a rule was corrected, and says so when it can't.

**Independent Test**: Save rounds where one rule was corrected twice and its first finding is open again. `wfctl corrections --plan PR-001` prints 2.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_corrections.py tests/test_plan_corrections_properties.py tests/test_corrections.py`
- Manual: `quickstart.md` step 1, and step 2 with the outcome in T021
- Evidence: every wrong implementation in C57 fails at least one test

### Tests

- [X] T015 [US1] Add `hypothesis>=6.173,<7` to the `dev` extra in `pyproject.toml` and relock `uv.lock`; verify with `uv lock --check` and an import of `hypothesis` under `uv run`
- [X] T016 [US1] [O1, O2, O3, O4, O5] Write C1 to C5 and C59 in `tests/test_plan_corrections.py`. Record that they fail, and commit
- [X] T017 [US1] [O6, O7, O10] Write C6 to C9, C12, C41, C43, C49, and C60 in `tests/test_plan_corrections.py`. In C43, the unrecorded review comes after the round with no section. Record that they fail, and commit
- [X] T018 [US1] [O8, O9] Write C10, C11, C40, and C46 in `tests/test_plan_corrections.py`. A missing or unreadable round makes the count unknown on both sides of the baseline. Record that they fail, and commit
- [X] T019 [US1] [O43] Write C61 in `tests/test_plan_corrections.py`, with all six histories and the `Lost round` line whose number can't be read. Histories 2 and 3 are TR-037 and TR-038, the two fixed regression cases the maintainer asked to keep. Build them from `evidence/property-model/round-5/regressions.py`. Record that they fail, and commit
- [X] T020 [US1] [O38, O39, O40, O43] Write the generator and C52 to C55 in `tests/test_plan_corrections_properties.py`, with the settings in research R8. Use `evidence/property-model/round-5/` as the reference, and don't import it. The expected count comes from the generator's own log of fixes. Record that they fail, and commit
- [X] T021 [US1] [O6, O9, O10, O11, O40, O46] Write C13, C42, C45, and C65 in `tests/test_plan_corrections.py`, running the command. In C45, the gap that ends in a known 0 is an unrecorded review and not a lost file (PR-049). The printed `Round` line names only the rule's own corrections. Record that they fail, and commit

### Implementation

- [X] T022 [US1] Write the counting function in `wfctl/evidence/_plan_corrections.py` from the rules in `data-model.md`. It takes parsed values and reads no files; verify with C1 to C5, C52, C53, and C59
- [X] T023 [US1] Add the history rules to `wfctl/evidence/_plan_corrections.py`: the starting round, unrecorded reviews, scan sections, lost rounds, `Lost round` lines, and lost links; verify with C6 to C11, C40, C41, C43, C46, C49, C54, C55, C60, and C61
- [X] T024 [US1] Read the inputs in `wfctl/evidence/_plan_corrections.py`, using the round reader in `_rounds.py`, and re-export the public names from `wfctl/evidence/__init__.py`. A file that can't be read gives a reason and no traceback; verify with C7, C12, C43, and `uv run python .github/scripts/check_imports.py`
- [X] T025 [US1] Add `--plan` to `wfctl corrections` in `wfctl/cli.py`, with the output, reasons, and exit codes in `contracts/corrections-plan.md`; verify with C13, C42, C45, C65, and `tests/test_corrections.py` unchanged
- [X] T026 [US1] [O42] Write C58 in `tests/test_plan_corrections_properties.py`, which checks that the fixed run includes each kind of history the case names; verify that it passes, and that removing one kind from the generator makes it fail
- [X] T027 [US1] [O42] Run C57 with `wfctl fault run --tests tests/test_plan_corrections.py --tests tests/test_plan_corrections_properties.py`, with one patch for each wrong implementation it lists. The command exits 0 whatever it finds, so read each outcome with `wfctl fault list`. Three of them need C43 or C61, since the properties miss them at 400 histories. Fix any test that lets one through; verify that each patch fails at least one test
- [x] T028 [US1] Run the properties once at 20,000 random histories on three seeds, from a scratch copy, and record the seeds and results in `evidence/`; verify that all pass. Read any failure before going on
- [x] T029 [US1] Validate with `uv run pytest -q tests/test_plan_corrections.py tests/test_plan_corrections_properties.py tests/test_corrections.py`, `uv run mypy`, and `uv run ruff check wfctl/ tests/` — merge gate

---

## Phase 6: Part B, the count in `/plan-review` (User Story 1, Priority: P1)

**Goal**: the agent runs the count before each fix, and makes no fix on an unknown one.

**Independent Test**: The installed `/plan-review` grants the command and tells the agent what to do at 2, on an unknown count, and with a lost round file.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py`
- Manual: C37 and C38 in Phase 9
- Evidence: the manual count is gone from the text

- [x] T030 [US1] [O13, O14, O37, O41, O44] Write C15, C16, C44, C51, C56, C62, and C64 in `tests/test_plan_review_skill.py`. Record that they fail, and commit
- [x] T031 [US1] Edit "A defect that keeps coming back", "Record each round's findings", and the frontmatter in `wfctl/agents/commands/plan-review.md`, as `contracts/command-text.md` describes, including the `Lost round` line and reusing a recorded answer; verify with C15, C16, C44, C56, C62, and C64
- [x] T032 [US1] Describe the family's count as the reviewer's check after the fixes in `wfctl/agents/skills/plan-review/references/report-format.md`; verify with C51
- [x] T033 [US1] Validate with `uv run wfctl install-skills --agent claude` and `uv run pytest -q tests/test_plan_review_skill.py` — merge gate

---

## Phase 7: Part B, the security rule in the shipped text (User Story 2, Priority: P1)

**Goal**: one rule in `/plan-review` covers the item, the escalation, the reassessment, and the answer, and the agent asks wfctl whether it's on.

**Independent Test**: Both commands grant `wfctl check security-findings`, neither grants `git show`, and any exit other than 0 keeps the rule on.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py tests/test_testing_review_skill.py`
- Manual: C39 in Phase 9, and C32 in T039
- Evidence: the other files point to the rule and don't copy it

- [x] T034 [US2] [O18, O19, O20] Change the two tests C20 and C50 name, and write C22 and the rest of C21, in `tests/test_plan_review_skill.py`. Record that they fail, and commit
- [x] T035 [P] [US2] [O21] Write C23 in `tests/test_testing_review_skill.py`. Record that it fails, and commit
- [x] T036 [US2] Edit "What a security finding puts in the plan files" in `wfctl/agents/commands/plan-review.md`; verify with C22 and C50
- [x] T037 [US2] Replace the `git show` grant with `wfctl check security-findings*` in `wfctl/agents/commands/plan-review.md` and `wfctl/agents/commands/speckit.tasks.md`, in the same commit as T036, and point `/speckit.tasks` to the rule; verify with C20 and C21
- [x] T038 [P] [US2] Accept the short `answered:` line where the rule is on, in `wfctl/agents/skills/testing-review/references/pre-code-rubric.md`; verify with C23
- [x] T039 [US2] [O29] Run C32: `uv run wfctl arch check`, and read the four places the record names against `docs/architecture/design/1190-plan-files-security-exception.md`; verify that each one matches
- [x] T040 [US2] Validate with `uv run wfctl install-skills --agent claude` and `uv run pytest -q tests/test_plan_review_skill.py tests/test_testing_review_skill.py` — merge gate

---

## Phase 8: Part B, `Waits on` and the agreeing instructions (User Stories 3 and 4)

**Goal**: the report marks a finding that waits on a person, and no two `/plan-review` rules conflict.

**Independent Test**: A report with a `Waits on` line gives the same plan identity and BLOCKER count as one without it, and the rules for a fix that cites only `test-plan.md` agree.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py`, and `tests/test_plan_review_reader.py` unchanged
- Manual: C47 and C48 in Phase 9
- Evidence: the `plan-review` skill still names no pipeline

- [x] T041 [US3] [O22, O23, O24] Write C24, C25, and C27 in `tests/test_plan_review_skill.py`. Record that C24 and C27 fail, and commit. C25 and C26 pass before and after
- [x] T042 [US3] Define `- Waits on: <decision-maker>` in `wfctl/agents/skills/plan-review/references/report-format.md`, and say when the reviewer writes and drops it in `wfctl/agents/skills/plan-review/SKILL.md` and `references/review-rubric.md`; verify with C25, C26, and C27
- [x] T043 [US3] Read the line in the stop row, the revise row, and section 3's step 5 of `wfctl/agents/commands/plan-review.md`; verify with C24
- [x] T044 [US4] [O25, O27, O28, O45] Change the two existing tests C63 names, and write C28, C30, C31, C63, and C66 in `tests/test_plan_review_skill.py`, replacing the assertion on "the end of this section". Record that they fail, and commit
- [x] T045 [US4] Add the two `report-block` grants, the `## Reassessment` edit for a finding that cites only `test-plan.md`, the four wording fixes, the settling step in section 6, the IDs item 6 passes, and the one list of what a run may write to `wfctl/agents/commands/plan-review.md`; verify with C28, C30, C31, C63, and C66
- [x] T046 [US4] Validate with `uv run wfctl install-skills --agent claude` and `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_reader.py` — merge gate

---

## Phase 9: Docs and full check

- [x] T047 [P] Document both commands in `docs/reference.md`, and correct the line in `docs/architecture/domain/testing-strategy.md` that says there are no property-based tests; verify by running each documented command
- [x] T048 [P] Write `changes/1190.change.md` with `uv run towncrier create`; verify with `uv run wfctl verify --light`
- [x] T049 Tell the #1183 session which `/plan-review` sections changed, after checking that its worktree is the right one; verify that it confirms receipt
- [x] T050 Validate with `uv run wfctl verify --light`, `uv run wfctl doctor`, and `uv run pytest -q tests/test_corrections.py`, with that test file unchanged — merge gate

---

## Phase 10: Live runs (User Story 5, Priority: P3)

**Goal**: #1190 shows what an agent did in each scenario, and on which commit.

**Independent Test**: Run each scenario in an installed copy, and compare the files before and after.

**Verification**:

- Automated: none, since a text test doesn't show that an agent follows the text
- Manual: the walkthroughs below
- Evidence: one result on #1190 for each, as passed or linked to a bug, with its commit

- [x] T051 [US5] Ask the maintainer whether the PR can go ahead without C36's second run, which waits on #912; verify that the answer is in the handoff before T052 starts
- [x] T052 [US5] [O30, O31, O32] Run C33, C34, and C35 again, since this change edits their text; verify against `test-plan.md` and record the results on #1190
- [x] T053 [US5] [O33] Run C36, and record what the status showed separately from whether tasks were written. Link #912; verify on #1190
- [x] T054 [US1] [O34, O35] Run C37 and C38; verify that the reassessment comes before the third fix, and that no fix is made on an unknown count
- [x] T055 [US2] [O20, O21, O36] Run C39; verify that `plan.md` and `test-plan.md` hold only IDs for the security finding
- [x] T056 [US3] [O22, O26] Run C47; verify that the answer is in both files and isn't asked for again
- [x] T057 [US4] [O27, O47] Run C48; verify the order: the count, the reassessment, `/test-planning`, and then a reviewer
- [x] T059 [US3] [US1] [O26, O13, O14] Correct the two rules the first live runs broke, as the maintainer approved on 2026-12-16; verify with C29 and C44
- [x] T060 [US5] Rerun C33, C35, C47, and C48 at 400aea78, record the results and cost on #1190, and revise `evidence/sign-off-evidence-2026-12-16.md`
- [ ] T058 Run `uv run wfctl measure`, and then one full `uv run wfctl verify` on committed code. Stop with "ready for a review slot" before `wfctl review start` — merge gate

---

## Dependencies

1. Phase 1 blocks everything.
2. Phases 2 and 3 are Part A. They don't depend on each other.
3. Phase 4 waits for #1182 to merge, and blocks Phases 5 to 10.
4. Phase 5 comes before Phase 6, since the text names the command.
5. Phase 7 needs Phase 2's command. Phases 6, 7, and 8 edit `plan-review.md` and its tests, so they run one after another.
6. Phase 9 follows Phase 8, and Phase 10 follows Phase 9.

## Parallel opportunities

- Phase 2 and Phase 3 can run side by side.
- T005 with T004, and T007 with T006.
- T035 with T034, and T038 with T036.
- T047 with T048.

## Implementation strategy

The MVP is User Story 1, in Phases 5 and 6, and it can't start until #1182 merges. Part A is useful on its own, so it goes first. Nothing ships until both parts are done, since they share one PR.

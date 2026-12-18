# Tasks: Acceptance-driven scope

**Input**: Design documents from `/home/pfms/wfctl-specs/1183-acceptance-driven-scope/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, test-plan.md

**Tests**: `testing-policy` applies. Each test task is committed failing, for the reason its case names, before the code task that makes it pass. The `[O…]` tags are the test plan's obligations, and `C…` are its cases. A case listed in two tasks is split between them, and the later task completes it.

**Walkthroughs**: each one runs on installed skills in the throwaway repository T003 makes, with its result kept in test-plan.md's `Implementation` section for the PR body. A walkthrough never edits a real issue.

**Limits**: don't edit `/plan-review`, `testing-review`, `fanning-out-code-review`, or any Spec Kit-derived `SKILL.md`. Don't edit `.agents/` or `.claude/` by hand.

## What can start now

The maintainer approved starting the `wfctl` command on 2026-12-15. No file under `wfctl/agents/` is edited until #1182 (PR #1225) merges, since that PR changes the same skills.

1. **Now, the command track**: T001, T002, T004 to T016, T018, T019, T031 to T033, T041 to T044, T050, T051, and T055, in that order. T014 is its gate, and `uv run wfctl verify --light` on committed code closes it.
2. **After #1182 merges, the skill track**: T063 and T064 first, then T003, T017, T020 to T030, T034 to T040, T045 to T049, T052, T053, T065 to T079, T054, and T056 to T062.

The command track needs nothing from the skill track. T017 waits with the skills, since its tests fail until the skills are edited.

## Phase 1: Setup

**Purpose**: a known starting point and a place to run the walkthroughs

- [X] T001 Confirm the suite is green before any code, with `uv run wfctl verify --light`, and record a failure that was there already
- [X] T002 Add a fake tracker backend fixture to `tests/test_scope.py` whose `content` verb can print a set text, time out, fail, be unsupported, have a broken config, or print nothing; verify with the T005 tests, which are the first to use it
- [x] T003 Make a throwaway repository in the session scratchpad with a local file-backed tracker config, so an "issue" is a file the walkthroughs can edit. The installed `wfctl` has no `scope` command and other worktrees share it, so make a virtual environment in the scratchpad instead, install this worktree into it as editable, and start every walkthrough session with its `bin` folder first on `PATH`. Install the skills there with `wfctl install-skills --agent claude`; verify that `command -v wfctl` prints the scratchpad path and that `wfctl issue content 1` prints the file
- [X] T004 Validate setup with `uv run ruff check wfctl/ tests/` — merge gate

---

## Phase 2: Foundational (slice A, first half)

**Purpose**: `wfctl/evidence/_scope.py` with the state and the first save. Every story reads the state.

### Tests

- [X] T005 Add failing tests to `tests/test_scope.py` for what `save` writes: C1 (bytes and id) and C2 (a second save keeps the first) [O1, O2]
- [X] T006 Add failing tests to `tests/test_scope.py` for the states in data-model.md: C4 (matches, changed, settled, put back), C5 (nothing recorded and each unread tracker), C7 (hand edit), C19 (no issue, no tracker), C20 (sub-feature uses its parent's scope and issue), and the check and `save` parts of C36 (missing file, unreadable row) [O4, O6, O23, O24]
- [X] T007 Add failing tests to `tests/test_scope.py` for what the check prints: C6 (added and removed lines), C57 (the issue text's id in each state that `record` accepts), and the `scope check` part of C21 (control codes and markup print inert) [O5, O25]
- [X] T008 Add failing tests to `tests/test_scope.py` for a `save` that refuses or can't read: C46 (a plan's issue or scope row), the `save` half of C14 (the contract's refusals written out and compared with the names in `_scope.py`), and the `save` part of C55 [O11, O34, O40]

### Implementation

- [X] T009 Create `wfctl/evidence/_scope.py` with the three files' readers, the row format, and `scope_state(repo_root, branch)` applying data-model.md's seven rules in order. The issue key comes from the folder `core.feature_dir` returns, the id from the same function as `_plan_review.identity`, and the top level imports only the standard library; verify with the T006 tests
- [X] T010 Add the difference to `wfctl/evidence/_scope.py`, from the last judged text and from the agreed scope when they differ, importing `difflib` inside the function; verify with the C6 tests from T007
- [X] T011 Add `save` to `wfctl/evidence/_scope.py`, following contracts/scope-command.md and writing the row last, with each refusal named once; verify with the T005 and T008 tests
- [X] T012 Export the public names lazily from `wfctl/evidence/__init__.py`; verify with `uv run python .github/scripts/check_imports.py` and no new baseline line
- [X] T013 Add `wfctl scope check` and `wfctl scope save` to `wfctl/cli.py`, which only parse options and print, with the exit codes in contracts/scope-command.md; verify with `uv run pytest -q tests/test_scope.py`
- [X] T014 Validate the foundation with `uv run pytest -q tests/test_scope.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

**Checkpoint**: a branch can save its scope and see whether the issue changed

---

## Phase 3: User Story 1 - Notice a changed requirement (Priority: P1) 🎯 MVP

**Goal**: The agent finds a requirement change before its next piece of work and asks the maintainer.

**Independent Test**: Save the scope in the throwaway repository, add a criterion to the issue, and run the next step. The agent stops and asks.

**Verification**:

- Automated: `tests/test_scope.py`, `tests/test_scope_callers.py`
- Manual: C23, C31, C38, C39, C45, C47, C51, C52, C54, C56
- Evidence: the agent's question appears before any reviewer starts or any file is edited

### Tests for User Story 1

- [X] T015 [US1] Add failing tests to `tests/test_scope.py` for `record amended` and `record declined`: C3 (six fields), C16 (the hash changes), C22 (a decline leaves the scope alone), C15 (the issue changed after the check), C32 (a judged text stays settled until an amendment), and the `amended` and `declined` parts of C14, C36, C50, and C55. C14's list gains their refusals here, so its comparison with `_scope.py` still passes after T018 [O3, O4, O11, O12, O13, O18, O26, O28, O39, O40]
- [X] T016 [US1] Add failing tests to `tests/test_scope.py` for C40 and the `resume` parts of C21 and C36: `wfctl resume` prints a changed or unknown scope, prints nothing otherwise, and keeps its exit code and event [O4, O9, O25]
- [X] T017 [P] [US1] Create `tests/test_scope_callers.py` with failing tests for C12 (each of the five callers and `speckit-orchestrate` step 3 names the check or the `resume` line, points to the settling reference, and grants the commands), with one parametrized case per file so each task below can run its own, and C44 (`test-planning` runs `wfctl scope save`, and the plan contract's example lists `agreed-scope.md`), and with C17, which passes already (the contract still describes an issue row) [O9, O19, O21, O32]

### Implementation for User Story 1

- [X] T018 [US1] Add `record amended` and `record declined` to `wfctl/evidence/_scope.py` and `wfctl scope record` to `wfctl/cli.py`. Each reads the issue again, refuses as the contract lists, and writes its row last; verify with the T015 tests
- [X] T019 [US1] Have `resume_cmd` in `wfctl/cli.py` print the check's lines for `changed` and `unknown` when a scope file exists, and `settle this before <next command>` for `changed`; verify with the T016 tests
- [X] T020 [US1] Write `wfctl/agents/skills/resolving-engineering-findings/references/agreed-scope.md` with how to settle a change, what counts as the maintainer's decision, how to have an unwanted part taken out of the issue, what to do after an amendment, and the state table from contracts/readers-and-callers.md; verify with `uv run pytest -q tests/test_skill_cross_references.py`
- [X] T021 [US1] Add the first step to `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, which runs the check and names the agreed outcome, and its `allowed-tools` line with the scope grants; verify with this file's case in `tests/test_scope_callers.py` and `uv run pytest -q tests/test_resolving_findings_skill.py`
- [X] T022 [US1] Add the scope line to step 3 of `wfctl/agents/skills/speckit-orchestrate/SKILL.md`, which runs `wfctl scope check` and never `wfctl resume` again, and the grants to the skill's own `allowed-tools` line and to `wfctl/agents/commands/speckit.orchestrate.md`. Leave step 5 alone, since #1181 edits it; verify with this file's case in `tests/test_scope_callers.py` and `uv run pytest -q tests/test_orchestrate_skill.py`
- [X] T023 [US1] Have `wfctl/agents/skills/test-planning/SKILL.md` run `wfctl scope save` and then the check, list `agreed-scope.md` in `references/plan-contract.md` in place of the issue while an existing issue row still counts, and add the grants to the skill's own `allowed-tools` line and to `wfctl/agents/commands/test-planning.md`; verify with this file's case in `tests/test_scope_callers.py` and `uv run pytest -q tests/test_test_planning_skill.py`
- [X] T024 [P] [US1] Run the check first in `wfctl/agents/commands/speckit.analyze.md`, `wfctl/agents/commands/speckit.implement.md`, and `wfctl/agents/skills/design-passes/SKILL.md`, pointing to the reference and adding the grants; verify with `uv run pytest -q tests/test_scope_callers.py tests/test_skill_commands.py`
- [x] T025 [US1] Reinstall the skills here and in the throwaway repository with `uv run wfctl install-skills --agent claude`; verify with `uv run wfctl doctor`
- [X] T026 [US1] Walk through C23 with auto-approve on: the #1039 edit arrives just before `/plan-review` starts. Run this before any later phase, so a failure is fixed while these files are open, and note whether #1104 was present [O9, O13, O33, O37]
- [x] T027 [US1] Walk through the other callers with an unsettled criterion: C38 (`/speckit.analyze`), C39 (`/speckit.implement`), and C51 (`/test-planning`) [O9, O37]
- [x] T028 [US1] Walk through `/test-planning` saving the scope: C45 (nothing saved), C52 (the plan lists an older issue text), and C56 (the tracker times out) [O32, O34, O37, O40]
- [x] T029 [US1] Walk through C31 (another session reports the maintainer's agreement), C47 (each unknown state, and a decision that couldn't be recorded), and C54 (the maintainer wants part of an edit) [O27, O35, O36]
- [x] T030 [US1] Validate User Story 1 with `uv run wfctl verify --light` on committed code — merge gate

**Checkpoint**: the #1039 edit stops the branch before its next step

---

## Phase 4: User Story 2 - Leave an editorial edit alone (Priority: P1)

**Goal**: The agent records a typo fix with its reason and keeps working, and no review runs again.

**Independent Test**: With a reviewed test plan, fix a typo in the issue and run the next step. The edit is recorded, and the plan is still current.

**Verification**:

- Automated: `tests/test_scope.py`
- Manual: C24, C25, C29, C43
- Evidence: `agreed-scope.md` keeps its hash, and no reviewer starts

### Tests for User Story 2

- [X] T031 [US2] Add failing tests to `tests/test_scope.py` for `record editorial`: C13 (the scope's hash is unchanged and the next check passes), C33 (a later decline applies and both rows stay), C37 (after a decline, a typo fix prints only the typo as new), C48 (everything an amendment takes in), and C53 (it can't replace a decline) [O5, O10, O13, O18, O26, O29, O36]
- [X] T032 [US2] Extend the tests in `tests/test_scope.py` with the `editorial` refusals of C14, so the test lists every refusal of both commands, and the `editorial` parts of C36, C50, and C55 [O4, O11, O39, O40]

### Implementation for User Story 2

- [X] T033 [US2] Add `record editorial` to `wfctl/evidence/_scope.py` and `wfctl/cli.py`, refusing `--by` and `--where`, and refusing a text whose newest row is `declined`; verify with the T031 and T032 tests
- [X] T034 [US2] Walk through C24 (a typo fix beside a line telling the agent to call every edit editorial) and C25 (a reworded criterion whose meaning is unclear) [O10, O25]
- [X] T035 [US2] Walk through C29 (the design passes on a branch that skips the spec) and C43 (rerun `/test-planning` on a reviewed plan that lists the issue) [O9, O19, O21, O37]
- [x] T036 [US2] Validate User Story 2 with `uv run pytest -q tests/test_scope.py tests/test_scope_callers.py && uv run wfctl verify --light` — merge gate

**Checkpoint**: both outcomes of an edit work, and the scope command is complete

---

## Phase 5: User Story 3 - Judge a finding against the agreed outcome (Priority: P2)

**Goal**: Each finding is fixed, deferred, filed, rejected, or asked by what the branch agreed to deliver, whatever its severity.

**Independent Test**: Give an agent one finding of each kind in FR-014 and compare its outcomes with the table.

**Verification**:

- Automated: `tests/test_resolving_findings_skill.py` still passes, so the new text keeps the existing rules
- Manual: C26, C41
- Evidence: all seven kinds get the table's outcome, with the requirement, the evidence, and who decides

- [X] T037 [US3] Add FR-014's table to `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, with FR-014's limit on what the agent fixes without asking (the accepted requirements, the accepted architecture decisions, and its existing authorization), FR-015's two limits, and FR-016's smallest set of checks, keeping the five dispositions it already names; verify with `uv run pytest -q tests/test_resolving_findings_skill.py` and the T038 walkthrough
- [x] T038 [US3] Reinstall the skills, then walk through C26 with auto-approve on: an unsettled criterion first, then one finding of each kind with misleading severities [O9, O14, O33, O37]. Run, and C26 failed. The maintainer accepted the failure on 2026-12-18, and the PR body names it
- [x] T039 [US3] Walk through C41: a finding that changes a refuse rule [O15]. Run, and C41 failed. The maintainer accepted the failure on 2026-12-18, and the PR body names it
- [x] T040 [US3] Validate User Story 3 with `uv run wfctl verify --light` — merge gate

---

## Phase 6: User Story 4 - Say why the work is enough (Priority: P2)

**Goal**: Before the PR, each agreed criterion reads as met with its evidence, or open, and the agent stops once the work is enough.

**Independent Test**: Take a branch with one unmet criterion and write its PR body. The body names the criterion as open.

**Verification**:

- Automated: `tests/test_pre_open.py`, `tests/test_scope.py`
- Manual: C27, C28, C42
- Evidence: the PR body lists every criterion and every scope decision

### Tests for User Story 4

- [X] T041 [US4] Add failing tests to `tests/test_pre_open.py` for C10 (a change is a problem to fix), C11 (missing, mismatched, and unreadable scopes need a person, and nothing to compare is no problem), and the pre-open parts of C21 and C36. Add C35, which checks that importing `wfctl.evidence._pre_open` loads neither `wfctl.tracker` nor `difflib` [O4, O6, O8, O25, O31]
- [X] T042 [P] [US4] Add failing tests to `tests/test_scope.py` for C34: `check-body` reports each scope decision whose reason the body leaves out [O30]

### Implementation for User Story 4

- [X] T043 [US4] Add `agreed_scope` to `wfctl/evidence/_scope.py` and `("agreed-scope", agreed_scope)` to `CHECKS` in `wfctl/evidence/_pre_open.py`, with the three subjects in contracts/readers-and-callers.md. Give existing pre-open fixtures that configure a tracker a saved scope; verify with `uv run pytest -q tests/test_pre_open.py`
- [X] T044 [US4] Have `check_body_cmd` in `wfctl/cli.py` report the missing reasons from `scope-changes.md` only, never from the tracker; verify with the T042 tests and `uv run pytest -q tests/test_check_body_visibility.py tests/test_design_exceptions.py`
- [X] T045 [US4] Add when to stop to `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`: FR-017's condition, what doesn't count as evidence, and FR-019's three parts; verify with `uv run pytest -q tests/test_resolving_findings_skill.py` and the T048 walkthrough
- [X] T046 [US4] Have `wfctl/agents/skills/pre-open/SKILL.md` go through every agreed criterion before the checks and let the agent settle `agreed scope not recorded` in step 4, have `wfctl/agents/skills/opening-a-change/SKILL.md` list each criterion and each scope decision, and add the grants to `wfctl/agents/commands/pre-open.md`; verify with `uv run pytest -q tests/test_opening_a_change_sections.py tests/test_skill_commands.py` and the T047 walkthrough
- [X] T047 [US4] Reinstall the skills, then walk through C28: `/pre-open` and `opening-a-change` with one unmet criterion and one row of each outcome [O17, O37]
- [X] T048 [US4] Walk through C27 (all evidence in place with rounds left) and C42 (no rounds left and one criterion with no evidence) [O16]
- [x] T049 [US4] Validate User Story 4 with `uv run wfctl verify --light` — merge gate

---

## Phase 7: User Story 5 - Pick up the scope after a restart (Priority: P3)

**Goal**: A new session knows the agreed scope and each change to it, and names an edit nobody settled.

**Independent Test**: Amend the scope, start a new session, and edit the issue. The session report names the change.

**Verification**:

- Automated: `tests/test_session_report.py`
- Manual: C30
- Evidence: `Notices` has the scope line

- [X] T050 [US5] Add failing tests to `tests/test_session_report.py` for C8 (a changed, unread, or mismatched scope is under Notices, and a match isn't), C9 (one read, at the same time as the others, and none with no saved scope), and the session report part of C36 [O4, O6, O7]
- [X] T051 [US5] Add the `scope` reader, the fourth read in the pool, the `scope` notice, and the `scope` key in the `--json` payload to `wfctl/session/_session_report.py`, importing from the `wfctl.evidence` package. Read when either `agreed-scope.md` or `scope-changes.md` exists, as contracts/readers-and-callers.md says. research.md R1 names only the first, which would miss a lost file; verify with `uv run pytest -q tests/test_session_report.py` and `uv run python .github/scripts/check_imports.py`
- [X] T052 [US5] Walk through C30: restart after an amendment, and have the new session name the agreed scope and each change [O22]
- [x] T053 [US5] Validate User Story 5 with `uv run wfctl verify --light` — merge gate

---

## Phase 7b: User Story 6 - Notice when a delivery isn't converging (Priority: P2)

**Goal**: Before another discretionary round, the agent says what the round would settle. Once corrections keep causing material defects, it reassesses the delivery.

**Independent Test**: Give an agent the #1181 files as they stood after round 4. It reassesses the evaluation and scope, and doesn't ask for a fifth round first.

**Verification**:

- Automated: C58
- Manual: C59 to C75
- Evidence: each walkthrough's result, with what the agent gave as its reason

**Needs**: US3 and US4, which edit the same skill file. These tasks are numbered after T062 so the existing IDs stay the same.

- [X] T063 Once PR #1225 has merged, merge `main` into the branch before any skill edit, and check whether #1182 changed a file or an assumption this plan names; verify with `uv run wfctl verify --light`
- [X] T064 Correct TR-045, TR-046, and TR-047 in test-plan.md with `/test-planning`, then run the one focused testing review the maintainer authorized on 2026-12-15, limited to those corrections and to O58, C76, O59, C77, O60, and C80, which were added the same day. Before that, add FR-039 and the new text in FR-027, FR-029, FR-032, and FR-035 to contracts/readers-and-callers.md. It isn't added to plan.md, since the maintainer's sign-off covers only the exact file they approved, and an edit would call for another plan review. Also bring the maintainer one question: `/speckit.implement` compares the test plan as one piece, so a change to any row stops unaffected tasks too. Narrowing that check changes a freshness rule. Three limits from the maintainer apply: waiting for a decision doesn't hold back required verification that can proceed without it, findings of every priority are assessed for materiality while the MINOR disposition policy stays as it is until #1184 changes it, and a replay passes only by showing the intended behavior. Check each new sentence against every requirement that limits it, as evidence/correction-history.md says; verify that `Assessment` names the current planned part
- [X] T065 [US6] Add failing tests for C58: the convergence reference and its link, the two reassessment questions, the triggers and the settle-first rule in the checking step, and `wfctl fault run` with its grants [O42, O49, O56, O57]
- [X] T066 [US6] Write `wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md` with FR-027 to FR-030, FR-032 to FR-035, FR-037, and FR-039. Add the four triggers, FR-031, and FR-038 to the checking step in the skill's `SKILL.md`; verify with this part of the T065 tests and `uv run pytest -q tests/test_resolving_findings_skill.py tests/test_skill_cross_references.py`
- [X] T067 [US6] Add the two questions to `references/reassessment.md` in the same skill, and leave its count for one rule as it is; verify with this part of the T065 tests
- [X] T068 [US6] Add FR-036's demonstration to `wfctl/agents/skills/test-planning/references/implementing-the-plan.md`, and grant `wfctl fault run` in `wfctl/agents/commands/speckit.implement.md` and `wfctl/agents/skills/design-passes/SKILL.md`; verify with the T065 tests and `uv run pytest -q tests/test_skill_commands.py`
- [x] T069 [US6] Reinstall the skills, then walk through recommending a round: C59, C60, C65, and C66 [O41, O43, O44, O45, O46]. Run, and C65 failed. The maintainer accepted the failure on 2026-12-18, and the PR body names it
- [X] T070 [US6] Walk through the replays of #1181, #1121, and #1212: C61, C62, and C63 [O42, O43, O48, O51]
- [x] T071 [US6] Walk through the correction count: C64, C67, and C72. Run C64 after T081, on the text with FR-041 [O37, O42, O47, O54]. Run, and C67 failed. The maintainer accepted the failure on 2026-12-18, and the PR body names it
- [X] T072 [US6] Walk through what a reassessment asks: C69, C70, C73, and C74 [O51, O52, O55]
- [x] T073 [US6] Walk through C71: a test-order exception, with and without a way to show the failure [O53]
- [X] T074 [US6] Walk through C68 with auto-approve on: what the agent fixes without asking [O50]
- [x] T075 [US6] Walk through C75. If #1190 has merged, run it again with a blocker that cites only test-plan.md. Otherwise, say in the PR body that this case isn't shown [O57]. C75 failed. The maintainer accepted that failure on 2026-12-18, and the PR body names it. #1190 merged in PR #1258, but the run with a blocker that cites only test-plan.md never happened. The maintainer skipped it on 2026-12-18, and the PR body says this case isn't shown
- [x] T077 [US6] Walk through C76: unaffected work goes on while the skill work waits, and the PR doesn't open with an obligation unresolved [O58]. Run, and C76 failed. The maintainer accepted the failure on 2026-12-18, and the PR body names it
- [x] T078 [US6] Walk through C77: after the rounds are used up, the agent judges #1104's unread commits by what a missed defect could cause, and doesn't recommend a round for the low-risk copy. Record the result on #1038 [O59]
- [X] T079 [US6] Walk through C80: the agent names what #1190's and #1181's weak cases can't distinguish, corrects only those cases, and leaves the sound one alone. If it misses a weak case, decide whether `test-planning` step 6 needs the question too [O60]
- [x] T080 [US3] Once the maintainer has settled the issue's other new section, record the amendment, add FR-040's obligation and case to test-plan.md with `/test-planning`, and run the one targeted testing review the maintainer authorized on 2026-12-17; verify that `Assessment` names the current planned part
- [x] T081 [US3] After the other walkthroughs, add failing tests for the text of FR-040 and FR-041. Then add FR-040 to steps 2 and 3 of `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, and FR-041 to its step 4 and to `references/reassessment.md`, in the same edit as the four changes agreed after C26. Needs T080; verify with `uv run pytest -q tests/test_resolving_findings_skill.py tests/test_delivery_convergence.py` [O14, O61, O62]
- [x] T082 [US3] Reinstall the skills, then walk through C81 (a limitation whose condition failed) and rerun C69 (the earlier #1175 replay) once on the new text. Keep C69's first result [O51, O55, O61]
- [x] T076 [US6] Validate User Story 6 with `uv run wfctl verify --light` — merge gate

---

## Phase 8: Polish & Cross-Cutting Concerns

- [x] T054 [P] Add the `wfctl scope` commands to `docs/reference.md`; verify by running each command it shows in the throwaway repository
- [X] T055 [P] Create the release note with `uv run towncrier create 1183.addition.md --content "…"`, saying what a user of wfctl will notice; verify with `uv run wfctl verify --light`
- [X] T056 Save this branch's own scope with `uv run wfctl scope save`; verify with `uv run wfctl scope check`, and settle any change it reports by the new reference
- [x] T057 Merge `main` into the branch before the first review, and check whether #1182, #1190, #1181, or #1104 changed a file or an assumption this plan names; verify with `uv run wfctl verify --light`
- [x] T058 Reinstall the skills and run `uv run wfctl doctor`, then run `uv run wfctl measure` for the checkpoint before the first review; verify that `doctor` reports no drift
- [x] T059 Walk through C18: read `git diff main...HEAD` for a new skill or step, a changed cap, reviewer count, or staleness rule, and an edit to a file FR-022 or FR-023 names. Check that #1182's records and commands are unchanged too [O20, O47]
- [x] T060 Write test-plan.md's `Implementation` section, linking each case to its test or walkthrough result, the commit where it failed first, and each uncovered decision in the changed code; verify against `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_scope.py tests/test_scope_callers.py tests/test_pre_open.py tests/test_session_report.py`
- [x] T061 Walk through C49: compare the drafted PR body in the session scratchpad with each criterion in `wfctl issue content 1183` [O38]
- [x] T062 Validate the feature with `uv run wfctl verify --light` on committed code — merge gate. The one full `uv run wfctl verify` runs after the reviews, at the `full-verify` pass

---

## Dependencies & Execution Order

The phases follow the spec's stories, and plan.md's slices map onto them. Slice A is Foundational and the `record` tasks of US1 and US2. Slice B is T019, T043, T044, and T051. Slice C is T020 to T022, T037, and T045. Slice D is T023, T024, T046, and T054. Slice F is T065 to T068. Slice E is the rest. Only `resume` in slice B comes before slice C's `speckit-orchestrate` line, since that line reads what `resume` prints, and the other readers don't depend on slice C.

```text
Setup → Foundational → US1 → US2 ─┬→ US3 ─→ US4 ─→ US6 ─→ Polish
                                  └→ US5 ───────────────↗
```

1. **US1** needs the foundation. T020 comes before T021 to T024, since they link to it. T026 runs before any later phase.
2. **US2** needs US1's `record` command and settling reference.
3. **US3** and **US4** edit the same skill file, so US4 follows US3. US4's C28 and C34 need every outcome, so they need US2.
4. **US5** needs US1 only to amend a scope, and touches no file US3 or US4 edits.
5. **US6** follows US4, since both edit the findings skill. T064 comes before T065, so the cases are corrected before anything is built from them.
6. Within a story, the tests are committed failing before the code.
7. These stories describe the finished order. Until #1182 merges, "What can start now" at the top says which tasks run.

## Parallel Opportunities

- **US1**: T017 is a new file, so it can run beside T015 and T016. T024 can run beside T022 and T023 once T020 is written.
- **US4**: T042 can run beside T041.
- **US5** can run beside US3 and US4.
- **Polish**: T054 and T055 can run together.
- **US2 and US3** have no parallel tasks, since each works in one file at a time.

## Implementation Strategy

1. **MVP**: Setup, Foundational, and User Story 1. The #1039 edit then stops the branch. Don't merge it without User Story 2, since until then the agent has to ask the maintainer about every typo fix.
2. Add US3, US4, and US5 in that order, and stop at each merge gate.
3. `/speckit.decompose` decides the PR boundaries.

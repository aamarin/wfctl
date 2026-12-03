---
description: 'Task list for #877, test planning before implementation'
---

# Tasks: Test planning before implementation

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`,
`contracts/test-plan-contract.md`, and `quickstart.md` in
`/workspaces/wfctl-specs/877-test-planning/`.
**Design records**: `docs/architecture/design/877-plan-records-input-identity.md`
(level 3) and `docs/architecture/test-plan-in-spec-folder.md` (level 2), both
proposed.

**Tests**: The work is markdown shipped as package data. One new test file,
`tests/test_test_planning_skill.py`, checks that the skill ships and that each
step names it. The walkthrough in `quickstart.md` checks how the skill reads,
as `AGENTS.md` asks for a change under `wfctl/agents/`.

**This feature has no test plan of its own yet.** The skill doesn't exist until
Phase 2 is done, so these tasks carry no obligation IDs. T030 writes this
feature's `test-plan.md` with the installed skill, and that plan becomes the
cross-boundary example.

## Rules every task follows

These come from the plan and from plan review's open findings, and they apply
to every wrapper task below:

1. A wrapper names the skill as `/test-planning`. The wrapper in
   `wfctl/agents/commands/test-planning.md` is what makes the name callable on
   every host, so `_MIRRORED_SKILLS` in `wfctl/cli.py` stays unchanged
   (plan review PR-012).
2. A wrapper whose step recomputes the identities adds to its `allowed-tools`
   line whichever of `Bash(cat*)`, `Bash(git hash-object*)`,
   `Bash(wfctl issue view*)`, and `Bash(wfctl feature-paths*)` it lacks. The
   recompute runs unattended, so a missing grant stops it (PR-003).
3. A step that needs the plan and finds no `test-plan.md` stops and runs
   `/test-planning`, and doesn't read the missing file as nothing to test
   (FR-017). Every wrapper section says this in one sentence.
4. No `speckit-*/SKILL.md` derived from Spec Kit is edited (FR-020), and no
   Python under `wfctl/` changes (FR-019).
5. Prose follows the repository's writing rules: short plain sentences, the
   reason for each rule beside it.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: The user story from `spec.md` the task belongs to

---

## Phase 1: Setup

**Purpose**: Read what the skill copies from, so the new files match the
existing ones.

- [X] T001 Read `wfctl/agents/skills/testing-strategy/SKILL.md`, `wfctl/agents/commands/testing-strategy.md`, and `tests/test_testing_strategy_skill.py` for the layout, frontmatter keys, and test style the new skill copies; verify by listing the frontmatter keys `tests/test_skill_frontmatter.py` requires
- [X] T002 Read `docs/architecture/scans/871-evaluation.md` lines 120-140 and 255-275 for P1 to P11's definitions and test shapes, and `docs/architecture/testing-policy.md` for the exemption rule and its wording; verify by noting each family's one-line definition and test shape for T005
- [X] T003 Validate Phase 1 by confirming `uv run pytest -q tests/test_skill_frontmatter.py tests/test_skill_cross_references.py` passes before any edit — merge gate

---

## Phase 2: Foundational (the skill and its command)

**Purpose**: The skill every story points at. No wrapper section can name it
until it ships.

- [X] T004 Create `wfctl/agents/skills/test-planning/references/plan-contract.md` from `contracts/test-plan-contract.md`, with the header, the ten sections in FR-003's order, each section's table, and the "How each step uses the plan" table. Change the plan review row to name the `/plan-review` command, per `plan.md §Where plan review's part goes`. State that an `Inputs` path is relative to the spec folder for files there and to the repository root otherwise, and that `cat` reads it from that root (PR-008); verify with T009
- [X] T005 [P] Create `wfctl/agents/skills/test-planning/references/techniques-and-families.md` with the five test design techniques (equivalence classes, boundary values, decision tables, state transitions, and error guessing from the families) and P1 to P11, each with its one-line definition and test shape, citing #871. Say that a repository's testing policy can add families in an accepted `testing-policy*` record, and that the plan gives each one a row (FR-006, PR-010); verify with T009
- [X] T006 Create `wfctl/agents/skills/test-planning/SKILL.md`: frontmatter as `testing-strategy` carries it, then short guidance in this order: when to run it on each route, how to choose the depth (FR-002 and FR-008), how to find the policy through `testing-policy*` records, how to compute the `Inputs` identities (`cat <path> | git hash-object --stdin`, and `wfctl issue view <n> | git hash-object --stdin`), the obligation, case, and escalation rules (FR-004, FR-005, FR-007), that IDs are never reused or renumbered, that only a person gives `accepted risk`, and that the planning agent never writes `Assessment` (FR-015). Name each file under `references/` by path; T020 and T030 add each example's path as they create it; verify with T009
- [X] T007 Create `wfctl/agents/commands/test-planning.md`, a short wrapper pointing at the skill as `testing-strategy.md` does, with `allowed-tools` granting `Read Glob Grep Write Edit Bash(cat*) Bash(git hash-object*) Bash(git show*) Bash(wfctl feature-paths*) Bash(wfctl issue view*) Bash(wfctl status*) Bash(wfctl arch context*)`; verify with T009
- [X] T008 Create `tests/test_test_planning_skill.py` with research R8's checks 1, 2, 3, and 5: the skill and wrapper ship with the frontmatter keys, `SKILL.md` names each reference and example and each one ships, the families reference names P1 to P11, and the plan contract lists FR-003's ten sections in order. Pin `NO_COLOR` if any check reads console output, and give each test a docstring naming the failure it catches; verify with T009
- [X] T009 Validate Phase 2 with `uv run pytest -q tests/test_test_planning_skill.py tests/test_skill_frontmatter.py tests/test_skill_cross_references.py tests/test_install_skills.py` — merge gate

**Checkpoint**: `/test-planning` exists and can be run by hand. `SKILL.md`
names only the files that exist, so T008's check 2 passes at every phase.

---

## Phase 3: User Story 1, plan the tests for a spec change (Priority: P1)

**Goal**: Each spec pipeline step seeds, refines, or reads the plan.

**Independent Test**: Run `/test-planning` on this feature and read the plan.
Every obligation has a source, a level, a disposition, and a case or a reason.

**Verification**: `tests/test_test_planning_skill.py` check 4 for the files in
this phase, T030's walkthrough, and T018.

- [X] T010 [P] [US1] Add a section to `wfctl/agents/skills/speckit-brainstorm/SKILL.md` saying that once `design.md` is written, the agent runs `/test-planning` to seed `test-plan.md` (FR-010); verify with T017
- [X] T011 [P] [US1] Add a section to `wfctl/agents/commands/speckit.specify.md` saying that after `spec.md` is written the agent recomputes the plan's identities and runs `/test-planning` to refine it, and add the missing grants from rule 2; verify with T017
- [X] T012 [P] [US1] Add the same refine section to `wfctl/agents/commands/speckit.clarify.md`, run after the clarifications are written, and add the missing grants; verify with T017
- [X] T013 [P] [US1] Add the same refine section to `wfctl/agents/commands/speckit.plan.md`, run after Phase 1's artifacts are written, and add the missing grants; verify with T017
- [X] T014 [P] [US1] Add a section to `wfctl/agents/commands/speckit.tasks.md` saying each test task names the obligation IDs it carries as `[O1, O4]` after its story label (FR-011), that every `planned` obligation gets a task or a reused test, and that retagging a task after implement starts changes the task's text, which wfctl matches on (PR-009). Add the missing grants; verify with T017
- [X] T015 [P] [US1] Add a section to `wfctl/agents/commands/speckit.analyze.md` that recomputes each `Inputs` identity and reports, at HIGH, each `planned` obligation no task or reused test carries and each input whose identity differs (FR-012), and add the missing grants; verify with T017 and T021
- [X] T016 [US1] Add check 4 to `tests/test_test_planning_skill.py`: each file in a parametrized list names `/test-planning`, and `wfctl/agents/skills/plan-review/SKILL.md` doesn't. The list starts with the six files T010 to T015 edit, and T019, T023, T027, and T031 each add the file they edit, so the suite stays green at every phase and ends with research R5's ten files, plan review's row moved to `wfctl/agents/commands/plan-review.md`; verify with T017
- [X] T017 [US1] Run `uv run pytest -q tests/test_test_planning_skill.py`; every check 4 case passes
- [X] T018 [US1] Validate Phase 3 with `uv run pytest -q` and `uv run ruff check wfctl/ tests/` — merge gate

**Checkpoint**: The spec route carries the plan from brainstorm to analyze.

---

## Phase 4: User Story 2, plan the tests for a no-spec change (Priority: P1)

**Goal**: The design passes run the skill, and the two no-spec examples exist.

**Independent Test**: Run the skill on #735 and on #699's fix, and read both
plans.

**Verification**: Check 4 for `design-passes`, and the two example plans read
against `quickstart.md` Cases 1 and 2.

- [X] T019 [US2] Edit step 4 of `wfctl/agents/skills/design-passes/SKILL.md` so the agent runs `/test-planning` before writing the failing test, and the plan's `Assessment` reads "Pending: no assessor runs before code on this route (#878)." (FR-016); verify with T017's check 4
- [X] T020 [US2] Walk the installed skill through `quickstart.md` Case 1 (#735) and Case 2 (#699, commit `3d967c6f`) after `uv run wfctl install-skills`. Write each plan in the session scratchpad, not in this feature's spec folder, and hash each input as it stood at that commit with `git show <commit>:<path> | git hash-object --stdin` (PR-005). Save the plans as `wfctl/agents/skills/test-planning/examples/non-behavioral-edit.md` and `examples/localized-bug.md`, each opening with one line naming the change and commit it plans, and add both paths to `SKILL.md`. Check Case 1's step 3 by switching an input to a path under `wfctl/agents/` and confirming the plan drops the exemption; verify with T022
- [X] T021 [US2] Check both examples against the contract by reading them: the depth, the `Policy` line, one to three obligations for the bug and none for the edit, the regression case marked `yes`, P1 to P4 and P7 considered first with a row for every family, and `Assessment` pending
- [X] T022 [US2] Validate Phase 4 with `uv run pytest -q tests/test_test_planning_skill.py` — merge gate

---

## Phase 5: User Story 3, detect that a plan's inputs changed (Priority: P2)

**Goal**: Implement stops on a stale plan, and analyze reports it.

**Independent Test**: Edit an input of this feature's plan and run analyze.

**Verification**: Check 4 for `speckit.implement.md`, and T025's walkthrough.

- [X] T023 [US3] Add a section to `wfctl/agents/commands/speckit.implement.md`: before writing code, recompute each `Inputs` identity, and stop on a mismatch with a line naming the input and `/test-planning` (FR-014). Then hand each obligation on as its row and its cases. Until #872's test-writing guidance ships, the implementer writes each case as the row says, at its level, following the repository's existing test conventions, and a `Fails before` case is run once before the fix to see it fail (PR-006). Add the missing grants; verify with T017's check 4
- [X] T024 [US3] Confirm the contract's step table and T015's analyze section agree on HIGH for both findings, and that `implement` stops where `analyze` reports; verify by reading the three files side by side
- [X] T025 [US3] Walk `quickstart.md` §Input mismatch after T030: edit one line of `spec.md`, confirm the recomputed id differs, run `/speckit.analyze` and confirm exactly one HIGH mismatch finding (SC-004), then revert and confirm the ids match
- [X] T026 [US3] Validate Phase 5 with `uv run pytest -q tests/test_test_planning_skill.py` — merge gate

---

## Phase 6: User Story 4, keep spanning obligations through decompose (Priority: P2)

**Goal**: Decompose assigns every obligation and stops on one nobody delivers.

**Independent Test**: Split this feature's plan into two sub-features on paper
and read the delivery map and both issue bodies.

**Verification**: Check 4 for `speckit.decompose.md`, and T028's walkthrough.

- [X] T027 [US4] Add a section to `wfctl/agents/commands/speckit.decompose.md`: recompute the identities, assign each obligation to exactly one sub-feature in `delivery.md`, give a spanning obligation to the sub-feature that joins the two and name it in both issue bodies, and stop when an obligation has no sub-feature that delivers it, listing it under the plan's `Escalations` with the maintainer as who decides (FR-013). Add the missing grants; verify with T017's check 4
- [X] T028 [US4] Walk the decompose section by hand against this feature's plan from T030: draft a two-sub-feature `delivery.md` in the session scratchpad, splitting the skill files from the wrapper sections. Confirm every obligation is assigned once and each spanning one appears in both draft issue bodies (SC-005), then drop one assignment and confirm the section's rule stops. Record the result in `quickstart.md`'s walkthrough notes for the PR
- [X] T029 [US4] Validate Phase 6 with `uv run pytest -q tests/test_test_planning_skill.py` — merge gate

---

## Phase 7: User Story 5, an independent assessor judges the plan (Priority: P3)

**Goal**: The `/plan-review` command writes `Assessment` from the review's
findings, and the plan-review skill stays unedited.

**Independent Test**: Run `/plan-review` on this feature and read the plan's
`Assessment`.

**Verification**: Check 4 for `plan-review.md` and its negative check on the
skill, `tests/test_plan_review_skill.py`, and a `/plan-review` run.

- [X] T030 [US1] Run `uv run wfctl install-skills`, then `/test-planning` on this branch to write `/workspaces/wfctl-specs/877-test-planning/test-plan.md` (`quickstart.md` Case 3). Confirm the depth is `full`, every FR traces to an obligation, at least one case shows two or more obligations and is listed once (SC-002), every family has a row, and `Escalations` holds at least one gap no source states (SC-003). Copy the plan to `wfctl/agents/skills/test-planning/examples/cross-boundary-feature.md` and add its path to `SKILL.md`; verify with T008's check 2
- [X] T031 [US5] Edit `wfctl/agents/commands/plan-review.md` as `plan.md §Where plan review's part goes` says: section 4 adds `FEATURE_DIR/test-plan.md` as an input with the role `test plan`; before the review, a missing `test-plan.md` makes the command run `/test-planning` in the invoking session and then go on to the review, which section 6 starts in a fresh subagent where the host allows one, so the session that wrote the plan doesn't judge it (FR-017, PR-017); a new step after the plan copy and before the scan file replaces `test-plan.md`'s `## Assessment` section, adding the heading when it's missing, with `gaps` and one bullet per open finding citing `test-plan.md`, or `adequate`, plus the line `Reviewed: plan.md <id> on <timestamp>` (PR-002, PR-015); section 1's list of rows the input check skips gains `test-plan.md`, since the command writes it after recording it (PR-013). The revise and scan modes don't write `Assessment`, as the plan says. Add `Bash(cat*)` and `Bash(wfctl issue view*)`; verify with T032
- [X] T032 [US5] Run `uv run pytest -q tests/test_plan_review_skill.py tests/test_test_planning_skill.py tests/test_scan_files.py`, then run `/plan-review` on this feature and read `test-plan.md`'s `Assessment`
- [X] T033 [US5] Validate Phase 7 with `uv run pytest -q` — merge gate

---

## Phase 8: Polish and cross-cutting

- [X] T034 Create the release note with `uv run towncrier create 877.addition.md --content "…"`, saying what a wfctl user gets: a `/test-planning` skill that writes a test plan before code on both routes, and pipeline steps that carry it; verify with `uv run wfctl verify`
- [X] T035 [P] Fix the label in `docs/architecture/drawings/` for `test-plan-in-spec-folder` that `wfctl doctor` reports running past the drawing's edge, by wrapping it onto two lines or shortening it, and commit the drawing with the record's path only; verify with `uv run wfctl doctor` and `wfctl arch check docs/architecture/test-plan-in-spec-folder.md`
- [X] T036 Run `uv run wfctl install-skills` and `uv run wfctl install-skills --agent claude`, then `uv run wfctl doctor`; verify it exits 0
- [X] T037 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl verify` — merge gate
- [X] T038 Add the `content` tracker verb so the issue's identity hashes only its title and body (FR-009, FR-019): its entry in `ALLOWED` in `wfctl/tracker/_tracker.py`, GitHub's command in `wfctl/agents/trackers/github.json`, its row in `scaffold-tracker/SKILL.md`, its line in `wfctl issue`'s help in `wfctl/cli.py`, and `Bash(wfctl issue content*)` in every wrapper that grants `Bash(wfctl issue view*)`. Point step 4 of `test-planning/SKILL.md` and identity item 2 of `plan-contract.md` at `wfctl issue content <n> | git hash-object --stdin`; verify with `tests/test_tracker.py::test_the_github_content_verb_reads_only_the_title_and_body` and `tests/test_test_planning_skill.py::test_the_issue_identity_hashes_the_title_and_body_alone`

---

## Dependencies and execution order

1. Phase 1, then Phase 2. Every later phase names the skill Phase 2 ships.
2. Phases 3, 4, 5, 6, and 7's T031 can run in parallel after Phase 2, since
   each edits different files.
3. T030 needs Phase 3's wrappers installed. T025, T028, and T032 need T030's
   plan.
4. Phase 8 runs last.

## Parallel opportunities

- T004 and T005, then T010 to T015, each edit a different file.
- T019, T023, T027, and T031 each edit one wrapper and can run together.

## Implementation strategy

The MVP is Phases 1 to 3: the skill, its command, and the spec route's
sections. Phase 4 adds the no-spec route and two examples, and Phases 5 to 7
add the stale-input stop, decompose, and the assessment. Each phase ends on a
green suite, so a stop between phases leaves nothing half-wired.

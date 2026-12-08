Implementation complete: 2026-12-08

## Tasks at completion

~~~~markdown
---
description: 'Task list for the post-code testing review in the review panel'
---

# Tasks: Post-code testing review in the review panel

**Input**: Design documents from `specs/879-post-code-testing-review/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/,
quickstart.md, test-plan.md

**Tests**: The testing policy applies in full, since every file this change
edits is under `wfctl/agents/` or is docs and tests. Each new test is committed
failing, in its own commit, before the content that makes it pass. All new
tests go in `tests/test_testing_review_post_code.py`, and their names are
sentences with a docstring saying why the test exists (`AGENTS.md`, Testing
conventions).

**Design records**: `docs/architecture/design/879-testing-report-shape.md` and
`docs/architecture/design/879-testing-findings-reconciliation.md`, both
present and proposed. The accepted level-2 record
`docs/architecture/post-code-testing-review-group.md` binds every task.

**Organization**: One phase per user story, in the spec's priority order. Every
phase waits on Phase 2, because the files it writes sit in the skill #878
creates.

## Format: `[ID] [P?] [Story] [Obligations] Description`

- **[P]**: Can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: The user story the task belongs to
- **[O…]**: The test-plan obligations a test or walkthrough task carries

## Phase 1: Setup

**Purpose**: Confirm the work can start.

- [x] T001 Run `git fetch origin` and check that `wfctl/agents/skills/testing-review/SKILL.md` exists on `origin/main` with `git show origin/main:wfctl/agents/skills/testing-review/SKILL.md`. If it doesn't, report the wait on #878 with `wfctl report-block` and stop; verify with the command's exit status
- [x] T002 Rebase `879-post-code-testing-review` onto `origin/main`, then run `uv run wfctl install-skills` and `uv run wfctl doctor`; verify with both exiting 0

**Checkpoint**: #878's skill is on the branch and installed.

---

## Phase 2: Foundational

**Purpose**: Fit the planned files to the layout #878 merged, before any file
is written (research R1, plan's Structure Decision).

- [x] T003 Read the merged `wfctl/agents/skills/testing-review/` tree and record in `plan.md`'s Structure Decision where its shared parts live (inputs, report frame, evidence identity, what the reviewer may not do), and whether `references/` and `examples/` exist. Adjust the post-code paths in this file and in `plan.md` if they differ. Adjust the headings the same way. #878's branch already has a `## Post-code mode` placeholder naming #879, so if the merged skill keeps it, T009 fills that section instead of adding `## Post-code review`. T009, T020, T023, T024, and C5 then use the merged heading; verify by listing the tree with `ls -R wfctl/agents/skills/testing-review`
- [x] T004 Add a helper that resolves paths under `wfctl/agents/skills/` to `tests/test_testing_review_post_code.py`, in the commit of the first US1 test that needs it. US4's T029 to T031 already created the module. It needs no `NO_COLOR` pin of its own, since `tests/conftest.py` pins it for every test; verify with `uv run pytest -q tests/test_testing_review_post_code.py` and `uv run ruff check tests/`

**Checkpoint**: Paths are settled, and the test module exists.

---

## Phase 3: User Story 1 - A testing reviewer finds defects that passing tests hide (Priority: P1) 🎯 MVP

**Goal**: A testing reviewer in the panel reads the plan, the policy, the
run's commits, and the evidence, and reports the missing case, the weak
assertion, and the unjustified exclusion while every test passes.

**Independent Test**: `quickstart.md` C10 steps 1 to 6, then C20 to C22, in a
scratch repository.

### Verification for User Story 1

- Automated: C4 (`tests/test_testing_review_post_code.py`) for the report
  contract and the seeded example, C17 for the test-planning references, and
  C24's rubric assertions
- Manual: the C10 walkthrough, steps 1 to 6, and C20, C21, and C22

### Tests for User Story 1 (commit each failing, before its content)

- [x] T005 [P] [US1] [O32] Write C17 in `tests/test_testing_review_post_code.py`: `plan-contract.md` rule 2 and `implementing-the-plan.md` no longer tell the reviewer to check out a commit's parent and run the test, and both name #880 as where a replay happens. Commit it failing; verify with `uv run pytest -q tests/test_testing_review_post_code.py -k replay` failing on an assertion
- [x] T006 [P] [US1] [O5, O12, O16, O17, O19, O24, O25, O26, O27, O37, O38, O53] Write C4, including that each example with an unresolved row, a `BLOCKER`, or a `WARNING` ends `Request changes` and one with none ends `Approve`: the report contract names the four statuses and the `withdrawn` marker, and the examples together show the `Plan`, `Policy`, and `Verification` lines, the four dimension headings in each example present, an exempted row, an accepted-risk row, a withdrawn row, a withdrawal that doesn't hold reading unresolved, a verified row for a case that came after its code, `not replayed` on every failing-commit claim, a `BLOCKER` for each unresolved row, the no-evidence sentence, a structural section stating no threshold, and the three seeded defects. Commit it failing; verify with the test failing on its first missing file
- [x] T040 [P] [US1] [O43, O48, O49, O50, O52] Write C24's rubric assertions: `post-code-rubric.md` states the survivor rule and that an agent's equivalence claim doesn't close a survivor, the #961 rule, the pointer to `clean-code/references/tests.md`, the #1046 note, and that an open pre-code finding with `Decides` stays with the person it names whatever its priority. C24's last assertion, on the reconciliation section, waits for US3's T042, since T023 writes that section and US1's merge gate (T013) runs the whole module. Commit it failing; verify with the test failing on the missing rubric file
- [x] T044 [P] [US1] [O51, O54] Write C26: `post-code-rubric.md` names `Case evidence` as where a supplemental case is found, says an `escalated:` `Gaps` row stays open until the person its `Decides` names answers it and isn't a justified exclusion, and says a `Case evidence` row naming who decides reaches the report as a finding with the same `Decides`. Commit it failing; verify with the test failing on the missing rubric file
- [x] T045 [P] [US1] [O55] Write C29: `testing-review/SKILL.md` limits writing `testing-review.md` and `Assessment`, `TR-` finding IDs with BLOCKER, MAJOR, and MINOR, the input-mismatch BLOCKER, and not reading the change's code to the pre-code mode, names the post-code rule for each, and its `description` says what the post-code mode writes. Commit it failing; verify with the test failing on the unscoped rule

### Implementation for User Story 1

- [x] T007 [US1] Write `wfctl/agents/skills/testing-review/references/post-code-report.md` from `contracts/testing-report.md`: the form, the 18 rules, including the ` · Decides: <who>` suffix (rule 14) and the pre-code rules 15 and 16, and the disposition-to-status mapping from `data-model.md`; verify with T006's contract checks
- [x] T008 [US1] Write `wfctl/agents/skills/testing-review/references/post-code-rubric.md` from research R10 and its 2026-12-08 addendum: the checks under each of the four dimensions, the three failing-commit claim forms judged without a replay (FR-005), changed, removed, and skipped tests (FR-019), residual risk, no percentage threshold unless a policy sets one (FR-011), open pre-code findings and the no-pre-code-review `WARNING` (FR-022), a stale `Assessment` (FR-023), the survivor rule (FR-024), unchanged code the change affects (FR-026), #961's recorded result (FR-027), the pointer to `clean-code/references/tests.md` (FR-028), the #1046 note, a pre-code finding with `Decides` staying with its person (FR-022), and the `Case evidence` and `Gaps` rows `implementation-evidence-below-planned-part.md` defines; verify with T012, T041, T040, and T044
- [x] T009 [US1] Fill #878's `## Post-code mode` placeholder in `wfctl/agents/skills/testing-review/SKILL.md`, and scope to the pre-code mode the rules plan.md's "The shared section and the post-code mode" names: the three in `## Both modes`, and `### What it doesn't do`, which sits under `## Pre-code mode` and still needs a pointer to the post-code rule. Rewrite the frontmatter `description`, the list of modes, and the sentence calling the finding fields shared so each names both modes and what each writes (verify with T045): the inputs (FR-002), the steps, the four statuses and the `withdrawn` marker, reading the `definition of done` fact in its five forms (research R2), the literal `cat <path> | git hash-object --stdin` form for the plan identity, what the reviewer may not do (FR-009), and links to the rubric and report references T007 and T008 wrote. Reuse #878's shared parts rather than repeating them; verify with C8 (`uv run pytest -q tests/test_skill_cross_references.py`)
- [x] T010 [P] [US1] Change rule 2 in `wfctl/agents/skills/test-planning/references/plan-contract.md` and the matching paragraph in `wfctl/agents/skills/test-planning/references/implementing-the-plan.md` to say the post-code reviewer judges a failing-commit claim without a replay until #880's isolated execution exists (FR-021); verify with T005 passing
- [x] T011 [US1] Write `wfctl/agents/skills/testing-review/examples/post-code-seeded-defects.md` as a report on the C10 seed: the missing critical case, the weak assertion, and the unjustified exclusion as unresolved rows or findings, one verified row per failing-commit form with `not replayed`, an exempted row, an accepted-risk row, a withdrawn row, a withdrawal that doesn't hold, the defect-detection sentence for no mutation evidence, and `Verdict: Request changes`; verify with T006 passing
- [x] T012 [US1] [O1, O2, O3, O10, O16, O17, O19, O24, O29, O51, O53, O54] Run `uv run wfctl install-skills`, then `quickstart.md` C10 steps 1 to 6 in a scratch repository. Record each check's result under the plan's `Implementation` section; verify by the checks listed in C10 step 6, and the unchanged `git status` and plan identity of step 4
- [x] T041 [US1] [O40, O41, O42, O47, O52] Run `quickstart.md` C20, C21, and C22 in the scratch repository after T012, and record each result under the plan's `Implementation` section; verify by each walkthrough's stated check
- [x] T013 [US1] Validate User Story 1 with `uv run pytest -q tests/test_testing_review_post_code.py tests/test_skill_cross_references.py` and `uv run ruff check wfctl/ tests/` — merge gate

**Checkpoint**: A testing reviewer can run and reports the seeded defects.

---

## Phase 4: User Story 2 - Results stay distinct and current (Priority: P2)

**Goal**: Every obligation has one status, the report names what it reviewed,
and a report from an earlier commit doesn't count.

**Independent Test**: C3 against the four example reports, C4 run again
over all three, plus the C11, C12, and C15 walkthroughs.

### Verification for User Story 2

- Automated: C3 in `tests/test_testing_review_post_code.py`, and C4 again
  once the two new examples exist; C1
  (`tests/test_review.py::test_report_naming_another_commit_says_which_it_named`),
  reused for O4
- Manual: the C11, C12, and C15 walkthroughs

### Tests for User Story 2 (commit each failing, before its content)

- [x] T014 [US2] [O4, O6, O53] Write C3: the four named examples `post-code-seeded-defects.md`, `post-code-clean.md`, `post-code-missing-plan.md`, and `post-code-warning-only.md` exist, each counts under `wfctl._review.judge` at the head its `Reviewed` line names, and stops counting with another head, and the warning-only example has no unresolved row and no `BLOCKER`, one `WARNING`, and ends `Request changes`. Commit it failing; verify with `uv run pytest -q tests/test_testing_review_post_code.py -k example` failing because a named file is missing

### Implementation for User Story 2

- [x] T015 [P] [US2] Write `wfctl/agents/skills/testing-review/examples/post-code-clean.md`, a report where every row is verified, exempted, or accepted risk, with the four dimension sections, ending `Verdict: Approve`; verify with T014 and C4
- [x] T016 [P] [US2] Write `wfctl/agents/skills/testing-review/examples/post-code-missing-plan.md`, a report with `Plan: none: no test-plan.md`, an empty table, the four dimension sections, one `BLOCKER` against `test-plan.md`, and `Request changes`; verify with T014 and C4
- [x] T046 [P] [US2] Write `wfctl/agents/skills/testing-review/examples/post-code-warning-only.md`, a report where every row is verified, exempted, or accepted risk, with the four dimension sections, `Verification: none recorded`, the one `WARNING` that line requires, and `Verdict: Request changes`; verify with T014 and C4
- [x] T017 [US2] Commit T015, T016, and T046 and run `uv run pytest -q tests/test_testing_review_post_code.py`; verify with C3 and C4 passing
- [x] T018 [US2] [O15, O20, O22, O28] Run the `quickstart.md` C11, C12, and C15 walkthroughs in the scratch repository and record each result under the plan's `Implementation` section; verify by each walkthrough's stated check
- [x] T019 [US2] Validate User Story 2 with `uv run pytest -q tests/test_testing_review_post_code.py tests/test_review.py` — merge gate

**Checkpoint**: Reports count, and every status, marker, and identity line is
pinned by a test.

---

## Phase 5: User Story 3 - The coordinator can't dismiss a testing finding alone (Priority: P3)

**Goal**: The agent running the panel resolves an unresolved obligation with a
fix commit or an escalation, rejects a finding only with evidence, and the PR
body names what a person decides.

**Independent Test**: `quickstart.md` C10 steps 7 and 8, C14, and C23.

### Verification for User Story 3

- Automated: C5, C16, C19, C25, and C24's reconciliation assertion in
  `tests/test_testing_review_post_code.py`
- Manual: the C10 walkthrough, steps 7 and 8, C14, and C23

### Tests for User Story 3 (commit each failing, before its content)

- [x] T020 [P] [US3] [O7, O34] Write C5: the heading `fanning-out-code-review` Step 5 names exists in `testing-review/SKILL.md`, and the Step 5 paragraph names `escalated`. Commit it failing; verify with the test failing on the missing paragraph
- [x] T021 [P] [US3] [O31] Write C16: `opening-a-change` tells the PR body's testing section to name each `escalated` and `withdrawn` obligation, names Additional Context as the place when the template has no testing section and the template's last section when it has neither, and still says none of the panel's output goes in the description. Commit it failing; verify with the test failing on the missing rule
- [x] T022 [P] [US3] [O35] Write C19: `test-planning/SKILL.md`'s `## When to run it` names an escalated testing finding, and its step 2 clause says the run doesn't withdraw the obligation or rewrite its expected outcome. Commit it failing; verify with the test failing on the missing trigger
- [x] T042 [P] [US3] [O43, O44, O46] Write C25: the reconciliation section names the round cap, `agent-sign-off`, and `wfctl review sign-off --head`, and the report contract gives the statuses and the ` · Decides: <who>` suffix one form, with each example's rows and findings using only those forms. Add C24's last assertion in the same commit: the reconciliation section says an implementing agent's equivalence claim doesn't support a rejection. Commit it failing; verify with the test failing on the missing section

### Implementation for User Story 3

- [x] T023 [US3] Add `### Reconciling post-code findings` under `## Post-code mode` in `wfctl/agents/skills/testing-review/SKILL.md`: fix or escalate an unresolved obligation, reject only with evidence that it's verified or exempted, only a person accepts a risk, an implementing agent's equivalence claim doesn't support a rejection (FR-024), treat a disagreement between testing reviewers as a finding, escalate through `/test-planning`, give an already-escalated obligation `escalated` again with no new run (FR-013), and, under auto-approve at the round cap, don't run `wfctl review agent-sign-off` while an obligation is unresolved or escalated or a finding has `Decides`, asking the user for `wfctl review sign-off --head <sha>` instead, worded to match #1030's stop in `opening-a-change` (FR-025); verify with T020 and T042
- [x] T024 [US3] Add one paragraph to Step 5 of `wfctl/agents/skills/fanning-out-code-review/SKILL.md` for a group whose skill is `testing-review`, pointing at `### Reconciling post-code findings` and naming `escalated` as a fourth disposition for testing findings only; verify with T020
- [x] T025 [P] [US3] Add the fifth trigger to `## When to run it` in `wfctl/agents/skills/test-planning/SKILL.md`, and the step 2 clause limiting that run to the named obligation's disposition and `Escalations` entry (research R11); verify with T022
- [x] T026 [P] [US3] Add the rule to `wfctl/agents/skills/opening-a-change/SKILL.md` naming each `escalated` and `withdrawn` obligation in the PR body's testing section, with the fallback section (FR-020); verify with T021
- [x] T027 [US3] [O11, O21, O36, O39] Run `uv run wfctl install-skills`, then `quickstart.md` C10 steps 7 and 8 and C14 in the scratch repository, and record each result under the plan's `Implementation` section; verify by the checks those steps name
- [x] T043 [US3] [O45] Run `quickstart.md` C23 in the scratch repository, and record the result under the plan's `Implementation` section; verify by the walkthrough's stated check
- [x] T028 [US3] Validate User Story 3 with `uv run pytest -q tests/test_testing_review_post_code.py tests/test_skill_cross_references.py` — merge gate

**Checkpoint**: The coordinator has rules for every testing finding, and the
PR body carries what a person decides.

---

## Phase 6: User Story 4 - A repository turns the review on without disturbing anything else (Priority: P4)

**Goal**: The docs show how to add a testing group, the snippet parses, and a
repository without the group sees no change.

**Independent Test**: C6 and C7, with C2 reused for O8.

### Verification for User Story 4

- Automated: C6, C7, and C18 in `tests/test_testing_review_post_code.py`; C2
  (`tests/test_review_config.py::test_a_wfctl_json_with_no_review_key_gets_the_defaults`)
  and C27
  (`tests/test_review_config.py::test_a_repository_with_no_wfctl_json_gets_three_claude_reviewers_per_group`)
- Command: `uv run wfctl check config`

### Tests for User Story 4

- [x] T029 [P] [US4] [O9] Write C6: a `testing` group with skill `testing-review` parses through `wfctl._review_config.load` with no problem and lists after `security` and `code` with ids `t1` to `t3`. It passes on commit, since the behavior exists; verify with `uv run pytest -q tests/test_testing_review_post_code.py -k group`
- [x] T030 [P] [US4] [O13] Write C7: exactly one JSON block in `docs/reference.md` contains `"testing-review"`, and written as a scratch `wfctl.json` it loads through `wfctl._review_config.load` with no problem. Commit it failing; verify with the test failing because no block contains the string
- [x] T031 [P] [US4] [O33] Write C18: `AGENTS.md`'s Declaring reviewers section names `testing-review`. Commit it failing; verify with the test failing on the missing name

### Implementation for User Story 4

- [x] T032 [US4] Add a testing group subsection under Review groups in `docs/reference.md`, with the whole `wfctl.json` block from `contracts/testing-group-config.md`, and a note that the group is opt-in until #881; verify with T030 and `uv run wfctl check config`
- [x] T033 [P] [US4] Add one sentence to Declaring reviewers in `AGENTS.md` saying a repository can add a testing group and pointing to the snippet in `docs/reference.md`; verify with T031
- [x] T034 [US4] Validate User Story 4 with `uv run pytest -q tests/test_testing_review_post_code.py tests/test_review_config.py` and `uv run wfctl check config` — merge gate

**Checkpoint**: A maintainer can turn the review on from the docs.

---

## Phase 7: Polish & Cross-Cutting Concerns

- [x] T035 Write `changes/879.addition.md` with `uv run towncrier create 879.addition.md --content "…"`, saying a repository can add a testing review group that checks the tests against the test plan; verify with C9, run by `wfctl verify`
- [x] T036 [O23] Run `git diff --stat origin/main...HEAD -- wfctl/` and check every path is under `wfctl/agents/` (C13); record the result under the plan's `Implementation` section
- [x] T037 Run `uv run wfctl install-skills` and `uv run wfctl doctor`; verify with `doctor` exiting 0
- [x] T038 Fill in the plan's `Implementation` section with case evidence for every `planned` case (failed at or before, passes at), the `Gaps` table, and the `Coverage` line, following `implementing-the-plan.md`; verify by running the branch-coverage command in `AGENTS.md`'s Testing conventions on `tests/test_testing_review_post_code.py`
- [x] T039 Validate the change with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate

---

## Dependencies & Execution Order

### Phase dependencies

- **Setup (Phase 1)**: T001 blocks everything. If #878 isn't on `origin/main`,
  the work stops there.
- **Foundational (Phase 2)**: Depends on Phase 1, and blocks every story.
- **User Story 1 (Phase 3)**: Depends on Phase 2.
- **User Story 2 (Phase 4)**: T014 can start after Phase 2. C4 runs again
  over the two new examples, so T015 and T016 follow US1's T007.
- **User Story 3 (Phase 5)**: T023 depends on T009's `## Post-code mode`
  heading. T027 needs US1's walkthrough state from T012.
- **User Story 4 (Phase 6)**: Depends on Phase 2 only.
- **Polish (Phase 7)**: Depends on every story.

### Within each story

- Each test task is committed failing before the implementation task that
  makes it pass, as the testing policy requires.
- References before the `SKILL.md` section that links them, so C8 passes at
  every commit, and the `SKILL.md` section before the panel skill's pointer
  to it.

### Parallel opportunities

- T005, T006, T014, T020, T021, T022, T029, T030, T031, T040, and T042 write separate
  tests, and each can be written once Phase 2 is done. They share one module,
  so they go in as separate commits rather than at the same moment.
- T015, T016, and T046 are separate example files.
- T025 and T026 edit separate skills.
- Phase 6 can run alongside Phases 3 to 5.

## Parallel Example: User Story 3

```text
Task: "T020 Write C5 in tests/test_testing_review_post_code.py"
Task: "T025 Add the fifth trigger in wfctl/agents/skills/test-planning/SKILL.md"
Task: "T026 Add the rule in wfctl/agents/skills/opening-a-change/SKILL.md"
```

## Implementation Strategy

### MVP first

1. Phases 1 and 2. Stop at T001 if #878 hasn't merged.
2. Phase 3 (User Story 1): a testing reviewer that finds the seeded defects.
3. Validate with T013 and the C10 walkthrough.

### Incremental delivery

1. US1 gives a reviewer that finds defects.
2. US2 pins the report's shape with tests.
3. US3 gives the coordinator its rules and the PR body its escalations.
4. US4 documents the opt-in group.

## Notes

- Obligation O30 is escalated (E1, #880's evidence format) and has no task.
- O4, O8, O14, and O18 are `reused`: C1, C2, C8, and C9 already exist, so
  they need no task.
- No task touches wfctl's Python package (FR-018).
- T046 was added on 2026-12-08 for O53's `WARNING`-only branch, after the
  second testing review.
- T044 and T045 were added on 2026-12-08 for O51, O54, and O55, after the
  first testing review. O8's C27 and O11's C28 are reused and need no task.
- T040 to T043 were added on 2026-12-08 for FR-022 to FR-028. Their IDs
  follow T039 so no existing ID moves.
~~~~

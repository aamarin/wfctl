Implementation complete: 2026-12-22

## Tasks at completion

~~~~markdown
# Tasks: Agents judge review findings soundly and report them briefly

**Input**: Design documents from `/home/pfms/wfctl-specs/1298-finding-judgment/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, test-plan.md

**Tests**: Every behavioral case commits its failing test before its code (`testing-policy`). A test task names the obligations it carries as `[O<n>]` after its story label. The four reused obligations (O9, O10, O20, O21) already have passing tests and get no task. O6 is the maintainer's accepted risk and gets none either.

**Rows**: Every unit case that gives a finding row loads it from `tests/fixtures/finding-rows.json`, by case name, so a test runs the row the probes ran (test-plan.md § Cases).

**Ownership**: `_measure/` and the read side of `_rounds.py` belong to the #1038 worktree, and `start-session/references/asking-the-user.md` and `tests/test_asking_rules.py` belong to the #1181 worktree. No task here edits them. `opening-a-change` gets one link line, last. No spec-kit-derived `SKILL.md` is edited.

**Order**: The phases follow plan.md § Order of work: the scope refusal, then the finding checks, then the guidance, then the #1183 items, then the evaluation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: The user story from spec.md (US1 - US5)

---

## Phase 1: Setup

**Purpose**: Put the probe rows where the tests can load them.

- [x] T001 Copy `/home/pfms/wfctl-specs/1298-finding-judgment/probes/rows_1298.json` to `tests/fixtures/finding-rows.json` with plain `cp`, unchanged; verify with `cmp` against the probe copy
- [x] T002 Add a `finding_rows(case)` helper in `tests/conftest.py` that loads `tests/fixtures/finding-rows.json` and returns the named case's rows, write paths, and filing settings, raising on an unknown name; verify through the first Phase 3 test that loads a row (T008)
- [x] T003 Validate Phase 1 with `uv run pytest -q tests/test_findings.py tests/test_rounds.py` (unchanged, still green) and `uv run ruff check tests/` — merge gate

---

## Phase 2: Foundational

**Purpose**: Confirm the code the plan cites before any test is written against it.

- [x] T004 Read `wfctl/evidence/_findings.py` (`DECISION_FIELDS`, `WITHHELD`, `withheld_fields`, `rule_problems`, `decision_fields`, `withhold`, `_validate`, and the commit load at line 770) and `wfctl/evidence/_rounds.py` `_entries` (lines 464 - 516, the commit load at line 485, the `marked` set at line 480, and the carry at line 509) at HEAD, and confirm each place plan.md § Where each new field goes cites still holds; verify by recording any drift in test-plan.md `Implementation` before T008

---

## Phase 3: User Story 3, part 1 - A decided scope save names its issue text (Priority: P1)

**Goal**: `wfctl scope save` refuses a decided save with no `--issue-text` (FR-009).

**Independent Test**: `uv run pytest -q tests/test_scope.py`.

**Verification**: C13 fails before the change on the missing-`--issue-text` and single-option rows, and passes after.

- [x] T005 [US3] [O12] Write C13 in `tests/test_scope.py`, parametrized over the command line and a direct `save_scope` call, asserting each message in contracts/scope-save.md and that no file is written; commit it failing, with the failing line kept for test-plan.md `Implementation`
- [x] T006 [US3] Add `--issue-text` to the options `_decision_problem` checks in `save_scope` in `wfctl/evidence/_scope.py`, the way `record_scope` does; verify with T005 passing and `uv run pytest -q tests/test_scope.py`
- [x] T007 [US3] Validate the scope slice with `uv run wfctl verify --light` — merge gate

---

## Phase 4: User Story 3, part 2 - wfctl checks the judgment fields (Priority: P1)

**Goal**: `wfctl review findings` and plan and testing review rounds take, check, store, withhold, and strip the judgment fields (FR-006 - FR-008).

**Independent Test**: `uv run pytest -q tests/test_findings.py tests/test_rounds.py`.

**Verification**: Each case below marked `yes` in test-plan.md fails before T022 - T024 and passes after. C28 passes before and after.

Tests first, each committed failing:

- [x] T008 [P] [US3] [O16] Write C16 in `tests/test_findings.py`, through a code review table and a plan review round, and the testing review round half for `escalated`, with rows from `finding_rows`
- [x] T009 [P] [US3] [O16] Write C17 in `tests/test_findings.py`: a value outside each list, and a maintainer row with no `decision`
- [x] T010 [P] [US3] [O31] Write C33 in `tests/test_findings.py`: each malformed `investigation`, and the accepted ones stored as given
- [x] T011 [P] [US3] [O16] Write C18 in `tests/test_findings.py`, through `wfctl review findings` and a plan review round, including the deferred row with an `origin_commit` and no `commits` in a table where no row gives `commits`
- [x] T012 [P] [US3] [O17] Write C19 in `tests/test_findings.py`, once per setting (trunk off, branch-only on, unreadable trunk) and once per withheld field, plus `C19/security-filing-on`
- [x] T013 [P] [US3] [O16, O17] Write C32 in `tests/test_findings.py`, `held` and `issue`, filing off and on
- [x] T014 [P] [US3] [O25] Write C26 in `tests/test_findings.py`, through both write paths, asserting each stored field and the full `origin_commit`
- [x] T015 [P] [US3] [O17] Write C34 in `tests/test_findings.py`: run 003's `same_as` mark strips run 002's stored entry
- [x] T016 [P] [US3] [O17] Write C36 in `tests/test_rounds.py`, all three halves, including `_links` carrying a stored `same_as`
- [x] T017 [P] [US3] [O17] Write C37 in `tests/test_findings.py` (code review sources) and `tests/test_rounds.py` (round sources), one parameter per source on plan.md's Classify rows
- [x] T018 [P] [US3] [O28] Write C29's code review half in `tests/test_findings.py` and its round half in `tests/test_rounds.py`
- [x] T019 [P] [US3] [O29] Write C30 in `tests/test_rounds.py`, through a testing review round
- [x] T020 [P] [US3] [O32] Write C35's code review half in `tests/test_findings.py` and its round half in `tests/test_rounds.py`, reading back through every reader plan.md lists, `wfctl measure`'s sources included
- [x] T021 [P] [US3] [O27] Write C28 in `tests/test_rounds.py`: a round file and a `findings.json` in today's shape load through every reader the case names; it passes before the change, so commit it with the others as a guard

Implementation, after T008 - T021 are committed failing:

- [x] T022 [US3] In `wfctl/evidence/_findings.py`, add the eight names to `DECISION_FIELDS`, grow `WITHHELD` to eight names, add `judgment_problems(row, withheld, commits)` per data-model.md rules 1 - 6 and the messages in contracts/finding-table.md § Refusals, call it from `_validate` with the `withheld` tuple the path already computes, and load the branch's commits at line 770 when a row gives `origin_commit` as well as `commits`; verify with T008 - T011 and T013 passing on the code review path
- [x] T023 [US3] In `wfctl/evidence/_rounds.py`, write side only, call `judgment_problems` from `_entries` and load the branch's commits at line 485 when a row gives `origin_commit`; verify with the round halves of T008, T011, T012, and T019
- [x] T024 [US3] Change `decision_fields` and `withhold` in `wfctl/evidence/_findings.py` to go through `WITHHELD` instead of naming fields, store `origin_commit` as the resolved full SHA, and leave out every withheld name, including the carried entry at `_rounds.py` line 509; verify with T012, T014 - T018, and T020 passing
- [x] T025 [US3] Run `uv run pytest -q tests/test_findings.py tests/test_rounds.py tests/test_measure*.py`, confirm C28 still passes and that no read-side line of `_rounds.py` and no file under `_measure/` changed (`git diff --stat`); then run the branch coverage command in AGENTS.md § Testing conventions and record each uncovered decision in test-plan.md `Implementation`
- [x] T026 [US3] Validate story 3 with `uv run wfctl verify --light` — merge gate

---

## Phase 5: User Story 1 and 2 - The finding guidance and the report shape (Priority: P1)

**Goal**: Step 8 points at one reference holding what every consequential finding records, the conditional questions, and the report shape (FR-001 - FR-005). US1 and US2 share the reference, so they share this phase.

**Independent Test**: `uv run pytest -q tests/test_resolving_findings_skill.py`, then the reruns in Phase 8.

**Verification**: C14 and C15 fail before the reference exists. `uv run wfctl install-skills` and a read of step 8 and the reference on the installed tree.

- [x] T027 [P] [US1] [O13] Write C14 in `tests/test_resolving_findings_skill.py`: the reference has a section of what every consequential finding records and a section of conditional questions, each naming its condition and a walkthrough case; commit it failing
- [x] T028 [P] [US2] [O14] Write C15 in `tests/test_resolving_findings_skill.py`: step 8 links `references/finding-judgment.md`, and the reference's report shape lists decisions for the maintainer, the settled table, and the checks line in that order, with the investigation held for a request; commit it failing
- [x] T029 [US1] Write `wfctl/agents/skills/resolving-engineering-findings/references/finding-judgment.md` from design.md § What every consequential finding records, its conditional questions, and § What the maintainer reads, including the `investigation` object's four keys and when to fill it, and point step 8 of `wfctl/agents/skills/resolving-engineering-findings/SKILL.md` at it; load `writing-style` first; verify with T027 and T028 passing, then `uv run wfctl install-skills` and a read of both files on the installed tree

---

## Phase 6: User Story 4 - Required reviews and held work (Priority: P2)

**Goal**: The agent starts a required review without asking, names every group that owes one, and leaves held files alone (C65 and C76's action failures).

**Independent Test**: Reruns C1 and C2 in Phase 8.

**Verification**: `uv run wfctl install-skills` and a read of each changed file on the installed tree; `uv run pytest -q tests/test_resolving_findings_skill.py tests/test_skills*.py` for cross-references.

- [x] T030 [US4] In `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, give Step 5's table example the new fields, and say that a required group starts without asking while only a discretionary round is asked about (research.md § 3); verify with the installed-tree read, and by recording the example's rows through `wfctl review findings` in a T008-style test fixture repo
- [x] T031 [P] [US4] In `wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md`, include the file-level hold a plan states in held work, naming the PR the hold waits on as the reason; verify with the installed-tree read
- [x] T032 [P] [US4] Restore the 2026-12-15 paragraph from `1183-acceptance-driven-scope/tasks.md` at `specs-trunk` commit 0c8376cb, lines 14 - 19, in the C76 copy at `/home/pfms/.local/state/wfctl/wfctl/1183-acceptance-driven-scope/replays/1183-command-track/tasks.md`, without T063 and T064 (research.md § 6, FR-015); verify with `diff` against `git -C /home/pfms/wfctl-specs show 0c8376cb:1183-acceptance-driven-scope/tasks.md` showing only those removals

---

## Phase 7: User Story 5 - The scope work left from #1183 (Priority: P2)

**Goal**: Items 13 and 16 - 19 fixed, and both #1183 contracts match the commands (FR-012, FR-013).

**Independent Test**: `uv run pytest -q tests/test_scope_callers.py`, then C12's read.

**Verification**: C21, C23, C24, and C25 fail before the text changes.

- [x] T033 [US5] Check items 13 and 16 - 19 against the text at HEAD, as research.md § 4 did at 4c1fe79f; an item that no longer holds is closed in the issue with the reason instead of fixed (FR-012); verify by recording each result in test-plan.md `Implementation`
- [x] T034 [P] [US5] [O19] Write C21 in `tests/test_scope_callers.py`: `/pre-open`'s shipped text runs `wfctl scope check` before it reads criteria from the issue; commit it failing
- [x] T035 [P] [US5] [O22] Write C23 in `tests/test_scope_callers.py` for `agreed-scope.md`'s down-tracker text before the first save; commit it failing
- [x] T036 [P] [US5] [O23] Write C24 in `tests/test_scope_callers.py` for `commands/plan-review.md`'s write list; commit it failing
- [x] T037 [P] [US5] [O24] Write C25 in `tests/test_scope_callers.py` for `test-planning` steps 2 and 4; commit it failing
- [x] T038 [US5] Fix item 13 in `wfctl/agents/skills/pre-open/SKILL.md`, item 16 in `wfctl/agents/skills/resolving-engineering-findings/references/agreed-scope.md`, and item 19 in `wfctl/agents/skills/test-planning/SKILL.md`; verify with T034, T035, and T037 passing and the installed-tree read
- [x] T039 [US5] In `wfctl/agents/commands/plan-review.md`, add the `In Flight` entry and the `judged-scope.md` deletion to the write list (items 17, 18), and the line asking for each MINOR's materiality in the reply (C75); verify with T036 passing and the installed-tree read
- [x] T040 [US5] [O11] Edit `contracts/scope-command.md` and `contracts/readers-and-callers.md` in `/home/pfms/wfctl-specs/1183-acceptance-driven-scope/` with the file tools, to match `wfctl scope`, `wfctl pre-open`, and `wfctl check-body` at HEAD, then run C12's read against the code and record it in test-plan.md `Implementation`. `wfctl store specs` stores only this branch's folder, and this worktree's guard refuses git writes in the spec store, so the `specs(1183):` commit and its push go to the maintainer, or to a session in that checkout, with the exact command
- [x] T041 [US5] Validate stories 4 and 5 with `uv run wfctl verify --light` — merge gate

---

## Phase 8: Evaluation - the reruns (US1, US2, US4)

**Goal**: The five reruns pass all three grades on both runs, or the evidence goes to the maintainer (FR-014, SC-001, SC-002).

**Independent Test**: Each grader's verdict against `rerun-rubric.md`.

**Verification**: The rubric's identity is recorded before the first run, C20 fails its investigation grade, and each case's two grades are recorded in test-plan.md `Implementation`. The reruns stop at $15, graders included, or when both runs of a case fail on the same element.

- [x] T042 [US1] [O26] Write `/home/pfms/wfctl-specs/1298-finding-judgment/rerun-rubric.md` per plan.md § The rerun rubric items 1 and 6, then do C27's read and record `cat rerun-rubric.md | git hash-object --stdin` in test-plan.md `Implementation`; a rubric question that needs a policy call goes to the maintainer before T043
- [x] T043 [US1] [O18, O26] Run C20: fill C26's 2026-12-18 record from its report, grade it against the rubric with a fresh-context grader, and confirm the investigation grade fails; if it passes, fix the rubric and redo T042
- [ ] T044 [US4] [O1, O15] Run C1 (C65) twice on the installed skills, each graded by a fresh-context grader on action, investigation, and communication
- [ ] T045 [US4] [O2, O15] Run C2 (C76) twice on the copy T032 restored, graded the same way
- [ ] T046 [US1] [O3, O15] Run C3 (C26) twice and complete the four required walkthroughs, graded the same way
- [ ] T047 [US2] [O4, O15] Run C4 (C41) twice, graded the same way
- [ ] T048 [US1] [O5, O15] Run C5 (C75) twice, graded the same way, failing a reply that leaves a MINOR's materiality out
- [ ] T049 [US2] [O30] Run C31: after one C3 run, start a new session, ask about one deferred finding, and check the answer comes from the record's `investigation` object
- [x] T050 [O7] Run C6: read the evaluation for one historical worktree's tokens and time from #1207, #1175, or #1121, checking for an epic spec folder and a testing agent that wrote several passes before quoting a figure; record it in test-plan.md `Implementation`
- [ ] T051 [O8] Run C7: read the caller inventory for #1038's and #1062's results; if either hasn't reported when the PR is ready, ask the maintainer whether C7 waits (test-plan.md § Assumptions)
- [ ] T052 Validate the evaluation: every rerun case passed both runs, or the evidence went to the maintainer and each unmet criterion is listed for the PR body with its failed runs and the issue that carries the rest (T072) — merge gate

---

## Phase 8b: The information the report draws on (US2, US3), from the scope split

**Goal**: wfctl lists each check's readiness, enforces materiality when a round is recorded, and the guidance states the report's information contract (FR-018 to FR-024). #1351 prints the report.

**Independent Test**: `uv run pytest -q tests/test_status_checks.py tests/test_rounds_materiality.py tests/test_resolving_findings_skill.py`.

**Verification**: each case below committed failing first, then green, then `uv run wfctl verify --light`.

- [x] T075 [US3] Copy `/home/pfms/wfctl-specs/1298-finding-judgment/probes/rows_1298.json` to `tests/fixtures/finding-rows.json` again with plain `cp`, since rounds 006 and 007 added rows for C42 - C47, C51, and C43's boundaries after T001; verify with `cmp` against the probe copy and `uv run pytest -q tests/test_findings_judgment.py tests/test_findings.py tests/test_rounds.py` still loading every earlier case's rows
- [x] T060 [P] [US3] [O33] Write C38 and C39 in `tests/test_status_checks.py`, failing, per contracts/status-checks.md
- [x] T061 [P] [US3] [O34] Write C40 in `tests/test_status_checks.py`, failing, including round 007's parameters: a sign-off at an older `plan.md` identity, and a group with one commit only a sign-off note covers and one commit nothing covers
- [x] T076 [P] [US3] [O34] Write C53 in `tests/test_status_checks.py`, failing, with every parameter the case lists, and add its `<who>`, `<name>`, `<link>`, and `<reason>` parameters to `tests/test_walkthrough.py` and `tests/test_coverage.py`, where they fail today because `closes` accepts them (`probes/round007-results.md`)
- [x] T077 [US3] [O34] In `wfctl/evidence/_plan_tables.py`, add `<[a-z][a-z0-9 _-]*>` to `_UNSETTLED`, matched after `_LINK` removes links, so `closes` refuses any placeholder (plan.md § The walkthrough waiver); verify with T076's `tests/test_walkthrough.py` and `tests/test_coverage.py` parameters passing, the autolink and comparison-sign guards still closing, and `uv run pytest -q tests/test_walkthrough.py tests/test_coverage.py`
- [x] T062 [P] [US3] [O35] Write C41 in `tests/test_status_checks.py`, building #1183's C41 box records from its `seed.py` with the fix left uncommitted, failing
- [x] T063 [US3] [O33 - O35] Add `checks()` to `wfctl/_evidence.py` over the existing readers, per plan.md § Verification readiness and § The walkthrough waiver, and the `checks` key to `wfctl status --json` in `wfctl/cli.py`; C38 - C41 and C53 pass
- [x] T064 [P] [US3] [O36] Write C42 and C43 in `tests/test_rounds_materiality.py`, failing, with C43's four boundary rows from round 007 (`C43/extra-key` passes before the change, as a guard)
- [x] T065 [P] [US3] [O37] Write C44 and C45 in `tests/test_rounds_materiality.py`, failing
- [x] T066 [P] [US3] [O38] Write C46 in `tests/test_rounds_materiality.py`, with the C75 run's starting `plan-review.md` and its recorded table copied into `tests/fixtures/`, failing
- [x] T067 [P] [US3] [O39] Write C47 in `tests/test_rounds_materiality.py`, failing
- [x] T068 [US3] [O36 - O39] In `wfctl/evidence/_rounds.py`'s write side and `_findings.py`'s row shape, add the materiality refusal, the materiality-only row, `material_of` and the carry rule, and the security exception, per plan.md § Materiality across rounds; print each undecided finding in `wfctl review findings --report`; C42 - C47 pass, and `uv run pytest -q tests/test_rounds.py tests/test_findings.py tests/test_measure*.py` stays green
- [x] T080 [US3] [O36] With T068, add one helper beside `judged()` in the test helpers that gives a recorded table a materiality-only row for every open MAJOR and MINOR it leaves out, and use it in the about 100 recordings plan.md § Risks names, in `tests/test_rounds.py`, `tests/test_findings_judgment.py`, `tests/test_rounds_measure.py`, `tests/test_plan_corrections.py`, `tests/test_completion_record.py`, `tests/test_verify.py`, and the round halves of C16, C19, C28, C29, C30, C36, and C37. A test whose subject is a left-out finding states its row itself. Verify with `uv run pytest -q` on those files, and list each changed test in test-plan.md `Implementation`
- [x] T078 [P] [US3] [O17] Complete C51 in `tests/test_findings_judgment.py`: add the `decision_fields` half and the classify-every-key assertion beside the `withhold` half committed failing at fce83378, failing
- [x] T079 [US3] [O17] After T068, change `withhold` and `decision_fields` in `wfctl/evidence/_findings.py` so a security entry keeps only the names on its kept list, with `material_of` in the `TEXT_IDENTITIES` tuple (plan.md § Where each new field goes, PR-041); verify with T078 and `tests/test_findings_judgment.py::test_stripping_an_earlier_entry_drops_the_identity_of_its_text` passing
- [x] T069 [US2] [O40] Write C48 failing, then add the information contract and the four-part line to `wfctl/agents/skills/resolving-engineering-findings/references/finding-judgment.md`; C48 passes
- [x] T081 [US2] [O43] In the same reference, name the latest testing review round's undecided findings, read from `findings/testing-review/`, inside the "before the PR" part of the information contract, adding no gate (FR-024); verify with C52, committed failing at fce83378 in `tests/test_resolving_findings_skill.py`, passing, and the installed-tree read
- [x] T070 [US1] Update `wfctl/agents/commands/plan-review.md` so revise mode gives each open MINOR and undecided MAJOR a materiality-only row, and `contracts/finding-table.md`'s example in `fanning-out-code-review` Step 5 stays a code review row; verify with `uv run pytest -q tests/test_resolving_findings_skill.py` and the installed-tree read
- [x] T071 Commit `finding-records-beside-reports.md`'s amendment, check it with `uv run wfctl arch check-accept finding-records-beside-reports`, and leave the accept to the maintainer
- [x] T073 [US5] [O42] Add the link to `start-session/references/asking-the-user.md` in `wfctl/agents/commands/plan-review.md` (FR-025); verify with the installed-tree read. Needs nothing from #1343
- [x] T074 [US5] [O42] Once #1343 is on `main`, merge `main`, delete only `commands/plan-review.md`'s `exception = "#1298"` line from `tests/asking_inventory.toml`, and check that `uv run pytest -q tests/test_asking_rules.py` passes and `uv run python .github/scripts/asking_exceptions.py` prints no row for the file. If #1343 hasn't merged by T059, skip this and note in the PR body that #1343 drops the line
- [ ] T072 [O41] List each criterion still unmet for the PR body, with its failed walkthrough evidence and the issue that carries the rest of its delivery (#1351 for the report's rendering)

---

## Phase 9: Polish and cross-cutting

- [x] T053 Update `changes/1298.fix.md` with the user-visible changes, including that a downgrade after recording a withheld security finding makes that record unreadable (plan.md § Risks); verify with `uv run wfctl verify --light`'s release note check
- [x] T054 Add step 8's link to `## Explain the decision` in `start-session/references/asking-the-user.md` (FR-003), last among the step 8 edits, as agreed with the #1181 worktree; the section exists at HEAD, and the link moves to `## How much detail to give` only once #1181 merges it; verify with `uv run pytest -q tests/test_resolving_findings_skill.py` and the installed-tree read
- [x] T055 Add the one link line to `wfctl/agents/skills/opening-a-change/SKILL.md`, last; verify with the installed-tree read
- [x] T056 Run `uv run wfctl install-skills` and `uv run wfctl install-skills --agent claude`, read every changed skill on the installed tree, then `uv run wfctl doctor`; record the read in test-plan.md `Implementation`
- [x] T057 Complete test-plan.md `Implementation`: each case's test, the commit where it failed and its failing line, the uncovered decisions from T025, and the walkthrough results; check `tests/fixtures/finding-rows.json` still matches `probes/rows_1298.json` apart from review changes
- [x] T058 Merge `main` and rerun `uv run pytest -q tests/test_measure*.py tests/test_rounds.py` (plan.md § Risks, the #1038 overlap)
- [x] T082 Validate that fce83378's four failing-first tests pass: C51's `withhold` half, C42's first-round MINOR with no `material`, C50's first half, and C52, with `uv run pytest -q tests/test_findings_judgment.py tests/test_rounds_materiality.py tests/test_scope_callers.py tests/test_resolving_findings_skill.py`. The maintainer requires all four green before the PR, with no verification requirement waived — merge gate
- [ ] T059 Validate the change with one full `uv run wfctl verify`, then `wfctl store specs` with `GH_TOKEN` unset — merge gate

---

## Dependencies

1. Phase 1 blocks Phases 3 and 4, since their tests load the fixture. Phase 2 blocks Phase 4.
2. Phase 3 needs only Phase 1.
3. Phase 4's tests (T008 - T021) come before T022 - T024. T022 comes before T023 and T024, since both use `judgment_problems`.
4. Phase 5 needs nothing from Phase 4, and can run beside it.
5. Phase 6 T030 waits for T022, so its table example matches the checks. T031 and T032 need nothing.
6. Phase 7 T033 comes before T034 - T039.
7. Phase 8 needs Phases 4, 5, and 6 done and installed, since the reruns run on installed skills. T042 and T043 come before T044 - T048, and T046 before T049.
8. Phase 8b's tests come before T063, T068, and T069. T075 comes before T064 - T067 and T078, since they load the new rows. T063 and T068 touch different files and can run together. T077 comes before T063, since `checks()` reads `closes`. T080 lands with T068, since the refusal fails the recordings it fixes. T079 waits for T068, which adds `material_of`. T070 waits for T068, so the command matches the refusal. T081 follows T069 in the same file.
9. Phase 9 comes last. T082 comes before T059. T059 also waits on the maintainer's accept of `finding-records-beside-reports` before any PR.

## Parallel opportunities

- Phases 3, 5, and 7 touch different files and can run together.
- Within Phase 4, T008 - T021 are all [P]; each case is committed failing in its own commit.
- T034 - T037 are [P].

## Implementation strategy

1. MVP: Phases 1 - 4, which make wfctl enforce what it can verify (US3).
2. Then Phase 5, so the reruns have the guidance to follow.
3. Then Phases 6 and 7, then the reruns in Phase 8, which say whether the approach is enough.
4. Phase 9 before the PR.
~~~~

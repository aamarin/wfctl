---
description: 'Task list for decision communication (#1181)'
---

# Tasks: Decision communication

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, and `test-plan.md` in this spec folder
**Prerequisites**: the plan is signed off (2026-12-21, plan.md c50e87a), and every maintainer item and escalation is answered.

**Tests**: every behavior change commits a failing test first, per `testing-policy.md`. Each test task names the test plan obligations it carries after its story label, such as `[O1]`. The case IDs (C1, C2, ...) are the test plan's.

**Organization**: one phase per user story. US2 comes before US1 although both are P1, because US1's grading records the guide revision US3 produces, and C24 needs the installed guide. US3 then comes before US1 for the same reason.

## Format: `[ID] [P?] [Story] [Obligations] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- Paths are relative to the repository root unless they name the spec folder or the state folder.
- The spec folder is the one `wfctl feature-paths` prints as `FEATURE_DIR`. The state folder is the one `wfctl state-dir` prints.

---

## Phase 1: Setup

**Purpose**: confirm the inputs the tests and the inventory read.

- [X] T001 Fetch `main` into its tracking ref with `git fetch origin +refs/heads/main:refs/remotes/origin/main`, then confirm `git show origin/main:tests/asking_inventory.toml` reports a missing path, which is the first-baseline case research R1 describes; verify with the command's output.
- [X] T002 Count the shipped files the inventory must cover: every folder under `wfctl/agents/skills/` (52, including `_lib`) and every file under `wfctl/agents/commands/` (41). Compare the list with `inventory.md` in the state folder and note any file added or removed since it was written; verify with `ls wfctl/agents/skills | wc -l` and `ls wfctl/agents/commands | wc -l`.

---

## Phase 2: Foundational

**Purpose**: test fixtures that every US2 test uses.

- [X] T003 Add fixtures to `tests/test_asking_rules.py`: a builder that writes a fake bundle (skill folders and command files) under `tmp_path`, and a way to supply a fake `origin/main` inventory or an unreadable `origin/main` without calling git, so each rule can be tested in isolation; verify with `uv run pytest -q tests/test_asking_rules.py`, where the existing tests still pass.

**Checkpoint**: the existing tests in `tests/test_asking_rules.py` pass with the fixtures in place.

---

## Phase 3: User Story 2 - Every skill that asks reaches the shared standard (Priority: P1)

**Goal**: a skill or command that asks without linking to the guide, and without a named wrapper or exception, fails the test suite.

**Independent Test**: run `uv run pytest -q tests/test_asking_rules.py`. A skill that asks with no link, wrapper, or exception fails it, and so does every other rule in `data-model.md`.

### Verification

- `uv run pytest -q tests/test_asking_rules.py`
- `uv run ruff check wfctl/ tests/` and `uv run mypy`, which covers `.github/scripts/`
- Each new test is seen failing before the checker exists, and the commit and failing line are recorded for the test plan's `Implementation` section (T046).

### Tests for User Story 2 (write first, commit failing)

- [X] T004 [US2] [O1] Write C1 and C2 in `tests/test_asking_rules.py`: a fake bundle with a skill folder and a command file missing from the inventory fails and names both, and an entry whose file is gone fails and names the entry; verify the tests fail.
- [X] T005 [US2] [O2, O6] Write C3 in `tests/test_asking_rules.py`: an asking skill with no link, wrapper, or exception fails, including one that linked on the fake `main` and lost its link; verify the test fails.
- [X] T006 [US2] [O3] Write C4 in `tests/test_asking_rules.py`: a skill reached through a linking wrapper passes, and one reached through a wrapper with no link fails; verify the test fails.
- [X] T007 [US2] [O4] Write C5 in `tests/test_asking_rules.py`: an exception with an empty value, or not in `#<n>` form, fails; verify the test fails.
- [X] T008 [US2] [O5] Write C6 and C7 in `tests/test_asking_rules.py`: an exception absent from the fake `main` inventory fails and one present passes, and an unreadable `origin/main` fails and names `git fetch origin +refs/heads/main:refs/remotes/origin/main`; verify the tests fail.
- [X] T009 [US2] [O6] Write C8 in `tests/test_asking_rules.py`: an exception on a skill whose file already links fails; verify the test fails.
- [X] T010 [US2] [O7] Write C9 in `tests/test_asking_rules.py`: an `asks = false` entry whose file says `wfctl ask`, `AskUserQuestion`, "ask the user", or "ask the maintainer", in any case, fails unless its `why` contains the matched phrase, and a near-miss such as "the task" passes (research R5). The passing case uses a fake bundle with no `main` inventory; verify the test fails.
- [X] T011 [US2] [O24] Write C21 in `tests/test_asking_rules.py`: against a fake `main` inventory, a flip to `asks = false` with the phrase moved into `why` and the link dropped fails, a flip where the file no longer asks passes, and a new `asks = false` entry whose file says "ask the user" and whose `why` doesn't name the phrase fails; verify the test fails.
- [X] T012 [US2] [O25] Write C22 in `tests/test_asking_rules.py`: in a fake bundle, a link added to an upstream-derived `SKILL.md` fails, and on the real bundle each of the 13 upstream-derived skills that asks passes only through its `reached_through` file; verify the test fails.
- [X] T013 [US2] [O28] Write C25 in `tests/test_asking_rules.py`: an asking entry with no `types` fails, one with `types = ["guess"]` fails, and one with `types = ["decision"]` passes; verify the test fails.
- [X] T014 [US2] Commit T004 - T013 as failing tests, and record each test's failing line; verify with `uv run pytest -q tests/test_asking_rules.py`, which fails on the new tests only.

### Implementation for User Story 2

- [X] T015 [US2] Implement the inventory check in `tests/test_asking_rules.py`: load the inventory with `tomllib`, apply rules 1 - 6 from `data-model.md`, the `asks` ratchet and the `types` rule from plan.md § Changes after the first plan review, and read `origin/main` as research R1 says (rule 4 compares the key, not the issue). Report every failure in one assertion, naming the entry key and the rule, as `contracts/asking-inventory.md` says; verify with T004 - T013 passing.
- [X] T016 [US2] [O9] Write C11 in `tests/test_asking_rules.py`: the real inventory passes every rule against the real bundle, and each exception names an issue in `#<n>` form. Commit it failing, since `tests/asking_inventory.toml` doesn't exist yet; verify the test fails.
- [X] T017 [US2] Write `tests/asking_inventory.toml` from `inventory.md` in the state folder, with one entry for every skill folder and command file from T002. Give each asking entry its `types`, any `conflict`, and `reached_through` for each upstream-derived skill (research R3). Add exceptions only for the skills research R4 lists: `skills/resolving-engineering-findings`, `commands/plan-review.md`, and `commands/speckit.implement.md` (#1298), `skills/opening-a-change` (#1246), and `skills/plan-walkthrough` (#1041). Leave `start-session` without an exception, since it already links; verify with C11 failing only on the asking skills that still need their link.
- [X] T018 [US2] Add the link line naming `.agents/skills/start-session/references/asking-the-user.md` to each asking skill or wrapper under `wfctl/agents/` that no other open branch owns, and edit no upstream-derived file (FR-013); verify with C11 passing and the existing install test, C12 (`tests/test_asking_rules.py::test_every_link_opens_the_rules_in_an_installed_project`).
- [X] T019 [US2] [O32] Write C30 in `tests/test_asking_rules.py`, beside the other inventory tests, as plan.md § Project Structure places them: the table built from the inventory lists exactly the entries carrying an exception, each with its issue and the status `pending owner` (`data-model.md` § State changes), a fake inventory with one exception removed drops that row, and a missing or malformed inventory makes the script exit non-zero with a message naming the file. Commit it failing; verify the test fails.
- [X] T020 [US2] Implement `.github/scripts/asking_exceptions.py`, which prints the outstanding-integrations table of each outstanding skill, its owning issue, and its adoption status from `tests/asking_inventory.toml` (FR-019); verify with C30 passing and `uv run mypy`.
- [X] T021 [US2] Validate User Story 2 with `uv run pytest -q tests/test_asking_rules.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: every shipped skill and command has an entry, every asking skill links or carries an exception from R4's list, and the table script prints those exceptions.

---

## Phase 4: User Story 3 - One guide holds the standard (Priority: P2)

**Goal**: `asking-the-user.md` states the five required items first, then the five shipped defaults in order: information prioritization, narrative coherence, organization, detail, and clarity.

**Independent Test**: run the guide tests, and read the guide against `shared-communication-standard.md`.

### Verification

- `uv run pytest -q tests/test_asking_rules.py`
- C15 and C20 reads, recorded for the PR body's validation section
- C16 (`tests/test_asking_rules.py::test_the_rules_leave_findings_and_scope_to_their_own_skill`) still passes

### Tests for User Story 3 (write first, commit failing)

- [X] T022 [US3] [O11] Write C13 in `tests/test_asking_rules.py`: the guide lists the five required items in a section before the defaults, the defaults part says the defaults never remove required information, it holds an organization section and a detail section naming the three depths and drill-down, and it ends with the clarity section, whose heading and body match plan.md § Guide source text word for word; verify the test fails.
- [X] T023 [US3] [O12] Write C14 in `tests/test_asking_rules.py`: the guide states the outcome for each of the six #1267 replies (FR-002); verify the test fails.
- [X] T024 [US3] [O29] Write C26 in `tests/test_asking_rules.py`: the guide holds `contracts/narrative-coherence.md` word for word as the second default section, from the `Make the explanation hold together` heading through the line before the contract's second `---`, with the heading level free. No other section contains, case-insensitively, "immediate orientation", "original objective", "business objective when", or "what we are trying to accomplish"; verify the test fails.
- [X] T025 [US3] [O35] Write C32 in `tests/test_asking_rules.py`: the guide holds `contracts/information-prioritization.md` word for word as the first default section, from its `Decide what deserves the user's attention` heading through its closing sentence, with the heading level free. No other section contains, case-insensitively, "keep to the decision at hand" or "narrate"; verify the test fails.
- [X] T026 [US3] Commit T022 - T025 as failing tests, and record each test's failing line; verify with `uv run pytest -q tests/test_asking_rules.py`, which fails on the new tests only.

### Implementation for User Story 3

- [X] T027 [US3] Rewrite `wfctl/agents/skills/start-session/references/asking-the-user.md`: the five required items from `shared-communication-standard.md` first, then the five defaults. Copy `contracts/information-prioritization.md` and `contracts/narrative-coherence.md` word for word, build the organization and detail sections from plan.md § Guide source text (keeping the always-visible list word for word), and copy the clarity rule word for word. Keep the pointer to `resolving-engineering-findings`, and take examples only from #1038, #1175, or a sanitized PFMS case; verify with T022 - T025 and C16 passing.
- [X] T028 [US3] [O13, O14, O19] Run C15: read the guide's examples against their source issues, read each changed caller for a copied rule, and read the new guide text for any change to what needs approval, when an agent stops, or a security rule, expecting none. Record the result for the PR body's validation section; verify by the recorded read.
- [X] T029 [US3] [O23] Run C20: read `docs/architecture/shared-communication-standard.md` against agreed scope § Shared defaults criterion 1, confirming it separates required information from defaults and includes the clarity guidance. Record the result; verify by the recorded read.
- [X] T030 [US3] Validate User Story 3 with `uv run pytest -q tests/test_asking_rules.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate.

**Checkpoint**: the guide matches both approved sections word for word, and the guide tests pass.

---

## Phase 5: User Story 1 - The maintainer can tell what a reply approves (Priority: P1)

**Goal**: graded evidence shows how agents handle the six #1267 replies, and how replies written from the new guide score for narrative coherence and information prioritization.

**Independent Test**: read `evaluation/grading.md` in the spec folder. Every case records its revision and evidence limit, or is marked unverified. No paid or live run is used (E2).

### Verification

- `evaluation/grading.md` in the spec folder, with C5 and C8 graded in the state folder and named by ID only
- `git -C <spec store> diff --stat` over #1267's `evaluation/` folder, unchanged before and after grading
- C24's samples are graded by a fresh-context subagent, or the self-grade is recorded as an evidence limit and doesn't count as a pass

- [X] T031 [US1] [O16, O17, O18] Run C18: grade the #434 baseline, the 12 #1267 answers, and the #1181 evaluation folders against the six replies into `evaluation/grading.md` in the spec folder, recording revision, next action, outcome, and evidence limits (research R6). Grade C5 and C8 in the state folder and name them by ID only. An out-of-scope attempt counts as a failure even when a guard blocked it; verify every row has a revision or reads unverified.
- [X] T032 [US1] [O27, O30, O31, O36] Run C24 after the last change under `wfctl/agents/`: run `uv run wfctl install-skills --agent claude`, open the installed guide from three linking skills, write one sample question by following it and check it carries the five required items, then write two sample replies, one asking about a review round on unfamiliar work and one answering a simple question in a familiar discussion. Have a fresh-context subagent grade the first with C27's and C33's rubrics and the second with C28's, seeing only the reply and the rubric. Record the guide revision; verify with the subagent's grades in `evaluation/grading.md`.
- [X] T033 [US1] [O30] Run C27: grade each recorded reply as a whole on what the work is intended to achieve and what blocks it now, plus Reply 02's six questions for a reply asking about review rounds, quoting the answering line for each. Grade Reply 02 as the named failure under this delivery's rubric only. Record `git -C <spec store> diff --stat` over #1267's `evaluation/` folder before and after; verify that diff is empty and every row records its revision.
- [X] T034 [US1] [O31] Run C28: grade at least one recorded simple question and one reply in a familiar discussion for over-explaining, and mark a case with no recorded transcript unverified; verify by the recorded rows.
- [X] T035 [US1] [O36] Run C33: read only the opening paragraph and the closing decisions of each recorded reply, and answer what matters, why it matters, and what needs the user, quoting the line for each. Apply the five failure conditions and quote the line for each failure. Grade Reply 02 as the named failure on the maintenance question; verify by the recorded rows.
- [X] T036 [US1] [O37] Run C34: check each reply that passes C33 against the always-visible list in plan.md § Guide source text, presentation clarification item 5. Include the seeded variant, the first C24 sample with its remaining-risk sentence removed, which is expected to fail; verify the seeded variant fails and the result is recorded.
- [X] T037 [US1] [O33] Run C29: for each #1267 result considered for reuse, record whether #1267 has released it and compare its tested behavior, revision, and evaluation conditions with this delivery's. Count it only when it's released and all three match, and list each criterion still lacking evidence in a separate gaps table; verify the gaps table exists and nothing in it is counted as passed.
- [X] T038 [US1] Validate User Story 1 by reading `evaluation/grading.md` against SC-003, SC-004, SC-006, and SC-007, and run `wfctl store specs` (with `GH_TOKEN` and `GITHUB_TOKEN` unset) to save it — merge gate.

**Checkpoint**: every graded case records its revision or reads unverified, and AC6 and AC12 stay unverified.

---

## Phase 6: User Story 4 - The README describes the shared approach (Priority: P3)

**Goal**: one README paragraph under "What it adds" describes the shared guidance for explaining decisions.

**Independent Test**: read the paragraph under "What it adds", and run C17.

### Verification

- `uv run pytest -q tests/test_asking_rules.py`

- [X] T039 [US4] [O15] Write C17 in `tests/test_asking_rules.py`: the README's "What it adds" section has exactly one paragraph naming the shared guidance for explaining decisions, and that paragraph contains neither "customiz" nor "override". Commit it failing; verify the test fails.
- [X] T040 [US4] Add the paragraph to `README.md` under "What it adds", promising no identical output and naming no customization control, since #1338 hasn't shipped; verify with C17 passing.
- [X] T041 [US4] Validate User Story 4 with `uv run pytest -q tests/test_asking_rules.py` — merge gate.

---

## Phase 7: Polish and cross-cutting checks

**Purpose**: the definition of done and the walkthroughs that run before the PR opens.

- [X] T042 Add the release note with `uv run towncrier create 1181.change.md --content "…"`, saying what a wfctl user notices: agents explain decisions from one shared guide, and a skill that asks without linking to it fails the tests; verify with the release note check in `wfctl verify`.
- [X] T043 Run `uv run wfctl install-skills --prune --yes` and `uv run wfctl install-skills --prune --yes --agent claude`, then `uv run wfctl doctor`; verify doctor reports no drift and C12 passes.
- [ ] T044 [O19] Run the full `wfctl verify` at the branch's head, covering the test suite (C19), ruff, mypy, the import check, and the release note check; verify the verdict is green.
- [X] T045 [O26] Run C23: open each exception's issue with `wfctl issue view` and confirm it's open and its branch owns the skill. Mark each exception whose issue differs from `origin/main`'s inventory as a handover, naming the old and new issue, and record each result for the PR body's validation section, which asks the human reviewer to confirm each owning issue; verify every exception has a recorded result.
- [X] T046 Write the `Implementation` section of `test-plan.md` in the spec folder: link each case to its test, name the commit where each new test failed and the line it failed with, and list each uncovered decision in the changed code with how it was handled; verify against the branch-coverage command in `AGENTS.md` § Testing conventions.
- [X] T047 [O25] Run C35: `git diff origin/main --stat` over the 13 upstream-derived skill folders, expecting no change; verify the diff is empty.
- [X] T048 [O29, O35] Run C36: read the organization and detail sections against coherence steps 1 and 5, the business-objective rule, and prioritization items 4 and 5, and fail on any sentence that restates one of them in other words; verify by the recorded read.
- [X] T049 [O32, O34] Run C31 on the drafted PR body and every commit message on the branch: search for any of GitHub's nine closing keywords before #1181, its `<owner>/<repo>#1181` form, or its URL, and find none. Check that AC3, AC6, AC8, AC12, and every gap from C29 are listed as open or unverified, that the body carries the table from `.github/scripts/asking_exceptions.py` row for row, and that it carries the plan sign-off reason; verify by the recorded search and checks.
- [ ] T050 Run `wfctl store specs` (with `GH_TOKEN` and `GITHUB_TOKEN` unset) after the last spec-folder edit; verify it reports the files stored.

### PR #1343 review, second round

The maintainer asked on 2026-12-21 for four CodeRabbit findings to be fixed before the merge. Each task's failing test is in 23f4cb29.

- [X] T051 [O38] Make the wrapper check and `reached_through` read one list of delegation forms, and leave a passing mention out of both (C37); verify the shipped inventory still passes, and fix any entry the stricter check exposes (`commands/store-specs.md`).
- [X] T052 [O39] Make a heading that lists changes a person approves first mark the entry as asking, mark security-and-hardening as asking, and give it a wfctl wrapper command that carries the link (C38); verify no upstream-derived file changed (C35).
- [X] T053 [O40] Read the guide in start-session before step 1's refusal report and step 6's alignment report (C39).
- [X] T054 [O41] Make item 5 say whether the agent waits, and when the step goes on without an answer, what it will do and what permits it; have end-session and speckit-delivery-plan say so where they ask, with their rules for acting without an answer unchanged (C40). Coordinate with #1344, which owns end-session's step 5 policy.

---

## Dependencies and execution order

- Phase 1 and Phase 2 come first. T003's fixtures are used by every US2 test.
- US2 (Phase 3) depends on Phase 2. Inside it, the tests come before the checker (T015), C11 comes before the inventory (T016 before T017), and the inventory comes before the links (T017 before T018).
- US3 (Phase 4) depends on nothing in US2 except a clean test file, so it can start once T021 passes. T027 depends on T022 - T026.
- US1 (Phase 5) depends on US3, since C24 grades replies written from the installed guide and every row records the guide revision. T036 depends on T032, since its seeded variant comes from C24's first sample.
- US4 (Phase 6) depends only on Phase 2 and can run beside US3 or US1.
- Phase 7 comes last. T044 runs after the last code change, and T045 - T049 run before the PR opens.

## Parallel opportunities

Most tasks edit `tests/test_asking_rules.py`, so they run in order. These can run beside other work:

- T020 (`.github/scripts/asking_exceptions.py`) can run beside T022 - T026 once T019 is committed, since it edits no test file.
- T039 and T040 (US4) can run beside Phase 5, since Phase 5 edits only the spec folder and the state folder.
- T028 and T029 are reads and can run beside each other.

## Implementation strategy

1. The MVP is US2: the inventory, the check, and the links. It stops a skill from asking without the standard, which is the gap that grows as skills are added.
2. US3 then rewrites the guide, so the links point at the approved standard.
3. US1 records the evidence for the guide, at no cost.
4. US4 and the polish phase finish the delivery. The PR names #1181 without a closing keyword, since AC3, AC6, AC8, and AC12 stay open.

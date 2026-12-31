Implementation complete: 2026-12-31

## Tasks at completion

~~~~markdown
# Tasks: Reviews run at least the panel and rubric main asks for

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, and `test-plan.md` in this folder
**Prerequisites**: the maintainer approves the implementation. This list doesn't approve any code, live scenario run, extra review round, or merge.

**Tests**: every new test is committed failing before the code that makes it pass, as `testing-policy` asks. Each test task names the obligations it carries, such as `[O1]`, and the cases to write, such as C1. `test-plan.md` says what each case checks.

**Order**: the phases follow the plan's order of work, which the plan review read. Some of User Story 3 comes before User Story 2, because the refusals are smaller and don't need the trusted copy. User Stories 2 and 4 share a phase, because the same code delivers both, and User Story 4's tests have to fail before that code exists.

**One PR**: all the phases ship together, as `plan.md` says.

## Two tests added after the plan review

The last plan review left two gaps in the test plan. The maintainer decided on 2026-12-31 to close them here and leave `plan.md` and `test-plan.md` as reviewed. Both tasks are required, and each test has to fail before the code it covers is written.

| Finding | Gap | Test task | Code task |
| --- | --- | --- | --- |
| PR-055, TR-032 (MAJOR, security) | No case uses the checkout itself as the package's source, which is what `uv tool install .` records | T029 | T037 |
| PR-056, TR-033 (MINOR) | No case clearly checks the repair command for a wfctl built from the branch's commit | T030 | T040 |

PR-057 stays as it is. The repair command fails for an editable uv install whose `direct_url.json` is damaged. The review still refuses there.

## Phase 1: Setup

**Purpose**: Confirm the starting point.

- [x] T001 Merge `origin/main` only if the branch needs it, then run `uv run pytest -q -n 4 tests/test_review.py tests/test_review_cli.py tests/test_review_config.py tests/test_config_review_cli.py tests/test_overrides.py tests/test_review_folders.py tests/test_provenance.py tests/test_review_fanout_skill.py`, and note any test that already fails

## Phase 2: Foundational

**Purpose**: The shared test helpers. Every later phase uses them.

- [x] T002 In `tests/test_review.py`, have `review_repo` write a small `code-review` and `reviewing-security` into the fake package and into the repository's ignored `.agents/skills/` (R11). Give the repository an `origin`, `origin/main`, and `origin/HEAD` if it lacks one; verify with the T001 command
- [x] T003 Add the "refuses cleanly" helper to a new `tests/_review_refusals.py`. It checks the five things `test-plan.md` lists: exit 1, an unchanged runs folder, no round counted, the message in `contracts/cli.md`, and that the same command starts round 1 once the test follows the printed fix; verify with T004
- [x] T004 [O14, O37] Change `test_start_refuses_when_the_trunks_file_cannot_be_read` in `tests/test_review_cli.py` to use the helper (C22), and add C51, a `review` key that is a list. Both pass on today's code
- [x] T005 Validate the helpers with `uv run pytest -q -n 4 tests/test_review.py tests/test_review_cli.py` and `uv run mypy` — merge gate

**Checkpoint**: no behavior has changed.

---

## Phase 3: User Story 1 - A branch can't shrink its own review (Priority: P1) 🎯 MVP

**Goal**: Every review runs at least the reviewers and the rubric name `main` asks for, and a warning says what was replaced.

**Independent Test**: Lower the count on a branch, start a review, and count the reviewers.

**Verification**:

- Automated: `tests/test_review_config.py`, `tests/test_review_cli.py`, `tests/test_config_review_cli.py`, and `tests/test_overrides.py`
- Manual: steps 1 and 2 of the first walkthrough in `quickstart.md`, in T058
- Evidence: two reviewers listed where the branch asked for one, with the warning in the output and in `run.json`

### Tests for User Story 1 ⚠️

- [x] T006 [US1] [O1, O2, O3] Add C1 to C4 to `tests/test_review_cli.py`: a lower count, committed and not, a replaced model, and an added reviewer
- [x] T007 [US1] [O4] Add C6 to `tests/test_review_cli.py`: an approved override still runs the smaller panel, and the trunk's warning prints before the override's
- [x] T008 [US1] [O8, O15] Add C11, C12, and C27 to `tests/test_review_cli.py`: another rubric name, committed and not, and both warnings kept in `replaced`, apart from `overrides`
- [x] T009 [US1] [O14] Add C26 to `tests/test_review_cli.py`: a trunk with no `wfctl.json`, no `review` key, or only another group still gives three Claude reviewers
- [x] T010 [US1] [O19, O37] Add C30 to `tests/test_review_cli.py`: a group above 20 is refused by all four commands
- [x] T011 [US1] [O21, O43] Add C32 and C58 to `tests/test_config_review_cli.py`: the four commands use the same panel, `--show-origin` names the trunk, and an invalid `review.rounds` doesn't change the panel the other three show
- [x] T012 [US1] [O35, O36, O45] Add C48, C49, C50, and C63 to `tests/test_review_cli.py`: a group the branch never listed, one it removed, one it removed after merging the trunk, and a merge base file wfctl can't read. C48 and C49 also check the trusted copy's text, and those two checks join in T031
- [x] T013 [US1] Run the new tests, check that each case marked `yes` in `test-plan.md` fails for the reason it names, and commit them

### Implementation for User Story 1

- [x] T014 [US1] Add `trunk_groups`, a function that lists the groups a `wfctl.json` names, and `with_minimum` to `wfctl/_review_config.py`, as `data-model.md` § Applying the minimum and § Removed groups say; verify with T006, T009, T010, and T012
- [x] T015 [US1] Have `apply_overrides` in `wfctl/evidence/_overrides.py` take each count's source from `with_minimum`, and compare its "as committed" line with the trunk's count when that count applies; verify with T007 and T011
- [x] T016 [US1] Call `with_minimum` from `_declared_groups_or_exit` in `wfctl/cli.py`, and use `trunk_groups` in `_write_review_override`; verify with T006, T010, and T011
- [x] T017 [US1] Print the replaced-setting warnings before the override warnings in `wfctl/cli.py`, and save them as `replaced` in `run.json` from `wfctl/_review.py`; verify with T008 and T012
- [x] T018 [US1] Update the three existing tests in `tests/test_review_cli.py` that `test-plan.md` lists as items 1, 5, and 6. Judge any other failure by the rule under that list
- [x] T019 [US1] Validate with `uv run pytest -q -n 4 tests/test_review_config.py tests/test_review_cli.py tests/test_config_review_cli.py tests/test_overrides.py`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy` — merge gate

**Checkpoint**: a branch can't lower the count, replace a model, or name another rubric. It can still edit the rubric's text.

---

## Phase 4: User Story 3 - A missing reviewer never counts (Priority: P2)

**Goal**: `review start` refuses when a required reviewer can't run, or when the clone can't tell which settings are the trunk's. The second part protects User Story 1, so its tasks carry that label.

**Independent Test**: Ask for a model whose program isn't installed, on `main` and then only on the branch.

**Verification**:

- Automated: `tests/test_review_cli.py`
- Manual: the refusal in step 5 of the first walkthrough, in T058
- Evidence: each refusal exits 1, writes no run, and uses no round, and its printed fix lets the review start

### Tests for User Story 3 ⚠️

- [x] T020 [US3] [O5, O6, O20, O24, O37, O52] Add C7, C8, C9, C31, C35, and C69 to `tests/test_review_cli.py`: a missing required model, the overrides that drop or replace it, one an override asked for, the first group, and a model with no command on the trunk
- [x] T021 [US3] [O7, O32, O46] Add C10, C45, C65, and C70 to `tests/test_review_cli.py`: optional reviewers, and the cases where today's message stays
- [x] T022 [US1] [O14, O37, O42] Add C23, C24, C25, C56, C57, and C62 to `tests/test_review_cli.py`: an invalid `review.rounds`, and the five ways the clone's trunk can't be trusted (R1 to R5)
- [x] T023 [US1] [O53] Add C71 to `tests/test_review_cli.py`: `review groups`, `config review`, and `relay` still work in such a clone
- [x] T024 [US3] [O25, O27] Change `test_check_shows_the_unavailable_reason_and_completes_on_the_rest` in `tests/test_review_cli.py` to start from a saved `run.json` (C36), and check that `test_start_runs_the_trunks_command_when_the_branch_sets_another` still passes (C39)
- [x] T025 [US3] Run the new tests, check that each case marked `yes` fails for the reason it names, and commit them

### Implementation for User Story 3

- [x] T026 [US1] Add `untrusted_trunk` to `wfctl/_review.py`, with the five causes in the order R8 gives. Have `review_start_cmd` in `wfctl/cli.py` refuse with its message before anything else reads the trunk, and refuse an invalid `review.rounds` once the groups are read (R7); verify with T022 and T023
- [x] T027 [US3] In `start` in `wfctl/_review.py`, refuse when a required model can't run. The check comes after the up-to-date, first-group, and round-limit checks, and before `_tally_round`. Required models are the ones in `data-model.md` § Required models, and an override that sets a model to 0 leaves nothing to check; verify with T020 and T021
- [x] T028 [US3] Update the existing tests that `test-plan.md` lists as items 2, 3, and 4 in `tests/test_review_cli.py`. Leave `docs/architecture/design/1488-minimum-before-overrides.md` as it is, because `test-plan.md` lists it as an input. Editing it would send the reviewed test plan back for another review. Then validate with the T019 commands — merge gate

**Checkpoint**: no review starts on a smaller panel, or on settings from the branch.

---

## Phase 5: User Story 2 - A branch can't change the instructions for its own review (Priority: P1), and User Story 4 - Existing repositories keep working (Priority: P2)

**Goal**: Each run saves a trusted copy of the rubric, from the trunk or from an installed wfctl whose metadata backs it up. A repository with default settings sees no difference.

**Independent Test**: For User Story 2, edit the rubric in the worktree, start a review, and read the copy the reviewers are given. For User Story 4, start a review in a repository with no `review` settings, an ignored `.agents/`, and `dev` as its default branch.

**Verification**:

- Automated: a new `tests/test_rubric.py`, a new `tests/test_review_rubric_cli.py`, `tests/test_provenance.py`, and `tests/test_review_folders.py`
- Manual: the three walkthroughs in `quickstart.md`, in T058 to T060
- Evidence: the saved `rubric/` folder holds the trusted text, and `run.json` has the `rubric` field

### Tests for User Stories 2 and 4 ⚠️

Put the cases that run `review start` in `tests/test_review_rubric_cli.py`, unless a task names another file.

- [x] T029 [US2] [O56, O37] **Required, closes PR-055 and TR-032.** Add a test for a package whose source is the checkout itself. The install isn't editable, every file matches its hash, and `direct_url.json` names the checkout's own folder, as `uv tool install .` records it. The checkout's path has a space in it, and the trunk doesn't track the skill. `review start` refuses cleanly, says wfctl was built from the checkout under review, and names the checkout's path as the source. Then check that code comparing only folders below the checkout fails this test
- [x] T030 [US2] [O56, O37] **Required, closes PR-056 and TR-033.** Add a test for a package built from a commit on the branch that `origin/main` doesn't have, where the metadata gives that commit. The printed reinstall command names wfctl's GitHub address with no commit, and the line about the project's settings prints. Check the exact command, since naming the commit would install the branch's build again
- [x] T031 [US2] [O9, O10, O11, O18, O31, O44, O49] Add C13 to C18, C43, and C61: edited, linked, deleted, and matching rubrics, an uncommitted `.gitattributes`, and a file only the worktree has. Add the rubric checks of C48 and C49 from T012
- [x] T032 [US2] [O3, O12, O13, O16, O37, O49] Add C5, C19, C20, C21, C28, and C64: custom skills, plugin rubrics, a group only the branch lists, and the `rubric` field in `run.json`
- [x] T033 [US2] [O22, O37, O38, O39, O40, O41, O51] Add C33 to `tests/test_rubric.py`. Add C52, C53, C54, C55, C59, C60, and C68: the links to other skills, and the forms of a tracked skill wfctl can't use
- [x] T034 [US2] [O23, O50] Add C34 to `tests/test_review_folders.py`, and C67: the copy isn't counted as a report, and a start that fails partway leaves no run
- [x] T035 [US2] [O17, O56, O57, O38, O37] Add C29, C75, C76, and C78: an editable install, a package built from the branch, a changed or damaged install, and the exact repair commands
- [x] T036 [US4] [O18, O28, O29, O30, O54, O58] Add C40, C41, C42, C74, and C77: a consuming repository, skills from an older wfctl, an override approved before the upgrade, normal uv and pip installs with no network, and an older wfctl. Then run every test from T029 to T036, check that T029, T030, and each case marked `yes` fail for the reason they name, and commit them. If T029 or T030 passes before the code exists, correct the test before T037

### Implementation for User Stories 2 and 4

- [x] T037 [US2] In `wfctl/install/_provenance.py`, also return the package's folder, its files' saved hashes, the source's path, and the installer's name, and export them lazily from `wfctl/install/__init__.py`. Add the package check to a new `wfctl/evidence/_rubric.py`, in the order `data-model.md` gives. The checkout itself counts as inside the checkout. Compare the commit only with the trunk's ref on `origin`, since `trunk_refs` also returns the local `main`, and run the check inside `offline_git`; verify with T029, T035, T036, and `tests/test_provenance.py`
- [x] T038 [US2] In `wfctl/evidence/_rubric.py`, read the trunk's skills with `git ls-tree` and `git cat-file --batch`, replace each package skill the trunk tracks, follow the rubric's links to the end, and rewrite them, as `data-model.md` § Trusted copy says; verify with T032 and T033
- [x] T039 [US2] In `wfctl/evidence/_rubric.py`, compare the rubric and its directly linked skills with the worktree, and hash the copy. Build the `rubric/` path in `wfctl/evidence/_folders.py`, and have `is_private_report` skip that folder directly inside a run's folder; verify with T031 and T034
- [x] T040 [US2] Print refusals R9 to R12 from `wfctl/cli.py`, with the repair commands `contracts/cli.md` gives. The address names a commit only when a file was changed or is missing; verify with T030, T033, and T035
- [x] T041 [US2] In `wfctl/cli.py`, resolve the rubric before `start`, passing in what `install` read, and print the `rubric:` line and the new warnings. In `wfctl/_review.py`, write `rubric/` and then `run.json` with the `rubric` field. Export the new names lazily from `wfctl/evidence/__init__.py`; verify with T031, T032, T034, and T036
- [x] T042 [US2] Update the tests that read the roster by its position, `round_of` in `tests/_review_rounds.py` included, and item 7 in the list in `test-plan.md`
- [x] T043 [US4] Validate with `uv run pytest -q -n 4 tests/test_rubric.py tests/test_review_rubric_cli.py tests/test_provenance.py tests/test_review_folders.py tests/test_review_store.py tests/test_review_cli.py`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, and `.github/scripts/check_imports.py`, which should need no new baseline line — merge gate

**Checkpoint**: the saved copy holds trusted text, or the review doesn't start. T029 and T030 pass.

---

## Phase 6: The skills and the documents

**Purpose**: Reviewers are given the saved copy, and users can read what changed. This phase finishes User Story 2.

### Tests ⚠️

- [x] T044 [O26, O48, O13] Add C37 to `tests/test_review_fanout_skill.py`: the panel skill gives the path on the `rubric:` line, describes required and optional reviewers, and says to use `wfctl ask` for a refusal in an unattended run
- [x] T045 [O33, O47, O55] Add C46 and C73 to a new `tests/test_review_panel_docs.py`, and C66 to `tests/test_reviewing_security_skill.py`: what the saved copy shows, when an installed wfctl can't supply the rubric, and the list of security controls
- [x] T046 Change `test_the_panel_sends_its_reviewers_to_the_rubric_by_path` and `test_the_skill_launches_one_reviewer_per_id_with_only_three_values` in `tests/test_review_fanout_skill.py`, as `test-plan.md` says. Check that the new tests fail, and commit them

### Implementation

- [x] T047 Edit `wfctl/agents/skills/fanning-out-code-review/SKILL.md` in the six places items 1 to 5 and 8 of step 4 in `plan.md` name; verify with T044 and T046
- [x] T048 [P] Edit `wfctl/agents/skills/reviewing-security/SKILL.md` and `wfctl/agents/skills/architecture-decisions/references/threat-model.md`, as items 6 and 7 of that step say; verify with T045
- [x] T049 [P] Update `docs/reference.md`: the minimum, the refusals, what the saved copy shows, when an installed wfctl can't supply the rubric and how to repair it, and a branch that chooses an older wfctl; verify with T045
- [x] T050 [P] Update "Declaring reviewers" in `AGENTS.md`, which says the branch sets the reviewers, and T22 in `THREAT_MODEL.md`; verify by reading both against `review-panel-from-trunk`
- [x] T051 Write the release note with `uv run towncrier create 1488.change.md`. It says a branch can no longer lower its own review, when an installed wfctl can't supply the rubrics, the commands that repair it, and to run `wfctl install-skills` after upgrading; verify with the release note check in `wfctl verify --light`
- [x] T052 Run `uv run wfctl install-skills`, once for the base layer and once with `--agent claude`, then `uv run wfctl doctor`
- [x] T053 Validate with `uv run pytest -q -n 4 tests/test_review_fanout_skill.py tests/test_reviewing_security_skill.py tests/test_review_panel_docs.py tests/test_skill_cross_references.py` — merge gate

**Checkpoint**: the panel skill sends each reviewer to the saved copy.

---

## Phase 7: Polish and the walkthroughs

**Purpose**: Show that the whole command works, and record the evidence.

- [x] T054 Run a refactor pass over the changed code, with the tests from T019, T043, and T053 still passing
- [x] T055 Check the coverage of the changed lines, with the two commands under "Testing conventions" in `AGENTS.md`, and add a test or give a reason for each uncovered decision
- [x] T056 Fill in the `Implementation` section of `test-plan.md`. Link each case to its test and to the commit where it failed. Include T029 and T030, with the findings they close
- [x] T057 [O33, O55] Do the C47 review: read each new line `review start` prints, `run.json`, the documentation, and the release note
- [x] T058 [O9, O15, O26, O34, O47, O48] Do C38, the first walkthrough in `quickstart.md`, from this branch's code in a throwaway repository, with the timing
- [x] T059 [O28, O29, O30] Do C44, the second walkthrough
- [x] T060 [O54, O56, O57] Do C72, the third walkthrough, and run the repair commands as printed. Then show T029's refusal on a real install, in a throwaway clone of wfctl with its own `origin`:
  1. Remove `wfctl/agents/skills/` on the clone's `main`, and add it back on a branch. If the trunk tracks the skills, wfctl uses the trunk's copy and never refuses.
  2. On that branch, run `uv tool install .` with `UV_TOOL_DIR` and `UV_TOOL_BIN_DIR` set to throwaway folders. Without them, the command replaces the wfctl that runs this machine's hooks and reviews.
  3. Run `review start` from the throwaway install. It refuses, and says wfctl was built from the checkout under review
- [ ] T061 Run `uptime`, wait while the one-minute load is above 10, and then run the full `uv run wfctl verify` and `uv run wfctl doctor` — merge gate
- [ ] T062 Update PR #1502 from the repository's template, with the walkthrough results under Validation. Say that #723's text needs an update once this merges, and answer the three open review threads. For the thread on `1488-minimum-before-overrides.md`, point to L7 in `review-panel-from-trunk` and to C9, which show that an approved override can drop a missing model

---

## Dependencies & Execution Order

### Phase dependencies

1. Phase 1, then Phase 2. Every later phase needs the helpers.
2. Phase 3 needs Phase 2.
3. Phase 4 needs Phase 3, since a required model comes from the panel with the minimum applied.
4. Phase 5 needs Phases 3 and 4. It uses the trunk's rubric name, and the check that the trunk can be trusted.
5. Phase 6 needs Phase 5, since the skill names the `rubric:` line.
6. Phase 7 needs all of them.

### Inside each phase

1. The tests are written, seen failing, and committed before the code.
2. T029 and T030 are committed failing before T037 and T040. Neither can be skipped or moved to a later issue without the maintainer's decision.

### Parallel opportunities

Few tasks can run in parallel, because most of them edit `wfctl/cli.py`, `wfctl/_review.py`, or the same test file. T048, T049, and T050 edit different files:

```text
Task: "Edit the reviewing-security skill and the threat model rules"
Task: "Update docs/reference.md"
Task: "Update AGENTS.md and THREAT_MODEL.md"
```

## Implementation Strategy

1. **First slice**: Phases 1 to 3 stop a branch from lowering its own review. That's enough to show the behavior, but not enough to merge, since the branch could still edit the rubric.
2. **Then** Phases 4 to 6, each ending at its merge gate.
3. **Last**, Phase 7. A live scenario run would show whether a real reviewer opens the saved copy. It isn't a task here, because it needs the maintainer's approval first.
~~~~

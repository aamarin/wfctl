Implementation complete: 2026-12-01

## Tasks at completion

~~~~markdown
# Tasks: testing-strategy outside wfctl

**Input**: design documents in `/workspaces/wfctl-specs/893-testing-strategy-outside-wfctl/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/skill-output.md, quickstart.md

**Tests**: each rule a file can show gets a test in
`tests/test_testing_strategy_skill.py`. The pfms rerun in quickstart.md checks
the rules that show only in a run. A `git diff` against the merge base checks
section 7 and `policy-record-template.md`.

**Design records**: `docs/architecture/design/893-testing-strategy-grants-uv-run.md`,
which is proposed. No task below reverses it, and no task grants
`uv run --project *`.

**Plan review findings these tasks resolve**: PR-013 (T009, T010, T013),
PR-014 (T016, T018), PR-015 (T027), PR-016 (T004), and PR-017 (T029).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel, since it edits a different file and depends on no incomplete task
- **[Story]**: the user story from spec.md

Every task that edits `SKILL.md` leaves the text between the `## 7.` and
`## 8.` headings byte-identical (FR-014).

---

## Phase 1: Setup

**Purpose**: record the starting state before any edit.

- [X] T001 Run `uv run pytest -q tests/test_testing_strategy_skill.py` on the unedited tree and confirm it passes; verify with the command's exit code
- [X] T002 Save the section 7 text of `wfctl/agents/skills/testing-strategy/SKILL.md` to `<scratchpad>/section7-before.md` with `sed -n '/^## 7\./,/^## 8\./p'`, so T027 can diff it; verify with `test -s <scratchpad>/section7-before.md`

---

## Phase 2: Foundational

**Purpose**: add the test helper the new tests share, and the design record's
trust paragraph. Both come before the story phases.

- [X] T003 Add a `_raw_section(heading_prefix)` helper to `tests/test_testing_strategy_skill.py`. It returns a section's text from its `## N.` heading to the next `## ` heading, with fenced blocks kept, since `_section` strips the fences the pinned lines sit in (plan.md §Test mapping). Verify with `uv run pytest -q tests/test_testing_strategy_skill.py`
- [X] T004 [P] Add a paragraph to `## Consequences` in `docs/architecture/design/893-testing-strategy-grants-uv-run.md` stating the trust assumption (PR-016). In a uv project, `uv run wfctl` syncs and runs the project's own wfctl, and the skill grants `Write` and `Edit` with no path limit. An attended run can already run edited code after a prompt, so there the grant only skips the prompt for four read-only commands. With prompts turned off, the grant lets a run execute a copy of wfctl it edited, which it couldn't do otherwise. We accept that, because only wfctl's own repository and repositories that vendor its source are exposed. Name the rejected options, `--frozen` or `--no-sync` and granting no `uv run` form. Verify with `uv run wfctl arch check`

**Checkpoint**: T003 and T004 are done before Phase 3 starts.

---

## Phase 3: User Story 1 - Records with no area to attach to (P1) 🎯 MVP

**Goal**: if the domain page has no `Contexts` line, every run names the
accepted records that show an area reason and tells the maintainer how to turn
them into area policies.

**Independent Test**: the unattended pfms rerun prints the records closing
line with exactly the records in `expected-records.txt`, and the notes page
names each one under `## Evidence`.

### Verification

- Tests in `tests/test_testing_strategy_skill.py` check the records closing
  line and `/model-the-domain` in section 12, the unchanged no-contexts line,
  the new section 2 item, and section 8's sentence against deriving area names.
- quickstart.md step 5.2 checks FR-002 and FR-003.

### Tests for User Story 1

- [X] T005 [P] [US1] Add `test_section_12_names_the_records_and_model_the_domain_when_there_are_no_contexts`. It asserts that `_raw_section("## 12.")` carries `These accepted records show a reason for an area policy:` and `/model-the-domain`. Its docstring says the #876 run dropped these reasons without telling the maintainer. Verify it fails before T013 with `uv run pytest -q -k model_the_domain`
- [X] T006 [P] [US1] Add `test_the_plain_no_contexts_line_is_unchanged`. It asserts that `No contexts on the domain page, so no area interviews are offered. Name an area to ask for one.` stays byte for byte in `_raw_section("## 12.")` (FR-004). Verify with `uv run pytest -q -k plain_no_contexts`
- [X] T007 [P] [US1] Add `test_section_2_notes_records_with_no_area_on_every_run`. It asserts that section 2 has an item for records with no area, placed before the item that runs section 8, and that the item holds in both modes and whatever the repo-wide policy's status (FR-002). Verify it fails before T009 with `uv run pytest -q -k records_with_no_area`
- [X] T008 [P] [US1] Add `test_section_8_derives_no_area_name_from_a_record`. It asserts that section 8 tells the agent never to derive an area name from a record's name or slug (FR-005). Verify with `uv run pytest -q -k derives_no_area_name`

### Implementation for User Story 1

- [X] T009 [US1] In section 2 of `wfctl/agents/skills/testing-strategy/SKILL.md`, add an item after item 1: "**Report records with no area**, on every run. If the domain page has no `Contexts` line and the section 1 list isn't empty, the run ends with the records closing line from section 12." The item holds in both modes and whatever the repo-wide policy's status. It notes the line rather than printing it early, so the line prints with the other closing lines (PR-013). Renumber the later items and fix every reference to them. Verify with T007
- [X] T010 [US1] In section 1 step 3, tell the agent to note each accepted record that shows one of the three area reasons, with its reason, whether or not the repository has contexts. Say that the new section 2 item and section 8 step 2 both read that list (PR-013). Leave plan.md as reviewed, since any edit to it voids the plan review. Verify with `uv run pytest -q tests/test_testing_strategy_skill.py`
- [X] T011 [US1] In section 8 step 2, say that the records closing line replaces the plain no-contexts line when the list isn't empty, and that step 2 prints the plain line under today's conditions when the list is empty. Add a sentence telling the agent never to derive an area name from a record's name or slug. Leave section 8 step 1 and the named-area warning unchanged. Verify with T008
- [X] T012 [US1] In section 11, say that if there are no contexts, `## Evidence` names each record from the list as `- <slug> (accepted): <reason, in plain words>, with no area to tie it to.` (contracts/skill-output.md). `## Areas` keeps opening with the template's no-contexts line, which needs no edit. Verify with quickstart.md step 5.2, and check that the rerun's notes page opens `## Areas` with that line
- [X] T013 [US1] In section 12, add the records closing line from contracts/skill-output.md as a fenced block beside the unchanged no-contexts line. Say that it prints with the other closing lines, in place of the no-contexts line (PR-013). Verify with T005 and T006
- [X] T014 [US1] Validate Phase 3 with `uv run pytest -q tests/test_testing_strategy_skill.py` — merge gate

**Checkpoint**: User Story 1 is complete and its tests pass.

---

## Phase 4: User Story 2 - Two files disagree (P1)

**Goal**: if two files give opposite answers to the same part of a question,
the skill asks the maintainer or writes an open decision, and ranks neither
file above the other.

**Independent Test**: the unattended pfms rerun writes the E2E open decision
citing `AGENTS.md:294` and `.claude/context/testing.md:167`, and raises no
question for `AGENTS.md:363`.

### Verification

- A test in `tests/test_testing_strategy_skill.py` checks the same-part step
  and the sentence that ranks no file.
- quickstart.md step 5.3 checks FR-007 and FR-008.

### Tests for User Story 2

- [X] T015 [P] [US2] Add `test_section_3_checks_two_files_answer_the_same_part_and_ranks_none`. It asserts that `_raw_section("## 3.")` says two files conflict only when they give opposite answers to the same part of a question, and that no file outranks another because of its type or how recently it changed (FR-006, FR-009). Its docstring says a line answering a different part of the E2E question, such as `AGENTS.md:363`, would otherwise read as a conflict. Verify it fails before T016 with `uv run pytest -q -k same_part`

### Implementation for User Story 2

- [X] T016 [US2] In section 3, change step 1 to "the repository answers it with one answer". Add the conflict step after the step that skips a question that changes no rule, so the skill never compares files for a skipped question (PR-014). The step splits a question into its parts and compares two files part by part. For a conflict, it cites both lines under `## Evidence`, then uses the conflict prompt when attended or writes a section 9 item when unattended. It says no file outranks another because of its type or how recently it changed, and that an accepted record counts as a file like any other. Add the attended conflict prompt from contracts/skill-output.md. Verify with T015
- [X] T017 [US2] In section 9, say that an item can carry citations after its default, as `since <file>:<line> ... and <file>:<line> ...`. Say that for a conflict over a fact, the item states the rule the fact sets, and the stricter reading is the answer that makes more rules apply. Verify with `uv run pytest -q -k shapes_its_open_decisions`
- [X] T018 [P] [US2] In `/workspaces/wfctl-specs/893-testing-strategy-outside-wfctl/contracts/skill-output.md`, rewrite the pfms example item to state the rule the fact sets, such as `- The repository keeps an E2E suite, run by \`pnpm test:e2e\`. Decides: the maintainer. Default: it keeps one, since ...` (PR-014). Verify by reading it against section 9's item shape
- [X] T019 [US2] Validate Phase 4 with `uv run pytest -q tests/test_testing_strategy_skill.py` — merge gate

**Checkpoint**: Stories 1 and 2 pass on their own.

---

## Phase 5: User Story 3 - No second reviewer (P2)

**Goal**: the drawing always names a validator other than the agent.

**Independent Test**: pfms has no `CODEOWNERS` file, so the rerun writes
`the maintainer validates the classification, at the PR` in the drawing and
the fallback in `## Open decisions`.

### Verification

- A test in `tests/test_testing_strategy_skill.py` checks the fallback and the
  sentence saying the validator is never the agent.
- quickstart.md step 5.4 checks FR-011, and step 7 lists the attended and
  `CODEOWNERS` paths for the maintainer.

### Tests for User Story 3

- [X] T020 [P] [US3] Add `test_section_4_names_the_maintainer_at_the_pr_when_no_reviewer_is_named`. It asserts that `_raw_section("## 4.")` carries `the maintainer validates the classification, at the PR` and a sentence saying the validator is never the agent that classified the change (FR-010). Verify it fails before T021 with `uv run pytest -q -k maintainer_at_the_pr`

### Implementation for User Story 3

- [X] T021 [US3] In section 4, make step 4 name the validator that step 5 chooses. Make step 5 choose it in this order: a second person in `CODEOWNERS`, then a review group the maintainer confirms validates exemption claims, then the maintainer at the PR. An unattended run never counts a review group. The validator is never the agent and never blank. Attended, the agent confirms the fallback with the maintainer. Unattended, it writes the fallback to `## Open decisions` with the contract's default. Verify with T020
- [X] T022 [US3] In section 9, add one exception to "State no rule for the question elsewhere in the record": the drawing names the fallback validator while the open decision stands. Verify with `uv run pytest -q tests/test_testing_strategy_skill.py`
- [X] T023 [US3] Validate Phase 5 with `uv run pytest -q tests/test_testing_strategy_skill.py` — merge gate

---

## Phase 6: User Story 4 - wfctl run through `uv run` (P2)

**Goal**: the skill and the wrapper grant each read-only command bare and
after `uv run`, and grant `arch accept` in neither form.

**Independent Test**: the grant tests pass, and the headless pfms rerun makes
at least one `uv run wfctl` call with no denial naming `wfctl`.

### Verification

- `_GRANTS`, the grant-line tests, and the narrowed needle test.
- quickstart.md steps 4 and 5.1.

### Tests for User Story 4

- [X] T024 [US4] In `tests/test_testing_strategy_skill.py`, add the four `uv run` entries to `_GRANTS`, and extend the no-accept test to `uv run wfctl arch accept testing-policy`. Narrow the `uv run` needle in `test_no_shipped_file_names_the_wfctl_repository` to the regex `uv run(?! wfctl)`, and add a docstring line saying any repository that pins wfctl through uv runs it as `uv run wfctl` (FR-012, FR-013). Verify they fail before T025 with `uv run pytest -q -k "grant or wfctl_repository"`

### Implementation for User Story 4

- [X] T025 [US4] Set the `allowed-tools` line in `wfctl/agents/skills/testing-strategy/SKILL.md` and `wfctl/agents/commands/testing-strategy.md` to the line in contracts/skill-output.md. Add one sentence to the skill's intro telling the agent to run each `wfctl` command as `uv run wfctl` if the repository runs wfctl that way. Verify with T024
- [X] T026 [US4] Validate Phase 6 with `uv run pytest -q tests/test_testing_strategy_skill.py` — merge gate

---

## Phase 7: Polish and the pfms rerun

**Purpose**: meet the definition of done, and run the skill so it reaches all
four rules.

- [X] T027 Change quickstart.md step 1 to diff against `$(git merge-base origin/main HEAD)` instead of `origin/main`, so a merge of #891, #877, or #890 doesn't make the check fail (PR-015). Then run both checks. The template diff prints nothing, and `sed -n '/^## 7\./,/^## 8\./p'` of the edited skill matches `<scratchpad>/section7-before.md`. Verify with `diff` exiting 0
- [X] T028 [P] Create `changes/893.change.md` with `uv run towncrier create 893.change.md --content "..."`, saying what a maintainer running `/testing-strategy` outside wfctl now sees. Verify with `uv run wfctl verify`
- [X] T029 Change quickstart.md step 2 to turn auto-approve on in the scratch copy, since the skill follows the attended rules unless `wfctl status --json` reports `auto_approve: true` (PR-017). With the working directory at `$S`, run `uv run --project <worktree> wfctl auto-approve on`, then check that `uv run --project <worktree> wfctl status --json` reports `auto_approve: true`. If the command refuses the copy, write `{"auto_approve": true}` to `mode.json` in the copy's state dir (from `wfctl state-dir`) and check again. Verify with the `jq .auto_approve` output
- [X] T030 Run `uv run wfctl install-skills`, then `uv run wfctl doctor`; verify that `doctor` exits 0
- [X] T031 Run quickstart.md steps 2 to 6 against a scratch copy of pfms, and check each case in step 5. If a case doesn't show, fix the skill or the copy and run step 4 again. Save `run.jsonl`, the closing lines, and the draft policy under `<scratchpad>/pfms-rerun/`. Verify with quickstart.md steps 5 and 6
- [X] T032 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate

---

## Dependencies & Execution Order

- Phase 1 runs first, then Phase 2. T003 comes before every new test, and T004
  depends on nothing.
- Phases 3 to 6 each depend only on Phase 2. They all edit `SKILL.md`, so they
  run in order: US1, US2, US3, then US4. T017 and T022 both edit section 9, so
  T022 follows T017.
- Phase 7 follows all four stories. T029 and T030 both come before T031.

## Parallel Opportunities

- T004 runs beside T003.
- T005 to T008 are separate test functions, so they can be written together.
- T018 edits a spec file, so it runs beside T016 and T017.
- T028 runs beside T027 and T029.

## Implementation Strategy

1. The MVP is Phase 3. User Story 1 alone stops the run from dropping area
   reasons without telling the maintainer.
2. US2, US3, and US4 follow, each passing its own merge gate.
3. The pfms rerun comes last, and it has to reach all four cases before the PR
   opens.
~~~~

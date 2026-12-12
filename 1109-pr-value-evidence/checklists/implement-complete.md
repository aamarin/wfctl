Implementation complete: 2026-12-09

## Tasks at completion

~~~~markdown
# Tasks: PR descriptions lead with value and evidence

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `test-plan.md`
**Tests**: required. `testing-policy.md` asks for each failing test to be committed before the code that makes it pass, and every change here is agent-facing or runtime, so none claims the exemption.

Design records: none, since `design.md` records no level-3 decision.

## Format

`- [ ] T### [P?] [US#?] [O#, ...] Description with file path; verify with ...`

Obligation tags come from `test-plan.md`. O15 is `reused` and needs no task.

## Phase 1: Setup

- [x] T001 Add the release note `changes/1109.change.md` with `uv run towncrier create 1109.change.md --content "…"`, saying PR descriptions now lead with value and evidence, `check-body` counts only visible disclosures, and `doctor` names an unedited older PR template; verify with `uv run wfctl verify --light` (release note check)

## Phase 2: Foundational

- [x] T002 Add `visible(body: str) -> str` to `wfctl/_sections.py`: walk the body with `core.walk_markdown`, and outside fenced code remove HTML comments (unclosed runs to the end) and `<details>` blocks matched case-insensitively with any attributes (nested to the outermost `</details>`, unclosed to the end), keeping each block's `<summary>` text; docstring says why (research.md R1); verify with T003
- [x] T003 [O23, O25] Unit tests for `visible` in `tests/test_sections.py`: comment, unclosed comment, `<details>`, `<details open>`, `<DETAILS class="x">`, nested, unclosed, fenced `<details>` and fenced unclosed `<!--` left alone, `<summary>` text kept (C25, C27, C29 at helper level); commit failing before T002

**Checkpoint**: `uv run pytest -q tests/test_sections.py` green.

## Phase 3: User Story 1 - The maintainer reads a PR and sees the outcome first (P1) 🎯 MVP

**Goal**: both templates use the seven-section order, and the skill writes bodies that lead with value and name unmet criteria in Summary.
**Independent Test**: write bodies with the installed skill for a one-line fix and for #1085; the fix has 4 sections and #1085's 8 of 15 is named in Summary.
**Verification**: `uv run pytest -q tests/test_install_config.py tests/test_opening_a_change_sections.py tests/test_skill_cross_references.py tests/test_panel_stays_out_of_the_body.py tests/test_shape.py tests/test_test_planning_skill.py tests/test_testing_review_skill.py tests/test_testing_review_post_code.py`, `uv run wfctl check config`, then the walkthrough in T016.

### Tests (commit failing first)

- [x] T004 [P] [US1] [O1, O2] In `tests/test_install_config.py`, test that each template's `##` headings outside comments equal exactly the expected list in order (seven sections, plus Type of Change in the shipped copy), and that this repo's `.github/pull_request_template.md` carries `Needs a spec?` and `Moves a boundary?` under Engineering details outside `<details>` (C1); update the existing drift and Type of Change tests (~430-484) to the new sections
- [x] T005 [P] [US1] [O7, O18, O21] New `tests/test_opening_a_change_sections.py`: the skill holds each row of the conditional-reporting table and the rule against collecting evidence to fill a section (C8); Step 3's default shape names the seven sections (C20); it tells the agent to keep required disclosures outside collapsed blocks (C23) and to name each unmet success criterion in Summary in one line (C31)
- [x] T006 [P] [US1] [O17, O21] In the same file, test that `opening-a-change/SKILL.md`, `test-planning/references/plan-contract.md`, `examples/cross-boundary-feature.md`, and `examples/non-behavioral-edit.md` name Limitations and decisions and Validation before Additional Context and Test Details (C18); update `tests/test_testing_review_skill.py:958` and `tests/test_test_planning_skill.py:1125-1132` to the new wording
- [x] T007 [P] [US1] [O16] In `tests/test_panel_stays_out_of_the_body.py`, apply the shipped-template panel rule to this repo's template too (C28)
- [x] T008 [P] [US1] [O6] In `tests/test_check_body_visibility.py` (created here if T015 hasn't yet), test that the 4-section bug-fix body from `design.md` passes `check-body` under this repo's `change_sections` (C7)

### Implementation

- [x] T009 [US1] Rewrite `wfctl/agents/configs/github/.github/pull_request_template.md` to the seven sections plus Type of Change, with omit markers per `contracts/template-sections.md`; verify with T004 and `tests/test_shape.py::test_the_template_wfctl_ships_passes_its_own_drawing_check`
- [x] T010 [US1] Rewrite `.github/pull_request_template.md` to the seven sections, `Needs a spec?` and `Moves a boundary?` visible under Engineering details, no marker on Engineering details; verify with T004, T007, and `uv run wfctl check config`
- [x] T011 [US1] Update `wfctl/agents/skills/opening-a-change/SKILL.md` Step 3 and Step 4: omit markers, the conditional-reporting table from #1109, routing each disclosure to the section by its purpose with the old name as fallback, Summary naming unmet criteria by purpose rather than by quoting its heading (FR-018, PR-027), keeping required disclosures outside collapsed blocks, and the seven-section default shape; verify with T005, T006, and `tests/test_skill_cross_references.py`
- [x] T012 [P] [US1] Update `wfctl/agents/skills/test-planning/references/plan-contract.md` (~347, ~357) and the two examples to name the validation section first and Test Details as fallback, with no heading presented as a testing policy requirement (FR-009); verify with T006
- [x] T013 [US1] Make T004 to T008 pass; run `uv run pytest -q` on the files in this phase's Verification line

### Walkthrough

- [x] T014 [US1] [O19, O27] Run `uv run wfctl install-skills`, then with the installed skill write three bodies into the spec folder's `examples/`: a one-line bug fix, #1085's change, and an evaluation; check each per C21 (unmet criteria in Summary, no file inventory, no panel output, no evidence the change didn't produce, evaluation effort reported with tables collapsed)

**Checkpoint**: US1 verifiable on its own.

## Phase 4: User Story 2 - A required disclosure can't be hidden (P1)

**Goal**: `check-body` counts every required disclosure only in visible text.
**Independent Test**: `check-body` on bodies holding each disclosure only in a comment, only in `<details>`, and in visible text.
**Verification**: `uv run pytest -q tests/test_check_body_visibility.py tests/test_sections.py tests/test_shape.py`

### Tests (commit failing first)

- [x] T015 [P] [US2] [O8, O9, O10, O23, O25, O28] New `tests/test_check_body_visibility.py`, parametrized over the six disclosures (exception reasons, plan sign-off reasons, agent sign-off line, agent-accepted slugs, pre-open person subjects, `change_sections` headings), reusing the fixtures in `tests/test_design_exceptions.py`, `tests/test_plan_review_signoff.py`, `tests/test_review_agent_sign_off.py`, `tests/test_arch_agent_accept.py`, and `tests/test_pre_open.py`: only in `<details>` is missing (C9), only in `<!-- -->` is missing (C10, `change_sections` included), visible or after a closed block passes (C11), the edge forms in C25 hide, a fenced tag or comment before a `change_sections` heading and a slug hides nothing (C27), a `<summary>` line passes (C29), and a broken drawing inside `<details>` is still reported (C30)

### Implementation

- [x] T016 [US2] In `wfctl/cli.py` `check_body_cmd`, compute `_sections.visible(body)` once and pass it to `_section_findings`, `_exception_findings`, `_agent_accept_findings`, `_agent_sign_off_findings`, and `_pre_open_findings`; keep `_shape.body_findings(body)` on the raw body; update the docstring; verify with T015
- [x] T017 [US2] Make `_sections._section` strip comments only outside fences, the same way `visible` does, so a fenced unclosed `<!--` no longer hides later `change_sections` headings (PR-026); verify with T015 (C27) and the existing `tests/test_sections.py`

**Checkpoint**: US2 verifiable on its own.

## Phase 5: User Story 3 - The template says which sections a change can leave out (P2)

**Goal**: omit markers sit where the contract says, and the skill honors them.
**Independent Test**: run the installed skill against the new template and against the 0.31.0 template for the same small change.
**Verification**: `uv run pytest -q tests/test_install_config.py`, then T020.

- [x] T018 [P] [US3] [O3] In `tests/test_install_config.py`, parametrized over the two templates, test each section's marker presence against O3's table (C3); commit failing before T009 and T010
- [x] T019 [P] [US3] [O4] In the same file, test that for each `change_sections` heading in this repo's template, neither its section nor any enclosing section carries an omit marker (C4)
- [x] T020 [US3] [O5] Walkthrough with the installed skill: this repo's new template for a one-line fix leaves out the three marked sections (C5); the 0.31.0 template from `git show v0.31.0:wfctl/agents/configs/github/.github/pull_request_template.md` gets every section answered (C6)

## Phase 6: User Story 4 - An existing install learns the template changed (P3)

**Goal**: doctor names an unedited older template and never replaces it.
**Independent Test**: `wfctl doctor` in repos holding the 0.31.0 template, the current template, an edited one, and none.
**Verification**: `uv run pytest -q tests/test_pr_template_hashes.py tests/test_doctor_pr_template.py tests/test_install_config.py`

### Tests (commit failing first)

- [x] T021 [P] [US4] [O14, O26] New `tests/test_pr_template_hashes.py`: the shipped file's SHA-256 equals `CURRENT`, `SHIPPED` equals a literal table of the 8 full hashes and ranges, and `CURRENT` isn't a key of `SHIPPED` (C14)
- [x] T022 [P] [US4] [O11, O13, O29] New `tests/test_doctor_pr_template.py`: a repo holding the 0.31.0 template prints the `ℹ` line naming its release range and `_runner`'s program, and the exit code matches a run without the file (C12)
- [x] T023 [P] [US4] [O12, O20, O22, O24] Same file: no line for an edited template (bytes unchanged afterwards), the current template, no template (C13); an unreadable file, a non-UTF-8 file, and a `PULL_REQUEST_TEMPLATE/` directory print no line and doctor finishes (C24); a CRLF copy and a copy at `docs/pull_request_template.md` print no line (C26)
- [x] T024 [P] [US4] [O20] In `tests/test_install_config.py`, `install-skills` leaves an edited `.github/pull_request_template.md` unchanged (C22)

### Implementation

- [x] T025 [US4] Create `wfctl/install/_pr_template.py` with `SHIPPED`, `CURRENT`, and `stock_release(repo_root) -> str | None` per `data-model.md`; compute the 8 full hashes from the release tags (`git show vX:wfctl/agents/configs/github/.github/pull_request_template.md | sha256sum`) and record that command in the module docstring with the rule for moving `CURRENT` into `SHIPPED`; re-export lazily from `wfctl/install/__init__.py`; verify with T021 and `uv run python .github/scripts/check_imports.py`
- [x] T026 [US4] Add `_report_stock_pr_template(repo_root)` in `wfctl/cli.py` beside `_warn_missing_bootstrap`, before the "Nothing installed" gate, printing the dim `ℹ` line from `contracts/doctor-template-line.md` with `_runner(repo_root)`; never touches the exit code; verify with T022, T023
- [x] T027 [US4] Set `CURRENT` to the hash of the T009 template once T009 is final; verify with T021

## Phase 7: Polish

- [x] T028 Run `uv run ruff check wfctl/ tests/` and `uv run mypy`; fix findings
- [x] T029 Run `uv run wfctl install-skills`, `uv run wfctl check config`, and `uv run wfctl doctor`; all clean
- [x] T030 Run `uv run wfctl verify --light`, then the gap analysis from `implementing-the-plan.md` (branch coverage of the changed tests against the diff)

## Dependencies

- T002 blocks T016, T017. T003 comes before T002.
- US1 and US3 share the templates: T004, T018, T019 are committed failing, then T009 and T010 make them pass.
- US2 needs only Phase 2. US4 needs T009 final for T027.
- T014 and T020 need T011 and `install-skills`.

## Parallel examples

- Tests T004, T005, T006, T007, T008, T015, T018, T019, T021, T022, T023, T024 touch different files or independent sections and can be written together.
- T012 runs beside T011.

## Implementation strategy

1. Phase 2, then US2 (small, self-contained code change).
2. US1 and US3 together, since both rewrite the templates.
3. US4.
4. Polish, then `/speckit.analyze`.
~~~~

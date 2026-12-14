Implementation complete: 2026-12-14

## Tasks at completion

~~~~markdown
# Tasks: Finding records and install history

**Input**: Design documents from the spec folder: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `test-plan.md`
**Prerequisites**: plan.md, spec.md, test-plan.md

**Tests**: The testing policy asks for each behavior change to commit a failing test before its code. Each test task below names the test plan obligations it carries, after its story label, and is committed failing before the implementation task that follows it. Case IDs (C1 to C60) refer to `test-plan.md`.

**Organization**: Tasks are grouped by user story. #1159's tests live in `tests/test_findings.py` and `tests/test_findings_measure.py`, and #1125's in `tests/test_install_history.py`, so each issue's tests pass with the other's code removed (SC-005).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story from `spec.md` the task belongs to

## Before starting

- #696 reads `findings.json` and never writes it (spec Assumptions). #696 agreed on 2026-12-14, and its brief needs no new field: it reads a finding's path and line from the report at the entry's `slot` and `n` (comment on #696, 2026-12-14).
- Plan review round 3 (2026-12-14T15:52Z) left three MAJOR findings open, and the tasks they touch name them:
  1. PR-043: the format-only comparison runs only when the coordinator kept `<slot>.before-format.md`. T020 carries it.
  2. PR-044: the security-group lookup returns no groups when either `wfctl.json` has a problem, so it fails open. T016 carries it.
  3. PR-050 (TR-022): C59 doesn't show that an opted-in security entry is still a security finding. T040 carries it.

---

## Phase 1: Setup

**Purpose**: confirm the starting point before any code.

- [x] T001 Confirm the branch is current with `main` and the full suite is green before the first change: run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` from the repo root, and record any pre-existing failure in the session handoff rather than fixing it here

---

## Phase 2: Foundational (blocking prerequisites)

**Purpose**: the shared parser and run lookup every #1159 story uses. This phase changes no behavior.

**⚠️ CRITICAL**: no #1159 story work begins until this phase is complete. #1125 (US4) doesn't depend on it.

- [x] T002 [P] Write C16 in `tests/test_findings.py`: for each report fixture in the measure tests, the numbering and measure's severity counts agree, and match the counts measure gave before the parser moved [O15, O27]; this case passes before and after the move, so it's committed green first
- [x] T003 Move the severity parser (`_SEVERITY_LINE` and its helpers) from `wfctl/evidence/_measure/_sources.py` into the new `wfctl/evidence/_findings.py` unchanged, fences included, and import it back in `_sources.py` (research R1); verify with T002 and the existing measure tests (`uv run pytest -q tests/ -k measure`)
- [x] T004 Add `run_at(agent_dir, group, number)` beside `latest_run` in `wfctl/_review.py`, so `_findings.py` never builds run paths itself (research R3); verify with a unit test in `tests/test_findings.py` that reads run 2 of a three-run fixture
- [x] T005 Checkpoint: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `.github/scripts/check_imports.py` pass with no new baseline line

---

## Phase 3: User Story 1 - Each reviewed finding has a stored record (Priority: P1) 🎯 MVP

**Goal**: `wfctl review findings <group> --file <table.json>` numbers each counted report's findings, refuses a table that leaves one out or a report it can't number, checks every commit against git, and writes `findings.json` in the run folder.

**Independent Test**: record a table for a completed run with two reports and three findings, and check that `findings.json` holds three entries. Then record a table missing one finding, and check that the command fails, names it, and leaves no `findings.json`.

### Verification

- `uv run pytest -q tests/test_findings.py`
- `uv run wfctl review findings code --file <table.json>` on a scratch run folder prints `✓ recorded <k> findings` and writes `findings.json`

### Numbering and the format check

- [x] T006 [P] [US1] Write C23, C24, C25, and C55 in `tests/test_findings.py`: three malformed shapes beside recognized findings are refused naming report and line, `Request changes` with no finding is refused, `Approve` with none records clean, and the prose, heading, backtick, and code forms are never malformed [O24, O25, O26]
- [x] T007 [US1] Implement numbering by position among severity lines and the format check with the three patterns from research R2 in `wfctl/evidence/_findings.py`; verify with T006

### Table validation

- [x] T008 [P] [US1] Write C2, C7, C38, and C39 in `tests/test_findings.py`: a missing entry, an unnumbered finding, an unknown disposition or evidence kind, a slot with no report, a duplicate entry, `n` below 1, a missing required field, a wrong type, and a `--file` that isn't a JSON list are each refused with a `✗` line and no traceback [O2, O6, O32, O47, O48]
- [x] T009 [US1] Implement shape and coverage validation in `wfctl/evidence/_findings.py`, validating the whole table before any write (research R9); verify with T008
- [x] T010 [P] [US1] Write C19, C27, C28, C33, and C58 in `tests/test_findings.py`: `escalated` is allowed only where the trunk's group runs `testing-review`, a security `deferred` is refused naming `unverified` with `issue` or `held`, the evidence pairings of research R7 are enforced, an extra field and an unknown `vulnerability` are refused, and `rule` must be a rule name [O18, O34, O35, O38, O42, O65]
- [x] T011 [US1] Implement disposition, evidence, field, and `rule` checks in `wfctl/evidence/_findings.py`, reading `escalated` from the trunk's groups only (`_review.trunk_config`); verify with T010
- [x] T012 [P] [US1] Write C4, C5, and C51 in `tests/test_findings.py`: an `applied` or `accepted` entry stores its branch commit as the full SHA, one with no commit, a trunk-only commit, or an unknown SHA is refused [O4, O60]
- [x] T013 [US1] Implement commit resolution with `git rev-parse --verify <sha>^{commit}` and the branch check with `_review.branch_commits` and `_review.trunk_refs` in `wfctl/evidence/_findings.py` (research R4); verify with T012

### Run selection, re-judging, and the writer

- [x] T014 [P] [US1] Write C18, C29, and C32 in `tests/test_findings.py`: an incomplete run is refused, a report that stopped counting after completion is refused naming the reason, and the default run is the latest completed one [O17, O36, O37]
- [x] T015 [US1] Implement run selection with `_review.run_at` and `latest_run`, and re-judge each counted report with `_review._roster` in `wfctl/evidence/_findings.py` (research R3); verify with T014
- [x] T016 [US1] Implement `is_security_finding` in `wfctl/evidence/_findings.py` with the four sources of research R5, and make the group lookup fail closed when either `wfctl.json` has a problem rather than returning no groups (carries PR-044); verify with C41 in T037 and with a new case in `tests/test_findings.py` where the branch's `wfctl.json` doesn't parse and an `audit` group on the trunk runs `reviewing-security`
- [x] T017 [P] [US1] Write C1, C20, and C40 in `tests/test_findings.py`: a complete table writes `findings.json` with format, run, report SHA-256s, and no key for an optional field left out; a second record replaces it; a refused table leaves the earlier file byte-identical [O1, O20, O21, O49]
- [x] T018 [US1] Implement the `findings.json` writer with `core.write_atomic` in `wfctl/evidence/_findings.py` (research R9, data-model.md); verify with T017
- [x] T019 [P] [US1] Write C37 and C56 in `tests/test_findings.py`: a format-corrected report with its kept original records and stores the corrected SHA-256, and a correction that changes a severity, adds a finding, changes a `Relayed` line, or changes text after the severity word is refused naming the first differing line [O46, O63]
- [x] T020 [US1] Implement the format-only comparison against `<slot>.before-format.md` in `wfctl/evidence/_findings.py` (research R14), and settle PR-043: a format refusal writes `<slot>.before-format.md` itself, so a corrected report with no kept original can't skip the comparison; verify with T019 and a case in `tests/test_findings.py` where the coordinator overwrites `<slot>.md` after a refusal without making a copy, and a case where a second refusal leaves the first copy unchanged (C61, O68 and O69)

### The command

- [x] T021 [P] [US1] Write C50 in `tests/test_findings.py`: a run completes, and `last_run_blocker` returns the same result, with no `findings.json` and with a kept format copy; the existing tests in `tests/test_review_agent_sign_off.py` pass unchanged [O59]
- [x] T022 [US1] Add the `review findings <group> [--run N] --file <path>` command in `wfctl/cli.py`, re-export `record_findings`, `FindingsRefused`, and the numbering function from `wfctl/evidence/__init__.py`, the last for #696's brief to read a finding's line from its report, and print the output and refusal lines of `contracts/review-findings.md`; verify with T021 and `uv run wfctl review findings --help`
- [x] T023 [US1] Checkpoint: `uv run pytest -q tests/test_findings.py tests/test_review_agent_sign_off.py`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `.github/scripts/check_imports.py`

---

## Phase 4: User Story 2 - A repeated finding links to the earlier one (Priority: P1)

**Goal**: an entry names an earlier finding with `same_as`, and measure counts one distinct defect raised twice.

**Independent Test**: record two runs, where run 2's finding names run 1's with `same_as`, and check that measure reports one distinct defect, raised twice, repeated once.

### Verification

- `uv run pytest -q tests/test_findings.py -k same_as` and `uv run pytest -q tests/test_findings_measure.py -k "distinct or duplicate"`

- [x] T024 [P] [US2] Write C8 in `tests/test_findings.py`: `same_as` to an unrecorded finding, a later run, another group's run, and an A→B→A loop are each refused [O7, O19]
- [x] T025 [US2] Implement `same_as` validation against the same table and earlier runs' `findings.json` in `wfctl/evidence/_findings.py` (research R6); verify with T024
- [x] T026 [P] [US2] Write C3 and C44 in `tests/test_findings_measure.py`: across two runs measure reports `distinct: 1`, `raised: 2`, `repeated: 1`, and within one run `duplicates: 1`, `repeated: 0` [O3, O22, O53]
- [x] T027 [US2] Checkpoint: T026 fails until Phase 5's summary lands, so run it again after T033; `uv run pytest -q tests/test_findings.py` passes now

---

## Phase 5: User Story 3 - Measurement reports findings and never fakes a zero (Priority: P2)

**Goal**: `wfctl measure` reports raised, distinct, repeated, duplicate, and per-disposition counts per run, group, and slot, and reads an unrecorded run as unavailable, never 0.

**Independent Test**: measure a branch with one recorded run and one unrecorded run, and check that the second reads unavailable with no 0 in its place.

### Verification

- `uv run pytest -q tests/test_findings_measure.py`
- `uv run wfctl measure` on this branch exits 0, and `measurement.json` carries the shapes in `contracts/measure-findings.md`

- [x] T028 [P] [US3] Write C21, C31, C36, and C57 in `tests/test_findings_measure.py`: a table that doesn't parse reads unavailable with a reason, a re-recorded run keeps only the new table's fields, a changed report reads `partial`, both record kinds carry `ts` so the previous `_UNTIMED` list reads no damaged line, and a table that stops parsing keeps its stored `finding` records [O22, O40, O41, O45, O64]
- [x] T029 [US3] Implement `finding_records(agent_dir)` in `wfctl/evidence/_measure/_sources.py`, call it from `_collect.py`, and give both kinds wholesale replacement in `merge` in `_records.py`, with `_UNTIMED` unchanged (research R10); verify with T028
- [x] T030 [P] [US3] Write C6, C10, C43, and C46 in `tests/test_findings_measure.py`: an unrecorded run reads `not-recorded`, verification reads verified or unverified for each fixture of research R11 including a light verify, and `by_disposition`, `by_evidence`, and group totals are right with plan pass entries reading `no-run-folder` [O5, O9, O52, O55]
- [x] T031 [US3] Implement the per-run `dispositions` block, the `findings` block with its per-finding `effort` list (`commit_count`, and `tokens` unavailable with reason `not-attributable`, FR-013b), and verification at read time in `wfctl/evidence/_measure/_summary.py` (research R11); verify with T030 and C26 (T038)
- [x] T032 [US3] Join each slot to its requested and observed model from the run entry's `reviewers` in `wfctl/evidence/_measure/_summary.py`; verify with the per-slot assertions in C21 (T028)
- [x] T033 [US3] Checkpoint: `uv run pytest -q tests/test_findings_measure.py tests/test_findings.py`, including T026, and `uv run wfctl measure` exits 0 on this branch

---

## Phase 6: User Story 3a - Security findings are measured without disclosing them (Priority: P2)

**Goal**: a security finding withholds its summary, evidence ref, rule, and commit SHAs unless the trunk's `wfctl.json` sets `file_security_findings: true`, and measure counts security findings without copying any typed text.

**Independent Test**: record a security run with a summary, a rule, and a commit offered for one entry. The command refuses the summary, the rule, and the evidence ref, stores the commit count, and lists the withheld fields. Then set the setting on the trunk, record the same table, and check that nothing is withheld.

### Verification

- `uv run pytest -q tests/test_findings.py -k security` and `uv run pytest -q tests/test_findings_measure.py -k security`
- Each threat model row W1 to W10 and A5 in `docs/architecture/finding-records-beside-reports.md` maps to a passing case

- [x] T034 [P] [US3a] Write C9, C34, C42, and C45 in `tests/test_findings.py`, each fixture pinning the trunk's `file_security_findings` off: a security entry refuses `summary`, `ref`, and `rule`, stores `commit_count` and `withheld`, a `vulnerability: confirmed` code entry is a security finding, a `same_as` duplicate of a security finding is one too, and an `unverified` security entry with kind `issue` and no `ref` records [O29, O43, O51, O54]
- [x] T035 [US3a] Implement `withheld_fields(entry, security, opted_in)` in `wfctl/evidence/_findings.py` and apply it in validation and the writer (research R8); verify with T034
- [x] T036 [US3a] Read `opted_in` from `_review.trunk_security_findings(repo_root).allowed`, treating every refusal of that reader as not opted in (research R8, FR-008e); verify with T039
- [x] T037 [P] [US3a] Write C41 in `tests/test_findings.py`, with the setting pinned off: the threat model forms W4 to W7 are refused or withheld, each naming the field, and an applied security entry has no `commits` key in `findings.json` or `measurement-records.jsonl` [O50]
- [x] T038 [P] [US3a] Write C26 in `tests/test_findings_measure.py`, with the setting pinned off: security counts per slot and run, one confirmed vulnerability per defect, rejected, unresolved, unknown classification, commit count, verification and SHAs `withheld`, and token effort `not-attributable` [O30, O31, O33]
- [x] T039 [P] [US3a] Write C59 and C60 in `tests/test_findings.py`: with the trunk opted in, a security entry keeps its summary, ref, rule, and commits with no `withheld` key, and measure's `finding` record holds `rule` and `commits` but no `summary` or `evidence.ref`; with the setting only on the branch, or a clone with no default branch on `origin`, the same entry is refused naming `summary`. Carry PR-050 (TR-022): the opted-in entry is still written `security: true`, counted under `findings.security`, and a `deferred` opted-in security entry is still refused [O66, O67]
- [x] T040 [US3a] Make the security block of `wfctl/evidence/_measure/_summary.py` read `withheld` only when the entry lists the field, and copy no `summary` or `evidence.ref` from any record (threat model W8); verify with T038 and T039
- [x] T041 [US3a] Checkpoint: `uv run pytest -q tests/test_findings.py tests/test_findings_measure.py`, and walk W1 to W10 and A5 against the cases that cover them

---

## Phase 7: User Story 4 - Each install leaves a lasting record (Priority: P2)

**Goal**: every `wfctl install-skills` appends one `install` event per layer after saving the manifest, and measure lists each install with its hash and dates each run's bundle. This phase depends only on Phase 1.

**Independent Test**: run `install-skills` twice from two bundles with different hashes, and check that the event log holds both installs with their hashes and times.

### Verification

- `uv run pytest -q tests/test_install_history.py`
- `uv run wfctl install-skills` in this worktree appends `install` events to `$(wfctl state-dir)/events.jsonl`, and none holds a path

- [x] T042 [P] [US4] Write C11, C12, C14, C15, C30, C47, and C52 in `tests/test_install_history.py`: two installs give two events with both hashes, a failed manifest save writes none, a `--from` install records `directory` and no path, a detached HEAD writes none and warns, an append failure warns and exits 0, each layer gets an event with the one content hash, and `source_commit` follows research R12 [O10, O11, O13, O14, O39, O56, O61]
- [x] T043 [US4] Add the install event after the final `_save_manifest` in `install_skills_cmd` in `wfctl/cli.py`, take `source_kind` from `install._provenance`, and add the five fields to `_EVENT_FIELDS` (research R12); verify with T042
- [x] T044 [P] [US4] Write C13, C22, C35, C48, C53, and C54 in `tests/test_install_history.py`: measure lists each install in the interval, transcript-only installs read `hash: unknown`, an event and a transcript install of one version within 120 seconds are one install, a run's own `method.bundle` wins, and the interval edges hold [O12, O23, O44, O57, O62]
- [x] T045 [US4] Read install events in `_method_at` and add `identity.installs` in `wfctl/evidence/_measure/_sources.py` and `_summary.py`; verify with T044
- [x] T046 [US4] Checkpoint: `uv run pytest -q tests/test_install_history.py`, then `uv run wfctl install-skills` and read the new events back

---

## Phase 8: User Story 5 - The review skill tells the agent to record the table (Priority: P3)

**Goal**: the review skills ask for findings in the recognized format, and `fanning-out-code-review` tells the coordinator to check the format while reconciling, to ask for a format correction instead of a new review, and to record the table.

**Independent Test**: install the skills with `uv run wfctl install-skills`, follow Step 5 on a scratch run folder, and record a table.

### Verification

- C17, the walkthrough in plan.md Order of work step 5
- `uv run pytest -q tests/ -k skill` for the skill cross-reference tests

- [x] T047 [P] [US5] Add one rule to `wfctl/agents/skills/code-review/SKILL.md` and one to `wfctl/agents/skills/reviewing-security/SKILL.md`: every actionable finding uses the recognized severity form, whatever the verdict (FR-012d); verify with T050
- [x] T048 [US5] Edit `wfctl/agents/skills/fanning-out-code-review/SKILL.md`: Step 4 checks for concerns outside the format and asks for a format-only correction (FR-012e, FR-012f), and Step 5 records the table with `wfctl review findings`, naming the file shape and what to do on each refusal (FR-012); leave Step 2 alone (research R13); verify with T050
- [x] T049 [US5] Run `uv run wfctl install-skills` and `uv run wfctl doctor`; doctor reports no drift
- [x] T050 [US5] Walk through C17 on the installed tree: seed a correctness and a security defect, run one reviewer on each installed skill, follow Step 4 on a report with a prose-only concern, follow Step 5 through a format refusal, a kept `<slot>.before-format.md`, and a successful record [O16, O28]

---

## Phase 9: Polish and cross-cutting concerns

- [x] T051 [P] Add `changes/1159.addition.md` and `changes/1125.addition.md` with `uv run towncrier create`, each saying what a wfctl user notices; verify with `wfctl verify --light`
- [x] T052 Run `uv run wfctl check config` and `uv run wfctl doctor`; both are clean
- [x] T053 Walk through C49 in a scratch worktree: revert the #1125 commits and run `tests/test_findings*.py`, then revert the #1159 commits and run `tests/test_install_history.py`; each passes [O58]
- [x] T054 Run the full definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, then `wfctl verify`

---

## Dependencies and execution order

### Phase dependencies

- Phase 1 has no dependency.
- Phase 2 depends on Phase 1 and blocks Phases 3 to 6.
- Phase 3 (US1) is the MVP. Phases 4 (US2), 5 (US3), and 6 (US3a) build on its validation and writer.
- Phase 5's T026 is written in Phase 4 and passes once T031 lands.
- Phase 6 depends on Phase 3's `is_security_finding` (T016) and Phase 5's summary (T031).
- Phase 7 (US4) depends only on Phase 1 and can run beside Phases 2 to 6.
- Phase 8 depends on Phase 3's command, since the walkthrough runs it.
- Phase 9 depends on every story.

### Within each story

- A test task is committed failing before its implementation task.
- Tasks that edit `wfctl/evidence/_findings.py` run in order, since they share the file.

### Parallel opportunities

- Test-writing tasks marked [P] in one phase touch the same test file but separate test functions, so they can be drafted together and committed one at a time.
- Phase 7 (US4) runs beside Phases 2 to 6, since it touches `wfctl/cli.py`'s install path, `tests/test_install_history.py`, and `_method_at`, and no finding code.
- T047 runs beside any task outside Phase 8.

## Implementation strategy

1. MVP: Phases 1 to 3. `wfctl review findings` records a complete table and refuses an incomplete one.
2. Add US2 and US3, so measure reads the tables.
3. Add US3a, the security rule and the opt-in.
4. US4 can land at any point, since it's independent.
5. US5 and the polish phase close the branch.

## Design records

Design records: 1 listed in design.md
  docs/architecture/design/1159-finding-identity-from-report-position.md
~~~~

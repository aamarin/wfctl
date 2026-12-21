Implementation complete: 2026-12-21

## Tasks at completion

~~~~markdown
# Tasks: A branch's measurement counts only the reviews it can prove are its own

**Input**: `spec.md`, `plan.md`, `data-model.md`, `research.md`, `contracts/cli-and-report.md`, `quickstart.md`, and `test-plan.md` in the branch's spec folder
**Prerequisites**: the plan review is signed off at plan.md 47b2b94. `data-model.md` states every counting rule, so a task that needs a rule reads it there.

**Tests**: every case marked `yes` under `Fails before` in `test-plan.md` gets its test committed before its code, and the test fails on an assertion about the behavior (O7, `testing-policy.md`). Each test task names the obligations it carries.

**Organization**: one phase per user story in `spec.md`. User Story 1 reads `review-round` events that its tests write directly, so it doesn't wait on User Story 2's writer. Phase 6 joins the two through the CLI.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel, since it touches a different file and waits on no incomplete task.
- **[Story]**: the user story the task belongs to.

**Names**: `spec.md` calls the `review-round` event a "round entry". `data-model.md` uses "Round entry" for an item in the summary's `rounds[]` list. The tasks say "the `review-round` event" for the first and "the `rounds` list" for the second.

## Path conventions

Single project: `wfctl/` and `tests/` at the repository root. The committed fix from earlier on this branch (549ef157, 91b8876d, 8d1ecc81) stays, and C1, C3, C4, C5, and C7's tests already exist.

---

## Phase 1: Setup

**Purpose**: confirm the starting point before any test is added.

- [x] T001 Run `uv run pytest -q tests/test_measure_collect.py tests/test_measure_summary.py tests/test_measure_reviews.py tests/test_rounds_measure.py tests/test_review_cap_facts.py tests/test_measure_cli.py` and `wfctl verify --light` at 95b1255, and note any failure before changing code — merge gate

---

## Phase 2: Foundational (blocks every story)

**Purpose**: the records keep the evidence every later step reads, and the summary's schema moves to 2.

### Verification

- C29 in `tests/test_measure_summary.py` fails before T003 and passes after it.
- `uv run mypy` and `uv run ruff check wfctl/ tests/` stay green.

- [x] T002 [P] Add C29 to `tests/test_measure_summary.py`, parametrized over a `review-round` event with `round` as a string, one with no `created`, and one with an extra `path` and `summary`: the first two confirm no round, and no record keeps `path` or `summary` [O33, O7]
- [x] T003 Keep `review`, `round`, `created`, `recorded_at`, and `checksum` on a `review-round` event in `event_records` in `wfctl/evidence/_measure/_sources.py`, type-checking `review`, `round`, and `created` and keeping none of the fields when one fails (data-model.md, Records item 1); verify with T002
- [x] T004 Add the round file's own `recorded_at` to each round's `finding-table` record in `_round_records` in `wfctl/evidence/_measure/_sources.py`, separate from `ts`, and leave it out when the file has none (data-model.md, Records item 2); verify with `uv run pytest -q tests/test_rounds_measure.py`
- [x] T005 Move `SCHEMA` in `wfctl/evidence/_measure/_records.py` from 1 to 2 and `RULES` in `wfctl/evidence/_measure/_activity.py` forward one, leaving the records `FORMAT` as it is (research R7); verify with `uv run pytest -q tests/test_measure_summary.py tests/test_measure_collect.py`
- [x] T006 Validate Phase 2 with `wfctl verify --light` — merge gate

**Checkpoint**: the records carry the round evidence, and nothing reads it yet.

---

## Phase 3: User Story 1 - A child branch in a shared folder reports only its own reviews (Priority: P1) 🎯 MVP

**Goal**: in a shared folder, the summary and the report count only what the branch's own records confirm, and list the rest as unknown with the possible range.

**Independent Test**: build a shared folder in which a sibling and the child both wrote reviews and rounds, measure the child, and check the confirmed totals, the unknown counts, and the ranges.

### Verification

- Every test task below fails before its implementation task and passes after it, except C3, C4, C17, and C26, which pass before and after.
- `uv run pytest -q tests/test_measure_collect.py tests/test_measure_summary.py tests/test_measure_reviews.py tests/test_rounds_measure.py`.
- C8 shows a branch with its own folder reports the same counts, findings, and tokens it did before.

### Tests for User Story 1

- [x] T007 [P] [US1] Rename and change C2 in `tests/test_measure_collect.py` (`test_an_epic_childs_review_nothing_ties_to_it_is_kept_and_marked_uncertain`): a section after the branch's first record with no write tied to it reads `unknown` ownership and leaves `uncertain` false, with a test name that states the new behavior [O20, O7]
- [x] T008 [P] [US1] Rename and change C7 in `tests/test_measure_collect.py` (`test_an_epic_child_with_nothing_to_date_its_start_keeps_every_review_as_uncertain`): with no event, prompt, call, or commit, every shared pass and round reads `unknown` and the review range starts at 0, with a test name that states the new behavior [O21, O7]
- [x] T009 [P] [US1] Add C8 to `tests/test_measure_collect.py`: a branch with its own folder holding two plan passes, two rounds with findings, one review group run, and linked calls, with no `review-round` events; every review and round reads `confirmed`, the ownership block shows no unknown, and the counts, findings, and tokens equal the same records summarized before the change [O10, O7]
- [x] T010 [P] [US1] Add C9 to `tests/test_measure_summary.py`: a `code` run from the branch's own folder and a testing pass from its own writes, beside a confirmed testing round recorded right after the pass; both read `confirmed` for review and results, the testing pass's `dispositions` holds `{"availability": "unavailable", "reason": "shared-plan-results"}`, and the round's `rounds` entry carries its counts [O11, O7]
- [x] T011 [P] [US1] Add C10 to `tests/test_measure_summary.py`: the branch's reviewer writes `plan-review.md` at 10:00, a sibling's section is headed 10:01, and the branch's own at 10:03; the tied pass reads review `confirmed`, results `unknown` with `shared-plan-results`, tokens measured; its `findings`, verdict, `from_fixes`, `reason`, `due`, and `dispositions` hold the unavailable shape, `method` and `inputs` are absent, and a plan pass with no own write reads `no-own-write` [O12, O22, O7]
- [x] T012 [P] [US1] Add C11 to `tests/test_measure_summary.py`: a round matching one creating `review-round` event and a confirmed plan pass that pairs with it; the round reads `confirmed`, and each of its findings counts once in the confirmed total [O13, O7]
- [x] T013 [P] [US1] Add C12 to `tests/test_measure_summary.py`, parametrized over a round with no event (`no-round-event`), an event one second off (`round-event-mismatch`), two creating events (`conflicting-round-events`), an event line that isn't JSON (`no-round-event`), a round record with no `recorded_at`, and an event with no `recorded_at` (both `round-event-mismatch`); each reads `unknown` with its reason and adds no confirmed finding [O14, O22, O7]
- [x] T014 [P] [US1] Add C13 to `tests/test_measure_collect.py`: two siblings in one epic folder recording sections and rounds alternately, with events only in each one's own log; branch A confirms rounds 1 and 3 and reads 2 and 4 `unknown`, the sibling's summary is the mirror image, and a second parameter gives sibling round 4 a fixed finding whose fix cites a commit on branch A's history, which still reads `unknown` for branch A [O15, O7]
- [x] T015 [P] [US1] Add C16 to `tests/test_measure_summary.py`: an unknown pass reads tokens unavailable with `unknown-ownership`, a confirmed pass with no linked calls reads unavailable with its own reason, a confirmed pass whose calls sum to 0 reads 0 measured, and only the second marks the confirmed token total incomplete [O18, O7]
- [x] T016 [P] [US1] Add C17 to `tests/test_measure_summary.py`: the confirmed token total equals the branch's linked calls on confirmed reviews, and a sibling's writer named on a pass with no calls in the branch's logs adds nothing; passes before and after [O19]
- [x] T017 [P] [US1] Add C18 to `tests/test_measure_summary.py`, parametrized as `test-plan.md` gives it: 2 confirmed and 3 unknown, 0 of 5 including one with no own record to date the start, and the third parameter with 2 `code` runs, an unfinished plan pass with an own write, and a plan pass with no round and no own write, giving 5 confirmed, 4 unknown, the range 5 - 9, and "reviews 5 confirmed, 4 unknown (code 2, plan 7)"; also asserts schema 2, the rules version, `kind` on every review, and `ownership` on every review and `rounds` entry [O20, O21, O22, O7]
- [x] T018 [P] [US1] Add C23 to `tests/test_measure_summary.py`: an event naming a testing round with no file, and one naming plan round 2 while only testing round 2 exists; neither confirms a round, and no round appears for the missing file [O27, O7]
- [x] T019 [P] [US1] Add C25 to `tests/test_measure_summary.py` as `test-plan.md` gives it: a confirmed round with 2 applied (one fixed with one commit, one `security` with `vulnerability` `confirmed`) and 1 rejected, and an unknown round with 3 applied (one fixed with two commits, one `security` confirmed); asserts `findings.security` 1 raised and 1 confirmed, `findings.effort` with only the confirmed round's fix, confirmed dispositions 2 applied and 1 rejected, the plan group's `unknown` count 3, no disposition range, the findings range reaching 6, and no security line in the report [O29, O7]
- [x] T020 [P] [US1] Add C26 to `tests/test_measure_reviews.py`: summarize and render the C18 summaries; no `measurement.json` key names a released bug, a release, or a deployment, and the report has no "defect", "bug", "released", or "production"; passes before and after [O30]
- [x] T021 [P] [US1] Add C28 to `tests/test_measure_collect.py`: collect C13's folder for branch A; the records file holds every sibling pass, round, and finding, the ones left out as before the start, and branch A's `review-round` events, and each sibling review appears in `reviews` marked `unknown` [O32, O7]
- [x] T022 [P] [US1] Add C19 to `tests/test_measure_reviews.py`: render C18's summaries, one with a `mixed` record, and C8's own-folder summary; the unknown-ownership lines and table markers print with their numbers, the "Review rounds" table lists a confirmed and an unknown round with only the unknown one marked "(unknown ownership)", an unknown row's token cell reads unavailable, the "Left out" line stays, `UNCERTAIN` appears only for `mixed`, and the own-folder report has no unknown-ownership line and an unchanged compact line [O23, O7]
- [x] T023 [P] [US1] Add the render half of C27 to `tests/test_measure_reviews.py`: the 0-of-5 summary prints the can't-establish line with the 0 - 5 range and no "no findings" line [O31, O7]
- [x] T024 [US1] Run `uv run pytest -q` on the tests from T007 - T023 and confirm each `yes` case fails on an assertion about the behavior, and C17 and C26 pass; commit the tests before T025

### Implementation for User Story 1

- [x] T025 [US1] Add the `_ownership` step to `wfctl/evidence/_measure/_summary.py` in place of `_leave_out_inherited`'s "kept and marked uncertain" branch: keep the leave-out rule, then mark each pass and round with the rules in data-model.md, Ownership marks, Review entry items 1 and 2, and Round entry; `uncertain` goes back to `mixed` only; verify with T007, T008, T012, T013, T014, T018
- [x] T026 [US1] Add `kind` and `ownership` to every entry in `_pass_entries` and `_run_entries` in `wfctl/evidence/_measure/_summary.py`; in a shared folder stop attaching rounds to passes by time, and fill unknown results, testing-pass `dispositions`, and unknown-ownership tokens with the unavailable shape (data-model.md, Review entry items 3 - 6); verify with T010, T011, T015
- [x] T027 [US1] Build the `rounds` list in `wfctl/evidence/_measure/_summary.py` from the round tables the leave-out rule kept, with each round's mark and the counts `_round_dispositions` computes; verify with T010, T017
- [x] T028 [US1] Make `_findings` and `_effort` in `wfctl/evidence/_measure/_summary.py` count only confirmed rounds and review group runs, add each plan and testing group's `unknown` count, and apply the same rule to `_security` (data-model.md, "Existing figures that count only confirmed records"); verify with T019
- [x] T029 [US1] Build the `ownership` block in `wfctl/evidence/_measure/_summary.py` from the marks, with the counts, ranges, and token completeness in data-model.md, Ownership block; verify with T009, T016, T017
- [x] T030 [US1] Render the unknown-ownership lines, the review table markers, the "Review rounds" table from the `rounds` list, and the new compact line in `wfctl/evidence/_measure/_render.py` (contracts/cli-and-report.md, `measurement.md` items 1 - 6); verify with T020, T022, T023
- [x] T031 [US1] Confirm the existing C1, C3, C4, and C5 tests still pass unchanged (`test_an_epic_child_leaves_out_the_reviews_its_folder_held_before_it_started`, `test_a_branch_with_its_own_folder_counts_a_review_from_before_its_first_record`, `test_a_collection_reads_the_branchs_own_rounds`, `test_a_reviewer_agent_that_wrote_three_passes_is_counted_once`) [O1, O2, O4, O5, O6]
- [x] T032 [US1] Validate User Story 1 with `wfctl verify --light` and `uv run pytest -q tests/test_measure_collect.py tests/test_measure_summary.py tests/test_measure_reviews.py tests/test_rounds_measure.py` — merge gate

**Checkpoint**: a shared folder's summary and report count only confirmed records, and an own-folder branch's figures are unchanged.

---

## Phase 4: User Story 2 - A new round records who created it (Priority: P1)

**Goal**: saving a plan or testing round appends one `review-round` event to the branch's own event log, and a failed write leaves the round saved with a warning.

**Independent Test**: save a round, check the event in the log, record it again, and check the second event.

### Verification

- C15 and C14 in `tests/test_rounds_measure.py` fail before T035 and T036 and pass after them, run through the CLI.

### Tests for User Story 2

- [x] T033 [P] [US2] Add C15 to `tests/test_rounds_measure.py`, through `wfctl review findings --report plan-review`: record a new round, record it again unchanged, then a refused save; the log gains one `created: true` event with the round's `recorded_at` and file checksum, one `created: false` event, nothing for the refusal, and no field beyond data-model.md's list [O17, O7]
- [x] T034 [P] [US2] Add C14 to `tests/test_rounds_measure.py`: `wfctl review findings --report testing-review` with the branch's `events.jsonl` unwritable; the round file is saved, the command exits 0 and prints "⚠ round NNN is saved, but wfctl couldn't log it to this branch, so its ownership will read as unknown", and a shared-folder measurement reads that round `unknown` [O16, O7]

### Implementation for User Story 2

- [x] T035 [US2] Make `record_round` in `wfctl/evidence/_rounds.py` take the branch's state folder and append the `review-round` event with `core.append_event` inside the spec folder lock, after the round file is written, with `created` from whether this save made the round; a refused save appends nothing (research R1, data-model.md, `review-round` event); verify with T033
- [x] T036 [US2] Catch `OSError` from the append in `wfctl/evidence/_rounds.py`, return `RecordedRound` with `ownership_logged=False`, and have `cli.py` pass `resolve_agent_dir(repo_root, branch)` and print the warning while exiting 0 (research R2, contracts item 2); verify with T034
- [x] T037 [US2] Validate User Story 2 with `wfctl verify --light` and `uv run pytest -q tests/test_rounds_measure.py` — merge gate

**Checkpoint**: every new round leaves the evidence User Story 1 reads.

---

## Phase 5: User Story 3 - The round-limit cost estimate uses only confirmed figures (Priority: P2)

**Goal**: the cost estimate takes each group's last confirmed run with measured tokens, tells runs from passes by `kind`, and reads an unmarked summary as unknown.

**Independent Test**: run the estimate over a mixed summary, a custom group named `plan`, and a schema 1 summary.

### Verification

- C20, C21, C24, and the cost half of C27 in `tests/test_review_cap_facts.py` fail before T042 and pass after it.

### Tests for User Story 3

- [x] T038 [P] [US3] Add C20 to `tests/test_review_cap_facts.py`: a custom group `plan` whose run costs 900 beside a plan pass costing 400 reads `plan: 900 output tokens`; a `code` group whose last confirmed run has unavailable tokens after one costing 700 reads `code: 700 output tokens`; a `code` group whose only confirmed run has unavailable tokens reads the cost as unknown [O24, O7]
- [x] T039 [P] [US3] Add C21 to `tests/test_review_cap_facts.py`: a schema 1 summary, and a schema 2 summary with one review missing `ownership`, both read the cost as unknown, and the line says the summary has no ownership marks, as FR-019 requires [O25, O7]
- [x] T040 [P] [US3] Add C24 to `tests/test_review_cap_facts.py`: a shared-folder summary whose latest `code` review is `unknown` after an earlier confirmed `code` run costs the confirmed run [O28, O7]
- [x] T041 [P] [US3] Add the cost half of C27 to `tests/test_review_cap_facts.py`: `round_cost` over the 0-of-5 summary reads unknown, not 0 [O31, O7]

### Implementation for User Story 3

- [x] T042 [US3] Change `round_cost` in `wfctl/evidence/_cap_facts.py` to read only `kind` `run` entries with confirmed review ownership and measured tokens, take each group's last such entry, and report unknown for schema 1, a missing mark, or a group with none (data-model.md, Cost estimate; research R6). For schema 1 or a missing mark, the line also says the summary has no ownership marks (FR-019), and `contracts/cli-and-report.md` item 2 is updated to the same wording; verify with T038 - T041
- [x] T043 [US3] Validate User Story 3 with `wfctl verify --light` and `uv run pytest -q tests/test_review_cap_facts.py` — merge gate

**Checkpoint**: no reader of the summary counts a review the branch didn't confirm.

---

## Phase 6: Stories joined, and the old summary rebuilt

**Purpose**: show the round recorder and the measurement agree end to end, and that a schema 1 summary is rebuilt.

### Verification

- C30 and C22 fail before and pass after Phases 3 - 5.

- [x] T044 [P] Add C30 to `tests/test_rounds_measure.py`: in a shared epic folder, run `wfctl review findings --report testing-review` through the CLI for the child, run it again unchanged, then collect the child; the round reads `confirmed`, its findings count once, and the log holds one `created: true` and one `created: false` event [O34, O7]
- [x] T045 [P] Add C22 to `tests/test_measure_collect.py`: collecting a branch whose folder holds a schema 1 `measurement.json` and its records writes schema 2 with marks on every review, and the records file keeps every record [O26, O7]
- [x] T046 Fix whatever T044 and T045 show between `wfctl/evidence/_rounds.py` and `wfctl/evidence/_measure/`; verify with T044, T045
- [x] T047 Validate Phase 6 with `wfctl verify --light` — merge gate

---

## Phase 7: Polish and cross-cutting

- [x] T048 Update "Measuring a delivery" in `docs/reference.md`: the ownership block, the `rounds` list, the `review-round` event and its warning, `uncertain` meaning only `mixed`, and `findings.security.confirmed` as the vulnerability classification; verify by reading it against data-model.md
- [x] T049 Update `changes/1038.fix.md` so it describes the whole change for a user of wfctl; verify with `wfctl verify --light`, which runs the release note check
- [x] T050 Check branch coverage of the changed lines with the command in `test-plan.md` § Implementation and fill its Case evidence rows for C2 and C7 - C30
- [x] T051 Replace every private-project detail in the spec folder with synthetic examples, including `test-plan.md`'s Assessment and the C6 row, `testing-review.md`, and `findings/`, and grep the folder for the private project's name, issue numbers, and paths before any `wfctl store specs`
- [ ] T052 Run the full `wfctl verify` and `uv run wfctl doctor`, then a fresh `wfctl measure`, and check that its `measurement.json` carries `schema` 2 and the `ownership` block with `shared: false` (spec, Validation Strategy; quickstart step 2), then `env -u GH_TOKEN -u GITHUB_TOKEN wfctl store specs` — merge gate

---

## Dependencies and execution order

1. Phase 1, then Phase 2, which blocks every story.
2. Phases 3, 4, and 5 can start once Phase 2 is done. Phase 5's tests build summaries by hand, so it doesn't need Phase 3's code, but T042 reads the fields Phase 3 writes, so finish Phase 3 first when one agent does both.
3. Phase 6 needs Phases 3 and 4.
4. Phase 7 comes last, and T052 is the last task.

Within each story, the tests are committed first and fail, then the code makes them pass. T025 comes before T026 - T029, since they read its marks, and T030 comes after T029.

## Parallel opportunities

- T002 runs beside T004 and T005.
- T007 - T023 are independent test additions, although several share a file. They can be written in parallel and committed together in T024.
- T033 - T034 and T038 - T041 can be written beside Phase 3's tests.
- T044 and T045 run in parallel.

## Implementation strategy

User Story 1 is the MVP, since it fixes the inflated totals. User Story 2 makes new rounds confirmable, and User Story 3 stops the cost estimate from reading a sibling's review. All three land on this branch. `/speckit.decompose` decides whether they ship as one PR or several.
~~~~

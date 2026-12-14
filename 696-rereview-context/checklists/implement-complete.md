Implementation complete: 2026-12-14

## Tasks at completion

~~~~markdown
# Tasks: A brief of earlier review rounds for later reviewers

**Input**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md, test-plan.md in this spec folder
**Prerequisites**: plan.md, spec.md

**Tests**: `docs/architecture/testing-policy.md` applies. Every test task marked "fails first" is committed failing before the code that makes it pass. Each test task names the `test-plan.md` obligations it carries.

**Open plan-review findings folded in**: the second plan review left 7 MAJOR and 10 MINOR findings open in `plan-review.md`. The tasks below absorb the ones a test or a contract detail can close, under the obligation each one extends, and name the finding in brackets after the task text. PR-011 (FR-006 against R-005's one-line commit list) and PR-017's #1174 overlap are left for `/speckit.analyze` and T036, since closing them changes a planning file.

## Format: `[ID] [P?] [Story] [Obligations] Description`

## Phase 1: Setup

- [x] T001 Add the release note `changes/696.addition.md` with `uv run towncrier create 696.addition.md --content "…"`, saying a later review run now gives its reviewers a brief of earlier runs; verify with `uv run wfctl verify --light` (release-note check)

## Phase 2: Foundational

**Purpose**: the types and the lenient reader every story builds on.

- [x] T002 Create `wfctl/evidence/_brief.py` with the frozen dataclasses `EarlierRun`, `Finding`, `RunFindings`, and `Brief`, and the `FindingReader` alias, exactly as `data-model.md` lists them, with a module docstring saying why the builder takes values and does no I/O (R-001); verify with `uv run mypy` and `uv run ruff check wfctl/ tests/`
- [x] T003 [O16] Write failing tests in `tests/test_review.py` for `earlier_runs(agent_dir, group)`: run 001's `run.json` unparsable, run 001's `run.json` a JSON list, and run 001's `run.json` an object whose `commits` is a string and `reviewers` holds a non-dict, each with a readable run 002 on disk. Each comes back with run 001 `readable=False` and run 002 read, and nothing raises [PR-007]; fails first
- [x] T004 Implement `earlier_runs` in `wfctl/_review.py`: every numbered folder `_run_numbers` returns, read with `_read_json` inside `try`/`except ReviewError`, and every field type-checked before use, so a wrong-shaped record reads as unreadable rather than raising (R-003). Leave `latest_run` strict; verify with T003

**Checkpoint**: `uv run pytest -q tests/test_review.py -k earlier_runs` green.

## Phase 3: User Story 1, a later round starts with the history of earlier rounds (P1, MVP)

**Goal**: every run after a group's first gets `brief.md`, a `brief` field, and an `earlier` line, built from run records alone.

**Independent Test**: start a group's first and second runs on a test branch. The first has no brief and no `earlier` line, and the second has a brief listing run 001 and prints the line.

**Verification**: `tests/test_brief.py`, `tests/test_review.py`, and `tests/test_review_cli.py`, all green, with each "fails first" case seen failing first.

### Tests for User Story 1 (fail first)

- [x] T005 [P] [US1] [O15] In `tests/test_brief.py`, check that a built brief opens with the fixed framing paragraph from `contracts/brief-file.md` (C14); fails first
- [x] T006 [P] [US1] [O8, O17] In `tests/test_brief.py`, check that `## Runs` lists every earlier run lowest first, marks a not-completed run, lists an unreadable run as `run NNN · unreadable`, and has no cap with 9 runs, more than the round cap of 4 (C8, C16). An unreadable run gets the `## Findings` line `run NNN · findings unrecorded` [PR-012]; fails first
- [x] T007 [P] [US1] [O5] In `tests/test_brief.py`, check that an earlier run with `findings=None` reads `findings unrecorded` and never `no findings`, and that a run with `RunFindings(())` reads `no findings` (C5) [PR-006]; fails first
- [x] T008 [P] [US1] [O23] In `tests/test_brief.py`, check `Brief.line` for every row of `contracts/review-start-output.md`'s parts table, not only its four examples: one run, a consecutive range, a gap (`runs 001, 003`), a range followed by a gap (`runs 001-002, 004`), `none completed`, `not completed: 002, 004`, an unreadable run, `findings unrecorded`, `findings unrecorded for run 002`, `findings unrecorded for runs 002, 004`, `0 findings` when every run was recorded with none, `1 finding` singular, and dispositions in the order applied, accepted, rejected, unverified, deferred (C22) [PR-006, PR-012]; fails first
- [x] T009 [P] [US1] [O2] In `tests/test_brief.py`, check that two `build_brief` calls on equal inputs give byte-identical `text`, ending in one newline (contract rule 8, SC-001) [PR-004]; fails first
- [x] T010 [US1] [O1] In `tests/test_review.py`, check that a group's first run writes no `brief.md`, `run.json` has no `brief` key, and `Started.brief` is None (C1)
- [x] T011 [US1] [O2] In `tests/test_review.py`, check that run 002 writes `brief.md` and a `brief` field whose `file` is `brief.md`, whose `runs` is `[{"run": 1, "findings": "unrecorded"}]`, and whose `sha256` equals `hashlib.sha256` of the file's bytes read back from disk (C2) [PR-004]; fails first
- [x] T012 [US1] [O3] In `tests/test_review.py`, check that run 002's `commits` equals `commit_range(repo, head, last_reviewed(...)).commits` computed separately in the test, and its `reviewers` equals run 001's for the same config. The check fails first, because the `brief` key the test also requires is missing (C3) [PR-010]; fails first
- [x] T013 [US1] [O4] In `tests/test_review.py`, write a distinct marker string into run 001's `c1.md` and into run 002's `c1.md` after run 002 starts, then start run 003. Check that run 003's brief contains neither marker, and that run 002's brief, written before its reports, is unchanged by them (C4) [PR-005]; fails first
- [x] T014 [US1] [O6] In `tests/test_review.py`, check that run 002's `brief.md` bytes are unchanged after `check` completes the run and after a finding reader starts returning a disposition for run 001, and that run 003's brief carries the disposition (C6, using a stub reader passed to `start`); fails first
- [x] T015 [US1] [O16] In `tests/test_review.py`, check that with run 001's `run.json` unparsable and run 002 readable, `start` writes run 003 and its brief lists run 001 as unreadable (C15); fails first
- [x] T016 [US1] [O24] In `tests/test_review.py`, check that `start` still raises `ReviewError` and writes no run folder and no `brief.md` when the latest run's `run.json` is unparsable, is a JSON list, or has no string `head` (C23) [PR-018]. This guards behavior that holds today, so it passes before the change
- [x] T017 [US1] [O21] In `tests/test_review.py`, make `write_atomic` raise when it's called for `run.json` (monkeypatch). Check that the folder holds only `brief.md`, that `runs_started` doesn't count it, and that the next `start` reuses no number (C20); fails first
- [x] T018 [US1] [O18] In `tests/test_review.py`, start runs 001 and 002, sign off, then start run 003. Check that its brief lists runs 001 and 002 while the header reads round 1 (C17); fails first
- [x] T019 [US1] [O22] In `tests/test_review.py`, check that `check` completing run 002 keeps its `brief` field unchanged (C21); fails first

### Implementation for User Story 1

- [x] T020 [US1] Implement `build_brief(group, branch, earlier, commits, rewritten=frozenset())` in `wfctl/evidence/_brief.py`: the framing, `## Runs`, per-run `## Findings` lines for unrecorded, unreadable, and empty runs, the one-line commit sentence of contract rule 5, and `Brief.line` per R-007. When `branch` is None, the heading reads `# Earlier rounds of <group>` [PR-012]. Verify with T005 to T009
- [x] T021 [US1] In `wfctl/_review.py`, add `findings: FindingReader | None = None` to `start` and `brief: Brief | None = None` to `Started`. Inside `_start_lock`, after the run folder's `mkdir` and only when earlier runs exist, call `earlier_runs`, build the brief, `write_atomic` `brief.md`, then add the `brief` field to the record before `run.json` is written (R-002). Verify with T010 to T019
- [x] T022 [US1] [O1, O7] In `tests/test_review_cli.py`, check that `wfctl review start` prints no `earlier` line on a first run, on an up-to-date group, or on a sign-off-covered group, and prints `earlier: run 001 · none completed · findings unrecorded · brief.md` after the `reports` line on a second run whose first never completed [PR-003, PR-016]; fails first
- [x] T023 [US1] In `wfctl/cli.py`'s `review start` command, print `earlier: {started.brief.line}` after the `reports` line when `started.brief` is set; verify with T022
- [x] T024 [US1] In `docs/reference.md`, extend step 1 of "A run has three steps" by one sentence: a run after the group's first also writes `brief.md`, a history of earlier runs every reviewer reads, and prints an `earlier` line; verify by reading the rendered section
- [x] T025 [US1] Validate User Story 1 with `uv run pytest -q tests/test_brief.py tests/test_review.py tests/test_review_cli.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. This is the merge gate

**Checkpoint**: User Story 1 works on its own, and every finding reads unrecorded.

## Phase 4: User Story 2, the brief carries earlier findings (P2)

**Goal**: once a finding reader exists, the brief lists each finding, its disposition, and the commits that correct it.

**Independent Test**: pass a stub reader for run 001 with one applied and one rejected finding, start run 002 with a commit that corrects one, and read the brief and the line.

**Verification**: `tests/test_brief.py` and `tests/test_review.py` green with stub readers. A real reader waits on #1159 (E1).

### Tests for User Story 2 (fail first)

- [x] T026 [P] [US2] [O10, O19] In `tests/test_brief.py`, check `## This run's commits`: `corrects F-…` for a correcting commit, `no earlier finding` when every earlier run was recorded, `no recorded finding` beside an unrecorded run, and the one fixed line when no run was recorded (C10, C18); fails first
- [x] T027 [P] [US2] [O20] In `tests/test_brief.py`, check that a summary, reason, check, path, id, priority, and issue holding `\n`, `\r`, `\x0b`, `\x0c`, `\x85`, ` `, ` `, a `"`, a `\`, and a `## ` heading each come out on one line, the quoted fields escaped with `\"` and `\\`, and that the brief has no heading the builder didn't write (C19) [PR-013]; fails first
- [x] T028 [P] [US2] [O5, O7] In `tests/test_brief.py`, check that `Brief.line`'s disposition counts equal the dispositions listed under `## Findings` for a mixed recorded and unrecorded set, which is the same string the CLI prints (C7) [PR-003]; fails first
- [x] T029 [US2] [O9] In `tests/test_review.py`, with a stub reader, check `corrected by` for a commit in this run `(in this run)`, an earlier commit still on the branch `(earlier)`, a commit a rebase dropped `(rewritten)`, and a SHA that names no object `(rewritten)`, while the finding stays listed (C9) [PR-008]; fails first
- [x] T030 [US2] [O11] In `tests/test_review.py`, check that a reader that raises for run 001 still starts run 002, and that the brief and line read run 001's findings as unrecorded (C11); fails first
- [x] T031 [US2] [O8] In `tests/test_brief.py`, check that an earlier run with an unavailable reviewer lists only its expected reviewers' ids [PR-008]; fails first

### Implementation for User Story 2

- [x] T032 [US2] In `wfctl/evidence/_brief.py`, add the `## Findings` entries, the commit list of R-005, the disposition counts, and one-line quoting for every field from a finding record (R-008 widened to every field and every line break `str.splitlines` recognizes, with `\` escaped) [PR-013]; verify with T026 to T028 and T031
- [x] T033 [US2] In `wfctl/_review.py`'s `start`, call the reader once per readable earlier run inside `try`/`except Exception`, read as unrecorded on failure, and compute `rewritten` from `is_commit` and `_is_ancestor` against the head (R-006); verify with T029 and T030
- [x] T034 [US2] Validate User Story 2 with `uv run pytest -q tests/test_brief.py tests/test_review.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. This is the merge gate

## Phase 5: User Story 3, reviewers know what the brief is for (P3)

**Goal**: the fan-out skill tells each reviewer to read the brief, how to use it, and to say whether it did.

**Independent Test**: install the skills, start a second run, dispatch one Claude and one Codex reviewer by the skill, and read both reports.

**Verification**: `tests/test_review_fanout_skill.py` and `tests/test_review.py` green, plus the quickstart walkthrough.

- [x] T035 [US3] [O12] In `tests/test_review_fanout_skill.py`, check that Step 2 has a seventh dispatch bullet naming `brief.md`, the three uses of `contracts/dispatch-bullet.md`, and the three values `Brief: read`, `Brief: not read`, and `Brief: none`. Check too that the line goes above the `Reviewed:` and verdict lines, and that every "these six" count in the skill now says seven, the steps for a reviewer on another model included (C12) [PR-002, PR-009, PR-017]. Keep `test_the_skill_launches_one_reviewer_per_id_with_only_the_reports_folder` passing, since it carries FR-016; fails first
- [x] T036 [US3] [O12] In `tests/test_review.py`, check that `judge` counts a report carrying a `Brief: read` line above its verdict, and that a report whose last line is `Brief: read` isn't counted, which is why the bullet places the line above the verdict [PR-002]. Passes before the change, since it pins `judge` as it is
- [x] T037 [US3] Add the bullet to `wfctl/agents/skills/fanning-out-code-review/SKILL.md` Step 2 as one new list item after the existing six, under `writing-style`. #1174's version is already merged into this branch (8e22fffc). Update both counts of the dispatch instructions, "carries these six" in Step 2 and "the six instructions above" in the steps for a reviewer on another model, and extend the number words in `tests/test_review_fanout_skill.py` past seven if that test spells them out [PR-017]. Verify with T035, T036, and `uv run wfctl install-skills --agent claude`
- [x] T038 [US3] [O13] Run the walkthrough in `quickstart.md` on this worktree: install with `wfctl install-skills --agent claude --prune --from /home/pfms/.local/share/wfctl-snapshots/1167-trial`, unless the trial snapshot has since been retired, and then with `uv run wfctl install-skills --agent claude`. Expect `none completed` on step 3's line, since run 001 never gets reports. Record the two reports' `Brief:` lines in `test-plan.md`'s `Implementation`. The walkthrough uses up two code rounds, so run it on a scratch group or say in `Implementation` which rounds it used (C13) [PR-016]
- [x] T039 [US3] Validate User Story 3 with `uv run pytest -q tests/test_review_fanout_skill.py tests/test_review.py` and `uv run wfctl doctor`. This is the merge gate

## Phase 6: Polish

- [ ] T040 Run `uv run wfctl verify` once, the full definition of done; verify its record reads green with `wfctl status`
- [x] T041 Run `uv run wfctl check config` and `uv run wfctl doctor`, and fix any finding they report; verify both exit 0

## Dependencies

- Phase 2 blocks every story. T004 needs T003, and T002 comes before every test that imports `_brief`.
- User Story 1 (T005 to T025) needs Phase 2 only.
- User Story 2 builds on T020 and T021, since its entries extend the same builder and the same `start` call.
- User Story 3 needs User Story 1's brief to exist for T038. T035 to T037 can start once Phase 2 is done.
- T040 and T041 come last.

## Parallel examples

- User Story 1: T005 to T009 touch only `tests/test_brief.py` and can be written together. T010 to T019 share `tests/test_review.py`, so write them in sequence.
- User Story 2: T026 to T028 run in parallel with each other, and T029 to T031 follow.
- User Story 3: T035 and T036 are in different files and run in parallel.

## Implementation strategy

1. MVP: Phases 1 to 3. Every later run gets a brief of run history, with findings unrecorded. That ships User Story 1 whole.
2. Phase 4 adds the findings part behind the reader parameter. The CLI still passes no reader until #1159 agrees the field list (E1), so the findings part is tested with stub readers only.
3. Phase 5 adds the reviewer instruction and the walkthrough, then Phase 6 runs the full checks.
~~~~

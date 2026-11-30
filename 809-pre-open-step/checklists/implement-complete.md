Implementation complete: 2026-11-30

## Tasks at completion

~~~~markdown
# Tasks: Pre-open checks step

**Input**: Design documents from `specs/809-pre-open-step/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/pre-open-cli.md, quickstart.md

**Tests**: Required. `testing-policy` asks for a failing test committed before
the code that makes it pass. Every test task below comes before its
implementation task and must fail first. Tests that assert on output pin
`NO_COLOR`.

**Design records**: listed. `docs/architecture/design/809-check-returns-every-result.md`
(each check is a function returning every problem; `CHECKS` is one
module-level tuple; the guard and the step call the same two record checks).
The level-2 record `docs/architecture/pre-open-is-pipeline-step.md` binds the
step's ownership. No task below reverses either.

**Plan-review MINORs folded in here** (plan.md is left as reviewed):
PR-006 in T030, PR-012 accepted in T014's note, PR-013 in T004, PR-015 in
T013.

**Organization**: One PR. Phases follow the user stories in priority order,
after a foundational phase that the stories share.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an
  incomplete task)
- **[Story]**: US1 - US5 from spec.md

## Path Conventions

Repository root `/Users/andremarin/Development/wfctl/wt/809-pre-open-step`.
Source under `wfctl/`, tests under `tests/`.

---

## Phase 1: Setup

- [X] T001 Create the release note with `uv run towncrier create 809.addition.md --content "…"`, saying in one plain sentence that a new pre-open step after review runs the checks that need the final branch, lists every problem together, and under auto-approve leaves a problem that needs a person for the PR body. File: `changes/809.addition.md`. Verify: `uv run python .github/scripts/check_release_note.py` passes.

---

## Phase 2: Foundational

**Purpose**: the problem type, the pre-open result file, the record checks
returning every problem, and the mode on `Evidence`. Every story builds on
these.

- [X] T002 [P] Write failing tests in `tests/test_pre_open.py`: `Problem` is a NamedTuple with `check`, `kind`, `subject`, `lines`; `write_result` then `load_result` round-trips `{sha, dirty, at, checks, problems}` and `{…, error}`; `load_result` returns None for a missing file, invalid JSON, a non-dict, and a dict missing any of `sha`, `dirty`, `at`, `checks`, `problems`. Verify: `uv run pytest tests/test_pre_open.py -q` fails for the missing module.
- [X] T003 [P] Write failing tests in `tests/test_record_gate.py`: (a) `contradictions()` returns one `fix` Problem per contradicting record, subject the slug, lines the existing block without its leading `✗ `; (b) `unaccepted()` returns one `person` Problem per record with lines `("<slug> (<status>)",)`; (c) a branch with a contradicting record and a proposed record gets one guard refusal holding the contradiction block, then the unaccepted block; (d) two records both contradicting a per-context "no" are both named. Keep every existing assertion at lines 70-113 and 347-352 unchanged, so single-problem text is pinned. Verify: `uv run pytest tests/test_record_gate.py -q` fails on the new tests only.
- [X] T004 Create `wfctl/evidence/_pre_open.py` with `Problem`, `RESULT_NAME = "pre-open.json"`, `write_result(agent_dir, result)` (uses `wfctl.core.write_atomic`, imported inside the function), and `load_result(agent_dir)`. Module-level imports: standard library plus `from wfctl import _record_gate` (PR-013: `_record_gate`'s own top-level imports are standard library, so this adds no cost and no cycle). Do not import `_verify`, `_evidence`, `_review`, `rich`, or `typer` at module level. Add lazy re-exports for `Problem`, `load_result`, `write_result` to `wfctl/evidence/__init__.py` in the existing `TYPE_CHECKING` and lazy-map pattern. Verify: T002 passes; `uv run mypy`.
- [X] T005 Split `wfctl/_record_gate.py`: add `CONTRADICTION = "record-contradiction"` and `UNACCEPTED = "record-unaccepted"`; add `contradictions(session, branch, head, trunk) -> list[Problem]` covering both the branch-wide and the per-context rule, reporting every contradicting record; add `unaccepted(session, branch, head, trunk) -> list[Problem]`; import `Problem` inside each function from `wfctl.evidence`. Rewrite `refusal()` to call both and print each contradiction as `✗ ` plus its first line and its other lines indented two spaces, then the unaccepted problems under the existing header and trailer. Update the module docstring to say the step calls the same two functions. Verify: T003 passes and every existing `tests/test_record_gate.py`, `tests/test_worktree_guard.py`, and `tests/test_guard_entry.py` test passes unchanged.
- [X] T006 Write a failing test in `tests/test_evidence.py` that `_infer_steps(..., auto_approve=True)` hands readers an `Evidence` whose `auto_approve` is True on both the `ev`-given and `ev=None` paths, and that `build_evidence` leaves it False. Verify: fails before T007.
- [X] T007 In `wfctl/_evidence.py`, add `auto_approve: bool = False`, `pre_open: dict | None = None`, and `head_identity: tuple[str, bool] | None = None` to `Evidence`. In `wfctl/_pipeline.py`'s `_infer_steps`, set `ev = replace(ev, auto_approve=auto_approve)` before any reader runs, on both paths. `build_evidence` never reads the mode (research R2). Verify: T006 passes; `uv run pytest tests/test_evidence.py tests/test_pipeline_needs_person.py -q`.

**Checkpoint**: the guard prints every record problem, and the pieces the step
reads exist.

---

## Phase 3: User Story 1 - An unattended run checks the final branch (Priority: P1) 🎯 MVP

**Goal**: after review, `wfctl status` names `/pre-open`; `wfctl pre-open`
runs the checks and records a pre-open result; under auto-approve a person
problem leaves the step done and `check-body` asks for it in the body.

**Independent Test**: spec.md User Story 1's.

**Verification**:

- `uv run pytest tests/test_pre_open.py tests/test_pipeline_commands.py -q`
- Manual: quickstart.md steps 2, 4, 6, and 7.

### Tests for User Story 1

- [x] T008 [P] [US1] Write failing tests in `tests/test_pre_open.py` for `assess(result, sha, dirty, shipped, auto_approve)`: no result → `("in_progress", None, "not run on <sha7>")`; result at HEAD, clean, every shipped name present, no problems → `("done", None, None)`; one person problem with auto-approve on → `("done", None, "1 for the PR body")`; result carrying `error` at HEAD → `("in_progress", "the pre-open checks couldn't finish: <error>", None)`; one fix problem → `("in_progress", None, "1 to fix: <subject>")`. Verify: fails before T011.
- [x] T009 [P] [US1] Update `tests/test_pipeline_commands.py`: append `("pre-open", "/pre-open", True)` to `_EXPECTED_STEPS` (lines 55-65); change the asserts at 2175-2176, 2219, and 2376 so a branch whose review is done reads `pre-open` current; add a test that with review done and no pre-open result, `next_command` is `/pre-open` and `auto` is True; add a test that with review not done the `pre-open` row reads pending (FR-002); add a test that on a branch with a recorded "no spec" answer the `pre-open` row is not skipped (FR-001). Update `tests/test_pipeline_sections.py:420-430` with `"pre-open": "automatic"`, `tests/test_storyctl.py:24-28` with `"pre-open"`, and the stale comment at `tests/test_pipeline_payload_snapshot.py:457`. Verify: they fail before T012.
- [x] T010 [P] [US1] Write failing tests for `wfctl pre-open` in `tests/test_pre_open.py`, in a real git repo whose review is signed off (follow `tests/test_record_gate.py`'s fixtures): a branch touching a proposed record with auto-approve on prints the record under `⚠ needs a person`, the closing line, and `auto-approve is on, so this goes in the PR body`, exits 0, and writes `pre-open.json` with `checks` naming both record checks; a clean branch prints `✓ pre-open: nothing found at <sha7>, recorded` and exits 0; a check raising prints `✗ the pre-open checks couldn't finish: <reason>`, writes a result with `error`, and exits 1. Add check-body tests in `tests/test_pre_open.py`: a body missing the slug gets `pre-open: the body doesn't mention <slug>, which needs a person`; a body naming it gets no pre-open line; no pre-open result gets `pre-open: not run on <sha7> — run \`wfctl pre-open\``; a pre-open result at an older commit gets the `stale — checked at …` form (FR-013). Verify: fails before T013 - T015.

### Implementation for User Story 1

- [x] T011 [US1] Add `assess()` to `wfctl/evidence/_pre_open.py` per data-model.md's state table, returning a plain `(state, reason, display)` tuple and never importing `_evidence`. Export it lazily from `wfctl/evidence/__init__.py`. Verify: T008 passes.
- [x] T012 [US1] Add the reader `pre_open(ev)` to `wfctl/_evidence.py`: `pending` until `review(ev).state == "done"`, otherwise `Assessment(*assess(ev.pre_open, *ev.head_identity, shipped, ev.auto_approve))` with `shipped` the names in `CHECKS`. In `build_evidence`, once review is done, fill `pre_open` from `load_result(agent_dir)` and `head_identity` from `_verify.code_identity(repo_root)`. Add `"pre-open": Step("/pre-open", _AUTOMATIC, _evidence.pre_open)` after `"review"` in `wfctl/_pipeline.py` with a comment saying why it's its own row (`pre-open-is-pipeline-step.md`). In `wfctl/_declared.py:80-86`, exclude `pre-open` from declarable steps the way `review` is, and update `tests/test_declared.py:30,45`. Regenerate `tests/pipeline_payload_snapshot.json` with the generator the snapshot test names. Verify: T009 passes; `uv run pytest tests/test_pipeline_payload_snapshot.py tests/test_declared.py tests/test_evidence.py -q`.
- [x] T013 [US1] Add `CHECKS = ((_record_gate.CONTRADICTION, _record_gate.contradictions), (_record_gate.UNACCEPTED, _record_gate.unaccepted))` at module level and `run_checks(repo_root, branch)` to `wfctl/evidence/_pre_open.py`. `run_checks` builds a session that runs `git -C <root>` with `check=True` and `_review_gate.TIMEOUT`, gets HEAD and dirtiness from `_verify.code_identity`, gets the trunk with `_review.trunk_refs(root, TIMEOUT, branch=branch)[0]` (PR-015), and runs every check. Any exception from the trunk lookup or a check becomes the result's `error`. Export `CHECKS` and `run_checks` lazily. Verify: the T010 command tests that exercise `run_checks` pass.
- [x] T014 [US1] Add `@app.command("pre-open")` to `wfctl/cli.py`, importing from `wfctl.evidence` only. It calls `_resolve_context()`, reads the mode once with `wfctl.evidence.auto_approve(agent_dir)`, runs `run_checks`, writes the result, prints per contracts/pre-open-cli.md, and exits per its table. Note in the docstring that `status` now runs `code_identity` twice once review is done, which is accepted (PR-012). Verify: T010's command tests pass.
- [x] T015 [US1] Add `_pre_open_findings(body)` to `wfctl/cli.py` and include it in `check_body_cmd`'s `found`. It calls `assess()` with the live HEAD, dirtiness, shipped names, and mode, prints `pre-open: <display or reason> — run \`wfctl pre-open\`` for any in-progress state except an attended person problem, and one line per person problem whose subject the body doesn't contain. Return `[]` outside a git repo, as `_verification_finding` does. Verify: T010's check-body tests pass.
- [x] T016 [US1] Create `wfctl/agents/commands/pre-open.md` in the shape of `wfctl/agents/commands/store-specs.md`: frontmatter `description`; User Input; step 1 commit any uncommitted change first, since a dirty tree reads stale; step 2 run `wfctl pre-open`; step 3 fix each `to fix` problem as its lines say, commit, and run it again; step 4 a `needs a person` problem stops an attended run for the user, and under auto-approve is left for the PR body; step 5 when a check couldn't finish, stop and tell the person; step 6 hand back by invoking `speckit-orchestrate`. Verify: `uv run pytest tests/test_pipeline_commands.py -q` (the shipped-command test resolves `/pre-open`).
- [x] T017 [US1] Edit `wfctl/agents/skills/opening-a-change/SKILL.md`: in `## Order` and Step 1, run `/pre-open` after the review panel and before writing the body; in Step 4, copy every problem `wfctl pre-open` lists under `needs a person` into the body by its subject, in the section the template offers for decisions left to the reviewer, or `Additional Context` when it has none; in Step 5, name the new `check-body` pre-open finding and its fix. Load the `writing-style` skill first. Verify: `uv run pytest tests/test_skill_cross_references.py tests/test_skill_commands.py tests/test_panel_stays_out_of_the_body.py -q` and T031's exercise.

**Checkpoint**: User Story 1 works on its own.

---

## Phase 4: User Story 2 - Every problem is listed together (Priority: P1)

**Goal**: one run and one guard refusal name every problem.

**Independent Test**: spec.md User Story 2's.

**Verification**: `uv run pytest tests/test_pre_open.py tests/test_record_gate.py -q`.

- [x] T018 [P] [US2] Write a failing test in `tests/test_pre_open.py`: a branch with a contradicting record and a proposed record gets both from one `wfctl pre-open` run, `✗ to fix` group first with the `rm` line, `⚠ needs a person` second, exit 1, and after running the `rm` and committing, a second run lists only the proposed record. Verify: fails if T014's printing doesn't group by kind.
- [x] T019 [US2] Make T018 pass in `wfctl/cli.py`'s `pre-open` command: print `fix` problems first, each problem's `lines` indented two spaces once, then the `person` group with its closing line and mode line, then `<n> problems at <sha7>, recorded`. Verify: T018 and T003(c) pass.

---

## Phase 5: User Story 3 - An attended run stops for the user (Priority: P2)

**Goal**: with auto-approve off, a person problem blocks the step with a
reason.

**Independent Test**: spec.md User Story 3's.

**Verification**: `uv run pytest tests/test_pre_open.py -q -k attended`.

- [x] T020 [P] [US3] Write failing tests: `assess()` with a person problem and auto-approve off returns `("in_progress", "waiting on you: <subject>", None)`; `wfctl pre-open` in that state exits 1 and ends the group with `ask the user before opening the PR`; with the same pre-open result, `wfctl status --json` shows `pre-open` blocked with a reason when the mode file says off, done when it says on, and blocked again when it says off, with no re-run. Verify: fails before T021.
- [x] T021 [US3] Add the attended person branch to `assess()` and the exit-1 path to the command. Verify: T020 passes.

---

## Phase 6: User Story 4 - A later commit makes the step stale (Priority: P2)

**Goal**: a different HEAD, a dirty tree, or a shipped check the result didn't
run reads stale.

**Independent Test**: spec.md User Story 4's.

**Verification**: `uv run pytest tests/test_pre_open.py -q -k stale`.

- [x] T022 [P] [US4] Write failing tests for `assess()`: sha differs → `stale — checked at <a>, HEAD is <b>`; result dirty or tree dirty → `stale — checked at <a>, tree has uncommitted changes; commit first`; a shipped name missing from `checks` → `stale — <name> didn't run`; an `error` result at an older sha reads stale, not the error. Add one end-to-end test that a commit after `wfctl pre-open` makes `wfctl status` read stale. Verify: fails before T023.
- [x] T023 [US4] Add the staleness branches to `assess()` in data-model.md's order. Verify: T022 passes.

---

## Phase 7: User Story 5 - A later issue adds a check in one place (Priority: P3)

**Goal**: a new check is one function and one tuple entry.

**Independent Test**: spec.md User Story 5's.

**Verification**: `uv run pytest tests/test_pre_open.py -q -k stub`.

- [x] T024 [US5] Write a test that monkeypatches `CHECKS` with an added stub check returning one `fix` problem, and asserts `wfctl pre-open` prints and records it, `assess()` treats an older result without the stub's name as stale, and `_record_gate.refusal()` output is unchanged. Verify: passes with no source change; if it doesn't, fix `run_checks` or `assess()` to read `CHECKS` at call time.

---

## Phase 8: Polish & Cross-Cutting

- [x] T025 [P] Edit `wfctl/agents/skills/speckit-orchestrate/SKILL.md:163`: `pre-open` is now the last step, so `null` comes only once the pre-open step is done. Load `writing-style` first. Verify: re-read the paragraph after the edit.
- [x] T026 [P] Add `pre-open` to the pipeline lists in `README.md:22` and `AGENTS.md:10-11` (`CLAUDE.md` is a symlink to it), and a `pre-open` row after `review` in `docs/reference.md:41-52`. Load `writing-style` first. Verify: `grep -n "review" README.md AGENTS.md docs/reference.md` shows `pre-open` beside each pipeline list.
- [x] T027 [P] Update `AGENTS.md`'s test count line (`uv run pytest -q          # N tests`) to the new count from T029. Verify: matches the T029 output.
- [x] T028 [P] Fix the stale-prone comments named in the survey: `tests/test_evidence.py:4` and `tests/test_pipeline_payload_snapshot.py:457`. Verify: re-read.
- [x] T029 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. All green. Verify: the three exit 0.
- [x] T030 Add a `pre-open` label to `wfctl/_stall.py`'s `find_stall` beside the `review` one, so a stall on `pre-open` names the pre-open result rather than spec, plan, and tasks; include the pre-open result's `sha` and problem subjects in `digest()` when `ev.pre_open` is set (PR-006). Write the failing test first in `tests/test_stall.py`. Verify: `uv run pytest tests/test_stall.py -q`.
- [ ] T031 Run `uv run wfctl install-skills --agent claude`, then exercise per quickstart.md on this branch after a review run, with at least one problem of each kind present. Record what each step printed in the PR's testing section. Verify: every quickstart step printed what the contract says.
- [ ] T032 Run `uv run wfctl doctor` and `uv run wfctl verify`. Verify: both exit 0.

---

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1 has no dependency.
- Phase 2 depends on nothing and blocks every story. T004 before T005 (T005
  imports `Problem`); T006 before T007.
- Phase 3 depends on Phase 2. T011 before T012; T013 before T014; T014 before
  T015, T019, and T021.
- Phases 4 - 7 depend on Phase 3's T011 and T014, and are otherwise
  independent of each other.
- Phase 8 last. T030 can run any time after T012. T029 before T027, T031,
  T032.

### Within Each User Story

The test task first, failing, then the implementation that makes it pass.

### Parallel Opportunities

- T002 and T003 (different test files).
- T008, T009, T010 (different test files, or independent test functions).
- T018, T020, T022 once Phase 3 is done.
- T025, T026, T028.

## Implementation Strategy

MVP is Phases 1 - 3: the step exists, records its result, and the PR body is
checked. Phases 4 - 6 harden the listing, the attended stop, and staleness,
which the spec also requires. Phase 7 is a test only. All of it ships as one
PR, since the step without staleness or the attended stop would ship a step
that reads done on the wrong branch.
~~~~

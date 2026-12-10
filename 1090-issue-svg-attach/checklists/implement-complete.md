Implementation complete: 2026-12-10

## Tasks at completion

~~~~markdown
# Tasks: An issue or PR filed through wfctl can carry a new SVG drawing

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, and `test-plan.md` in this folder; the records `docs/architecture/backend-tracker-attaches-drawings.md` and `docs/architecture/design/1090-attach-after-write.md`.

**Tests**: the testing policy asks for a failing test committed before the code that makes it pass. Each test task below is written and seen failing first. Obligation IDs from `test-plan.md` follow the story label.

**Plan review notes carried here**: PR-025 (export `preflight`), PR-028 (a failed `edit --attach` prints the same `failed` and `retry:` lines as `create`), PR-029 (the `content` shape goes into the `scaffold-tracker` text), PR-030 (a supplemental case for `edit --attach` with a failing `attach`, recorded under `Implementation`), and PR-031 (`issue attach` with no `--body-file` runs `preflight`, then reads `content`, then `check_drawing`, then `attach`).

## Phase 1: Setup

- [x] T001 Add the release note `changes/1090.addition.md` with `uv run towncrier create 1090.addition.md --content "…"`; verify with `uv run wfctl verify --light`

## Phase 2: Foundational

**Purpose**: the config entries and the shared check and preflight every story uses.

- [x] T002 [P] Write failing tests for `validate_config` accepting `attach` in `verbs` and `changes` and `content` in `changes`, and reporting a non-list entry and an unknown placeholder, in tests/test_tracker_attach.py [O8] (C9)
- [x] T003 Add `attach` to `ALLOWED` and `attach` and `content` to `ALLOWED_CHANGES`, and require `{id}`, `{file}`, `{alt}`, `{body_file}` for both `attach` entries in `_REQUIRED`, in wfctl/tracker/_tracker.py; verify with T002
- [x] T004 [P] Write failing tests for `check_drawing`: the C4 invalid set, C5 (empty `.svg`, plain-text `.svg`, `.png` holding SVG text), and the C24 boundaries (10 MB exactly and one byte more, alt text with newline, `]`, or `#`, path with `#`, zero and two references, valid PNG/GIF/JPEG, SVG with a leading comment or `DOCTYPE`, a relative reference against the body file's folder), in tests/test_tracker_attach.py [O4]
- [x] T005 Create wfctl/tracker/_attach.py with `AttachResult`, `check_drawing` (data-model.md Drawing, research R10), and `preflight` resolving `attach` and `content` through `_resolve_read`; verify with T004
- [x] T006 [P] Write failing tests that no tracker, a malformed config, a section with no `attach`, and a section with `attach` but no `content` each stop in `preflight` as `no-tracker`, `bad-config`, or `unsupported`, in tests/test_tracker_attach.py [O11, O23]
- [x] T007 Re-export `attach`, `preflight`, `check_drawing`, and `AttachResult` from wfctl/tracker/__init__.py, importing only `_tracker` and the standard library from `_attach.py`, and add no baseline line, since a new one waits on a person's `wfctl arch approve-imports`; verify with `uv run mypy` and `uv run python .github/scripts/check_imports.py`
- [x] T008 [P] Write a failing test that `github.json` maps `verbs.attach`, `changes.attach`, and `changes.content` as contracts/cli.md shows, in tests/test_github_tracker_scripts.py [O12] (C13)
- [x] T009 Add the three entries to wfctl/tracker/backends/github/github.json; verify with T008 and `uv run wfctl tracker-check github`

**Checkpoint**: the config accepts the verbs, and `check_drawing` and `preflight` run with no backend call.

## Phase 3: User Story 1 - File an issue with a new drawing (Priority: P1)

**Goal**: `wfctl issue create --attach` files the issue and shows the drawing, or reports why not.

**Independent Test**: against a fake backend that records its argv, run `issue create --attach` through each outcome; on GitHub, file one test issue (C1).

**Verification**: tests/test_tracker_attach.py, `uv run pytest -q tests/test_tracker_attach.py`, and C1 on GitHub.

- [x] T010 [P] [US1] Write failing tests for `attach()`: `shown` when the target became a URL and the alt text stayed (C8), `not-shown` for an unchanged body with the target as `./drawing.svg`, `drawing.svg`, or an absolute path and for a dropped alt text (C7), `failed` and `timeout` for the upload and the read-back (C27), and the 0600 temporary file removed after every outcome (C29), in tests/test_tracker_attach.py [O6, O7, O25, O30]
- [x] T011 [US1] Implement `attach()` in wfctl/tracker/_attach.py: the temporary body with the absolute path (research R2, R11), the 120-second upload timeout, the read-back taking the body after the first blank line of `content` (research R8), and `wrote("attach")` only on `shown`; verify with T010
- [x] T012 [P] [US1] Write failing CLI tests for `issue create --attach`: `unsupported` with `create` never run (C2, C25), `invalid` from every attaching command (C4 over the four commands), `--body-file` and the exit 2 usage errors (C26), `--security --attach` refused before any backend call (C29), in tests/test_tracker_attach.py [O2, O4, O23, O24, O30]
- [x] T013 [P] [US1] Write failing CLI tests for `issue create --attach` after the write: the URL line passed as `{id}` (C22), `failed` with the item and a `retry:` line when `attach` exits 1 (C6), when `create` exits 1 after printing a URL (C28), and a quoted alt text that round-trips through `shlex.split` (C23), and every code but `shown` exiting non-zero (C20), in tests/test_tracker_attach.py [O5, O19, O21, O22, O26]
- [x] T014 [P] [US1] Write failing tests that `shown` records `issue-attach`, and a failed attach after `create` records `issue-create` and no attach action (C11), in tests/test_tracker_attach.py [O10]
- [x] T015 [US1] Wire `issue create`: `--body-file`, `--attach`, `--alt`, the usage errors, `check_drawing` and `preflight` before `create`, capturing `create`'s stdout while still printing it, and the `attach:` and `retry:` lines (contracts/cli.md Output, data-model.md Order), in wfctl/cli.py and wfctl/tracker/_tracker.py; verify with T012, T013, T014
- [x] T016 [US1] Run C1: file a test issue on aamarin/wfctl with `uv run wfctl issue create --attach` and a new SVG, after asking the maintainer, then open it and check the rendered `<img>` and alt text [O1]

**Checkpoint**: an issue can be filed with a drawing, and every failure names the issue and the retry.

## Phase 4: User Story 2 - Add a drawing to an existing issue (Priority: P2)

**Goal**: `wfctl issue edit --attach` and `wfctl issue attach` attach to an issue that exists.

**Independent Test**: against the fake backend, check the call order and the outcomes for `edit --attach` and `issue attach`.

**Verification**: tests/test_tracker_attach.py and `uv run pytest -q tests/test_tracker_attach.py`.

- [x] T017 [P] [US2] Write failing tests: `edit --attach` runs `edit` then `attach` with one id and neither when a check fails (C15); `issue attach` runs only `attach` and `content` (C19); with no `--body-file` it sends the body without the title and compares only the body (C21), reports `failed` with "content printed no body" for output with no blank line (C31), and a `retry:` line with absolute paths and `--body-file` only when one was given (C30), in tests/test_tracker_attach.py [O14, O18, O20, O27, O28, O29]
- [x] T018 [US2] Wire `--body-file` on `issue edit` (FR-014), `issue edit --attach`, and the `attach` verb of `wfctl issue` in wfctl/cli.py, with `issue attach` running `preflight`, then `content` when no `--body-file` was given, then `check_drawing`, then `attach` (PR-031), and a failed `edit --attach` printing the same lines as `create` (PR-028); verify with T017

**Checkpoint**: a failed attach can be retried without filing again.

## Phase 5: User Story 3 - Add a drawing to a PR (Priority: P3)

**Goal**: `wfctl change attach` runs the PR section's verbs with the same checks and codes.

**Independent Test**: against the fake backend, run `change attach`; on GitHub, attach a drawing to this branch's PR (C16).

**Verification**: tests/test_tracker_attach.py, and C16 once the PR is open.

- [x] T019 [P] [US3] Write failing tests: `change attach` reports `shown` against `changes.attach`, `unsupported` when only `verbs` maps it (C10), and records `change-attach` on `shown` (C11), in tests/test_tracker_attach.py [O9, O10]
- [x] T020 [US3] Add the `attach` verb to `wfctl change` with a `change-attach` recorder in wfctl/cli.py; verify with T019
- [ ] T021 [US3] Run C16 after the PR opens: `uv run wfctl change attach <pr> drawing.svg --alt "…" --body-file pr-body.md`, then open the PR and check the rendered body [O15]

## Phase 6: Polish & Cross-Cutting

- [x] T022 [P] Change tests/test_skill_cross_references.py::test_the_issue_skill_prefers_svg_and_tracks_the_gap_instead_of_banning_it so it asserts the skill names `--attach`, no longer names #1090 as the gap, and names no table, mermaid, or ASCII fallback for a new SVG; see it fail [O3] (C3)
- [x] T023 Rewrite the drawing rule in wfctl/agents/skills/writing-an-issue/ (SKILL.md and its issue-format reference) to send a new SVG to `wfctl issue create --attach`, and grant the commands in its `allowed-tools`; verify with T022
- [x] T024 [P] Write a failing test that the `scaffold-tracker` verb table lists `attach` for both sections and `content` for PRs, and states `create`'s first-line rule and `content`'s title, blank line, body shape (PR-029), in tests/test_skill_cross_references.py [O13] (C14)
- [x] T025 Update wfctl/agents/skills/scaffold-tracker/ for T024; verify with T024
- [x] T026 Run `uv run wfctl install-skills --agent claude --yes`, then run the attach commands `writing-an-issue` and `scaffold-tracker` name, as an agent would [O17] (C18)
- [x] T027 Run the gap analysis from `implementing-the-plan.md` over the changed lines, add the supplemental case for `edit --attach` with a failing `attach` (PR-030, TR-013), and fill the test plan's `Implementation` section; verify with `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_tracker_attach.py`
- [ ] T028 Name the design comparison for the maintainer in the PR body: shared publication against separate issue and PR code, with the boundary and its reason, and the follow-up issue for the `opening-a-change` line [O16] (C17)
- [ ] T029 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, and `uv run wfctl tracker-check github`

## Dependencies & Execution Order

- Phase 2 blocks every story. T003 needs T002, T005 needs T004, T009 needs T008.
- US1 (Phase 3) is the MVP. US2 and US3 reuse `attach()` from T011 and can start once it passes.
- T016 needs T015 and the maintainer's yes. T021 needs the PR to exist, so it runs after the PR opens.
- Phase 6 can run beside US2 and US3, except T027 and T029, which come last.

## Parallel Examples

- T002, T004, T006, and T008 write tests in separate sections and can be drafted together.
- Within US1, T010, T012, T013, and T014 are independent test tasks.

## Implementation Strategy

1. Phase 2, then US1, and stop to check C1 on GitHub with the maintainer's yes.
2. US2, since it's the retry path US1's failures print.
3. US3 and the skills.
4. The gap analysis and the definition of done.
~~~~

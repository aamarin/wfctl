Implementation complete: 2026-12-08

## Tasks at completion

~~~~markdown
---
description: 'Task list for #266, the built-in GitHub tracker backend'
---

# Tasks: The GitHub tracker backend is built into wfctl

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, and `test-plan.md` in this spec folder
**Prerequisites**: the accepted level-2 record `github-backend-is-built-in`, and the level-3 records `docs/architecture/design/266-backend-dir-placeholder.md` and `docs/architecture/design/266-github-copies-retired.md`

**Tests**: `docs/architecture/testing-policy.md` applies. Every case the test plan marks `Fails before: yes` is committed failing before the code that makes it pass. Each test task names the obligations it carries, such as `[O1, O17]`, and the case it implements, such as C1. O3 is `reused` (`tests/test_tracker.py::test_tracker_check_ok`), so it has no task.

**Existing tests**: research.md §1 "Existing tests" lists every test to withdraw or change. Each one is read before it changes, and it's withdrawn or changed in the commit that removes what it covered, with the reason in the commit body.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel, since it changes a different file and depends on no incomplete task
- **[Story]**: the user story from `spec.md` the task belongs to

---

## Phase 1: Setup

**Purpose**: the release note and the CI history the shipped-versions test needs.

- [X] T001 [P] Create the release note with `uv run towncrier create 266.change.md --content "…"` at `changes/266.change.md`, saying that the GitHub backend now updates with wfctl and that the first install removes the copies under `.agents/trackers/`; verify with `uv run python .github/scripts/check_release_note.py` or the `release-note` entry of `wfctl verify --light`
- [X] T002 [P] Add `fetch-depth: 0` to the checkout step of the `test` job in `.github/workflows/ci.yml`, so C23 can read every committed version of the six files; verify with T027 passing in CI, since it fails on a shallow clone
- [X] T003 Validate setup with `uv run ruff check wfctl/ tests/` and `uv run mypy` — merge gate

---

## Phase 2: Foundational

**Purpose**: the one function every later task reads the backend's folder through, and the test seam that patches it.

**⚠️ CRITICAL**: US1's tests use the fixture, so this phase comes first.

- [X] T004 Add `builtin_backend_dir() -> Path` to `wfctl/tracker/_tracker.py`, returning `Path(str(importlib.resources.files("wfctl.tracker") / "backends" / "github"))` (research.md §1), and add it to the lazy re-exports in `wfctl/tracker/__init__.py` without an eager import; verify with `uv run mypy` and `uv run python .github/scripts/check_imports.py`
- [X] T005 Add the `stub_github_backend(tmp_path, monkeypatch)` fixture to `tests/conftest.py`. It writes a stub `github.json` to a folder under `tmp_path`, patches `wfctl.tracker._tracker.builtin_backend_dir` to return that folder, and sets `wfctl.tracker.builtin_backend_dir` with `raising=False` so the cached re-export can't hide the patch (research.md §6). Its docstring says why both patches exist; verify with T023, which runs the six test files that use it
- [X] T006 Validate the foundation with `uv run mypy` and `uv run pytest -q tests/test_tracker.py` — merge gate

---

## Phase 3: User Story 1, a GitHub backend fix arrives with the upgrade (Priority: P1) 🎯 MVP

**Goal**: wfctl reads the GitHub backend from its own package on every call, verbs name their scripts as `{backend_dir}/<script>`, and install writes nothing under `.agents/trackers/` for GitHub.

**Independent Test**: delete `.agents/trackers/` from a repository whose manifest names `github`, run `uv run wfctl issue start 266`, and check that the argv names the script inside the package.

### Verification

- `uv run pytest -q tests/test_tracker.py tests/test_install_skills.py tests/test_bundle.py tests/test_github_tracker_scripts.py`
- The six files research.md §6 names pass with the `stub_github_backend` fixture, and none calls the real `gh`
- A wheel built as the docstring of `.github/scripts/check_wheel_contents.py` says, with that script green against it
- `uv run wfctl tracker-check github` in a scratch repository with no `.agents/trackers/`

### Tests for User Story 1 (commit failing first)

- [X] T007 [P] [US1] [O1, O17] C1: in `tests/test_tracker.py`, a repository on `github` with no `.agents/trackers/` dispatches `start` through `stub_github_backend` and captures an argv naming the stub folder's `github-board.sh`, and `load_key_pattern` returns the stub's `key_pattern`
- [X] T008 [P] [US1] [O2] C2: in `tests/test_tracker.py`, a repository on `github` that holds a `.agents/trackers/github.json` whose `view` is `["false"]` dispatches `view` and runs the built-in argv
- [X] T009 [P] [US1] [O4] C4: in `tests/test_tracker.py`, a custom backend whose verb is `["bash", "{backend_dir}/x.sh"]` captures `<repo>/.agents/trackers/x.sh` as an absolute path
- [X] T010 [P] [US1] [O5] C5: in `tests/test_tracker.py`, dispatch with `params={"backend_dir": "/tmp/evil"}` still fills the backend's own folder
- [X] T011 [P] [US1] [O6] C6: in `tests/test_tracker.py`, `create` with the title `{backend_dir}` passes the title to the argv unchanged (doesn't fail before; it guards the fill order)
- [X] T012 [P] [US1] [O7] C7: in `tests/test_tracker.py`, `validate_config` reports no error for `{backend_dir}` in a verb whose `ALLOWED` set doesn't name it
- [X] T013 [P] [US1] [O7] C8: in `tests/test_tracker.py`, change `test_shipped_github_config_is_valid_and_its_argv_paths_exist` and `test_every_shipped_tracker_script_is_named_by_a_verb` to read the config from `builtin_backend_dir()` and resolve `{backend_dir}/` tokens against it
- [X] T014 [P] [US1] [O27] C25: in `tests/test_tracker.py`, `wfctl tracker-check github` in a repository with no `.agents/trackers/` exits 0 and names `tracker/backends/github/github.json`
- [X] T015 [US1] [O8, O23] C9: in `tests/test_tracker.py`, change `test_install_tracker_github_copies_config_and_sets_manifest` to assert that `.agents/trackers/` stays absent and the manifest names `github`, and add a test that drives the first-install prompt and asserts `wfctl has a GitHub backend built in` with no `.agents/trackers/github.json` in the output
- [X] T016 [P] [US1] [O15] C27: in `tests/test_bundle.py`, `git ls-files -s wfctl/tracker/backends/github/*.sh` reports mode 100755 for all five scripts
- [X] T017 [P] [US1] [O15] C16: extend `.github/scripts/check_wheel_contents.py` to compare `wfctl/tracker/backends` in the wheel against `git ls-files`, modes included
- [X] T018 [P] [US1] [O16] C17: in `tests/test_bundle.py`, the bundle's `install.content_hash` is unchanged after `tracker/backends/github/github.json` is edited (doesn't fail before; it guards against moving the folder back under `agents/`)

### Implementation for User Story 1

- [X] T019 [US1] Move `wfctl/agents/trackers/` to `wfctl/tracker/backends/github/` with `git mv`, set mode 100755 on `github-change-branch.sh` and `github-issue-parent.sh` with `git update-index --chmod=+x`, and add `graft wfctl/tracker/backends` to `MANIFEST.in` with a comment saying why. The install copy loop still reads the old path, so this move and T024's removal of that loop land in the same commit; verify with T016 and with T017 against a built wheel
- [X] T020 [US1] In `wfctl/tracker/backends/github/github.json`, replace each `.agents/trackers/<script>` token with `{backend_dir}/<script>`; verify with T013
- [X] T021 [US1] In `wfctl/tracker/_tracker.py`, replace `_load_tracker_config` with `_load_backend(repo_root, name) -> tuple[dict, Path] | None`, reading `builtin_backend_dir() / "github.json"` for `github` and `.agents/trackers/<name>.json` otherwise. `_resolve_verb`, `_run_verb`, and `load_key_pattern` call it. `_run_write` and `_run_verb` build `params = {**params, "backend_dir": str(folder)}` after the `{me}` merge, and `validate_config` allows `backend_dir` in every verb, as it does `me` (research.md §3); verify with T007 to T012
- [X] T022 [US1] Make `tracker_check_cmd` in `wfctl/cli.py` read through `_load_backend` instead of building its own path, so it names the package path; verify with T014
- [X] T023 [US1] Switch the `github` stubs in `tests/test_issue_check.py`, `tests/test_change_cli.py`, `tests/test_review_rename.py`, `tests/test_pipeline_payload_snapshot.py`, `tests/test_spec_root.py`, and `tests/test_install_skills.py` to `stub_github_backend`, or to a custom backend name where `github` isn't what the test checks (research.md §6); verify with `uv run pytest -q` on those six files
- [X] T024 [US1] In `wfctl/cli.py`, remove the GitHub copy loop (`for fname in _GITHUB_TRACKER_FILES`), the #260 fill branch, and the GitHub carry-forward from `install-skills`. Change the first-install prompt to `No issue tracker configured. wfctl has a GitHub backend built in (via the \`gh\` CLI).`, drop "and your edits to its config" from the skip message, and make the `--tracker` help say `github` is built in (contracts/cli.md); verify with T015
- [X] T025 [US1] Withdraw the tests research.md §1 lists as withdrawn for the copy loop, the fill branch, and the carry-forward in `tests/test_install_skills.py`, and `test_install_tracker_github_copies_the_script_its_verbs_invoke` in `tests/test_tracker.py`. Change the six tests research.md §1 lists under "Changed to a custom backend name" to use a custom name. Change the "read the package folder" tests in `tests/test_tracker.py`, every test in `tests/test_github_tracker_scripts.py`, and `test_content_hash_covers_every_sourceable_directory` in `tests/test_bundle.py` to read `wfctl/tracker/backends/github/`; verify with `uv run pytest -q tests/test_tracker.py tests/test_install_skills.py tests/test_bundle.py tests/test_github_tracker_scripts.py`
- [X] T026 [US1] Validate User Story 1 with the Verification list above, and `uv run ruff check wfctl/ tests/` and `uv run mypy` — merge gate

**Checkpoint**: a repository on `github` runs every verb from the package, and install no longer copies the backend.

---

## Phase 4: User Story 2, the first install after the upgrade removes the old copies (Priority: P2)

**Goal**: every install, with or without `--prune`, removes the GitHub files the manifest records, backs up an edited one under a `retired` record, and restores an original wfctl overwrote. `uninstall-skills` puts a retired backup back, and `doctor` never reports a GitHub file as drifted or orphaned.

**Independent Test**: install with a manifest recording the six files at an earlier release's bytes, with `github-board.sh` edited, then run a bare install. Check the removal line, the backup line, and the backed-up file.

### Verification

- `uv run pytest -q tests/test_install_skills.py`
- C23 passing locally on a full clone, and failing with a message naming `fetch-depth: 0` on a shallow one

### Tests for User Story 2 (commit failing first)

- [X] T027 [P] [US2] [O25] C23: in `tests/test_install_skills.py`, rebuild each file's set from `git log --format= --raw --no-abbrev -- wfctl/agents/trackers/<f>` only, ignoring the deleting commit's all-zero id, and compare it with the shipped-versions constant. On a shallow clone the test fails, not skips, and names `fetch-depth: 0`
- [X] T028 [P] [US2] [O9, O13] C10: in `tests/test_install_skills.py`, a manifest records the six files, each written with its bytes from an earlier commit (`git show <first commit>:wfctl/agents/trackers/<f>`). A bare install without `--prune` deletes them, drops the items, writes no backup, and prints `Removed 6 github tracker files`
- [X] T029 [P] [US2] [O10] C11: in `tests/test_install_skills.py`, the recorded `github-board.sh` is edited. Install moves it under `.wf-skills-backup/`, records `{"path", "backup", "retired": true}`, and prints the backup line
- [X] T030 [P] [US2] [O26] C24: in `tests/test_install_skills.py`, C11's setup run with `install-skills --prune --yes` backs up and records the edited copy exactly as without `--prune`
- [X] T031 [P] [US2] [O11] C12: in `tests/test_install_skills.py`, the recorded `github.json` item carries a `backup`, and install restores the original to `.agents/trackers/github.json`
- [X] T032 [P] [US2] [O13, O19] C14: in `tests/test_install_skills.py`, after C10's install a second install prints neither line, and `doctor` lists no `.agents/trackers/` path
- [X] T033 [P] [US2] [O21] C20: in `tests/test_install_skills.py`, one recorded path is a symlink to a file outside `.agents/`, one sits below a symlinked directory, and one is missing. Install removes the first link and keeps its target, warns about the second and keeps its item in `items` with no `orphaned` key, drops the third's item, and counts only the first. `doctor` then reports nothing for the kept item
- [X] T034 [P] [US2] [O22, O24] C21: in `tests/test_install_skills.py`, after C11's install, a second install and `doctor` leave the `retired` record alone and print nothing about it, `.gitignore` gains no entry for its path, and `uninstall-skills` restores the edited `github-board.sh` to `.agents/trackers/`

### Implementation for User Story 2

- [X] T035 [US2] Add the shipped-versions constant to `wfctl/cli.py` beside `_GITHUB_TRACKER_FILES`, mapping each of the six file names to the frozenset of blob ids `git log --format= --raw --no-abbrev -- wfctl/agents/trackers/<f>` reports, with a comment saying why it's frozen (data-model.md, Shipped versions); verify with T027
- [X] T036 [US2] Add the retirement step to `wfctl/cli.py`, following research.md §4 steps 1 to 6: below a symlink, warn and carry the item forward; a symlink, unlink it; missing, drop the item; a shipped blob id, delete; otherwise move it to `_free_backup_path(...)`; restore an item's `backup`; keep a `retired` item only when step 4 backed up. It removes the handled paths from `prior_layer_items` and returns the count and the backups for the two ℹ lines; verify with T028 to T031 and T033
- [X] T037 [US2] Call the retirement step from `install-skills` after the plan is copied and before the orphan diff, carry `retired` items forward unchanged, make the orphan diff and the gitignore pass skip them, and print `ℹ Removed <n> github tracker files wfctl installed — it now uses the copy built into wfctl`, with `file` when the count is 1, and the backup count added to the run's backup line (contracts/cli.md); verify with T028, T032, and T034
- [X] T038 [US2] In `uninstall_skills_cmd` in `wfctl/cli.py`, when a `retired` item's path exists (`os.path.lexists`), skip `_remove_recorded`, leave the backup, and print `⚠ <path> exists, so its backup <backup> was left in place`; otherwise move the backup back as for any item; verify with T034
- [X] T039 [US2] In `doctor` in `wfctl/cli.py`, remove the GitHub half of the dropped-tracker scan and skip `retired` items in every scan; withdraw `test_doctor_is_silent_when_the_bundle_loses_a_tracker_file_the_constant_names` and `test_doctor_reports_a_tracker_file_the_backend_no_longer_ships` from `tests/test_install_skills.py`; verify with T032 and T033
- [X] T040 [US2] Validate User Story 2 with the Verification list above, and `uv run ruff check wfctl/ tests/` and `uv run mypy` — merge gate

**Checkpoint**: one install after the upgrade leaves no recorded GitHub file, loses no edit, and a second install changes nothing.

---

## Phase 5: User Story 3, a copy wfctl didn't write is reported, not deleted (Priority: P3)

**Goal**: `doctor` tells the user an unrecorded `.agents/trackers/github.json` isn't used, without changing its exit code, and install leaves the file alone.

**Independent Test**: commit a `.agents/trackers/github.json`, run install, then `doctor`.

**Depends on**: US2, since C19 runs the retirement step.

### Verification

- `uv run pytest -q tests/test_install_skills.py -k "unused or retired"`
- `quickstart.md` step 3 by hand

### Tests for User Story 3 (commit failing first)

- [X] T041 [P] [US3] [O12, O28] C13: in `tests/test_install_skills.py`, install keeps an unrecorded `.agents/trackers/github.json`, and `doctor` prints `isn't used` and exits 0. The same file in a repository whose tracker is `jira` gets no notice
- [X] T042 [P] [US3] [O20, O29] C19: in `tests/test_install_skills.py`, the recorded `github.json` is edited and its item carries a `backup`. Install leaves the original at the path and the edited copy beside the earlier backup, `doctor` prints `isn't used`, and `uninstall-skills` leaves both files and prints `exists, so its backup`

### Implementation for User Story 3

- [X] T043 [US3] Add the unused-copy notice to `doctor` in `wfctl/cli.py`: when the manifest's tracker is `github` and `.agents/trackers/github.json` exists with no live item recording it, print `ℹ .agents/trackers/github.json isn't used — wfctl's built-in github backend is.` and `Delete it, or rename it to use it as a custom backend.` and leave the exit code alone. A `retired` record doesn't count as recording the path; verify with T041 and T042
- [X] T044 [US3] Validate User Story 3 with the Verification list above — merge gate

---

## Phase 6: User Story 4, a board column mismatch is visible (Priority: P3)

**Goal**: `github-board.sh` warns on stdout when the issue's board has no column with the requested name, and keeps today's lines for an issue on no board and a closed issue.

**Independent Test**: run `github-board.sh` against a stubbed board with no "In Progress" column.

### Verification

- `uv run pytest -q tests/test_github_tracker_scripts.py tests/test_tracker.py`

### Tests for User Story 4 (commit failing first)

- [X] T045 [P] [US4] [O14] C15: in `tests/test_github_tracker_scripts.py`, a stubbed `gh` returns a board titled `wfctl` whose `Status` options lack "In Progress", and the script prints `⚠ github board: no column "In Progress" on project 'wfctl'` on stdout and exits 0
- [X] T046 [P] [US4] [O14] C22: in `tests/test_github_tracker_scripts.py`, the same stub with the issue on no board prints the existing ℹ line and no ⚠ (doesn't fail before; it guards today's line)
- [X] T047 [P] [US4] [O14] C28: in `tests/test_github_tracker_scripts.py`, `stop --only-from "In Progress"` on a closed issue whose board lacks the column prints the closed ℹ line and no ⚠
- [X] T048 [P] [US4] [O14] C26: in `tests/test_tracker.py`, `start` dispatched through `stub_github_backend`, whose `github-board.sh` prints the ⚠ line on stdout and exits 0, shows the line in `wfctl issue start` output

### Implementation for User Story 4

- [X] T049 [US4] In `wfctl/tracker/backends/github/github-board.sh`, add `title` to the `project` selection and make the one `--jq` filter emit either today's ids line or `NOCOL<US><project title><US><current column>` with the issue's state. Check the closed issue, then `--only-from`, then print `⚠ github board: no column "<status>" on project '<title>' — <issue> left in <current>.` on stdout and exit 0 (research.md §5). Keep the header's two-call promise; verify with T045 to T048
- [X] T050 [US4] Validate User Story 4 with the Verification list above — merge gate

---

## Phase 7: Polish and cross-cutting text

**Purpose**: every text FR-016 lists describes the built-in backend, and the walkthrough runs end to end.

- [X] T051 [P] Update `wfctl/agents/skills/scaffold-tracker/SKILL.md`, `wfctl/agents/skills/opening-a-change/SKILL.md`, `wfctl/agents/skills/start-session/SKILL.md`, and `wfctl/agents/skills/start-session/references/rationale.md` so the GitHub backend updates with wfctl and `--tracker <name>` stays for a custom backend; verify with T055
- [X] T052 [P] Update the comment at `.workmux.yaml` line 89, the five scripts' headers in `wfctl/tracker/backends/github/`, `docs/reference.md`, and the `AGENTS.md` paragraph "An in-place change to a tracker config travels by `--tracker <name>`"; verify with T055
- [X] T053 Fill the `## Implementation` section of `test-plan.md` in this spec folder with each case's result and the commit that made it pass; verify by reading it against the Cases table
- [X] T054 Run `uv run wfctl install-skills --prune --yes --agent claude` and `uv run wfctl doctor`, both green, and exercise the changed skills as `AGENTS.md` asks for a change under `wfctl/agents/`
- [X] T055 [O18, O1] C18 walkthrough: `grep -rn -e "trackers/github" -e "--tracker"` over every text FR-016 lists and `uv run wfctl install-skills --help`, reading each hit, then `uv run wfctl issue start 266` in a worktree with `.agents/trackers/` deleted, then the `quickstart.md` steps
- [X] T056 Validate the whole change with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl check config` — merge gate

---

## Dependencies and execution order

- Phase 1 has no dependencies. Phase 2 depends on nothing in Phase 1 and blocks every story.
- US1 (Phase 3) comes first, since the move, the loader, and the removed copy loop are what the other stories build on.
- US2 depends on US1, since the retirement step replaces the carry-forward US1 removes.
- US3 depends on US2 for C19, which runs the retirement step. Its notice (T043) could land after US1 alone.
- US4 depends only on T019, which moves `github-board.sh`, so it can run beside US2 and US3.
- Polish runs last.

Within each story, the tests are written and committed failing, then the implementation tasks run in order, then the merge gate.

## Parallel opportunities

- T001 and T002.
- In US1, the test tasks T007 to T014 and T016 to T018 touch different tests and can be drafted together, although T007 to T014 share `tests/test_tracker.py` and are committed as one change.
- In US2, the test tasks T027 to T034.
- US4 (T045 to T050) beside US2 once T019 lands.
- T051 and T052.

## Implementation strategy

The design ships everything in one PR (design.md, MVP Scope), since the move without the retirement step leaves stale copies, and the retirement step without the move removes files the backend still needs. US1 is the smallest slice that fixes #266's defect, so it goes first, and each later story's merge gate keeps the branch green between them.
~~~~

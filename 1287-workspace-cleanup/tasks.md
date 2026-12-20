# Tasks: Workspace cleanup

**Input**: Design documents from the spec folder `1287-workspace-cleanup/`
**Prerequisites**: plan.md (read its "Revisions after plan review round 1" section first), spec.md, research.md, data-model.md, contracts/, test-plan.md

**Tests**: The testing policy asks for each failing test to be committed before the code that makes it pass. Every test task names the obligations it carries, such as `[O1, O4]`.

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup

**Purpose**: Check the one assumption that would send the design back before writing code.

- [x] T001 Walkthrough W0 (C25): in a throwaway repository with real workmux, run `workmux remove <handle> < /dev/null` on a merged worktree whose local `main` is behind `origin/main`, and record in test-plan.md `Implementation` whether it prompts. If it prompts, stop and put it to the maintainer, since `--force` is ruled out. Done 2026-12-18: the plain form prompts and aborts with exit 0, and `-k` removes with no prompt. The maintainer chose `-k` plus the cleanup's own branch deletion.

---

## Phase 2: Foundational

**Purpose**: The test fixture every story's tests share.

- [x] T002 Add a fixture in tests/test_cleanup.py that builds a throwaway repository with a bare `origin`, a spec store with its own bare remote, a state repository with its own bare remote, and a fake `workmux` script on `PATH` that serves `list --json` from a fixture and logs every argv. Verify: `uv run pytest -q tests/test_cleanup.py` collects it.

**Checkpoint**: Fixture ready.

---

## Phase 3: User Story 1 - See which worktrees can go (Priority: P1)

**Goal**: `wfctl cleanup` lists every worktree as "remove" or "keep" with one reason, and changes nothing.

**Independent Test**: One merged and one unmerged worktree; the list marks only the merged one, and the fake workmux logged only `list`.

### Tests for User Story 1 (commit failing first)

- [x] T003 [P] [US1] [O1, O11, O14, O28] Test C1 in tests/test_cleanup.py: dry run over one merged and one unmerged worktree prints one "remove" and one "keep: not merged into main", the summary counts match, and the fake logged only `list`
- [x] T004 [P] [US1] [O2, O15] Test C2: a branch with no commits, the main checkout, the worktree the command runs from, and an orphan `specs-trunk`-style worktree are never "remove"
- [x] T005 [P] [US1] [O3] Test C3: a merged branch with 2 later commits reads "2 commits after the merge", using the merge-base rule in plan.md PR-001
- [x] T006 [P] [US1] [O4, O28] Test C4: fake workmux reports uncommitted changes for one merged worktree and an agent `working` for another; both kept with their reasons
- [x] T007 [P] [US1] [O10] Test C10: unreachable `origin` exits 1 with the fetch line and the fake logged nothing
- [x] T008 [P] [US1] [O17] Test C17: no `workmux` on `PATH`, then malformed JSON; both exit non-zero with a message and remove nothing

### Implementation for User Story 1

- [x] T009 [US1] Create wfctl/session/_cleanup.py with `WorktreeVerdict` and `classify(repo_root, trunk, listing)`: the remove rule from `merged-worktree-read-from-git.md` and the keep reasons in data-model.md order, using plan.md PR-001's merge-base rule. Re-export through wfctl/session/__init__.py's `_LAZY`. Verify: T003 - T006 pass.
- [x] T010 [US1] Add `wfctl cleanup` to wfctl/cli.py: fetch `origin/<trunk>`, read `workmux list --json` with a timeout, print the lines and summary from contracts/cleanup-cli.md. Verify: T003 - T008 pass, and `uv run python .github/scripts/check_imports.py` reports no new import.

**Checkpoint**: US1 works alone.

---

## Phase 4: User Story 2 - Remove the merged worktrees after saving them (Priority: P1)

**Goal**: `wfctl cleanup --remove <handle>...` rechecks, measures, stores, removes, and retries the state push once.

**Independent Test**: A removable worktree's measurement reaches the spec store's remote before the worktree is gone.

### Tests for User Story 2 (commit failing first)

- [x] T011 [P] [US2] [O7, O14] Test C7: two removable handles, the first one's spec store upstream unreachable; the fake logs `remove` for the second only and the report names `wfctl store specs`; a variant fails the measurement and names `wfctl measure`
- [x] T012 [P] [US2] [O8, O26] Test C8: the state store returns busy after the removals and the command prints the not-pushed line once; a variant returns pushed
- [x] T013 [P] [US2] [O9] Test C9 in tests/test_currency.py: every installed-wfctl path from plan.md PR-005 and research.md R5
- [x] T014 [P] [US2] [O18] Test C18: a confirmed handle that gained an uncommitted edit after the listing is kept; a removable worktree not passed in is never removed
- [x] T015 [P] [US2] [O19] Test C19: a spec folder with nowhere to push counts as stored and the fake logs `remove` (superseded 2026-12-20 by the maintainer: it now keeps the worktree, see FR-016)
- [x] T016 [P] [US2] [O22] Test C21: a worktree with an in-tree spec folder is kept with "spec folder is inside the worktree", nothing is measured or stored, and no `remove` is logged
- [x] T017 [P] [US2] [O14] Test C23: with the module's command runner patched, no argv starts with `git worktree remove` and none contains `--force`
- [x] T018 [P] [US2] [O24, O26] Test C26: the fake exits 1 for one handle and sleeps past a shortened timeout for another; both reported not removed naming `workmux remove`, a third is removed, exit 1, and the timed-out process isn't killed
- [x] T019 [P] [US2] [O25, O26, O27] Test C27: only an unknown handle; "no such worktree", no step runs, no state push, exit 1
- [x] T034 [P] [US2] [O30] Test C28: the fake runs `remove -k` and exits 0 but leaves the worktree listed; it's reported not removed and the branch stays. A variant removes it and the branch is deleted. A third moves the branch after the check; the worktree is removed, the branch stays, and the report says why

### Implementation for User Story 2

- [x] T020 [US2] Create wfctl/install/_currency.py with `Currency` and `installed_is_current(repo_root, trunk)` per plan.md PR-005, reading `_provenance.read()`; re-export from wfctl/install/__init__.py. Verify: T013 passes.
- [x] T021 [US2] Add `RemovalOutcome` and `remove(confirmed, *, classify, measure, store_specs, workmux_remove, store_state)` to wfctl/session/_cleanup.py, with each step injected so the module imports no other context. Resolve each worktree's spec folder from that worktree's path, not the main checkout (plan-review PR-025), and keep an in-tree folder (plan.md PR-002). Verify: T011, T012, T014 - T019 and T034 pass.
- [x] T022 [US2] Wire `--remove` in wfctl/cli.py: the currency check first, then `remove` with `evidence.collect`, `_spec_store.store(spec_dir, branch, <worktree path>)`, `workmux remove -k <handle>` with stdin closed and a 600 s timeout that leaves the process running and reports it (plan.md PR-004, plan-review PR-026), a check that the worktree is gone from `git worktree list`, then `git update-ref -d refs/heads/<branch> <checked sha>` so a branch that moved stays, and `session.store_state` once when anything was removed. Verify: T011 - T019 and T034 pass.

**Checkpoint**: US1 and US2 work.

---

## Phase 5: User Story 3 - A plain workmux removal keeps the final measurement (Priority: P2)

**Goal**: The removal hook measures an enrolled branch before its spec push.

**Independent Test**: The hook's spec push carries `measurement.json`.

### Tests for User Story 3 (commit failing first)

- [x] T023 [P] [US3] [O5] Test C5 in tests/test_worktree_remove.py: on a branch whose spec folder is in a spec store with an upstream, the pushed commit holds `measurement.json`, both when the branch's issue has the `measure` label and when it doesn't
- [x] T024 [P] [US3] [O6] Test C6: the measurement raising prints the warning and the hook exits 0
- [x] T025 [P] [US3] [O21] Test C20: an in-tree spec folder whose main checkout copy holds an older `measurement.json`; the hook prints the `ℹ not measured` line, exits 0, and isn't stopped

### Implementation for User Story 3

- [x] T026 [US3] Add `_measure_at_removal` to wfctl/cli.py and call it in `worktree_remove_cmd` right before `_spec_store.store`, on the outside-the-worktree path only, using `evidence.collect` for every branch, as `wfctl measure` does, and turn any exception into the warning (plan.md PR-003, `removal-hook-measures-branch.md`); print the in-tree line from contracts/worktree-remove-hook.md on the other path. Verify: T023 - T025 pass, and the existing tests/test_worktree_remove.py still passes.

**Checkpoint**: US3 works with or without the cleanup.

---

## Phase 6: User Story 4 - The skill and command ship with wfctl (Priority: P2)

**Goal**: `wfctl install-skills` installs `wfctl-workspace-cleanup` for every layer.

**Independent Test**: Both layers hold the skill and the command after an install.

### Tests for User Story 4 (commit failing first)

- [x] T027 [P] [US4] [O12] Test C11 in the existing skill-shipping test: base and `claude` layers hold the skill and command after installing twice
- [x] T028 [P] [US4] [O12, O13] Test C12: every `wfctl` subcommand the skill and command name resolves in the CLI app, and neither file names an agent

### Implementation for User Story 4

- [x] T029 [US4] Write wfctl/agents/skills/wfctl-workspace-cleanup/SKILL.md and wfctl/agents/commands/wfctl-workspace-cleanup.md: run `wfctl cleanup`, show it, report and stop when nothing reads "remove", otherwise ask once, run the printed `wfctl cleanup --remove` line, and report. No rule of its own (FR-012). Load the writing-style skill first. Verify: T027 and T028 pass; `uv run wfctl install-skills --agent claude` installs it.

---

## Phase 7: Polish and walkthroughs

- [x] T030 Release note: `uv run towncrier create 1287.addition.md --content "..."` in changes/. Verify: the release-note check in `wfctl verify` passes.
- [x] T031 Gap analysis: branch coverage over the changed tests against the diff, recorded in test-plan.md `Implementation`.
- [x] T032 [O1, O3, O4, O5, O20, O23, O29] Walkthroughs W1 (C13), W2 (C14), W3 (C15), the nothing-to-remove run (C22), and W4 (C24) from quickstart.md with `uv tool install --force .` from this branch, the setup from test-plan C13, and a timing comparison with `main`'s build; record each in test-plan.md `Implementation`, then reinstall from `main`. Ran in an isolated venv instead of `uv tool install`, so there was nothing to reinstall; see test-plan.md `Isolated walkthroughs`.
- [ ] T033 Full `wfctl verify` and `uv run wfctl doctor`.

---

## Dependencies & Execution Order

- T001 before everything (done: `-k` doesn't prompt).
- T002 before any test.
- US1 (T003 - T010) before US2, since `remove` reuses `classify`.
- US3 (T023 - T026) depends only on T002 and can run beside US1 and US2.
- US4 (T027 - T029) depends on US2's command surface, since the skill names `--remove`.
- T030 - T033 last.

## Parallel Example

The [P] tests inside each story touch the same test file but separate test functions, so they can be written together and committed failing in one commit.

## Implementation Strategy

1. T001, then US1 as the MVP: a safe, read-only list.
2. US2, then US3.
3. US4 and the walkthroughs.

Implementation complete: 2026-12-17

## Tasks at completion

~~~~markdown
# Tasks: Review reports stay local unless the project allows sync

**Input**: `design.md`, `spec.md`, `plan.md`, `data-model.md`, `research.md`, `contracts/cli.md`, and `test-plan.md` in this folder
**Issue**: #1175

Each test task commits its tests while they fail, before the code task that makes them pass. The `[O…]` tags name obligations in `test-plan.md`, and the `C…` numbers name its cases. If `plan.md` § Rules that replace the planning files differs from another planning file, the plan wins, except for the points below.

Story 3 comes before Story 2. Both are P2, and sending reports (Story 2) depends on the check on unpushed commits (Story 3).

These points came up after the last plan review. Points 5 to 7 came from the first review round, and the maintainer approved points 5, 6, 8, and 9 as written here on 2026-12-15. They add to `plan.md`, and where it says something else, they win:

1. The store reads the push addresses once, right before the first push in a step, and then pushes to every recorded address (PR-069).
2. The store moves the tracking branch only if it's under `refs/remotes/` (PR-070).
3. wfctl checks the exact folder a report goes in, with links resolved, before it creates anything (agreed with #1121).
4. The files the store can send and the protected paths are separate lists. Review commit bundles from #1121 are only on the second one. #1121 no longer changes the store, so this branch adds all four shared parts in `plan.md` § Unpushed commits. The first risk in `plan.md`, which says #1121 also edits `_commit` and `_send`, no longer applies.
5. A checkout's ID is the random value followed by the inode number of the shared Git folder, since `cp -r` copies the random value. A move to another disk changes the ID, and the older reports then stay on the machine. `plan.md` says the ID stays the same when the checkout moves, which is true only on one disk. The `.checkouts` list in `plan.md` is now a `.written-by/` folder with one file for each checkout, named by its ID, so nothing inside a file decides what's sent. A checkout with no ID, or reports that were there with no mark, adds a file called `unknown`. wfctl leaves its mark in every folder the path could name as the branch's, and the store sends a file only if each one holds this checkout's mark and no other.
6. The path alone decides whether a file can hold a report, and nothing on disk changes the answer. The rule skips the project and the first part of the branch's name. After that, every file under a `reviews` or `held-findings` folder, in any letter case, is a report unless it's on the short list in `plan.md` § Which files are sensitive. Saved files from a removed worktree follow the same rule, and so does the state of a branch such as `a/reviews/b`. The store keeps them on the machine and lists them. The maintainer accepted that cost on 2026-12-15.
7. With sync on, reports from an unfinished run are counted in an `ℹ` line, and the store exits 0.
8. The store names every file it keeps and why, and prints no step that would release one (FR-023, FR-024). The line in `plan.md` that tells the user to delete a checkout's line from the list is gone.
9. With sync on, files in a folder inside the branch's own reviews stay, and the store exits 0 if this checkout is the only one that wrote to the branch's private folder (FR-015).
10. The maintainer turned report sync off on 2026-12-16, so this is a partial delivery. Spec § Partial delivery wins over every task that sends a report. Points 7 and 9, and the part of point 5 about what the store sends, wait for the follow-up issue.

A case can need a later task in the same phase, such as one whose control sends a report before T036. Each phase's merge gate is where all of its cases have to pass.

## Phase 1: Setup

**Purpose**: Settle the last record, and find out what #1121 has already added.

- [x] T001 Amend `docs/architecture/finding-records-beside-reports.md` so `findings.json` is in the private folder, after agreeing on the wording with #1182. Ask the maintainer to accept it, and start no code before they do. Verify with `wfctl arch check-accept finding-records-beside-reports`
- [x] T002 Merge `main`, and check whether #1121 already added `wfctl/core/_private.py`. If it did, T007 and T008 keep its functions and add only what's missing. Verify with `git log origin/main --oneline -- wfctl/core/_private.py`
- [x] T003 Add a fixture to `tests/conftest.py` that keeps every test out of the real private folder and the real state repository. Verify with `uv run pytest -q tests/test_state_store.py tests/test_review.py`

## Phase 2: Foundational

**Purpose**: One value finds every report, and one function works out the private folder. Every story depends on both.

- [x] T004 [O28] Write C32 in `tests/test_review_folders.py`: no other module builds a path under `reviews/`, or joins a report, `findings.json`, or `brief.md` onto a run's folder. Commit it failing
- [x] T005 Add `ReviewFolders` in `wfctl/evidence/_folders.py` with both folders set to the state dir, and export it from `wfctl/evidence/__init__.py`. Verify with `uv run mypy`, since C32 passes only after T006
- [x] T006 Pass `ReviewFolders` wherever a report is read or written: `wfctl/_review.py` (including `last_run_blocker`), `wfctl/evidence/_findings.py`, `wfctl/evidence/_measure/_sources.py`, `wfctl/evidence/_measure/_collect.py`, and `wfctl/cli.py`. Nothing changes for the user. Verify with C32 and `uv run pytest -q tests/test_review.py tests/test_review_cli.py tests/test_findings.py tests/test_measure_collect.py tests/test_brief.py`
- [x] T007 [O3, O4] Write C3, and C4 and C70 for `review start`, `relay`, and `review findings`, in `tests/test_private_folder.py`. Add a supplemental case for the writer function, in a home repository that tracks the file. The function refuses the folder with a clean environment, with `GIT_INDEX_FILE` set to another clone's index, and with `GIT_DIR` and `GIT_WORK_TREE` both set to another repository. It also refuses if `git check-ignore` runs past its time limit. Commit them failing
- [x] T008 Add `wfctl/core/_private.py` with two functions, and export them from `wfctl/core/__init__.py`. One works out the path and creates nothing. The other is for writers and takes the exact folder a file goes in. It resolves links, refuses a folder inside the state dir or `$XDG_STATE_HOME/wfctl`, writes `wfctl-private/.gitignore`, runs `git check-ignore` without `--no-index` from the nearest existing parent folder, and then creates the folder with mode 0700. `check-ignore` exits 128 both outside a repository and in a broken one, so it looks for `.git` in the parent folders and refuses on any git error if it finds one. It runs `git check-ignore` without the inherited variables that point Git at another repository (using `without_git_location` in `wfctl/core/_paths.py`). The caller sets the time limit, and the function refuses if the limit runs out. Verify with C3 and T007's supplemental case in `tests/test_private_folder.py`
- [x] T009 Validate the phase with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run python .github/scripts/check_imports.py`. C4 and C70 still fail until T012 — merge gate

## Phase 3: User Story 1 - Reports stay on the machine by default (P1)

**Goal**: With no setup, wfctl writes reports to the private folder, and the store leaves them out.

**Independent Test**: Run a review and the store against a throwaway state repository with an upstream. The upstream receives the handoff and no report.

**Verification**:

- Automated: `uv run pytest -q tests/test_private_folder.py tests/test_review_folders.py tests/test_report_sync.py tests/test_config_review_cli.py`
- Evidence: the upstream's files include the handoff and nothing under a run folder except `run.json`

### Tests for User Story 1

- [x] T010 [US1] [O1, O2, O5, O30, O35] Write C1, C2, C5, C6, C34, C43, and C45 in `tests/test_review_folders.py`. Commit them failing, except C34, which passes before the change
- [x] T011 [P] [US1] [O6, O14, O16, O21] Write C7, C8, and C18 in `tests/test_report_sync.py`, and C24 in `tests/test_config_review_cli.py`. Commit them failing, except C18, which passes before the change

### Implementation for User Story 1

- [x] T012 [US1] Point `ReviewFolders` at the private folder in `wfctl/evidence/_folders.py`, and call the writer function from `review start`, `relay`, and `review findings` in `wfctl/_review.py`, `wfctl/evidence/_findings.py`, and `wfctl/cli.py`. Readers check the private folder first and then the state dir, and create nothing. Verify with C2, C4, C5, C6, C34, C45, and C70
- [x] T013 [US1] Make `review start` in `wfctl/_review.py` take the next number after the highest one in either folder, print the `run:` and `reports:` lines from `contracts/cli.md`, and create the run's private folder with a call that fails if it exists. Verify with C1 and C43
- [x] T014 [US1] Give each checkout an ID in `wfctl-checkout-id` in its shared Git folder, and add it with the checkout's path to the branch's `.checkouts` file on each write, in `wfctl/core/_private.py`. Only a command that writes creates either file. Verify with C34, and with C44 in T029
- [x] T015 [US1] Add `sync_security_findings`: the key and its check in `wfctl/core/_private.py`, `trunk_allows` in `wfctl/_review.py` with its four answers (on, off, invalid, unreadable), and the `check config` problem in `wfctl/cli.py`. The existing filing setting uses the same function and keeps its wording. Verify with C24 and `uv run pytest -q tests/test_issue_security.py`
- [x] T016 [US1] Add the rule that says which paths are sensitive in `wfctl/evidence/_folders.py`, as `plan.md` § Which files are sensitive lists them. In `wfctl/session/_state_store.py`, add a separate list of protected paths that includes the sensitive ones, and unstage every protected path that isn't a deletion before the commit. Verify with C7 and C8
- [x] T017 [US1] Validate the story with the commands above, then `uv run pytest -q tests/test_state_store.py tests/test_worktree_remove.py tests/test_worktree_guard.py` — merge gate

## Phase 4: User Story 3 - Reports from before this change (P2)

**Goal**: A push never sends a report that's already in the history, and the rest of the state still syncs when wfctl can establish that no report goes with it.

**Independent Test**: Create a commit that holds a report, as an older wfctl would, and run the store.

**Verification**:

- Automated: `uv run pytest -q tests/test_unpushed_reports.py tests/test_push_addresses.py tests/test_edited_reports.py tests/test_state_store.py`
- Evidence: the upstream is unchanged, the output names the report, and the exit code is 1

### Tests for User Story 3

- [x] T018 [P] [US3] [O13, O14, O19, O24, O26, O29, O31, O32, O40] Write C16, C21, C28, C30, C33, C37, C39, C40, C48, and C61 in `tests/test_unpushed_reports.py`. Commit them failing
- [x] T019 [P] [US3] [O13, O16, O18, O40, O43, O44] Write C56, C57, C62, C63, C67, C68, C69, and C71 in `tests/test_push_addresses.py`. C67 includes the run where the tracking branch is the checked-out branch. C68 and C69 start with a local commit to push. Commit them failing
- [x] T020 [P] [US3] [O33] Write C41, C47, and C51 in `tests/test_edited_reports.py`. Commit them failing

### Implementation for User Story 3

- [x] T021 [US3] Add `_outgoing_files(run, upstream, commit)` in `wfctl/session/_state_store.py` with the command in `plan.md` § Unpushed commits. It returns each path with the commit that changed it, leaves out deletions, reads a file name that isn't UTF-8, and reports failure on a failed command or an unknown status. Verify with C37, C48, and C61
- [x] T022 [US3] Add one function in `wfctl/session/_state_store.py` that fetches from, pushes to, or reads one recorded address by a random name set through `GIT_CONFIG_COUNT`, and use it for every network call the store makes. Remove usernames and tokens from every address and git reason the store prints. Verify with C57, C62, C67, and C68
- [x] T023 [US3] Read the fetch and push addresses once at the start. In steps 7, 8, and 11, read the list again once, before the first address, and stop if it changed. Then push to each recorded address in turn, try the rest if one fails, and never say nothing was pushed after a push that worked. If an address refuses the push, print today's failure line with that address in it, cleaned of any username or token. Verify with C68 and C71
- [x] T024 [US3] Move the tracking branch with `git update-ref` only if it's under `refs/remotes/`, after a fetch and after a push. If it isn't, leave it alone, stop, and exit 1 as today's store does. Verify with C67
- [x] T025 [US3] Add the function that works out what each push address already holds, by the four rules in `plan.md` § Push addresses, and stop with `reports_held` before the rebase and again on the rebased commit. Print its lines from `contracts/cli.md`. Verify with C16, C30, C33, C39, C40, C56, C57, C63, and C69
- [x] T026 [US3] Save each edited tracked report under `wfctl-private/.edits/` around a rebase, restore it once no rebase is in progress, and print the path of a copy left in place. Verify with C41, C47, and C51
- [x] T027 [US3] Print the line with the count of old reports while sync is off, and commit a deleted report. Verify with C21 and C28
- [x] T028 [US3] Validate the story with the command above — merge gate

## Phase 5: User Story 2 - A project allows sync to a private remote (P2)

**Goal**: With sync on, one push address, and GitHub's confirmation that it's private, this project's reports reach that address. In every other case, they stay local and wfctl says why.

**Independent Test**: Turn the setting on in a throwaway project, and run the store once for each answer GitHub can give.

**Verification**:

- Automated: `uv run pytest -q tests/test_release.py tests/test_report_sync.py tests/test_report_commit.py`
- Manual: one live GitHub lookup on a private repository and one on a public one (T044)
- Evidence: the upstream holds the report only in the allowed case

### Tests for User Story 2

- [x] T029 [P] [US2] [O7, O8, O11, O12, O16, O20, O25, O27, O34, O36, O42] Write C9, C10, C14, C15, C22, C29, C31, C42, C44, C52, and C59 in `tests/test_report_sync.py`. C14 includes a `kept-review-heads/heads.bundle` that is never sent. Commit them failing
- [x] T030 [P] [US2] [O9, O14, O15, O17, O18] Write C11, C12, C19, C20, C35, C38, and C64 in `tests/test_release.py`. Commit them failing
- [x] T031 [P] [US2] [O9, O10, O15, O16, O26, O37, O39, O40, O41, O43] Write C13, C17, C49, C50, C53, C55, C58, C60, C65, and C66 in `tests/test_report_commit.py`. Commit them failing

### Implementation for User Story 2

- [x] T032 [US2] Add the GitHub lookup in `wfctl/session/_release.py`: it parses one push address, runs `gh` with `--hostname github.com` and the store's timeout, and allows only `private`. `store_state` takes it as a parameter. Verify with C12, C20, and C35
- [x] T033 [US2] Add the release check in `wfctl/session/_release.py`, which reads the setting, then the number of push addresses, and then asks GitHub, and returns the answer and the reason. Verify with C9, C10, C11, C38, and C64
- [x] T034 [US2] List the reports the store can send, by the five rules in `plan.md` § Which reports the store sends and the `.checkouts` rule, and count the ones that differ from the state repository's versions. Verify with C14, C15, C31, C42, C44, C52, and C59
- [x] T035 [US2] Build the report commit beside the branch with a temporary index in `wfctl/session/_state_store.py`, signed if `commit.gpgSign` is on. Verify with C17 and C58
- [x] T036 [US2] Run the release check again, push the report commit by its ID to the one confirmed address, handle each way the push can fail (step 11 of `plan.md` § One store run), and move the branch only after the push works. Verify with C13, C50, C53, C55, C60, C65, and C66
- [x] T037 [US2] Print the store's lines and exit codes from `contracts/cli.md`, and print the same lines from the removal hook while the removal goes ahead. Verify with C19, C22, C29, and C49
- [x] T038 [US2] Validate the story with the command above, and run Story 3's tests again — merge gate

## Phase 6: User Story 4 - A held finding has a safe place (P3)

**Goal**: `wfctl review hold` saves a refused security finding in the private folder.

**Independent Test**: Save a held finding, then check where it is and who can read it.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_hold.py`
- Evidence: the file has mode 0600, and the command prints its path

- [x] T039 [US4] [O4, O22, O38] Write C25, C36, C54, and the `review hold` runs of C4 and C70 in `tests/test_review_hold.py`. C70's tracked-file run has to fix the random part of the file name first. Commit them failing
- [x] T040 [US4] Add `wfctl review hold --title <title>` in `wfctl/cli.py` and `wfctl/_review.py`. It reads the details from standard input and names the file with the next number and 6 random hex digits. Verify with `tests/test_review_hold.py`
- [x] T041 [US4] Validate the story with the command above — merge gate

## Phase 7: Polish and cross-cutting work

- [x] T042 [O23] Write C26 in `tests/test_resolving_findings_skill.py` and `tests/test_review_fanout_skill.py`. Commit it failing. Then update the five skills in `plan.md` § Skill changes under `wfctl/agents/skills/`, and verify with C26
- [x] T043 [P] Document the setting, the private folder, `wfctl review hold`, and the new store lines in `docs/reference.md`, and add `changes/1175.change.md`, which tells users how to keep syncing reports. Verify with `uv run python .github/scripts/check_release_note.py`
- [ ] T044 [O1, O23] Run `uv run wfctl install-skills` and C27: one review run with a Claude reviewer and a Codex reviewer, then the finding skill with a refused finding. The real GitHub lookup is gone from this change. Put the result in the PR body, and never run the store against the real state repository. Exception: the maintainer accepted on 2026-12-16 that the run with a Codex reviewer isn't done for this delivery, since Codex had no credits. The `wfctl review hold` half of C27 ran
- [x] T045 Add a supplemental case that repeats C14's bundle check through the worktree removal hook: with sync on and a private answer, the report reaches the upstream and the bundle doesn't. If #1121 merged first, add `kept-review-heads/heads.bundle*` to the protected paths in `wfctl/session/_state_store.py`, with a supplemental case in `tests/test_unpushed_reports.py`: a staged bundle stays out of the commit, and one in an unpushed commit stops the push. If it hasn't merged, tell #1121 that the line is theirs to add
- [x] T046 Validate the change with `uv run wfctl verify`, `uv run wfctl check config`, and `uv run wfctl doctor` — merge gate

## Phase 8: One rule for what stays (added 2026-12-15)

**Goal**: The store sends a file only when its path, or a mark wfctl wrote, shows that it can. Everything else stays, and the store says what stayed and why.

wfctl had nothing unreviewed to sign off on at c2294763, so on 2026-12-15 the maintainer agreed to commit the tests and the fix first. They sign off at the fix's commit, before the security round. If a review finds another leak with the same cause, stop, make no further fix, and take the design back to the maintainer.

- [x] T047 [O45, O46, O47, O48, O49] Write C76 to C86. Put C76 in `tests/test_review_folders.py`, C77, C82, and C85 in `tests/test_unpushed_reports.py`, C78, C79, C80, C81, C83, and C84 in `tests/test_report_sync.py`, and C86 in `tests/test_state_store.py`. Update the older tests that expect the previous rules, as `test-plan.md` § Tests that change lists them. Commit them failing, before any code
- [x] T048 [O45] Make `is_sensitive` in `wfctl/evidence/_folders.py` read only the path, in any letter case. Delete `_branch_end`, `_holds_saved_work`, `_review_folder_at`, `_is_finding_by_shape`, and `_IN_SAVED_WORK`. Verify with C76 and C77
- [x] T049 [O46] Replace the `.checkouts` file with the `.written-by/` folder in `wfctl/core/_private.py`. Leave a mark in every folder the path could name, in `wfctl/evidence/_folders.py`, and check every one of them in `_own` in `wfctl/session/_reports.py`. Verify with C78 to C82
- [x] T050 [O47, O48, O49] Print what stayed and why, and remove the step that told the user to edit the list, in `wfctl/session/_reports.py` and `wfctl/session/_state_store.py`. Clean the upstream's name as well as the address. Verify with C83 to C86
- [x] T051 Update `docs/reference.md`, `AGENTS.md`, `docs/architecture/views/current-state.md`, and `changes/1175.change.md`: which files stay, the two exit 0 cases, the group names `reviews` and `held-findings`, and that a trunk with a group of either name has to rename it before upgrading. Verify with `uv run python .github/scripts/check_release_note.py`
- [x] T052 Run `uv run wfctl verify --light`, then one security round and one code round. Record every finding with `wfctl review findings` — merge gate. Done by security runs 005 to 009 and code run 004

### One rule at any depth (added 2026-12-16)

Security run 005 found a report the rule missed. The maintainer approved removing the exception for the first two folders and fixing how passwords are printed, then one more security round, the code round, and the full verify. If another variation of the leak is found, stop and reassess how files are classified, and don't add an exception for one path.

- [x] T053 [O45, O47, O18, O49] Write C87 and C88, and update the tests `test-plan.md` § Tests that change lists. Commit them failing, before any code
- [x] T054 [O45, O47] Make `is_sensitive` in `wfctl/evidence/_folders.py` look for a review folder at any depth. Verify with C76, C82, and C87
- [x] T055 [O18, O49] Take each address's username, password, and query out of everything the store prints, in `wfctl/session/_state_store.py`. Verify with C20, C62, C86, and C88
- [x] T056 Amend `docs/architecture/review-report-single-destination.md`, and update `docs/reference.md` and `changes/1175.change.md`. Verify with `wfctl arch check-accept review-report-single-destination`
- [x] T058 [O18, O49] After security run 006, print an address only if wfctl recognizes all of it, and replace git's error for an address with a login, in `wfctl/session/_release.py` and `wfctl/session/_state_store.py`. Verify with C20, C62, C86, and C88
- [x] T059 [O18, O49] After security run 007, replace T055, T058, and the part of T022 and T023 that prints an address: print no address and no text from git, as FR-016 now says, in `wfctl/session/_git_errors.py`, `wfctl/session/_release.py`, and `wfctl/session/_state_store.py`. The maintainer approved this on 2026-12-16. Verify with C20, C62, C86, and C88 to C91
- [x] T060 [O18, O49] After security run 008, catch a carriage return a rewrite rule adds, suggest `git commit` only when the commit failed, and keep git's error out of the trunk check, in `wfctl/session/_state_store.py` and `wfctl/_review.py`. Verify with C90, C92, and C93
- [x] T061 [O18, O49] After the targeted review of 985c917e, reassess every git, ssh, and `gh` call against FR-016. Read the trunk without the network, keep local calls in a partial state repository off the network, give nothing the store starts a terminal, and suggest the command for the call that failed, in `wfctl/_review.py`, `wfctl/_spec_store.py`, `wfctl/session/_state_store.py`, `wfctl/session/_release.py`, and `wfctl/session/_git_errors.py`. Verify with C92 and C94 to C98
- [x] T062 [O18, O49, O50, O51, O52] After the targeted review of a0185d42, narrow FR-016 to what wfctl controls and enforce FR-025 to FR-027 in one place each, in `wfctl/core/_paths.py`, `wfctl/_review.py`, `wfctl/_spec_store.py`, `wfctl/session/_state_store.py`, `wfctl/session/_release.py`, and `wfctl/session/_git_errors.py`. The maintainer approved the design on 2026-12-16. Verify with C94 to C101
- [x] T063 [O53] Write C102 and C103 in `tests/test_report_sync.py`, and commit them failing. Verify that both fail at ee423f11
- [x] T064 [O53] Remove the code that sends reports, and the checks only it used, from `wfctl/session/_reports.py`, `wfctl/session/_state_store.py`, `wfctl/session/_release.py`, `wfctl/session/_git_errors.py`, and `wfctl/evidence/_folders.py`. Keep the checkout marks, with tests of their own in `tests/test_checkout_marks.py`. Verify with C102 to C104 and the state store tests
- [x] T065 Document the limits and both workarounds in `docs/reference.md`, and write `docs/architecture/review-reports-stay-local.md`, which supersedes `review-report-single-destination.md`. Verify with `wfctl arch check-accept review-reports-stay-local`
- [x] T066 Show the maintainer the follow-up issue's scope, and file it only after they approve it
- [x] T057 The maintainer accepts `review-reports-stay-local.md`, which replaces the amended record — merge gate
- [x] T067 [O59] Write C111 in `tests/test_report_sync.py` and commit it failing, then keep the copy of a report from following a link, in `wfctl/evidence/_findings.py`. Verify with C111

## Dependencies

1. Phase 1 comes first. T001 waits for the maintainer.
2. Phase 2 blocks every story.
3. Story 1 comes next, then Story 3, then Story 2. Stories 3 and 2 both edit `wfctl/session/_state_store.py`, so they can't run in parallel.
4. Story 4 needs only Phase 2 and T014, but the store sends held findings by the rules in Story 2, so C54 passes only after T036.
5. Phase 8 comes after the other code, and T044 and T046 come last.

The plan shipped this as one PR so a project could turn sync back on. Since 2026-12-16 the PR ships without that, as the maintainer decided.

## Parallel opportunities

- T010 and T011 write tests in different files.
- T018, T019, and T020 write tests in different files.
- T029, T030, and T031 write tests in different files.
- T043 edits only docs, so it can run beside T042.

## Implementation strategy

Story 1 is the smallest version that stops the exposure. It isn't released alone, since Stories 3 and 2 keep old reports from leaking and let a project turn sync back on.
~~~~

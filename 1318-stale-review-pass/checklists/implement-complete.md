Implementation complete: 2026-12-20

## Tasks at completion

~~~~markdown
# Tasks: A PR merges only on a review judged by `main`'s current rules

**Input**: `spec.md`, `plan.md`, `data-model.md`, `contracts/check-reviews.md`, `quickstart.md`, `design.md`, and `test-plan.md` in this spec folder. `C` numbers are test cases in `test-plan.md`.

**Testing rule**: `docs/architecture/testing-policy.md` applies. Commit each case marked `yes` under `Fails before` as a failing test before the code that makes it pass.

**Order**: User Story 2 comes before User Story 1, both P1, since the sandbox runs for Story 1 need Story 2's code.

## Phase 1: Setup

No setup. The change edits existing files and adds no dependency.

## Phase 2: Foundational

None.

## Phase 3: User Story 2 - A run with obsolete rules fails on its own (P1)

**Goal**: `wfctl check reviews` fails when the rules that judge a PR are older than the `main` commits its head contains.

**Independent Test**: a test repository with a rules commit older than the newest `main` commit in the head, expecting exit 1 naming both commits.

### Verification

`uv run pytest -q tests/test_review_cli.py tests/test_review_workflow.py`

### Tests first

- [X] T001 [US2] [O3, O5, O6] Add failing tests C5, C7, C8, C9, and C21 to tests/test_review_cli.py; verify they fail with `uv run pytest -q tests/test_review_cli.py`, then commit
- [X] T002 [US2] [O4, O15, O16] Add failing tests C6, C20, C22, C23, C24, and C25 to tests/test_review_cli.py, each on a fully reviewed head and asserting the line that names the cause; verify they fail, then commit
- [X] T003 [US2] [O8] Add failing test C11 to tests/test_review_workflow.py; verify it fails with `uv run pytest -q tests/test_review_workflow.py`, then commit

### Implementation

- [X] T004 [US2] Add `newer_than_rules(repo_root, head, rules_commit, default_branch)` to wfctl/_review.py, as `plan.md` §The freshness function describes; verify with the T001 and T002 cases
- [X] T005 [US2] Add `--rules-commit` and `--default-branch` to `check_reviews_cmd` in wfctl/cli.py, with the messages in `contracts/check-reviews.md` (the contract's wording, not design.md's); verify with `uv run pytest -q tests/test_review_cli.py`, including the unchanged `test_check_reviews_*` tests (C10)
- [X] T006 [US2] Add the rules-commit step and pass both values through `env` in .github/workflows/review.yml; verify with `uv run pytest -q tests/test_review_workflow.py`
- [X] T007 [US2] Validate Phase 3 with `uv run pytest -q tests/test_review_cli.py tests/test_review_workflow.py`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` (merge gate)

## Phase 4: User Story 1 - A stale pass can't merge after the rules change (P1)

**Goal**: GitHub refuses to merge a PR whose branch doesn't contain `main`'s newest commit.

**Independent Test**: in the sandbox, a passing PR is refused after another PR changes the rule and merges, and its update runs `review` under the new rule.

### Verification

`uv run pytest -q tests/test_ruleset.py`, then the sandbox runs.

- [X] T008 [US1] [O1, O2] Add C1 (failing) and C2 to tests/test_ruleset.py; verify C1 fails with `uv run pytest -q tests/test_ruleset.py`, then commit
- [X] T009 [US1] Set `strict_required_status_checks_policy` to `true` in .github/rulesets/main.json; verify with `uv run pytest -q tests/test_ruleset.py` (C1 to C4)
- [X] T010 [US1] [O11, O12] Run sandbox cases C15 and C16 in `aamarin/review-check-sandbox` under a ruleset shaped like .github/rulesets/main.json; verify by recording each run URL and result in test-plan.md `## Implementation`
- [X] T011 [US1] [O14, O18] Run sandbox cases C19 and C27 in the same sandbox; verify by recording each run URL and result in test-plan.md `## Implementation`
- [X] T012 [US1] Validate Phase 4 with `uv run pytest -q tests/test_ruleset.py` and the four recorded run URLs (merge gate)

## Phase 5: User Story 3 - Updating a PR keeps its reviews (P2)

**Goal**: a clean merge of `main` costs no review round.

**Independent Test**: sign off on a branch, merge the trunk cleanly, and `check reviews` passes.

### Verification

`uv run pytest -q tests/test_review_cli.py tests/test_review.py`

- [X] T013 [US3] [O9] Add C13 to tests/test_review_cli.py; verify with `uv run pytest -q tests/test_review_cli.py`
- [X] T014 [US3] Validate Phase 5 by running C12, C13, and C14 with `uv run pytest -q tests/test_review_cli.py tests/test_review.py` (merge gate)

## Phase 6: User Story 4 - The maintainer and agents know the workflow (P2)

**Goal**: the docs describe updating a PR by merge in place of closing and reopening it.

**Independent Test**: follow the docs on a worktree whose PR was updated on GitHub.

**Blocked**: these tasks wait for PR #1309 to merge. Then merge `main` into the branch, without a rebase.

### Verification

T018 checks every point of FR-011 and FR-012 and records the evidence. C18 alone isn't enough, since it can pass on docs that weren't updated (#1326).

- [x] T015 [US4] After PR #1309 merges, merge `origin/main` into the branch (no rebase); verify with `uv run pytest -q tests/test_review_cli.py tests/test_review_workflow.py tests/test_ruleset.py`
- [x] T016 [US4] Replace the close-and-reopen procedure in docs/reference.md with the update-by-merge workflow (FR-011); verify with T018
- [x] T017 [US4] Update the ruleset and release sections of AGENTS.md (FR-012); verify with T018
- [x] T018 [US4] [O13, O17] Check FR-011 and FR-012 point by point and record, in test-plan.md `## Implementation`, the file, line, and quoted text that meets each point. In docs/reference.md: (a) no close-and-reopen step is left, (b) the update-by-merge steps, (c) why an open PR isn't rebased, (d) how a conflict resolution is reviewed, (e) how an agent syncs its worktree after a GitHub-side update. In AGENTS.md: (f) the ruleset section names `strict_required_status_checks_policy`, (g) its read-back commands confirm it reads `true`, shown with their output against a repository with the rule on, (h) the release section says to amend the release commit before updating the branch. A point with no evidence leaves this task open, and #1318 isn't complete
- [x] T019 [US4] [O13] Walk through C18 on a worktree whose PR was updated on GitHub; verify each command and name in the new docs exists, and record the result in test-plan.md `## Implementation` (merge gate)

## Phase 7: Polish

- [X] T020 [P] Add changes/1318.change.md with `uv run towncrier create 1318.change.md`; verify with `uv run python .github/scripts/check_release_note.py` (C26)
- [X] T021 [P] Reword AC4 in issue #1318 to allow updating a branch before merging, as `design.md` §MVP Scope item 6 says, and ask the maintainer to confirm it as a change to the agreed scope; verify with `wfctl issue view 1318` and `wfctl scope check`
- [x] T022 The maintainer approves the .github/workflows/review.yml change with `wfctl arch approve-imports` in their own terminal; verify with `uv run python .github/scripts/check_imports.py --approvals`
- [x] T023 Validate the change with one full `uv run wfctl verify` and `uv run wfctl doctor` (merge gate)

## The maintainer's rollout steps (not tasks)

In the order `design.md` §Rollout gives:

1. **Before PR #1309 merges**, apply the up-to-date setting to the live ruleset and read it back. This needs none of this branch's code.
2. #1309 merges, then this branch merges `main` in, passes its reviews, and merges.
3. After that, run C17: confirm a PR behind `main` is refused, and that its update run names the rules commit.

#1318 stays open until the user confirms the live configuration and enforcement.

## Dependencies

1. Phase 3, then Phase 4's sandbox runs (T010, T011). T008 and T009 don't wait.
2. Phase 5 is independent of Phases 4 and 6.
3. Phase 6 waits for PR #1309.
4. Phase 7 comes last, though T020 can be done at any time.

## Parallel work

T001 to T003, T008, and T013 touch three test files and can be written together, apart from the shared tests/test_review_cli.py. T020 and T021 are independent of the code.

## Implementation strategy

Phases 3 to 5 don't depend on #1309, so they go first. The docs, the final verify, and the reviews follow once #1309 merges.
~~~~

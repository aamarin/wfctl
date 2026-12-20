# Feature Specification: A PR merges only on a review judged by `main`'s current rules

**Feature Branch**: `1318-stale-review-pass`
**Created**: 2026-12-19
**Status**: Draft
**Input**: `design.md` in this spec folder, from brainstorm, and issue #1318.

## Clarifications

### Session 2026-12-19

- Q: A head can have more than one merge base with `origin/<default branch>`. Which one must the rules commit contain? → A: All of them. The check lists them with `git merge-base --all` and fails unless each is the rules commit or one of its ancestors.
- Q: A release PR that falls behind `main` has to merge `main` in too. What do the docs say about editing its release text after that? → A: Amend the release commit before updating the branch. After an update, `git commit --amend` would change the merge commit, and the release text is read from the release commit.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A stale pass can't merge after the rules change (Priority: P1)

The maintainer merges a change that tightens how `main` judges reviews, such as
#1309. Every other open PR is now out of date with `main`, and GitHub refuses to
merge any of them until its branch contains `main`'s newest commit. When the
maintainer updates a PR by merging `main` into it, the `review` job runs again
under the new rules. A PR whose old pass the new rules don't accept now fails.

**Why this priority**: It is the issue's goal. Without it, a PR merges on a pass
the current rules refuse.

**Independent Test**: In a sandbox repository with the same ruleset, a PR passes,
a second PR changes the rule and merges, the first PR is refused as out of date,
and its update runs a `review` that fails under the new rule.

**Acceptance Scenarios**:

1. **Given** a PR whose `review` check passed at `main` M1, **When** another PR
   merges and `main` moves to M2, **Then** GitHub refuses to merge the first PR
   until its branch contains M2.
2. **Given** that PR, **When** the maintainer clicks "Update branch", **Then** a
   new `review` run starts on the new head and its log names the rules commit
   that judged it.
3. **Given** the new rules refuse what the old pass accepted, **When** that run
   finishes, **Then** the check fails and lists the commits that still need
   review.
4. **Given** a PR that is out of date, **When** someone re-runs a `review` run from
   before `main` moved, **Then** the PR still can't merge.

---

### User Story 2 - A run with obsolete rules fails on its own (Priority: P1)

The `review` job checks that the rules it runs are at least as new as the newest
`main` commit the PR's head contains. If GitHub ever starts a run with an older
copy of `main`, the run fails and says to update the branch or push, rather than
passing on the old rules.

**Why this priority**: The up-to-date rule relies on GitHub reading `main` after
the event that starts the run, which GitHub doesn't document. This check makes
that assumption unnecessary.

**Independent Test**: Run `wfctl check reviews` in a test repository with a rules
commit that is an ancestor of the head and older than the newest `main` commit in
it, and expect exit 1 naming both commits.

**Acceptance Scenarios**:

1. **Given** a head that contains `main` M2 and a rules commit M1 that is an
   ancestor of M2, **When** the check runs, **Then** it exits 1, names M1 and M2,
   and says a re-run won't help.
2. **Given** a rules commit equal to the newest `main` commit in the head,
   **When** the check runs, **Then** it gives today's verdict and prints the
   rules commit.
3. **Given** a rules commit newer than the head's `main` commit, **When** the
   check runs, **Then** it gives today's verdict and prints the rules commit,
   since GitHub's up-to-date rule blocks the merge.
4. **Given** a rules commit the checkout doesn't have, an empty value, or a value
   that isn't a commit, **When** the check runs, **Then** it exits 1 and gives no
   verdict.
5. **Given** a stacked PR whose base is its parent branch, **When** the check
   runs, **Then** it measures freshness against the default branch it was given,
   not the parent.

---

### User Story 3 - Updating a PR keeps its reviews (Priority: P2)

The maintainer or an agent updates an open PR by merging `main` into its branch.
A clean merge needs no new review round, and every review and sign-off already on
the branch still covers the commits below the merge. A merge that resolves a
conflict is reviewed by every group. The docs say not to rebase an open PR, since
a rebase moves the commits to new ids and every group has to review the whole
branch again.

**Why this priority**: The update is now a step before every merge, so it must
not cost a review round when nothing changed.

**Independent Test**: In a test repository, sign off on a branch, merge the trunk
into it cleanly, and expect `wfctl check reviews` to pass.

**Acceptance Scenarios**:

1. **Given** a reviewed branch, **When** `main` is merged in cleanly, **Then**
   `check reviews` passes with no new review.
2. **Given** a branch with a person's sign-off, **When** `main` is merged in
   cleanly, **Then** `check reviews` passes.
3. **Given** a merge of `main` that resolves a conflict, **When** `check reviews`
   runs, **Then** the merge commit is listed for every group.

---

### User Story 4 - The maintainer and agents know the workflow (Priority: P2)

`docs/reference.md` replaces #1309's close-and-reopen procedure with what happens
now. It explains how to update a PR before merging, why open PRs are updated by
merge and not rebase, how a conflict resolution gets reviewed, and how an agent
syncs its worktree after a GitHub-side update. AGENTS.md's ruleset section names
the up-to-date setting.

**Why this priority**: The update step is new to every PR, and an agent that
force-pushes over a GitHub-side update loses the merge.

**Independent Test**: Follow the docs on a worktree whose PR was updated on
GitHub and check that each command and name they give exists.

**Acceptance Scenarios**:

1. **Given** the updated docs, **When** the maintainer reads "PRs that were
   already open", **Then** it says to update the branch by merge before merging,
   and nothing about closing and reopening.
2. **Given** an agent's worktree whose PR was updated on GitHub, **When** the
   agent follows the docs, **Then** it pulls the update with a merge before its
   next push and never force-pushes.

### Edge Cases

- A PR retargeted from its parent to `main` after the parent merges doesn't
  contain the parent's merge commit, so it's out of date and needs an update.
- Two PRs pass against the same `main`. After one merges, the other is out of
  date and can't merge until it's updated.
- A `review` run that GitHub delays or never starts leaves the required check
  pending, so the PR can't merge.
- A `review` run that is cancelled, such as by a newer run, doesn't count as a
  pass.
- A merge of `main` made locally can't reach `main` except through a PR that
  GitHub merges, since the ruleset refuses direct pushes and force pushes.
- A consumer repository whose CI passes neither new option sees no change.
- A release PR is updated like any other PR, and the maintainer amends its
  release commit before updating it.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The committed `main` ruleset MUST set
  `strict_required_status_checks_policy` to `true`.
- **FR-002**: The committed ruleset MUST keep requiring a PR for every change to
  `main`, merge commits as the only merge method, refusing force pushes, and
  allowing no bypass.
- **FR-003**: `wfctl check reviews` MUST accept the commit whose review rules are
  running and the repository's default branch as two options.
- **FR-004**: Given both options, the check MUST find the default-branch commits
  in the head with `git merge-base --all` against `origin/<default branch>`, and
  MUST exit 1 unless every one of them is the rules commit or one of its
  ancestors. A head usually has one, and can have more when it carries another
  branch that `main` has since merged. The failure names the rules commit and a
  commit it doesn't contain, and says to update the branch or push, since a
  re-run uses the same rules.
- **FR-005**: The check MUST exit 1 when the rules commit is empty, isn't a
  commit, or isn't in the checkout, and when the default branch has no
  `origin/<default branch>` ref, and MUST give no verdict in those cases.
- **FR-006**: When the freshness check passes, every result `check reviews`
  prints MUST include a line naming the rules commit.
- **FR-007**: The freshness check MUST use the default branch it was given, and
  MUST NOT use `--base` or any key in the head's `wfctl.json`.
- **FR-008**: With neither option given, `check reviews` MUST behave as it does
  today. Giving only one of the two MUST exit 1.
- **FR-009**: `review.yml` MUST pass the trusted checkout's `HEAD` and
  `github.event.repository.default_branch` to `check reviews` through `env`.
- **FR-010**: A clean merge of `main` into a branch MUST NOT add a commit to any
  group's review range, and an earlier review or sign-off MUST still cover the
  commits below it. A merge with a conflict resolution MUST stay in every group's
  range. This is today's behavior, and the change keeps it.
- **FR-011**: `docs/reference.md` MUST replace the close-and-reopen procedure with
  the update-by-merge workflow, the reason not to rebase an open PR, how a
  conflict resolution is reviewed, and how an agent syncs its worktree after a
  GitHub-side update.
- **FR-012**: AGENTS.md's ruleset section MUST name the up-to-date setting and
  include it in what the read-back commands confirm. Its release section MUST say
  to amend the release commit before updating the release branch.
- **FR-013**: The branch MUST commit a release note, `changes/1318.change.md`.

### Key Entities

- **Rules commit**: the `main` commit whose wfctl and workflow run the `review`
  job, which is the trusted checkout's `HEAD`.
- **`main` commits in the head**: every merge base of the PR's head and
  `origin/<default branch>`.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: After a rule change merges, 0 open PRs can merge until each one has
  a `review` run under the new rules.
- **SC-002**: A re-run of a `review` run from before the change makes 0 PRs
  mergeable.
- **SC-003**: Updating a PR with a clean merge of `main` costs 0 review rounds.
- **SC-004**: The maintainer runs 0 close-and-reopen steps after a rule change.
- **SC-005**: Every `review` run's output names the rules commit that judged it.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, then
  one full `wfctl verify`.
- New tests in `tests/test_ruleset.py`, `tests/test_review_workflow.py`, and
  `tests/test_review_cli.py` for FR-001 to FR-010, as `test-plan.md` lists.
- A sandbox repository in the maintainer's account, under a ruleset shaped like
  `main.json`, records the runs for User Story 1. It validates the integration
  with documented GitHub behavior, as the user authorized.
- After the rollout, the maintainer reads back the live ruleset and confirms a
  PR behind `main` is refused. #1318 stays open until then.

## Assumptions

- Pre-specify design context loaded from `design.md` in this spec folder.
- The rollout in `design.md` holds: the maintainer applies the up-to-date setting
  before #1309 merges, and this branch merges after #1309.
- The `pr/` checkout in `review.yml` keeps fetching every branch, so
  `origin/<default branch>` is present. FR-005 fails closed otherwise.
- #1250 is out of scope.

# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b46a0ccceb23151aa656bc63ca2d4a870f242afb | technical strategy |
| spec.md | d36d3265191c233dbb1c4f6a3bee7f70e5663c54 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | ab78db1c6fc52079e4e856126b3402a8e79ba5cd | design-record index |
| docs/architecture/design/982-state-store-shares-git-basics.md | b8cf446f2566501442f8565906db5d7d07f4894c | design record |
| docs/architecture/state-commit-needs-own-repo.md | aa49659b8bd5ca1488c9864092a98a4c3bf75c65 | level-2 record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| research.md | 760987eea8612aa44ec1e5afa264d784b86fa242 | planning evidence |
| data-model.md | 7bb82353ceb43a3ca5564863da1cf9bab09d1df4 | planning evidence |
| quickstart.md | 75aa8ec3d2a7a4bd45762b45659504b80c0b14e1 | planning evidence |
| contracts/cli.md | 1c3c97973168c3dd49935414192532c4938f0a35 | planning evidence |
| test-plan.md | 79719aa43316fad625bfe55931e70c7cc2d6df2a | test plan |
| scans/clarify.md | bbf28d3ec16c0a3da185ee766981a70d681716c8 | clarify decisions |
| checklists/requirements.md | a8cbe15a7de5e84948fe6c9052fd1f72ea5cbd81 | requirements checklist |
| tasks.md | fa594101c736a291c3c13c4bc27cc81faa319ef9 | task list, read only to check where cases are placed |
| plan-review.plan.md | 7934613f91577d5ceeec85dd7f034996c4d9f622 | base of this re-review |

## Review scope

- Re-review: the earlier report and the plan copy both exist, and the copy's
  identity matches the earlier report's `plan.md` row.
- Changed since the earlier report:
  1. `plan.md`, in two lines: `§Technical Context` Performance Goals now bounds
     each fetch or push, and `§Project Structure` counts five
     `test_spec_store.py` references. Both were reviewed with the sections
     that point at them, research R2 and R3 and test-plan O22 and C13.
  2. `spec.md`, `research.md`, `data-model.md`, and `test-plan.md` have new
     identities, so each was re-read in full and the whole plan reviewed
     against it.
  3. Every other row matches the earlier report. `tasks.md` is new since then,
     and this review reads it only to see where cases are placed, since the
     cross-artifact check is analyze's job.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, and the test plan read with the
  verification lens against the spec.
- Conditional lenses: security and reliability applied, since the store runs
  `git add -A`, commits, and pushes the user's files to a remote, and the
  ownership check in FR-002 keeps it out of repositories wfctl doesn't own.
- Design records: 1 listed in design.md, and it resolved:
  `docs/architecture/design/982-state-store-shares-git-basics.md`. The level-2
  record and the testing policy were read because design.md and plan.md name
  them.
- No `[NEEDS CLARIFICATION` marker stands in spec.md.
- Existing code inspected: `wfctl/_spec_store.py` (`_quiet_env`,
  `_checkout_top`, `_check_remote`, `_Git`, `_NETWORK_TIMEOUT`, `_remote_url`),
  `wfctl/core/_paths.py` (`resolve_agent_dir`, `project_state_dir`,
  `state_root`), `tests/conftest.py`, `tests/test_spec_store.py`, and
  `pyproject.toml`, to check the rename list in research R2 and whether
  anything the store calls raises `SystemExit`.
- Behavior checked on git in a scratch folder: with a tracked file changed
  after the commit, `git rebase <upstream>` exits 1 with "cannot rebase: You
  have unstaged changes", leaves no `rebase-merge` or `rebase-apply` folder,
  and a following `git rebase --abort` exits 128 with "No rebase in progress?".
- Reviewers: the lenses above, run one after another by one agent.
- The test plan's `## Assessment` section is filled in after this report, so
  test-plan.md's identity changes from the one recorded above.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 6

No BLOCKER findings identified in this review. All thirteen earlier findings
are fixed, including both MAJOR ones: FR-004 now has a line for every outcome
reached with nothing committed, and FR-005 aborts any stopped rebase. The six
new MINOR findings mostly come from the edits themselves, such as a text match
that runs without the C locale and a test case whose abort half can't be
reached. Three of them cite test-plan.md.

## Findings

### PR-001: Outcomes reached with nothing committed this run have no correct line

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-004`: the four lines that start `committed N files` now start
    `N unpushed commits` when the run committed nothing.
  - `spec.md §FR-006` and `research.md §R3` step 8: with nothing committed
    and nothing unpushed, the run prints the nothing-new line with no network
    call.
  - `research.md §R3` step 7: no upstream gives `no_upstream` when anything is
    unpushed.
  - `test-plan.md` O35 - O37 and C34, C36.
- Finding: The earlier plan reached four outcomes with `files` at 0 and no
  correct line. Each now has one, and an offline run with nothing to send no
  longer fetches. One corner is left, where no upstream meets nothing
  unpushed, and PR-014 carries it.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-002: A rebase that stops without a conflict reads as a failed commit and can leave a rebase behind

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-004`: the new "Rebase stopped for another reason" row.
  - `spec.md §FR-005`: any stopped rebase is aborted, and a failed abort
    tells the user to run it.
  - `research.md §R3` step 10 and `data-model.md §Outcome` `rebase_stopped`.
  - `test-plan.md` O36 and C35.
- Finding: A rebase that git refuses after another session changed a file
  now reads as `rebase_stopped` with git's reason, exit 1, and the commit
  kept. The spec names that case on purpose, so the next run commits the
  change and tries again. C35's check of a failed abort can't be reached the
  way it is written, and PR-015 carries that.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation, security and reliability

### PR-003: SC-004 bounds the removal, and the plan bounds each network call

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §SC-004` and `plan.md §Technical Context` Performance Goals:
    both now bound each fetch or push by the 60-second timeout.
  - `test-plan.md` C13: asserts `timeout=NETWORK_TIMEOUT` on the fetch and
    the push.
- Finding: The spec and the plan now make the same promise, and C13
  observes it.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-004: Two reads treat any git failure as an absence

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R3` step 1: only "not a git repository" is `not_repo`, and
    any other failure is `commit_failed`.
  - `research.md §R3` step 7: the upstream comes from `branch.<name>.remote`
    and `branch.<name>.merge`, not from `@{u}`.
  - `test-plan.md` O38, C37, and C38.
- Finding: A repository git won't open no longer reads as no repository, and
  a clone of an empty remote now pushes its first commit. The step 1 match
  runs without the C locale, and PR-016 carries that.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-005: Research and the data model disagree about a lock met by the fetch or the push

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R3`, the failure-reading order: git's lock message is
    `busy` at any step, before the fetch and push rule.
  - `data-model.md §Outcome` `busy`: "a lock met by the fetch or push is
    `busy` too (research R3)".
- Finding: Both documents now give `busy` for a lock met by the fetch or the
  push.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-006: On a detached `HEAD` the commit message names a short sha, not `no branch`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R6`: `<branch>` comes from `git symbolic-ref --short HEAD`
    in the checkout, and `resolve_branch` isn't used.
  - `test-plan.md` C29: runs the command from a checkout on a detached
    `HEAD`.
- Finding: The message no longer depends on `resolve_branch`, so neither
  caller writes the sha.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-007: The removal helper's catch scope is unstated, and the obvious choices each break something

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R5`: the helper catches `Exception`, which leaves out
    `SystemExit`, `KeyboardInterrupt`, and pytest's `Failed`, and it still
    runs when `repo_root` or `branch` is `None`.
  - `wfctl/core/_paths.py` `resolve_agent_dir` and `project_state_dir`:
    neither raises `SystemExit`, so "the store never calls `sys.exit`" holds
    for the helpers R1 names.
- Finding: R5 now names the scope and why, and the test guard's refusal
  still fails the test.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-008: R3 leaves three git details to the implementer

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R3` step 3: `--git-path` runs with `-C <top>` and is joined
    onto `<top>`.
  - `research.md §R3` step 7: the remote and branch come from config, a
    remote of `.` counts as none, and the merge ref prints whole.
  - `research.md §R3`, last paragraph before Rationale: the store makes the
    `git remote get-url` call itself instead of importing `_remote_url`.
- Finding: All three choices are now written down.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-009: The rename list misses references

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R2`: lists the five test references at lines 129, 137, 138,
    147, and 879, the conftest docstring, the `real_remote` marker text, and
    the guard message's `WFCTL_STATE_DIR` hint, and leaves
    `wfctl/evidence/_pre_open.py` alone.
  - `plan.md §Project Structure`: counts five references.
  - Checked by grep: no other module in `wfctl/` or `tests/` names the four
    private names.
- Finding: The list matches the code. test-plan.md C33 still says four
  references, and PR-019 carries that.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-010: C13 can't run as written and covers less than FR-008

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C13: records `subprocess.run` and asserts
    `GIT_TERMINAL_PROMPT=0`, `-o BatchMode=yes`, and the timeout on the fetch
    and push, and uses an unreadable bare repository under `tmp_path`.
  - `test-plan.md §Assumptions`: says why a real credential helper and a real
    ssh prompt aren't exercised.
- Finding: C13 now passes the conftest guard, covers the ssh half of FR-008,
  and checks every call's environment, in the way the spec store's own test
  does.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: verification lens on the test plan

### PR-011: Some outcomes have no case, and three cases have no home

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C20: parametrized over every outcome, the seven exit-1
    ones and `not_repo` included.
  - `test-plan.md` C16: adds a `MERGE_HEAD` row.
  - `test-plan.md §Assumptions` and `tasks.md` T020 - T022, T027 - T035:
    place C30 - C39.
- Finding: Each of the four gaps is closed. `plan.md §Project Structure`
  still lists only C1 - C29, and PR-019 carries that.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: verification lens on the test plan

### PR-012: A stale lock reads as busy forever, the case R4 meant to avoid

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `research.md §R4`: now says wfctl can't tell a busy repository from a
    stale lock.
  - `spec.md §FR-012`: a second line names the lock file and says to delete
    it if no Git process is running.
  - `test-plan.md` O39 and C39.
- Finding: The rationale is corrected, and the user gets git's hint back.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-013: The saved untracked files go to the remote with no size limit

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §Assumptions`, last bullet: names the 100MB limit and the secret
    risk, and says `.gitignore` in the state repository keeps a file out.
- Finding: The risk is now stated in the spec, along with how the user
  limits it. No size check is planned, and the spec says so on purpose.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-014: With no upstream, R3 asks whether anything is unpushed before it says how to count

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R3` step 7: with no upstream, the outcome is `no_upstream`
    "when anything is unpushed, and `up_to_date` otherwise".
  - `research.md §R3` step 8: the count comes later, against
    `refs/remotes/<remote>/<branch>`, which doesn't exist without an
    upstream.
  - `spec.md §FR-004`: the nothing-new line names `<upstream>`, and
    `data-model.md §Store result` makes `upstream` `str | None`.
  - `test-plan.md` C34: the no-upstream row asserts `N unpushed commits`
    with no rule for N.
- Finding: Step 7 needs a count that step 8 only defines for a branch with
  an upstream. One implementer counts every commit on `HEAD`, so a state
  repository with 400 commits prints `⚠ 400 unpushed commits` on every run.
  Another counts `HEAD --not --remotes`, which gives a smaller number, or 0
  when another branch was pushed. When the count is 0, `up_to_date` prints
  the nothing-new line with no upstream to name. On an unborn `HEAD`,
  `git rev-list --count HEAD` fails, which R3 reads as `commit_failed`.
- Why it matters: The two counts print different lines for the same
  repository, and C34 pins whichever one the implementer picks.
- Suggested response: Say in R3 step 7 what N counts with no upstream, and
  what the nothing-new line prints when `upstream` is `None`, or that the
  case can't be reached.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-015: C35's failed-abort check can't be reached through the case it names

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `research.md §R3` step 10: `git rebase --abort` runs only "when
    `rebase-merge` or `rebase-apply` exists".
  - `test-plan.md` C35: the stop comes from "cannot rebase: You have unstaged
    changes", and then "with `git rebase --abort` patched to fail, the line
    says to run it".
  - Checked on git: that refusal leaves neither folder, and `git rebase
    --abort` after it exits 128 with "No rebase in progress?".
  - `spec.md §FR-005`: the abort line replaces "It was undone", which is the
    rebase-stopped line's text. The conflict line reads "The rebase was
    undone".
- Finding: In C35's scenario the store never runs the abort, so patching it
  to fail changes nothing, and the failed-abort text has no case that
  reaches it. FR-005's "in place of" names only the rebase-stopped wording,
  so the conflict line's failed-abort form is left to the implementer. The
  refused rebase also prints "It was undone" for a rebase that never
  started.
- Why it matters: The failed-abort path is the one that leaves a rebase in
  progress, which makes every later run stop at `unfinished` until the user
  runs the abort. Without a case, a wrong line there goes unseen.
- Suggested response: Split C35 so the failed abort follows a rebase that
  stops partway, such as a conflict or an untracked file the upstream also
  adds, and say what the conflict line reads when the abort fails.
- Corroborated by: verification lens on the test plan, adversarial
  implementation

### PR-016: Three text matches run in the user's locale

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R3` step 1: `not_repo` when "git says `not a git
    repository`".
  - `research.md §R4`: `busy` when the output contains `index.lock': File
    exists` or `Another git process seems to be running`.
  - `research.md §R2`: the store runs git through `Git`, whose environment is
    `quiet_env`.
  - `wfctl/_spec_store.py` `_Git` and `_quiet_env`: no `LC_ALL` is set.
  - `wfctl/_spec_store.py` `_checkout_top`: adds `LC_ALL=C` for the same
    `rev-parse` read, "since a translated one would turn every plain folder
    into a failure".
- Finding: Git prints translated messages when it has them for the user's
  locale. The step 1 match then fails, and a state dir that isn't a
  repository reads as `commit_failed`. The busy match fails too, so a held
  lock prints git's raw error as `commit_failed`. The PR-004 fix brought in
  the step 1 match, and research doesn't say which locale git runs in.
- Why it matters: Most users' state dir isn't a repository. For a user with
  a translated git, every `workmux remove` prints "couldn't commit in the
  state dir", and `wfctl store state` exits 1 for a state dir with nothing to
  store. CI runs in English, so no case would catch it.
- Suggested response: Say in R3 that the store's git calls run with
  `LC_ALL=C`, as `_checkout_top` does, and decide whether git's reason in the
  printed lines is then shown in English.
- Corroborated by: adversarial implementation

### PR-017: A failure after the commit prints "couldn't commit"

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md §R3`, the failure-reading order, item 3: "Any other failure
    is `commit_failed`".
  - `research.md §R3` steps 8 - 10: `rev-list`, `git remote get-url`, and
    `git diff` run after step 6 committed.
  - `data-model.md §Outcome`: `commit_failed` writes nothing.
  - `spec.md §FR-004`: `⚠ couldn't commit in the state dir: <git's message>`.
- Finding: When `git remote get-url` fails after the commit, for example
  because `branch.<name>.remote` names a remote that isn't defined, the
  store prints that it couldn't commit while the commit sits in the
  repository. The data model's "no" in the Writes column is wrong for that
  run.
- Why it matters: The line tells the user the commit failed when it
  succeeded. This is the same kind of mislabel PR-002 found for the rebase.
  The causes are rare, so the risk is small.
- Suggested response: Limit `commit_failed` to failures up to step 6, and
  read a later failure as `push_failed` with git's reason, or say in the
  data model that `commit_failed` can follow a commit.
- Corroborated by: requirements and traceability

### PR-018: The CLI contract wasn't updated for the new lines

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md §Output`: "exactly one line", and "The `not_repo`
    outcome adds a second line".
  - `spec.md §FR-012`: `busy` adds a second line naming the lock file.
  - `spec.md §FR-004`: the `N unpushed commits` form; `spec.md §FR-005`: the
    failed-abort text.
  - `contracts/cli.md` placeholder table: no `<lock file>`, no `N unpushed
    commits`, and `N commits` defined as the pushed count only.
- Finding: The contract's identity is unchanged since the earlier review,
  while the spec added a second line for `busy` and two new forms of
  existing lines. The contract still says only `not_repo` prints two lines.
- Why it matters: The contract is where an implementer looks for the output
  shape, and a test written from it would fail the busy line's second line.
- Suggested response: Add the busy line's second line, the unpushed form,
  and the failed-abort text to `contracts/cli.md`, with their placeholders.
- Corroborated by: requirements and traceability

### PR-019: Counts and names left stale by the edits

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Project Structure`: `test_state_store.py` holds "C1 - C18,
    C22 - C23, C26 - C29" and `test_worktree_remove.py` holds "C19, C20".
    test-plan.md places C30 - C39 there too.
  - `test-plan.md` C33: "with its four references renamed", where research
    R2 and the plan count five.
  - `test-plan.md` C12: "prints the couldn't-reach line", which FR-004 no
    longer has. The line is the push-failed one.
- Finding: Three places still describe the earlier version of the plan.
- Why it matters: Each one is small, and tasks.md already places the cases.
  A reader checking the plan against the test plan still meets three
  disagreements.
- Suggested response: Update the two structure comments, C33's count, and
  C12's line name.
- Corroborated by: requirements and traceability, verification lens on the
  test plan

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Project Structure, Implementation notes 3 | covered |
| FR-002 | research.md §R1, §R3 steps 1 - 2 | covered; PR-016 |
| FR-003 | research.md §R3 steps 6 - 11 | covered |
| FR-004 | data-model.md §Outcome, research.md §R3, contracts/cli.md | covered; PR-014, PR-017, PR-018 |
| FR-005 | research.md §R3 step 10 | covered; PR-015 |
| FR-006 | research.md §R3 step 8 | covered |
| FR-007 | research.md §R3, failure-reading order | covered |
| FR-008 | research.md §R2, plan.md §Implementation notes 2 | covered |
| FR-009 | research.md §R5, contracts/cli.md | covered |
| FR-010 | contracts/cli.md, plan.md §Summary | covered |
| FR-011 | research.md §R7, conftest changes | covered |
| FR-012 | research.md §R4 | covered; PR-016, PR-018 |
| FR-013 | research.md §R6 | covered |
| SC-001 | research.md §R5, quickstart.md | covered |
| SC-002 | research.md §R1, §R3 step 2 | covered |
| SC-003 | research.md §R5 | covered |
| SC-004 | plan.md §Technical Context | covered |

## Assumptions challenged

- FR-008 says every git call runs "under the network timeout the spec store
  uses". The spec store applies it to the fetch and the push only, and SC-004
  and C13 now say the same, so the plan reads FR-008 that way. A local call
  such as `git commit` under a hook that hangs has no timeout. The plan
  doesn't say so, and the spec's wording supports either reading.
- C13's unreadable bare repository refuses access only when the suite runs
  as a user other than root. GitHub's runners and the usual dev containers
  run as non-root users. The refusal also happens at the fetch rather than
  the push, which prints the same line.
- A rebase git refuses over a file another session changed reads as
  `rebase_stopped` and exits 1. FR-005 names this case on purpose, and the
  next run commits the change and tries again. On a machine with several
  live sessions this may be the common way a removal's store fails while the
  remote is moving.
- The ownership check, the hook placement, and the import direction hold as
  the earlier review found. None of the edited inputs changes them.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Research R3 now writes down the order in which a failure is read, so a
  lock, a network failure, and anything else each map to one outcome, and
  research and the data model agree.
- FR-006's no-network rule, with research R3 step 8 counting locally, keeps
  an offline removal with nothing to send silent, without a special case.
- Research R2 lists every reference the rename reaches, checked against the
  code, and names the unrelated `_Git` that a repository-wide rename would
  hit.
- The data model's transition diagram now shows every outcome R3 reaches,
  including `rebase_stopped` and the no-network path.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

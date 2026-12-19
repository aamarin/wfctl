# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | e3c26bb9860177558387e38aee8f0ae0adb41cb2 | technical strategy |
| spec.md | 0685d17c4a5acc646f90517d746beeb42e20fa46 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 0bb05d4572a09287f39efac7167a792bad0f8791 | design-record index |
| research.md | 1377a96d11bfcd85b5e7cf8e3b1e11ba16743835 | planning evidence |
| data-model.md | 542f81996448931cea9b81094785a9ae12f626a2 | planning evidence |
| quickstart.md | b8865ace6b60ca836129c149951ff0d31f795217 | planning evidence |
| contracts/cleanup-cli.md | 888669facfe8024f94e9f13a97ed9c50a50963dc | contract |
| contracts/worktree-remove-hook.md | c52c87ce7ee4929be1a8fdbdc41f0133ee295999 | contract |
| docs/architecture/merged-worktree-read-from-git.md | 73464adeeb970129d9ab36d40f852e5355a2fc36 | design record |
| docs/architecture/removal-hook-measures-branch.md | 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a | design record |
| docs/architecture/design/1287-cleanup-saves-before-removal.md | ae624ed7e881cd06328b28ddffd9104bbd835a2e | design record |
| test-plan.md (planned part) | bbac38aca4c19a1008ace42361c5e3367af8cd38 | test plan |
| testing-review.md | 39e83df1ed2fe845bf4010d612aedb98c623c37a | testing review |
| plan-review.plan.md | 2a7843dc80857e65b4443e0645b44f198a2dc6ae | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity, security and reliability
- Conditional lenses: security and reliability applied, since the cleanup removes worktrees and now deletes local branches (destructive operations), pushes to remotes, and runs while other processes hold the state repository
- Changed since the earlier report: the maintainer's 2026-12-18 decision to remove with `workmux remove -k <handle>`, check the worktree is gone, and delete the local branch with a compare-and-delete at the checked commit. `plan.md` changed in `§Summary` and `§Technical Context` Constraints only. `spec.md`, `design.md`, `research.md`, `quickstart.md`, `contracts/cleanup-cli.md`, the design record `1287-cleanup-saves-before-removal.md` and the test plan's planned part (9517800e... to bbac38ac...) changed; each was re-read and the whole of `plan.md` was reviewed against it. `testing-review.md` was rewritten by the testing reviewer, so its changed row is expected. Every other input row matches its file now
- Also read, and not a reviewed input: `tasks.md` (T001 ticked, new T034, T022 naming `git update-ref -d`), `.workmux.yaml` `pre_remove`, and `workmux remove --help` (`-k, --keep-branch  Keep the local branch (only remove worktree and tmux window)`)
- Existing code inspected: none beyond the earlier review's
- Carried from the testing review: open TR-011, TR-012, TR-014 as PR-020, PR-021, PR-023, and the new TR-015 and TR-016 as PR-028 and PR-029, each at the priority it gave
- Reviewers: the five lenses above, run in sequence by one agent
- Not run: the walkthroughs and any code, since this is a review of planning files
- Plan copy: the reviewer's `cp` was refused by the worktree guard, since the feature directory sits in the `wfctl-specs` worktree. The session that invoked the review then ran the same `cp`, and `plan-review.plan.md` now holds e3c26bb9860177558387e38aee8f0ae0adb41cb2, the plan this review read

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 15

No BLOCKER findings identified in this review. Of the 32 findings, 17 are fixed and 15 are open, all MINOR. No earlier finding changed status. Five are new: PR-028 and PR-029 carry TR-015 and TR-016, and PR-030 to PR-032 are this review's own, all about the steps the `-k` decision adds after the removal. PR-007, PR-026 and PR-027 were updated for the new wording. Every artifact that names the removal command now says `-k` except `research.md §R6`'s Decision and `design.md §Level 1` item 2 (PR-007), and every partial outcome the change adds keeps the branch, so none of the new gaps can lose work.

## Findings

### PR-001: The merge rule cannot produce the "N commits after the merge" reading the spec requires

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-002`: "remove" only when the branch tip is reachable from the fetched trunk
  - `spec.md §FR-003` and `§User Story 1` scenario 2: a merged worktree with 2 commits made after the merge reads "keep" with "2 commits after the merge"
  - `research.md §R1`: merged means `git merge-base --is-ancestor <tip> origin/<trunk>` succeeds; the count is `git rev-list --count origin/<trunk>..<branch>`
  - `research.md §R1` Note: "A worktree with later commits reads 'N commits after the merge' only when the branch merged before; otherwise 'not merged'"
  - `data-model.md §WorktreeVerdict`: reason 2 "not merged" is checked before reason 3 "N commits after the merge"
  - `test-plan.md §C3`: a merged branch with 2 later commits is kept as "2 commits after the merge"
- Finding: A branch with commits made after its merge has a tip that is not an ancestor of the trunk, since those commits are on no trunk. Under R1 that branch fails the reachability test and reads "not merged", so reason 3 can never be reached, and `origin/<trunk>..<branch>` for a branch that never merged counts all of its own commits. The plan has no rule for telling "merged earlier, then continued" from "never merged", and R1's Note says the distinction exists without saying how to draw it. The accepted record `merged-worktree-read-from-git.md` states the same reachability rule and names the later-commits fact as one of its three deciding facts, without a way to read it.
- Why it matters: The worktree is kept either way, so no work is lost, but FR-003, scenario 2, C3, O3 and SC-004's "exactly one reason" cannot be met as written. An implementer has to invent how to find the merge: a first-parent merge commit whose second parent is an ancestor of the tip, a reflog read, or a tracker call the record rules out. These give different answers for stacked and re-merged branches.
- Suggested response: Fixed by `plan.md §Revisions after plan review round 1`, PR-001. It takes `B = git merge-base <tip> origin/<trunk>`, reads "not merged" when `B` is on the first-parent line, and counts `B..<tip>` otherwise, so reason 3 is reachable and the "remove" rule of the record is unchanged. Checked against the three cases it names. A branch that merged and then took the trunk back into itself, and a branch stacked on a merged one, read with the wrong label; that is PR-024.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: The cleanup calls the spec store with the main checkout as `repo_root`, which the store reads as "nothing is inside a worktree"

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R3`: the cleanup resolves the branch's spec folder from the main checkout and calls `_spec_store.store(spec_dir, branch, repo_root)`, "the call the hook makes"
  - `design.md §Level 3`: "storing another branch needs no new store code"
  - `wfctl/_spec_store.py` `inside_worktree`: true only when the spec dir is under `repo_root` and `repo_root` is not the main checkout, so the answer for any spec dir, called with the main checkout, is false
  - `wfctl/cli.py` `store_specs_cmd`: before calling `store` it asks `inside_worktree` and the layout, and copies a spec dir out when it lives in the worktree, since committing it "would land on the code's branch"
  - `research.md §R4b`: an in-tree spec folder is handled with `copy_out(..., overwrite=True)`, with no statement of how the cleanup finds out the folder is in-tree or which root it passes
  - `spec.md §FR-016`: a layout with nowhere to push counts as stored
- Finding: The hook calls `store` with the worktree being removed as `repo_root`. The cleanup runs from the main checkout, so the same call reads every folder as outside a worktree. For a spec folder inside another worktree, the store can commit it in that worktree's code repository, or return `not_applicable`, which FR-016 and R3 count as stored. Nothing in the plan says which `repo_root` the cleanup passes to `store` and to `copy_out`, or how it detects an in-tree folder.
- Why it matters: A wrong answer either writes a spec commit onto a feature branch the cleanup is about to delete, or reports "specs stored" for files that were not saved, which is the silent-success case the issue's acceptance criterion 3 exists to prevent. R4b's keep reason is also unreachable until the detection exists.
- Suggested response: Fixed by `plan.md §Revisions...`, PR-002. The cleanup stores only a spec folder outside every worktree, passes the worktree being removed as `repo_root` to `store`, as the hook does, and keeps a worktree whose spec folder is inside it. `test-plan.md` O22 and C21 follow. What is left, which root finds the folder and how the cleanup tells the layouts apart, is PR-025.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-003: The hook measures with `collect`, which ignores the `measure` label, and the choice is not recorded

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Revisions...` PR-003 now: the hook measures every branch, calls `evidence.collect`, and turns any exception into the contract warning; the cleanup calls the same function
  - `docs/architecture/removal-hook-measures-branch.md §Decision` (accepted): the hook runs `wfctl measure`, which calls `evidence.collect` (`wfctl/cli.py` `measure_cmd`) with no label check
  - `test-plan.md` O5, O23: the hook measures "whether or not the branch's issue carries the `measure` label"; `tasks.md` T023, T026 match
  - `contracts/worktree-remove-hook.md`: `✓ measured` or `⚠ couldn't measure ...`, and the `ℹ not measured` line for an in-tree folder
- Finding: The earlier finding said the artifacts did not record whether the hook measures only enrolled branches. The plan now answers it by following the accepted record, and the spec, the test plan, the tasks and the hook contract agree with it. The enrollment-gated variant the earlier revision chose is gone.
- Why it matters: The behavior change for repositories that install the hook is now the recorded decision of an accepted record, so this review does not reopen it.
- Suggested response: Fixed by the revised `plan.md §Revisions...` PR-003 and the record. The record's accepted `Log` carries both the original and the in-tree amendment.
- Corroborated by: architecture and boundaries, scope and simplicity

### PR-004: The hook's measurement has no time bound, and the cleanup's 120 second limit can cut it off

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R4`: "Any exception prints ⚠ and the hook goes on"; time given as 5.1 seconds on one branch
  - `research.md §R6`: `workmux remove` runs with a 120 second timeout, and "a non-zero exit keeps the worktree"
  - `wfctl/evidence/_measure/_enrollment.py` `label_history`: reads the label history through `tracker.run_verb`, a call outside the machine
  - `spec.md §SC-005`: a manual removal takes no more than about 10 seconds longer
  - `wfctl/cli.py` `worktree_remove_cmd`: the hook's other network steps (store, state push) are bounded by `NETWORK_TIMEOUT` in the store
- Finding: A measurement that hangs, such as a tracker call on a bad connection, is not an exception, so neither the warning nor "the removal goes ahead" applies. The plan bounds neither the in-hook measurement nor the label lookup. When the cleanup starts the removal, its 120 second timeout can then kill `workmux remove` while the hook is mid-measurement, with the worktree, tmux session and branch in an undefined state, and the report says only "kept".
- Why it matters: Every removal now depends on a call the hook never made before, and the cleanup's "failed save keeps the worktree" rule assumes a clean failure. SC-005's 10 seconds is shown by one measurement with the network up.
- Suggested response: Fixed by `plan.md §Revisions...`, PR-004. The removal runs with a 600 second timeout, a timeout is reported as "still running ... check `workmux list`" and counted as not removed, and the process is not killed. Rechecked against the code: the label lookup the hook now makes goes through `tracker.run_verb`, which has `READ_TIMEOUT`, so the earlier claim that it could hang with no bound did not hold. A running removal that the cleanup walks away from is PR-026.
- Corroborated by: adversarial implementation, security and reliability

### PR-005: The installed-wfctl check has no rule for the install the walkthroughs use, or for an install from another path

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R5`: case 1 covers `DIRECTORY` "pointing at the current repository's main checkout"; case 2 `VCS`; case 3 `INDEX` or `ARCHIVE`; case 4 `UNREADABLE`
  - `spec.md §FR-009`: in wfctl's own repository the installed package must match the trunk, and elsewhere the installed version must be the latest release
  - `quickstart.md §Setup`: installs the branch with `uv tool install --force .` from the worktree, then runs W1 to W3 in a throwaway repository
  - `wfctl/install/_provenance.py` `checkout`, `runner`: a `DIRECTORY` origin has a path that can be any clone or worktree
- Finding: R5 keys on the install's provenance and never on which repository the command runs in. A `DIRECTORY` install from a path that is not the current repository's main checkout, such as a feature worktree, falls in none of the four cases, and FR-009's "wfctl's own repository" is never tested. In the walkthroughs the command runs in a throwaway repository with wfctl installed from this branch's worktree, so no case says whether `--remove` goes on or stops, and the walkthroughs the plan depends on cannot be written as planned.
- Why it matters: An implementer has to choose, and either choice is consequential: stopping blocks the branch's own walkthroughs, and going on lets a stale directory install pass, which is the 2026-12-17 failure FR-009 exists for.
- Suggested response: Fixed by `plan.md §Revisions...`, PR-005. In wfctl's own repository, found by `name = "wfctl"` in `pyproject.toml`, any `DIRECTORY` install is compared with `origin/<trunk>`'s `wfctl/` tree whichever path it came from, and elsewhere the version is compared with the latest release. The walkthroughs take the second path, and `test-plan.md` C9 covers both.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-006: R5's file comparison and printed remedy leave two cases open

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R5`: compares "each `.py` file under the installed package" with `git ls-tree -r origin/<trunk> -- wfctl/`, where "a file on one side only" counts as a difference; the remedy is `uv tool install --force <url>`
  - `design.md §Level 1`: the remedy reads `uv tool install --force /home/pfms/wfctl` and says to run it "from the main checkout"
  - `research.md §R1`: the command fetches `origin/<trunk>` and never updates the local trunk
  - `plan.md §Revisions...` PR-005: the remedy is now `uv tool install --force <the main checkout>`, which is the same local checkout
- Finding: The ls-tree side lists every file under `wfctl/`, skills and scripts included, while the installed side is only the `.py` files, so read literally the check never passes. The remedy reinstalls from the local main checkout, which can be behind the `origin/<trunk>` the check just compared against, so the same stop could repeat after a reinstall.
- Why it matters: Both are small, but each makes a refusal that cannot be cleared, which is the failure the printed remedy exists to end.
- Suggested response: Limit the ls-tree side to `.py` files, or compare both sides' full sets, and have the remedy include the pull or name the trunk revision it installs.
- Corroborated by: single reviewer

### PR-007: The spec and the design summary still carry some earlier wording

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-010`, `§User Story 3` scenario 1: the hook MUST measure before the spec store, with no exception for a spec folder inside the worktree; `spec.md §Edge Cases` names the in-tree folder only for the cleanup
  - `contracts/worktree-remove-hook.md` and `test-plan.md` O21, C20: the hook does not measure an in-tree folder and prints `ℹ not measured`
  - `design.md §Level 1`: the failure line ends "the measurement is older than the branch's last activity", while the contract's ends "the stored measurement is from before this removal"; the `wfctl-specs` line reads "not a workmux worktree for a branch (specs-trunk has no merge into main)", which none of the five keep reasons in `data-model.md §WorktreeVerdict` says
  - `quickstart.md §W0` to `§W3`: W0 still names `workmux remove 2-unmerged` on a scratch worktree, while the run recorded in `test-plan.md §Implementation` used two merged worktrees; there is no W4, while `test-plan.md` C13 and C24 name five worktrees and a W4
  - `research.md §R6` Decision: still "run `workmux remove <handle>` ... a timeout of 120 seconds", now beside a Verified line that names `-k`; `§R1`, `§R4b`, `§R5`: still the earlier rules the plan's revisions replace. `contracts/cleanup-cli.md` step 3 now states the `-k` sequence, so it is no longer part of this finding
  - `design.md §Level 1` item 2: "runs `workmux remove`", while the Level 3 table and the spec say `-k`
- Finding: The enrollment half of the earlier finding is fixed, since the plan, the test plan, the tasks and the record now agree. What stands is the in-tree exception missing from FR-010 and US3, the two wordings in `design.md`, the W0 line and walkthrough list in `quickstart.md`, R6's Decision, which now contradicts its own Verified line, and the research steps the revisions section overrides by name.
- Why it matters: A test written from FR-010 asserts that the hook measures an in-tree folder, which the hook contract and O21 say it does not. The plan tells the implementer to read the revisions first, which limits the cost.
- Suggested response: Add the in-tree exception to FR-010 and US3 scenario 1, make `design.md` and `quickstart.md` say what the contract, C13 and C25 say, rewrite R6's Decision to the `-k` sequence and the 600 s timeout, and mark the other overridden research steps with a pointer to the revisions section.
- Corroborated by: requirements and traceability

### PR-008: Whether `workmux remove` prompts is checked for a clean worktree only

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R6` and `quickstart.md §W0`: run `workmux remove 2-unmerged < /dev/null` on a scratch worktree
  - `workmux remove --help`, 0.1.286: "-f, --force  Skip confirmation and ignore uncommitted changes"; its summary line reads "Remove a worktree, tmux window, and branch without merging"
  - `research.md §R1`: the cleanup fetches `origin/<trunk>` and does not update the local trunk
- Finding: The help text shows workmux asks for confirmation in at least one case, and the plan does not say which conditions cause it. The cleanup's real case is a branch merged on `origin`, possibly with the local trunk not yet pulled. W0 uses an unmerged scratch worktree, which may prompt for a different reason than the real case.
- Why it matters: Everything in the design assumes no prompt, and the plan's own fallback is to go back to the maintainer, so the check is worth making on the case that matters. Closed stdin makes a prompt fail, so the failure is safe and the cost is only a wasted run.
- Suggested response: Fixed in the test plan: C25 runs `workmux remove` with stdin closed on a merged worktree whose local `main` is behind `origin/main`, before any code. `quickstart.md` W0 still names an unmerged scratch worktree; that is in PR-007.
- Corroborated by: single reviewer

### PR-009: The contract lets the cleanup run from any checkout, and the checkout it runs in can list itself

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `contracts/cleanup-cli.md`: "Runs from any checkout of the repository"
  - `tasks.md` T004 tests that "the worktree the command runs from" is never "remove"; T009 and T010 say nothing about how `classify` finds that checkout
  - `spec.md §Edge Cases` and `data-model.md §WorktreeVerdict`: only the main checkout is named as never listed
- Finding: The tasks now ask for a test of the rule, but no spec line, data-model reason or contract line states it, so the keep reason for that checkout is undefined and T004 cannot assert one reason.
- Why it matters: A merged worktree that runs `wfctl cleanup --remove` can still end the folder the command runs in before the state push, and the test has no reason text to check.
- Suggested response: Add the keep reason "this is the checkout the command runs in" to the data model and the contract, or limit the command to the main checkout.
- Corroborated by: single reviewer

### PR-010: O20 is not reached by C13; the nothing-removable case has no test (carries TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O20 and `§Cases` C13: C13 builds a repository where something is always removable, and its Shows cell does not name O20
  - `spec.md §FR-012`: with nothing marked "remove", the skill reports it and asks nothing
  - `testing-review.md §TR-001`
- Finding: A skill that asks anyway, or a command that prints no "Nothing to remove" line, passes every case in the plan.
- Why it matters: The behavior has an obligation and no case, which the testing reviewer graded BLOCKER.
- Suggested response: Carried finding TR-001, now fixed by C22 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-011: O14 cannot detect a direct `git worktree remove` (carries TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O14, `§Cases` C1 and C7: the fake `workmux` logs only its own argv
  - `spec.md §FR-007`
  - `testing-review.md §TR-002`
- Finding: Code that removes a worktree with git, or after workmux fails, passes C1 and C7.
- Why it matters: FR-007 forbids both `git worktree remove` and `--force`, and only the workmux half is observed.
- Suggested response: Carried finding TR-002, now fixed by C23 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-012: C9 skips the VCS and couldn't-check paths of R5 (carries TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C9 and `§Failure families` P2
  - `research.md §R5`: four paths
  - `testing-review.md §TR-003`
- Finding: C9 has no VCS case, no unreadable or no-network case, and no file present on one side only.
- Why it matters: A check that returns "current" when it could not look passes C9.
- Suggested response: Carried finding TR-003, now fixed by the C9 rewrite in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-013: O22 allows two outcomes and C21 cannot observe the hook (carries TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O22 and `§Cases` C21
  - `research.md §R4b`
  - `testing-review.md §TR-004`
- Finding: Either outcome passes, and a fake workmux does not run the hook, so "the hook never stops on a difference the cleanup created" is not observed. PR-002 is the plan-side half, since R4b's route depends on which root the cleanup passes.
- Why it matters: A regression from one outcome to the other passes.
- Suggested response: Carried finding TR-004, now fixed by O22, C20 and C21 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-014: The hook's measurement is shown only in-process (carries TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C5, C6, C13
  - `spec.md §User Story 3`
  - `testing-review.md §TR-005`
- Finding: C5 and C6 call `worktree_remove_cmd` in-process, the hook runs the installed bare `wfctl`, and C13 measures first through the cleanup, so it cannot tell the two measurements apart.
- Why it matters: A hook change that never reaches the installed wfctl passes every case.
- Suggested response: Carried finding TR-005, now fixed by C24 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-015: The walkthroughs lack the agent-working and later-commit cases and the branch install (carries TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Assumptions`, `§Cases` C13 to C15
  - `spec.md §Validation Strategy`
  - `testing-review.md §TR-006`
- Finding: The two assumptions the design depends on are said to be checked by C13, which has no agent-working worktree and no step that watches for a prompt. PR-005 and PR-008 name two more things the walkthrough has to settle.
- Why it matters: A keep case that works only against the fake passes.
- Suggested response: Carried finding TR-006, now fixed by C13 and C25 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-016: Contract failure, exit-code and no-removal paths have no obligation (carries TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/cleanup-cli.md`; `test-plan.md §Obligations` O7, O8
  - `research.md §R6`
  - `testing-review.md §TR-007`
- Finding: A failed or timed-out `workmux remove`, an unknown handle, both modes' exit codes, the state push skipped after zero removals, and one reason per kept line are not traced. PR-004 adds the timeout case's expected result.
- Why it matters: Code that removes nothing yet reports success passes every case.
- Suggested response: Carried finding TR-007, now fixed by O24 to O28 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-017: FR-013 "names no agent" is untested (carries TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O12, O13, `§Failure families` P8
  - `spec.md §FR-013`
  - `testing-review.md §TR-008`
- Finding: C11 checks installation only, so a skill that names `claude` passes.
- Why it matters: `no-hardcoded-agent` is a stated constraint.
- Suggested response: Carried finding TR-008, now fixed by C12 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-018: SC-005's timing has no obligation (carries TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §SC-005`; `research.md §R4`
  - `testing-review.md §TR-009`
- Finding: Nothing in the test plan records the removal time before and after. PR-004 adds that the one data point has the network available.
- Why it matters: A slow or retrying hook measurement ships with no timing shown.
- Suggested response: Carried finding TR-009, now fixed by O29 and C24 in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-019: The P5 "no" reason does not hold (carries TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P5; `spec.md §FR-015`
  - `testing-review.md §TR-010`
- Finding: The uncommitted-changes flag and `agent_statuses` come from the worktree being judged, and an agent can change either between the listing and the removal.
- Why it matters: A reader would take the gate as protected by who writes its inputs, rather than by the recheck.
- Suggested response: Carried finding TR-010, now fixed by the P5 row in `testing-review.md`, so it is fixed here too.
- Corroborated by: testing review

### PR-020: O3's boundaries and two edge cases are unshown (carries TR-011)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C3; `spec.md §Edge Cases`
  - `testing-review.md §TR-011`
- Finding: A 1-commit case, the squash-merge edge case and the state-folder edge case have no case. `tasks.md` T005 repeats C3's 2-commit case only; PR-001's revision changes what C3 asserts, and the 1-commit case sits at the boundary of the new count `B..<tip>`.
- Why it matters: A wrong singular form or miscount at the boundary passes.
- Suggested response: Add a 1-commit variant, and an obligation or a stated withdrawal for the two edge cases.
- Corroborated by: testing review

### PR-021: The dry-run exit and the busy-state-store exit have no case (carries TR-012)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O26 and `§Cases` C1, C8
  - `contracts/cleanup-cli.md` exit codes, step 5: exit 1 unless "the state push didn't fail"
  - `testing-review.md §TR-012`
- Finding: O26 lists "the dry run exits 0 when the list printed", and no case holds it. A busy state store prints "not pushed", and the artifacts do not say whether that exits 0 or 1.
- Why it matters: A command that exits 1 on a clean dry run, or whose exit on a busy store is whatever the code does, passes every case. The busy-store exit is the maintainer's call, since a skill reading the exit code treats the same run as success or failure depending on it. It is MINOR because either answer is safe and nothing is lost.
- Suggested response: Name C1 in O26 with its exit 0, and state the busy-store exit in the contract, O26 and C8, from the maintainer's answer.
- Corroborated by: testing review

### PR-022: C5, C6 and C24 do not force an unlabeled branch, and the back-merge branch has no case (carries TR-013)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O5 and O23: the hook measures "whether or not the branch's issue carries the `measure` label"
  - `test-plan.md §Cases` C5: runs the hook once with the issue labeled `measure` and once with the label missing, and both pushed commits hold `measurement.json`; C24: a worktree whose issue has no `measure` label; C2: adds "a branch that merged `main` into itself and never merged back", which reads "not merged into main"
  - `testing-review.md §TR-013`: fixed
- Finding: Fixed by the C2, C5 and C24 refinements. A hook that skips unlabeled branches, or a merge rule that reads a back-merge as merged, now fails a planned case. C6 does not name the label, which is fine, since it shows only the failure path.
- Why it matters: (was) the revision's main change was stated in the obligations and forced by no case.
- Suggested response: None; carried finding TR-013, fixed in `testing-review.md`.
- Corroborated by: testing review

### PR-023: The completion criteria say three walkthroughs and the plan has six (carries TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Completion criteria`: "The three walkthroughs ran at the final commit"
  - `test-plan.md §Cases`: C13, C14, C15, C22, C24, C25 are walkthroughs
  - `testing-review.md §TR-014`
- Finding: A reader cannot tell which walkthrough results `Implementation` must record.
- Why it matters: One can be skipped while the criterion reads as met.
- Suggested response: Say "every walkthrough case" and list them.
- Corroborated by: testing review

### PR-024: The merge rule reads a back-merged branch as never merged and a stacked branch as merged

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Revisions...` PR-001 steps 1 to 3: the label comes from where `B = git merge-base <tip> origin/<trunk>` falls
  - `plan.md §Revisions...` PR-001 examples: only the new branch, the merged branch with later commits, and a branch that merged `main` into itself and never merged back
  - `docs/architecture/merged-worktree-read-from-git.md §Decision`: "remove" only when the tip is reachable and off the first-parent line
- Finding: A branch that merged, and then merged the trunk (which holds its own merge) back into itself, has a `B` that is the trunk commit it took, on the first-parent line, so it reads "not merged into <trunk>" although it did merge. A branch cut from the tip of a branch that already merged has a `B` off the first-parent line, so its own unmerged commits read "N commits after the merge". The "remove" test is the record's and is unchanged, so neither case removes anything.
- Why it matters: Both keep the worktree, so no work is lost, but the reason line is wrong for a case the maintainer's workflow produces (stacked work, updating a branch from `main`), and SC-004 asks for exactly one correct reason.
- Suggested response: Name both cases in the revision with the reason each reads, or accept the labels and say so beside the examples, with a case for each next to the back-merge case PR-022 asks for. `tasks.md` T005 and T009 apply the rule as the revisions state it, so neither case is read differently there.
- Corroborated by: single reviewer

### PR-025: The revision does not say how the cleanup tells the layouts apart when the spec folder is not found

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Revisions...` PR-002: stores a folder "outside every worktree" with the worktree as `repo_root`, and keeps one inside it
  - `tasks.md` T021: "Resolve each worktree's spec folder from that worktree's path, not the main checkout (plan-review PR-025)", and keep an in-tree folder
  - `wfctl/core/_paths.py` `resolve_spec_dir`: searches the one root `spec_root(repo_root)` gives; `wfctl/cli.py` `worktree_remove_cmd` tells the layouts apart from the `not_applicable` outcome of `copy_out`
- Finding: The root is now named, in the task and not in the plan: the worktree's path, as the hook does. Still unstated is what the cleanup does when the folder comes back none, and which test decides "inside the worktree".
- Why it matters: A none that counts as "nothing to push" reads as stored (FR-016), so the report can say "specs stored" for files the cleanup never saw. The hook still saves in-tree files at removal, so work is not lost.
- Suggested response: Say in the revisions section that the cleanup runs the hook's `copy_out` check first to decide "inside the worktree", and keeps the worktree with its own reason when the folder is none for a branch whose spec folder exists on disk.
- Corroborated by: adversarial implementation
- Repeats: PR-002 (which root the cleanup hands the spec store)

### PR-026: A removal that times out is left running while the cleanup goes on

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Revisions...` PR-004: on a timeout the cleanup "stops waiting", counts the worktree as not removed, "never kills the process", and goes on
  - `tasks.md` T022: the 600 s timeout "leaves the process running and reports it (plan.md PR-004, plan-review PR-026)", and the state push runs once when anything was removed
  - `test-plan.md` O24 and C26: a removal that passes 600 s is reported as not removed and the exit is 1
- Finding: The task now carries the launch that outlives the wait. Still open is what the cleanup does next: it starts the next handle's measurement, spec store call and removal beside the still-running hook, and then pushes the state store, which the running hook may also push. The report says "not removed" for a worktree that may be gone a minute later.
- Why it matters: Two hooks pushing the same store is the busy case the state push already warns about, and a report that contradicts the disk sends the maintainer to re-run a cleanup for a worktree that is gone.
- Suggested response: Stop the loop at the first timeout and skip the final state push with a line naming the handle, or say the push may find the store busy and is reported as such. Name the report text for a worktree that finished after the report. Since the 2026-12-18 change, a removal that finishes after the cleanup walked away also leaves its local branch for good, because `-k` keeps it and the cleanup's deletion never ran; the report should name that branch too.
- Corroborated by: security and reliability
- Repeats: PR-004 (the removal's time bound)

### PR-027: `tasks.md` US3 states the earlier hook rule in its goal

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `tasks.md` line "**Goal**: The removal hook measures an enrolled branch before its spec push."
  - `tasks.md` T023 and T026, `plan.md §Revisions...` PR-003 and `removal-hook-measures-branch.md`: every branch, with or without the `measure` label
  - `tasks.md` T032 names the walkthroughs C13, C14, C15, C22 and C24 and leaves out C25 (W0); T001 has since run C25 and recorded it, so that half no longer matters
- Finding: The goal line is the enrollment wording the analysis pass fixed in T026 and not here. The C25 half is moot now that T001 ran it.
- Why it matters: The goal heads the story an implementer reads first, and it contradicts the task under it. The C25 omission lets the stdin-closed check be skipped, which PR-023 already names for the completion criteria.
- Suggested response: Reword the goal to "every branch".
- Corroborated by: single reviewer

### PR-028: A handle whose worktree is gone and whose branch stayed has no exit code or report line (carries TR-015)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-007`: if the branch moved, "it stays and the report says so"
  - `contracts/cleanup-cli.md` step 5: exit 0 only "when every given handle was removed"
  - `test-plan.md §Cases` C28 third variant and `§Obligations` O26
  - `testing-review.md §TR-015` (Decides: maintainer)
- Finding: No source says whether a worktree removed with its branch left in place counts as removed for the exit code, or what the report line reads.
- Why it matters: A test written from C28 pins an exit and a line nobody decided, or leaves both unchecked. Nothing is lost either way, since the branch stays.
- Suggested response: State the exit and the line in the contract, O26 and C28, from the maintainer's answer.
- Corroborated by: testing review, adversarial implementation

### PR-029: No case asserts the argv is `remove -k <handle>`, and the branch's fate is shown only against the fake (carries TR-016)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C1, C23, C26, C28, C13
  - `spec.md §Assumptions`: the plain form aborts with exit 0
  - `testing-review.md §TR-016`
- Finding: A fake workmux accepts plain `remove <handle>` as readily as `remove -k <handle>`, so code that drops `-k` passes every fake-based case, and C13, the one real-workmux case, does not say the branch is gone afterward. C26 does not say the branch stays when `workmux remove` fails.
- Why it matters: Against real workmux the plain form aborts and the worktree stays, which C28's first variant would report correctly, but nothing shows the cleanup passes `-k` or that `git update-ref -d` works on a real repository.
- Suggested response: Assert the logged argv `remove -k <handle>` in C1 or C28, add "the branch is gone" to C13, and add "the branch stays" to C26.
- Corroborated by: testing review, adversarial implementation

### PR-030: The data model and the contract have no outcome for the two steps added after `workmux remove`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md §RemovalOutcome`: `failed_command` is `wfctl measure`, `wfctl store specs`, or `workmux remove`, and nothing records the branch
  - `contracts/cleanup-cli.md` step 3: "A failure keeps the worktree and moves to the next handle"
  - `spec.md §FR-007`, `tasks.md` T022 and T034: a check of `git worktree list` after `workmux remove -k`, then `git update-ref -d refs/heads/<branch> <checked sha>`
- Finding: Three outcomes have no state and no named command: `workmux remove -k` exits 0 and the worktree is still listed; the branch moved, so the compare-and-delete refuses; and `update-ref` fails for another reason, such as a ref lock. For the last two, "a failure keeps the worktree" cannot hold, since the worktree is already gone. The checked sha's source is fixed only by "the commit the merge check passed", which in `--remove` is the recheck right before the removal; the data model does not carry that sha on the verdict.
- Why it matters: The implementer adds fields and report lines the model does not name, and the report can call a partial outcome a failure that "kept" a worktree it removed. Every outcome is safe, since the branch stays whenever the delete does not run.
- Suggested response: Add the branch outcome and the checked tip sha to `data-model.md`, add `git update-ref` and "worktree still listed" to `failed_command`, and say in contract step 3 that a branch-step failure leaves the worktree removed and the branch in place.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-031: Whether `workmux remove -k` runs the `pre_remove` hook is not checked

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `docs/architecture/design/1287-cleanup-saves-before-removal.md` step 2: "it runs `workmux remove -k <handle>`, and the hook saves the rest"
  - `.workmux.yaml` `pre_remove`: the hook that measures and stores, and refuses a dirty worktree
  - `test-plan.md §Implementation` W0: a throwaway repository, with no word on whether a `pre_remove` hook was configured or ran
  - `test-plan.md` C13: the cleanup measures before the removal, so the hook's own measurement under `-k` cannot be told apart; C24 runs the plain form
- Finding: W0 shows `-k` does not prompt. It does not show that `-k` still runs `pre_remove`, and no case runs the hook under `-k`.
- Why it matters: The cleanup measures and stores first, so a skipped hook loses only what the hook alone saves, such as files written after the cleanup's store. That is small, but the record states the hook runs.
- Suggested response: Have C13 check the hook's output lines for the removed worktree, or record in W0 that `pre_remove` ran under `-k`.
- Corroborated by: single reviewer

### PR-032: `git update-ref -d` deletes the ref and leaves the branch's config section

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `tasks.md` T022: `git update-ref -d refs/heads/<branch> <checked sha>`
  - `spec.md §FR-007`: "delete the local branch"
- Finding: `git branch -d` also removes `[branch "<name>"]` from the repository config and refuses a branch checked out in another worktree. `update-ref -d` does neither. The compare-and-delete is the right reason to use it, and the plan does not say the config section is left behind or removed.
- Why it matters: Each cleanup leaves a stale upstream section in `.git/config`, and a later branch of the same name inherits its upstream. No work is lost.
- Suggested response: Follow the delete with `git config --remove-section branch.<name>` when it succeeds, or state that the section is left.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md Revisions PR-001, data-model.md | covered |
| FR-003 | plan.md Revisions PR-001 | covered; PR-024 |
| FR-004, FR-005 | contracts/cleanup-cli.md | covered |
| FR-006 | research.md R3, plan.md Revisions PR-002, tasks T021 | covered; PR-025 |
| FR-007 | plan.md Summary and Constraints, contracts/cleanup-cli.md step 3, plan.md Revisions PR-004, tasks T022 | covered; PR-026, PR-028, PR-029, PR-030, PR-031, PR-032 |
| FR-008 | research.md R7 | covered |
| FR-009 | plan.md Revisions PR-005, research.md R5 | covered; PR-006 |
| FR-010, FR-011 | plan.md Revisions PR-003, contracts/worktree-remove-hook.md, tasks T026 | covered; the in-tree exception is missing from FR-010 (PR-007) |
| FR-012 | plan.md Summary, skill | covered; O20 has C22 |
| FR-013 | plan.md Project Structure | covered; C12 |
| FR-014 | research.md R7 | covered |
| FR-015 | contracts/cleanup-cli.md step 2 | covered |
| FR-016 | research.md R3, plan.md Revisions PR-002 | covered; PR-025 |
| Issue AC1 to AC7 | spec.md, test-plan.md | each has a spec requirement and an obligation; AC3 depends on PR-025 |

## Assumptions challenged

- "`workmux remove -k` is the plain removal minus the branch deletion." Its help says so, and W0 shows no prompt, but nothing shows it still runs `pre_remove` (PR-031).
- "Checking `git worktree list` after exit 0 catches every abort." It does, and it is the strongest part of the change, since workmux's exit code cannot be trusted. What the report says next has no state in the data model (PR-030).
- "Compare-and-delete at the checked sha keeps a branch that moved." True of `git update-ref -d <ref> <old>`, which refuses when the ref no longer holds `<old>`. It also skips the config cleanup `git branch -d` does (PR-032).
- "A test with a fake workmux shows the cleanup passes `-k`." Only if the fake checks its argv (PR-029).
- Publishing a measurement for a branch nobody enrolled follows the accepted record, whose Decision names `wfctl measure`, so this review accepts it and does not reopen it.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The removal no longer trusts workmux's exit code: the worktree must be gone from `git worktree list` before the branch is touched, so the abort-with-exit-0 W0 found reads as "not removed".
- The branch is deleted only at the commit the merge check passed, so a commit made after the check survives the cleanup, and the only branch deleted is one the merge rule already said is on the trunk. That keeps the maintainer's rule that an unmerged branch is never deleted without a question.
- The decision reached the spec, the design record, the contract, the test plan and the tasks in one pass, with W0's evidence recorded.
- Keeping a worktree, or now a branch, is still the safe failure everywhere the plan has a choice.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

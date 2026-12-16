# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 32fbeb261738474ec7335a669fe87687858a6011 | technical strategy |
| spec.md | 7c8b36a60d2eefa7eaecaac76823e7ee8a7d5a4a | requirements |
| design.md | 68d8989162bba53377b5a4b9d28348d539f39658 | design-record index |
| research.md | aad1f6efb290e676ee3c760fb686ff890a4c9833 | planning evidence |
| data-model.md | 3ec1941cc701cf753d421348bb8a366f69c8f90a | planning evidence |
| quickstart.md | 55fe2d64bfa582d58587349a188ba422ad63b54f | planning evidence |
| contracts/removal-output.md | 5fb2e23b7f2272c67af9a7538e7342de450f5e00 | output contract |
| test-plan.md | 8de5e0d2b4372bbdb2cc47ee5a44c529943c1c73 | test plan |
| testing-review.md | 1fac3a06f336e8616ea8f93317f0b994a11908f0 | testing review |
| checklists/requirements.md | 05064703c2407be5893f41c41a9a46cb65b3ea07 | planning evidence |
| exceptions/session-continuity/brainstorm.software-design.md | a101672cc9dd53b44e70169ad2f4f62dbefd4e07 | design exception |
| docs/architecture/review-commits-kept-in-bundle.md | 6855f522f26378c640a56f8fcbaef74cf5f15d27 | architecture record and threat model |
| docs/architecture/drawings/review-commits-kept-in-bundle-data-flow.svg | 4e6aca8a49261d5649833442bac39fb9dca66b4a | drawing of that record |
| docs/architecture/design/1121-bundle-built-in-scratch-repo.md | 6f8817cf25bc130e5772516c40a3d576621dae10 | design record |
| docs/architecture/state-commit-needs-own-repo.md | aa49659b8bd5ca1488c9864092a98a4c3bf75c65 | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | c5d13d3f8b8feeb677a48ae304de4a22bb05a7b5 | base of this re-review |

## Review scope

- The maintainer limited this round to five subjects: keeping bundles apart from synced storage, keeping existing bundles when checkouts share a private folder, recovering the original commits, matching the contract shared with #1175, and never blocking a removal. Settled design decisions weren't reopened.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since a bundle can hold discarded code and credentials, and removals can overlap.
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/removal-output.md`, `test-plan.md`, `testing-review.md`, `review-commits-kept-in-bundle.md` and its drawing, and `state-commit-needs-own-repo.md`, which matches `main` again. Each was read in full against the whole of `plan.md`. For the drawing, only its labels were read. The base copy matched the earlier report's `plan.md` row.
- Earlier findings marked `fixed` keep the evidence they were closed on. Many name the store checks and the cases that tested them, which are now withdrawn. Moving the bundle out of the repository removes their subject and reopens none of them.
- Existing code inspected: `wfctl/core/_paths.py`, `wfctl/session/_state_store.py`, `wfctl/_spec_store.py` (`_acquire`), `wfctl/_review.py` (`trunk_refs`), and the removal hook in `wfctl/cli.py`
- #1175's planning files were searched for what they say about the private folder, bundles, and #1121, and weren't reviewed: `plan.md` 0dd59e1fba32608fb43730733e89864f341ec140, `data-model.md` 4c749365f741e957d0ef106538380d0fdce56aa6, `test-plan.md` e749fc53efcc105c27a17c2e3951dc746fc75211
- Git checks, all with Git 2.43.0 in throwaway repositories on Linux: two overlapping removals where one has nothing to keep, a bundle carried between unrelated projects, and `git check-ignore` with inherited variables. The earlier checks on unpacking, locks, and the 14 folder setups were reused and not run again.
- Reviewers: one agent, which didn't write the plan, ran the lenses in sequence. The testing review ran separately.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 9

No BLOCKER findings identified in this review. PR-060, PR-061, and PR-062 are fixed, since the store checks they were about are gone or their reassessment is written.

The one MAJOR finding is a test gap: C64 doesn't cover a bundle another removal replaces during the wait (PR-063, from TR-040). `plan.md` already states the right behavior.

Three MINOR findings are new from this review. The lock doesn't protect the list (PR-066), the shared folder check has no rule for inherited variables or time (PR-067), and a bundle carried between unrelated projects may need the other project to restore (PR-068). PR-064 and PR-065 come from the testing review. PR-007, PR-008, PR-009, and PR-037 are unchanged and stay deferred to implementation.

All six new findings, PR-063 to PR-068, come from the edits since round 7: the move to the private folder, the rules for shared checkouts, and the lock.

Four `Repeats` families, PR-010, PR-030, PR-051, and PR-053, have three or more fixed findings, and `plan.md` has a reassessment for each. No other family has three.

## Findings

### PR-001: TR-001, an old bundle can be pushed when a removal writes no new one

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O25 and O27, `§Cases` C22 and C24: neither covers a second removal that writes no bundle
  - `spec.md §FR-018`: the removal never stages a bundle
  - `plan.md §The steps`: the run stops at step 4 or step 6, and `.gitignore` is written only at step 7
  - `wfctl/session/_state_store.py`, `_commit`: the store then runs `git add -A`
  - `test-plan.md §Obligations` O40 and `§Cases` C35 and C36: now cover a removal that writes no bundle
  - `plan.md §Protecting bundles before the state store`: now restores the ignore file before the removal stores anything
- Finding: If the ignore file is gone and the second removal has nothing new to keep, or can't read the old bundle, nothing ignores the old bundle when the state store runs.
- Why it matters: The same removal commits the bundle and pushes it. A pushed credential can't be taken back, and every planned case passes while it happens.
- Suggested response: Fixed. TR-001 is fixed, and the gate now runs before every store. PR-029 covers the one answer that can still be wrong.
- Corroborated by: testing review, security and reliability

### PR-002: TR-002, C8 doesn't cover a new bundle that lacks an expected head

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C8: "the new bundle fails its check"
  - `spec.md §FR-006`: Git accepts the new bundle, and it holds every head it should
  - `test-plan.md §Cases` C8 and C34: now test the two conditions separately
- Finding: FR-006 sets two conditions, and C8 doesn't say which one it breaks. No other case names the second one.
- Why it matters: Code that runs only `git bundle verify` passes C8, and can replace the only copy of a pruned commit with a bundle that lacks it.
- Suggested response: Fixed. TR-002 is fixed.
- Corroborated by: testing review

### PR-003: TR-003, C3 doesn't check the list when every head is on `main`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O4, `§Cases` C3
  - `spec.md §FR-004`: a branch with review runs still gets the list
  - `test-plan.md §Obligations` O4 and `§Cases` C3: now require the list
- Finding: O4 expects only that there's no bundle and no line about one.
- Why it matters: Code that returns early writes no list and passes. A defect analysis then can't tell that those heads are on `main`.
- Suggested response: Fixed. TR-003 is fixed.
- Corroborated by: testing review

### PR-004: TR-004, no case checks that the source repository gets no push

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O25, `§Cases` C21 and C22
  - `spec.md §FR-022`: no remote, no sync, and no push
  - `test-plan.md §Obligations` O43 and `§Cases` C21: now compare the clone's remotes and the source remote's refs
- Finding: O25 cites FR-022 but reads only the state repository's remote.
- Why it matters: A push of `refs/kept-review-heads/*` to the source repository's `origin` passes every case.
- Suggested response: Fixed. TR-004 is fixed.
- Corroborated by: testing review

### PR-005: TR-005, no case checks that the temporary repository is deleted

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations`: no row for the cleanup
  - `docs/architecture/design/1121-bundle-built-in-scratch-repo.md §Decision`: wfctl deletes the temporary repository
  - `plan.md §The steps` step 3: "Delete it at the end, whatever happened"
  - `test-plan.md §Obligations` O44 and `§Cases` C7, C13, and C17: now check that the temporary folder is empty
- Finding: The plan requires the cleanup on every path, and no obligation covers it.
- Why it matters: The temporary repository holds commits fetched from the old bundle, which can include a credential. A failure path could leave them behind after each removal.
- Suggested response: Fixed. TR-005 is fixed.
- Corroborated by: testing review

### PR-006: TR-006, C27 covers one of the four things the docs have to say

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O30, `§Cases` C27
  - `spec.md §FR-023`: how to restore, what it needs, what Git prints, and that a bundle can hold sensitive work
  - `test-plan.md §Obligations` O30 and `§Cases` C27: now cover all four parts of FR-023
- Finding: O30 covers only the restore commands.
- Why it matters: Docs that leave out the needed commits, Git's message, and the privacy warning pass C27.
- Suggested response: Fixed. TR-006 is fixed.
- Corroborated by: testing review

### PR-007: TR-007, C17 doesn't check the timeout's reason or printed line

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C17, `§Obligations` O14 and O19
  - `data-model.md §Reasons`: `timed-out`
  - `testing-review.md` TR-007: still open. C17 now traces to O19, O44, and O46, but not to O14 or O16
  - `test-plan.md §Cases` C17: unchanged in this revision
  - `testing-review.md` TR-007: open again in this round, and C17 is unchanged
  - `testing-review.md` TR-007: still open after the fixes to round 5, and deferred unchanged
  - `testing-review.md` TR-007: still open after the edits to round 6, and the case is unchanged
  - `testing-review.md` TR-007: still open after the bundle moved to the private folder, and deferred unchanged
- Finding: C17 traces only to the exit code.
- Why it matters: A silent timeout passes.
- Suggested response: Trace C17 to O14 and O16, with the reason code and its printed line. This can wait because C17 runs the timeout, and C13 checks the line and the code for the other six reasons.
- Corroborated by: testing review

### PR-008: TR-008, C21 doesn't run with an inherited `GIT_DIR`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C21
  - `plan.md §Git calls`: the helper drops an inherited `GIT_DIR`
  - `testing-review.md` TR-008: still open. No case sets `GIT_DIR`
  - `testing-review.md` TR-008: open again. C42 sets `GIT_LITERAL_PATHSPECS`, and no case sets `GIT_DIR`
  - `testing-review.md` TR-008: still open after the fixes to round 5, and deferred unchanged
  - `testing-review.md` TR-008: still open after the edits to round 6, and the case is unchanged
  - `testing-review.md` TR-008: still open after the bundle moved to the private folder, and deferred unchanged
- Finding: C21 runs only in a normal environment.
- Why it matters: An inherited `GIT_DIR` can send the temporary repository's refs to the clone, and no case shows whether the helper drops it.
- Suggested response: Run C21 a second time with `GIT_DIR` set to the clone, and C5 a second time with it set to an unrelated repository. This can wait because the worst result is an extra ref in the clone or the wrong `main`, and neither loses or uploads a commit. PR-033 covers the same variable in the gate.
- Corroborated by: testing review

### PR-009: TR-009, C16 has no record that is valid JSON but not an object

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C16
  - `spec.md §FR-013`: the others are still handled
  - `testing-review.md` TR-009: still open. C16 didn't change
  - `testing-review.md` TR-009: open again, and C16 is unchanged
  - `testing-review.md` TR-009: still open after the fixes to round 5, and deferred unchanged
  - `testing-review.md` TR-009: still open after the edits to round 6, and the case is unchanged
  - `testing-review.md` TR-009: still open after the bundle moved to the private folder, and deferred unchanged
- Finding: None of the five shapes is valid JSON that isn't an object, such as `[]`.
- Why it matters: Reading `head` from a list raises an error. If the hook catches it, one damaged record loses every other head.
- Suggested response: Add `[]` as a sixth shape. This can wait because wfctl writes every run record as an object, so this needs an edit by hand, and the hook's warning still prints.
- Corroborated by: testing review

### PR-010: The plan doesn't say what happens when the old bundle can't be protected

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-018`: the removal never stages a bundle
  - `spec.md §FR-016`: everything the removal saves today is still saved, "whatever happens here"
  - `plan.md §The steps` step 7: "If any of this fails, write no bundle"
  - `plan.md §The hook`: the state store runs next, after a warning or an unexpected error too
  - `wfctl/session/_state_store.py`, `_commit`: `git add -A` over the state repository
  - Checked with Git 2.43.0 in a throwaway repository: with a folder at the `.gitignore` path, and again with no ignore file in a read-only folder, `git add -A` staged `heads.bundle`
  - `plan.md §Protecting bundles before the state store`: now says FR-018 wins, and the removal skips the store
  - `docs/architecture/review-commits-kept-in-bundle.md §Must keep catching` I2: the removal's own store is a sync wfctl has to catch
  - `test-plan.md §Cases` C37, C38, and C39: cover the skip, an unexpected error, and a tracked bundle
- Finding: Step 7 protects only the new bundle. If the branch already has a bundle, and its ignore file is missing and can't be written back, the old bundle stays unprotected and the state store runs. FR-018 says the store can't take it, and FR-016 says the store still runs. PR-001 asks for the ignore file to be restored earlier, which doesn't cover the case where restoring it fails. The same gap opens if the 60 seconds run out or an unexpected error is raised before the check.
- Why it matters: The removal can push a credential to the state repository's remote. The threat model lists this sync as one it has to catch (I2), and I8 doesn't accept it, since wfctl is running. An implementer has to choose which requirement gives way.
- Suggested response: Fixed. The plan makes the choice and gives its reason, and I2 is enough to support it. A skipped store delays an upload, while a pushed credential can't be taken back. `docs/architecture/state-commit-needs-own-repo.md §Consequences` already lets a removal go ahead when the push fails, which leaves the state in the same place. The spec's own text is PR-021.
- Corroborated by: requirements and traceability, security and reliability

### PR-011: A removal on a second machine overwrites the first one's list

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-021`: the list syncs, and the bundle doesn't
  - `docs/architecture/state-commit-needs-own-repo.md §Context` and `§Consequences` 1: work moves between machines, and the Mac and each codespace push to the same branch
  - `data-model.md §States`: `missing` means neither the clone nor a readable bundle has it
  - `data-model.md §The list`: no field names the machine, and one path holds the list for the branch
  - `wfctl/core/_paths.py`, `resolve_agent_dir`: the folder is `<project>/<branch>`, the same on each machine
  - `plan.md §The list on a second machine` and `§The steps` step 5: now give such a head the code `bundle-elsewhere`
- Finding: The plan treats the list and the bundle as a pair on one machine. If the branch is removed on machine A and later on machine B, B has A's run records and list but not A's bundle. B replaces the list, marks A's heads `missing`, and sets `bundle` to `null`. After the next sync, A has that list beside a bundle that still holds them. Before that, B reads A's list as `kept` and finds no bundle.
- Why it matters: User Story 2 exists so a defect analysis can tell a lost commit from a kept one. Here the list reports a kept commit as lost, and nothing on it shows that another machine wrote it.
- Suggested response: Fixed. A kept commit no longer reads as missing. PR-016 covers the gap left in its test.
- Corroborated by: adversarial implementation and verification

### PR-012: A stopped bundle write leaves a lock that blocks every later one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Failure and recovery`, first row: a killed hook leaves "possibly `heads.bundle.new`", "which the next run overwrites"
  - `plan.md §The steps` steps 8 and 9, and `research.md §R8`: the time limit stops a Git call that runs too long
  - Checked with Git 2.43.0: stopping `git bundle create` through Python's `subprocess` timeout left `heads.bundle.new.lock` and no `heads.bundle.new`. The next `git bundle create` to that path exited 128 with "File exists"
  - `plan.md §The steps` steps 8 and 9: Git now writes the bundle inside the temporary repository, and the copy has a unique name
  - `plan.md §Failure and recovery`: both rows are corrected, with a new row for a stopped call
- Finding: Git writes a bundle through `<path>.lock` and renames it at the end. If the call is stopped, the lock stays in the bundle folder. The name is fixed, so every later removal of that branch fails. The plan's cleanup deletes only `heads.bundle.new`.
- Why it matters: After one timeout or kill, wfctl keeps no new heads for that branch until someone deletes the lock by hand. The reason it reports is `git-failed`, which doesn't point at the lock. The fixed name also collides when `WFCTL_STATE_DIR` is set, because every branch then shares one folder. The second row of the failure table says two removals can collide only with a second clone.
- Suggested response: Fixed. The lock is deleted with the temporary repository, and C17 removes the branch again after a stopped write.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-013: `git bundle verify` doesn't read the commits in the bundle

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §The steps` step 8: run `git bundle verify`, then compare the heads
  - `test-plan.md §Failure families` P3: a bundle isn't enough "until Git can read all of it"
  - Checked with Git 2.43.0: a bundle cut to half its size passed `git bundle verify` with exit 0 and listed its head, and `git fetch` from it failed with "early EOF"
  - `plan.md §The steps` steps 4 and 8: now read the file with `git bundle unbundle`, and treat a nonzero exit from `git bundle create` as a failure
  - Checked again with Git 2.43.0: `git bundle unbundle` exited 1 for a bundle cut to half its size, and for one with a flipped byte in a repository that already had the commits. `git bundle verify` exited 0 for the flipped one
- Finding: Step 8 reads the header and the needed commits, not the packed data. It can accept a damaged bundle, and step 9 then replaces the old one. The exit code of `git bundle create` is the only other guard, and the plan doesn't name it.
- Why it matters: The old bundle can be the only copy of a pruned commit (FR-005). A test for C8 that damages the packed data wouldn't see step 8 fail.
- Suggested response: Fixed. C8 damages the packed data.
- Corroborated by: adversarial implementation and verification

### PR-014: `trunk_refs()` doesn't go through the one Git helper

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Git calls`: "Every call goes through one helper in the module"
  - `plan.md §The steps` step 2 and `research.md §R2`: the trunk comes from `trunk_refs()`
  - `wfctl/_review.py`, `_git` and `trunk_refs`: they make several Git calls, copy the environment with `GIT_DIR` still in it, and give each call the same timeout
  - `research.md §R8`: one limit of 60 seconds covers every Git call
  - `plan.md §Git calls`: now states the exception and the 10-second limit for each call, and reads the commit through the helper
- Finding: The trunk lookup runs outside the helper. It keeps an inherited `GIT_DIR`, and each of its calls gets the full time that's left, so the step can run past 60 seconds.
- Why it matters: With `GIT_DIR` set, the lookup can read another repository's `main`. The printed limit, "Git took longer than 60 seconds", isn't the real limit either.
- Suggested response: Fixed. An inherited `GIT_DIR` can still affect which trunk name is returned, but not which commit it points to.
- Corroborated by: architecture and boundaries

### PR-015: TR-010, no case covers a failed check before the state store

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010
  - `test-plan.md §Obligations` O41, `§Cases` C37 and C38: the store is skipped only because the ignore file can't be written
  - `plan.md §Protecting bundles before the state store` item 4 and `§The hook`: the store is also skipped when Git can't answer or `protect_bundles` raises, if this branch has a bundle folder
  - `testing-review.md` TR-010: now fixed
  - `test-plan.md §Cases` C43: the check's Git call fails, times out, and `protect_bundles` raises, for this branch's bundle and another's
- Finding: No case makes the check's own Git call fail, or makes `protect_bundles` raise.
- Why it matters: A failed `git ls-files` prints no paths, which looks the same as having no unprotected bundle. Code that ignores the exit code passes every case and can push the old bundle.
- Suggested response: Fixed. TR-010 is fixed.
- Corroborated by: testing review, security and reliability

### PR-016: TR-011, C40 doesn't show that the list recovers

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011
  - `test-plan.md §Obligations` O45, `§Cases` C40
  - `plan.md §The steps` step 5: carries a head forward from `kept` or `bundle-elsewhere`
  - `testing-review.md` TR-011: now fixed
  - `test-plan.md §Cases` C40: removes twice on the second machine, then copies the list back to the first
- Finding: C40 never copies the second machine's list back to the first, and the second machine removes the branch only once.
- Why it matters: The first machine's own list already says kept, so C40 doesn't show a recovery. Code that carries forward only `kept` passes, and the next removal on the second machine lists a restorable commit as missing.
- Suggested response: Fixed. TR-011 is fixed.
- Corroborated by: testing review

### PR-017: TR-012, no case starts with a damaged list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-012
  - `test-plan.md §Failure families` P10: names only C16, which damages run records
  - `plan.md §The steps` step 5: now reads the list already on disk, and doesn't say what happens if it can't be parsed
  - `spec.md §FR-002`: every head `main` doesn't have is kept
  - `testing-review.md` TR-012: now fixed
  - `plan.md §The steps` step 5: a list that can't be read, or isn't in the expected shape, counts as no list
  - `test-plan.md §Cases` C44: starts with a damaged list
- Finding: The earlier list is a new input that syncs between machines, and neither the plan nor a case covers a damaged one.
- Why it matters: If reading the list raises an error, the hook catches it and keeps none of the heads the clone still has.
- Suggested response: Fixed. TR-012 is fixed. PR-025 covers the gap left in C44.
- Corroborated by: testing review, adversarial implementation and verification

### PR-018: TR-013, no case checks the line printed for `bundle-elsewhere`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-013
  - `test-plan.md §Cases` C15 and C40
  - `contracts/removal-output.md`: has no row for this code
  - `testing-review.md` TR-013: still open
  - `plan.md §Text this plan replaces` item 1: the first task adds the row to the contract, so C15 would then reach it. No case checks that the sentence about Git deleting commits is absent
  - `testing-review.md` TR-013: open again in this round
  - `testing-review.md` TR-013: still open after the fixes to round 5, and deferred unchanged
  - `testing-review.md` TR-013: now fixed
  - `contracts/removal-output.md`: now has a row for these heads, whose second line is only "The removal goes ahead."
- Finding: C15 checks the rows of the contract, and C40 checks only the list.
- Why it matters: The usual second line would tell the user that Git will delete commits this clone doesn't have.
- Suggested response: Fixed. C15 checks each row of the contract, so it covers the line and the missing sentence.
- Corroborated by: testing review

### PR-019: `wfctl store state` can still push an unprotected bundle

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-018`: "Neither wfctl's own store, nor the removal" may stage a bundle
  - `docs/architecture/review-commits-kept-in-bundle.md §Must keep catching` I1: wfctl's own store command staging a bundle, `wfctl store state`
  - `plan.md §The hook`: only `_store_state_at_removal` calls `protect_bundles`
  - `wfctl/cli.py`, `store_state_cmd`: calls `store_state` directly, and `wfctl/session/_state_store.py`, `_commit`, then runs `git add -A`
  - `plan.md §Protecting bundles before the state store`: the warning tells the user to run `wfctl store state`, and the plan says "the next store sends it"
  - Checked with Git 2.43.0 in a throwaway repository: with no ignore file, `git add -A` staged `heads.bundle`
  - `plan.md §Protecting bundles before the state store`: `store_state_cmd` now stores through `_store_state_if_private`, and exits 1 on a no
  - `test-plan.md §Cases` C41 and C42: cover both cases the earlier response asked for
- Finding: The plan protects the store inside a removal, but not the command that runs the same store. If the ignore file is missing, `wfctl store state` commits the bundle and pushes it. This includes the case where a removal has just skipped the store because it couldn't protect the bundle.
- Why it matters: The removal's warning names this command as the next step. A user who runs it without fixing the ignore file uploads the file the warning was about, and a pushed credential can't be taken back. I8 accepts a later sync because "wfctl isn't running, so it can't put the file back". Here wfctl is running.
- Suggested response: Fixed. The command goes through the same gate as the removal. `cli.py` holds the only two calls to `store_state` in `wfctl/`, and the gate covers both.
- Corroborated by: requirements and traceability, security and reliability
- Repeats: PR-010 (an unprotected bundle reaches a remote)

### PR-020: The store still runs when Git can't answer and the bundle is another branch's

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Protecting bundles before the state store` item 4: if Git can't answer, the store is skipped only when "this branch has a bundle folder"
  - `plan.md §The hook`: an exception from `protect_bundles` follows the same rule
  - The same section, item 1: the check covers other branches' bundles, "since the store stages the whole repository"
  - `plan.md §Git calls`: the check has a limit of 10 seconds
  - `wfctl/_spec_store.py`, `Git.__call__`, and `wfctl/session/_state_store.py`, `_commit`: `git add -A` runs with no limit
  - `spec.md §FR-018`: the removal may not stage a bundle, whichever branch it belongs to
  - `plan.md §Protecting bundles before the state store` item 5: a Git error, a timeout, or an exception is a no, whichever branch the bundle belongs to
  - The same section: a second warning says wfctl couldn't confirm it
  - `test-plan.md §Cases` C43: covers another branch's bundle
- Finding: If the check times out or fails, and only another branch has a bundle, the plan runs the store without knowing whether that bundle is ignored. The check can time out where `git add -A` finishes, since only the check has a limit.
- Why it matters: If that branch's ignore file is missing, the removal pushes its bundle. It needs both failures at once, so it's less likely than PR-019, but the upload can't be undone either. The plan already accepts a skipped store as the cheaper outcome.
- Suggested response: Fixed. If a bundle exists and Git can't answer, wfctl doesn't store.
- Corroborated by: requirements and traceability, security and reliability; raised as item 5 under the testing review's Disagreements
- Repeats: PR-010 (an unprotected bundle reaches a remote)

### PR-021: `spec.md` doesn't state the exception to FR-016

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-016`: everything the removal saves today is still saved, "whatever happens here"
  - `spec.md §SC-004`: no failure in this feature loses anything the removal saves today
  - `plan.md §Protecting bundles before the state store`: FR-018 wins, and the store is skipped
  - `plan.md §Text this plan replaces` item 3: the first task adds the exception to FR-016, and nothing says the same for SC-004
  - `docs/architecture/state-commit-needs-own-repo.md §Context`: state that wasn't pushed is lost if a codespace is deleted right after cleanup
  - `plan.md §Text this plan replaces` item 3: now names FR-016 and SC-004
  - `spec.md §FR-016` and `§SC-004`: both now state an exception for the state store
- Finding: The plan now states the exception, says the files aren't sent until the next store, and has the first task add it to FR-016. SC-004 makes the same promise and isn't on the list.
- Why it matters: A later check against SC-004 would still report the skipped store as a defect. The plan is clear enough to build from, so nothing has to be guessed.
- Suggested response: Fixed. The update is made. PR-061 covers one refusal the new wording leaves out.
- Corroborated by: raised as item 3 under the testing review's Disagreements

### PR-022: Other planning text still describes the earlier plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md §Reasons` and `§States`: no `bundle-elsewhere`, and `missing` still covers the head `plan.md §The steps` step 5 now calls `not-kept`
  - `contracts/removal-output.md`: no row for `bundle-elsewhere` or for the skipped store
  - `research.md §R4` and `§R8`: the old bundle is fetched, and one 60-second limit covers every Git call
  - `plan.md §Text this plan replaces`: lists all of these, says the plan is right where they differ, and gives the update to "the first task"
  - `plan.md §Order of work`: item 1 is the module's tests and code, and no item names the update
  - `plan.md §Constitution Check` and `§Source Code`: the case IDs and the export count are now correct
  - `plan.md §Order of work` item 0: now names the update
  - `plan.md §Text this plan replaces` item 1: now says the `missing` row leaves those heads out
  - `data-model.md §States` and `§Reasons`, `contracts/removal-output.md`, and `research.md §R4` and `§R8`: all now match the plan, so the plan dropped `§Text this plan replaces` and its task
- Finding: The plan covers the mismatch with one rule and one task, but that task isn't in the order of work. The list also doesn't say that the `missing` row in `data-model.md` changes.
- Why it matters: `tasks.md` is built from the order of work, so the update can be left out. C15 tests each row of the contract, so it would then miss the new lines.
- Suggested response: Fixed. The updates are made.
- Corroborated by: raised in part as item 4 under the testing review's Disagreements

### PR-023: The accepted design record still describes the earlier build steps

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/design/1121-bundle-built-in-scratch-repo.md §Decision`: wfctl "fetches" the old bundle, writes the new one "beside the old one", and replaces it once `git bundle verify` accepts it
  - `plan.md §The steps` steps 4, 8, and 9: wfctl uses `git bundle unbundle` for both reads, and writes the new bundle inside the temporary repository
  - `plan.md §Text this plan replaces` item 4: names the steps that change, the `amended` line, and the maintainer's answer
  - `docs/architecture/design/1121-bundle-built-in-scratch-repo.md`: already corrected, and unchanged since the last round
- Finding: The plan keeps the record's decision, which is to build in a temporary repository, but changes three of its steps. It explains why and doesn't say the record needs an update.
- Why it matters: Someone who follows the record gets back the two defects PR-012 and PR-013 describe: a lock in the bundle's folder, and a check that accepts damaged data.
- Suggested response: Fixed. The record is corrected, so the plan no longer lists it.
- Corroborated by: architecture and boundaries

### PR-024: TR-014, no case fails while the new bundle replaces an old one

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-014
  - `test-plan.md §Obligations` O9, `§Cases` C8, C9, and C34: all three fail before the replacement starts
  - `test-plan.md §Cases` C13: its "can't write" case names no old bundle and shows no O9
  - `plan.md §The steps` step 9: copies to a unique name, then moves it with `os.replace`
  - `testing-review.md` TR-014: now fixed
  - `test-plan.md §Obligations` O9 and `§Cases` C47: the copy fails partway, and the move fails, with an old bundle in place
- Finding: The plan has the right steps, and no case shows that the code follows them.
- Why it matters: Code that copies the checked bundle straight over `heads.bundle` passes every case. If the disk fills partway, the only copy of a pruned commit is lost (FR-005, FR-006).
- Suggested response: Fixed. TR-014 is fixed.
- Corroborated by: testing review

### PR-025: TR-015, C44 has no head that makes wfctl read the damaged list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-015
  - `test-plan.md §Obligations` O49, `§Cases` C44
  - `plan.md §The steps` step 5: uses the earlier list only when "neither the clone nor the old bundle has a head"
  - `testing-review.md` TR-015: now fixed
  - `test-plan.md §Cases` C44: one head is gone everywhere, and `{"heads": [1]}` is a third shape
- Finding: C44 doesn't include a missing head, so code that reads the list only when it needs it never reads the damaged one. No shape in C44 is damaged inside `heads`.
- Why it matters: The test can pass without testing anything. With a missing head, the same code could raise an error, and the hook would then keep none of the heads the clone still has.
- Suggested response: Fixed. TR-015 is fixed. PR-037 covers the narrower gap left in C44.
- Corroborated by: testing review
- Repeats: PR-017 (a damaged list goes untested)

### PR-026: TR-016, no case covers a folder the check can't search

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-016
  - `test-plan.md §Cases` C43
  - `plan.md §Protecting bundles before the state store` item 5: a folder that can't be searched is a no
  - `testing-review.md` TR-016: now fixed
  - `plan.md §Protecting bundles before the state store` item 2: an unreadable folder is passed over, and no longer counts as a no
- Finding: C43 covers a Git failure, a timeout, and an exception, but not this.
- Why it matters: Python's `os.walk` skips a folder it can't read without an error, so the store would run. Nothing is uploaded, since `git add -A` skips that folder too.
- Suggested response: Fixed. The plan dropped the outcome this finding asked a case for. PR-036 covers the new one.
- Corroborated by: testing review

### PR-027: TR-017, no case checks which skipped-store warning prints

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-017
  - `test-plan.md §Obligations` O41 and O47, `§Cases` C37, C42, and C43
  - `plan.md §Protecting bundles before the state store`: two warnings, and three reasons with none for an unexpected exception
  - `testing-review.md` TR-017: open again. The third reason is now `an unexpected error`, and no case names any of the three
  - `testing-review.md` TR-017: now fixed
  - `plan.md §Keeping bundles out of the state store`: replaces the two warnings. C35, C49, C50, C51, and C53 each say what their warning names
- Finding: The cases say only that a line prints.
- Why it matters: Code that prints "Git would upload" after a timeout would claim something Git never said.
- Suggested response: Fixed. The two warnings this finding compared are gone, and the new cases check the path or the reason. PR-044 covers the exit codes.
- Corroborated by: testing review

### PR-028: TR-018, no case leaves a partial bundle copy unprotected

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-018
  - `test-plan.md §Cases` C35 and C41: use only a finished `heads.bundle`
  - `plan.md §Failure and recovery`: a killed hook can leave a partial copy under a unique name
  - `testing-review.md` TR-018: open again, and C41 is unchanged
  - `testing-review.md` TR-018: now fixed
  - `test-plan.md §Cases` C36: leaves another branch's `heads.bundle.ab12` unprotected, and `plan.md §The module` has `is_review_bundle` match a partial copy
- Finding: No case shows that the gate finds `heads.bundle.<random>`.
- Why it matters: Code that searches only for `heads.bundle` passes every case and can push a partial copy. It needs a killed removal and a deleted ignore file.
- Suggested response: Fixed. C36 covers the partial copy.
- Corroborated by: testing review

### PR-029: The gate reads an empty list as a yes, and the list can be empty for another reason

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Protecting bundles before the state store` item 4: "The answer is yes only if Git succeeds and lists none"
  - The same item: the command finds bundles through a pathspec with `glob` magic
  - `plan.md §Git calls`: the helper drops "an inherited `GIT_DIR` and the variables like it". `_GIT_LOCATION_VARS` in `wfctl/core/_paths.py` has no pathspec variable, and `_git_in` in `wfctl/session/_state_store.py` drops only those
  - Checked with Git 2.43.0 in a throwaway repository, with a folder at the `.gitignore` path and `GIT_LITERAL_PATHSPECS=1`: the gate's command exited 0 and listed nothing, and `git add -A` took `heads.bundle`
  - `plan.md §Reassessment` PR-010: "it stores only on a confirmed yes"
  - `plan.md §Protecting bundles before the state store` item 4: Git now has to name each bundle the search found as ignored or tracked
  - `plan.md §Git calls`: the helper drops the pathspec variables
  - `test-plan.md §Cases` C42: runs again with `GIT_LITERAL_PATHSPECS=1`
  - Checked again with Git 2.43.0: for an unprotected bundle, `git ls-files` and `git check-ignore` both printed nothing, which is now a no. With the variable set, `git check-ignore` exited 128, which is also a no
- Finding: With `GIT_LITERAL_PATHSPECS` set, Git treats the pattern as a file name, matches nothing, and succeeds. The gate already knows from its own search that a bundle is there, but it doesn't check that Git's answer covers that bundle.
- Why it matters: If the ignore file also can't be written, the store pushes the bundle, and that can't be undone. Git sets this variable for the hooks and aliases it runs under `--literal-pathspecs`. This is graded MAJOR and not BLOCKER because it needs both conditions at once, and the first is rare. It's the one case found where a sync the threat model says to catch (I1, I2) still gets through.
- Suggested response: Fixed. An empty answer from Git is now a no. PR-033 covers the step before it, where the gate finds the repository.
- Corroborated by: adversarial implementation and verification, security and reliability
- Repeats: PR-020 (an unprotected bundle reaches a remote)

### PR-030: The gate also runs on repositories the store never commits to

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Protecting bundles before the state store` items 1 and 2: if the state folder is in any repository, wfctl searches all of "the repository's folders"
  - The same section, item 2: "A user with no bundles sees no change"
  - `docs/architecture/state-commit-needs-own-repo.md §Consequences` 2: a state dir inside a repository wfctl doesn't own "prints one line and exits 0". Its example is a dotfiles repository at `$HOME`
  - `wfctl/session/_state_store.py`, `store_state` and `_start_folder`: the store stops at `foreign_repo` before it stages anything, and the rule that decides this is private to the module
  - `plan.md §Git calls`: the 10-second limit covers only the Git call, not the search
  - `plan.md` item 5: a folder that can't be searched is a no. With Git 2.43.0, `git add -A` skipped an unreadable folder and exited 0, so the store works there today
  - `plan.md §Protecting bundles before the state store` item 1: wfctl searches nothing unless a folder the store may commit in is the top of a repository
  - The same section, item 2: an unreadable folder is passed over
  - `test-plan.md §Cases` C46: covers a state folder inside a larger repository
- Finding: If the state dir sits in a dotfiles repository, the gate searches the user's entire home folder with no time limit. One unreadable folder anywhere in it, or one bundle it can't protect, replaces today's line and exit 0 with a warning about an upload that couldn't happen, and `wfctl store state` exits 1. In wfctl's own repository, one unreadable folder stops every store for a user with no bundles, and the warning doesn't name the folder. The plan also doesn't say how `cli.py` finds the store's start folder, since it can't edit the module that holds the rule.
- Why it matters: This breaks O48 and the accepted record's consequence, and it can make each removal wait on a search of `$HOME`. An implementer who follows the steps as written gets this result.
- Suggested response: Fixed. The search now stays inside the repository the store commits in, so it can't walk `$HOME` or another project. PR-034 covers the gap in C46, PR-035 covers the missing time limit, and PR-033 covers how the gate finds the repository.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-031: A tracked bundle isn't always one someone added on purpose

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Protecting bundles before the state store`, last paragraph: a tracked bundle was added "on purpose", which is I5
  - `docs/architecture/review-commits-kept-in-bundle.md §Accepts` I8: a user's `git add --all` runs after the ignore file is deleted
  - Checked with Git 2.43.0: a plain `git add -A` with no ignore file staged the bundle. After the ignore file was restored, the gate's command listed nothing, and the bundle was still staged for the next commit
  - `plan.md §Protecting bundles before the state store`, last paragraph: now names I5 and I8, and says a sync may have taken the bundle
- Finding: If the user's own sync staged or committed the bundle but didn't push it, the gate says yes and wfctl's next store pushes it.
- Why it matters: The upload is wfctl's, though the staging happened in a case the maintainer accepted. That's why this is MINOR. The plan's reason is still wrong for it.
- Suggested response: Fixed. The plan gives the right reason for both cases.
- Corroborated by: security and reliability
- Repeats: PR-020 (an unprotected bundle reaches a remote)

### PR-032: The test that guards the gate reads only `cli.py`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C45: `_store_state_if_private` holds the only call to `store_state` "in `cli.py`"
  - `plan.md §Reassessment` PR-010 item 4: "a third caller would reopen the gap"
  - `wfctl/session/__init__.py`: exports `store_state` to every module
  - `test-plan.md §Cases` C45 and `plan.md §Protecting bundles before the state store`: now cover all of `wfctl/`
  - `wfctl/cli.py`: still holds the only two calls to `store_state`
- Finding: The gate is in front of the store and not inside it, so it depends on every caller using it. C45 wouldn't see a call from another module.
- Why it matters: Today `cli.py` has the only two calls, so nothing is open now. A later call from a hook module would skip the gate with every test passing.
- Suggested response: Fixed. C45 now sees a call from any module.
- Corroborated by: architecture and boundaries

### PR-033: TR-019, nothing shows that the gate finds the repository the store commits in

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-019
  - `test-plan.md §Cases` C35, C36, C37, C41, and C42: use a plain folder path and no inherited `GIT_DIR`. C43 fails "the check's Git call" and doesn't say which one. The P4 row in `§Failure families` names only C11
  - `plan.md §Protecting bundles before the state store` item 1: if no folder "is the top of a repository, the answer is yes". The plan doesn't say how wfctl checks this, or how it compares the two paths
  - The same section, item 5: "a Git error" is a no. A plain state folder also makes the lookup exit 128, so the plan has to say which failures mean there's no repository
  - `plan.md §The module`: `protect_bundles(state_dir)` takes one folder, while item 1 can need two
  - `wfctl/session/_state_store.py`, `_start_folder`, `_allowed`, and `store_state`: the store picks one start folder, drops `GIT_DIR`, compares resolved paths, and treats only "not a git repository" as no repository. These helpers are private to the module, so the gate needs its own copy of the rule
  - Checked with Git 2.43.0 in throwaway repositories: from a symlink to the state folder, `git rev-parse --show-toplevel` printed the real path, not the symlink's. With `GIT_DIR` set to another clone, it named the branch's folder as the top from inside that folder
  - `testing-review.md` TR-019: now fixed
  - `plan.md §Keeping bundles out of the state store`: the checks are inside `store_state`, on the repository it already found
  - `wfctl/session/_state_store.py`, `store_state`: `_commit` and `_send` run only after `_allowed`, on one runner that drops `GIT_DIR`
  - `test-plan.md §Cases` C36: runs with `GIT_DIR` set and through a symlink
- Finding: The gate and the store each work out which repository is involved. If the gate gets a different answer, or treats a failed lookup as no repository, it says yes without searching, and the store then runs `git add -A`.
- Why it matters: If an ignore file is also missing, the store uploads that bundle. This is the sync I1 and I2 say has to be caught, and a pushed credential can't be taken back. Code that does this passes every case. It stays MAJOR, the testing review's grade. The plan already drops `GIT_DIR` and counts a Git error as a no, the normal path is covered, and an upload also needs a missing ignore file.
- Suggested response: Fixed. There's no second lookup left that could find another repository.
- Corroborated by: testing review, architecture and boundaries, security and reliability
- Repeats: PR-031 (an unprotected bundle reaches a remote)

### PR-034: TR-020, C46 passes even if the gate searches a repository wfctl doesn't own

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-020
  - `test-plan.md §Obligations` O48, `§Cases` C46: checks only that "the output and exit code match today's"
  - `plan.md §Protecting bundles before the state store` items 1 and 3: wfctl searches nothing there, and it writes an ignore file beside each bundle it finds
  - Checked with Git 2.43.0: writing that file made `git check-ignore` list the bundle, so the gate would say yes and today's line would print
  - `testing-review.md` TR-020: now fixed
  - `wfctl/session/_state_store.py`, `store_state`: returns `foreign_repo` before `_commit`, so the new checks never run there
  - `test-plan.md §Cases` C46: now checks that no file, index entry, or commit in the larger repository changes
- Finding: The plan is right, but its only case for this layout doesn't check that the search was skipped.
- Why it matters: Code that searches all of a dotfiles repository at `$HOME` passes C46. Each removal could then wait on a search of the home folder, and wfctl would write an ignore file into a project it doesn't own. The plan made this change to prevent that.
- Suggested response: Fixed. Nothing searches folders, and C46 checks the larger repository itself.
- Corroborated by: testing review
- Repeats: PR-030 (the gate acts outside the store's repository)

### PR-035: TR-021, the gate's folder search has no time limit

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-021, which leaves the choice to the maintainer
  - `plan.md §Git calls`: the 10 seconds cover only the Git calls in `protect_bundles`
  - `spec.md §FR-014`: a step that passes its time limit is a failure, and no source sets a limit for this step
  - `test-plan.md §Cases` C43: covers a Git timeout and not a slow search
  - `testing-review.md` TR-021: now fixed
  - `plan.md §Keeping bundles out of the state store`: has no folder search
- Finding: The search is now limited to one repository, but not in time.
- Why it matters: On a very large or stalled state folder, the search could delay the removal.
- Suggested response: Fixed. The search is gone, so it needs no limit.
- Corroborated by: testing review
- Repeats: PR-030 (the gate acts outside the store's repository)

### PR-036: TR-022, no case has a folder the search can't read

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-022
  - `plan.md §Protecting bundles before the state store` item 2: an unreadable folder "is passed over"
  - `test-plan.md §Cases` C43: has no unreadable folder
  - `testing-review.md` TR-022: now fixed
  - `plan.md §Keeping bundles out of the state store`: reads only what Git staged
- Finding: The plan changed this outcome, and no case shows the new one.
- Why it matters: Code that stops on such a folder would skip the store for a user with no bundles.
- Suggested response: Fixed. No search is left that could stop on an unreadable folder.
- Corroborated by: testing review
- Repeats: PR-026 (an unreadable folder goes untested)

### PR-037: TR-023, no case has a list wfctl can't read as text

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-023
  - `plan.md §The steps` step 5: "A list that can't be read" counts as no list
  - `test-plan.md §Cases` C44 and C32: every shape in C44 is readable text, and C32 doesn't say that a head is missing
  - `testing-review.md` TR-023: still open after the fixes to round 5, and deferred unchanged
  - `testing-review.md` TR-023: still open after the edits to round 6, and the case is unchanged
  - `testing-review.md` TR-023: still open after the bundle moved to the private folder, and deferred unchanged
- Finding: C44 covers a list with the wrong contents, and not one that fails to open or decode.
- Why it matters: Code that handles only invalid JSON would raise an error on such a list, and the removal would keep none of the heads.
- Suggested response: Add a list with bytes that aren't UTF-8 to C44, and one missing head to C32. This can wait because it needs outside damage and a missing head together. The old bundle stays as it is, a warning prints, and Git keeps the new commits for about two weeks.
- Corroborated by: testing review
- Repeats: PR-025 (a damaged list goes untested)

### PR-038: The plan doesn't say that `git check-ignore` exits 1 for a normal answer

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Protecting bundles before the state store` item 4: yes "only if both calls succeed"
  - The same section: a tracked bundle "doesn't stop the store", and a bundle Git would upload gets the first warning
  - `research.md §R6`: `git check-ignore` exits 1 for a tracked file
  - Checked with Git 2.43.0: it exited 1 with no output when the only bundle was tracked, and again when the only bundle was unprotected. It exited 128 for an error
  - `plan.md §Keeping bundles out of the state store`: makes no `git check-ignore` call. The call in step 7 of `§The steps` runs only before a new bundle, where both a tracked path and an unignored one mean no bundle is written
- Finding: Exit 1 means that none of the paths is ignored. If wfctl counts it as a failure, one tracked bundle stops every store, and an unprotected one prints "Git failed" instead of its path.
- Why it matters: Both results contradict the plan's own text.
- Suggested response: Fixed. The call this finding was about is gone from the store.
- Corroborated by: adversarial implementation and verification

### PR-039: The docs step leaves out the change to `wfctl store state`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Docs and release note` item 1: names a new section and the `hook` row
  - `plan.md §Protecting bundles before the state store`: `wfctl store state` can now skip the store and exit 1
  - `docs/reference.md`, the `store state` row: says when the command stores, and nothing about review bundles
  - `plan.md §Docs and release note` item 1: now names the `store state` row
- Finding: The command gets a new refusal, and the plan doesn't update the row that describes it.
- Why it matters: A user whose sync starts failing won't find the reason in the reference.
- Suggested response: Fixed. The row will say when the command leaves a bundle out or refuses.
- Corroborated by: requirements and traceability

### PR-040: TR-024, a rebase can delete a tracked bundle, and no case shows it

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-024
  - `test-plan.md §Obligations` O52: a store "never replaces or deletes a bundle on disk"
  - `test-plan.md §Cases` C53: covers a different upstream bundle and a changed one, not a deleted one
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": stops only if "a bundle on disk differs from one Git tracks"
  - Checked with Git 2.43.0: this machine tracked an unchanged bundle, and the upstream had deleted it. The plan's `git diff` listed the bundle, the rebase exited 0, and the file was gone from disk
  - `testing-review.md` TR-024: now fixed
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": stops if the list "names a bundle that's on disk", and names the deleted case
  - `test-plan.md §Cases` C53: now has a tracked bundle the upstream deleted
- Finding: The plan's command finds this case, but its rule doesn't clearly include it, because the bundle matches the copy this machine tracks. No case covers it.
- Why it matters: Code that follows the sentence, or looks only for changed files, passes C53 and deletes the bundle. This happens on every other machine when someone commits a bundle by mistake and then deletes it on one. Nothing is uploaded, and the committed copy stays in the history.
- Suggested response: Fixed. TR-024 is fixed, and the rule no longer depends on how the bundle differs.
- Corroborated by: testing review, adversarial implementation and verification

### PR-041: TR-025, C50 doesn't say that the upstream has moved

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-025
  - `test-plan.md §Cases` C50: "the commit keeps its id"
  - `wfctl/session/_state_store.py`, `_send`: rebases only when the upstream has moved
  - `testing-review.md` TR-025: now fixed
  - `test-plan.md §Cases` C50: "The upstream has moved, so a rebase is due"
- Finding: Without a moved upstream, the id can't change, so the check shows nothing.
- Why it matters: Code that checks only after the rebase passes, and could rewrite the user's commits.
- Suggested response: Fixed. TR-025 is fixed. PR-054 covers the gap this wording opened.
- Corroborated by: testing review

### PR-042: TR-026, no case has a bundle as the only change

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-026
  - `test-plan.md §Cases` C35, C37, C41, and C48: each has other files to commit
  - `wfctl/session/_state_store.py`, `_commit`: counts the staged files, then commits
  - `testing-review.md` TR-026: now fixed
  - `test-plan.md §Cases` C41: "exits 0 again when the bundle is the only change"
  - `plan.md §Keeping bundles out of the state store`: says the exit code doesn't change when there's nothing left to commit
- Finding: If wfctl counts the files before it unstages the bundle, `git commit` has nothing to commit and fails.
- Why it matters: An ordinary store would report a failed commit and exit 1, and earlier commits would wait.
- Suggested response: Fixed. TR-026 is fixed.
- Corroborated by: testing review

### PR-043: TR-027, C52 doesn't cover one push address that differs from the fetch address

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-027
  - `test-plan.md §Cases` C52: "a second push address"
  - `plan.md §Keeping bundles out of the state store`, "Before the push" item 2: covers any push address that isn't the fetch address
  - `testing-review.md` TR-027: now fixed
  - `test-plan.md §Cases` C52: covers one push address that isn't the fetch address
- Finding: Code that only counts the push addresses passes C52.
- Why it matters: It could send an old bundle to a single different address.
- Suggested response: Fixed. TR-027 is fixed.
- Corroborated by: testing review

### PR-044: TR-028, C50, C51, and C53 don't give the exit codes of a refusal

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-028
  - `plan.md §Keeping bundles out of the state store`: a refusal exits 1, and a removal still exits 0
  - `wfctl/session/_state_store.py`, `FAILED`: an outcome that isn't in this set exits 0
  - `testing-review.md` TR-028: now fixed
  - `test-plan.md §Cases` C50, C51, and C53: each now gives the exit codes
- Finding: Only C49 names the exit codes. Each new outcome has to be added to `FAILED`.
- Why it matters: If one is left out, a script takes the state as stored.
- Suggested response: Fixed. TR-028 is fixed. PR-056 covers a missing reference in C53.
- Corroborated by: testing review

### PR-045: TR-029, no case says that the state folder is itself the repository

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-029
  - `plan.md §The module`: gives only `<branch>/kept-review-heads/heads.bundle` as an example
  - `wfctl/session/_state_store.py`, `_start_folder`: allows a repository whose top is the state folder, where the path is `kept-review-heads/heads.bundle`
  - Checked with Git 2.43.0: both listing commands printed that path with nothing in front
  - `testing-review.md` TR-029: now fixed
  - `test-plan.md §Cases` C35: runs with the state folder as the top folder, and again with it further down
- Finding: A path rule that needs a folder in front passes every case that names its layout.
- Why it matters: It would miss the bundle and upload it if the ignore file is also missing.
- Suggested response: Fixed. TR-029 is fixed. The example in the plan still shows one layout, but C35 fails if code handles only that one.
- Corroborated by: testing review
- Repeats: PR-028 (a bundle path goes untested)

### PR-046: TR-030, no case has the comparison before a rebase fail

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-030
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": doesn't say what happens if `git diff` fails, and none of the five warnings fits
  - `test-plan.md §Cases` C51: only the list of unpushed commits fails
  - `testing-review.md` TR-030: now fixed
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": a failed comparison stops the rebase and the push. The last warning now says wfctl "couldn't check for review bundles"
  - `test-plan.md §Cases` C53: has a run with the comparison failing
- Finding: A failed comparison prints no paths, which looks the same as no bundle at risk.
- Why it matters: The rebase could then replace this machine's ignored bundle.
- Suggested response: Fixed. TR-030 is fixed.
- Corroborated by: testing review, adversarial implementation and verification
- Repeats: PR-015 (a failed check goes untested)

### PR-047: The PR-030 family now has three fixed findings and no reassessment

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - This report: PR-034 and PR-035 both repeat PR-030, and all three are now fixed
  - `plan.md §Reassessment`: has subsections for PR-010 and PR-033, and none for PR-030
  - The `plan-review` method, step 6: a family with three fixed findings needs its own subsection, and a missing one is a MAJOR finding
  - `plan.md §Reassessment`: now has `### PR-030` with the five answers and a choice of redesign, and it names all three findings
- Finding: The family is about the check acting outside the store's repository, or without a limit. The subsection for PR-033 says PR-034 and PR-035 no longer apply, but nothing is recorded under the family's own ID, and PR-030 isn't named.
- Why it matters: The design itself isn't in doubt: the new checks run only after the store has accepted the repository. The gap is in the record, and the rule gives it this priority whatever its size.
- Suggested response: Fixed. The family's record is complete.
- Corroborated by: single reviewer

### PR-048: Two other planning files still describe the earlier store

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-018`: wfctl's own store may not "stage a bundle"
  - `plan.md §Keeping bundles out of the state store`: runs `git add -A`, then unstages each bundle
  - `design.md`: "The store itself doesn't change", and "`_state_store.py` and `_paths.py` don't change"
  - `plan.md §Text this plan replaces`: lists neither one
  - `plan.md §Text this plan replaces` item 5: now names both files and what each will say
  - `spec.md §FR-018`: now says the store doesn't "commit or push a bundle"
  - `design.md §Boundaries and Ownership`: now says the store gets two checks
- Finding: If an ignore file is missing, a bundle is staged for a moment. The plan keeps it out of every commit and push, which is what the issue's criterion asks, but FR-018 uses the stricter word.
- Why it matters: A later check against FR-018 or `design.md` would report the store as a defect.
- Suggested response: Fixed. Both files are updated.
- Corroborated by: requirements and traceability; raised as item 6 under the testing review's Disagreements
- Repeats: PR-022 (other planning text describes the earlier plan)

### PR-049: The threat model says it doesn't stop a bundle added on purpose, and I9 says it does

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/review-commits-kept-in-bundle.md §Defends against`: "It doesn't stop someone who adds the bundle on purpose"
  - The same record, I9: catches `git add --force kept-review-heads`
  - The same record, I5: now accepts only a push the user makes, or a copy under another name
  - `docs/architecture/review-commits-kept-in-bundle.md §Defends against`, commit 0b7f6c4c: now "someone who pushes the bundle on purpose without wfctl"
  - The same record: still `proposed`, so this edit needs no amendment. I5 still covers a copy under another name
- Finding: The revision added I9 and narrowed I5, and left this sentence as it was.
- Why it matters: Someone could take the sentence as a reason to let a force-added bundle through.
- Suggested response: Fixed. The sentence, I5, I9, and Consequences 9 now agree.
- Corroborated by: architecture and boundaries, security and reliability

### PR-050: An upstream file at the bundle's folder path deletes the bundle

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": "A bundle nobody tracks isn't in that list, so the usual rebase goes ahead"
  - `test-plan.md §Obligations` O52: a store never deletes a bundle on disk
  - Checked with Git 2.43.0: the upstream added a file, and again a symlink, at `br/kept-review-heads`. The plan's `git diff` listed `br/kept-review-heads` and not the bundle. The rebase exited 0, and this machine's ignored bundle was gone. A file at `br` did the same
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": also stops if the list names "a file where one of its folders is"
  - `test-plan.md §Cases` C53: has an upstream file at the path of the bundle's folder
- Finding: The comparison looks for the bundle's own path, so it misses a file that replaces one of the folders above it.
- Why it matters: The deleted bundle was never committed, so Git can't bring it back.
- Suggested response: Fixed. PR-059 covers the opposite case, a folder at the bundle's own path.
- Corroborated by: adversarial implementation and verification

### PR-051: A file name that isn't UTF-8 can stop a store that has no bundle

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `wfctl/_spec_store.py`, `Git.__call__`: runs Git with `text=True`, which decodes strictly
  - `wfctl/session/_state_store.py`, `_send`: reads no file names from the unpushed commits today
  - `plan.md §Keeping bundles out of the state store`: now lists those names with `-z`
  - Checked with Git 2.43.0 and Python 3: the plan's `git log` printed the raw byte `0xff`, and reading it with `text=True` raised `UnicodeDecodeError`
  - `plan.md §Keeping bundles out of the state store`: `_outgoing_files` "reads names that aren't UTF-8 without an error"
- Finding: If the user's own script committed such a file, today's store pushes it. The new listing raises an error that isn't a Git failure, so the plan's rule for a failed list doesn't clearly cover it.
- Why it matters: `wfctl store state` would end in a traceback and push nothing until another program pushes that commit. The removal hook catches the error and goes on.
- Suggested response: Fixed. The listing of unpushed commits is covered. PR-055 covers its test, and PR-058 covers the other listing.
- Corroborated by: adversarial implementation and verification

### PR-052: A common Git setting can stop every store after a bundle is upstream

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`, "Before the push" item 2: reads the whole history if the push address isn't the fetch address
  - The same section: "A bundle the upstream already has doesn't stop the store"
  - `test-plan.md §Obligations` O42: says the same
  - Checked with Git 2.43.0: with `url.<ssh>.pushInsteadOf` set, `git remote get-url` gave the HTTPS address and `--push --all` gave the SSH one, for the same repository
  - `plan.md §Keeping bundles out of the state store`, "Before the push" item 2: now states the exception, the setting that causes it, and why it's accepted
  - The same section: the warning now says "the push could send a review bundle in <commit>", which is true in this case
- Finding: With that setting, the two addresses never match, so a bundle already on the upstream stops every later push. The warning then blames "an unpushed commit", which isn't true here.
- Why it matters: Ordinary state stops syncing, and the advice to take the file out of the commit means rewriting history that's already on the remote.
- Suggested response: Fixed. The exception is stated with its reason, and the warning no longer blames an unpushed commit.
- Corroborated by: security and reliability, adversarial implementation and verification

### PR-053: The shared listing helper doesn't return what #1175 needs

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`: `_outgoing_files(run, upstream, commit)` is a helper "which #1175 also uses", and its command prints only file names
  - #1175's `plan.md §Unpushed commits`, as read on 2026-12-15: uses `--name-status`, and in a pinned state folder its warning names the commit that holds each report
  - The same plan: doesn't mention the helper, #1121, or bundles
  - `plan.md §Keeping bundles out of the state store`: the helper "returns each path with the commit that changed it, since #1175 needs both"
  - #1175's `plan.md`, as read on 2026-12-15: step 5 now says #1121 adds its own rule to the same list, and the branch that merges first adds the helper
- Finding: The names alone don't say which commit holds a file. The agreement with the #1175 session is recorded only in this plan.
- Why it matters: Whichever branch merges second has to change the helper or write another listing. If the second one drops `--no-replace-objects` or the merge option, a bundle could be missed.
- Suggested response: Fixed. Both plans now record the shared helper. PR-057 covers the command, which doesn't match yet.
- Corroborated by: architecture and boundaries

### PR-054: TR-031, no case has a committed bundle on a first push

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-031
  - `test-plan.md §Cases` C50: now says of every shape, "The upstream has moved, so a rebase is due"
  - `plan.md §Keeping bundles out of the state store`, "Before the push" item 1: reads "the commit's whole history when the upstream branch doesn't exist"
  - `wfctl/session/_state_store.py`, `_fetch_upstream`: returns an empty string when the remote has no such branch
  - Checked with Git 2.43.0: with an empty upstream, the plan's listing command on `..<commit>` printed nothing and exited 0, though the history added a bundle. On `<commit>` alone, it listed the bundle
  - `testing-review.md` TR-031: now fixed
  - `test-plan.md §Cases` C50: the first-commit shape now runs "against a remote that doesn't have the upstream branch", and the upstream has moved only for the other shapes
  - `plan.md §Keeping bundles out of the state store`, "Before the push" item 1: the range "is never built from an empty upstream"
  - Checked again with Git 2.43.0: the new listing command on `..<commit>` printed nothing and exited 0, and on `<commit>` alone it listed the bundle
- Finding: An upstream that has moved already exists, so C50 no longer covers a first push. No other case does.
- Why it matters: Code that puts the empty string into the range passes every case, and the first push then sends the bundle. A pushed credential can't be taken back. The plan states the right rule, and C50 and C52 cover pushes to an existing branch.
- Suggested response: Fixed. TR-031 is fixed, and the plan now names the trap.
- Corroborated by: testing review, security and reliability
- Repeats: PR-041 (C50's setup hides a fault)

### PR-055: TR-032, no case has an unpushed file name that isn't UTF-8

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-032
  - `plan.md §Keeping bundles out of the state store`: such a name "can't stop an ordinary store"
  - `test-plan.md §Obligations` and `§Cases`: no row for it
  - `testing-review.md` TR-032: now fixed
  - `test-plan.md §Obligations` O53 and `§Cases` C54: cover the outcome
- Finding: The plan added this outcome, and no case shows it.
- Why it matters: Code that sends the listing through the store's usual runner could stop a store that has no bundle.
- Suggested response: Fixed. TR-032 is fixed.
- Corroborated by: testing review
- Repeats: PR-051 (a file name that isn't UTF-8 stops a store)

### PR-056: TR-033, O47 lists C53, but C53 doesn't name O47

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-033
  - `test-plan.md §Obligations` O47: lists C53
  - `test-plan.md §Cases` C53: its `Shows` cell names only O52
  - `testing-review.md` TR-033: now fixed
  - `test-plan.md §Cases` C53: its `Shows` cell names O47 and O52
- Finding: The reference goes one way.
- Why it matters: Someone who writes C53 from its `Shows` cell could leave out the exit code.
- Suggested response: Fixed. TR-033 is fixed.
- Corroborated by: testing review
- Repeats: PR-044 (a refusal's exit codes go untested)

### PR-057: The listing command doesn't print the commit the helper has to return

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`: `_outgoing_files` "returns each path with the commit that changed it", and a warning names `<commit>`
  - The same section: the command has an empty `--format=`, so it prints only file names
  - Checked with Git 2.43.0: with `--format=%H` and `-z`, the output was `<sha>`, a NUL, a newline, and then the first path. Only the first path in each commit starts with that newline
  - `plan.md §Keeping bundles out of the state store`: the command now has `--format=%x00%H`, and the text says the helper removes the newline before each commit's first path
  - Checked with Git 2.43.0: for an ordinary commit and a first commit, the output is as the plan says
- Finding: The fix changed what the helper returns and left its command as it was. Adding the commit to the format also changes how the output has to be read.
- Why it matters: If the newline stays on the path, an exact match misses `kept-review-heads/heads.bundle` when it's the first file in its commit.
- Suggested response: Fixed. The command prints the commit, and the plan says how to read it. PR-060 covers the output for a merge, which the new text gets wrong.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-053 (the shared helper's contract is incomplete)

### PR-058: The comparison before a rebase still can't read a name that isn't UTF-8

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`: says only that `_outgoing_files` reads such names without an error. The `git diff` before a rebase is a separate call
  - `wfctl/_spec_store.py`, `Git.__call__`: runs Git with `text=True`, which decodes strictly
  - Checked with Git 2.43.0 and Python 3: the upstream added a file named with the byte `0xff`. The plan's `git diff` listed it, and reading that with `text=True` raised `UnicodeDecodeError`. The rebase itself exited 0
  - `plan.md §Keeping bundles out of the state store`: "This list and the `git diff` before a rebase both read names that aren't UTF-8 without an error"
  - `test-plan.md §Cases` C54: runs again where the upstream has moved and added such a file
  - Checked again with Git 2.43.0: the `git diff` printed the raw byte `0xff`, and the rebase exited 0
- Finding: The fix for PR-051 covers one of the two listings the plan adds. If the upstream has moved, the same file name still stops the store in the other one.
- Why it matters: A store that works today would end in a traceback, or refuse if the error counts as a failed comparison, though no bundle is involved.
- Suggested response: Fixed. Both listings are covered, and C54 tests each one.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-051 (a file name that isn't UTF-8 stops a store)

### PR-059: An upstream folder at the bundle's own path still deletes the bundle

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": stops for the bundle's own path, or "a file where one of its folders is"
  - `test-plan.md §Obligations` O52: a store never deletes a bundle on disk
  - Checked with Git 2.43.0: the upstream added `kept-review-heads/heads.bundle/x`. The plan's `git diff` listed that path, which is neither of the two. The rebase exited 0, and this machine's ignored bundle was gone
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": also stops for "anything under the bundle's own path"
  - `test-plan.md §Cases` C53: has "an upstream folder at the bundle's own path"
  - Checked again with Git 2.43.0: the `git diff` listed `kept-review-heads/heads.bundle/x`, which the new rule matches. With the bundle moved out, the rebase exited 0, so the warning's advice works here too
- Finding: The fix for PR-050 covers a file above the bundle, and not a folder in its place.
- Why it matters: The deleted bundle was never committed, so Git can't bring it back.
- Suggested response: Fixed. The rule and C53 cover a folder in the bundle's place.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-050 (an upstream path replaces the bundle)

### PR-060: TR-034, the plan describes the `git log` output wrongly for a merge

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-034
  - `plan.md §Keeping bundles out of the state store`: "an empty field comes before each commit's SHA", and "Git also puts one newline before each commit's first path"
  - `test-plan.md §Cases` C50: "a merge adds it" doesn't say whether the merge adds other files, and no shape has a clean merge after the commit that adds the bundle
  - Checked with Git 2.43.0: after a merge's SHA, the plan's command printed a second empty field and no newline. A reader that takes every empty field as the start of a commit missed the bundle when the merge added only that. It listed the bundle when the merge also added a file that sorts first. When a clean merge came after the commit that added the bundle, it kept the newline on the path, so the path didn't match
  - The same checks, with an empty field starting a commit only when a SHA follows it: the bundle was listed in every case
  - `testing-review.md` TR-034: now fixed
  - `plan.md §Keeping bundles outside the state repository`: this change adds no check to the store, so the `git log` listing is gone
  - `test-plan.md §Cases` C50: withdrawn
- Finding: The text added for PR-057 is right for an ordinary commit and wrong for a merge. C50 catches a helper written from it only if the merge adds nothing but the bundle, and no case covers the clean merge.
- Why it matters: The helper would miss the bundle, and the store would push it. A pushed credential can't be taken back. It takes a bundle committed by hand and then a merge of the upstream. It stays MAJOR, the testing review's grade, since O51 states the right outcome and the simplest form of C50 fails on this code.
- Suggested response: Fixed. The bundle is outside the repository the store pushes, so this plan no longer reads that output. The listing helper belongs to #1175 now.
- Corroborated by: testing review, adversarial implementation and verification, security and reliability
- Repeats: PR-057 (the shared helper's contract is incomplete)

### PR-061: The exception in FR-016 doesn't cover a refused rebase

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-016`: the one exception is when wfctl "can't confirm that a bundle stays out of a commit or a push"
  - `spec.md §SC-004`: allows only a refusal "that FR-016 lets wfctl refuse"
  - `plan.md §Keeping bundles out of the state store`, "Before a rebase": also pushes nothing when a rebase could replace or delete a bundle on disk, even if no bundle is in the push
  - The same section: says FR-018 wins over FR-016 "because a pushed credential can't be taken back", which isn't the reason for this refusal
  - `test-plan.md §Obligations` O52: traces the refusal to FR-005
  - `spec.md §FR-016` and `§SC-004`: neither has an exception now
  - `plan.md §The hook`: the store doesn't change, so this feature adds no refusal, before a rebase or anywhere else
- Finding: The new wording covers a refusal that keeps a bundle out of a commit or a push. It leaves out the one that protects the bundle on disk.
- Why it matters: A later check against FR-016 would report that refusal as a defect. The plan, the contract, and C53 all agree on the behavior, so nobody has to guess.
- Suggested response: Fixed. The refusal and the exception are both gone, so the spec and the plan agree.
- Corroborated by: requirements and traceability
- Repeats: PR-021 (`spec.md` doesn't state the exception)

### PR-062: The PR-051 family now has three fixed findings and no reassessment

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - This report: PR-055 and PR-058 both repeat PR-051, and all three are now fixed
  - `plan.md §Reassessment`: has subsections for PR-010, PR-033, and PR-030, and none for PR-051
  - The `plan-review` method, step 6: a family with three fixed findings needs its own subsection, and a missing one is a MAJOR finding
  - `plan.md §Reassessment`: now has `### PR-051`, with the five answers and a choice
- Finding: The family is about a file name that isn't UTF-8 stopping a store that has no bundle. The plan has no entry for it.
- Why it matters: The design isn't in doubt: both listings the plan adds now read such names, and C54 tests both. The gap is in the record, and the rule gives it this priority whatever its size.
- Suggested response: Fixed. The subsection is there. The listings it describes are gone too, which the note at the top of `## Reassessment` says.
- Corroborated by: single reviewer
- Repeats: PR-047 (a family has no reassessment)

### PR-063: TR-040, C64 covers only a bundle that appears during the wait

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-040
  - `test-plan.md §Obligations` O62, `§Cases` C64: the first removal pauses "after it reads that there's no bundle"
  - `plan.md §The steps` step 7: "If `heads.bundle` changed since step 4, go back to step 4 with the lock held"
  - `test-plan.md §Cases` C63 and C65: C63's removals run one after the other, and the other process in C65 never changes the bundle
- Finding: No case has an earlier bundle that another removal replaces while this one waits for the lock.
- Why it matters: Code that reads again only when a bundle has appeared passes C64, and then overwrites a commit the other removal kept. That worktree is already gone, so nothing holds the commit once Git prunes it.
- Suggested response: Add a run to C64 that starts with a bundle from an earlier removal. Afterward the bundle restores the earlier head and both new ones, and the list gives all three as kept. `plan.md` states the right rule and doesn't need to change.
- Corroborated by: testing review
- Repeats: PR-024 (replacing an existing bundle goes untested)

### PR-064: TR-041, no case pins the state folder inside the private folder after a bundle is there

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-041
  - `test-plan.md §Obligations` O55 and O57, `§Cases` C57 and C59
  - `plan.md §Failure and recovery`: "An older bundle stays as it is"
- Finding: The folder check runs only before a write. If someone later makes the project's private folder or the bundle's own folder a state repository, Git stages the bundle that's already there. `test-plan.md §Assumptions` says nothing is exposed in between, which doesn't hold for this setup.
- Why it matters: The next store could push that bundle.
- Suggested response: Add a run to C59 with the bundle there before the pin. For a pin at the bundle's own folder, match that path in the protected list, or list the setup in the threat model as accepted. This can wait because someone has to pin the state folder there on purpose and give it a remote.
- Corroborated by: testing review
- Repeats: PR-033 (an unprotected bundle reaches a remote)

### PR-065: TR-042, the completion criteria need two cases that wait for #1175

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-042
  - `test-plan.md §Completion criteria`: "Every planned case passes"
  - `test-plan.md §Assumptions`: C58 and C59 wait for #1175's code if this branch merges first
  - `plan.md §Keeping bundles outside the state repository`: "We expect this branch to merge first"
- Finding: In the expected order, the criterion can't be met. #1175's test plan promises a case like C59, and none like C58.
- Why it matters: The issue has an acceptance criterion for each case, and nobody is named to write C58.
- Suggested response: Say in the criterion that C58 and C59 are left out if this branch merges first, and ask #1175 to add C58. This can wait because this PR already has to name both as not yet shown.
- Corroborated by: testing review

### PR-066: A removal that stops before the lock can list a kept commit as missing

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §The steps`: steps 4 and 6 stop before step 7 takes the lock, and step 10 still writes the list
  - `plan.md §The steps` step 7: if the lock isn't free within 10 seconds, the list is also written without it
  - `spec.md §FR-007`: missing means "neither the clone nor a bundle has it"
  - `spec.md §Edge Cases`: two checkouts can remove the same branch name "at the same time"
  - Checked with Git 2.43.0 and a prototype of steps 5, 6, 8, and 10: checkout A read the run records and no bundle, and had nothing to keep. Checkout B then kept commit `x` and wrote its list. A then wrote its own list, which gave `x` as `missing`. The bundle on disk held `x`
  - `test-plan.md §Cases` C64: both removals have a head to keep, so it doesn't reach this
- Finding: The lock protects the bundle and not the list. A removal that takes no lock can write a list based on what it read before another removal finished.
- Why it matters: A defect analysis would read a restorable commit as lost, and no later removal may come to correct it. It's MINOR because no commit is lost, the bundle still lists the head, and it takes two overlapping removals of one branch name from two checkouts.
- Suggested response: In step 10, read the heads in `heads.bundle` again right before writing the list, and mark each one that's there as kept. Step 10 already opens that file for `needs`. The other choice is to take the lock before step 4 whenever the bundle's folder exists.
- Corroborated by: adversarial implementation and verification. The testing review raises the lock timeout as item 5 under its Disagreements, and not the stop at step 6.
- Repeats: PR-011 (a kept commit is listed as missing)

### PR-067: The folder check's Git call has no rule for inherited variables or a time limit

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Git calls`: "Every call goes through one helper in the module, except the trunk lookup"
  - `plan.md §Keeping bundles outside the state repository`: `git check-ignore` runs in `wfctl/core/_private.py`, which can't import that helper from `evidence`
  - `research.md §R8`: the 60 seconds cover only calls "through its own helper"
  - `spec.md §FR-014` and `§FR-019`
  - Checked with Git 2.43.0: a home repository tracked the bundle. With no inherited variable, the check exited 1, so wfctl refuses. With `GIT_INDEX_FILE` naming another clone's index, or with `GIT_DIR` and `GIT_WORK_TREE` both set, it exited 0, so wfctl would write. `git add --all` in the home repository then staged the changed bundle
- Finding: The plan's rule covers the module's calls, and this call moved into the shared file. Nothing says which variables it drops or how long it can take.
- Why it matters: An inherited variable can turn the refusal into a yes. A stalled call would also hold up the removal, which no listed limit stops. It's MINOR because the wrong yes needs a home repository where someone force-added the bundle, together with a removal started from a Git hook or a shell that sets those variables.
- Suggested response: Say in `plan.md` that the writer function drops the same inherited variables as the module's helper, and takes a time limit from its caller. Tell the #1175 session, since both branches use the function. One run of C62 with `GIT_INDEX_FILE` set would show it.
- Corroborated by: security and reliability, architecture and boundaries
- Repeats: PR-014 (a Git call is outside the one helper)

### PR-068: A bundle carried over from an unrelated project may no longer restore in its own project

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R6`, "Same-named checkouts": a bundle that needs no `main` commits "can be read from any clone, so its heads are carried over too"
  - `plan.md §Failure and recovery`: "Neither case loses the first checkout's bundle"
  - `spec.md §SC-001`: every kept head checks out in a fresh clone
  - Checked with Git 2.43.0: project one's bundle held a head that shares no history with its `main`, so it needed nothing. Project two read it and wrote a new bundle with both heads, which needed a commit from project two's `main`. The restore then exited 1 in a fresh clone of project one, and worked in a fresh clone of project two
  - `test-plan.md §Cases` C63: its unrelated projects cover only a first bundle the second one can't read
- Finding: The commit is still in the bundle, but project one's clones can't fetch it anymore. Project one's next removal of that branch also finds the bundle unreadable.
- Why it matters: The restore error names a commit that project one never had. It's MINOR because the commit can still be recovered through the other project's clone, and it needs two unrelated projects with the same folder name and branch name, and a reviewed commit with no history in common with `main`.
- Suggested response: Add a sentence to the failure table and the restore docs, saying that the restore then needs a clone of the other project. No change to the design is needed.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-003 | Steps 1, 2, and 5 | covered |
| FR-002 | Steps 5 to 9 | covered; PR-037 on its test |
| FR-004 | Step 6, data-model | covered |
| FR-005 | Steps 4 and 7, §Failure and recovery | covered; PR-063 on its test, PR-068 |
| FR-006 | Steps 8 and 9 | covered |
| FR-007 | Steps 5 and 10, §The list on a second machine | PR-066 |
| FR-008, FR-010 | Step 10, R5 | covered |
| FR-009 | Step 10, data-model §Reasons | covered |
| FR-011, FR-012 | contracts/removal-output.md | covered; PR-007 on its test |
| FR-013 | Step 1 | covered; PR-009 on its test |
| FR-014, FR-015 | §Git calls, §The hook, step 7 | covered; PR-067 on one call's time limit |
| FR-016 | §The hook | covered, with no exception now |
| FR-017 | Step 3, §Git calls | covered; PR-008 on its test |
| FR-018 | §Keeping bundles outside the state repository | covered; PR-064, and PR-065 on when two cases can run |
| FR-019 | §Keeping bundles outside the state repository | covered; PR-067 |
| FR-020 | Steps 3, 7, and 9 | covered |
| FR-021 | data-model §Files | covered |
| FR-022 | §Git calls | covered |
| FR-023 | §Docs and release note | covered |
| FR-024 | §Keeping bundles outside the state repository | covered |
| SC-001 | Steps 5 and 8 | covered; PR-068 |
| SC-002 | Step 10 | covered |
| SC-003 | §Keeping bundles outside the state repository | covered; PR-064 |
| SC-004 | §The hook | covered |
| SC-005 | R8, C28 | covered; the full removal is still to be timed |

## Assumptions challenged

- The state repository's top folder can be in only two places, so check 1 is enough. The store's own code accepts only the state folder and `$XDG_STATE_HOME/wfctl`, so this holds.
- Nothing protects against a bundle someone puts in the state repository until the second of the two branches merges. The plan says so, and no wfctl version puts one there. PR-065 covers what this PR can claim.
- If a bundle can't be read from one checkout, that checkout's removals of the same branch name never keep anything. The plan and the spec state this and accept it, since the alternative would risk the bundle already there.
- A removal that gives up on the lock lists its heads as not kept. Its commits stay in that clone for about two weeks, as the printed line says.
- The folder could change between the check and the write. The plan checks again right before the move, and a process running as the user is accepted in the threat model (I6).

## Conflicts with #1175

None found. Both plans put the two functions in `wfctl/core/_private.py`, check the exact folder a file goes in, and refuse in a broken repository that contains it. Both say the branch that merges first adds the functions and the second adds the bundle's path to the protected list. #1175's plan still says this branch edits `_commit` and `_send`, which is out of date. Its test plan already says this branch adds nothing to the store. PR-067 needs an answer both branches use.

## Reviewer disagreement

- The testing review's Disagreements, item 6, calls the folder check safe with an inherited `GIT_DIR`, and says it tried only that setup. This review got the same answer for `GIT_DIR` alone, and an unsafe one for two other setups (PR-067).
- None about a finding's priority.

## Strengths worth preserving

- The bundle is outside the repository wfctl pushes, so no listing, rebase, or push address has to be checked for it.
- The check reads the bundle's own folder with every link resolved, and runs before anything is created.
- An unreadable bundle is never replaced, whoever wrote it.
- The lock is released by the system when a process ends, so a killed removal doesn't block a later one.
- The removal goes ahead on every path, and the list says why a commit wasn't kept.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

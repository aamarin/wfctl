# Test plan: Keep review commits when a worktree is removed

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 68d8989162bba53377b5a4b9d28348d539f39658 |
| spec.md | 7c8b36a60d2eefa7eaecaac76823e7ee8a7d5a4a |
| plan.md | 32fbeb261738474ec7335a669fe87687858a6011 |
| research.md | aad1f6efb290e676ee3c760fb686ff890a4c9833 |
| data-model.md | 3ec1941cc701cf753d421348bb8a366f69c8f90a |
| quickstart.md | 55fe2d64bfa582d58587349a188ba422ad63b54f |
| contracts/removal-output.md | 5fb2e23b7f2272c67af9a7538e7342de450f5e00 |
| issue #1121 | 5546c40b2f0453f8b38023a6e97176312487b80e |
| docs/architecture/review-commits-kept-in-bundle.md | d2cca5e7b84163b6ba6ddd9a2ed6c92ccf732292 |
| docs/architecture/design/1121-bundle-built-in-scratch-repo.md | 6f8817cf25bc130e5772516c40a3d576621dae10 |
| docs/architecture/state-commit-needs-own-repo.md | aa49659b8bd5ca1488c9864092a98a4c3bf75c65 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what a worktree removal does, so it claims no exemption, and each new behavior commits its failing test before the code.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-002, issue criterion 1 | After a reviewed commit is dropped and the worktree is removed, the branch's private folder holds a bundle Git accepts, with that head in it | integration | planned | C1 |
| O2 | FR-002, User Story 1 scenario 2 | In a fresh clone that has none of the kept commits, each kept head checks out at its original SHA | integration | planned | C1 |
| O3 | FR-002, User Story 1 scenario 3 | A head on a pushed, unmerged branch is kept | integration | planned | C2 |
| O4 | FR-004 | With every head on `main`, or no review runs, there's no bundle and no line about one. If the branch has review runs, the list still gives each head as on `main` | integration | planned | C3, C4 |
| O5 | FR-003 | The bundle holds no commit that `main` on the remote has | integration | planned | C5 |
| O6 | FR-003 | A commit on the local `main` that was never pushed is in the bundle | integration | planned | C5 |
| O7 | FR-001 | An unfinished run's head, and the head of a group no longer configured, are kept | integration | planned | C6 |
| O8 | FR-005 | After a second removal, with the first one's commits pruned, the bundle restores both sets of heads | integration | planned | C7 |
| O9 | FR-006 | A failure while replacing a bundle, or a new bundle that lacks an expected head, leaves the old file's bytes unchanged | integration | planned | C8, C9, C34, C47 |
| O10 | FR-007, SC-002 | Each head appears in the list once, with its state | integration | planned | C10 |
| O11 | FR-007, issue criterion 2 | A missing head is listed as missing, the others are kept, and the removal exits 0 | integration | planned | C10 |
| O12 | FR-008 | The `main` commits in the list equal the ones Git requires for the bundle | integration | planned | C11 |
| O13 | User Story 2 scenario 4 | A restore without a needed commit fails and names a commit that's on the list | integration | planned | C12 |
| O14 | FR-009 | Every reason in the list is one of the fixed codes, and Git's own error text isn't in the file | integration | planned | C13 |
| O15 | FR-010 | The list holds no group name, no run number, and no full path on the machine | unit | planned | C14 |
| O16 | FR-011, FR-012 | Each outcome prints its own line with its count, and the kept line comes with the privacy warning | integration | planned | C10, C13, C15 |
| O17 | FR-011 | A removal where nothing could be kept prints no success line | integration | planned | C13 |
| O18 | FR-013 | A damaged run record is reported, and the other heads are kept | integration | planned | C16 |
| O19 | FR-014 | Each failure, and a step past its time limit, leaves the removal's exit code at 0 | integration | planned | C13, C17 |
| O20 | FR-014, User Story 2 scenario 3 | With no `main` on the remote, the heads are listed as not kept with that reason | integration | planned | C13 |
| O21 | FR-015 | A refused removal writes no bundle and no list | integration | planned | C18 |
| O22 | FR-016 | With this feature raising an error, the untracked files, the span event, and the state store still happen | integration | planned | C19 |
| O23 | FR-016 | The removal's existing behavior doesn't change | integration | reused | C20 |
| O24 | FR-017, docs/architecture/design/1121-bundle-built-in-scratch-repo.md | The clone's refs are the same before and after a removal | integration | planned | C21 |
| O25 | FR-018 (I1, I2), FR-021 (L1), FR-022 | After a removal and after `wfctl store state`, the remote has the list and not the bundle | integration | planned | C22 |
| O26 | FR-018 (I3), FR-021 (L1) | `git add --all` stages the list and not the bundle | integration | planned | C23 |
| O27 | FR-019 (I7) | The private folder's deleted ignore file is back before the bundle is written | integration | planned | C24 |
| O28 | FR-019 | If the private folder can't be written, or a repository above it doesn't ignore the path, there's no bundle, the heads are listed as not kept with the reason, and the removal exits 0 | integration | planned | C25 |
| O29 | FR-020 (I4) | The bundle and its folder give no access to other accounts | integration | planned | C26 |
| O30 | FR-023 | The documented restore commands work as written, and the docs say what a restore needs, what Git prints when a commit is missing, and that a bundle can hold sensitive work | walkthrough | planned | C27 |
| O31 | SC-005 | A removal with 9 discarded heads takes less than 5 seconds longer | walkthrough | planned | C28 |
| O32 | Edge case: partly pruned commit | A commit with missing files is listed as not kept, and the others are kept | integration | planned | C29 |
| O33 | Edge case: state folder isn't a repository | The bundle and the list are written, and the removal exits 0 | integration | planned | C1 |
| O34 | FR-005, clarification 1 | A head in the old bundle that has reached `main` is left out of the new one and listed as on `main` | integration | planned | C30 |
| O35 | FR-004, clarification 2 | With nothing to keep, an existing bundle's bytes don't change, and the list is updated | integration | planned | C31 |
| O36 | FR-007, clarification 3 | A head only the old bundle holds is listed as kept | integration | planned | C7 |
| O37 | FR-007, clarification 4 | When the new bundle fails, the old heads are listed as kept if the old bundle is readable, and as not kept if it isn't | integration | planned | C8, C9 |
| O38 | contracts/removal-output.md | If the list can't be written, wfctl says so and the removal exits 0 | integration | planned | C32 |
| O39 | data-model.md, research.md R7 | A clone that uses SHA-256 keeps and restores a head | integration | planned | C33 |
| O40 | FR-018 (I2), plan.md § Keeping bundles out of the state store | When an ignore file is missing, a removal sends everything except the bundle, whichever branch it belongs to, prints a line naming it, and leaves it on disk | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O41 | FR-018 (I2, I9), plan.md § Keeping bundles out of the state store | If wfctl can't confirm that no bundle is in the commit or the push, it commits or pushes nothing, prints why, and loses nothing on disk. A removal still exits 0 | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O42 | FR-016 (I5), plan.md § Keeping bundles out of the state store | A bundle the upstream already has doesn't stop the state store | integration | withdrawn: O57 covers a bundle that's already in the state repository | — |
| O43 | FR-022 | The clone's remotes and the source remote's refs are the same before and after a removal | integration | planned | C21 |
| O44 | docs/architecture/design/1121-bundle-built-in-scratch-repo.md, plan.md § The steps | The temporary repository is gone after a success, a failure, and a timeout | integration | planned | C7, C13, C17 |
| O45 | plan.md § The list on a second machine | A head an earlier list gives as kept, in another machine's bundle or another branch's, is listed as `bundle-elsewhere` and not as missing, and the machine with the bundle lists it as kept again | integration | planned | C40 |
| O46 | plan.md § Failure and recovery | After a bundle write is stopped partway, the next removal of the same branch keeps its heads | integration | planned | C17 |
| O47 | FR-018 (I1), plan.md § Keeping bundles out of the state store | `wfctl store state` leaves a bundle out and sends the rest, and exits 1 only when it refuses | integration | withdrawn: O25 covers `wfctl store state` | — |
| O48 | FR-016, plan.md § Keeping bundles out of the state store | With a state folder inside a larger repository wfctl doesn't own, the store changes nothing there and prints what it does today | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O49 | FR-002, plan.md § The steps | A damaged list on disk doesn't stop wfctl from keeping heads, and wfctl writes a new one | integration | planned | C44 |
| O50 | FR-018 (I9), plan.md § Keeping bundles out of the state store | A bundle someone staged before the store ran isn't in the commit, and a changed bundle Git already tracks adds no new content to it | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O51 | FR-018 (I9), plan.md § Keeping bundles out of the state store | No push sends a commit that adds or changes a bundle, even if a later commit deletes it or a Git setting hides it | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O52 | FR-005, plan.md § Keeping bundles out of the state store | A store never replaces or deletes a bundle on disk, even if the upstream tracks one at the same path | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O53 | FR-016, plan.md § Keeping bundles out of the state store | A file name that isn't UTF-8, in an unpushed commit or on the upstream, doesn't stop a store that has no bundle | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O54 | plan.md § Keeping bundles out of the state store | No line the store prints about a push address shows its username or token | integration | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — |
| O55 | FR-019, FR-024 (I11), plan.md § Keeping bundles outside the state repository | In every supported setup, wfctl writes the bundle only where the state repository can't stage it. Otherwise it writes none, gives the reason, and the removal exits 0 | integration | planned | C25, C57 |
| O56 | FR-018 (I10), plan.md § Keeping bundles outside the state repository | With report sync on and a remote confirmed as private, the store sends no bundle | integration | planned | C58 |
| O57 | FR-018 (I9), User Story 3 scenario 6 | A bundle someone put in the state repository at its usual path isn't committed, and no push sends a commit that adds it | integration | planned | C59 |
| O58 | spec.md § Edge Cases | With `WFCTL_STATE_DIR` set, each branch keeps its own bundle, and the shared list gives no head an earlier removal kept as missing | integration | planned | C60 |
| O59 | FR-024, plan.md § Keeping bundles outside the state repository | Working out the private folder's path creates nothing on disk | integration | planned | C61 |
| O60 | FR-019, plan.md § Keeping bundles outside the state repository | The writer function writes nothing into the state repository, leaves no new bundle folder when it refuses, accepts a first write under a home folder that is a repository, and refuses when Git fails inside a repository | integration | planned | C62 |
| O61 | FR-005, plan.md § Failure and recovery | If two checkouts with the same folder name remove a branch with the same name, the first one's bundle still restores its heads | integration | planned | C63 |
| O62 | FR-005, FR-014, spec.md § Edge Cases | If two removals of one branch name overlap, the bundle ends up with both sets of heads. If the lock never comes free, the bundle doesn't change, the new heads are listed with `bundle-in-use`, and the removal exits 0 | integration | planned | C64, C65 |
| O63 | FR-014, FR-019, FR-024 | Integration obligation shared with #1175, since both branches use the writer function: inherited Git variables never turn its refusal into a yes, and a Git call that stalls is stopped at the caller's time limit and counts as a refusal. Whichever branch merges first shows it, and the other one keeps the case passing | integration | planned | C66 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: drop a reviewed commit, remove the worktree, clone `main` fresh, confirm the commit is absent, restore, and check out each head | O1, O2, O33 | yes |
| C2 | new: a pushed, unmerged branch keeps the review head at its tip | O3 | yes |
| C3 | new: every review head is on `main`, and the list says so | O4 | yes |
| C4 | new: a branch with no review runs | O4 | |
| C5 | new: the bundle's commits are compared with the remote's `main`, with one extra commit on the local `main` | O5, O6 | yes |
| C6 | new: one run with no reports and one run in a group missing from `wfctl.json` | O7 | yes |
| C7 | new: remove, prune, remove again, restore both heads in a fresh clone, read both as kept in the list, and find the throwaway temporary folder empty | O8, O36, O44 | yes |
| C8 | new: the new bundle's packed data is damaged, so Git rejects it, the old file is unchanged, and its heads are still listed as kept | O9, O37 | yes |
| C9 | new: the old bundle is cut to half its size while the clone still has its commits, so it stays as it is, and its heads and the new ones are listed as not kept | O9, O37 | yes |
| C10 | new: one kept, one missing, and one on `main`, with one head named by two runs | O10, O11, O16 | yes |
| C11 | new: compare the list's `main` commits with the ones `git bundle verify` names in an empty repository, for a branch that merged `main` partway | O12 | yes |
| C12 | new: restore in a clone that lacks a needed commit | O13 | yes |
| C13 | new, one per reason code: can't write, can't find `main` on the remote, failed check, not ignored, incomplete commit, old bundle unreadable. The throwaway temporary folder is empty after each | O14, O16, O17, O19, O20, O44 | yes |
| C14 | new: the list from runs in `security` and a custom group names neither, and holds no full path from the machine | O15 | yes |
| C15 | new: each row of `contracts/removal-output.md`, from a result value with no repository: one and many, more than 10 missing SHAs, and a path with markup in it | O16 | yes |
| C16 | new, one per shape: empty file, invalid JSON, no `head`, a `head` that's a number, and a `head` that starts with `-` | O18 | yes |
| C17 | new: a Git step runs past its time limit while it writes the bundle, leaving the temporary folder empty, and a second removal then keeps the heads | O19, O44, O46 | yes |
| C18 | new: an uncommitted edit stops the removal | O21 | |
| C19 | new: this feature raises an unexpected error, on both the normal path and the hook's catch-all | O22 | yes |
| C20 | tests/test_worktree_remove.py, every existing test | O23 | |
| C21 | new: compare the clone's refs, its remotes, and the source remote's refs before and after a removal that keeps heads | O24, O43 | |
| C22 | new: a state repository with a bare remote, read after the removal and again after `wfctl store state` | O25 | yes |
| C23 | new: `git add --all` in the state repository after a removal | O26 | yes |
| C24 | new: delete the private folder's ignore file after one removal, then remove again | O27 | yes |
| C25 | new, one per shape: the private folder can't be written, a home repository above it already tracks the bundle, and a state repository that only another shell's `WFCTL_STATE_DIR` names contains it. No new bundle is written, the list gives the reason, and the removal exits 0 | O28, O55 | yes |
| C26 | new: file modes of the bundle and its folder under a permissive umask | O29 | yes |
| C27 | walkthrough: follow the reference docs on a bundle from a throwaway repository, then in a clone that lacks a needed commit, compare Git's message with the documented one, and confirm the privacy warning is there | O30 | |
| C28 | walkthrough: time a removal with 9 discarded heads against one with none, in a throwaway copy of this repository's history | O31 | |
| C29 | new: a head whose commit exists but whose files are gone, beside a whole one | O32 | yes |
| C30 | new: remove, merge one kept head into `main` with a merge commit, fetch, and remove again with a new discarded head | O34 | yes |
| C31 | new: remove with one kept head, merge it into `main`, fetch, and remove again | O35 | yes |
| C32 | new: a folder sits at the list's path | O38 | yes |
| C33 | new: the C1 sequence in repositories made with `--object-format=sha256` | O39 | yes |
| C34 | new: Git accepts the new bundle but an expected head is absent from it | O9 | yes |
| C35 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C36 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C37 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C38 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C39 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C40 | new: run a removal with one state folder, copy only its list and run records to a second one, and remove there twice from a clone without the commits. Then copy that list back and remove again with the first. The second folder's list keeps `bundle-elsewhere` both times, and the first one's ends at kept | O45 | yes |
| C41 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C42 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C43 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C44 | new, one per shape: the list on disk is invalid JSON, `[]`, or `{"heads": [1]}`. One head is gone everywhere, so wfctl has to read the list, and another is still in the clone and is kept | O49 | yes |
| C45 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C46 | withdrawn: the store doesn't change, and its existing tests cover a repository wfctl doesn't own | — | |
| C47 | new: with an old bundle in place, copying the new one fails partway, and again the move fails. The old bytes don't change, no partial copy is left, and the removal exits 0 | O9 | yes |
| C48 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C49 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C50 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C51 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C52 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C53 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C54 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C55 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C56 | withdrawn: the store has no bundle check, since the bundle isn't in the repository it commits | — | |
| C57 | new, one per setup: a state repository for one branch, one for every branch, a state home with a space in its path, `WFCTL_STATE_DIR` pinned elsewhere, at the state home, above it, at `wfctl-private`, at this project's and at another project's folder in it, and at the bundle's own folder, a link from `wfctl-private` and one from the bundle's folder into the state repository, both folders linked to one disk, and a home folder that is a repository. After the removal, `git add --all` in the state repository stages no bundle. Where Git could stage it, no bundle is written and the list gives `inside-state-repo` | O55 | yes |
| C58 | new: `sync_security_findings` is `true`, there's one push address, and the supplied GitHub answer is private. After a removal and after `wfctl store state`, the remote has the branch's review report and the list, and no bundle | O56 | yes |
| C59 | new: a bundle copied to `kept-review-heads/heads.bundle` in the state repository. Run once with it unstaged and once staged with `git add --force`, and it isn't in the commit. Run again with it in an unpushed commit made by hand, and nothing is pushed | O57 | yes |
| C60 | new: two branches share one `WFCTL_STATE_DIR`. Remove the first, prune its commits, and remove the second. Each branch's bundle restores its own heads, and the list gives no kept head as missing | O58 | yes |
| C61 | new: work out the path with no private folder on disk, and again with one, and compare the files before and after | O59 | yes |
| C62 | new, one per setup, each with no bundle folder at the start: a home folder that is a repository accepts the first write, `wfctl-private` is a link into the state repository, a repository above the folder already tracks the file, and the `.git` above it is broken. The last three are refused, the bundle's folder isn't created, and the state repository has no new file | O60 | yes |
| C63 | new: remove a branch in `work/api`, and then a branch with the same name in `oss/api`. Run once with unrelated projects, where the first bundle's bytes don't change and the second checkout's heads are listed with `old-bundle-unreadable`. Run again with two clones of one project, where the bundle restores both checkouts' heads | O61 | yes |
| C64 | new, with two clones of one project. Pause the first removal after step 4, run the second one to the end, and let the first one finish. Run once starting with no bundle, and once with a bundle an earlier removal wrote. Afterward, the bundle restores both new heads and, in the second run, the earlier one too, and the list gives each of them as kept | O62 | yes |
| C65 | new: another process holds the lock past the limit, shortened for the test. The old bundle's bytes don't change, and the output gives the reason. Then kill that process, remove again, and the heads are kept | O62 | yes |
| C66 | new, in two home folders that are repositories. The first one already tracks the file. Run there once with `GIT_INDEX_FILE` naming another clone's index, and once with `GIT_DIR` set to that clone and `GIT_WORK_TREE` set to the home folder. The writer function refuses each time. The second one ignores the file and doesn't track it, so the function accepts there. Run it there again with a Git call that stalls past a shortened limit, and it refuses before the stalled call would have ended | O63 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C16: a head is checked as a SHA before Git sees it, including one that starts with `-` |
| P2 silence reads as success | C10, C13, C17, C25: missing heads, failures, and timeouts each print a line, and a list wfctl can't read isn't an empty one |
| P3 presence stands in for the condition | C8, C9, C29, C34: a bundle file or a commit that exists isn't enough until Git can read all of it |
| P4 two components disagree | C11, C57, C58: the list and the bundle name the same commits, the check covers each repository the store commits in, and the files #1175 sends never include a bundle |
| P5 gate trusts an input the actor can change | C24, C25, C57, C59: wfctl checks where the bundle's folder is with every link resolved, rather than trusting the path or the ignore file |
| P6 fallback inherits another's state | C5: an unpushed local `main` isn't used in place of the remote's |
| P7 shipped step can't be invoked | C27: the documented restore commands are run as written |
| P8 second host behaves like the first | no: the removal hook runs wfctl, and no agent or shell differs |
| P9 install leaves state behind | C7, C17, C24: a second removal over the first one's files |
| P10 hand-edited value crashes | C16, C44 |
| P11 instructions contradict the code | C27 |

## Escalations

None.

## Assumptions

- C4, C18, and C21 pass before the change, because nothing writes a bundle today. They guard behavior the change keeps.
- C28's limit comes from the spec. The Git part took 135 ms for 9 heads (research.md R8), and nobody has timed the whole removal yet.
- C58 and C59 need #1175's store, which sends reports and keeps the list of protected paths. If this branch merges first, they're written with #1175's code, and this PR names them as not yet shown. No wfctl version puts a bundle in the state repository, so nothing is exposed in between.

## Completion criteria

- Every planned case passes in `uv run wfctl verify`.
- C27 and C28 have been run, with their output in the PR body.
- No test reads or writes the real state folder or the real private folder, or removes a real worktree.

## Assessment

Verdict: gaps

- TR-007 (MINOR) C17 doesn't trace to the timeout's reason code and printed line.
- TR-008 (MINOR) No case compares the clone's refs with an inherited `GIT_DIR`.
- TR-009 (MINOR) C16 has no record that is valid JSON but not an object.
- TR-023 (MINOR) No case has a list that can't be read as text while a head is missing.
- TR-041 (MINOR) No case pins the state folder inside the private folder after a bundle is already there, and Git then stages that bundle.
- TR-042 (MINOR) The completion criteria need C58 and C59 to pass, but both wait for #1175's code if this branch merges first.

Reviewed: test-plan.md (planned part) f1365b8f15a8b3536dc9db5cc009b2fe7cd1aa7c on 2026-12-15T19:45Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov=wfctl --cov-branch` on the tests below, read against the changed lines. wfctl/evidence/_kept_heads.py is at 96%, and wfctl/core/_private.py is at 97%.

#1175 hadn't merged on 2026-12-15, so this branch is written for the order where it merges first. That settles four tasks:

1. T001: `origin/main` is merged in at 18122c9e, and mypy passes.
2. T004 and T005: the private folder functions come from #1175's branch, and both branches use the same refusal codes.
3. T026 and T027: the check that keeps a bundle out of the state repository goes with #1175's list of protected paths. Its branch has both path patterns, with a test for each, so this branch doesn't add `is_review_bundle`.
4. T028: C58 and C59 wait for #1175's store, and the PR body names both as not yet shown.

Each form in the record's threat model has a case: C22 for I1 and I2, C23 for I3, C26 for I4, C24 for I7, C25 and C57 for I11, and C22 and C23 for L1. I9 (C59) and I10 (C58) wait for #1175.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_kept_heads.py::test_a_dropped_commit_restores_in_a_fresh_clone | failed at 12ac5ab6: `AssertionError: assert {} == {'ed2a213b9bd...6c07': 'kept'}`; passes at 1ca0b64d |
| C2 | tests/test_kept_heads.py::test_a_head_on_a_pushed_unmerged_branch_is_kept | failed at 12ac5ab6: `AssertionError: assert {} == {'afd06466381...1491': 'kept'}`. Afterward, its clone step got `--no-local`, since a plain local clone copied the commits the test needs to be absent; passes at 1ca0b64d |
| C3 | tests/test_kept_heads.py::test_a_branch_whose_heads_all_merged_gets_a_list_and_no_bundle | failed at 12ac5ab6: `AssertionError: assert {} == {'26c9240a8ec...b': 'on-main'}`; passes at 1ca0b64d |
| C4 | tests/test_kept_heads.py::test_a_branch_with_no_review_leaves_nothing | can't fail before: shows behavior the change keeps; passes at 1ca0b64d |
| C5 | tests/test_kept_heads.py::test_the_bundle_leaves_out_what_the_remotes_main_has_and_nothing_else | failed at 12ac5ab6: `AssertionError: assert {} == {'6229aa0b053...9768': 'kept'}`; passes at 1ca0b64d |
| C6 | tests/test_kept_heads.py::test_an_unfinished_run_and_a_group_no_longer_configured_count | failed at 12ac5ab6: `AssertionError: assert {} == {'f926a389f73...8f2e': 'kept'}`; passes at 1ca0b64d |
| C7 | tests/test_kept_heads.py::test_a_second_removal_keeps_the_first_ones_commits | failed at 12ac5ab6: `AssertionError: assert {} == {'8a2001d58a4...8119': 'kept'}`; passes at 1ca0b64d |
| C8 | tests/test_kept_heads.py::test_a_bad_new_bundle_never_replaces_the_old_one[damaged data] | failed at 12ac5ab6: `AssertionError: assert {} == {'d2423f392d0... 'git-failed'}`; passes at 1ca0b64d |
| C9 | tests/test_kept_heads.py::test_a_damaged_old_bundle_is_left_alone | failed at 12ac5ab6: `AssertionError: no bundle was written`; passes at 1ca0b64d |
| C10 | tests/test_kept_heads.py::test_each_head_is_listed_once_with_its_state | failed at 12ac5ab6: `AssertionError: assert [] == ['2f183baf42b...aaaaaaaaaaaa']`; passes at 1ca0b64d |
| C11 | tests/test_kept_heads.py::test_the_list_names_the_commits_git_requires | failed at 12ac5ab6: `AssertionError: assert {} == {'6212461cbc4...2957': 'kept'}`; passes at 1ca0b64d |
| C12 | tests/test_kept_heads.py::test_a_restore_without_a_needed_commit_names_one_on_the_list | failed at 12ac5ab6: `assert 128 == 1`, since there was no bundle to fetch; passes at 1ca0b64d |
| C13 | tests/test_kept_heads.py::test_a_head_that_cant_be_kept_gives_a_fixed_reason, and test_a_failure_inside_git_never_reaches_the_list | failed at 12ac5ab6: `AssertionError: assert {} == {'4ab22fdeddb... 'git-failed'}`. Every reason failed the same way; passes at 1ca0b64d |
| C14 | tests/test_kept_heads.py::test_the_list_never_names_a_group_or_a_path_on_the_machine | failed at 12ac5ab6: `AssertionError: assert None == 'kept-review-heads/heads.bundle'`; passes at 1ca0b64d |
| C15 | tests/test_kept_heads.py::test_each_outcome_has_its_own_line | failed at 12ac5ab6: `assert [] == ['✓ kept 1 di...'t share it."]`. 12 of its 13 results failed. The last one prints no line, so it passed before the change; passes at 1ca0b64d |
| C16 | tests/test_kept_heads.py::test_a_damaged_run_record_is_counted_and_the_rest_are_kept | failed at 12ac5ab6: `AssertionError: assert {} == {'d4902b0a5ae...a387': 'kept'}`. It includes a record that is valid JSON but not an object (PR-009, TR-009); passes at 1ca0b64d |
| C17 | tests/test_kept_heads.py::test_a_git_call_that_stalls_is_stopped_and_blocks_no_later_removal | failed at 12ac5ab6: `AssertionError: assert {} == {'a0711fe29cf...: 'timed-out'}`. It checks the `timed-out` code and its line (PR-007, TR-007). A check that Git's child process has ended was added after the code, when a deliberate break that killed only Git still passed; passes at 1ca0b64d |
| C18 | tests/test_worktree_remove.py::test_a_refused_removal_keeps_no_review_commits | can't fail before: shows behavior the change keeps; passes at 1ca0b64d |
| C19 | tests/test_worktree_remove.py::test_an_error_while_keeping_review_commits_costs_nothing_else | failed at 12ac5ab6: `assert "⚠ couldn't keep the review commits ([red]disk on fire)" in 'ℹ no spec dir fo...`; passes at 1ca0b64d |
| C20 | tests/test_worktree_remove.py, every test on main | reused, unchanged; passes at 1ca0b64d |
| C21 | tests/test_kept_heads.py::test_the_clone_and_its_remote_never_change | can't fail before: shows behavior the change keeps; passes at 1ca0b64d |
| C22 | tests/test_kept_heads.py::test_the_store_sends_the_list_and_never_the_bundle | failed at 12ac5ab6: `AssertionError: no bundle was written`; passes at 1ca0b64d |
| C23 | tests/test_kept_heads.py::test_a_users_own_git_add_stages_only_the_list | failed at 12ac5ab6: `AssertionError: no bundle was written`; passes at 1ca0b64d |
| C24 | tests/test_kept_heads.py::test_a_deleted_ignore_file_is_back_before_the_bundle_is | failed at 12ac5ab6: `AssertionError: assert {} == {'e597f076143...0110': 'kept'}`; passes at 1ca0b64d |
| C25 | tests/test_kept_heads.py::test_a_head_that_cant_be_kept_gives_a_fixed_reason (unwritable, and home tracks the bundle), and test_no_setup_lets_the_state_repository_stage_a_bundle (pinned above it) | failed at 12ac5ab6: `AssertionError: assert {} == {'05362219003...e-state-repo'}`; passes at 1ca0b64d |
| C26 | tests/test_kept_heads.py::test_only_the_user_can_read_the_bundle | failed at 12ac5ab6: `AssertionError: no bundle was written`; passes at 1ca0b64d |
| C27 | walkthrough | ran at 1ca0b64d, in throwaway repositories: the documented fetch and switch restored a discarded commit at its original SHA in a fresh clone. In a clone without the needed commit, Git exited 1 and named the commit the list gives under `needs`, with the message the docs quote. The docs carry the privacy warning |
| C28 | walkthrough | ran at 1ca0b64d, in a throwaway copy of this repository's history: 299 ms with 9 discarded heads and 215 ms with none, so 84 ms longer. Each was timed once |
| C29 | tests/test_kept_heads.py::test_a_commit_whose_files_are_gone_doesnt_cost_the_others | failed at 12ac5ab6: `AssertionError: assert {} == {'52699b07352...c8ac': 'kept'}`; passes at 1ca0b64d |
| C30 | tests/test_kept_heads.py::test_a_head_that_reached_main_leaves_the_new_bundle | failed at 12ac5ab6: `AssertionError: assert {} == {'2c0beb32e1e...d022': 'kept'}`; passes at 1ca0b64d |
| C31 | tests/test_kept_heads.py::test_a_removal_with_nothing_new_leaves_the_bundle_as_it_is | failed at 12ac5ab6: `AssertionError: assert {} == {'a9e541dab93...7': 'on-main'}`; passes at 1ca0b64d |
| C32 | tests/test_worktree_remove.py::test_a_list_that_cant_be_written_is_reported | failed at 12ac5ab6: `assert '✓ kept 1 discarded review commit in ' in "ℹ no spec dir for 40-feature\nℹ no unsaved files to keep\n..`; passes at 1ca0b64d |
| C33 | tests/test_kept_heads.py::test_a_sha256_clone_keeps_and_restores_a_head | failed at 12ac5ab6: `AssertionError: assert {} == {'31c0472c647...ac67': 'kept'}`; passes at 1ca0b64d |
| C34 | tests/test_kept_heads.py::test_a_bad_new_bundle_never_replaces_the_old_one[head absent] | failed at 12ac5ab6: `AssertionError: assert {} == {'d3ebf33e4e0... 'git-failed'}`; passes at 1ca0b64d |
| C35 | none | withdrawn in `Cases` |
| C36 | none | withdrawn in `Cases` |
| C37 | none | withdrawn in `Cases` |
| C38 | none | withdrawn in `Cases` |
| C39 | none | withdrawn in `Cases` |
| C41 | none | withdrawn in `Cases` |
| C42 | none | withdrawn in `Cases` |
| C43 | none | withdrawn in `Cases` |
| C45 | none | withdrawn in `Cases` |
| C46 | none | withdrawn in `Cases` |
| C48 | none | withdrawn in `Cases` |
| C49 | none | withdrawn in `Cases` |
| C50 | none | withdrawn in `Cases` |
| C51 | none | withdrawn in `Cases` |
| C52 | none | withdrawn in `Cases` |
| C53 | none | withdrawn in `Cases` |
| C54 | none | withdrawn in `Cases` |
| C55 | none | withdrawn in `Cases` |
| C56 | none | withdrawn in `Cases` |
| C40 | tests/test_kept_heads.py::test_a_head_kept_on_another_machine_isnt_listed_as_missing | failed at 12ac5ab6: `AssertionError: assert {} == {'9a6d9627331...le-elsewhere'}`; passes at 1ca0b64d |
| C44 | tests/test_kept_heads.py::test_a_damaged_list_is_replaced_and_costs_nothing | failed at 12ac5ab6: `AssertionError: assert b'[]' != b'[]'`. It includes a list that isn't text (PR-037, TR-023); passes at 1ca0b64d |
| C47 | tests/test_kept_heads.py::test_a_failure_while_replacing_leaves_the_old_bundle | failed at 12ac5ab6: `AssertionError: assert {} == {'8a662b8d199...cannot-write'}`; passes at 1ca0b64d |
| C57 | tests/test_kept_heads.py::test_no_setup_lets_the_state_repository_stage_a_bundle | failed at 12ac5ab6: `AssertionError: assert {} == {'40c81775764...e0ca': 'kept'}`. All 14 setups failed; passes at 1ca0b64d |
| C58 | tests/test_kept_heads.py::test_a_project_that_syncs_reports_still_sends_no_bundle | passes at 7d2a63a0, with #1175 merged. #1175 shipped with report sync off, so the remote gets the list and neither the report nor a bundle, and no GitHub answer is asked for. The test checks that the store read the setting. With the bundle moved into the state folder and the store's bundle rule off, it fails |
| C59 | tests/test_kept_heads.py::test_a_bundle_put_in_the_state_repository_is_never_sent, copied, staged, and committed | passes at 7d2a63a0, with #1175 merged. With the store's bundle rule off, all three fail |
| C60 | tests/test_kept_heads.py::test_branches_that_share_a_pinned_state_folder_keep_their_own_bundles | failed at 12ac5ab6: `AssertionError: assert {} == {'a819a87ddf3...ee4e': 'kept'}`; passes at 1ca0b64d |
| C61 | tests/test_private.py::test_working_out_the_path_creates_nothing | failed at e7726af7: `AssertionError: assert PosixPath('…/home/xdg/wfctl-private…`; passes at 1ca0b64d |
| C62 | tests/test_private.py::test_the_first_write_under_a_home_repository_is_accepted, and test_a_refusal_leaves_no_folder_behind | failed at e7726af7: `Failed: DID NOT RAISE PrivateFolderRefused` for the three refusals, and `assert '?? xdg/wfctl...eads.bundle\n' == ''` for the first write; passes at 1ca0b64d |
| C63 | tests/test_kept_heads.py::test_two_checkouts_with_one_folder_name_never_lose_a_bundle | failed at 12ac5ab6: `AssertionError: assert {} == {'1b6af551075...e-unreadable'}`; passes at 1ca0b64d |
| C64 | tests/test_kept_heads.py::test_overlapping_removals_keep_both_sets_of_heads | failed at 12ac5ab6: `AssertionError: assert {} == {'6f5764426f7...4e6f': 'kept'}`. The second run also fails on code that reads the bundle again only when one has appeared; passes at 1ca0b64d |
| C65 | tests/test_kept_heads.py::test_a_lock_that_never_comes_free_costs_only_the_new_heads | failed at 12ac5ab6: `AssertionError: assert {} == {'c41f205c6d5...undle-in-use'}`; passes at 1ca0b64d |
| C66 | tests/test_private.py::test_an_inherited_git_variable_never_turns_a_refusal_into_a_yes, and test_a_stalled_git_call_is_refused_at_the_callers_limit | failed at e7726af7: `Failed: DID NOT RAISE PrivateFolderRefused`; passes at 1ca0b64d |
| C67 | tests/test_kept_heads.py::test_an_inherited_git_dir_never_redirects_the_work, for O24 | failed at 12ac5ab6: `assert (None is not None)`. Supplemental, from PR-008 and TR-008. It now runs the removal hook, and failed at 09e25920: `removal stopped`, since the hook compared the worktree with the other clone; passes at 4e353fe2 |
| C68 | tests/test_kept_heads.py::test_a_bundle_that_appears_before_the_list_is_written_counts, for O62 | failed at 12ac5ab6: `AssertionError: no bundle was written`. Supplemental, from PR-066; passes at 1ca0b64d |
| C69 | tests/test_kept_heads.py::test_a_folder_swapped_for_a_link_while_git_works_is_refused, for O55 | can't fail before: the gap analysis added it after the code was written; passes at 1ca0b64d |
| C70 | tests/test_kept_heads.py::test_an_earlier_bundle_still_counts_without_the_remotes_main, for O20, O37 | can't fail before: the gap analysis added it after the code was written; passes at 1ca0b64d |
| C71 | tests/test_kept_heads.py::test_a_failure_before_the_bundle_is_built_still_lists_every_head, for O14, O19, O37 | can't fail before: the gap analysis added it after the code was written; passes at 1ca0b64d |
| C72 | tests/test_kept_heads.py::test_a_folder_in_the_bundles_place_is_left_alone, for O9 | can't fail before: the gap analysis added it after the code was written; passes at 1ca0b64d |
| C73 | tests/test_kept_heads.py::test_the_same_removal_run_twice_at_once_writes_one_bundle, for O62 | can't fail before: the gap analysis added it after the code was written; passes at 1ca0b64d |
| C74 | tests/test_kept_heads.py::test_a_subject_on_main_adds_nothing_to_the_list, for O10, O12 | failed on the code at 1ca0b64d, in all 6 forms: the list named a commit no review read. Committed with its fix in 85f3942d. Supplemental, from security finding s2/2; passes at d377bb29 |
| C75 | tests/test_kept_heads.py::test_a_git_that_refuses_unnamed_bare_repositories_still_keeps_a_head, for O1 | failed on the code at 1ca0b64d: `git-failed` in place of `kept`. Committed with its fix in 74092b7f. Supplemental, from security finding s1/2; passes at d377bb29 |
| C76 | tests/test_kept_heads.py::test_a_failed_removal_never_hides_an_earlier_bundle, for O58 | failed at 25ea0990: `missing` in place of `bundle-elsewhere`, in both forms. Supplemental, from code finding c1/1; passes at d377bb29 |
| C77 | tests/test_kept_heads.py::test_a_lock_the_disk_cant_give_still_leaves_a_list, for O14 | failed at 25ea0990: `OSError: [Errno 37] No locks available`. Supplemental, from code finding c1/2; passes at d377bb29 |
| C78 | tests/test_kept_heads.py::test_a_stalled_folder_lookup_is_stopped_and_listed, for O19 | failed at 25ea0990: `the lookup has no time limit`. Supplemental, from code finding c2/2; passes at d377bb29 |
| C79 | tests/test_private.py::test_a_second_spelling_of_the_state_repository_is_refused, for O55 | failed at 25ea0990: `DID NOT RAISE PrivateFolderRefused`. It stands in for a disk that ignores case, and no run on macOS has checked it. Supplemental, from code findings c1/3 and c2/1; passes at d377bb29 |
| C80 | tests/test_kept_heads.py::test_a_repository_only_git_dir_finds_is_still_the_one_removed, for O23 | can't fail before: it covers a condition 4e353fe2 added. With the condition taken out, it fails with `removal stopped`. Supplemental, from code finding 002/c1/2; passes at 5cdc6241 |
| C81 | tests/test_kept_heads.py::test_a_head_that_cant_be_kept_gives_a_fixed_reason, the two new setups, for O14 and O16 | failed at 7d2a63a0: the hook printed nothing. Supplemental, for the two refusal codes #1175 added; passes at 691ea07e |
| C82 | tests/test_kept_heads.py::test_the_documented_restore_works_with_the_path_the_hook_prints, for FR-023 | failed at e59334a9: Git couldn't open `heads.bundle/heads.bundle`. Supplemental, from a CodeRabbit comment on PR #1274; passes at ac67a929 |
| C83 | tests/test_kept_heads.py::test_a_removal_that_never_got_the_lock_keeps_the_other_ones_list, for O62 | failed at e59334a9: `bundle-in-use` in place of `kept`. Supplemental, from a CodeRabbit comment on PR #1274; passes at ac67a929 |
| C84 | tests/test_kept_heads.py::test_a_process_nobody_has_reaped_yet_counts_as_ended, a check of C17's own helper | failed at e59334a9: `_ended` returned False for a killed process. Supplemental, from a CodeRabbit comment on PR #1274; passes at ac67a929 |
| C85 | tests/test_kept_heads.py::test_a_folder_that_isnt_a_run_costs_no_commit, for FR-001 | failed at 7dad575a in two of four forms: `²²²` kept nothing, and `٠٠١` counted one record twice. Supplemental, from a CodeRabbit comment on PR #1274; passes at 35a18449 |
| C86 | tests/test_kept_heads.py::test_a_damaged_run_record_is_counted_and_the_rest_are_kept and test_a_damaged_list_is_replaced_and_costs_nothing, the form nested too deep, for FR-013 | failed at 7dad575a: no list was written, and `RecursionError`. Supplemental, from a CodeRabbit comment on PR #1274; passes at 35a18449 |
| C87 | tests/test_kept_heads.py::test_the_documented_restore_works_with_the_path_the_hook_prints, now with a space in the checkout's folder name, for FR-023 | failed at e0f8bb62: Git read the path only up to the space. Supplemental, from a CodeRabbit comment on PR #1274; passes at bda5a5fc |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_kept_heads.py:498, `_replace`: no test needed the second folder check | supplemental case C69 |
| G2 | wfctl/evidence/_kept_heads.py, `_find_main` and `_sort`: no remote `main` while an earlier bundle is in place | supplemental case C70 |
| G3 | wfctl/evidence/_kept_heads.py, `run`, `_ask`, `_git`, and `_find_main`: no temporary folder, Git failing or out of time before the first step, and `trunk_refs` failing or timing out | supplemental case C71 |
| G4 | wfctl/evidence/_kept_heads.py, `_in_place`: a bundle path that can't be read as a file | supplemental case C72 |
| G5 | wfctl/evidence/_kept_heads.py, `_keep`: nothing left to add once the lock is held | supplemental case C73 |
| G6 | wfctl/evidence/_kept_heads.py:252, :288, and :307: the temporary repository or a file in it can't be written or read | no test: each gives `git-failed`, the outcome C71 shows for a missing temporary folder |
| G7 | wfctl/evidence/_kept_heads.py:259: the remote's `main` ref names no commit | no test: it ends in `no-remote-main`, the outcome C13 and C71 show |
| G8 | wfctl/evidence/_kept_heads.py:334: git can't be started | no test: it gives `git-failed`, as C71 shows for a Git call that fails |
| G9 | wfctl/evidence/_kept_heads.py:344: an interrupt while Git runs | no test: it ends Git and raises the same error again, and C17 covers ending Git |
| G10 | wfctl/evidence/_kept_heads.py:492: the lock file can't be opened | no test: it gives `cannot-write`, the outcome C13 shows for a folder that can't be written |
| G11 | wfctl/core/_private.py:131: git doesn't start for the folder check | no test here: the code is #1175's, taken unchanged, and it refuses with `git-failed`, as C62 shows for a broken repository |

# Testing review: Keep review commits when a worktree is removed

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | f1365b8f15a8b3536dc9db5cc009b2fe7cd1aa7c | test plan |
| design.md | 68d8989162bba53377b5a4b9d28348d539f39658 | design |
| spec.md | 7c8b36a60d2eefa7eaecaac76823e7ee8a7d5a4a | requirements |
| plan.md | 32fbeb261738474ec7335a669fe87687858a6011 | implementation plan |
| research.md | aad1f6efb290e676ee3c760fb686ff890a4c9833 | research |
| data-model.md | 3ec1941cc701cf753d421348bb8a366f69c8f90a | data model |
| quickstart.md | 55fe2d64bfa582d58587349a188ba422ad63b54f | manual check |
| contracts/removal-output.md | 5fb2e23b7f2272c67af9a7538e7342de450f5e00 | output contract |
| docs/architecture/review-commits-kept-in-bundle.md | d2cca5e7b84163b6ba6ddd9a2ed6c92ccf732292 | architecture record |
| docs/architecture/design/1121-bundle-built-in-scratch-repo.md | 6f8817cf25bc130e5772516c40a3d576621dae10 | architecture record |
| docs/architecture/state-commit-needs-own-repo.md | aa49659b8bd5ca1488c9864092a98a4c3bf75c65 | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1121 | 5546c40b2f0453f8b38023a6e97176312487b80e | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 1b2ad946d2a349c63234bdb14da1fb4e0816441e
- Context: fresh
- Rubric: the cross-references, expected outcomes, scenario selection, and test levels, over C66 only. The maintainer limited this review to that row. A diff of the two planned parts shows two changed rows: C66, and the `Inputs` row for docs/architecture/review-commits-kept-in-bundle.md. In that record, the only changes are the status, from proposed to accepted, and one new `Log` line. O63 and C66 name each other. Every identity in the plan's `Inputs` table matches the file on disk.
- Compared, not reviewed: nothing in this review. The statements below about #1175's test plan come from the earlier review.
- Not reviewed again: every other row, finding, and settled decision, which keep their evidence from earlier rounds. TR-007, TR-008, TR-009, TR-023, TR-041, and TR-042 are carried as they were. The maintainer agreed to handle them during implementation.
- Earlier responses: a `fixed` finding describes the plan as it was when the finding was closed. Some of them name C35 to C39, C41 to C43, C45, C46, or C48 to C56, which are now withdrawn. Withdrawing them reopens none of those findings, since the bundle is no longer in the repository those cases were about.
- Limit: claims about Git were checked with Git 2.43.0 in throwaway repositories on Linux. The check on a folder's identity wasn't tested on macOS.

## Findings

### TR-001 · BLOCKER · fixed

- About: O25, O27, C22, C24
- Evidence: test-plan.md § Obligations O27 says "A deleted ignore file is back before the bundle is written", and C24 is "delete the ignore file after one removal, then remove again". Neither covers a second removal that writes no bundle. spec.md FR-018 says "Neither wfctl's own store, nor the removal, nor a command that stages everything in the state folder may stage a bundle". plan.md stops at step 4 when the old bundle is unreadable and at step 6 when nothing is new, and it writes `.gitignore` only at step 7. The hook then stores the state folder.
- Why it matters: if the ignore file is gone and the second removal has nothing new to keep, the old bundle is still in the folder with nothing ignoring it. The same removal then stages and pushes it. Every planned case can pass while that happens, and a pushed credential can't be taken back. I8 in the threat model accepts a sync that runs while wfctl isn't running, and here wfctl is running.
- Response: O40 and C35 now cover a second removal with nothing new to keep, and one with an unreadable old bundle, and check that the remote has no bundle. C36 covers another branch's bundle.

### TR-002 · MAJOR · fixed

- About: O9, C8
- Evidence: test-plan.md § Cases C8 says "the new bundle fails its check". spec.md FR-006 sets two conditions, "only after Git accepts the new one and it holds every head it should". The plan doesn't say which one C8 breaks, and no other case names the second.
- Why it matters: Git can accept a bundle that lacks a head. scans/clarify.md records that Git left a head out of a bundle on its own. Code that runs only `git bundle verify` would pass C8, replace the old bundle, and lose the only copy of a pruned commit.
- Response: C8 now has Git reject a bundle with damaged data, and C34 has Git accept one that lacks an expected head. O9 names both.

### TR-003 · MAJOR · fixed

- About: O4, C3
- Evidence: test-plan.md § Obligations O4 expects only "there's no bundle and no line about one". spec.md FR-004 adds "If the branch has review runs, it still writes the list". O35 covers the list only when a bundle already exists.
- Why it matters: code that returns early when every head is on `main` would pass C3 and C31 and write no list. A defect analysis couldn't then tell that those heads are on `main`.
- Response: O4 now requires the list, C3 checks it, and C3 is marked `Fails before`.

### TR-004 · MAJOR · fixed

- About: O25, C21, C22
- Evidence: test-plan.md § Obligations O25 cites FR-022 but reads only the state repository's remote. spec.md FR-022 says "The feature MUST add no remote, no sync, and no push", and the issue says "Bundles never go to the public source repository".
- Why it matters: a push of `refs/kept-review-heads/*` to the source repository's `origin` would pass every case. C1's fresh clone doesn't fetch refs outside branches and tags, so it would still find the commit absent.
- Response: O43 was added, and C21 now compares the clone's remotes and the source remote's refs before and after the removal.

### TR-005 · MAJOR · fixed

- About: O19, O24, C13, C17
- Evidence: test-plan.md § Obligations has no row for removing the temporary repository. docs/architecture/design/1121-bundle-built-in-scratch-repo.md decides that wfctl "deletes the temporary repository", and plan.md step 3 says "Delete it at the end, whatever happened".
- Why it matters: the temporary repository holds commits fetched from the old bundle, which can include a credential. A failure path that skips the cleanup would leave them in the system's temporary folder after each failed removal, and no case would notice.
- Response: O44 was added, and C7, C13, and C17 check that the throwaway temporary folder is empty.

### TR-006 · MAJOR · fixed

- About: O30, C27
- Evidence: test-plan.md § Obligations O30 says "The documented restore commands work as written on a bundle wfctl made". spec.md FR-023 also requires the docs to say "what it needs, what Git prints when a commit is missing, and that a bundle can hold sensitive work".
- Why it matters: docs with two working commands and nothing else would pass C27. C12 checks Git's message but not whether the docs give it.
- Response: O30 now names all four parts of FR-023. C27 also restores in a clone that lacks a needed commit, compares Git's message, and checks for the privacy warning.

### TR-007 · MINOR · open

- About: O14, O19, C17
- Evidence: test-plan.md § Cases C17 shows only O19, whose outcome is the exit code. spec.md FR-014 says a step past its limit is a failure that wfctl "reports", and data-model.md gives it the code `timed-out`. Of the nine other codes, C13 covers six, and C40, C57, and C65 cover `bundle-elsewhere`, `inside-state-repo`, and `bundle-in-use`. The P2 row in test-plan.md § Failure families does say C17 prints a line. C17 now shows O19, O44, and O46, but still not O14 or O16.
- Why it matters: a test written from O19 alone would pass if a timeout were silent. This is MINOR because C17 does run a timeout and the other cases check the remaining reasons, so only the wording of one reason goes unchecked.
- Response: add O14 and O16 to C17, with the `timed-out` reason and its printed line, and add C17 to both rows.
- Deferred: it can wait because C17 runs a timeout, and other cases check the remaining reasons.

### TR-008 · MINOR · open

- About: O24, C21, P6
- Evidence: test-plan.md § Cases C21 runs the removal in a normal environment. plan.md § Git calls says the helper "drops an inherited `GIT_DIR` and the variables like it", and spec.md FR-017 says the removal adds no ref to the clone. plan.md § Git calls also says that "an inherited `GIT_DIR` can't supply another repository's `main`". No case sets it.
- Why it matters: an inherited `GIT_DIR` sends the temporary repository's ref writes to the clone. C21 wouldn't show whether the helper drops it. This is MINOR because the harm is extra refs in the clone or a wrong `main`, which loses and uploads nothing, and the plan sends every call through one helper.
- Response: run C21 a second time with `GIT_DIR` set to the clone, and C5 a second time with `GIT_DIR` set to an unrelated repository.
- Deferred: it can wait because the harm is extra refs in the clone or a wrong `main`, which loses and uploads nothing.

### TR-009 · MINOR · open

- About: O18, C16, P10
- Evidence: test-plan.md § Cases C16 lists five shapes: "empty file, invalid JSON, no `head`, a `head` that's a number, and a `head` that starts with `-`". None is valid JSON that isn't an object, such as `[]`. C44 uses `[]`, but for the list and not for a run record.
- Why it matters: reading `head` from a list raises an error the hook's catch-all would absorb, so one damaged record would lose every other head. spec.md FR-013 requires wfctl to "still handle the others". This is MINOR because wfctl writes every run record as an object, so this shape needs an edit by hand, and the hook's warning would still print.
- Response: add `[]` as a sixth shape.
- Deferred: it can wait because wfctl writes every run record as an object, so this shape needs an edit by hand, and the hook's warning still prints.

### TR-010 · MAJOR · fixed

- About: O41, C37, C38
- Evidence: test-plan.md § Cases C37 and C38 skip the state store only because the ignore file can't be written. plan.md § Protecting bundles before the state store also skips it "if Git can't answer and this branch has a bundle folder", and § The hook says an exception from `protect_bundles` "counts as a no if this branch has a bundle folder". In C38, the error comes from the keeping step, not from this check.
- Why it matters: a failed `git ls-files` prints no paths, which looks the same as having no unprotected bundle. Code that ignores the exit code or a timeout passes every case, runs the store, and can push the old bundle. This is the sync I2 says has to be caught, and a pushed credential can't be taken back.
- Response: plan.md § Keeping bundles out of the state store replaces the check this finding was about, and C42 and C43 are withdrawn. C49 has the unstaging fail, and C51 has the list of unpushed commits fail. Neither one commits or pushes. C38 has the keeping step raise an error. TR-030 covers the one new Git call with no failing case.

### TR-011 · MAJOR · fixed

- About: O45, C40
- Evidence: test-plan.md § Cases C40 copies the first machine's list to the second, removes there, "then remove again with the first". It never copies the second machine's list back, and the second machine removes only once. plan.md § The steps step 5 carries a head forward when the earlier list gives it as "`kept` or `bundle-elsewhere`", and O45 says the machine with the bundle "lists it as kept again".
- Why it matters: the first machine still has its own list, which already says kept, so C40 doesn't show that it recovers from `bundle-elsewhere`. Code that carries forward only `kept` also passes, and the second machine's next removal would list a restorable commit as missing.
- Response: C40 now removes twice on the second machine and checks for `bundle-elsewhere` both times. It then copies that list back, and the first machine ends at kept.

### TR-012 · MAJOR · fixed

- About: P10, C16, O45
- Evidence: test-plan.md § Failure families P10 names only C16, which damages run records. plan.md § The steps step 5 now also reads "the list already on disk", a JSON file that syncs between machines. spec.md FR-002 requires wfctl to keep every head `main` doesn't have, and no source lets a damaged list change that.
- Why it matters: if reading a damaged list raises an error, the hook's catch-all absorbs it, and the removal keeps none of the heads the clone still has. Every case would pass, since none starts with a damaged list.
- Response: O49 and C44 were added, with an invalid JSON list and a `[]` list, and P10 names C44. TR-015 covers the narrower gap that remains.

### TR-013 · MINOR · fixed

- About: O16, O45, C15, C40
- Evidence: test-plan.md § Cases C15 checks "each row of `contracts/removal-output.md`", and that file had no `bundle-elsewhere` row. C40 shows only O45, which covers the list. plan.md § The list on a second machine says the line prints "without the sentence about Git deleting commits".
- Why it matters: code that prints the usual second line would tell the user that Git will delete commits from a clone that doesn't have them, and no case would notice. This is MINOR because C40 checks the list, which a defect analysis reads. Only one sentence on the screen would be wrong.
- Response: contracts/removal-output.md now has a row for heads kept in a bundle this machine doesn't have. Its second line is only "The removal goes ahead.", so C15 covers both the line and the missing sentence.

### TR-014 · MAJOR · fixed

- About: O9, C8, C13
- Evidence: test-plan.md § Obligations O9 says "A failure while replacing a bundle" leaves the old file's bytes unchanged. Its cases are C8, C9, and C34, and all three fail before the replacement starts: the new bundle is damaged, the old one is unreadable, or a head is absent. C13 has a "can't write" failure, but it shows no O9 and names no old bundle. plan.md § The steps step 9 copies the new bundle to a file with a unique name, moves it with `os.replace`, and on a failure deletes the copy and leaves the old file alone.
- Why it matters: code that checks the new bundle and then copies it straight over `heads.bundle` passes every case. If the disk fills partway through the copy, the old bundle is gone, and it can hold the only copy of commits Git already pruned.
- Response: C47 was added to O9. It starts with an old bundle, and fails partway through the copy and again at the move. The old bytes don't change, no partial copy is left, and the removal exits 0.

### TR-015 · MAJOR · fixed

- About: O49, C44
- Evidence: test-plan.md § Cases C44 says only "the list on disk is invalid JSON, or `[]`". plan.md § The steps step 5 uses the earlier list only "If neither the clone nor the old bundle has a head". C44 doesn't include such a head. The same step also says a list that "isn't in the expected shape" counts as no list, and C44 has no list whose damage is inside `heads`.
- Why it matters: code that reads the list only when a head is missing would never read it in C44, so the test would pass without showing anything. With a missing head, the same code could raise an error, and the hook would then keep none of the heads the clone still has.
- Response: C44 now has one head that's gone everywhere, so wfctl has to read the list, and another that's still in the clone and is kept. It also adds the `{"heads": [1]}` shape. TR-023 covers the narrower gap that remains.

### TR-016 · MINOR · fixed

- About: O41, C43
- Evidence: test-plan.md § Cases C43 covers a Git failure, a timeout, and an exception. plan.md § Protecting bundles before the state store item 5 also counts "a folder that can't be searched" as a no, and gives it the reason `a folder couldn't be read`.
- Why it matters: Python's `os.walk` skips a folder it can't read without raising an error, so the search would find no bundle and the store would run. This is MINOR because the upload itself isn't at risk: with Git 2.43.0 in a throwaway repository, `git add -A` also skipped an unreadable folder. Only the stated outcome goes unshown.
- Response: the folder search this finding was about is gone. plan.md § Keeping bundles out of the state store reads what Git staged, so a folder wfctl can't read needs no outcome.

### TR-017 · MINOR · fixed

- About: O41, O47, C37, C42, C43
- Evidence: test-plan.md § Obligations O41 and O47 say wfctl "prints why", and C37 and C42 say only that the line or warning prints. plan.md § Protecting bundles before the state store has two warnings: one says "Git would upload <path>", and the other says wfctl "couldn't confirm" it and gives a reason. C15 takes its input from the keeping step's result, so it doesn't reach either warning. plan.md now gives three reasons, `Git took too long`, `Git failed`, and `an unexpected error`, and no case names them.
- Why it matters: code that prints the first warning for a timeout would claim something Git never said, and no case would notice. This is MINOR because each case still checks that the store is skipped and a warning prints. Only the explanation could be wrong.
- Response: the two warnings this finding compared are gone. The new cases say what each line holds: C35 the dropped bundle's name, C49, C50, and C53 the path, and C51 the reason.

### TR-018 · MINOR · fixed

- About: O40, O47, C35, C41
- Evidence: test-plan.md § Cases C35 and C41 leave only a finished `heads.bundle` unprotected. plan.md § Failure and recovery says a hook killed partway can leave "a partial copy under a unique name", and the gate searches for `heads.bundle*` to include it. C17 stops a Git step while the bundle is still in the temporary repository, so it leaves no such copy.
- Why it matters: code that searches only for `heads.bundle` passes every case and can push a partial copy, which can hold the same credential. This is MINOR because it needs two rare events together, a removal killed during the copy and an ignore file deleted afterward. wfctl writes the ignore file before it starts the copy.
- Response: C36 now leaves another branch's partial copy, `heads.bundle.ab12`, unprotected, and the remote has no bundle.

### TR-019 · MAJOR · fixed

- About: O40, O41, O47, C36, C41, C43, P4
- Evidence: test-plan.md § Cases C35, C36, C37, C41, and C42 run the check before the state store with a plain folder path and no inherited `GIT_DIR`. C43 fails "the check's Git call", but the check also has to find the repository first, and C43 doesn't say which call fails. plan.md § Protecting bundles before the state store item 1 says that if none of the folders "is the top of a repository, the answer is yes, and wfctl searches nothing". The store makes the same decision in `wfctl/session/_state_store.py`, where it drops `GIT_DIR` and compares resolved paths. The P4 row in test-plan.md § Failure families names only C11. In a throwaway repository with Git 2.43.0:
  1. With `GIT_DIR` set to a clone, `git rev-parse --show-toplevel` gave the branch's folder as the top, not the state repository. With `GIT_WORK_TREE` set too, it gave the clone.
  2. From a symlink to the state folder, it gave the real path, which isn't equal to the symlink's path.
  3. With an owner Git doesn't trust, it exited 128. When only the environment set `safe.directory`, it passed, so the check and the store can get different answers if they drop different variables.
  4. With another branch's ignore file missing, `git add -A` staged that branch's bundle.
- Why it matters: if the check finds the wrong repository or none, it answers yes without searching, and the store then uploads a bundle whose ignore file is missing. Code that does this passes every case. This is the sync I1 and I2 say has to be caught, and a pushed credential can't be taken back. It's MAJOR and not BLOCKER because the cases do show the protection in a normal environment, and a wrong answer uploads a bundle only if an ignore file is missing too.
- Response: the check no longer looks up a repository. It runs inside `store_state`, on the repository the store has already found. C36 runs with `GIT_DIR` set to the source clone and with the state folder reached through a symlink, and the P4 row names it. If Git can't open the repository, the store stops before it stages anything.

### TR-020 · MAJOR · fixed

- About: O48, C46
- Evidence: test-plan.md § Cases C46 puts an unprotected `kept-review-heads/heads.bundle` in a larger repository and checks that "the output and exit code match today's". plan.md § Protecting bundles before the state store item 1 says "wfctl searches nothing" there. Item 3 writes an ignore file beside each bundle it finds. In a throwaway repository with Git 2.43.0, writing that file made `git check-ignore` list the bundle, so the check would answer yes and the store would print today's line.
- Why it matters: code that searches the whole larger repository, such as dotfiles at `$HOME`, passes C46. Each removal could then wait on a search of the home folder, and wfctl would write an ignore file into a project it doesn't own. C46 is the only case for this layout.
- Response: nothing searches folders anymore, and the store stops at a larger repository before the new checks. C46 now also checks that no file, index entry, or commit in that repository changes.

### TR-021 · MINOR · fixed

- About: O19, O41, C43
- Evidence: test-plan.md § Cases C43 covers a Git call that times out, and no case covers a slow folder search. plan.md § Git calls gives 10 seconds to "The Git calls in `protect_bundles`" and gives the search no limit. spec.md FR-014 says "If a step takes longer than its time limit, wfctl treats it as a failure", but no source sets a limit for this step.
- Why it matters: on a very large or stalled state folder, the search could delay the removal with no limit. This is MINOR because the search covers only the repository the store commits in, and the store then runs `git add -A` over the same folders with no limit of its own today. The search adds no new way to wait forever as long as it stays in that repository, which TR-020 covers.
- Response: plan.md § Keeping bundles out of the state store has no folder search, so there's no time limit left to decide.

### TR-022 · MINOR · fixed

- About: O48, C43
- Evidence: test-plan.md § Cases has no folder wfctl can't read. plan.md § Protecting bundles before the state store item 2 says such a folder "is passed over, since `git add --all` passes over it too".
- Why it matters: code that stops on an unreadable folder would skip the store for a user with no bundles, and no case would notice. This is MINOR because that mistake skips the upload, prints a warning, and leaves every file on disk.
- Response: there's no folder search left to stop on an unreadable folder. The store runs `git add -A` as it does today, and checks only what that staged.

### TR-023 · MINOR · open

- About: O49, C44
- Evidence: test-plan.md § Cases C44 has three damaged shapes, and each one is readable text. plan.md § The steps step 5 also says "A list that can't be read" counts as no list. C32 puts a folder at the list's path, but doesn't say that a head is missing, so wfctl may never read the list there.
- Why it matters: code that handles only invalid JSON would raise an error on a list with no read permission or with bytes that aren't UTF-8, and the removal would keep none of the heads. This is MINOR because wfctl replaces the list whole, so this takes outside damage together with a missing head. The old bundle wouldn't change, the hook's warning would print, and Git keeps the new commits for about two weeks.
- Response: add a list with bytes that aren't UTF-8 to C44, and one missing head to C32.
- Deferred: it can wait because it takes outside damage together with a missing head, and the old bundle doesn't change.

### TR-024 · MAJOR · fixed

- About: O52, C53
- Evidence: test-plan.md § Obligations O52 says a store "never replaces or deletes a bundle on disk". test-plan.md § Cases C53 has two shapes: the upstream tracks a different bundle, and a tracked bundle has changed on disk. In neither one would a rebase delete the bundle. plan.md § Keeping bundles out of the state store stops the rebase "If a bundle on disk differs from one Git tracks". In a throwaway repository with Git 2.43.0, this machine tracked a bundle that hadn't changed on disk, and the upstream had moved to a commit that deleted it:
  1. The bundle matched the copy this machine's Git tracked, so a check that reads the sentence literally goes ahead.
  2. The rebase exited 0 and deleted the bundle from disk.
  3. The plan's `git diff` command did list the bundle. The same command with `--diff-filter=MD` didn't.
- Why it matters: code that compares the file with the tracked copy, or looks only for changed bundles, passes both runs of C53 and then deletes a bundle. Someone who commits a bundle by mistake and then deletes it on one machine causes this on every other machine that pulled it. It's MAJOR and not BLOCKER because C53 does show the rule for a replaced bundle, nothing is uploaded, and the deleted file is still in the state repository's history.
- Response: C53 now has a run where the upstream deleted a bundle this machine still tracks. The bundle's bytes don't change, nothing is pushed, and the warning names the path. plan.md § Keeping bundles out of the state store now stops the rebase for any bundle on disk that its `git diff` command lists, and names the deleted case.

### TR-025 · MINOR · fixed

- About: O41, O51, C50
- Evidence: test-plan.md § Cases C50 says "the commit keeps its id", but doesn't say that the upstream has moved. plan.md § Keeping bundles out of the state store runs the check "before the rebase, so wfctl never rewrites a commit it then refuses to push". `_send` rebases only when the upstream has moved, so without that the id can't change. In a throwaway repository, rebasing a merge commit that added a bundle exited 0, dropped the bundle from the commits, and deleted it from disk.
- Why it matters: code that checks only after the rebase could pass C50 and still rewrite the user's commits. It can wait because C50 already states the right outcome and only its setup is incomplete, nothing is uploaded, and the plan gives the order. The old commit also stays in Git's reflog.
- Response: C50 now says "The upstream has moved, so a rebase is due", so a check that runs only after the rebase would change the commit's id. TR-031 covers a gap this wording opened.

### TR-026 · MINOR · fixed

- About: O40, O47, C37, C41, C48
- Evidence: test-plan.md § Cases C35, C37, C41, and C48 each have other files to commit beside the bundle. `_commit` in `wfctl/session/_state_store.py` counts the staged files and then commits. In a throwaway repository, unstaging the only new file left nothing to commit, and `git commit` exited 1.
- Why it matters: code that counts the files before it unstages the bundle would report a failed commit and exit 1, though O47 says the command exits 1 "only when it refuses". Earlier commits would also wait. It can wait because nothing is uploaded or lost, and the next store with another changed file works.
- Response: C41 now says the command "exits 0 again when the bundle is the only change", and plan.md says the exit code doesn't change when "there's nothing left to commit".

### TR-027 · MINOR · fixed

- About: O51, C52
- Evidence: test-plan.md § Cases C52 says "the remote has a second push address". plan.md § Keeping bundles out of the state store reads the whole history "If the remote's push addresses aren't the one address it fetches from", which also covers a remote with one push address that differs. With Git 2.43.0, `git remote set-url --add --push` run once left one push address, not two.
- Why it matters: code that only counts the push addresses passes C52 when there are two, and would send an old bundle to a single different address. It can wait because it takes a bundle someone committed by hand and already pushed, together with a push address that points to another repository.
- Response: C52 now says "The same holds with one push address that isn't the fetch address".

### TR-028 · MINOR · fixed

- About: O41, O47, C50, C51, C53
- Evidence: test-plan.md § Cases gives the exit codes of a refusal only in C49, where nothing is committed. C50 and C51 show O41 and O47, but don't name either exit code, and C53 shows only O52. plan.md § Keeping bundles out of the state store says a refusal "makes `wfctl store state` exit 1, and a removal still goes ahead and exits 0". The store exits 1 only for the outcomes in its `FAILED` set, so each new one has to be added.
- Why it matters: if one is left out, the command prints its warning and exits 0, and a script takes the state as stored. It can wait because nothing is uploaded, the warning still prints, and the removal hook ignores the store's exit code, so no removal is blocked.
- Response: C50 gives both exit codes, C51 and C53 say "with the same exit codes", and O47 lists C53. TR-033 covered the missing O47 in C53's `Shows` cell, and it's fixed too.

### TR-029 · MINOR · fixed

- About: O40, O47, C35, C36, C41
- Evidence: test-plan.md § Cases C36 uses another branch's folder, so its bundle is below a branch folder. No case says that the state folder is itself the repository, where the path is `kept-review-heads/heads.bundle` with nothing in front. C46 has that path, but in a repository the store leaves alone. plan.md § The module gives only `<branch>/kept-review-heads/heads.bundle` as an example. The store allows both layouts.
- Why it matters: a path rule that needs a folder in front would miss the bundle and upload it. It can wait because the existing store tests pin the state folder to the repository, so a removal tested with that setup already has this path. A leak also needs the ignore file to be missing.
- Response: C35 now runs "once with the state folder itself as its top folder and once with it further down".

### TR-030 · MINOR · fixed

- About: O52, C51, C53
- Evidence: test-plan.md § Cases C51 has the list of unpushed commits fail, and C53 has the comparison before a rebase succeed both times. plan.md § Keeping bundles out of the state store adds that comparison as another Git call, and doesn't say what happens if it fails.
- Why it matters: a failed call prints no paths, which looks the same as having no bundle at risk. The rebase could then replace this machine's ignored bundle, as the plan's own test found. It can wait because it takes a bundle committed by hand and a Git call that fails just before a rebase in the same repository succeeds.
- Response: C53 now has a run "with the comparison failing", where the bundle's bytes don't change and nothing is pushed. plan.md says the store doesn't rebase if the comparison fails, and its last warning gives the reason.

### TR-031 · MAJOR · fixed

- About: O51, C50
- Evidence: test-plan.md § Cases C50 now says of every shape, "The upstream has moved, so a rebase is due". plan.md § Keeping bundles out of the state store checks "the commit's whole history when the upstream branch doesn't exist". With an upstream that has moved, that branch exists, so C50 no longer has a shape for the first push. C52 reads the whole history only because of the push addresses, and its upstream exists too. No other case has a committed bundle and no upstream branch. In `wfctl/session/_state_store.py`, `_fetch_upstream` returns an empty string there. In a throwaway repository with Git 2.43.0, the plan's `git log` command on `..<commit>` listed nothing and exited 0, though that commit added a bundle. On `<commit>` alone, it listed the bundle.
- Why it matters: code that builds `<upstream>..<commit>` from that empty string passes every case. The first push of a state repository would then send a bundle in an earlier commit, and a pushed credential can't be taken back. It's MAJOR and not BLOCKER because C50 and C52 do show O51 for pushes to an existing branch, and the plan states the right rule.
- Response: C50 now runs the first-commit shape "against a remote that doesn't have the upstream branch, and afterward the remote still has no such branch". The upstream has moved only for the other shapes. plan.md now says that the range is never built from an empty upstream. In a throwaway repository, today's `wfctl store state` pushed the bundle in this setup, so the case fails before the change, as the plan says.

### TR-032 · MINOR · fixed

- About: O51, C50
- Evidence: plan.md § Keeping bundles out of the state store now says `_outgoing_files` "reads names that aren't UTF-8 without an error, so one can't stop an ordinary store". test-plan.md § Obligations has no row for that outcome, and test-plan.md § Cases has no file with such a name. The store's Git runner uses `text=True`, which raises an error on those bytes in a UTF-8 locale, and `git log -z` prints them as they are.
- Why it matters: code that sends the new listing through that runner could stop a store that has no bundle. It can wait because nothing is uploaded or lost. It also needs an unpushed commit made outside wfctl, since the store reads its own list of staged files through the same runner today.
- Response: O53 and C54 were added. C54 pushes an unpushed commit with such a name, and runs again where the upstream has moved and added another one. Today's `wfctl store state` pushed and exited 0 in both setups, so the plan is right that C54 passes before the change.

### TR-033 · MINOR · fixed

- About: O47, C53
- Evidence: test-plan.md § Obligations O47 now lists C53, but test-plan.md § Cases C53 shows only O52.
- Why it matters: someone who writes C53 from its `Shows` cell could leave out the `wfctl store state` exit code. It can wait because C53's text already asks for "the same exit codes", so only the reference is missing.
- Response: C53's `Shows` cell now names O47 and O52.

### TR-034 · MAJOR · fixed

- About: O51, C50
- Evidence: test-plan.md § Cases C50 has a shape where "a merge adds it", but doesn't say whether the merge adds other files too. No shape has a merge that changes nothing on top of the commit that adds the bundle. plan.md § Keeping bundles out of the state store now says how to read the new `git log` output: "an empty field comes before each commit's SHA", and "Git also puts one newline before each commit's first path". That isn't true for a merge. In a throwaway repository with Git 2.43.0, the plan's command put a second empty field after a merge's SHA and no newline before its first path. A helper that treats each empty field as the start of a commit, as the plan describes, gave these results:
  1. When a merge added only the bundle, the helper read the bundle's path as a SHA and didn't list it.
  2. When a merge that changed nothing came after the commit that added the bundle, the helper kept the newline on the bundle's path, so the path didn't match.
  3. When the merge also added a file that sorts before the bundle, the helper listed the bundle.
- Why it matters: if the helper misses the bundle, the store pushes it, and a pushed credential can't be taken back. The second result needs only a bundle committed by hand and then a merge of the upstream. C50 catches this code if its merge adds only the bundle. It doesn't if the merge also adds an earlier file, and no case covers the second result. It's MAJOR and not BLOCKER because the natural way to write C50 does catch the mistake, and O51 already states the right outcome.
- Response: C50 now has "a merge adds it and nothing else" and "a merge that changes nothing follows the commit that adds it". plan.md now starts each commit's line with `/` and reads the output without depending on where Git puts an empty field. In throwaway repositories, the new command and rule listed the bundle in both shapes, and the helper the earlier plan described missed it in both. The new rule also listed it for an ordinary commit, a first commit, a commit followed by a deletion, a replaced commit, and merges that changed a bundle. It listed nothing for a merge that only deleted one. TR-037 covers a narrower gap in the new rule.

### TR-035 · MAJOR · fixed

- Confidentiality: yes. A bundle can leave the machine.
- About: O51, C52, C56
- Evidence: plan.md § Keeping bundles out of the state store now reads the branch at each push address with `git ls-remote`, and says wfctl pushes nothing if "Git would rewrite the address again". test-plan.md § Cases C56 covers only an address "that can't be read" and one "whose branch is at a commit this machine doesn't have". C52 has no rewrite rule, and no other case has one that changes where the read goes. In a throwaway repository, the state folder fetched from A, and `pushInsteadOf` sent its pushes to B, which didn't have the bundle. An `insteadOf` rule also rewrote B to A:
  1. `git ls-remote` on B's address read A instead, and A has the bundle.
  2. The range from that commit listed only the new file, so the check would pass.
  3. Today's `wfctl store state` pushed, and B received the old commit with the bundle.
- Why it matters: code that runs `git ls-remote <address>` without checking for a rewrite passes every case and sends the bundle to B, and a pushed credential can't be taken back. These edits opened the gap, since the earlier plan read the whole history whenever the addresses differed. It's MAJOR and not BLOCKER because plan.md states the right rule, and C52 shows O51 for a second address with no rewrite rule. It also takes a bundle someone committed by hand and two rewrite rules that lead to different repositories.
- Response: the store checks this finding was about are gone, and C52 and C56 are withdrawn. The bundle is outside the repository the store pushes, so a rewritten push address can't send it. A bundle someone puts in the state repository by hand is covered by C59, and #1175's store decides which push is safe. Its plan reads each address by a random name that no rewrite rule matches.

### TR-036 · MINOR · fixed

- Confidentiality: yes. A bundle can leave the machine.
- About: O51, C52, C55
- Evidence: plan.md § Keeping bundles out of the state store checks each push address, but doesn't say that the push goes only to the addresses it checked. test-plan.md § Cases has no case where an address changes during a run. plan.md says the two branches "share three parts". The #1175 plan lists four and says the branch that merges first adds them all. The one missing here is the function that pushes to, fetches from, or reads one recorded address by a random name. In `wfctl/session/_state_store.py`, the push names the remote, so Git reads the addresses again. In a throwaway repository, the push address changed after the store had read it, and the push sent a bundle in the old history to the new address.
- Why it matters: if this branch merges first with only the three parts, a push can reach an address nobody checked. It can wait because someone has to change the remote's address in the moments between the check and the push, and the history has to hold a bundle committed by hand.
- Response: the push address check is gone from this plan, and C52 and C55 are withdrawn. #1175's plan records the addresses before the fetch and pushes only to those.

### TR-037 · MINOR · fixed

- Confidentiality: yes. A bundle can leave the machine, in a folder layout wfctl doesn't create.
- About: O51, C50
- Evidence: plan.md § Keeping bundles out of the state store removes one leading newline from any field, and then reads a field that starts with `/` as a commit, since "No path Git stores starts with `/`". A path can start with a newline and then `/`, when its top folder's name is a single newline. In a throwaway repository, a merge added `kept-review-heads/heads.bundle` inside such a folder, and the helper read the path as a commit and didn't list it. test-plan.md § Cases C50 has no path that starts with a newline.
- Why it matters: the store would push that bundle. It can wait because it takes a folder named with only a newline and a bundle committed by hand, and an ordinary commit that adds only that bundle is still read correctly.
- Response: the listing helper is gone from this plan, and C50 is withdrawn. #1175's plan owns the helper now, and reads a field as a commit only where it expects a status.

### TR-038 · MINOR · fixed

- Confidentiality: no. Read the wrong way, C52 would stop a push that's safe.
- About: O42, O51, C52
- Evidence: test-plan.md § Cases C52 ends with "Run again with one address, where a bundle reaches the branch during the rebase", and doesn't say where the bundle comes from or whether that address is the fetch address. If the upstream brings it in and the store pushes to the address it fetches from, plan.md's first rule lets the push go out, since that address already has the bundle. O42 and the last sentence of C50 say the same. In a throwaway repository, the plan's command listed only the local file after that rebase.
- Why it matters: someone could write the test so that it expects a refusal, and then change the code to match. A bundle on the upstream would then stop an ordinary store. It can wait because C39, C50, and C56 each expect a push with a bundle on the upstream.
- Response: C52 is withdrawn, so its unclear last run is gone.

### TR-039 · MINOR · fixed

- Confidentiality: no bundle leaves the machine. A token could appear in the terminal.
- About: O54, C56
- Evidence: test-plan.md § Cases C56 says the address that can't be read "has a username and token in it, and neither is printed", but doesn't give the address's form. Git removes them itself in the most likely test. With `https://usr:tok123@…` and a refused connection, or `http://usr:tok123@…` and a failed sign-in, Git's message held neither. With only a token, `http://tok123@…`, Git printed `could not read Password for 'http://tok123@…'`.
- Why it matters: C56 could pass with code that removes nothing, and a user whose address is `https://<token>@host` would see the token printed. It can wait because the token is the user's own and goes only to their terminal, and O54 already states the right outcome.
- Response: O54 and C56 are withdrawn, and this change prints no push address.

### TR-040 · MAJOR · fixed

- Confidentiality: no. A kept commit can be lost.
- About: O62, C64
- Evidence: test-plan.md § Cases C64 pauses the first removal "after it reads that there's no bundle", so it covers only a bundle that appears during the wait. plan.md § The steps step 7 says more: "If `heads.bundle` changed since step 4, go back to step 4 with the lock held". No case has an earlier bundle that another removal replaces during the wait. C63 has a bundle, but its removals run one after the other, and C65's other process never changes the bundle. In throwaway repositories with Git 2.43.0, a prototype of the plan's steps ran both setups:
  1. Code that reads again only if a bundle has appeared passed C64's setup, and the bundle restored both heads.
  2. With an earlier bundle in place, the same code lost the second removal's head. The bundle restored only the earlier head and the first removal's head.
  3. Code that compares the bundle's bytes kept every head in both setups.
- Why it matters: a test written from C64 passes with code that overwrites a commit another removal kept. spec.md § Edge Cases says "Neither removal loses a commit the other one kept". The second checkout's worktree is already gone, so once Git prunes its commit, nothing has it. It's MAJOR and not BLOCKER because O62 and plan.md state the right rule, and C64 shows it for the first bundle.
- Response: C64 now has a second run that starts with a bundle an earlier removal wrote, and it checks that the bundle restores the earlier head and both new ones. The prototype was run again with Git 2.43.0. In that second run, code that reads again only when a bundle has appeared lost the second removal's head, so C64 fails on it. Code that compares the bundle's bytes kept all three heads. C64 also checks the list, and C65 still covers the rest of O62, a lock that never comes free.

### TR-041 · MINOR · open

- Confidentiality: yes. An existing bundle could be pushed, in a setup someone has to make on purpose.
- About: O55, O57, C57, C59
- Evidence: test-plan.md § Cases C57 pins `WFCTL_STATE_DIR` at this project's private folder and at the bundle's own folder, but doesn't say that a bundle is already there. plan.md § Failure and recovery says "An older bundle stays as it is", and its folder check runs only before a write. Git doesn't read an ignore file above a repository's top folder. In a throwaway folder with `wfctl-private/.gitignore` in place, a repository made later at `wfctl-private/<project>` staged the existing bundle with `git add --all`, and so did one made at `kept-review-heads/`. C59 covers the first path once #1175's list is in place. In the second one, the path is only `heads.bundle`, and the pattern in #1175's test plan, `kept-review-heads/heads.bundle*`, doesn't match it.
- Why it matters: the next `wfctl store state` could push that bundle. test-plan.md § Assumptions says "nothing is exposed in between", which doesn't hold for this setup.
- Response: add a run to C59 where the bundle is there before the state folder is pinned at the project's private folder. For a pin at the bundle's own folder, either match that path too or list the setup in the threat model as accepted.
- Deferred: it can wait because someone has to pin the state folder inside `wfctl-private` after a bundle exists, and make a repository with a remote there.

### TR-042 · MINOR · open

- Confidentiality: no. It's about what this PR can claim.
- About: O56, O57, C58, C59, § Completion criteria
- Evidence: test-plan.md § Completion criteria says "Every planned case passes in `uv run wfctl verify`". § Assumptions says that if this branch merges first, C58 and C59 wait for #1175's code, and plan.md says "We expect this branch to merge first". Both can't hold in that order. #1175's test plan already promises a case like C59, but none like C58.
- Why it matters: with the expected order, the criterion can't be met, and nobody is named to write C58. The issue has an acceptance criterion for each case.
- Response: say in the criterion that C58 and C59 are left out if this branch merges first, and ask #1175 to add C58 beside the case it already promises.
- Deferred: it can wait because the plan already says this PR names both cases as not yet shown, and C22 shows that the store sends no bundle today.

### TR-043 · MAJOR · fixed

- Confidentiality: no. A removal could wait on a stalled Git call.
- About: O63, C66
- Evidence: test-plan.md § Obligations O63 says a stalled Git call "is stopped at the caller's time limit and counts as a refusal". test-plan.md § Cases C66 says only "Run again with a Git call that stalls past a shortened limit, and it refuses there too", in a home folder that already tracks the file. Git's normal answer in that folder is already a refusal, so the result is the same whether or not the call is stopped. In a throwaway repository with Git 2.43.0, a wrapper waited 3 seconds and then ran Git, with a limit of 0.5 seconds:
  1. With the file tracked, as in C66, code with no time limit refused after 3 seconds, so it passes.
  2. With a file that's ignored and not tracked, the same code accepted, so the case would fail. Code with the limit refused after 0.5 seconds.
  3. Code that reads a timeout as a yes failed in both folders, so C66 already catches that mistake.
- Why it matters: a test written from C66 can pass with code that ignores the time limit, and the removal would then wait for as long as Git does. spec.md FR-014 says "If a step takes longer than its time limit, wfctl treats it as a failure". C17 stalls a Git step while the bundle is written, which is a different call. It's MAJOR and not BLOCKER because O63 states the right outcome, and C66 does run a stalled call.
- Response: C66 now runs the stalled call in a second home folder that ignores the file and doesn't track it. It checks that the writer function accepts there without the stall, and that with the stall it refuses before the stalled call would have ended. A prototype ran this setup with Git 2.43.0, a 3-second stall, and a limit of 0.5 seconds. Code with the limit refused after 0.5 seconds. Code with no limit accepted after 3 seconds, and code that reads a timeout as a yes accepted after 0.5 seconds, so C66 fails on both.

### TR-044 · MINOR · fixed

- Confidentiality: yes. Git could stage a bundle in a home repository that already tracks it.
- About: O63, C66
- Evidence: test-plan.md § Cases C66 has a run with "`GIT_DIR` and `GIT_WORK_TREE` both set to another clone". The bundle's folder is outside that clone, so Git never answers yes there. With Git 2.43.0 and no variable dropped, `git check-ignore` exited 128 for the full path and 1 for the relative one, and plan.md counts both as a refusal. With `GIT_DIR` set to the other clone and `GIT_WORK_TREE` set to the home folder, it exited 0, which is the wrong yes that PR-067 in plan-review.md describes.
- Why it matters: that run passes with code that drops neither variable. It's MINOR because the `GIT_INDEX_FILE` run does exit 0 without the fix, so C66 still fails on code that drops no variables. Only code that drops `GIT_INDEX_FILE` and keeps the other two would pass.
- Response: C66 now sets `GIT_DIR` to the other clone and `GIT_WORK_TREE` to the home folder. A prototype ran this setup with Git 2.43.0, from the bundle's folder and from the top of the home folder, with a full path and a relative one. Code that drops only `GIT_INDEX_FILE` accepted each time, so C66 fails on it. Code that drops only the other two accepted in the `GIT_INDEX_FILE` run, so C66 fails on that too. Code that drops all three refused in both runs.

## Disagreements

1. The issue's last criterion, marked "Should", asks for `0f30e3ab` to be kept before 2026-12-23, and the plan has no row for it. That isn't a gap in the tests, since it's a one-time action.
2. spec.md FR-007 says missing means "neither the clone nor a bundle has it". With `bundle-elsewhere`, a head whose bundle someone deleted from this machine is listed as not kept instead. This review accepts that, since O45 cites plan.md for it and O11 still covers a head no earlier list gives as kept.
3. No source asks wfctl to tell the user that the list on disk was damaged. It counts as no list, and wfctl writes a new one. This review reports no gap, since the plan states the outcome.
4. If the first checkout's bundle can't be read, C63 lists the second checkout's heads as `old-bundle-unreadable`. The shared list then gives the first checkout's heads as not kept too, though their bundle is intact. This review reports no gap, since spec.md § Edge Cases and data-model.md both state it.
5. If a removal gives up on the lock, data-model.md can list a head that only the other checkout has as `missing`. The removal that holds the lock writes its list afterward and corrects it, unless it's killed. This review reports no gap, since no bundle is lost.
6. plan.md § Git calls says every call goes through one helper in `_kept_heads.py`, but the `git check-ignore` call is in `core/_private.py`. plan.md doesn't say which variables that call drops or where its time limit comes from. This review reports no gap in the test plan, since O63 states the outcome, and FR-014, FR-019, and plan.md's rule that any Git failure is a refusal support it. PR-067 in plan-review.md covers the missing text in plan.md.
7. #1175's rules for the shared functions match this plan on the path, the folder that's checked, the order, the ignore file, and what happens in a broken repository. Its C70 runs the same setups against its own commands. Its `.checkouts` file covers only which reports can be sent, so it doesn't affect a bundle.
8. #1175's test plan has no row for inherited variables or a stalled call in the writer function. O63 says whichever branch merges first shows it, so this matters only if #1175 merges first. This review reports no gap here, since the two sessions coordinate that row.

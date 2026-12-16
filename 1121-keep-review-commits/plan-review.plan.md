# Implementation Plan: Keep review commits when a worktree is removed

**Branch**: `1121-keep-review-commits` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md`

## Summary

When a worktree is removed, the hook saves every review head that `main` on the remote doesn't have into one Git bundle in the branch's private folder, outside the state repository. A list in the state folder gives each head a state and names the commits a restore needs. The bundle stays on the machine, and no outcome changes whether the removal goes ahead.

One new module in the `evidence` package does the work, and the removal hook calls it between two steps it already has.

## Technical Context

**Language/Version**: Python 3.11 and 3.13
**Primary Dependencies**: Git, through `subprocess`. No new package.
**Storage**: The bundle in #1175's private folder, and the list in the branch's state folder, described in `data-model.md`
**Testing**: `pytest` with real repositories under `tmp_path`, then `ruff`, `mypy`, the release note check, and the import check
**Target Platform**: Linux and macOS
**Project Type**: CLI
**Performance Goals**: Less than 5 seconds added for 9 heads. The Git part took 135 ms (R8).
**Constraints**: Never stop a removal, never change a ref in the clone, never push, and don't edit `wfctl/core/_paths.py` or `wfctl/session/_state_store.py`. Keep the change as small as these allow.
**Scale/Scope**: At most a few dozen heads for each branch

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `test-plan.md` names the cases, and `wfctl verify` runs the five checks.
- [x] Complexity is justified: the temporary repository is the one added mechanism, and its record says why the simpler path isn't enough.
- [x] Ownership is stated: wfctl works out each head's state at removal, because the agent can't once the commits are gone. The maintainer decides whether a bundle can leave the machine.
- [x] Imports follow the Context Map: the module is in `evidence`, imports `_review` from the same context, and `cli.py` calls it through the package.
- [x] `testing-policy.md`: each new behavior commits its failing test before its code.
- [x] `review-commits-kept-in-bundle.md`: every caught form in its threat model has a case (I1 and I2 in C22, I3 in C23, I4 in C26, I7 in C24, I9 in C59, I10 in C58, I11 in C25 and C57). The file reads proposed until the maintainer runs the accept command.

## Approach

### The module

`wfctl/evidence/_kept_heads.py` exports these functions through the package:

1. `keep_review_heads(repo_root, agent_dir, branch)` does the work and returns a `KeptHeads` value: each head's state, the bundle's path, the count of unreadable records, and whether the list was written. It returns `None` when the branch has no review runs and no bundle.
2. `is_review_bundle(path)` says whether a path in a repository names a bundle or a partial copy of one, such as `<branch>/kept-review-heads/heads.bundle`. #1175's list of protected paths calls it. If this branch merges first, the function ships with #1175 instead, since nothing here calls it.
3. `kept_heads_lines(result)` turns that value into the lines in `contracts/removal-output.md`. It reads only the value, so a test can check the wording with no repository.

### The steps

1. **Read the heads.** Read `reviews/*/runs/*/run.json` under the state folder, for every group folder, configured or not. A `head` has to be a string of 40 or 64 hex characters before Git sees it. Anything else counts as an unreadable record.
2. **Find `main` on the remote** with `trunk_refs()` (R2). With none, no new head can be kept.
3. **Open the temporary repository** in the system's temporary folder, readable only by the user, with the clone's object format (R1, R7). Delete it at the end, whatever happened.
4. **Read the old bundle** into it, if there is one, with `git bundle unbundle`, and create a ref for each head it prints. If Git can't, stop here with `old-bundle-unreadable`. `git fetch` isn't enough: it accepted a bundle cut to half its size when the clone still had the commits, and only `unbundle` refused it.
5. **Sort the heads** into the states in `data-model.md`, checking that each candidate is whole (R3). If neither the clone nor the old bundle has a head, and the list already on disk gives it as `kept` or `bundle-elsewhere`, it becomes `not-kept` with the code `bundle-elsewhere`. See "The list on a second machine". A list that can't be read, or that isn't in the expected shape, counts as no list.
6. **Stop if nothing is new.** An existing bundle stays as it is.
7. **Check the folder.** Pass the bundle's own folder, `kept-review-heads/`, to the shared writer function in "Keeping bundles outside the state repository". It runs the checks, and then creates the folder with mode 0700. If it refuses or fails, write no bundle. Then lock `heads.lock` in that folder with `flock`, and hold the lock until step 10 is done. If `heads.bundle` changed since step 4, go back to step 4 with the lock held, since another removal wrote it in between. If the lock isn't free within 10 seconds, write no bundle, and use the code `bundle-in-use`.
8. **Write the new bundle** inside the temporary repository. A nonzero exit from `git bundle create` is a failure. Then read the whole file with `git bundle unbundle`, and compare the heads it prints with the ones expected.
9. **Replace the old bundle.** Copy the new one to a file with a unique name, `heads.bundle.<random>`, in the bundle's folder with mode 0600, and move it into place with `os.replace`. On any failure before the move, delete the copy and leave the old file alone.
10. **Write the list** with `write_atomic`, reading `needs` from the header of the bundle that's now in place (R5).

A failure in steps 2 to 9 becomes a reason code on the heads it affects, and step 10 still runs. Git's error text is never saved or printed, apart from an unexpected Python error in the hook's own warning.

### Git calls

Every call goes through one helper in the module, except the trunk lookup. It drops an inherited `GIT_DIR` and the variables like it, along with the ones that change how Git reads a path (`GIT_LITERAL_PATHSPECS` and its relatives), turns off replace refs, reads no prompt, and takes its time limit from what's left of the 60 seconds. It runs `git bundle` only inside the temporary repository, and no call reaches a network.

`trunk_refs()` runs its own Git calls, each with its own limit of 10 seconds. The module takes only the ref's name from it, and reads the commit through the helper, so an inherited `GIT_DIR` can't supply another repository's `main`.

### The hook

`worktree_remove_cmd` in `wfctl/cli.py` gets one helper, `_keep_review_heads`, shaped like `_record_span`. It's called after `_record_span` and before `_store_state_at_removal`, on the normal path and in the catch-all (R9). It catches `Exception`, prints one warning, and returns.

`_store_state_at_removal` and `store_state_cmd` don't change, and neither does the store, since the bundle isn't in the repository they commit.

A refused removal exits before that point, so it writes nothing.

### Docs and release note

1. `docs/reference.md` gets a section on kept review commits: where the bundle is, how to restore it, what Git prints when a commit is missing, and that it can hold sensitive work. The `hook` row in the command table mentions the step.
2. `changes/1121.addition.md` says what a user will notice.

### Keeping bundles outside the state repository

The bundle's folder is `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/kept-review-heads/`. #1175 decides the part up to `<branch>`, and `WFCTL_STATE_DIR` doesn't change it. Both branches share two functions in `wfctl/core/_private.py`, as agreed with the #1175 session on 2026-12-15:

1. The path function works out the branch's private folder and creates nothing. Readers use it, including the worktree guard, which reads the last review run on every `gh pr create`.
2. The writer function takes the exact folder a file goes in, such as `kept-review-heads/` or `reviews/<group>/runs/<n>/`, and the file's name. It runs the checks below and creates the folder only if they pass.

We expect this branch to merge first, so it adds both functions and their tests. If #1175 merges first, it adds them and this branch uses them. Neither branch waits for the other.

wfctl calls the writer function before it writes a bundle, and again right before it moves the bundle into place. The function resolves every link in the folder's path and then checks it:

1. The folder can't be inside the state folder or `$XDG_STATE_HOME/wfctl`, the two places the state repository's top folder can be. Each folder above it is compared by identity (`os.path.samefile`) rather than by name, so a link or a different spelling can't hide a match. If it's inside, the reason is `inside-state-repo`.
2. If any other Git repository contains the folder, Git has to ignore the bundle's path (`git check-ignore`). This covers a home folder that is itself a repository, one that already tracks the bundle, and another shell that pins its state folder inside the private one. If Git doesn't ignore the path, the reason is `not-ignored`.

The order matters, because each step protects the next one:

1. Run check 1 before creating anything. Otherwise, if `wfctl-private` is a link into the state repository, wfctl would write its ignore file there.
2. Create `wfctl-private/` with mode 0700 and write its `.gitignore`, which holds `*`.
3. Run check 2. If the ignore file doesn't exist yet, Git doesn't ignore the path, so the first write under a home folder that is a repository would be refused.
4. Create the bundle's folder. A refusal in step 1 or 3 therefore never leaves that folder behind.

Check 2 has three more rules:

1. The folder may not exist yet, so Git runs from its nearest existing parent.
2. The call leaves out `--no-index`. With that option, Git reports a bundle it already tracks as ignored, and wfctl would write to it.
3. wfctl looks for a `.git` file or folder in each parent to tell whether a repository contains the folder. It can't use Git's exit code for that, because Git exits 128 both when there's no repository and when the repository is broken. If a parent has a `.git` and Git fails for any reason, wfctl refuses.

Checking the branch's private folder isn't enough. In a throwaway test of 14 setups, that check missed two: a state folder pinned to `kept-review-heads/` itself, and a link from `kept-review-heads/` into the state repository. Git then staged the bundle in both. Checking the bundle's own folder caught every setup where Git could stage it, with and without the ignore file.

**Bundles don't inherit permission to sync.** #1175 has two separate lists, and a bundle is on only one of them:

1. *Files the store can send* from the private folder: review reports and held findings. A bundle is never on this list, whatever `sync_security_findings` says or GitHub answers.
2. *Protected paths* in the state repository: files the store unstages, and stops a push for. A bundle's path is on this list, through `is_review_bundle`. No version of wfctl puts a bundle there, so it matters only if someone copies or commits one by hand. Whichever branch merges second adds that line.

This change therefore adds no check to the store. The store's staging, its listing of outgoing commits, its push addresses, and its rebase belong to #1175, which needs them for review reports. wfctl recognizes a bundle by its path, so it doesn't catch a copy someone saved under another name (I5).

### The list on a second machine

The list syncs and the bundle doesn't, so a branch removed on two machines has one list and a bundle on each. If the second removal marked the first machine's heads as missing, an analysis would treat commits it can still restore as lost.

Step 5 keeps them apart with its own reason code:

| Code | Printed as |
| --- | --- |
| `bundle-elsewhere` | an earlier removal kept them in another bundle |

It prints as a `couldn't keep` line, without the sentence about Git deleting commits. The next removal on the first machine reads its own bundle and marks those heads as kept again. A bundle someone deleted from this machine gets the same code.

A pinned state folder (`WFCTL_STATE_DIR`) does the same thing on one machine. Every branch then shares one list, while each branch has its own bundle. The reason says "another bundle" because the bundle can be another branch's or on another machine. #1212 gives each branch its own folder there, which ends this case.

We didn't write one list for each machine, because a reader would have to combine them, and the file name would put a machine's name in a synced folder.

## Failure and recovery

| What fails | What's left |
| --- | --- |
| The hook is killed partway | The old bundle, and possibly a partial copy under a unique name in the ignored folder. It blocks no later run. Git's own lock file is in the temporary repository, which may stay in the system's temporary folder, readable only by the user. |
| Two removals of one branch name at once | This needs a second clone, or another checkout whose folder has the same name. The lock in step 7 lets one removal write at a time. The second one then reads the bundle the first one wrote, so neither bundle is lost. If it waits more than 10 seconds, it leaves the bundle alone and lists its new heads as not kept. The system releases the lock when a process ends, so a killed removal never blocks a later one. |
| The private folder is inside the state repository, or a repository above it doesn't ignore it | No bundle is written there. An older bundle stays as it is, and the new heads are listed as not kept with the reason. |
| Two checkouts have main folders with the same name, such as `~/work/api` and `~/oss/api`, and each removes a branch with the same name | They share one private folder and one state folder. The second removal reads the first bundle before it writes anything. If it can't, because its clone lacks the `main` commits that bundle needs, it leaves the bundle alone and lists its own heads as not kept, with `old-bundle-unreadable`. If it can, the new bundle holds both checkouts' heads. Neither case loses the first checkout's bundle, and the lock covers two removals at the same moment. |
| `git gc` runs during the build | `git bundle create` or the check in step 8 fails, and the heads are reported as not kept. |
| A Git call is stopped at its time limit | The old bundle. The temporary repository is deleted with the lock Git left in it, so the next removal isn't blocked. |
| The state store fails | Unchanged from today. The list is on disk and goes out with the next store. |

## Order of work

1. The module's tests and code: reading heads, sorting them, writing the bundle and the list.
2. The two shared functions for the private folder, with their own tests and the threat model's cases.
3. The second removal and the old bundle.
4. The hook's wiring and output.
5. The docs, the release note, and the two walkthroughs.

Each step commits its failing tests first.

## Project Structure

### Documentation (this feature)

```text
1121-keep-review-commits/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/removal-output.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── evidence/
│   ├── __init__.py      # three new exports
│   └── _kept_heads.py   # new
├── core/
│   └── _private.py      # shared with #1175; whichever merges first adds it
└── cli.py               # the removal hook's new step
tests/
├── test_kept_heads.py   # new
├── test_private.py      # new, the shared functions
└── test_worktree_remove.py
docs/reference.md
changes/1121.addition.md
```

**Structure Decision**: One module in `evidence`, since review records belong to that context. `cli.py` is wiring and may call any context's package. The private folder's two functions go in `core`, since #1175 needs them from two contexts and any context may import `core`.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| None | | |

There's no constitution file, so the gates above replace it, as the template allows.

## Reassessment

The entries below from PR-010 to PR-053 describe checks this plan no longer has. They stay as the record of why the bundle moved. The last entry, "TR-035", is the current choice.

### PR-010

1. **Outcome**: no sync wfctl runs uploads a bundle. FR-018 requires it, and the accepted threat model names both syncs (I1 and I2).
2. **Mechanism**: each fix protected the case the finding named. The first design protected a bundle only while writing one. The next protected the removal's store, but only for the removing branch when Git couldn't answer, and left out the command that runs the same store.
3. **Earlier corrections**: PR-001 and PR-010 both assumed that the removal is the only thing that syncs and that its own branch's bundle is the one at risk. `git add -A` in a throwaway repository staged another branch's unprotected bundle, so the second assumption is false. `store_state` has two callers in `cli.py`, so the first one is too.
4. **Alternatives**: we could add the check to `wfctl store state` and widen the failure rule as two more patches. We didn't choose this because a third caller would reopen the gap. Putting the check inside `store_state` would cover every caller, but `_state_store.py` is being changed by #1175 and #1212. Moving bundles out of the state repository would remove the risk, and the record leaves that to later work.
5. **Verification**: C35 to C39 and C41 to C43 cover both callers, both branches, and each way the check can fail. C45 fails if anything in `wfctl/` calls `store_state` without the gate. C42 and C43 also cover the gap PR-029 found, and C46 covers a state folder inside a larger repository.

PR-029 found one more way to a wrong yes. The gate asked Git for a list of unprotected bundles and read an empty list as safe, and an inherited variable can empty that list. The gate now starts from the bundles its own search found and needs Git to name each one as ignored or tracked, so silence is a no.

**Choice**: redesign. One gate stands in front of both stores, and it stores only on a confirmed yes for every bundle. It moves no boundary and changes no accepted record or threat model.

### PR-033

The fourth review found two more MAJOR findings in the gate, PR-033 and PR-034, and the last round's corrections caused both, at least in part. The maintainer asked for this reassessment before any other review.

1. **Outcome**: no sync wfctl runs uploads a bundle (FR-018, I1, and I2), and everything else is still saved (FR-016). The acceptance criteria keep the bundle in the branch's state folder.
2. **Mechanism**: the gate predicts what the store will do. It works out the repository, searches its folders, and asks Git what a later `git add -A` would take. Each review found a case where the prediction and the store can differ.
3. **Earlier corrections**: all of them assumed the check has to run before the store, from `cli.py`. `_commit` in `_state_store.py` already lists what it staged before it commits, so the assumption is false. In throwaway repositories with Git 2.43.0, dropping the new bundles from that list with `git update-index --force-remove` left both out of the commit, kept them on disk, and committed the other files. One was another branch's partial copy. The result was the same in a repository with no commits, and with `GIT_LITERAL_PATHSPECS` or `GIT_ICASE_PATHSPECS` set.
4. **Alternatives**:
   1. Keep the gate and write down the store's repository rule. It's the smallest edit, but wfctl then has two copies of that rule, which is how this family keeps growing.
   2. Move bundles to the private folder #1175 adds. It also protects them from the user's own sync script. We didn't choose this now because it changes the first acceptance criterion and the main record, and #1175's code isn't written.
   3. Check inside the store, between staging and committing. The store drops each bundle from what it staged, commits the rest, and prints a line. If it can't drop one, it commits nothing.
5. **Verification**: C35 to C38, C41, and C46 change to test the store itself, C42, C43, and C45 are withdrawn, and C48 to C53 are new. PR-033 to PR-036 and PR-038 no longer apply, since there's no second repository lookup, no folder search, and no `git check-ignore` call before a store. The exception to FR-016 is needed only when the store can't drop a bundle.

**Choice**: redesign, with the third alternative. The maintainer approved it on 2026-12-15 and asked for two more things: it has to catch bundles that were already staged, and bundles in commits that haven't been pushed. A check on staging alone can't see a bundle in an earlier commit, so the store also checks the commits it's about to push. The #1175 session agreed the edit, and its changes to the listing command and the unstaging are in the section above. "Keeping bundles out of the state store" replaces the gate described under PR-010.

### PR-030

PR-030, PR-034, and PR-035 were all about the gate acting outside the store's repository: searching folders the store never commits to, with no time limit and no test that showed the boundary.

1. **Outcome**: a store changes nothing in a repository wfctl doesn't own (`state-commit-needs-own-repo.md`).
2. **Mechanism**: the gate ran its own search, so it needed its own rule for where to stop.
3. **Earlier corrections**: each one narrowed the search. All of them assumed a search was needed.
4. **Alternatives**: the same three as PR-033.
5. **Verification**: C46 checks that nothing in the larger repository changes.

**Choice**: redesign, the one PR-033 describes. The checks run only after the store has accepted its repository, and nothing searches folders.

### PR-051

PR-051, PR-055, and PR-058 were all about a file name that isn't UTF-8 stopping a store that has no bundle.

1. **Outcome**: everything the removal saves today is still saved (FR-016).
2. **Mechanism**: the store's Git runner decodes output strictly, and the plan adds two listings that could go through it.
3. **Earlier corrections**: the first one covered the list of outgoing files and assumed it was the only new listing. The comparison before a rebase is the second.
4. **Alternatives**: we could change the shared runner to accept such names everywhere. We didn't choose this because the runner also serves the spec store, and the store's own list of staged files already fails on such a name today, which is outside this change.
5. **Verification**: C54 puts such a name in an unpushed commit and on the upstream, so both listings read one.

**Choice**: keep the design. The plan adds no third listing of file names outside the store's own.

### PR-053

PR-053, PR-057, and PR-060 were all about what `_outgoing_files` returns and how it reads Git's output.

1. **Outcome**: no push sends a commit that adds or changes a bundle (FR-018 and I9).
2. **Mechanism**: the helper has to return each path with its commit, and Git arranges that output differently for a merge and for an ordinary commit.
3. **Earlier corrections**: the first one added the commit to what the helper returns and left the command as it was. The next one described the output from ordinary commits and assumed a merge's was the same. A test showed it isn't.
4. **Alternatives**: we could describe both layouts and keep the empty field as the marker. We didn't choose this because the helper would still depend on the layout. Running one Git command for each commit would also work, but a first push can have thousands of commits.
5. **Verification**: C50 has a merge that adds only the bundle and a merge that changes nothing after the commit that adds it. Five shapes passed in a throwaway repository.

**Choice**: redesign how the output is read. The commit line starts with `/`, which no path can, so the layout no longer matters.

### TR-035

TR-035, TR-036, and TR-037 were three more ways a bundle could leave the machine. The maintainer asked for this reassessment before any other review.

1. **Outcome**: no bundle leaves the machine through wfctl (FR-018), and everything the removal saves today is still saved (FR-016).
2. **Mechanism**: the bundle was inside a repository that wfctl commits and pushes, so wfctl had to find every way Git could send it.
3. **Earlier corrections**: PR-010, PR-030, PR-033, and PR-053 each closed the ways that were known. All of them assumed the bundle had to be in the state folder, because the issue's first acceptance criterion said so. A restore works from any path, so the feature never needed that.
4. **Alternatives**: we could fix the three findings where they are, or push nothing if any commit in the history holds a bundle. We didn't choose the first because each round had found another gap. We didn't choose the second because one bundle committed by hand would stop every later store.
5. **Verification**: C57 checks every supported setup, C58 checks that report sync doesn't send a bundle, and C59 checks a bundle that's already in the state repository. The cases for the old checks are withdrawn.

**Choice**: redesign. The bundle moves to #1175's private folder, and the checks in the store are gone. The maintainer approved it on 2026-12-15.

## Open for the maintainer

1. **PR-033, where the check runs.** The maintainer decides whether this branch can move the check into `_state_store.py`, once the #1175 session agrees.
   - Answered 2026-12-15 by the maintainer, in the #1121 session: yes, after coordinating with #1175. Bundles stay local until #1175 authorizes and verifies a remote. They stay out of committed and outgoing history, including bundles already staged. If confidentiality can't be established, wfctl refuses the sync and says why, without blocking a removal.
2. **TR-035, where the bundle is kept.** The maintainer decides whether the bundle can move out of the state folder, which changes the issue's first acceptance criterion.
   - Answered 2026-12-15 by the maintainer, in the #1121 session: yes. Bundles stay local and never sync, even when report sync is authorized. Reuse #1175's location and path, but not its permission to sync. The list stays in the state folder. Remove the store checks that are no longer needed, and preserve protections for sensitive files already exposed or committed. This replaces the answer to item 1 about where the check runs.

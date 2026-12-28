# Pull Request

## Summary

A maintainer studying past defects can now check out the exact commit a review read, even after the branch was rewritten and its worktree removed. Each review records the commit it read. If a fix is later dropped or squashed, no branch contains that commit, and Git deletes it after about two weeks. In the #1042 evaluation, 45 of 68 such commits were already gone.

When a worktree is removed, wfctl now saves those commits in one Git bundle for the branch, in a private folder on the same machine. It also writes a list of what was kept, what was already missing, and what couldn't be kept. A failure prints a warning and never stops the removal.

### Before / After

```
BEFORE
  review reads commit A ──► A is squashed away ──► worktree removed
                                                        │
                                     Git deletes A after about two weeks

AFTER
  review reads commit A ──► A is squashed away ──► worktree removed
                                                        │
                    ┌───────────────────────────────────┴──────────┐
                    ▼                                              ▼
     private folder (never synced)                  state folder (syncs as before)
     kept-review-heads/heads.bundle                 kept-review-heads.json
     the commits that main doesn't have             A: kept, missing, not-kept, or on-main
```

The removal prints what happened:

```
✓ kept 8 discarded review commits in <private folder>/kept-review-heads/heads.bundle
  This file stays on this machine. It can hold discarded code or credentials, so don't share it.
⚠ 2 review commits were already missing: 354d668, 1e3be1b
```

## Capabilities delivered

- Removing a worktree keeps every commit its reviews read that `main` on the remote doesn't have.
- Removing the same branch name again keeps the earlier commits too.
- The list says which commits were lost before the removal, so an analysis can tell "lost" from "never existed".
- `docs/reference.md` shows how to restore a commit in any clone, and how to delete the refs afterward.

## Limitations and decisions

1. **A bundle is lost if the machine is.** wfctl never syncs one, even if the project lets its review reports sync, since it can hold discarded code or credentials. The maintainer chose this.
2. **The warning can undercount.** If wfctl can't open a folder that holds several review runs, it says one commit isn't listed. Every other commit is still kept. #1273 tracks the wording.
3. **The macOS case is simulated.** On a disk that ignores case, one folder can have two spellings. A test stands in for that disk, and nobody has run it on macOS.
4. **One unusual setup isn't fully covered (TR-041).** If someone points the state folder at the private folder after a bundle is there, and makes it a Git repository, their own `git add --all` can stage the bundle. wfctl's own store still refuses to commit it. TR-041 is still marked open in the test plan's review.
5. **The agent answered four questions in the spec without asking anyone.** The maintainer can overrule any of them:
   1. A kept commit that later reaches `main` drops out of the next bundle.
   2. If nothing needs keeping, an old bundle stays as it is.
   3. A commit that only the old bundle holds is listed as kept.
   4. If the new bundle fails, the old commits are listed as kept only when wfctl can read the old bundle.
6. **Ten planned test obligations were withdrawn.** Please confirm the reasons hold. The first design kept bundles in the state folder, and these covered the checks it needed there:
   1. O40, O41, O48, O50, O51, O52, O53, and O54: the store has no bundle check, since the bundle isn't in the repository it commits.
   2. O42: O57 covers a bundle that's already in the state repository.
   3. O47: O25 covers `wfctl store state`.

The other open items in the test plan's review (TR-007, TR-008, TR-009, TR-023, and TR-042) now have tests.

## Validation

`uv run wfctl verify` passed in full at b9bcdee8, on Linux with Python 3.13. The tests below are in `tests/test_kept_heads.py` unless another file is named:

- **A commit can be restored.** `test_a_dropped_commit_restores_in_a_fresh_clone` restores it at its original SHA in a clone that never had it. `test_a_restore_without_a_needed_commit_names_one_on_the_list` checks the failure when the clone lacks a commit it needs.
- **A bundle never syncs.** `test_the_store_sends_the_list_and_never_the_bundle`, `test_a_project_that_syncs_reports_still_sends_no_bundle`, and `test_a_bundle_put_in_the_state_repository_is_never_sent` use a throwaway state repository with a remote. `test_no_setup_lets_the_state_repository_stage_a_bundle` runs 14 folder setups.
- **A failure never stops a removal or loses an earlier bundle.** `test_a_head_that_cant_be_kept_gives_a_fixed_reason`, `test_a_bad_new_bundle_never_replaces_the_old_one`, and `test_an_error_while_keeping_review_commits_costs_nothing_else` in `tests/test_worktree_remove.py`.
- **Two removals at once keep both sets of commits.** `test_overlapping_removals_keep_both_sets_of_heads`.

Negative case: with the store's bundle rule turned off, all three forms of `test_a_bundle_put_in_the_state_repository_is_never_sent` fail.

Run by hand in throwaway repositories, at 1ca0b64d:

1. The documented fetch and switch restored a discarded commit at its original SHA in a fresh clone. In a clone without a needed commit, Git exited 1 and named the commit on the list.
2. In a copy of this repository's history, a removal took 299 ms with 9 discarded commits and 215 ms with none. Each was timed once.

Six error paths have no test of their own, such as Git failing to start. Each gives a reason that another test already checks.

## Engineering details

1. **Bundles stay outside the state repository.** The first design kept them in the state folder and checked every way Git could send one. Eight rounds of plan review kept finding another way, so the maintainer moved them to the private folder #1175 added.
2. **wfctl builds the bundle in a temporary repository.** Git only bundles commits that a ref names. Creating those refs in the clone was simpler, but every worktree shares that clone, and an interrupted removal would leave refs behind.
3. **A bundle leaves out what `main` has.** With the full history, a bundle is 10 MB, compared with 1.3 - 97 KB without it. The cost is that a restore needs the `main` commits the list names.
4. **We didn't push the commits to a ref on `origin`,** because this repository is public and the push would publish discarded work.
5. **The removal hook now ignores an inherited `GIT_DIR`.** A Git hook can export one that names another clone, and the removal would then have read the wrong repository.

### Needs a spec?

Yes. It changes what a worktree removal does and adds stored state, a bundle and a list for each branch.

### Moves a boundary?

Yes. `docs/architecture/review-commits-kept-in-bundle.md` decides that wfctl keeps discarded review commits in a private folder and never syncs them. `docs/architecture/design/1121-bundle-built-in-scratch-repo.md` covers how the bundle is built. The maintainer accepted both.

Contexts: evidence-and-derivation, session-continuity

- `brainstorm.software-design` doesn't apply to `session-continuity`: The removal hook gains one call before it stores the state folder, and no session module is restructured.

## Related work

- Closes #1121
- #1273 is the follow-up for the warning that undercounts.
- #1175 added the private folder this uses.
- #932 covers state folder cleanup. wfctl doesn't delete old bundles.
- #1088 is the defect analysis that can read what this keeps.
- The commit #1121 asked to keep by 2026-12-23, `0f30e3ab`, is already pinned by hand in the maintainer's clone.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KazJLvk6NiuN7AuCE5cTyT


<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

<!-- coderabbit-ai-generated:v1 -->

## Summary by CodeRabbit

- **New Features**
  - Removing a worktree now attempts to preserve review commits that are missing from remote `main` in a local Git bundle. The removal report indicates which commits were kept or could not be preserved. Preservation failures do not prevent worktree removal.
- **Documentation**
  - Added guidance for restoring preserved commits and notes that bundles are not synced. Bundles may contain discarded code or credentials, so handle them carefully.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->
## Goal

When a worktree is removed, every commit a review group reviewed is still readable afterward, including commits the final branch no longer contains. The maintainer running a periodic defect analysis can check out the exact head each review read.

## Context

Each review run records the commit it reviewed as its head. If the branch is later rewritten, such as when a review fix is dropped or squashed, that head is no longer reachable from the branch. It survives only as an unreachable object in the clone where it was made, and `git gc` prunes it after two weeks by default.

Currently, nothing keeps those commits. The #1042 evaluation found 68 review heads between `ef0f26be` and `c45d4750` that the merged branches don't contain. 45 of them are already gone, and 23 are still in one local clone only. One of them, `0f30e3ab` from #1101, is the discarded correction #1101's retrospective needs, and it can be pruned as early as 2026-12-23.

This means a defect analysis can see that a review ran, but not what the review read, once the clone is cleaned up.

## Visualization

```
review run.json  ──head──▶  0f30e3ab   (no branch, tag, or reflog)
                                │
                     git gc after 14 days
                                ▼
                             pruned
```

An SVG is pending because wfctl can't attach one yet (#1090).

## Scope

Covers:
1. Keeping each review head that `main` doesn't have, at worktree removal, in one Git bundle for the branch, in a private folder outside the state repository.
2. Recording in the branch's state folder which heads were kept, which were already missing, which couldn't be kept and why, and which `main` commits a restore needs.
3. Documenting how to restore a bundle in another clone.

Doesn't cover:
1. Transcripts, which stay local (#1042 finding 3).
2. Heads already pruned before this lands.
3. Any deletion or retention policy for the state repository.
4. Syncing bundles to another machine, even in a project that lets its review reports sync (#1175).

Dependencies: #1175 defines the private folder and the code that finds it. Whichever of the two merges first adds that code. #932 (state folder cleanup) and #1088 (periodic defect analysis) read what this keeps.

## Decisions and constraints

Verified: the worktree removal hook (`wfctl hook worktree-remove`) commits and pushes the state dir when it is its own Git repository, and only warns when the push fails (`state-commit-needs-own-repo`, checked 2026-12-10).
Verified: each review run's `run.json` records its head, and 23 heads in the sample range are reachable from no ref in this clone (`docs/architecture/scans/1042-evaluation.md`, finding 3, PR #1120).
Verified: one bundle for each branch, without the commits `main` has, is 1.3 - 97 KB for the 30 heads pinned in the maintainer's clone, across six branches. One with the full history is 10 MB (2026-12-15).
Verified: in a fresh clone of `main` that had none of those 30 commits, all six bundles restored, and each head checked out at its original SHA (by hand, 2026-12-15).
Verified: `git add --all` skips a bundle in a folder whose `.gitignore` ignores everything, so a user's own sync script skips it too (2026-12-15).

Decided by the maintainer (2026-12-15):

1. wfctl writes one Git bundle for each branch, in #1175's private folder for that branch (`$XDG_STATE_HOME/wfctl-private/<project>/<branch>`), outside the state repository. The list of heads stays in the state folder and syncs. We didn't choose a ref pushed to `origin` because this repository is public, so it would publish discarded work.
2. The bundle leaves out history `main` already has, and wfctl records the exact commits a restore needs.
3. wfctl treats every bundle as sensitive, since it can hold discarded code, credentials, or security fixes. Bundles never go to the public source repository, and no sync wfctl runs includes one, even if the project turns on `sync_security_findings`.
4. Worktree removal otherwise works as it does today, with no new remote or sync. Storage and sync are coordinated with #1175.

This means a bundle is lost if the machine is.

Layouts to cover:
1. A state dir that is its own Git repository, and one that isn't. The bundle goes to the private folder in both, and the hook says where.
2. A head that is already missing from the clone. The hook records it as missing, keeps the others, and the removal goes ahead.
3. A pinned state folder or a link that puts the bundle's folder inside the state repository. The hook writes no bundle and says why, and the removal goes ahead.
4. A clone where wfctl can't find `main` on the remote. The hook reports that it can't tell which commits a restore would need, and the removal goes ahead.

The bundle must not block a removal. A failure warns, the same as a failed state push.

## Acceptance criteria

- [ ] Removing a worktree whose review runs name a head `main` doesn't have leaves a bundle in the branch's private folder, outside the state repository, that `git bundle verify` accepts and that contains that head. Verified by a test that removes a worktree after rewriting a reviewed commit.
- [ ] A head that is already missing is listed as missing in the state folder, and the removal exits 0. Verified by a test.
- [ ] A branch whose review heads are all on `main` writes no bundle. Verified by a test.
- [ ] In a fresh clone of `main` that has none of the discarded commits, the bundle restores, and every kept head checks out at its original SHA. Verified by a test that clones the source repository after the removal.
- [ ] The state folder lists the exact `main` commits the bundle needs, and they match the ones `git bundle verify` requires. Verified by a test.
- [ ] Restoring in a clone that lacks one of those commits fails and names the missing commit. Verified by a test.
- [ ] If the bundle can't be written, or `main` can't be found on the remote, the hook prints why, the state folder records those heads as not kept, and the removal exits 0. Verified by a test for each.
- [ ] `wfctl store state` and the removal hook never commit or push a bundle, even with `sync_security_findings` on and a private remote, and the list of heads still syncs as the rest of the state does. Verified by a test against a throwaway state repository with an upstream.
- [ ] In every supported setup, including a pinned state folder, a linked folder, and a home folder that is a repository, wfctl writes a bundle only where the state repository can't stage it. Otherwise it writes none, and the removal exits 0. Verified by a test for each setup.
- [ ] A bundle someone put in the state repository by hand, at its usual path, isn't committed or pushed. Verified by a test.
- [ ] Should: `0f30e3ab` is kept before 2026-12-23, by hand if this hasn't landed.

## References

- #1042 and PR #1120: the evaluation that measured the gap (finding 3) and proposed this (recommendation item 1).
- #982: added the state push at worktree removal.
- #728: reviews surviving a rewrite of reviewed commits, which changes how many heads end up unreachable.

## Changes since filing

2026-12-15: The maintainer moved bundles out of the state folder and into #1175's private folder. The first design kept them in a folder that syncs, and eight review rounds of the plan kept finding another way Git could send one. Restoring works as before. Scope, Decisions and constraints, and the acceptance criteria say so, and two criteria are new.

2026-12-15: The maintainer chose a Git bundle for each branch, kept on the local machine until #1175's policy covers it. Scope and Decisions and constraints say so, replacing the open choice and the size assumption. The acceptance criteria measure heads against `main` instead of the branch, and five new ones cover recovery, failures, and keeping bundles local (https://github.com/aamarin/wfctl/issues/1121#issuecomment-7739305990).
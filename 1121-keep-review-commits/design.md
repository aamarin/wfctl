# Discarded review commits stay readable after a worktree is removed

Contexts: evidence-and-derivation, session-continuity

## Problem Statement

The maintainer can check out every commit a review read, even after the worktree is removed and the branch was rewritten. A periodic defect analysis can then see what the review saw.

Currently, a discarded commit stays only in the clone where it was made, and Git deletes it after about two weeks. In the #1042 evaluation, 45 of 68 discarded review heads were already gone.

## Recommended Direction

When a worktree is removed, wfctl saves the discarded review commits in one Git bundle for the branch, in a private folder outside the state repository. A bundle is a single file that Git can fetch from as if it were a remote. The maintainer chose this on 2026-12-15.

The removal hook does the following, after it has allowed the removal and before it stores the state folder:

1. It reads the commit each review run recorded.
2. It sorts each head into one of four states: already on `main`, kept, already missing, or not kept with the reason.
3. It writes the bundle, leaving out what `main` on the remote already has.
4. It checks the bundle, and only then replaces an older one.
5. It writes the list of heads, with the exact `main` commits a restore needs.

What the user sees:

```
✓ kept 8 discarded review commits in <private folder>/kept-review-heads/heads.bundle
  This file stays on this machine. It can hold discarded code or credentials, so don't share it.

⚠ 2 review commits were already missing: 354d668, 1e3be1b

⚠ couldn't keep 3 review commits (can't find main on the remote)
  The removal goes ahead. Git deletes them from this clone after about two weeks.
```

If every review head is on `main`, or the branch had no review, the hook prints nothing.

To restore, the user runs `git fetch <bundle> 'refs/kept-review-heads/*:refs/kept-review-heads/*'` in any clone that has the listed `main` commits, and then checks out a head by its SHA. If a `main` commit is missing, Git refuses and names it. No new wfctl command is needed.

## Boundaries and Ownership

1. wfctl decides which heads were kept, at removal. The agent can't work it out later, since the commits may be gone.
2. The maintainer decided that a bundle never leaves the machine through wfctl. wfctl can't tell whether a commit is sensitive, so it treats every bundle as sensitive, and the setting that lets review reports sync doesn't apply.
3. #1175 decides where the private folder is. This feature uses the same code to find it.

| Context | Change |
| --- | --- |
| `evidence-and-derivation` | Reads the review heads, and writes the bundle and the list |
| `session-continuity` | The removal hook calls it before it stores the state folder. The store doesn't change. |

The bundle goes in `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/kept-review-heads/`, which only the user can read. Before writing it, wfctl resolves every link and refuses if that folder is inside the state repository, or inside another repository that doesn't ignore it. Since Git never sees the bundle, the store needs no check for it. The list stays in the state folder and syncs as `run.json` does, since it holds only SHAs, states, fixed reason codes, and the bundle's path inside the private folder. It doesn't name the review group, so it never links a commit to a security review. The SHAs stay in because `run.json` already syncs them.

`docs/architecture/review-commits-kept-in-bundle.md` holds the decision and its threat model. It's proposed, and the maintainer accepts it.

## Software design decisions

- docs/architecture/design/1121-bundle-built-in-scratch-repo.md — the bundle is built in a temporary repository, so the shared clone never changes

`session-continuity` needs no design record, since the hook gains one call.

## Key Assumptions to Validate

Checked on 2026-12-15:

- [x] Bundles are small: 1.3 - 97 KB for 30 heads across six branches.
- [x] All 30 heads checked out at their original SHA in a fresh clone of `main` that had none of them.
- [x] `git add --all` skips the bundle and takes the list.
- [x] A second removal keeps the first one's commits, even after Git pruned them from the clone.

Still assumed:

- [x] #1175 and this feature agree on two functions for the private folder, in `wfctl/core/_private.py`. One works out the path, and the other checks a folder and creates it. Agreed 2026-12-15.
- [ ] #1207 and #1212 keep `run.json`'s `head` field, and wfctl finds the runs through the existing lookup. If the location changes, only that lookup changes.
- [ ] Building the bundle doesn't noticeably slow a removal. Measure it on a branch with 9 heads.

## MVP Scope

One PR:

1. The bundle and the list, written by the removal hook.
2. The printed lines above, for each outcome.
3. A section in `docs/reference.md` on restoring a bundle, with the warning about what it can hold.
4. A test for each acceptance criterion and each form in the threat model, in throwaway repositories with a throwaway state folder.
5. A release note.

## Not Doing (and Why)

- Keeping the bundle in the state folder. That was the first design, and the store then needed a check for each way Git could send it. The maintainer approved the move on 2026-12-15.
- Syncing bundles, even in a project that syncs its review reports. A bundle holds the discarded code itself.
- A restore command. Git's own fetch does it.
- Scanning commits for credentials. A scan that misses one would make a bundle look safe, so every bundle is treated as sensitive.
- Deleting old bundles. #932 covers cleaning up state folders.
- Saving commits while the worktree is still open. Git keeps them for about two weeks, so a branch that stays open longer can lose some before removal. The hook reports those as missing.

## Open Questions

None.

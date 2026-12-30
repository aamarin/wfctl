---
status: proposed
supersedes: 1384-private-sync-reuses-spec-store
governs: evidence-and-derivation
---

# The private sync commits on the remote's latest version

## Context

If the user names a private repository, wfctl sends a copy of each measurement there (`measurements-stay-private.md`). The user names it by the path of a clone, and the clone is theirs to work in.

Previously, wfctl copied the files into the clone and used the spec store's steps to stage, commit, merge, and push them. This means anything the user had done in the clone could change what was sent. Three reviews in a row found a new case, such as an ignore rule, an `assume-unchanged` flag, or a file the user had stopped tracking without committing that yet. In some of those cases, wfctl sent two of a measurement's three files and reported success.

## Verified

Checked with Git 2.43 in scratch repositories, unless a file is named:

- With its own `GIT_INDEX_FILE` and an empty `GIT_WORK_TREE`, `git update-index --add` stages a file the clone ignores or leaves out with a sparse checkout. The clone's index, files, and branch don't change.
- In that setup, Git reads `.gitattributes` from the index, which holds the remote's version. A filter the remote's version names still runs when the clone's copy of `.gitattributes` is deleted.
- `git cat-file --filters` doesn't run that filter when it reads a file back. `git checkout-index` does.
- If `.gitattributes` names a filter the clone doesn't define, `git update-index` stores the file unchanged and exits 0. The same happens when the filter's command is a relative path and the filter isn't marked `required`, since the command isn't in the temporary folder.
- `git fetch` with a branch name also updates the clone's record of that branch, such as `origin/main`, and fails if another process is updating it. With `--refmap=`, it doesn't update it.
- When a small fetch is cut off, the clone can keep the commit without its files. Another `git fetch` of the branch downloads what's missing.
- If the clone has a `git replace` for a commit, Git reads the other commit in its place. With `GIT_NO_REPLACE_OBJECTS` set, it reads the original.
- `git commit-tree` ignores `commit.gpgSign`, and signs when it's given `-S`. If the key can't be read, it exits 1 and makes no commit.
- `git update-index` runs the clone's `post-index-change` hook even on another index. `git push` runs `pre-push`.
- When two commits have the same parent, the second push is rejected. When the remote's branch moves during a push, the remote refuses that one too ("cannot lock ref").
- Each collection adds a record of itself that no later collection drops (`_collect.py`, `_records.py`).

## Assumed

- Two machines never start a collection of one branch in the same second. Each collection is named by its start time in seconds, so two with the same name would look like one. A machine that measured the branch in that second would falsify this.
- The remote refuses a push whose parent isn't its latest commit. Git's own server does this. A host that accepts one anyway would falsify it.

## Direct baseline

Keep sending through the clone with the spec store's steps, and add a check for each state of the clone that changes what's sent. The last version had checks for ignored and flagged files.

## Decision

wfctl builds the commit apart from the clone's files, on top of the remote's latest commit, and pushes only that commit. From the clone, it uses the remote's address, the Git settings, and the object database.

One attempt runs these steps:

1. Ask the remote for its branch's latest commit, and fetch it. wfctl fetches even when the clone has that commit, since a fetch that was cut off can leave a commit without its files. The branch is the upstream of the one the clone has checked out.
2. Read that commit into a temporary index, with a temporary folder as the working copy. Both are in the clone's `.git` folder, which only holds what the clone already has.
3. Read each branch's three measurement files from this machine, under that branch's lock.
4. Compare them with the remote's copy, and leave out a branch that must not be replaced.
5. Add the other branches' files to the temporary index, and make one commit whose parent is the commit from step 1.
6. Push that commit without forcing.

### Concurrent pushes from several machines

The remote accepts a push only if the commit's parent is still its latest commit. If two machines push at once, one is accepted, and the other is refused and starts again from step 1. Measurements for different branches are in different folders, so both end up on the remote.

Two syncs on one machine work the same way. They share no index or files, and the fetch doesn't update the clone's record of the remote branch, so they don't need a lock between them.

### Rejected pushes, retries, and duplicates

If a push fails, wfctl asks the remote for its latest commit again:

1. The remote has moved, and doesn't have our commit: another sync was first. wfctl starts again from step 1, up to 5 times, and then reports a failure.
2. The remote has our commit: the push arrived and only the answer was lost, so the measurement counts as sent. If the remote has more than one push address, wfctl reports a failure instead, since another address can have refused it.
3. The remote hasn't moved, or can't be reached: trying again would fail the same way. wfctl reports Git's message, and the next sync tries again.

A retry never sends a second copy. Each attempt compares the files with the remote's latest version, and makes no commit when they're all there.

### Protection against overwriting newer measurements

Before wfctl replaces a copy, it compares the collections recorded in both. If the remote's copy has one this machine doesn't, wfctl leaves that copy in place, names the branch, and exits 1. It does the same when it can't read the remote's copy. The comparison uses the commit that becomes the parent, so a copy that arrives later makes the push fail, and the next attempt compares again.

wfctl reads this machine's files after it has the remote's commit. As a result, a slower sync never sends older files over the ones a faster sync on the same machine sent.

On this machine, two collections of one branch can overlap. A collection reads its sources before it takes the branch's lock. If another collection saved the branch in the meantime, it reads them again, up to 5 times, and then fails without saving.

### Atomic publication

The three files go in one commit, and a push of one commit to one branch either arrives or doesn't. The remote never has part of a set.

wfctl reads the three files under the branch's lock, which each collection holds while it writes. The summary is written last, with the hash of its records. If the hash doesn't match, the collection was cut short, and wfctl leaves that branch out. The lock is on a file open for writing, since Linux needs that on a network (NFS) disk.

### Commit signing, Git hooks, and repository policies

| Setting | What happens |
| --- | --- |
| `commit.gpgSign` | wfctl signs the commit with the user's key. If signing fails, nothing is sent. |
| `.gitattributes` filters | They run if the clone defines them, as the remote's latest version names them. If a required filter fails, nothing is sent. If any other filter is missing or fails, the file is sent unchanged. |
| `pre-push` hook | It runs, and can refuse the push. |
| `pre-commit`, `commit-msg`, and other commit hooks | They don't run. They check the clone's files and index, and the commit isn't made from those. |
| Rules on the remote, such as a protected branch or required signatures | They apply. wfctl reports a refusal and never works around it. |
| Ignore rules | They don't apply. The user asked for these files to be stored there. |

### The user's working copy and staged changes

wfctl doesn't change the clone's files, index, branch, stash, or an unfinished merge, and none of them change what's sent. The branch the clone has checked out decides only where the measurements go, which is that branch's upstream. The clone can be behind the remote after a sync, so the user sees new measurements after a `git pull`. As with any push, Git updates the clone's record of the remote branch.

The user's own unpushed commits stay unpushed.

## Diagram

```text
          baseline                              decision

stable    ┌────────────┐                        ┌────────────┐
          │ spec store │                        │ spec store │
          └────────────┘                        └────────────┘
            ▲        ▲ calls                      ▲        ▲ reads its Git settings
     calls  │        │                     calls  │        │
volatile  ┌─┴───────┐┌┴─────────────┐           ┌─┴───────┐┌┴─────────────┐
          │ store   ││ private sync │           │ store   ││ private sync │
          │ specs   │└──────┬───────┘           │ specs   │└──────┬───────┘
          └─────────┘       │ reads and writes  └─────────┘       │ commits (new)
                            ▼                                     ▼
                     ┌──────────────┐                      ┌──────────────┐
                     │ clone's files│                      │ remote's     │
                     │ and index    │                      │ latest commit│
                     └──────────────┘                      └──────────────┘
```

The graphs have the same number of arrows. The sync's last arrow moves from the clone's files and index, which the user changes at any time, to a commit, which never changes. A new Git setting or a new state of the clone then changes nothing in the sync. The cost is a second set of steps that commit and push.

## Considered

- Add another check to the baseline. We didn't choose this because each check covers one state of the clone, and three reviews each found one more.
- Clone the private repository into a folder of wfctl's own. We didn't choose this because it needs a second copy of the user's repository, and the settings the user made in their clone, such as a signing key, wouldn't apply.
- Download a fresh temporary copy of the private repository for each sync. We looked at this again after the last security reviews, because an unfinished download, a lock, and a replaced commit in the user's clone had each stopped a sync or changed what it sent. A fresh copy has none of these. We didn't choose this because the user's signing key, sign-in settings, and `pre-push` hook are set in their clone and wouldn't apply, and every sync would download the repository's latest version. Fetching on every sync closes the last known case with less code.
- Use `git worktree add` to make a temporary checkout. We didn't choose this because it checks out every file in the repository and adds an entry to the user's clone that a killed sync leaves behind.
- Force the push, with a check on the remote's latest commit (`--force-with-lease`). We didn't choose this because a plain push already refuses to replace a newer commit, and wfctl never needs to remove one.
- Merge the remote's records into this machine's. We didn't choose this because a branch measured on two machines isn't a case the maintainer asked for, and keeping both copies loses nothing.
- Hold one lock while a collection reads its sources. We didn't choose this because every sync would then wait for the slowest branch's logs and tracker calls.

## Consequences

A repository that encrypts its files isn't supported. If its filter is missing from the clone, or is a relative path that isn't marked `required`, the measurement is stored unencrypted, and wfctl reports it as sent. Anyone who can read the repository can then see the user's prompt times. The maintainer deferred support for these repositories to #1443, and `docs/reference.md` tells the user not to use one.

If the clone is on a disk that ignores case, two branches whose names differ only in case, such as `Feat` and `feat`, share one temporary folder. wfctl can then store one branch's measurement under both names and report both as sent. It also needs wfctl's private folder to be on a disk that respects case. The copies on the user's machine stay correct. Nobody has reproduced this, and the maintainer deferred it.

Every sync makes one more network call than it needs when nothing has changed on the remote.

If the user checks out another branch in the clone, the next sync sends every measurement to that branch's upstream.

A repository that relies on a commit hook, such as one that adds a line to each message, gets commits without it. If the remote requires that line, it refuses the push, and wfctl reports why.

If the user force-pushes the private branch back to an older commit while a sync is running, the sync can put the removed commits back. This needs both to happen within a few seconds.

If the remote has two push addresses and only one accepts a push, that run reports a failure, but the next one says everything is sent. This gap is described in #1436.

If the remote fetches from one repository and pushes to another, wfctl compares with the one it fetches from. The next sync is then refused until that one has the pushed commit, and wfctl reports it.

A failed sync leaves unused objects in the clone, and Git removes them on its own.

## Verification

- Tests put the clone in each state that a review or the prototype used, and compare the remote's three files with this machine's. They also check that the clone's files, index, and branch are the same afterward.
- Tests push from a second machine between two steps of a sync, and find both measurements on the remote.
- Tests refuse a push, lose the answer to one, and run the sync again, and find one commit.
- Tests sign with a real SSH key, with a key that's missing, and with a filter that changes the stored content.
- Nobody has tried this with an NFS disk, a remote that fetches from one repository and pushes to another, a GPG key that asks for a passphrase, `git-crypt`, Git LFS, or a hosted Git service's rules. The tests use a local bare repository.

## Log

- 2026-12-28  proposed  — #1384: the maintainer approved committing directly on the remote's latest version, after the state of the clone changed what was sent in three reviews

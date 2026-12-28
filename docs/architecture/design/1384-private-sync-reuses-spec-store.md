---
status: proposed
governs: evidence-and-derivation
---

# The private sync reuses the spec store's commit and push

## Context

A measurement has to reach a private repository the user names (`measurements-stay-private.md`). wfctl already commits and pushes a folder in another repository, for the spec store. The maintainer asked for existing storage to be reused where practical, and for no new publication subsystem.

## Verified

- `_spec_store.store(spec_dir, branch, repo_root)` commits one folder, merges the upstream, and pushes without forcing (`wfctl/_spec_store.py`).
- It accepts any folder directly under the top of another repository's checkout. `layout` returns `store` there, because `owns_branch` passes for a different repository.
- It runs without prompting, with a 60-second limit on each network call, and a lock that makes a second store wait.
- An unchanged folder produces no new commit.
- `core.open_private_folder` creates a folder only the user can read, and refuses one a repository could commit.

## Assumed

- One `measurements/` folder for every project and branch causes no merge conflicts, since each branch writes only its own files. Two machines measuring one branch break this, and the Decision says what the sync does then.

## Direct baseline

Write a second module with its own `git add`, `commit`, `fetch`, `merge`, and `push` for the private repository.

## Decision

The sync copies each measurement from the private folder into `measurements/<project>/<branch>/` in the user's checkout, using the spec store's function on the `measurements` folder. That function runs the copy under its own lock, so two syncs can't mix their files. The messages it prints name the private repository instead of the spec store.

The three files of a measurement always go together, and a sync never replaces data this machine doesn't have:

1. Each branch's private folder has a lock file, `.lock`. Whoever reads or writes the three files holds it, so branches don't wait for each other. It's a file and not the folder, since Linux needs a file open for writing to lock it on a network (NFS) disk.
2. A collection reads its sources before it takes the lock. If another collection saved the branch in the meantime, it reads them again, up to 5 times, and then fails without saving.
3. A collection writes the summary last, with the hash of its records. The sync checks that hash, so it can tell a finished measurement from one that was cut short.
4. The sync compares the collections recorded in both copies. If the private repository's copy has one this machine doesn't, the sync leaves it there.
5. Before the commit, the sync asks Git which of the copied files it would leave out. If it would leave out one of the three, none of that branch's files are committed.

The sync names each branch it leaves out for one of these reasons, sends the others, and exits 1.

## Diagram

```text
          baseline                              decision

stable    ┌────────────┐                        ┌────────────┐
          │ spec store │                        │ spec store │
          └────────────┘                        └────────────┘
               ▲ calls                            ▲        ▲ calls
               │                                  │ calls  │
volatile  ┌────┴──────┐  ┌──────────────┐  ┌──────┴────┐ ┌─┴────────────┐
          │ store     │  │ private sync │  │ store     │ │ private sync │
          │ specs     │  │ + its own git│  │ specs     │ │ (new)        │
          └───────────┘  └──────────────┘  └───────────┘ └──────────────┘
```

The decision has one arrow more and one copy of the git code fewer. A change to how wfctl pushes without a prompt edits one place instead of two.

## Considered

- Write the git steps again, as in the baseline. We didn't choose this because a fix to one copy would miss the other.
- Hold one lock while a collection reads its sources. We didn't choose this because every sync would then wait for the slowest branch's logs and tracker calls.
- Compare each record's time to decide which value is newer. We didn't choose this because a record holds when something happened, and not when wfctl read it.
- Merge the private repository's records into this machine's. We didn't choose this because a branch measured on two machines isn't a case the maintainer asked for, and keeping both copies loses nothing.
- Use the state store's code. We didn't choose this because it commits everything in its repository, and the user's private repository can hold unrelated work.

## Consequences

The push sends every unpushed commit on the private checkout's branch, including the user's own. The reference page says so.

## Verification

- A test syncs to a scratch repository twice and finds one commit.
- A test runs a second sync halfway through the first one's copy and finds a matching set of files in every commit.
- A test leaves another file uncommitted in the checkout and finds it still uncommitted afterward.
- A test fails the push, runs the sync again, and finds the measurement on the remote once.

- A test runs one collection while another reads, and finds the newer values afterward.
- A test replaces the remote's copy as a second machine would, and finds it unchanged after this machine syncs.
- A test has Git ignore or skip each of the three files, and finds none of them sent.
- No test has an NFS disk. One makes `flock` refuse what the Linux manual says it refuses there, so real use on NFS is unconfirmed.

A sync waits for a branch that's being written, for up to 10 seconds, and then sends the others without it.

## Log

- 2026-12-28  proposed  — #1384: the maintainer asked for existing storage to be reused

---
status: proposed
governs: history-selection, selected-repos
---

# A starting copy is a new repository with one new commit

## Context

An evaluated agent starts each task from the code as it was before the task began. `private-history-selection.md` requires that the starting copy holds no later Git objects, borrows none from another repository, and names no source repository.

The original commit also carries personal data, such as the author's name and the commit message. Its ID is a search key, so an agent with network access could look it up in a public repository and find what came next.

## Verified

- `git fetch --depth 1 <source> <commit>` into an empty repository brought one commit, and `FETCH_HEAD` recorded the source's path.
- `git commit-tree` on the fetched commit's tree, with a neutral author and no parent, gave a new commit with the same tree ID. After the ref moved to it and `git gc --prune=now` ran, `git cat-file -e` couldn't find the original commit.
- After that, `git fsck` reported nothing, and a search of `.git` found no mention of the source's path.
- When two reserved tasks changed the same file, the second one's starting copy held the first one's answer.

## Assumed

- The source repository has every object the tree needs. In a partial clone, reading one can start a download, so the fetch runs with the network off (`core.offline_git`) and the task is reported as unable to be replayed.
- An evaluated agent doesn't need the project's earlier history to do the task. If #1306 finds that it does, this record is replaced.

## Direct baseline

`git fetch --depth 1` into an empty repository, then delete `FETCH_HEAD`. The agent works on the original commit.

This meets the three rules in the architecture record. It still hands over the author's name, the commit message, and the original commit ID.

## Decision

wfctl fetches the one commit into an empty repository, makes a new parentless commit from its tree with a fixed author, date, and message, and removes the original commit. The files are byte for byte the same.

wfctl writes no starting copy in three cases, and the report counts each one:

1. The task's first commit has no parent, or the parent is missing.
2. A commit in the starting point's history belongs to the same task family, so the answer is already in the code.
3. A commit in the starting point's history has only a doubtful link to the task. The developer settles the link in the scope, and then the task can be used.

wfctl also lists the earlier reserved tasks whose commits are in the starting point's history. The list uses the tasks' opaque IDs. It goes in `details/` and on the screen, and not in the starting copy.

## Diagram

```
baseline                               decision

original repository                    original repository
      │ one commit                           │ one commit
══════╪═══ private folder ═══          ══════╪═══ private folder ═══
      ▼                                      ▼
┌──────────────────────┐               ┌──────────────┐
│ starting copy        │               │ fetched tree │
│ original commit:     │               └──────┬───────┘
│ ID, author, message  │                      │ same files
└──────────────────────┘                      ▼
                                       ┌──────────────────────┐
                                       │ starting copy        │
                                       │ new commit (new)     │
                                       └──────────────────────┘
```

The two graphs differ by one step, which stops three things from crossing into the starting copy: the commit ID, the author, and the message. The change this absorbs is a new kind of commit data that shouldn't cross, such as a signature or a note. In the baseline, each one needs its own removal. In the decision, only the tree crosses, so there's nothing to remove.

## Considered

- **The direct baseline.** We didn't choose this because it hands over the author, the message, and an ID an agent can search for.
- **`git archive` unpacked into a new repository.** We didn't choose this because `export-ignore` and `export-subst` in `.gitattributes` change what it writes, so the files could differ from the real codebase.
- **Keep the earlier history and cut the later part.** We didn't choose this because the earlier history holds work the developer excluded, along with names and messages.
- **`git clone --shared`, as fault runs use** (`880-fault-copy-is-shared-clone.md`). We didn't choose this because the copy borrows the original's objects, including the later ones.

## Consequences

The evaluated agent can't run `git log` or `git blame` to learn why code is the way it is, which a developer could do. Every condition in the evaluation has the same limit, so the comparison stays fair, but the results say less about work that depends on history.

The files are unchanged, so a name, a link, or a repository address inside them is still there. The skill and the report say so.

## Verification

- A test plants an answer in a later commit, a review file, and a backport, then searches every object in the starting copy for it.
- A test compares the starting copy's tree ID with the original's.
- A test copies the starting copy to another folder, deletes the original repository, and runs `git status` and `git fsck` there.
- A test reserves two tasks on one file, and asserts that the second one's entry lists the first.

## Log

- 2026-12-22  proposed    — the user approved the structure in the #1304 design session, with starting copies allowed to hold earlier reserved work

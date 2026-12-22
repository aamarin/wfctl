---
status: proposed
governs: history-selection
---

# The history split runs apart from Git and the disk

## Context

`wfctl history select` reads a developer's Git history, decides which side of the cutoff each task family belongs to, and writes the private files. `private-history-selection.md` requires every commit to end up in exactly one of included, reserved, excluded, or unresolved, and requires the same task groups from any checkout of the same repository.

The rules for that decision are the part most likely to change, and a mistake in them can leak an answer. If the rules are mixed with the code that runs Git and writes files, a leak can start in any of the three.

## Verified

- With a `Dev` alias in one worktree's `.mailmap` and a `Stranger` alias in another's, `git log --format=%aE main` gave `d@x` in the first and `s@x` in the second for the same commit. Git's answer can depend on the checkout it runs in.
- `git rev-parse HEAD` gave different commits in two worktrees of one repository.
- In a shallow clone, `git log --format=%P` printed no parents for the oldest commit, while `git cat-file -p` still listed one. The first command hides a missing parent.
- A commit with 2025-03-01 as both of its dates, made on top of a commit dated 2025-07-01, showed the later commit's answer in its patch's surrounding lines. With a cutoff between the two dates, the dates alone would send it to learning.

## Assumed

- The facts about every commit in a scope fit in memory, since they leave out patches. A scope with millions of commits would break this.

## Direct baseline

One function walks the commits. For each one, it asks Git for the author, date, and patch, decides where the commit belongs, and writes its file before it moves to the next.

A task family can't be placed until all of its commits are known, so this function would have to move or delete files it already wrote when a later commit turned out to be a backport. An interrupted run would leave an answer in the learning folder.

## Decision

`select` runs three steps in order:

1. **Read.** Git is asked for facts about each commit in the scope: its ID, parents, both dates, raw author, coauthors, message links, patch ID, and changed paths. This step makes no decisions. It reads parents with `git cat-file`, and it accepts only full ref names, so `HEAD` is refused.
2. **Split.** One function takes the scope and those facts, and returns where every commit belongs and why. It runs no Git and opens no file. It checks that the four totals add up to the number of commits read, and fails if they don't.
3. **Write.** The split is saved as private files in a new folder, which gets its final name only after every file is written.

A family goes to learning only if both dates on every commit in it are before the cutoff, and is reserved only if they're all after. Any other family crosses the cutoff and is left out of both. A commit that descends from a reserved commit is also kept out of learning, whatever its dates say.

The printed counts come from the split's result, never from counting files.

## Diagram

```
baseline                                 decision

stable                                   ┌──────────────────┐
                                         │ split rules (new)│
                                         └──────────────────┘
                                            ▲ gives     │ gives
                                            │ facts     ▼ the split
          ┌───────────────────┐          ┌──┴───┐   ┌───────┐
volatile  │ select            │          │ read │   │ write │
          │ (rules inside)    │          └──┬───┘   └───┬───┘
          └──┬─────────────┬──┘             │ runs      │ writes
             │ runs        │ writes         ▼           ▼
             ▼             ▼               Git     private files
            Git      private files
```

The two graphs differ by one box and by what the rules depend on. In the baseline, the rules sit in the same code as two outside dependencies, Git and the disk. In the decision, they depend on neither. The change this absorbs is a new splitting rule. In the baseline, it can affect how files are written and removed. In the decision, it changes one function.

## Considered

- **The direct baseline.** We didn't choose this because a family is known only after the last commit is read, so writing during the walk puts files in place before their side is certain.
- **A database the three steps share.** We didn't choose this because one run reads the history once, and nothing queries the result afterward.
- **Only the dates decide the side.** We didn't choose this because a commit's dates can be older than the work under it, as the test above shows.

## Consequences

The rules can be tested with plain values, so a test for an unusual date or link needs no repository. The cost is that the read step has to collect every fact the rules might need before any rule runs. A new rule that needs a new fact changes two steps.

Keeping descendants of a reserved commit out of learning also leaves out some changes that never showed the answer. The report counts them, and a later selection with another cutoff can still use them.

## Verification

- A test runs `select` from the `main` checkout and from a linked worktree of the same made-up repository, and compares the two results.
- A test interrupts the write step and asserts that no selection is left under its final name.
- A test asserts that the module holding the split rules imports neither `subprocess` nor `pathlib`.

## Log

- 2026-12-22  proposed    — the user approved the structure in the #1304 design session

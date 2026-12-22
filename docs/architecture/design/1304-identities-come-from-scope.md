---
status: proposed
governs: history-selection, selected-repos
---

# Only the scope says who an author is

## Context

A developer often commits under several names and emails, and coding agents commit as authors or coauthors. wfctl has to know which commits are the developer's own. If it guesses, it can credit someone else's work to them, or read history they didn't mean to share.

Git has its own answer for aliases, the `.mailmap` file. #1304 lists it as a reference, and requires the same task groups from any checkout.

## Verified

- Two worktrees of one repository had different `.mailmap` files checked out. `git log --format=%aE main` gave `d@x` in one and `s@x` in the other for the same commit.
- With `-c mailmap.blob=main:.mailmap`, both gave `d@x`.
- `--format=%ae`, which ignores `.mailmap`, gave `alias@x` in both.

## Assumed

- A developer can list their own aliases once the report shows them which authors it couldn't place. Someone with dozens of old addresses would find this slow.

## Direct baseline

Use Git's mapped author with `mailmap.blob` set to the trunk's `.mailmap`, and match the result against one address the developer gives.

## Decision

wfctl reads each commit's raw author and coauthors, and compares them with the lists in the scope. The scope has three lists: the developer's own names and addresses, the coding agents', and other people the developer recognizes. `.mailmap` is ignored.

1. If the author is the developer and there's no coauthor, the commit is theirs.
2. If an author or coauthor is a listed agent, the commit is excluded as written with an agent.
3. If another listed person is the author or a coauthor, the commit is excluded as someone else's or shared work, and counted apart from agent work.
4. If anyone on the commit is in none of the lists, the commit is unresolved.

The unresolved authors are written to `details/`, where the developer can read them and add the ones that are theirs. The screen shows only how many there are.

## Diagram

```
baseline                              decision

.mailmap on trunk     scope           scope: people and agents (new)
      │ maps            │ one               │ names everyone
      │ aliases         │ address           │
      ▼                 ▼                   ▼
  ┌───────────────────────┐          ┌────────────────┐
  │ who wrote this commit │          │ who wrote this │
  └───────────────────────┘          │ commit         │
              ▲                      └────────────────┘
              │ mapped author               ▲ raw author
             Git                           Git
```

The two graphs differ by one source. The baseline has two answers to who an alias belongs to, and anyone who can commit to the repository can change one of them. The decision has one, and only the developer writes it. The change this absorbs is an edit to `.mailmap`, which changes the groups in the baseline and nothing in the decision.

## Considered

- **The direct baseline.** We didn't choose this because an edit to a file in the repository would add an identity the developer never authorized. It would also change the split with no change to the scope.
- **Suggest aliases from `.mailmap` in the private report.** This is sound and could save the developer time. We left it out because the unresolved list already shows the same addresses, and it can be added later without changing the scope.
- **A list of known coding agents inside wfctl.** We didn't choose this because it would be out of date as soon as a new agent appears, and an agent missing from it would count as an unknown person. The skill can suggest common agent addresses for the scope instead.

## Consequences

The first run on a real history often reports many unresolved commits. The developer adds their aliases and authorizes the scope again, so a useful result usually takes two runs.

An agent's work with no trace of it in the author or coauthor lines is credited to the developer. wfctl can't see that, and the report says so.

## Verification

- A test runs `select` from two worktrees with different `.mailmap` files, and compares the results.
- A test gives one commit each to an alias, a human coauthor, a listed agent, and an unlisted author, and asserts that each has its own reason in the report.

## Log

- 2026-12-22  proposed    — the user approved the structure in the #1304 design session

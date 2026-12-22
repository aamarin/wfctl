---
status: proposed
governs: history-selection
---

# Only firm evidence joins commits into a task family

## Context

One change can appear as a commit, a fixup, a cherry-pick, and a backport. If they're counted apart, one choice looks like four. If one of them is missed, the answer to a reserved task can end up in the learning material or in a starting copy.

The two mistakes pull in opposite directions. Joining too little leaks answers, and joining too much merges unrelated work and leaves less history to learn from.

## Verified

- A clean cherry-pick kept the original's patch ID, `9b400ceac0e0`. A port with one nearby line changed got a different one, `a698a77bc90b`.
- `git patch-id` printed nothing for an empty commit, so two empty commits would match if the missing value were compared.

## Assumed

- Two commits with the same patch ID are the same change. Two people making the same one-line edit independently would break this. The result is one family instead of two, which leaks nothing.
- Most backports carry a cherry-pick note, a shared Gerrit change ID, or an identical patch. Where a team's don't, more links are doubtful, and the report shows how many.

## Direct baseline

Join commits with the same patch ID, and ignore every other sign. A port with any adjustment then looks unrelated, so its answer can go to learning with no warning.

## Decision

Each link between two commits is either certain or doubtful. Certain links join commits into one family:

1. The same patch ID, when there is one.
2. A `cherry picked from commit` line that names a commit in the scope.
3. A `fixup!` or `squash!` subject that matches exactly one earlier commit.
4. The same Gerrit `Change-Id`.
5. A link the developer lists in the scope.

Everything weaker is doubtful, such as the same subject and author with a different patch, a fixup that matches several commits, or a cherry-pick note that names a commit outside the scope. wfctl flags a doubtful link and never joins the two. While it's doubtful, it has two effects:

1. If one end is reserved, the other end is kept out of learning.
2. If one end is reserved and the other is in the history of its starting point, the reserved task is left out of evaluation.

The developer settles a doubtful link in the scope, by listing the two as related or as separate. That changes the scope, so they authorize it again.

## Diagram

```
baseline                           decision

  same patch ID                      certain link      doubtful link (new)
       │ joins                            │ joins            │ flags
       ▼                                  ▼                  ▼
  ┌──────────┐                       ┌──────────┐     ┌───────────────┐
  │ family   │                       │ family   │     │ kept apart,   │
  └────┬─────┘                       └────┬─────┘     │ and held out  │
       │                                  │           └──────┬────────┘
       ▼                                  ▼                  │ settled by
  learning or reserved               learning or reserved ◄──┘ the developer

  anything else: treated as          nothing: treated as
  unrelated, with no warning         unrelated
```

The two graphs differ by one path. In the baseline, a weak sign and no sign have the same result. In the decision, a weak sign has its own path, which holds the work out until the developer answers. The change this absorbs is a new kind of link, such as a merge tool's own footer. It's added to one of the two lists, and what each list does stays the same.

## Considered

- **The direct baseline.** We didn't choose this because an adjusted backport would leak its answer without a warning.
- **A similarity score with a threshold.** We didn't choose this because nobody can say which threshold is right for a repository they haven't measured, and a score gives the developer nothing to check.
- **Join doubtful links too.** We didn't choose this because commits that share a subject such as "fix tests" would merge unrelated work into one family.
- **Ask the agent to judge doubtful links.** We didn't choose this because it would have to read the reserved work to judge it.
- **Leave every reserved task with a doubtful link out of evaluation.** We didn't choose this because a doubtful match that isn't in the starting copy or the learning material can't show the agent an answer, and evaluation tasks are scarce.

## Consequences

A history with few notes in its messages has more doubtful links, so more work is held out until the developer settles it. The report shows the count, so the developer can tell whether it's worth the time.

If two commits solve the same problem with nothing connecting them, wfctl can't tell. The architecture record states that limit.

## Verification

- A test for each certain link joins two commits into one family, and a near miss for each one doesn't.
- A test adjusts a backport of a reserved commit, and asserts that it's flagged and absent from learning.
- A test puts a doubtful match in a reserved task's starting point, and asserts that no starting copy is written until the scope settles the link.
- A test gives two empty commits to the split, and asserts that they aren't joined.

## Log

- 2026-12-22  proposed    — the user approved the structure in the #1304 design session, and asked that a link that could expose an answer stay out of evaluation until it's resolved

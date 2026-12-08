# A bug

A bug issue says what goes wrong, under which conditions, and what should
happen instead. Read this file only when the issue is a bug.

**Context opens on the failure as a user meets it.** Give the command or step,
what it printed or did, and what it should have done. Quote the output as it
printed rather than describing it.

**Describe the whole class, not the one case you met.** If the bug is "a
`search:` line reads `none` when the backend crashed", the issue is every
outcome that can read as `none` without being one. Name the class in Scope, and
give the case you met as its example.

## When the fix touches a guard, stored state, or an input someone can edit

Escaped defects most often came from an issue that answered none of these
questions. Answer each in Decisions and constraints, or in Scope where it
limits the work:

1. **Every layout it runs in.** Name each setup the code meets, such as the
   main checkout and a linked worktree, a spec folder inside the repository and
   one outside it, or an attended and an unattended session.
2. **Who controls each input.** For each value the code reads, say whether the
   user, the agent, the repository's maintainer, or the tracker sets it, and
   whether the agent can change it on its own branch.
3. **What happens when a dependency is absent or fails.** Name what the code
   does when a file is missing, a command times out, or the tracker can't be
   reached, and whether that reads as success.
4. **The whole class.** Say which other inputs, verbs, or files share the
   shape, and whether the fix covers them.

## A small bug skips them

A one-line copy fix, a typo, or a wrong link answers none of the four. Don't
add them to look thorough: an issue padded with questions that don't apply
hides the ones that do.

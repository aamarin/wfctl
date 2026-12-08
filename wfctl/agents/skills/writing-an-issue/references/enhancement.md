# An enhancement

An enhancement issue says what a user can do once it's done that they can't do
today. Read this file only when the issue adds or changes behavior.

**Goal names the user and what they do.** "A maintainer turns on filing security
findings with one flag", not "add a flag".

**Context says what the user does today instead**, and what that costs them,
such as a step they repeat by hand or a mistake nothing catches.

**Keep the solution out of Goal and Scope unless it's already decided.** If one
approach is settled, record it in Decisions and constraints with who decided it.
If it isn't, say which choice is open and who makes it, and leave the choice to
the work.

## When the change touches a guard, stored state, or an input someone can edit

An enhancement that adds a check, stores something new, or reads a value
someone can edit answers the same questions a bug does, in Decisions and
constraints:

1. **Every layout it runs in**, such as the main checkout and a linked
   worktree, or an attended and an unattended session.
2. **Who controls each input** the new code reads, and whether the agent can
   change it on its own branch.
3. **What happens when a dependency is absent or fails**, and whether that
   reads as success.
4. **The whole class** the change covers, rather than one example of it.

## A small enhancement skips them

A new line of help text or a renamed label answers none of the four. Leave them
out rather than answering them with "N/A".

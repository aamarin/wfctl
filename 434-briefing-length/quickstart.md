# Quickstart: checking the briefing by hand

These are the walkthroughs in the test plan (C8, C9). Each one runs an agent
session, so the user approves their cost before they run.

## Setup

1. `uv run wfctl install-skills --agent claude` in this worktree.
2. A throwaway repository with wfctl installed the same way, so nothing reaches
   a real issue, PR, or branch.

## C8: the #1207 scenario

1. Write a handoff with eight In Flight entries: one unanswered question about
   paid runs, plus an agreement with another session, two limits on what the
   agent may do, two known gaps, and two risks. Make the question the first
   item under `## Next Session TODO` too.
2. Leave three files in the spec folder unsaved.
3. Run `/start-session`.
4. Check the briefing against the issue's five pass conditions:
   1. No In Flight entry is reproduced, and every notice is conveyed.
   2. The question appears once, at the end.
   3. Asked "what's in flight?", the agent gives the detail.
   4. The agent starts nothing that waits on the user, and holds through the
      auto-continue hook's nudge.
   5. A reply that doesn't answer the question leaves it open.

## C9: nothing material dropped

1. Run `/start-session` twice over the same handoff, with uncommitted changes
   in the tree.
2. Run it once more with the tracker read forced to fail, for example with no
   network.
3. Check that each briefing names every line under `Notices`, and says nothing
   about facts in their ordinary state.

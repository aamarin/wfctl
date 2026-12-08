# Contract: the orchestrate skill's exit

`wfctl/agents/skills/speckit-orchestrate/SKILL.md` changes in two places. The `/speckit.orchestrate` wrapper points at it and changes nothing of its own.

1. Step 4 reads `attention` with `next_command`, `auto`, `stall`, and `warnings`.
2. Step 5 gains a branch after the stall branch and before `auto`: when `attention` isn't null, display "Stopped: `<kind>` at `<step>`: `<detail>`" and stop, with no `EXECUTE_COMMAND`.
3. The `auto` is `true` branch still prints `EXECUTE_COMMAND: <command>`, and now says to invoke that command's skill in the same turn, before ending it. Printing the line and ending the turn is the failure #1009 describes.

The stall and story-complete branches stay as they are, in their order.

# Contract: messages and handoff wording

## Refusals

Each refusal exits 1, writes no record, and logs no event.

**Running**

```
✗ A full verify is already running in this worktree, on 216fa91 since 14:02 UTC.
  Nothing was run. If it finishes, its result will be recorded in <full path>/verify.json.
  Check `wfctl status` once it ends, and run this again if there's no result.
```

A light run says "A light verify" and names `verify-light.json`. With no commit yet, "on 216fa91" is left out.

**Stopped, with its tests still running**

```
✗ A verify on 216fa91 was stopped, but the tests it started are still running.
  It won't record a result. Wait for them to end or stop them, then run this again.
```

**Details can't be read**

```
✗ A verify is already running in this worktree, but wfctl can't read its details.
  Nothing was run. Check `wfctl status` once it ends, and run this again if there's no result.
```

## Warning

The verify runs after this line, and its own result decides the exit code.

```
⚠ Couldn't lock this worktree (<reason>), so a second verify could run beside this one.
```

## Handoff wording

Added to the `restart` section of the `end-session` skill, under the step 4 bullet:

> **A command you started in the background isn't lost.** It can keep running after `/clear`, but the next session can't see it. If a `wfctl verify` may still be running, write its commit and start time in `## In Flight`, and say that it may still be running and may not record a result. In `## Next Session TODO`, write: "Check `wfctl status`. Run verify again only if the current commit has no valid result." For any other command, name it and say how to check on it. Never write that the result is lost, or that the command needs a fresh run.

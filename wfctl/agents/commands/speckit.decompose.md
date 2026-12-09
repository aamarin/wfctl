---
description: Delivery decomposition for a speckit feature. Analyzes tasks.md to determine PR boundaries, group tasks into tracker issues, and map parallelization waves. Writes delivery.md, and creates the issues the plan promises. Replaces /speckit.taskstoissues as the default terminus for features.
handoffs:
  - label: Begin Implementation
    agent: speckit.implement
    prompt: Implement the delivery plan
allowed-tools: Read Glob Write Edit Bash(wfctl status*) Bash(wfctl issue create*) Bash(wfctl report-block*) Bash(cat *) Bash(git hash-object*) Bash(wfctl issue view*) Bash(wfctl issue content*) Bash(wfctl feature-paths*) Bash(wfctl issue search*) Bash(wfctl auto-approve) Bash(wfctl issue comment*) Bash(wfctl issue edit*) Bash(wfctl issue label*) Bash(wfctl arch-root*) Bash(wfctl arch context*)
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).
If the user provides a custom grouping instruction (e.g., "group into 2 issues"), honour it.

## Check the test plan first

Run `wfctl feature-paths` and read `FEATURE_DIR` from its output, since the
delivery-plan workflow doesn't resolve it. Then read `FEATURE_DIR/test-plan.md`
and recompute each row of its `Inputs` table, as its contract says. If a row
doesn't match, a planning file has no row, or there's no `test-plan.md`, run
`/test-planning` and come back. This happens before the workflow groups any
task, because a refined test plan can change the obligations the grouping has
to carry.

Read `.agents/skills/speckit-delivery-plan/SKILL.md` (or `../skills/speckit-delivery-plan/SKILL.md` relative to this file, if `.agents/skills` isn't present) for the complete decompose workflow. Come back here twice: once after its Step 4 for the obligations below, and once at the end for the step's exit.

## Assign the test plan's obligations

Do this after the workflow's Step 4 builds the Issue Grouping Map, and before
its Step 5 writes `delivery.md`. The map's rows carry the obligation IDs when
the plan is first written, and each issue body carries them when Step 7
creates it.

A split can lose a test that only made sense across the whole feature, so
`delivery.md` assigns each obligation whose disposition is `planned`. The other
dispositions have no task to deliver them, since a `reused` obligation's test
already exists and the rest name no new test:

1. Each obligation goes to exactly one sub-feature, the one whose tasks carry
   it. List the IDs in that sub-feature's row of the Issue Grouping Map and in
   its issue body.
2. An obligation that spans two sub-features, such as one that shows they work
   together, goes to the sub-feature that joins them, the one that merges last.
   Name it in both issue bodies, so the earlier sub-feature's reviewer knows a
   later one depends on it.
3. If no sub-feature delivers a `planned` obligation, stop, and don't create the
   issues. List it under `test-plan.md`'s `Escalations` with the maintainer as who
   decides, and don't assign it to a sub-feature by default. The map's rows
   stay unkeyed, so `wfctl status` reads decompose as unfinished until the
   maintainer decides.

A feature that stays one issue assigns every `planned` obligation to that issue, and
there's nothing more to do.

## When `delivery.md` is written

**Pipeline**: invoke `speckit-orchestrate`.

`speckit-delivery-plan` ends at its references and has no exit of its own, and
the `handoffs:` above are a button offered to a person who typed this command.
An agent that entered the step from `EXECUTE_COMMAND` sees no button, so without
this line an unattended run writes `delivery.md` and stops one step short of
`implement` (#473). Here rather than in the skill because the skill is also read
on its own, to write a `delivery.md` outside the pipeline, and there it has no
step to hand off from.

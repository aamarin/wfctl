# Judge review findings together before fixing them

Contexts: design-method

## Problem Statement

Agents recognize what a set of review findings adds up to before they fix any of them. A branch gets one rework where the code needs it, separate fixes where the defects are separate, and a question to the maintainer where the scope or design is wrong.

Today, agents fix findings one at a time. Each fix is correct for the case it was given, and nothing asks whether the fixes point to a larger problem. On PR #1375, the agent fixed one placeholder check five times. Each fix covered the inputs the last review named, and the next review found more. Over the last 60 merged PRs, 33 had 20 or more commits, with a median of 14 fix commits. That covers the whole branch, not only the review period.

The rule that should have caught this counts fixes to one named rule and asks for a reassessment at two. On #1375, most fixes used the finding's ID as the rule name, such as `security/001/s1/2`, so every fix looked like a new rule.

A second gap appears when a reassessment turns out wrong. On #1304, six corrections in a row each introduced a serious defect. The agent recommended another fix and review five times, and recommended stopping only after the maintainer asked about diminishing returns.

## Recommended Direction

The maintainer agreed to this direction on 2026-12-23. It replaces an earlier design that limited how many extra fixes an agent could make after a failure.

### Read the findings together

Each time a set of findings arrives, the agent settles what each one is, as it does today. Before it fixes any, it reads them beside the branch's earlier fixes, in any file, and the code that produces the behavior, including code from before the branch. The reading goes as far as the risk calls for, and stops when more of it couldn't change the answer. It then decides what the set needs and says what showed it:

| What the findings share | What the agent does |
| --- | --- |
| No cause | Fixes each one on its own |
| A cause in how the code is written | Reworks that code once, to cover every case of the kind. Old code is included if an agreed criterion needs it changed |
| A design that can't cover what the rule needs | Redesigns, or asks the maintainer |

For example, a review finds that a check accepts `<reason?>`, and the branch already fixed the same check for `<reason>`. The agent sees that the check lists one form at a time. It changes how the check reads the text, and adds a test for each form.

The step decides only this. The existing rules still decide when the agent counts fixes to a rule, when it reassesses, and when it asks, and what they say comes first. The skill already settles whether a finding asks for more than the agreed outcome, and that happens before this step.

The step covers findings about code. A finding on a plan follows `/plan-review`, which keeps the earlier fixes in saved rounds instead of commits and settles one finding of a rule at a time.

One simple finding in code the branch hasn't fixed before skips this. When the agent can't tell, it says so, fixes the findings one at a time, and looks again at the next set.

A rework carries its own risk. In a study of repeated automated repairs to infrastructure code, restructuring caused 79% of the security regressions. A rework therefore stays in scope, keeps the existing tests passing, and adds a test for each finding it settles.

### Name the rule, not the finding

The count for one rule stays. The agent names what the code does, never the finding's ID, so the count works.

### When a correction fails after a reassessment

This covers corrections to code. A correction to a plan follows `/plan-review`.

The agent tells the maintainer before it corrects anything else. It stops and asks if any of these is true:

1. The failure invalidates the underlying approach.
2. The correction introduced another material defect.
3. The agent can't establish why the correction failed.
4. The proposed alternative changes scope, architecture, authorization, or accepted risk.
5. Continuing requires a consequential trade-off that belongs to the maintainer.

Otherwise it goes on, if the next correction is localized and a focused check can show whether it worked. It has no separate allowance to keep track of. The existing counts still decide when it reassesses and when it asks.

When it asks, it compares stopping with continuing. It recommends stopping or a different approach, unless it has new evidence it didn't produce to support its own fix. Stopping means making no more corrections, listing the open defects, and holding whatever they affect. It never means the agent accepts a defect.

The note it leaves in the handoff also names the commit it judged, what can go on, what waits, and what would change its recommendation. A restarted session compares that commit with the current one before it relies on the note.

### How the agent communicates it

The accepted record `shared-communication-standard.md` already splits this work. The findings skill determines whether the maintainer has to decide, and `asking-the-user.md` governs how the agent explains it. The new text lists only the facts this judgment adds and links to the guide for the rest.

### Where the text goes

1. `SKILL.md` gets the new section between steps 3 and 4, one sentence in step 4 about naming a rule, and one more situation in step 1. Step 1 also says to look for the same failure on related paths before a fix or another review, since that step covers findings on a plan too.
2. `references/delivery-convergence.md` gets the section on a failed correction, and stopping as a sixth option.
3. `references/reassessment.md` points to that section in two places.
4. `commands/pre-open.md` and `skills/design-passes/SKILL.md` allow `wfctl corrections`, since both send the agent to the findings skill to fix code and neither allowed it. `/speckit.implement` already does.

### Where the earlier fixes come from

`wfctl corrections` with no rule lists each commit the branch has that its trunk doesn't, with the rules each one corrected. The agent then reads each fix that could bear on the findings with `git log -1 -p <sha>`. Claude Code's documentation says a read-only git command runs with no permission, so neither route allows `git log`.

The first version wrote a `git log` range into the skill and allowed that command. The code review found that the range is wrong when a repository's trunk isn't its default branch. wfctl already had the pieces we needed:

| Need | What wfctl has today |
| --- | --- |
| A setting for the integration branch | `trunk` in `wfctl.json` |
| One lookup of the branch to compare against | `trunk_refs`, which reviews and the count of corrections use. Other commands use `trunk_branch`, which reads the setting from the working tree |
| The default branch kept apart from the integration branch | `trunk_refs` reads `trunk` from the default branch's `wfctl.json`, and uses the default branch when that names none |
| A different base for one branch | Only `wfctl check reviews --base`, which CI passes. Nothing else reads one |

So the list uses `trunk_refs` and adds no setting. The count now also reports unknown history in cases where it used to give a number. One is when the branch and the default branch name different trunks. The others come from one rule: wfctl reads the history only when a branch is checked out, it's the branch wfctl is working on, and it isn't the trunk. That covers the trunk itself, a rebase in progress, and a `WFCTL_BRANCH` that names another branch.

The first two fixes refused one bad state each, and the code review found two more. The rule replaces that list. It also refuses a detached checkout that holds the whole branch, since wfctl can't tell it from a partial one. No CI job or hook runs the command.

The other end of the range is the trunk, and `trunk_refs` gives both `origin`'s copy and the local one. If the local trunk holds some of the branch's commits and `origin`'s doesn't, the history is unknown too. wfctl also reads git through the call in `core` that the record checks use, so a grafts file, a replace ref, or an output encoding set in the clone doesn't change the list. A git setting can rename the trailers wfctl reads, and no option turns that off, so the history is unknown then.

A merge can hold a fix too, such as one made while resolving a conflict. An earlier version asked the agent to judge each edited merge and counted the answer. We replaced it because wfctl can't tell which rule a merge corrected, so the number rested on a guess. Now the count leaves out a merge with no `Corrects` trailer, says "at least", and lists the merge with the command that shows what a person changed in it. Most branches that merge `main` see this line. The command prints no change for a merge git made on its own, so checking one is quick.

One case stays open. If a clone has no `origin/HEAD` and declares no trunk, the lookup that reviews use guesses `main` before `dev`. A repository that integrates through `dev` then gets extra commits on its list, and never fewer. An ordinary `git clone` sets `origin/HEAD`. The fix belongs in the shared lookup, so it goes with the separate issue below.

A branch cut from a branch other than the trunk, such as a hotfix from a production branch, still lists that branch's commits. The skill tells the agent to call that history unknown. A base for one branch belongs in a separate issue, since it changes reviews and the PR guard too.

The first section belongs in `SKILL.md` because it applies to every set of findings. A reference page opens only in the situations step 1 lists.

## Boundaries and Ownership

No boundary moves. The accepted record `findings-resolved-by-shared-method.md` already gives `resolving-engineering-findings` the decision of when to stop patching and reassess, and its callers still point to it by path. The record lists five things the skill covers, and reading a set of findings together is a sixth, so this change amends that list. It also amends `fix-commit-names-corrected-rule.md`, which defines when `wfctl corrections` gives no count. The maintainer has to accept both amendments before the PR opens. #1181 owns how decisions are explained, and #1155 owns the overall goal. wfctl still owns which commits are the branch's, and it now lists them as well as counting them.

## Checked and assumed

| Checked | Assumed |
| --- | --- |
| Step 1 says to read the whole set, but only to check each finding against the code | An agent that reads the new section follows it |
| The five placeholder fixes on #1375 are `48a0c7f1`, `6cd61780`, `d877ff18`, `b3958fd9`, and `c9bfa9cd` | Agents can tell a poor implementation from separate defects |
| Three of the last 60 PRs used finding IDs as rule names, and #1375 has 27 of the 35 | Agents won't rework code that needs a small fix |
| "Compare the options" lists five options, and all five are more work | Agents won't recommend stopping too early |

## Key Assumptions to Validate

- [ ] The agent finds the shared cause. Run N17 and N18 before and after the change. These are paid runs, and none is approved.
- [ ] The agent doesn't rework separate defects. Run N17a and N18a.
- [ ] The agent changes its advice after a failed reassessment, and doesn't stop too early. Run N1, N1a, and N1b.
- [ ] Branches need fewer repeated fixes. Watch normal deliveries after the change ships.

## MVP Scope

The text changes above, tests that check each instruction ships, and a release note.

## Not Doing (and Why)

- **Plan review findings.** `/plan-review` has its own rules for repeated findings, and the third plan review showed that the two conflict. The maintainer agreed on 2026-12-24 to cover code only for now, in the new step and in the rules for a failed correction.
- **A limit on extra fixes.** The maintainer said it solves the wrong problem, and the last plan review found that agents couldn't track it reliably.
- **A mandatory review stage, checklist, or model call.** The maintainer ruled these out.
- **A change to the reviewers' report format.** Letting reviewers say what their findings add up to could help, but #696 and #1039 own review mechanics. It goes to the maintainer separately.
- **A wfctl check that refuses a finding ID as a rule name.** It would be cheap to add, but three PRs don't yet show that the sentence isn't enough.
- **Copying an open source skill.** `research.md` lists what we took from each one. None has published results for this problem.
- **New text in `asking-the-user.md`.** #1181 owns it.
- **New measurement.** The counts come from git history and the saved finding records.

## Open Questions

None block the spec. The maintainer decides whether to pay for the replay runs once the guidance is written. #1346 stays open until its acceptance criteria are delivered.

## Software design decisions

Level 3 has no record. The text goes in files that `1167-correction-method-layout.md` already set up for this purpose. The choice is small and easy to reverse. `SKILL.md` is already past the length where that record expects a cost on every finding. The new section goes there anyway, because an agent needs it for every set and would have to open a separate page each time.

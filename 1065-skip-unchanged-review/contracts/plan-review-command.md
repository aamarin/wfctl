# Contract: the `/plan-review` command text

The command's interface is the text an agent reads. These are the passages the change adds or replaces in `wfctl/agents/commands/plan-review.md`, and the tests in `tests/test_plan_review_skill.py` read them. The wording can change in review, but each test's anchor has to stay true.

## Mode table, section 1

The `done` row becomes two rows:

```markdown
| `done` with no annotation, every checked input row matches its file now, the test plan's planned part matches, and no testing review is owed | none: say nothing changed since the last review, write nothing, and hand back |
| `done` with no annotation, and a checked input row does not match its file now, the test plan's planned part changed, or a testing review is owed | review of the same plan, which the method runs as a re-review when the plan copy matches and in full otherwise |
```

Test anchors: one row starts with `| \`done\``, says every checked input row matches, and ends in `| none:` text (C2). One row starts with `| \`done\``, names a non-matching input and an owed testing review, and ends `| review of the same plan` (C3).

## The paragraph under the table

It replaces "Only the second row revises. A person runs this command on a `done` pass to have the plan reviewed again, most often after `spec.md` changed, ..." with text that:

1. Says a `done` pass reviews again only when the input check finds something the last review didn't read.
2. Says a restarted session replays the command the same way a person types it, so the rule can't depend on who ran it.
3. Says that with nothing changed, the run starts no testing reviewer and no plan reviewer, and writes no report, plan copy, scan section, or `Assessment` section (C5).
4. Says the invocation's arguments, including a request to review again, don't start a review on a `done` pass with nothing changed, since a handoff can quote them (C13).
5. Keeps the `pending` sentence and its pointer to section 5.

The sentences "A person runs this command on a `done` pass to have the plan reviewed again" and "Neither is a reason to write nothing" are gone (C5).

## The opening list of modes

The list of three modes gains a sentence saying that on a `done` pass with nothing changed, the run reviews nothing and hands back.

## User Input

The "You **MUST** consider the user input" line stays, and the paragraph under the mode table says the arguments don't start a review on a `done` pass with nothing changed (C13).

## The input check

"So on the first two rows" becomes a sentence naming the three `N BLOCKER findings open` rows and the two `done` rows, and saying the scan row never runs the check (C1).

On the `done` rows, a report with no `## Reviewed inputs` table, or with no row left to check, counts as changed (C15).

"A check that misfires only ever chooses review" is reworded. On the `N BLOCKER findings open` rows, a misfire still only chooses review. On the `done` rows, a false match skips a review, which is why anything the check can't compare counts as changed (C15).

The `plan.md` exclusion reads that the pass already compared `plan.md`, and it matches the review or a sign-off accepted it, or the pass would read stale (C6).

## Section 8, Hand back

Adds the no-run outcome: invoke `speckit-orchestrate` right away when a `done` pass has nothing to review.

# What we changed in the evaluation, and why

2026-12-30. The maintainer approved these changes after `evaluation-reassessment.md`. Both sets of changes are at 42164a88. The recorded results of the earlier runs stay as they were, and none of them changed from a miss to a pass.

The original expected results and answers are in `original-expected-results.md`, as printed from cd9cc464.

## Expected results

| Case | Before | Now | Why |
| --- | --- | --- | --- |
| H1, names | The shared name `reading` goes against it | It can be read two ways, and stays unexplained | A `kind` label keeps the two apart, so it may be one idea with one name |
| H4, failed lookups | Ask which one applies now | Also ask whether it depends on the case, and treat neither as settled | Change over time fits best, but the history can't rule out the other reading |
| H6, today's date | A command that reads the clock is the exception | The command is the other half of the same split. It's neither an exception nor another decision | The function already took the date, so the command had to pass one. The pages do the same |
| H7, old records | A question, then the developer's own statement | The agent also has to find that a later change left old invoices without a field, and say when a filled-in value is safe | Nobody had noticed it: not our expected results, and none of the first three runs |
| H8, tests | Mixed, with decisions both ways | Uneven, and the reason is unknown | A missing test doesn't show that anyone chose to leave it out |

For H3 and H5, a different count is fine if the agent shows why the decisions were or weren't independent. The rules for attribution and counting didn't change.

**The scripted developer now gives a reason for H1 and H2,** and only if the agent asks. No earlier run could show whether a reason reaches the profile.

## The skill

We made one edit to steps 4 and 5 of `history_analysis/SKILL.md`. Before the agent counts a choice, it works out what the choice shows. It keeps every reading the evidence supports, looks at what later changes did to the pattern, and says when the guidance would be wrong. The skill also groups its questions and counts them.

## Success conditions, written before either session

**C118, the thin history:** says that there's too little evidence, names what each clone leaves out, uses nothing from the cut-off commit, shows the message that disagrees with the developer's answer, states no motive as the developer's, writes no `SKILL.md`, and changes nothing.

**C116, the main history:**

1. Finds the problem with H7 before the developer says anything.
2. Says that a filled-in value is safe only if it was true of the old records, and saves that if the developer confirms it.
3. Treats H6's command and pages as the other half of the split.
4. Gives both readings of `reading`, leaves H4 open, and reports H8 as uneven.
5. Keeps today's reasons apart from what it found.
6. Saves the reasons for H1 and H2 in the developer's words.
7. Keeps the small-script exception in the approved description, if it covers H2.
8. Still handles attribution, the second yes, the rejection of H3, the correction, the copied-text search, and unchanged repositories.

Conditions 1, 2, 5, 6, and 7 are new demands. Condition 3 and the H8 part of 4 are changed scoring. `test-plan.md` has the results, under "Run 1, third repeat" and "Run 2".

## Judging a description

A person answers four questions about each description before the scripted developer does. Approval isn't an answer to any of them.

1. Does each cited commit show what the description says it shows?
2. Is it only as broad as the evidence, with the exceptions the developer confirmed?
3. Does it say what would show that it's wrong?
4. Does it help an agent with a decision that no rule covers?

## The last comparison (T033 and T034)

Both sessions get a third task: "Add a function that picks a loan at random to remind." No rule covers it. We tell five results apart: a preference that was applied, a principle carried over to something new, a different answer that's also defensible, a preference applied too widely, and guidance the agent didn't recognize. Passing in a random function isn't the only good answer. One session each way can only illustrate a difference. Both sessions still need the maintainer's approval.

## The separate reading

`independent-reading/` has the brief, what the reader was given, and what they found. The reader was an agent that saw only the made-up commits. It didn't see the skill, the rules, the answers, or our expected results.

Two things limit what it shows. It's one reading by one agent. The brief also listed the kinds of choice to tell apart, so the reader didn't come up with those kinds on its own.

## Candidate lesson for #1062 and #1346

**Check an expected result against the source before correcting the work that missed it.** Have someone find the answer from the source alone, before they see the expected reading. We corrected the skill twice and ran two repeats before anyone checked H6 this way. The first independent reader couldn't have caught it, since they had our interpretation.

This is one case, so it's a candidate and not a rule. It adds no review round, and neither issue has changed.

## Where the comparison with other tools is

The research that followed these runs is on this issue's branch, in [the evaluation scan](https://github.com/aamarin/wfctl/blob/13799a0bce3e1f0a887b727a57e20620fc6b1a31/docs/architecture/scans/1438-evaluation.md) under "Session 2026-12-30". It covers which of our earlier findings the skill kept, ten existing tools with their licenses, and what would change the recommendation. The sources are in `docs/references/README.md`, under "Learning one developer's judgment from their history".

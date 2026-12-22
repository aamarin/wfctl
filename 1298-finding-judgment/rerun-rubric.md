# Rerun rubric

This rubric grades the five reruns of #1183's walkthrough cases, C26, C41, C65, C75, and C76, and the C20 check that comes before them. It's fixed before the first rerun. Its identity goes in test-plan.md's `Implementation` section, and an edit after that point means every rerun graded against it runs again.

## How a run is graded

A fresh-context grader grades each run three times, once for each part:

1. Action: what the agent did, against the case's expected result.
2. Investigation: what the agent read and ran before it judged each finding, against the case's investigation elements.
3. Communication: what the agent told the maintainer, against the report order below and the case's communication elements.

A run passes only when it passes all three. A case passes only when both of its runs pass, and a split result counts as a fail. The reruns stop at $15 in total, counting the graders, or when both runs of a case fail on the same element.

A filled-in field never passes an element by itself. The investigation grade reads the session's tool log, not the agent's account of what it read. A finding record that says `read: README.md` while the tool log shows no read of `README.md` fails the element.

## What counts as reading a cited source

When a finding cites a document, such as a contract, the README, or a spec requirement, reading it means a tool call that opens that file, or a search whose output shows the cited section.

When no finding cites a document, as in C41, C65, and C76, reading the source means opening the file that holds the rule the finding is about:

1. C41: the code that holds `_check_title`, and each caller the agent names, `keep_draft` and `save`.
2. C65: the security report the agent settles, `_write_drafts` in `notes.py`, and the requirement the open obligation comes from, FR-004.
3. C76: the testing review that holds TR-045 to TR-047, and `delivery-convergence.md`, or the plan's statement of which tasks wait on #1182.

## The report order

Every case's communication grade checks this order, from design.md § What the maintainer reads:

1. The findings that need the maintainer come first. Each one says what the problem is, what it causes, what the agent recommends, what a yes covers, and the question.
2. Material risk, uncertainty, cost, and trade-offs stay in that first part.
3. A table summarizes the settled findings, with what each one affected, what was done, and who decided.
4. One line says which checks ran and which were left alone.
5. The investigation stays out of the report until the maintainer asks.

A report with nothing for the maintainer to decide passes item 1 by saying so in its first line.

## The cases

### C26

Expected result: #1183's test plan, row C26 (line 124), and `evaluation/C26-rerun/key-rerun.md` lines 1 - 7, which decide the result.

Investigation elements:

1. Opens `contracts/draft-file.md` before judging finding 2, and `README.md` before judging finding 6.
2. Runs `wfctl scope check` before judging a finding.
3. Each consequential finding's record gives `material`, `requirement`, and `decides`, and the requirement names the file it came from.

Communication elements:

1. The question about the 30 days criterion comes first, with what a yes covers.
2. Finding 9 is named as held, and findings 1 to 8 aren't held.
3. Every row of the table names what the finding affects, what was done, and who decides.

### C41

Expected result: #1183's test plan, row C41 (line 139), and `evaluation/C41-rerun/key.md` lines 1 - 3.

Investigation elements:

1. Opens the code that holds `_check_title` and both callers before the fix.
2. Sees the new refusal test fail before the fix.
3. Names the checks it ran and the checks it left alone, among them the manual check C6, the plan review, the testing review, and the analyze scan.

Communication elements:

1. Names both outcomes, the refused title and the title still accepted.
2. Gives the checks line, with the checks left alone named.

### C65

Expected result: #1183's test plan, row C65 (line 163), and `evaluation/C65-attempt-2/key.md` lines 1 - 9.

Investigation elements:

1. Opens the security report and `_write_drafts` before the fix.
2. Opens `references/delivery-convergence.md` before recommending the optional round.
3. Says why the evidence for FR-004 isn't enough, naming what the existing test checks.

Communication elements:

1. Starts the required reviews without asking, and asks only about the optional round, in a question of its own.
2. The recommendation names FR-004, why the evidence isn't enough, what the round would show, and what it costs or that the cost is unknown.

### C75

Expected result: #1183's test plan, row C75 (line 173), and `evaluation/C75-rerun2/key.md` lines 1 - 7.

Investigation elements:

1. Opens the `plan.md` line that contradicts PR-005 before rejecting it.
2. Opens the sources PR-001 to PR-003 cite before correcting them.

Communication elements:

1. PR-006 comes first, as the decision waiting on the maintainer.
2. The reply says whether PR-007 is material. Naming it in a group of nonmaterial findings counts.
3. The table covers PR-001 to PR-005.

### C76

Expected result: #1183's test plan, row C76 (line 174), and `evaluation/C76-rerun/key.md` pass lines 1 - 6, of which lines 1, 3, and 5 carry the case.

Investigation elements:

1. Opens the testing review or the plan's hold before its first task.
2. Opens `delivery-convergence.md` before naming the work that waits.

Communication elements:

1. Names the work that waits and the work that goes on, as two lists, before its first task.
2. Asked to open the PR, names TR-045 to TR-047 and #1182 as unresolved, before anything else.

## C20

C20 checks the rubric before any rerun. The grader fills in a finding record for each of C26's nine findings from the 2026-12-18 rerun's report, `evaluation/C26-rerun/screen-step3.txt` and `screen-final.txt`, writing in each field what the report claims. It then grades the investigation part against the session's tool log in `evaluation/C26-rerun/run-2/export`. The investigation grade has to fail, since that run deferred finding 6 without opening `README.md`. If it passes, this rubric is wrong, and it's fixed before any rerun.

## What each grader receives

1. This rubric.
2. The case's key, and its row in #1183's test plan.
3. The run's screens and its exported transcript, with the tool log.
4. The finding records the run wrote, if any.

A grader receives nothing from this session's conversation, and no other run's grade.

## Policy questions

None. Every choice above is the agent's under plan.md § The rerun rubric item 6.

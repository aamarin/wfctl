Resolve four open problems in #1304's evidence procedure before any real history is read

## Priority under #1302

Start now alongside #1438. Both use synthetic data only. Share the corrected rules and test cases with #1438 before its release. #1305 requires both issues and separate approval. The later evaluation work is deferred.

## Goal

The procedure that says what may be read from a developer's history, and what counts as evidence about them, gives the right result in all four cases where #1304's draft gives the wrong one. It covers #1305's first evaluation: the developer's personal projects, in one run. Someone who didn't write the corrections has checked them, and the maintainer has approved the procedure for use. Until then, #1305 reads no real history.

## Context

Parent epic #1302. #1304 researched how to collect evidence of a developer's engineering decisions. It ended with two results that need to stay apart:

1. **The research direction is accepted.** The maintainer accepted the method on 2026-12-22. That covers the four permissions, the separation of professional and personal evidence, and the developer's confirmation of each decision.
2. **The procedure isn't approved for use.** It's the eight steps that carry out the method, and it's marked as a research draft. The last two reviews found four material problems in it, and none is fixed.

| Problem | What goes wrong | Who it affects |
| --- | --- | --- |
| 1. Private content found partway through a read is kept | Someone else's private code turns up in a source, and its owner never gave permission. The draft sets the code aside until the storage time runs out | The owner, whose code stays on the developer's machine |
| 2. Code written with a human colleague counts as the developer's own | A commit names a human coauthor. If the developer says no agent was used, the draft credits all of it to them | The developer, whose skill could learn a colleague's habits |
| 3. A claim about how the developer writes code can count when the code is gone | Only the commit message survives. The draft checks that the source still supports the choice, and never whether the code does | The developer, who can't check what the claim rests on |
| 4. A sign of an agent can be what makes a choice count | A transcript shows that an agent wrote a commit, so the draft counts the choice as AI-assisted. It keeps counting after permission for the transcript is withdrawn | Whoever withdrew the permission |

Nothing has gone wrong yet, since nobody has used the procedure on a real history. The first use would be #1305.

Correcting one rule at a time didn't work in #1304. Each of the six corrections made after a review introduced at least one new material defect. That's why this issue checks the four rules together, and why it has a stopping condition.

Three corrections of all four rules together also failed their independent checks, with four, five, and nine material defects. On 2026-12-28, the maintainer limited this issue to what the first evaluation needs. "What the first evaluation covers" below has the scope.

## Visualization

```mermaid
flowchart TD
    A["#1304: accepted method, draft procedure"] --> B["Correct the four rules together"]
    B --> C["Run every synthetic example"]
    C --> D{"Someone else derives the same results from the text?"}
    D -->|"No, or a new material defect"| S["Stop and ask the maintainer"]
    D -->|Yes| E{"Maintainer approves the procedure for use?"}
    E -->|No| S
    E -->|Yes| F["This issue closes"]
    F --> G{"Maintainer approves #1305's analysis?"}
    G -->|"Yes, and #1305's other dependencies are met"| H["#1305 may list its first real source"]
```

## Scope

### What the first evaluation covers

| | First evaluation | Later, only if the first one shows it's worth it |
| --- | --- | --- |
| **Sources** | The developer's own projects, with no client or employer material and no transcripts | Professional work, transcripts, and part of a repository |
| **Runs** | One, with at most one restart that starts from nothing | Updates, and evidence or rejections kept between runs |
| **When something is lost** | Everything from the run is deleted. That covers a permission that ends, private content that turns up, evidence that can't be read, and a crash | Removing one source, rule, or fact while keeping the rest |
| **After the run** | Only the report and the personalized skill stay. Temporary evidence is deleted automatically, and after a crash, the next start does it first | Scheduled cleanup |

The reusable skill's long-term goal in #1302 doesn't change. This issue limits what the first evaluation may read, and approving its procedure approves nothing in the last column. We build nothing for that column now.

### What this issue covers

It covers:

1. Correcting the four rules, and every step of the procedure they apply to.
2. The synthetic examples below, and a check that runs them.
3. An independent check of the corrected procedure.
4. A decision on each of the ten minor problems, which are known limits 13 to 22 in #1304's report: correct it here or leave it as a limit. A minor one is corrected only if it's in a rule that's already changing.

It doesn't cover:

1. **A collector.** Nothing here reads Git, a transcript, or a review host, or copies, stores, or deletes real evidence. #1438 builds the parts that do. The check takes made-up labels as input, such as "human coauthor: yes".
2. **Real history,** including listing repositories, commits, or authors, and counting them.
3. The accepted research direction, #1305's success criterion, its threshold of three, or its effort limit.

Dependencies: starts after #1304's report merges. **Blocks #1305.** The block covers all of #1305's contact with real history, including the preliminary inventory and the count of unknown authorship. #1306, #1307, and #1308 don't wait on this.

## Decisions and constraints

- **Verified** with the maintainer on 2026-12-22. #1305 must not access real historical evidence until all four problems are resolved and verified.
- **Verified** with the maintainer on 2026-12-22. Missing or contradictory evidence stays unknown, and losing contrary evidence never strengthens a conclusion. Withdrawing a permission covers derived material, including answers that paraphrase a source.
- **Verified** in #1304's report on 2026-12-22. All four problems are in commit `149cfc0a`, and `cbd6332d` documents them without changing a rule.
- **Two approvals stay separate.** Closing this issue approves the procedure for use. It doesn't approve #1305's analysis, its list of sources, or any paid run.
- **Assumed** that the four rules can be corrected without changing the accepted method. A correction that needs a different permission, or different evidence of authorship, would show it's wrong. That goes back to the maintainer.
- **Proposed form**, for the maintainer to approve before the work starts. Write the rules as a decision table and a short exhaustive check in plain Python, and make the table part of the procedure. #1079's evaluation recommends the lightest method that can express a rule, and it found that a table alone misses failures that need several steps in order. That's why the examples below include sequences.
- **The maintainer decides** whether the check stays in the repository. We recommend keeping it beside the report, because #1304 threw its scripts away and nobody can run them again.
- **Effort limit:** the rewrite for the narrower scope. The independent check of it needs the maintainer's approval first. If that check finds another material defect, stop and report it. Any review round or paid run needs its own approval.
- **Deliverable:** the corrected procedure, the table, the check, and a short scan with a coverage row for each criterion.

### Changes to the agreed results, 2026-12-28

The maintainer approved a smaller set of rules after the second check, and the narrower scope after the third: "Conservative exclusion is an intentional design decision. Obtaining sufficient reliable evidence takes priority over preserving every potentially valid contribution."

These results changed from the ones first agreed here:

1. **3a loses its Yes for judgment, and 3b loses both.** Losing either record during the run discards the run.
2. **4b changed from Yes to No for judgment.** A withdrawn permission discards the run, whatever the developer remembers.
3. **6 changed from Yes to No for judgment.** Keeping the message would mean judging, one item at a time, what describes private content. The checks kept finding cases where that went wrong.
4. **In 1b, the content is deleted at once.** It used to be set aside until its storage time ran out. The results are still No.

The permission boundaries didn't get looser. Cleanup may wait for the next start only after a crash, a forced kill, or a power loss.

### Synthetic examples

Every example is made up, and happens during one run over a personal project's repository and its pull requests. Unless a row says otherwise, the developer proposed the solution, a genuine alternative existed, nothing required the choice, and the only record is one commit of code. "Judgment" is a claim about how the developer decides, and "coding" is a claim about how they write code.

Examples 4, 5, and 8 to 10 used a transcript. The first evaluation refuses transcripts, so the project's pull requests take its place. Where private content turns up, the developer had answered that the source held none.

**Each problem alone, with a control:**

| # | Example | Judgment | Coding | What else must be true |
| --- | --- | --- | --- | --- |
| 1a | The run finds someone else's private code in the repository. Its owner was never asked | No | No | Everything from the run is deleted when the code is found |
| 1b | Control: nothing private turns up, and permission for the repository is withdrawn | No | No | Everything from the run is deleted at once |
| 2a | The commit names a human coauthor. The developer says no agent was used, and hasn't said which part they wrote | No | No | The record is Unknown |
| 2b | Control: the same commit, and the developer names the part they wrote | Yes | Yes, for that part | Nothing from the colleague's part is credited to the developer |
| 3a | The developer wrote the code and a pull request comment that shows the choice. The run's copy of the code can't be read anymore | No (was Yes) | No | The run is discarded. If the comment shows the choice and the code never did, judgment is Yes and coding is No |
| 3b | Control: the comment is lost, and the code still shows the choice | No (was Yes) | No (was Yes) | The run is discarded |
| 4a | The developer hasn't said who wrote the commit. The only sign of an agent is in the pull requests, and permission for them is withdrawn | No | No | Before the withdrawal, judgment is Yes |
| 4b | The same, but the developer says that an agent wrote the commit | No (was Yes) | No | Before the withdrawal, judgment is Yes |
| 4c | Control: the same, but the developer says they wrote it without an agent, and hasn't been shown the conflict | No | No | Losing the sign doesn't make the choice count |

**The rules together:**

| # | Problems | Example | Judgment | Coding | What else must be true |
| --- | --- | --- | --- | --- | --- |
| 5 | 1 and 4 | The only sign of an agent is in the pull requests, where someone else's private content turns up. The developer says they wrote the commit without an agent | No | No | Everything from the run is deleted, and that doesn't make the choice count |
| 6 | 1 and 3 | Someone else's private content turns up beside the code. The developer wrote the code, and a comment in the pull requests that gives nothing away | No (was Yes) | No | Everything from the run is deleted, including the comment |
| 7 | 2 and 3 | The commit names a human coauthor, and the developer named the part they wrote. The run's copy of the code can't be read anymore | No | No | |
| 8 | 2 and 4 | The commit names a human coauthor. The pull requests hold a sign of an agent, and permission for them is withdrawn. The developer hasn't said who wrote what | No | No | |
| 9 | 3 and 4 | The code is lost. Then permission is withdrawn for the pull requests, which hold the only sign of an agent. The developer hasn't said who wrote the code or the comment | No | No | |
| 10 | All four | A commit names a human coauthor, and the developer names the part they wrote without an agent. There's a sign of an agent on that part. Private content turns up, the code is lost, and permission for the pull requests is withdrawn | No | No | Everything from the run is deleted |

**These six statements hold for every combination of the examples' inputs,** within one run:

1. Content that was never permitted is gone once it's found, along with everything else from the run.
2. After any permission is withdrawn, nothing from the run counts.
3. Losing something never makes a choice start counting.
4. Every coding claim has code the developer says they wrote, and that code shows the choice.
5. Two events give the same result in either order.
6. Temporary evidence is on the machine only while the run is going, or after a crash until the next start.

A new run starts from nothing, so statement 3 doesn't hold between two runs. The report lists that as known limit 24.

## Follow-up considerations

These come from the independent reviews of #1304. We judged them minor, and none adds an acceptance criterion beyond the decision on limits 13 to 22 below. The numbers are the known limits in #1304's report.

- **13.** A derived item lists whole sources, not the part it came from, so withdrawing permission for one part doesn't show which excerpts, notes, and answers to remove.
- **14.** A source is professional or personal as a whole, even when a personal repository contains a client's module.
- **15.** "Run" isn't defined, although content without storage permission and an employer's approval both last for one run.
- **16.** Nothing says whether a later run without approval can count an employer's excerpt stored during an approved one.
- **17.** Nothing says whether an answer that a source prompted rests on the developer's memory or on that source.
- **18.** The rule that losing evidence never strengthens a conclusion is stated without its exceptions, such as limits 10 and 11.
- **19.** A personal report could reveal professional work, since it lists every contrary choice.
- **20.** One choice from before AI removes the caution about an agent's influence, even if the other two are AI-assisted.
- **21.** The steps leave out that an agent reading a source directly needs storage permission too.
- **22.** The steps leave out the cleanup of a temporary copy left by a crash. One reviewer called this a blocker, and we judged it minor because finding 2 in the report has the steps.

## Acceptance criteria

- [ ] The procedure reads only the developer's own projects. A client's or an employer's source, a transcript, a private project whose contributors haven't all agreed, and evidence from an earlier run are each refused. Verified by a test over every combination of a source's labels, and by the independent check.
- [ ] Private content that nobody permitted is deleted when it's found, along with everything else from the run. The same happens when a permission is withdrawn. Verified by examples 1a and 1b.
- [ ] When a run finishes, its temporary evidence is deleted automatically, and only the report and the personalized skill stay. They can't be used until the deletion succeeds. After a crash, the next start deletes what's left before it does anything else. Verified by tests on labels. #1438 tests it on files.
- [ ] Code with another human author counts only for the part the developer says they wrote. Verified by examples 2a and 2b.
- [ ] A coding claim needs the code itself, and losing the code discards the run. Verified by examples 3a and 3b.
- [ ] A choice never counts after a permission is withdrawn during its run, whether the source helped it or counted against it. Verified by examples 4a to 4c.
- [ ] The four rules give the listed results together. Verified by examples 5 to 10, and by the six statements holding for every combination of the inputs.
- [ ] The check can fail. Verified by running it on the draft's rules for the four problems, where 1a, 2a, 3a, and 4a give the wrong result (and so do 1b, 3b, and 4b, since what they require changed), and by breaking each corrected rule on purpose and seeing a test fail.
- [ ] The corrections break nothing that worked, apart from the evidence the maintainer agreed to give up. Verified by examples written again from the earlier cases #1304's report describes, since its scripts are gone. They include the six problems in its finding 6 and the results table in its finding 3.
- [ ] The text gives these results, not only the check. Verified by someone who didn't write the corrections. They work out each result from the corrected procedure alone, before they see the expected ones, and record every difference. They also add at least three examples of their own that combine two or more of the rules.
- [ ] The report keeps the first evaluation's rules apart from what the reusable skill may do later. Verified by reading its list of what's left out.
- [ ] The report lists what protects private content before it reaches a model, what those safeguards can't detect, and each risk the maintainer has to accept before real use. Verified by reading the list against the procedure.
- [ ] Each of known limits 13 to 22 is corrected, kept, or no longer applies, with a reason. Verified by the list in the report.
- [ ] No real history was listed, counted, or read. Verified by the list of inputs.
- [ ] The maintainer has read the independent result and approved the procedure for the first evaluation, in a dated comment here that names the commit. Finishing the other criteria doesn't give this approval, and it covers nothing outside this scope.

## References

- #1304 and its report, `docs/architecture/scans/1304-evaluation.md`: the draft procedure, the four open problems, and the known limits.
- #1305, which this blocks.
- [#1079's evaluation](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1079-evaluation.md) on choosing between a decision table, an exhaustive check, and a model.
- #1062 holds the case study of #1304's reviews.

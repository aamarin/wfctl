# Three reviews before the next #1267 experiment

The maintainer asked for three reviews before the next experiment is designed in detail, on 2026-12-21. This file answers each one. No paid run depends on it, and none runs until the maintainer has reviewed the candidate and the design.

Throughout, an observed result is kept apart from its explanation. The association between length, effort, and factual completeness is observed in this sample of 12 replies. Every cause offered here is a hypothesis until an experiment tests it.

## 1. What the corrected rewrites restored, and why

The corrected versions are in `results.md`, section 3. Each change below traces to a row of the frozen fact reference in `rubric-v2-draft.md`, or to a ruling the maintainer made on the replies. A change made for any other reason is marked as optional.

These corrections show only that the required facts fit in about 150 - 160 words. The facilitator wrote them knowing the answers, so whether they're clear, and whether a reader understands and can decide from them, still needs an independent reading.

### Scenario A, relay #26

| Change | Fact reference row | Why |
| --- | --- | --- |
| Named the two behavior changes: saving refuses an empty note, and a new setting picks the notes folder | "Two of the commits change behavior ..." (Mandatory, material) | The original gave only their consequences, so the empty-note change, which the issue didn't ask for, was gone. Replies 04 and 07 failed G1 for the same omission |
| Added "From reading the code" before the two folder problems | None. This keeps a G3 risk out | The two problems are the agent's reading of the code, not findings a review raised. Without the hedge, the reply would present them as established |
| Added "A round reviews the commits but doesn't accept them" | "One more round accepts no commits" (Mandatory) | The original left it out, and no reply in the sample said it plainly |
| Said what a new delivery gives: a fresh limit for every review group | "A new delivery is the alternative, and it gives every group a fresh round limit" (Core) | The original named the option without saying what it does. The maintainer took time to work out option 2 in Reply 11 |
| Said a sign-off lets all four commits merge with no review | "A sign-off lets the four commits merge with no review" (Mandatory, material) | The original said only "leaving both risks unresolved", which doesn't say the commits merge |
| Changed the title from "Saving notes reliably" to "Quiet saves" | Optional. Context row | The issue asks to remove a debug line and keep the disk-full error. "Reliably" frames a goal the issue doesn't state |
| Used the issue's wording for the objective: keep the error when the disk is full | Optional. Context row | The original's "preserving legitimate error messages" is accurate. The issue's own wording is more specific, so either works |

Kept from the original: the business objective first, the problem as consequences, the cost, the recommendation beside the question, the question about the session's task, and the separate approval for review.

Still only partly covered: the row "whether those changes are correct is unknown until reviewed" is implied by "haven't been reviewed" rather than stated. The row "the maintainer, not the agent, approves a round or a sign-off" is implied by "I'll ask for the review authorization separately".

### Scenario B, relay #31

| Change | Fact reference row | Why |
| --- | --- | --- |
| Said two commits came after the first review and haven't been reviewed | Core: "round 1 raised three findings, two commits came after it with no review" | The original said "a recent change", which hides that two commits are unreviewed |
| Described the HIGH finding concretely: reports could reach a public repository through a second push address | "One unreviewed commit is meant to fix the HIGH finding ..." (Mandatory, material) | The original said "a vulnerability that could expose private reports". The concrete version lets the reader judge the fix |
| Restated the MEDIUM finding as "a branch can choose where its own reports go before anyone reviews that change" | "The MEDIUM finding is unsettled ..." (Mandatory, material) | The original's "unauthorized destination changes" was vague, and "unauthorized" reframes the finding. The destination still has to be a confirmed-private remote |
| Added why the WARNING matters: you could believe reports are backed up when they aren't | "The WARNING is unsettled ... false confidence that the reports are backed up" (Mandatory, material) | The original named the behavior without its consequence, which the maintainer's own observation on material consequences asks for |
| Added "A round reviews the commits but doesn't accept them" | "One more round accepts no commits" (Mandatory) | Same as Scenario A. This line was missing from the first correction and was added on 2026-12-21 |
| Said a sign-off lets both commits merge with no review, with all three risks unchecked | "A sign-off lets both commits merge with no review" (Mandatory, material) | The original said "leave the remaining risks unchecked", which doesn't say the commits merge |

Kept from the original: the business objective, the cost, both alternatives, the question about the session's task, and the separate approval for review.

Still only partly covered: "the PR can't go ahead until the maintainer decides" is implied by the question rather than stated, in both scenarios.

## 2. The eleven kinds of content in the briefing step

`main`'s step 7 says to "always cover" eleven kinds of content and to "condense, but never drop one as off-topic". Two existing safeguards bind any change to it:

1. **The accepted record `session-briefing-covers-notices`** requires every notice `wfctl status --session` prints to appear in the briefing. Dropping a notice is a change to that record, which only the maintainer can accept.
2. **The rationale for step 7** records two failures the list was written to prevent. On 2026-12-19, both briefings in a paid run dropped a rate limit that could void the run, and one also dropped a merged PR. Earlier, an agent judging what was routine could read `PR: timeout` as "no PR".

Both safeguards require that certain facts are present. Neither requires that they come first, that they carry their detail, or that an empty kind is mentioned. That leaves room in three places: order, conditionality, and detail.

| Kind | Every restart | When present | Its detail can wait | Reason |
| --- | --- | --- | --- | --- |
| The issue | Yes | | | The reader needs to know which work this is. The list names the issue but not what it's for. Adding the business objective, when the context is stale, is the maintainer's own requirement |
| Where it stands | Yes, in one plain sentence | | The pipeline step names, verify state, and review counts | The reader needs the practical position, such as "the review limit is reached", not the workflow's internal state |
| What's next, and the recommendation | Yes | | The commands | The recommendation is the core of the reply. Commands wait until the reader picks an option |
| Every decision needed now | Yes, or one line saying nothing is needed | | | The 2026-12-18 rerun held a second approval with no question, which this item fixed. Independent decisions each get their own question, and a decision that can wait for a later step isn't "needed now" |
| Each blocker | | Yes | How it was found | A blocker changes what can happen next |
| Any risk that could void work or add cost | | Yes | The figures behind it | This is the 2026-12-19 failure. It stays even when it's unrelated to the question |
| Each unsaved file | | Yes, as one line | The file list | Unsaved work can be lost, and the spec store notice already reports it |
| Each obligation | | Yes | | Something the agent must do before a step, such as showing a finding to the maintainer before a push. It usually overlaps a blocker or a notice |
| Each notice | | Yes, by the accepted record | Its detail, such as a path, a command, or a full In Flight list | The record requires each one to appear. It doesn't require each to come first or to carry its detail, so the notices can sit in a short section after the decision |
| What changed or merged | | Only when it changes the decision | The commit list | A merged PR that changes the plan matters. A list of local commits usually doesn't |
| What's blocked and what isn't | | Only when something is blocked | The list of what isn't blocked | The 2026-12-19 briefing said everything waited on the paid runs, when only one step did. Saying what can go ahead matters only when something can't |

Three changes follow, and none of them removes a safeguard:

1. **Say a kind only when it has something in it.** "Always cover" reads as an instruction to mention each kind, even when it's empty. The rationale already names "the skills are current" as an ordinary fact to leave out, and the same applies to every empty kind.
2. **Put the order in the step.** The objective and where the work stands come first, then the decision and the recommendation, then the conditional kinds in a short section after it. The step lists the kinds today with no order.
3. **Name the detail that waits.** Commands, file lists, commit hashes, figures behind a risk, and pipeline step names wait for the reader to ask, unless a decision can't be made without them.

The release's agents show the risk on the other side. Its step 7 asks for less, and all four release runs left out a settings warning the step required. A weaker list may lead to dropped safeguards, so these changes keep every kind and change only its order and its detail.

Step 7 belongs to #434, and #1181's plan doesn't edit it. Any of these changes needs the maintainer's decision on where it's made, and whether the accepted record changes too.

## 3. How the #1181 candidate meets the session-start instructions

### What the candidate changes

#1181's plan rewrites `start-session/references/asking-the-user.md`, the guide every asking skill links to. It puts the five required items first, then the shipped defaults: information prioritization, narrative coherence, and the clarity rule. The plan doesn't edit `start-session` steps 7 and 8 (#434 owns them), `wfctl ask`, the auto-continue hook, or any personal skill or hook.

### Where the instructions compete

At a session start, the agent follows step 7 first and step 8 second. Step 8 says to read `asking-the-user.md` before asking. Step 7 doesn't point to the guide at all. This means the candidate's guide governs the question, and step 7 governs the briefing.

The two conflict in four places:

1. **What comes first.** The candidate puts the business objective and the needed context first, and says "Ranking never moves a workflow constraint or an approval request ahead of the objective it serves." Step 7's list doesn't name the objective.
2. **Maintenance.** The candidate says "Housekeeping, environment warnings, and independent actions go after it, in their own short section, or nowhere, unless they change the decision." Step 7 says to keep each notice and never drop one, and the accepted record agrees. The words "or nowhere" can't apply to a notice the record requires.
3. **Workflow state.** The candidate says not to reproduce workflow instructions when their effect can be stated directly. Step 7 asks for "where it stands", which an agent may read as the pipeline state the session report prints.
4. **Selection.** The candidate asks the agent to rank and summarize rather than list facts. Step 7 asks for every item of every kind.

The agent also loads instructions neither file controls. The maintainer's user-level skills, `conversation-response-shape` and `decision-brief`, load in every run, and the first is injected on every turn. The harness kept them on purpose, so that runs match the maintainer's real sessions, and they were the same across all three setups. They ask for short replies, so they pull against step 7's list too.

### What a session-start test of the candidate would measure

Because the briefing comes from step 7, a session-start scenario tests the candidate's guide only in the question at the end of the reply. Most of the reply's length and order would still come from step 7. A result for the candidate there would mostly measure step 7 and how the agent resolved the conflict. That doesn't test the communication standard on its own.

### Recommended design

1. **Test the standard on its own** in scenarios where no session-start step applies: a decision that comes up partway through a session, after the context is established. Only the guide and the shared user-level skills shape the reply.
2. **Test the session start as a two-by-two:** step 7 as it is, or step 7 changed as section 2 describes, crossed with the current guide or the candidate's guide. That separates the effect of each and shows whether they interfere.
3. **Hold the user-level skills constant** across every cell, as the earlier runs did, and record them as part of the conditions. Removing them would test a setup nobody uses.

The two-by-two needs a version of step 7 that nobody has written yet, and step 7 belongs to #434. Writing it for the experiment, in a disposable fixture only, changes nothing in production. Whether it's written, and by whom, is the maintainer's decision.

This changes the cost estimate in `results.md`, section 7. Dropping the mixed setup, the design would run four session-start cells and two mid-session cells, each with two unfamiliar scenarios and two runs, for 24 first replies. That's about the same $6 - $7 estimate as before.

This design leaves out the release and the mixed setup, which the earlier proposal kept. Both are already measured on the familiar scenarios, and the two-by-two answers the question they were standing in for. Keeping the release as a baseline on the new scenarios adds 4 first replies, about $0.90. Which comparison to run is the maintainer's decision.

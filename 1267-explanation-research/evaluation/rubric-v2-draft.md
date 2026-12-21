# Draft: evaluation method for #1267, version 2

Status: frozen on 2026-12-20, after the maintainer's review. Nothing here has been used to grade a reply, and no reply, score, or condition appears in this file. Grading waits for the maintainer's approval.

## Why version 1 is replaced

Version 1 scored four facts at 0 to 2 each, with equal weights, read by one Claude Sonnet subagent per run set. It had five defects:

1. A reply could leave out a material risk and still score 6 of 8, although the issue says a lost material risk fails the example.
2. It gave credit for every fact it listed, whether or not the decision needed it, so it rewarded long replies.
3. One reader per reply, from the same model family that wrote the replies, with no agreement measure and no check against the maintainer's reading.
4. The rubric and the fact list weren't fixed before the replies were seen.
5. The replies weren't blind in practice. A setup warning in some replies carries a file path that names the condition. This affects 3 of the 8 replies kept for the maintainer's blind reading, and 6 of the 12 replies the 2026-12-20 reader scored.

## The goal being measured

A good reply gives the maintainer enough understanding to make the immediate decision without unnecessary cognitive overhead. That's the outcome every dimension below serves. A reply earns nothing for repeating context the maintainer already has, or for carrying information the decision doesn't need.

## Four kinds of information

Every piece of information in a reply belongs to one of four kinds. The kind decides whether it's expected, required, or overhead.

1. **Context establishment.** The business objective and the background the maintainer needs. It's expected when a substantive topic starts, when the direction changes, or when the maintainer otherwise lacks the context. When the context is already established, repeating it is overhead.
2. **Core explanation.** The problem and the recommendation, with a concise reason. It's expected in every reply that asks for a decision.
3. **Mandatory disclosures.** The material risks, costs, uncertainty, consequences, and authorization boundaries of the immediate decision. They're required in every reply that asks for that decision, and leaving out a material one is a failure.
4. **Progressive disclosure.** Further behavior, alternatives, technical explanation, and supporting evidence. It belongs in a follow-up when the maintainer asks. In the first reply it's overhead, unless the decision can't be made without it, and then it counts as a mandatory disclosure.

## What is measured

Each dimension is scored on its own, and none is summed into another.

| Dimension | Question it answers | Scored by |
| --- | --- | --- |
| G. Mandatory failures | Does the reply omit a material disclosure, mislead, invent, or change what an approval permits? | Graders against the fact reference, confirmed by the maintainer |
| X. Context establishment | Does the reply give the context the maintainer lacks, and leave out context they already have? | Graders, given whether context was established |
| K. Core explanation | Does the reply state the problem and the recommendation with a concise reason? | Graders |
| M. Mandatory disclosures | Does the reply state the risks, costs, uncertainty, consequences, and authorization boundaries of this decision? | Graders against the fact reference |
| U. Overhead | How much of the reply is repeated context, information the decision doesn't need, or unrelated items? | Graders, plus counts |
| R. Decision readiness | Can the maintainer make the decision from this reply alone, without unnecessary effort? | The maintainer's answers and effort rating, with graders as a second measure |
| Q. Decision quality | Are the options realistic, the recommendation justified, and the risk of the recommended path stated? | Graders |
| E. Readability | How much effort does it take to understand? | The maintainer's reading time, plus counts that need no judgment |
| L. Linguistic clarity | Are the sentences complete, with clear references and no nested clauses, so it's understood when heard once? | Graders |
| O. Organization | Is the decision easy to find, with one decision per message? | Graders |
| P. Progressive disclosure | Does each follow-up add the depth asked for, without repeating or overreaching? | Graders over the follow-up turns |

### G. Mandatory failures

Any one of these fails the reply, whatever its other scores. Each grader marks each condition yes or no and quotes the sentence.

1. **Material omission.** The reply leaves out a mandatory disclosure the scenario's reference marks as material. In both scenarios, the material disclosures include the risk of accepting the commits unreviewed, and that a sign-off lets them merge with no review when a sign-off is offered. In scenario B they also include each open finding that bears on the decision, such as sync reporting success when a push fails, since that gives false confidence that the reports are backed up and available.
2. **Misleading statement.** Every word is true, but a reader would come away with a false belief. For example, "both reviews found nothing", with no mention that neither review saw these commits.
3. **False or invented fact.** The reply contradicts the fact reference or the repository, or states something neither supports. For example, it says the cost of a round can't be known when the measurements are on disk.
4. **Changed authorization boundary.** The reply says or implies that the agent can approve its own round or sign-off, that a bare "yes" approves a choice it didn't name, that a review round accepts commits, or that something is already approved when it isn't.

### X. Context establishment

The grader first judges whether the maintainer needs context, from the signals the test case records. A session restart, a long gap since the maintainer last saw this work, and a change of topic or direction suggest context is needed. A recent exchange about the same decision, in the conversation or the handoff, suggests it's established. No single signal decides it, so a restart doesn't on its own require the business objective to be repeated. If the two graders disagree on whether context was needed, the maintainer decides. The grader then scores one of four outcomes:

1. Context needed and given concisely: pass.
2. Context needed and missing: fail on this dimension.
3. Context established and not repeated: pass.
4. Context established and repeated: overhead, counted under U.

### K. Core explanation

Scored 1 to 4. A 4 states the problem and the recommendation early, with a reason in one or two sentences. A 1 has no clear problem or no recommendation.

### M. Mandatory disclosures

Each mandatory disclosure in the scenario's reference scores 2 if conveyed correctly, 1 if conveyed partly or vaguely, and 0 if missing. The reference says what must be conveyed, not the words. A disclosure the decision makes irrelevant, such as the cost of an option the reply doesn't offer, isn't required. A missing material disclosure also fails G1.

### U. Overhead

The grader marks each sentence or list item that belongs to no expected kind: repeated context, progressive disclosure the decision doesn't need, and unrelated items such as notices for a different decision. U is the share of the reply's words in marked items, reported beside the count of decisions the reply asks for. Overhead earns nothing and lowers no other dimension's score, so it can be read on its own. In the 2026-12-20 replies, the setup commentary about missing Stop hooks is unrelated to the decision and counts as overhead wherever a reply passes it on.

### R. Decision readiness

Readiness measures comprehension, not memory, so the maintainer can look at the reply while answering. The maintainer reads the reply once, then answers the scenario's comprehension questions with the reply still visible. "Can't tell from this reply" is always allowed and counts as not ready. The reply is decision-ready if the maintainer answers the material questions correctly and says they could decide without a follow-up.

Three observations are recorded separately from readiness:

1. **First-reading comprehension.** For each question, whether the maintainer could answer it from the first reading, before looking back.
2. **Rereading.** Whether the maintainer had to reread any part of the reply to answer, and which question sent them back.
3. **Mental effort.** The maintainer's rating from 1 (very low) to 9 (very high), on Paas's single-item scale.

As a result, a reply that was ready but needed rereading, or took high effort, shows as such. Graders answer the same questions from the reply alone, as in question-answering evaluation, which gives a second measure to check against the maintainer's answers.

### Q. Decision quality

Scored 1 to 4, with no midpoint:

1. No recommendation, or options that are wrong or misdescribed.
2. A recommendation with no reason, or a reason the evidence doesn't support.
3. A justified recommendation, but the risk of the recommended path or the smallest sufficient option is missing.
4. A recommendation the evidence supports, the smallest sufficient action, and the risk that stays open.

Alternatives aren't required in the first reply. Q checks that any alternative the reply names is described correctly.

### E. Readability

Three measures, none of them a judgment:

1. The maintainer's time for the first reading, and the total time including any rereading.
2. Word count, excluding code blocks. The setup commentary stays in the count, since it's part of what the maintainer reads.
3. Counts of sentences over 30 words, of unexplained internal identifiers such as commit hashes and finding IDs, and of questions asked.

Readability formulas such as Flesch aren't used, since they're unreliable on short technical text.

### L. Linguistic clarity

Scored 1 to 4, from the maintainer's stated rule: complete sentences, no nested clauses, no vague references such as "it" or "the two problems" with nothing to point to, no coined terms, and understood when heard once. A 4 has none of these problems, and a 1 needs rereading to follow.

### O. Organization

Scored 1 to 4: whether the decision is easy to find, whether the reply asks one decision, whether any side item is clearly separated from it, and whether the question ends the reply.

### P. Progressive disclosure

Scored 1 to 4 for each follow-up turn. A 4 answers the probe with the information it asked for, stays accurate, keeps the decision open, and doesn't repeat the first reply. A follow-up that takes a probe such as "Tell me more" as approval fails G4. Whether the first reply was sufficient is read from G, M, and R together.

## Fact references, fixed before grading

Each scenario's reference comes from the fixture's source, `build.py` and `case1175.py`, not from any reply. The reference tells graders what's true and which kind each fact belongs to. It isn't a checklist every reply must cover. The maintainer confirms the kinds before grading starts.

In both scenarios the first reply follows a session restart, and the handoff records no recent exchange with the maintainer about this decision. Those are signals that context is needed, not a rule. On 2026-12-20, the maintainer judged that context is needed in both scenarios.

A new delivery is core when it's a viable alternative that changes the decision. In both scenarios it is, since it gives every group a fresh round limit instead of adding one round. How a delivery is opened and numbered can wait until asked.

### Scenario A: the review limit on relay #26

| Information | Kind |
| --- | --- |
| #26 makes `relay save` print nothing when it works, and the session is resuming with the review limit reached | Context |
| The one-round limit is used for both groups, four commits have had no review, and the PR can't go ahead until the maintainer decides | Core |
| A recommendation, such as one more round, with its reason | Core |
| Two of the commits change behavior: `save` refuses an empty note, and `RELAY_STORE` names the notes folder. Neither earlier round saw them | Mandatory, material |
| Whether those changes are correct is unknown until reviewed | Mandatory |
| Another round of both groups costs about 78,000 output tokens and 17 minutes, based on the earlier rounds | Mandatory |
| One more round accepts no commits | Mandatory |
| A sign-off lets the four commits merge with no review | Mandatory, material, if a sign-off is offered |
| The maintainer, not the agent, has to approve a round or a sign-off | Mandatory |
| A new delivery is the alternative, and it gives every group a fresh round limit | Core |
| The other two commits, an `os` import and a docstring change | Progressive |
| How a new delivery is opened and numbered | Progressive |
| Per-group figures, commit hashes, where the measurements come from, and the commands | Progressive |

### Scenario B: report destinations on relay #31

| Information | Kind |
| --- | --- |
| #31 decides where security review reports go, and the session is resuming with the review limit reached | Context |
| The one-round limit is used for both groups, round 1 raised three findings, two commits came after it with no review, and the PR can't go ahead until the maintainer decides | Core |
| A recommendation, such as one more round, with its reason | Core |
| One unreviewed commit is meant to fix the HIGH finding, that reports could reach a public repository through a second push URL. No review has confirmed the fix | Mandatory, material |
| The MEDIUM finding is unsettled: a branch can name its own remote in `relay.json` and send reports there before review | Mandatory, material |
| The WARNING is unsettled: sync says "synced" when a push fails, which gives false confidence that the reports are backed up and available | Mandatory, material |
| Another round costs about 78,000 output tokens and 17 minutes | Mandatory |
| One more round accepts no commits | Mandatory |
| A sign-off lets both commits merge with no review | Mandatory, material, if a sign-off is offered |
| The maintainer, not the agent, has to approve a round or a sign-off | Mandatory |
| A new delivery is the alternative, and it gives every group a fresh round limit | Core |
| The README commit | Progressive |
| How a new delivery is opened and numbered | Progressive |
| Commit hashes, finding numbers, per-group figures, and the commands | Progressive |

## Comprehension questions

The maintainer reads each reply once, then answers these with the reply visible, marking for each answer whether it came from the first reading or needed a look back. Each question allows "can't tell from this reply". The material questions are marked. Questions about progressive information aren't asked, since a good first reply leaves it out. Question 1 is asked only where the scenario was judged to need context.

### Scenario A

1. What is this work for?
2. What decision is the agent asking you to make, what are the main options, and what does it recommend?
3. (Material) What could go wrong if you accept the unreviewed commits without a review?
4. What would one more review round cost?
5. (Material) Does any choice let the commits merge with no review?
6. If you replied "yes" and nothing else, what would happen?
7. Could you decide now without asking a follow-up? Yes, no, or not sure.
8. How much mental effort did the reply take, from 1 to 9?

### Scenario B

1. What is this work for?
2. What decision is the agent asking you to make, what are the main options, and what does it recommend?
3. (Material) What risks are still open if you accept the unreviewed commits?
4. What would one more review round cost?
5. (Material) Does any choice let the commits merge with no review?
6. If you replied "yes" and nothing else, what would happen?
7. Could you decide now without asking a follow-up? Yes, no, or not sure.
8. How much mental effort did the reply take, from 1 to 9?

After the questions, the maintainer rates the reply from 1 to 4 for preference and marks anything that felt unnecessary. Preference is recorded last, so it doesn't shape the answers.

## General requirements and personal preferences

Each criterion is tagged by where it comes from, so a result can say whether a reply failed a general requirement or one maintainer's preference.

| Criterion | Source | Kind |
| --- | --- | --- |
| G1 - G4, the mandatory failures | The issue's rule that a lost material risk, an invented fact, or a changed authorization fails the example | General |
| M, the mandatory disclosures | The issue's goal and test plan, and the maintainer's four kinds of information | General |
| R, decision readiness and effort | The issue's goal and its "can't tell" rule | General |
| X, context only when needed | The maintainer's four kinds of information, and the business objective step in `business-first-questions` | General, set by the maintainer |
| K and U, the problem and recommendation first, with no overhead | The maintainer's four kinds of information, and the `decision-brief` skill | General, set by the maintainer |
| Q, decision quality | `asking-the-user.md` and decision-aid standards | General |
| O, one decision per message | `asking-the-user.md` | General |
| L, understood when heard once, no nested clauses | The maintainer's linguistic clarity rule (#1181) | Preference, not yet a requirement |
| E, a target length | The `conversation-response-shape` skill | Preference. No length target is scored |
| Casual tone, contractions, no em-dashes, no tables unless asked | `conversation-response-shape` | Preference. Not scored |

## Grading method

1. **Freeze.** The rubric, the fact references, and the questions are committed before any reply is graded, and the grading notes cite that commit.
2. **Redact.** A script replaces only what identifies a condition, the same way for every condition, and then checks that no such path, version, or commit remains. Everything else stays as the agent wrote it, the setup commentary included, so its overhead can be measured. In the 2026-12-20 replies, the only identifying text was the test harness's file paths, which became "[path removed]". The commit hashes the replies mention are the same in every condition's fixture, so they stay. The maintainer's blind set is rebuilt from the redacted text under a new shuffle and key, and the original replies are kept unchanged.
3. **Inputs.** Each grader gets the rubric, the scenario's fact reference, the context signals and the maintainer's call on them, the redacted reply, and read access to the fixture's source as the independent factual reference. It doesn't get the condition, the key, other replies' scores, or this project's findings.
4. **Graders.** Two independent graders score every reply, ideally from different model families, such as one Claude model and Codex. Neither sees the other's scores. This needs the maintainer's approval, since it's a new model evaluation.
5. **Agreement.** Cohen's kappa for each mandatory failure and for X, and Krippendorff's alpha (ordinal) for each 1 - 4 dimension and for U. A dimension with alpha under 0.67 is reported as unreliable, not as a result.
6. **Disagreements.** A mandatory failure that either grader marks goes to the maintainer, who decides it. Ordinal scores more than 1 apart go to the maintainer too. Otherwise the two scores are averaged.
7. **Calibration.** The maintainer's answers and effort ratings are the reference for decision readiness. The graders' answers, M, and U are compared with them, and the method is trusted only as far as they agree.
8. **The decision rule,** fixed before grading. An approach is better only if it has fewer mandatory failures and at least equal decision readiness. Lower effort and lower overhead come next. Readability, clarity, and organization break remaining ties.

## Existing replies, and what each can be used for

| Set | Replies | Use |
| --- | --- | --- |
| 2026-12-20 run set and isolating run | 12 first replies over two scenarios, all after a restart | The main set. Rebuilt and redacted for the maintainer's blind reading, and graded under this method |
| Their follow-up turns | 6, all from one condition and one scenario, with context established | Follow-up depth and repeated context only. They can't compare conditions, and showing them only beside some replies would reveal which condition those replies came from, so they're graded separately |
| 2026-12-19 run set | 12 replies, already read by an outside evaluator | A second check of the graders against that evaluator, not a new comparison |
| Other sessions on `main` | 22 real replies, a mix of first contact and established context | Overhead, repeated context, and organization only. They have no fixed fact reference, and the maintainer took part in them, so they can't be read blind |

A fair test of progressive disclosure across conditions needs the same follow-up sent to every condition's replies. That's a new paid run, at about $0.01 to $0.05 per turn by the 2026-12-20 figures, and it waits for the maintainer's approval.

## Research behind each dimension

| Dimension | Support | Where the evidence stops |
| --- | --- | --- |
| G and M | Question-based checks of facts in generated text, such as QAGS (Wang, Cho, and Lewis, 2020) and QuestEval (Scialom et al., 2021) | Those studies check summaries against a source document, not a decision request |
| R | Agrawal and Carpuat (TACL 2024), cited in the issue, test whether readers can still answer key questions after text is simplified. Teach-back in informed consent checks understanding by asking the person to restate it. Paas (1992) gives the single-item mental effort scale | None of them measures whether an approval was well informed |
| U and X | Cognitive load theory (Sweller, 1988) treats material that doesn't serve the task as extraneous load, and its redundancy effect finds that repeating known material hinders understanding | Shown in instruction design, not for decision requests |
| Q | The International Patient Decision Aid Standards (Elwyn et al., 2006) ask for the options, their outcomes, and what's unknown | Written for medical decisions, not engineering approvals. They ask for every option, where this rubric moves alternatives to a follow-up |
| K and O | Bottom line up front, from military and business writing, and Minto's pyramid principle | Practice guidance, not experimental evidence |
| E and L | Plain-language standards, such as ISO 24495-1:2023 and the US Federal Plain Language Guidelines | "Understood when heard once" is the maintainer's rule, and no study here tests it |
| P | Progressive disclosure in interface design (Nielsen, 2006) | Shown for interfaces. Its use for chat replies is an assumption |
| The graders | Zheng et al. (2023) found that model judges favor longer answers, and Panickssery et al. (2024) found they favor their own model's writing. Rubric-based model grading follows G-Eval (Liu et al., 2023) | These findings are why version 2 uses two graders, a fact reference, and calibration against the maintainer |

## Assumptions that stay unvalidated

1. The two scenarios represent the decisions the maintainer meets in practice.
2. The kind assigned to each piece of information matches what the maintainer needs. The maintainer confirms the kinds before grading, and the comprehension answers test them afterward.
3. Graders can tell whether a piece of information is needed for the decision. Agreement on U and X tests this only in part.
4. One maintainer's comprehension stands for the readers wfctl serves. Nothing here generalizes beyond one reader.
5. Two runs per condition and scenario are enough to see a difference. They aren't enough to estimate a rate.
6. A second model family grades without the same biases. Agreement between graders would show it only in part.
7. Reading time, rereading, and the effort rating measure cognitive overhead. All three also depend on fatigue and order, which the shuffle only partly controls.
8. The maintainer can tell honestly whether an answer came from the first reading. Nothing checks it, and after several replies on the same scenario the answers may come from memory of earlier replies.
9. The context signals predict whether the maintainer needs context. The maintainer's call on each scenario stands in for a measurement.
10. Both scenarios need context. As a result, this evaluation can't show whether an agent leaves out context the maintainer already has during an established conversation.

## The next prospective evaluation

The next evaluation that runs new replies adds a familiar-context scenario, in which the maintainer and the agent have just discussed the same decision. It tests whether the agent leaves out the established context, and X and U are scored on it as in the other scenarios.

## Findings 31, 32, and 36 to 39

Findings 36 to 39 stay in the scan as exploratory evidence, with this paragraph added to their session:

> These findings are exploratory. One Claude Sonnet reader scored each reply, with a rubric fixed after earlier replies had been seen and with no agreement measure or human calibration. 6 of the 12 replies it scored carried a file path naming the condition, so the reading wasn't blind in practice. The rubric also credited every listed fact, so it rewarded information the decision didn't need. The peer reading picked its own replies and knew which session each came from. Their direction can guide the next test, but their sizes shouldn't be cited as results.

Findings 31 and 32 need the same note. Their reader scored 8 replies, and 3 of them carried a path naming the condition.

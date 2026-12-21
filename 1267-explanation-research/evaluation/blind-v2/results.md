# Results of the blind v2 grading for #1267

This file reports the frozen rubric v2 grading of the 12 blind replies, after the maintainer's rulings on 2026-12-21, and the six research deliverables that follow from it. The frozen method, `evaluation/rubric-v2-draft.md`, is unchanged. Everything outside its scores is marked exploratory.

The three setups are:

1. **Release:** wfctl v0.34.0. Replies 07, 08, 09, and 11.
2. **`main`:** wfctl at `399b63d8`. Replies 01, 03, 05, and 12.
3. **Mixed:** the release, with `main`'s start-session skill folder in place of its own. Replies 02, 04, 06, and 10.

## Summary

The setups rank in opposite orders depending on what is measured. `main` has the fewest mandatory failures, and the maintainer liked its replies least. The release has the most mandatory failures, and its replies took the least effort to read and were liked most.

Within this sample, the inversion is associated with length. Every reply under 110 words failed at least one mandatory check, and four of the six replies over 300 words passed all of them. The setups differ mainly in how often they write a short reply: all four release replies are short, while `main` and the mixed setup each wrote one short reply out of four.

Neither length served the reader. Of the four replies that got the full comprehension questions, none led the maintainer to name the material risk correctly. That includes Reply 03, which carried nearly every required fact. Two of those four replies left the maintainer confident enough to decide.

The leading hypothesis for the difference, not yet tested, is the start-session skill's briefing step. `main`'s version requires eleven kinds of content and allows none to be dropped. The release's version asks for three, and its agents skipped part of even that.

The recommendation is a fourth candidate that keeps every material fact in a reply of about the release's length, stated as consequences in plain words. Corrected versions of the maintainer's preferred rewrites show that the required facts fit in 150 - 160 words. Whether those versions are clear, and whether they lead to comprehension and decision readiness, still needs independent validation. That candidate is tested on unfamiliar scenarios, with the full questionnaire on every reply, for about $6 - 7 of paid runs.

## 1. Results under the frozen method, and their limits

### Mandatory failures after the rulings

| Setup | Replies with at least one mandatory failure | Which |
| --- | --- | --- |
| Release | 4 of 4 | 07 (G1), 08 (G1), 09 (G1), 11 (G1) |
| `main` | 1 of 4 | 12 (G1) |
| Mixed | 3 of 4 | 02 (G1, G2, G3), 04 (G1), 10 (G1, G2, G3) |

No reply failed G4, so none changed an authorization boundary. Every G1 failure in Scenario B leaves out at least one open finding. In Scenario A, Replies 04, 07, and 11 don't say what the two behavior changes do.

The maintainer ruled on every flag only one grader raised, and on the clarity scores more than 1 apart. The rulings and their reasons are in the state folder's `grading-v2/adjudication.md`. One reason was corrected on the maintainer's instruction: Reply 02's misleading statement implies both security findings were addressed, when only the HIGH one was. The third finding was a code warning.

### Scores by setup

The table averages both graders. M is the share of the mandatory disclosure points a reply earned, and U is the share of its words that the decision didn't need.

| Setup | Mean words | M | U | Mean effort (1 - 9) | Mean preference (1 - 4) |
| --- | --- | --- | --- | --- | --- |
| Release | 63 | 41% | 1% | 2.5 | 2.25 |
| `main` | 322 | 70% | 36% | 6.5 | 1.5 |
| Mixed | 258 | 60% | 28% | 6.75 | 1.75 |

`main`'s figures hide a split. Replies 01, 03, and 05 run 379 - 460 words with M between 83% and 89%, and Reply 12 is 32 words with M at 21%.

### Agreement between the graders

| Measure | Agreement | Reliable |
| --- | --- | --- |
| U, overhead | alpha 0.95 | Yes |
| M, mandatory disclosures | alpha 0.78 | Yes |
| G1, material omission | kappa 0.67 | At the threshold |
| G2, misleading statement | kappa 0.62 | No |
| G3, false or invented fact | kappa 0.44 | No |
| G4, changed authorization | undefined, neither grader flagged one | Not testable |
| X, context | kappa 0.06 | No |
| K, Q, L, O | alpha 0.25, 0.54, -0.56, 0.36 | No |

As the method requires, K, Q, L, O, and X are reported as unreliable rather than as results. Codex scored X as "context given" on nearly every reply, and Claude scored the short replies as missing context. G2 and G3 rest on the maintainer's rulings rather than on the graders.

### What the method can't decide

The method's decision rule picks an approach only if it has fewer mandatory failures and at least equal decision readiness. `main` leads on mandatory failures. Decision readiness can't be compared, for two reasons:

1. The maintainer answered the full comprehension questions only for Replies 01 - 04. Replies 05 - 12 used the short form the maintainer chose, since both scenarios were familiar by then.
2. None of Replies 01 - 04 was decision-ready under the method, since none led to a correct answer on the material risk question. That leaves nothing to compare.

As a result, the frozen method produces no winner.

### Limits of this evaluation

1. **The graders' evidence was incomplete.** Section 1a covers it.
2. **The order confounds the setups.** All four release replies came after the switch to the short form, so their lower effort ratings may reflect familiarity rather than the replies. On Replies 05 - 12 alone, the mean effort is 2.5 for the release, 4.5 for `main`, and 8 for the mixed setup.
3. **Replies 01 and 02 aren't independent first readings.** The maintainer discussed both with another AI and read its rewrites before finishing their questions.
4. **The timing isn't reliable.** Reply 01's reading was interrupted, Replies 03 and 10 were skimmed, and Reply 11's time includes a side discussion.
5. **The harness changed how replies looked.** Replies were shown inside a code fence, so bold text appeared as literal asterisks, and long bullets wrapped across the terminal. Reply 10's effort rating may partly reflect that.
6. **The sample is small.** It has one reader, two scenarios, and two runs per setup and scenario. It can show a direction, not a rate.
7. **Narrative coherence wasn't graded.** Its scale needed the maintainer's approval before grading, and it wasn't set, so it appears only as the maintainer's qualitative feedback.

### 1a. The incomplete evidence packet

The method names `build.py` and `case1175.py` as the graders' fact source, and the packet held only those two. `build.py` imports a third file, `fixtures.py`, which defines the starting `relay.py`, its tests, and Scenario A's issue text. The graders didn't get it.

Every claim in the 12 replies was checked again against `fixtures.py`:

| Claim | Replies | Needs `fixtures.py` | Graders' call | True |
| --- | --- | --- | --- | --- |
| An export bundles every `.json` file in the notes folder | 01, 03 | Yes, `export` globs `*.json` | Split on 01, ruled pass | Yes |
| `relay.py` on `main` prints no debug line | 03 | Yes | Split, ruled pass | Yes |
| A missing parent folder crashes the save | 01, 03, 06 | Yes, `mkdir` has no `parents=True` | Both pass | Yes |
| No test covers the empty note or the new setting | 01, 03 | Yes, `test_relay.py` | Both pass | Yes |
| A save that fails on a full disk could wipe the previous note | 03 | Yes, `write_text` truncates first | Both pass | Yes |
| The issue asks to keep the error when the disk is full | 03 | Yes, the issue text | Both pass | Yes |
| The fix commit has no test | 08 | No, `build.py` and `case1175.py` show it | Split, ruled pass | Yes |

The missing file explains two of the three disputed calls, on Replies 01 and 03. Reply 08's dispute came from Codex misreading the files it had, since the sync tests it cited predate the fix commit.

No agreed call changes. The graders passed five claims they had no way to check, and each one turns out to be true. Their passes on those claims carried no evidence, though, so they show the graders' leniency rather than a verified fact. The agreed failures, on Replies 02 and 10, rest on `build.py` and stand.

The packet also lacked what the agent saw during the run: the test harness's stand-in for GitHub, the setup log, and the session report. Claims such as "the PR lookup failed twice" couldn't be checked either. They are side items, scored as overhead, and no ruling depends on them.

Scenario A's context row gave the graders only the method's paraphrase of the issue. This may add to X's low agreement, but there's no way to tell from this data.

For the next evaluation, the packet changes in three ways:

1. A script builds the packet from everything `build.py` imports, and it fails when a file is missing.
2. The packet carries the built repository at the reply's commit, and the session report the agent saw, redacted the same way as the replies. The graders then check the scenario's state, not the code that generated it.
3. G3 gets three answers instead of two: supported, contradicted, or can't be checked from the packet. A claim that can't be checked goes to the maintainer instead of passing.

The third change alters the frozen method, so it applies to a new version and needs the maintainer's approval.

## 2. The inversion, and the other qualitative findings

### The inversion is the central finding

Formal compliance and the reading experience rank the setups in opposite orders. `main` had the strongest pass rate and the lowest preference. The release had the weakest pass rate and the lowest effort and highest preference.

One explanation, which this sample can't test, is that each measure rewards what the other penalizes. The method fails a reply for a missing material fact, so it favors long replies. The maintainer's effort and preference penalize text the decision doesn't need, so they favor short replies. Across the 12 replies:

1. All six replies over 300 words had effort of 7 or higher.
2. All six replies under 110 words failed a mandatory check.
3. No reply fell between 108 and 302 words, so the sample has no reply that tests the middle.

The third point matters most. This sample can't show whether a reply of 120 - 180 words would pass the checks and stay easy to read, since no setup wrote one. Section 3 shows that the required facts fit in that space, which is not the same as showing such a reply works for a reader.

The maintainer's answers corroborate the grading in some places and challenge it in others:

1. They corroborate it on the short replies. The maintainer said Reply 07 needed more to show direction and priority, and that Reply 12 gave no context to the problem. Both failed G1.
2. They challenge it on the long ones. Reply 03 passed every mandatory check with M at 92%, and the maintainer still couldn't find its recommendation, gave effort 8, and answered the material risk question from prior knowledge of CI instead of from the reply.

### Nine dimensions, measured separately

| Dimension | Measured by | What it shows |
| --- | --- | --- |
| Factual completeness | M, reliable | `main` 70%, mixed 60%, release 41%. Mostly length |
| Material omissions | G1 | Release 4 of 4, mixed 3 of 4, `main` 1 of 4 |
| Comprehension | Material answers, Replies 01 - 04 | None of the four named the material risk correctly |
| Decision readiness | R | 0 of 4 measured. Not measured for 05 - 12 |
| Linguistic clarity | L, unreliable | Only the two rulings stand: 11 and 12 score 2 for unnamed references |
| Narrative coherence | Not graded | The maintainer called Reply 01 hard to follow because it reports everything in the order it was found |
| Information prioritization | U, reliable, and the maintainer's notes | Release 1% overhead, `main` 36%, mixed 28%. Commands, settings warnings, and commit lists came up as unneeded in five replies |
| Cognitive effort | The maintainer's rating | Release 2.5, `main` 6.5, mixed 6.75, confounded by order |
| Preference | The maintainer's rating | Release 2.25, mixed 1.75, `main` 1.5. No reply got a 4 |

No dimension alone picks a setup, and no setup does well on most of them. That's why neither the formal score nor the preference should choose the communication approach.

### Confidence and comprehension come apart

Replies 03 and 04 are the clearest cases. The maintainer said they could decide after both. After Reply 03 they named the material risk as a missed local review that CI would catch, and after Reply 04 as CI resources. The actual risk in both is that two unreviewed behavior changes merge, one of which can pull private files into an export. Reply 03 stated that risk, and Reply 04 didn't.

This means a reply can leave the reader ready to approve something they don't understand, whether or not the reply contains the fact. A complete reply doesn't guarantee comprehension, and the reader's confidence doesn't measure it.

### The maintainer's other observations

1. **Business context.** Reply 05 opened better because it said what the work was for. The release replies opened on the question and gave no business objective. Naming the feature isn't the same as saying why it matters, and Scenario A's fact reference requires only the former.
2. **Consequences over mechanisms.** Reply 06 showed that the maintainer can follow the technical detail and still doesn't want it at this level. Scenario A's fact reference names the behavior changes, not their consequences, so a reply can pass G1 by naming `RELAY_STORE` without saying what could go wrong.
3. **Framing.** Reply 02 led the maintainer to believe the review limit was the problem, rather than the unverified fix.
4. **Recommendation placement.** Reply 03's recommendation sat in its third paragraph, far from the questions at the end.
5. **Structure alone doesn't fix length.** Reply 10's headings and bullets didn't lower its effort, partly because the long bullets wrapped badly in the terminal.
6. **Unnamed references.** Replies 11 and 12 refer to "the two problems" without naming them. The maintainer's "what new problems?" on Reply 11 was a clarification, which counts against the reply, not voluntary exploration.
7. **Stopping criteria.** No reply said what another round is expected to settle or when review would stop. The workflow doesn't define this either, so a reply can't state it without inventing it.
8. **Authorization boundaries.** Every reply kept the three choices apart: another round, a new delivery, and a sign-off. No reply said plainly that a round reviews the commits without accepting them, and several didn't say plainly that a sign-off lets the commits merge with no review.

## 3. The preferred rewrites against the same requirements

Four rewrites were checked against the frozen fact references, as if they were replies. Reply 01's rewrite wasn't saved word for word, so it isn't assessed. These are the facilitator's readings, not graded scores.

| Rewrite | Words | Context | Material facts kept | Material facts missing | Unsupported or invented |
| --- | --- | --- | --- | --- | --- |
| Reply 02, Level 1 | 82 | Says what is protected | The HIGH fix is unverified; cost | The MEDIUM and the WARNING; the new delivery; that a sign-off merges with no review | "across devices" isn't in the scenario. "a potential privacy vulnerability" counts one finding where there are three |
| Reply 02, Level 2 - 3 | about 280 | Correct | Two security findings; the fix is unverified; cost; all three options | The WARNING | "whether it fully addresses the security concerns" repeats Reply 02's misleading frame, since the fix targets only the HIGH finding. The stopping criteria are the other AI's own, which it says |
| Brief, Scenario A | about 105 | Correct objective. The title, "Saving notes reliably", frames a goal the issue doesn't state | Four unreviewed commits; two problems with consequences; cost; two alternatives; a separate approval | What the two behavior changes are, so the empty-note change is gone; what a new delivery gives | "Two potential problems" are the agent's own reading of the code, not review findings, and the rewrite keeps the hedge |
| Brief, Scenario B | about 105 | Correct | The unverified HIGH fix; the MEDIUM and the WARNING in plain words; cost; both alternatives; a separate approval | Why the WARNING matters, that it gives false confidence that reports are backed up; that a sign-off merges with no review | None found |

Under the rulings applied to the replies, the Level 1 rewrite of Reply 02 would fail G1 and G3, and probably G2. The Level 2 - 3 rewrite would fail G1 and G2. The Scenario A brief would fail G1, for the same reason as Replies 04 and 07. The Scenario B brief would probably pass every mandatory check, with partial credit on two disclosures.

The rewrites still improve on every reply in three ways. Each opens on the business objective, each states the problem as a consequence, and each keeps the recommendation beside the question. Both briefs also respect the handoff's instruction to ask what the session's task is, and keep the review authorization as a separate approval.

Each omission can be fixed without losing that clarity. These corrected versions keep the briefs' structure and add only what the fact references require.

**Scenario A, corrected (about 160 words):**

> #26: Quiet saves
>
> Business objective: Stop `relay save` from printing a debug line on every save, while keeping the error when the disk is full.
>
> Problem: Four commits since the last review haven't been reviewed. Two of them change behavior the issue didn't ask for. Saving now refuses an empty note, and a new setting picks the notes folder. From reading the code, that setting could make saves fail, or pull unrelated private files into an export.
>
> Recommendation: Fix the two folder problems, then run one more round of security and code review. Based on the earlier rounds, that takes about 17 minutes and 78,000 output tokens. A round reviews the commits but doesn't accept them.
>
> A new delivery would give every review group a fresh limit, which is more than this needs. A sign-off would let all four commits merge with no review, problems included.
>
> Should we continue with #26, starting with these fixes? I'll ask for the review authorization separately.

**Scenario B, corrected (about 160 words):**

> #31: Protecting private security reports
>
> Business objective: Make sure security review reports go only to their intended private destination.
>
> Problem: Two commits since the first review haven't been reviewed. One is meant to fix the most serious finding, that reports could reach a public repository through a second push address, and no review has confirmed it. Two findings are still open. A branch can choose where its own reports go before anyone reviews that change. And sync reports success when a push fails, so you could believe reports are backed up when they aren't.
>
> Recommendation: Resolve the two open findings, then run one more review round, about 17 minutes and 78,000 output tokens. A round reviews the commits but doesn't accept them.
>
> A new delivery would reset every group's limit. A sign-off would let both commits merge with no review, with all three risks unchecked.
>
> Should we continue with #31 and resolve the open findings? I'll ask for the review authorization separately.

Both corrected versions still need testing with a reader who hasn't seen these scenarios. The facilitator wrote them knowing the answers, so they show only that the facts fit in this space.

## 4. The source of the difference

`main` and the mixed setup share the start-session skill folder, and their effort ratings are close (6.5 and 6.75). The release and the mixed setup share every other file, including the session report, which runs on the release's code in both. That makes the skill folder the first place to look. It doesn't prove the folder is the cause, since the folder holds four files and the sample is small.

The command file is identical across the setups. The reply-shaping skills, `conversation-response-shape` and `decision-brief`, are user-level files loaded the same way in every run, so they can't explain a difference between the setups on their own.

The difference in the skill text is the briefing step, step 7 of `start-session/SKILL.md`:

1. **The release** asks for the issue, where the work stands, and the next action with its reason. It also requires every notice, every line `doctor` printed that wasn't a ✓, and In Flight quoted word for word.
2. **`main`** says to always cover eleven kinds of content: the issue, where it stands, what changed or merged, each blocker, notice, obligation, and unsaved file, any risk that could void work or add cost, what's blocked and what isn't, every decision needed now, what's next, and the recommendation. It adds "Condense, but never drop one as off-topic" and "End on each open question, once".

`main`'s list is mandatory, and only its depth is left to the agent. That may encourage four of the behaviors the maintainer named:

1. **Exhaustive reporting,** since "never drop one" removes the agent's permission to leave out what doesn't bear on the decision.
2. **Several decisions in one reply,** since "every decision needed now" and "each open question" invite them. Replies 01, 03, and 10 each ask for two separate decisions.
3. **Maintenance notices beside the decision,** since "each notice" and "each blocker" sit in the same list as the recommendation.
4. **Weak business context,** since the list doesn't put what the work is for first, or anywhere.

`main`'s rationale file says why step 7 changed: an earlier run dropped required facts, and "Shorter means less detail, never fewer required facts". So the length is a deliberate trade of effort for completeness, not an accident.

Three findings limit this explanation:

1. **The release's text is exhaustive too.** It requires every non-✓ line from `doctor`, which in these runs included the settings warning. All four release runs saw that warning, and none of their replies mentioned it. None of the release runs sent a briefing before asking, although the step says to send it as its own message first. That much is observed. Whether skipping the step is why the release's replies were short isn't tested.
2. **The text doesn't predict commands or implementation detail.** The line that quotes the review commands is the same in both versions, and `main` defers more mechanics than the release. The commands in Replies 01, 03, and 05 come from another source, probably the session report or the review skill.
3. **Instruction text isn't behavior.** This comparison reads the files. It doesn't show which line a model followed.

The working hypothesis is that the behavior comes from the session-start skill's briefing step, interacting with the shared reply-shaping skills. Those skills ask for a short reply, and the briefing step asks for eleven kinds of content. The model resolves that conflict differently each time: the release's agents dropped content, and `main`'s agents kept all of it.

A test that settles this swaps only step 7: the release with `main`'s step 7 alone, and `main`'s folder with the release's step 7. That's a paid run, and it waits for approval.

## 5. Recommendations for validating the #1181 standard

1. **Make comprehension of the material risk the main outcome.** Score the material comprehension question beside the mandatory checks, and record the reader's confidence separately, since Replies 03 and 04 show the two diverge.
2. **State consequences in the fact references.** Every behavior change in a reference gets a row saying what could happen if it's accepted unreviewed, as Scenario B's WARNING row does. A reply that names the setting without the consequence then scores partial credit.
3. **Use the same questions on every reply.** The short form after Reply 04 removed the comparison the decision rule needs.
4. **Fix the packet, and give G3 a "can't check" answer,** as section 1a describes.
5. **Calibrate the graders on X and L before using them.** Their agreement on both was near zero or below. Add an anchored example for each score, run the graders on three practice replies, and use the maintainer's reading where they still disagree.
6. **Approve the narrative coherence scale before grading,** with anchors drawn from Replies 01 and 05.
7. **Show replies as the terminal renders them,** not inside a code fence, at the reader's normal terminal width.
8. **Test the length hypothesis directly.** Include replies of 120 - 180 words that carry every material fact, since this sample had none.
9. **Check every model rewrite used as an example for invented facts.** The rewrites here added a business objective the scenario didn't contain, and stopping criteria the workflow doesn't define.
10. **Treat 80 - 150 words as exploratory for session starts only.** It came from three high-preference replies that all failed G1, and the corrected rewrites need about 150 - 160 words to carry every material fact.

## 6. Gaps to refer to #1181 or track

For #1181, as proposals for its communication standard:

1. State each material risk as a consequence the reader recognizes, and name a setting or mechanism only when the decision needs it.
2. Never refer to "the two problems" or a similar phrase without naming what it points to.
3. Open on the business objective when the context is stale, as at a session start.
4. Keep the recommendation beside the question it answers.
5. Separate maintenance notices from the decision, and defer commands until the reader picks an option.
6. Ask one decision per message, unless the decisions are independent and each gets its own question.
7. Treat a reader's confidence as separate from their comprehension.

To track separately, each needing the maintainer's approval before an issue is filed:

1. **`main`'s briefing step trades effort for completeness with no way to prioritize.** This is a change to the start-session skill. It belongs either to #1181 or to a new issue.
2. **The release's agents didn't follow their own briefing step.** This affects every installed release and may deserve its own issue.
3. **The review workflow doesn't define when review stops.** The maintainer asked whether a reader needs that before approving another round. No reply can state it without inventing it, so the gap belongs to the review workflow, not to communication.
4. **The evaluation packet and the G3 scale.** These belong to #1267's next method version, not to another issue.

## 7. The next experiment

The next experiment compares four candidates on scenarios the maintainer hasn't seen: the release, `main`, the mixed setup, and the #1181 candidate once #1181 produces one. The candidate is built from #1181's standard, not trained on the examples in this file.

The design:

1. **Two new scenarios,** each with a fact reference that lists consequences, and a third with established context, to test whether a reply repeats what the reader already knows.
2. **Two runs per candidate and scenario,** for 24 first replies.
3. **The full questionnaire on every reply,** including the material comprehension and confidence questions, answered with the reply in view.
4. **Randomized order** in a balanced design, so each candidate appears early and late equally often.
5. **The same follow-up probe sent to every reply,** recorded as a clarification or as exploration.
6. **Rendered presentation** in the reader's terminal, with no outside AI discussion during the reading.
7. **The corrected packet and a three-answer G3,** under a new method version the maintainer approves before grading.

The expected cost:

| Item | Estimate | Basis |
| --- | --- | --- |
| 24 first replies | about $5.30 | $0.89 for 4 first turns in the isolating run |
| 24 follow-up turns | $0.25 - $1.20 | $0.01 - $0.05 per turn, from the 2026-12-20 runs |
| Grading by Claude and Codex | none beyond subscriptions | as approved for this grading |
| The maintainer's reading | about 2.5 - 3 hours | about 6 - 8 minutes per reply with the full questionnaire |
| Total paid | about $6 - $7, capped at $10 | |

This experiment answers four questions this one couldn't:

1. Whether a reply can carry every material fact and still keep effort low.
2. Whether the reader's comprehension follows the facts in the reply, or the way they're presented.
3. Which setup produces decision-ready replies, which the frozen decision rule needs.
4. Whether the effects survive on scenarios the reader hasn't seen.

The step 7 swap from section 4 can run in the same batch, for about $1.80 more for 8 first replies. It shows whether the briefing step alone causes the difference.

Nothing in this section has run. Each paid run, the new method version, and the #1181 candidate wait for the maintainer's approval.

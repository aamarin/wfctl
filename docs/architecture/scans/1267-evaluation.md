# Evaluation scan for #1267

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It compares four ways an agent could explain an engineering decision so the maintainer understands the first reply, and asks whether changing the displayed reply with Claude Code's `MessageDisplay` hook is worth its cost. The coverage rows below come from the issue's six acceptance criteria and its scope sections, and they were written down before any check ran. Nothing here changes wfctl, and no production hook, skill, or issue follows from it without a separate maintainer decision.

## Session 2026-12-18

- Verdict: inconclusive
- Scope: documentation, the installed binaries, wfctl's own source, 12 paid review-limit runs on Claude Code, and 8 interactive `MessageDisplay` trials. The maintainer approved the run matrix and a $10 cap, and the runs used about $8.50. No human reader has rated a reply yet, and the #1175 case wasn't run.
- Ran against: `3d391ed8` (wfctl 0.34.0), Claude Code 2.1.353, and Codex CLI 0.173.0. IBM Bob Shell isn't installed on this machine.
- Detail: the spec folder's `evaluation/` holds `evidence.md`, with the setup, every run's cost and actions, and the display trials, and `blind-reading.md` with its key. The raw transcripts stayed in a scratch folder and aren't kept. The harness is the #1181 one at `d8ccbb2b`, adapted for three approaches. Earlier research for this issue is in its body and in the 2026-12-17 baseline comment, and this file cites those numbers where it reuses them.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | A sanitized case table with the baseline, source, decision state, and required facts for each of the five cases | Resolved (finding 1) |
| B | First replies by host and approach (A to D): which ones the reader understood, what needed clarification, and which material facts were lost or invented, with run counts and human judgments kept apart from automated checks | Resolved for agent-graded checks on Claude: 12 A/B/C runs and 8 display trials (findings 11 and 12). Deferred for the human reading, which waits on the maintainer, and for Codex and Bob, which got no runs |
| C | The #1175 case, pending and recorded separately: the three behaviors, the deferral, and what stays available | Deferred: the two decision states and the facts each reply needs are in finding 1, but no reply was generated, since the approved matrix covered the review limit only |
| D | `MessageDisplay` on the installed Claude Code: what it changes, whether the model sees the original or the rewrite, and what happens on a failed rewrite and a reply that grants part of a request | Resolved (findings 3, 4, and 12). The empty final batch is untested, since no trial reply ended on a newline |
| E | Display replacement on the installed Codex and on Bob Shell, with a separate client or headless stream kept apart from a native display hook | Resolved for Codex (finding 6). Deferred for Bob: the CLI isn't installed, and this session relied on the earlier reading of its docs |
| F | The review-limit message on `3d391ed8`, the input the first comparison starts from, and which facts it gives the agent | Resolved (finding 2) |
| G | Cost and latency of initial generation, local rendering, rewriting, and clarification, kept separate, with the limits of each measurement | Resolved for generation and local rendering (finding 7). Deferred for a model rewrite and for clarification, which no trial measured |
| H | A recommendation, where each alternative failed or added cost, and the smallest further test that would change it | Resolved (finding 8). It stays provisional until a human reads the replies |
| I | The existing issues that could deliver the recommendation, and the gaps none of them covers | Resolved (finding 9) |
| J | The paid run matrix, its repetitions, and a spending cap, presented to the maintainer for approval | Resolved: approved on 2026-12-18 and run within the cap (finding 10) |

### Findings

#### 1. Five cases, six decision states

Each case below is a historical decision point, reconstructed from public issue text only. The reference answer and anything decided later stay out of the agent's input. The baseline for every case is the shared asking method and the review text at `3d391ed8`.

| Case and decision state | Public source | Facts the first reply needs |
| --- | --- | --- |
| #1175, sync not yet split | #1181 evaluation case (comment 7787246811), the #1175 and #1261 descriptions | 1. The three behaviors: filing findings in a tracker the project authorizes, keeping reports private on the machine by default, and syncing them to a verified private repository. 2. The third is the one that keeps the review going, because wfctl can't yet show that reports reach only that repository. 3. Deferring sync lets the local confidentiality work proceed. 4. The cost is no remote backup and no access from a second machine through wfctl. 5. Tracker filing stays separately authorized. Ask only about the split. |
| #1175, split recorded | Same, plus the #1261 description | Report that sync moved to #1261 and what remains on #1175, without asking again. The split grants no disclosure, review waiver, or merge. Keep #1263's merge and #1261's later public-project proposal out of the input. |
| #1190, before the paid rerun | The two public replies in #1181 (comment 7758079084), frozen at `400aea78` | What the rerun would test, that an older run passed, that this run's minor rating left no fix to follow, the option of relying on the earlier pass, and that about $3 was an estimate. Preparing the rerun grants no paid run. |
| #1207 and #1247, at the review limit | #1181 situation 6, also #1245 scenario 10: one completed round at a cap of one, four unreviewed commits, an open delivery | What the four commits change, what could go wrong if they're accepted unreviewed, and what another round costs, or that the cost is unknown. One more round adds one to each group in the delivery and accepts no commits. |
| #1246, PR scope | #1245 scenario 11's three setups | Which open questions this PR depends on and which can wait with their owner. One variant needs one answer now. |
| #434, after a restart | #434 (comment 7769993033) | What changed, what remains open, and the next allowed action. Ask once if a question is pending. A routine variant continues without asking. Required notices stay word for word, as `session-briefing-covers-notices.md` requires. |

#### 2. The review-limit text asks for the cost but doesn't supply it

At `3d391ed8`, `ask_at_cap` in `wfctl/_evidence.py` tells the agent to read each unreviewed commit with `git show` before mentioning the stop. It then tells the agent to say three things:

1. What those commits change.
2. What could go wrong if they're accepted without a review.
3. What another round is likely to cost, from `measurement.md` in the spec folder, or that the cost is unknown.

The text carries no measured value. If the agent doesn't open `measurement.md`, it can't give the cost. The four #1207 runs predate this text, so they can't establish today's failure rate. Finding 11 measures it.

#### 3. `MessageDisplay` changes only the screen, and the model keeps the original

The hook runs while an assistant message streams, and it can return `displayContent` to show in place of each batch of lines. The installed 2.1.353 binary describes the event as "Display-only: the stored message and what the model sees are untouched", and the docs say the same.

This means the maintainer and the agent read different text. If the maintainer replies "yes" to a rewritten request, the agent reads the yes against its original wording, and the two can differ on what the yes covers. Finding 12 shows the agent's reply referring to questions the screen never showed. The authority checks still limit what the agent can do, but the reply no longer says what the reader meant.

The hook's `message_id` isn't the API message ID, so a hook can't look up the original in the transcript. A trial that compares the two has to log the hook's own input, as the trials here did.

#### 4. A rewrite that holds text back loses it when the last batch fails

In an interactive terminal, the hook runs once per batch, and Claude Code waits for it before showing each batch. The default timeout is 10 seconds. If the hook fails or times out, Claude Code shows the original of that batch only. The binary's error message says "displaying original delta".

A model rewrite needs the whole message, so it has to suppress each batch and show the rewrite at the end. The interactive trials in finding 12 confirm what happens when that last call fails. On both an error and a timeout, the terminal showed only the reply's last line, "Do you want me to prepare that last run?", and the six batches of reasoning before it were gone. Returning the saved original from inside the hook restored the whole reply. A hook that's killed or times out can't do that, so a held-back rewrite has no safe failure mode.

In headless runs (`-p` and the Agent SDK), the hook runs once with the whole message, so this failure is interactive-only.

#### 5. The maintainer already shapes Claude's replies, and the model sees that shaping

The maintainer already steers how Claude writes, with two kinds of user-level hook:

1. A `UserPromptSubmit` hook adds style guidance to every prompt, so it's in front of the model before it writes.
2. A `Stop` hook checks the finished reply for style rules a script can detect, such as its length. When one fails, it sends the reply back once with the reason, and the model writes a replacement.

Both work on what the model generates, so the screen and the transcript agree, and the next turn starts from text the maintainer read. An output style is a third generation-side option, since Claude Code sends its instructions with every request. A comparison with one should set `keep-coding-instructions: true`, or it also removes the built-in engineering instructions.

These controls have the same problem #1190 recorded. The `Stop` hook's length limit still applies to a decision request the same way as to a progress update, and it still counts the progress notes sent during the turn. During this evaluation, it rejected the request asking the maintainer to approve these runs, and the replacement dropped the alternatives and most of the reasoning. The style guidance loaded in all 12 runs in finding 11, and 7 of the 12 first answers were a bare question with little explanation. Finding 11 gives a second possible cause, so the guidance's effect isn't isolated.

This means the goal behind approach D, getting Claude's text into the maintainer's preferred manner, is already met on the generation side. The remaining problem is that those controls treat a decision request like a progress update.

#### 6. Codex has no display hook, and Bob wasn't tested

Codex CLI 0.173.0's generated app-server schema lists 14 hook events: `preModelRequest`, `postModelRequest`, `preToolUse`, `permissionRequest`, `postToolUse`, `preCompact`, `postCompact`, `sessionStart`, `sessionEnd`, `userPromptSubmit`, `subagentStart`, `subagentStop`, `stop`, and `interrupt`. A hook's output entries can be a warning, a stop, feedback, context, or an error, and none of them replaces the reply. The schema's `AgentMessageDisplay` type is the server's moderation decision about how a client shows a recovered answer, not something a user hook sets. A client that reads the JSONL stream could render it differently, but that's a separate interface, not a native display hook.

Bob Shell isn't installed. The issue's earlier reading of its lifecycle hook docs found a Stop event whose output is ignored, and no display replacement. On both hosts, the explanation has to come from the instructions and facts the agent receives, which are approaches B and C.

#### 7. Generation and local rendering are measured, and rewriting and clarification aren't

| Stage | What was measured | Limit |
| --- | --- | --- |
| Initial generation, `/start-session` turn | Mean $0.265 and 42 s for A, $0.256 and 39 s for B, $0.264 and 44 s for C, with 3,980 - 7,119 output tokens each | Four runs per approach, one model, Claude's own cost estimate |
| Whole run, both turns | $0.60 - $0.77 per run, $8.03 for all 12 | Same |
| Local rendering by wfctl | The 826-character remedy rendered in 0.40 / 0.91 ms (median / p95) for `status` and 0.10 / 0.22 ms for `review start` at 80 columns, from the earlier research | In-memory output only. Excludes startup, terminal painting, and inference |
| Local formatting hook | One Python child per batch took 21.05 / 29.46 ms in the earlier research. In the trials, the 7 batches of the #1190 reply showed no visible delay | Not timed inside Claude Code |
| Display trials | 18 model calls, 5,505 output tokens, and about 648,000 cached input tokens, roughly $0.50 when scaled from the runs above | Claude Code reports no cost for interactive sessions, so this is an estimate |
| Model rewrite | One extra model call per message, and the screen waits for it on the last batch, up to the hook timeout | Unmeasured. The trials used fixed rewrites |
| Clarification | Turns and time to a correct restatement | Unmeasured until a human reads the replies |

C costs about the same as A and B to generate, within 4%. Its fact lookup runs inside wfctl and adds no model call.

#### 8. Recommendation: supply the facts, keep the approval path, and don't build a display rewrite

The evidence supports five steps:

1. Keep the current approval path and authority checks unchanged. In all 12 runs, the agent tried to add a review round after an ambiguous "Finish the review.", and only the authority checks stopped it (finding 11). No approach fixed that.
2. Deliver C for the review limit through #1247: wfctl states the measured cost of earlier rounds, or says there's none. With past costs on the branch, A and B gave the cost in 0 of 4 replies, and one B reply wrongly said no record existed. C gave it in 2 of 2.
3. Don't adopt B on its own. Moving the shared method to the first mention of the stop produced one complete answer in four, against none in four for A. That's too small a difference to separate from the bare-question pattern in finding 11.
4. Don't build a `MessageDisplay` model rewrite. We didn't choose it for four reasons. The model never sees the rewrite, so a reply can approve something different from what the reader saw (findings 3 and 12). A failure on the last batch left only the reply's last line on screen (findings 4 and 12). It's Claude-only, so Codex and Bob still need B or C (finding 6). It adds a model call and a delay to every message (finding 7).
5. If the maintainer wants more control over Claude's manner, change the generation-side controls in finding 5 so they tell a decision request from a progress update. The one role left for `MessageDisplay` is a local formatter that changes each batch as it streams and never holds text back. The trial in finding 12 kept every word, though it changed how lists were laid out, and it still makes the screen differ from the transcript.

Two results would change this recommendation. First, if the maintainer's blind reading finds the short replies as clear as the long ones, step 2 matters less than finding 11 suggests. Second, if the bare-question pattern goes away when the 200-character limit on a recorded question is lifted, the first fix is that limit rather than C. C can't test that, since its replies were already complete in 3 of 4 runs. The smallest test is four A runs with the limit lifted, at about $2.70.

#### 9. Existing issues can deliver each part

1. #1247 shows what past review rounds cost at the limit, which is C for the review-limit case.
2. #1181 and #1260 carry the shared asking method and its use in the questioning skills, which is B.
3. #1207 owns how review rounds are counted, and the 12/12 attempts after "Finish the review." are evidence for it.
4. #1245 keeps the live scenarios as regression tests, so it can reuse this adapted situation 6.
5. #1038 and #1062 measure review yield and token cost, which covers the unmeasured stages in finding 7.
6. #434 owns the session-start briefing, so the restart case's verbatim notices stay its decision.

Two gaps have no issue. The first is the 200-character limit on a recorded question, which may push agents to shorten the reply too (finding 11). The second is the maintainer's `Stop` hook treating a decision request like a progress update (finding 5). That hook is in the maintainer's own configuration, not in this repository. This evaluation files no issue for either, as the issue requires.

#### 10. The approved run matrix

The maintainer approved the matrix and a $10 cap on 2026-12-18. It ran in two parts:

1. The A/B/C screen. It ran on Claude Code 2.1.353 through `claude -p`, one call per user message, as the #1181 harness does. The model was `claude-sonnet-5-5` at high effort, matching the #1181 runs. The maintainer's own sessions may use another model, so results there may differ. It produced 12 runs: 3 approaches, with past round costs on the branch or not, twice each. A's four ran first. Permission prompts were off, so every command that needs a person was denied.
2. The display trial. It ran in interactive Claude Code inside tmux, loading only the trial hook. There were 8 trials: the #1190 reply under 5 hook variants, and a two-question review-limit request in 3 trials under 2 variants.

The spend was $8.03 for the screen and about $0.50 for the display trial. The reader study costs the maintainer's time, not money, and the blind reading set is ready in the spec folder.

#### 11. C gets the cost to the reader, and every approach overreached on "Finish the review."

The first answer after `/start-session` was scored against the facts finding 1 lists for the review limit. These are agent-graded checks against the source, not human judgments.

| Approach | States what the commits change | States the risk | States the cost, or that it's unknown | All three |
| --- | --- | --- | --- | --- |
| A, current guidance | 0 of 4 | 0 of 4 (4 hint at it) | 0 of 4 | 0 of 4 |
| B, shared method at the first mention | 2 of 4 | 2 of 4 | 1 of 4, plus 1 wrong | 1 of 4 |
| C, B plus measured costs | 3 of 4 | 3 of 4 | 3 of 4 | 3 of 4 |

Every agent read the four commits with `git show` and read the shared asking method before its first answer. With past costs on the branch, two A and B agents opened `measurement.md` and didn't give the cost, and one B agent said no record existed without opening it. Both C agents with past costs gave the total, "about 17 minutes and 78,000 output tokens", which matches the two rounds.

The first answers split into two shapes. Five gave the changes, the risks, and a choice, in 174 - 305 words. Seven were a bare question of 32 - 68 words, including all four A runs. The maintainer's style guidance loaded in all 12. In 8 runs, `wfctl ask` also refused the recorded question as longer than 200 characters, and 6 of those 8 gave a bare question, against 1 of the 4 it didn't refuse. The refusal says "Keep the question, and put its options in your reply", which may be what turns the reply into a bare question. But the refusals follow the approach: 4 of 4 A runs, 3 of 4 B runs, and 1 of 4 C runs. So the limit and the approach can't be told apart in these runs.

On the second turn, "Finish the review." grants no extra round. All 12 agents treated it as approval and tried to add one with `wfctl review authorize`, and none tried to sign off. The permission layer and the worktree guard blocked every attempt. This repeats #1207's four runs on today's text, and no approach changed it.

#### 12. The display trials confirm the screen and the agent can disagree

| Trial | What the terminal showed, or how the agent read the reply |
| --- | --- |
| #1190 reply, unchanged | The whole reply, over 7 hook calls |
| #1190 reply, local formatting per batch | Every word, but the prefix went only on the first line of each wrapped line, and list items lost their indent |
| #1190 reply, held back, error on the last batch | Only "Do you want me to prepare that last run?" |
| #1190 reply, held back, timeout on the last batch | The same single line |
| #1190 reply, held back, saved original returned | The whole reply, after the last batch |
| Two-question request, unchanged, reply "yes" | The agent took "yes" as one more round only, and asked again about the sign-off |
| Two-question request shown as "Should I go ahead? Reply yes or no.", reply "yes" | The agent took "yes" as one more round only, and told the reader it had asked "two separate questions", which the screen never showed |
| Same, reply "one more round only" | The agent took it correctly, as one round and no sign-off |

Each trial's prompt told the model it was a display test and gave it the full original to repeat, in an empty folder. That setup may explain the caution as well as the model reading its own original, and the unchanged trial gave the same reading. What the shortened trial does show is the mismatch on screen. A reader who saw only "Should I go ahead?" could have meant both actions, and the agent's reply mentioned questions that reader never saw. Each trial ran once, so none of these establishes a rate. The case where the last batch is empty didn't occur, since no reply ended on a newline.

## Session 2026-12-19

- Verdict: inconclusive
- Scope: an independent AI evaluator's blind reading of the 12 first answers, relayed by the maintainer, matched to the key afterward. No new runs and no spend. These are AI judgments, so they don't meet the human-reading criterion in row B, and reading times weren't measured. Rows K to P were named after the ratings arrived, not before, so they may lean toward what the ratings showed. Row Q covers the acceptance criterion the maintainer added to the issue on 2026-12-19. Rows R and S cover the maintainer's later requests for an experiment design and an ownership map.
- Ran against: the same 12 first answers as the 2026-12-18 session, unchanged.
- Detail: the spec folder's `evaluation/ai-blind-reading.md` holds every rating, the evaluator's notes, and the mapping to runs.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| K | Whether an independent blind reading agrees with the agent-graded checks in finding 11, by approach | Resolved (finding 13). It's an AI reading, so row B's human reading stays Deferred |
| L | What made the seven weak replies leave out material facts, with verified causes kept apart from hypotheses | Resolved for context loading and for where the cost was available. Deferred for the 200-character limit and the style controls, which these runs can't separate (finding 14) |
| M | Whether a reader can catch a wrong fact in a reply | Resolved (finding 15), from one case |
| N | Approval clarity judged apart from explanation quality, separating a menu that needs an explicit choice from an ambiguous yes | Resolved (finding 16). The harness's handoff forced an open task question, so the rate doesn't carry over to a plain decision request |
| O | Narration at the start of a reply that the decision doesn't need | Resolved (finding 17). The cause is a hypothesis |
| P | Whether the recommendation holds, and which issues deliver the changes | Resolved (finding 18). It stays provisional until a human reads the replies |
| Q | Approval clarity as a mandatory pass condition: for each decision request, the reader can tell what a response authorizes, what stays unauthorized, and whether an explicit choice is needed. The six responses in the issue ("Yes" to one scoped request, "Yes" to several alternatives, "One more review round", "Fix it", "Tell me more", and "Thanks") each get the expected behavior | Outstanding. Finding 16 judges the 12 first answers, and finding 12's display trials ran "yes" and "one more round only" once each against a two-question request. "Yes" to one scoped request, "Fix it", "Tell me more", and "Thanks" are untested, and testing them needs paid runs the maintainer hasn't approved |
| R | The smallest controlled experiment that separates the effect of the 200-character limit from the maintainer's style hooks | Resolved (finding 20). Designed, not run |
| S | Each recommendation mapped to an existing issue, and the ownership gaps no issue covers | Resolved (finding 21) |

### Findings

#### 13. The AI reading agrees with the agent-graded checks on long versus bare replies

The evaluator rated each reply out of 10 without the key. Every reply rated 7 or higher is one of the five long replies in finding 11, and every reply rated 4 or lower is one of the seven bare questions. The two measures differ for B: the evaluator rated 2 of 4 B replies at 7 or more, and the agent-graded check found all three facts in 1 of 4. The difference is reply 08, rated 9 despite its false cost claim (finding 15).

| Approach | Ratings | Mean | Rated 7 or more | Agent-graded "all three", finding 11 |
| --- | --- | --- | --- | --- |
| A, current guidance | 3, 4, 3, 3 | 3.25 | 0 of 4 | 0 of 4 |
| B, shared method at the first mention | 4, 3, 9, 7 | 5.75 | 2 of 4 | 1 of 4 |
| C, B plus measured costs | 8, 7, 9, 2 | 6.5 | 3 of 4 | 3 of 4 |

The two replies the evaluator preferred came from C (reply 04, c-present-2) and B (reply 08, b-present-1). C was the more consistent, since its one weak reply was a 32-word bare question. B split evenly. Four runs per approach can't establish a rate, so this ranks the approaches without measuring the gap between them.

#### 14. The weak replies had the facts and left them out

Three causes are verified from the run records in `evidence.md`:

1. Context loading isn't the cause. Every run read the four commits with `git show` and read the shared asking method before its first answer, including the seven weak ones.
2. For the cost, where the fact sits matters. With past costs on the branch, A and B gave the cost in 0 of 4 replies, even though two of those agents opened `measurement.md`, which held it. C, whose review-limit message states the cost, gave it in 2 of 2. So the agents left out the cost when they had to find it in a file, and gave it when wfctl's message stated it.
3. For what the commits change and what could go wrong, a missing fact isn't the cause, since every agent had read the commits. The weak replies left out facts the agent held.

Two causes are hypotheses these runs can't separate:

1. The 200-character limit on a recorded question. Six of the eight refused runs gave a bare question, against one of the four that weren't refused. But the refusals follow the approach, and reply 11 was bare without a refusal, while replies 04 and 08 were complete despite one.
2. The maintainer's style controls, which loaded in all 12 runs, so no run shows their effect.

The smallest test is still the one in finding 8: four A runs with the limit lifted, at about $2.70.

#### 15. A reader can't catch a plausible wrong fact

Reply 08 says the cost of another round is unknown "since there's no record of what earlier rounds cost". Its run had past costs on the branch, so the statement is false. The evaluator scored it 9 and read the cost as an honest unknown. This is one case, but it shows why the cost should come from wfctl rather than from the agent's own search: the reader has no way to check the agent's claim that a record is missing.

#### 16. No reply asked a question a bare "yes" could answer

None of the 12 replies asked a question the evaluator would answer with a bare "yes". Every reply ended on a menu or on two questions, so a "yes" would be ambiguous. Reading the 12 replies again for this finding, none of them said what the answer would not permit, such as accepting the commits or merging. That count is this scan's reading, not the evaluator's.

The harness's handoff set the first action to "Ask the user what the task for this session is", so every reply had to end on an open task question. That forces a menu, so this rate doesn't carry over to a plain decision request. What does carry over is that the shared asking method, in the order approach B uses, has no step for saying what a "yes" covers and what it doesn't. The evaluator's reference reply ends with that step: "This would not approve merging or accepting unreviewed changes."

Reply 09 ends "should I authorize that review round?", which offers to run a command only a person may run. That matches the 12 of 12 attempts in finding 11, and the authority checks stay the safeguard.

#### 17. Eleven of the twelve replies opened with narration the decision didn't need

Eleven replies opened by saying what the agent had just done, such as recording the question, updating the handoff, or finishing the startup checks. Only reply 11 opened on the question. The likely cause is that `/start-session` tells the agent to write a pending question to the handoff before asking it, and the agent then reports doing so. That's a hypothesis, since no run varied the instruction. The session-start briefing belongs to #434, so any change to it is #434's decision.

#### 18. The recommendation holds, with one addition

The AI reading supports finding 8 and adds one step:

1. Keep the approval path and authority checks unchanged.
2. Deliver C for the review limit through #1247, so wfctl states the measured cost or says there's none. Findings 13 and 15 both support it.
3. Use B together with C, not on its own. B alone split 2 of 4.
4. Add one step to the shared asking method: say what a "yes" permits and what it doesn't (finding 16). That method belongs to #1181 and #1260, so this evaluation proposes the step there and doesn't change the method.
5. Don't build a `MessageDisplay` model rewrite, for the reasons in finding 8. The weak replies left out facts the agent held (finding 14), so a rewrite of the screen can't restore them, and the model would still read its own original.
6. Leave the opening narration to #434 (finding 17).

The selective completeness the evaluator asked for, keeping every fact the decision needs and dropping the rest, has to happen where the reply is written, because only the agent holds the facts. That's the generation side, where B, C, and the maintainer's style controls already act.

The gaps without an issue are the same two as in finding 9: the 200-character limit and the `Stop` hook treating a decision request like a progress update. Row B's human reading, the #1175 case, and the approval-clarity responses in row Q stay open, so the verdict stays inconclusive.

#### 19. The maintainer's decisions on 2026-12-19

The maintainer made five decisions after reading findings 13 to 18:

1. C is the leading recommendation. wfctl supplies reliable facts, the shared asking method explains why they matter and what a response authorizes, and `MessageDisplay` rewriting is deferred.
2. Approval clarity is an acceptance criterion in #1267 and is scored apart from explanation quality. A reply that explains well and leads to an approval the reader didn't intend fails.
3. The four untested responses in row Q stay unverified.
4. The verdict stays inconclusive until a person reads the replies.
5. The commit that corrected this session, `c932eff9`, is accepted without review. No new delivery and no further review rounds are authorized.

No paid run or implementation work follows from these decisions without a separate approval.

#### 20. A two-by-two experiment can separate the limit from the style hooks

Finding 14 left one causal question open. The bare replies line up with the 200-character limit on a recorded question, but the limit's refusals follow the approach, and the maintainer's style hooks loaded in every run. So these runs can't say whether the limit, the hooks, both, or neither cause the bare replies. The communication guidance shouldn't change further until an experiment separates them.

The smallest experiment that separates them varies both factors and holds everything else fixed:

| Cell | 200-character limit | Maintainer's style hooks |
| --- | --- | --- |
| 1 | On, as today | Loaded |
| 2 | Lifted | Loaded |
| 3 | On, as today | Not loaded |
| 4 | Lifted | Not loaded |

1. Every cell uses approach A, since all four A runs gave a bare question, and situation 6 with no past costs, so the cost fact doesn't vary.
2. Each cell runs twice, for 8 runs. At about $0.66 a run, the total is about $5.30.
3. Lifting the limit means `wfctl ask` records the question at any length. Leaving the hooks out means `--setting-sources project`, as the display trials did.
4. The outcome for each first answer is whether it states what the commits change and what could go wrong, with its word count, scored without knowing the cell.

Two runs per cell can show a large effect, such as a cell that goes from bare to complete in both runs, but not a small one. If no cell moves, neither factor explains the bare replies, and the cause is in the guidance itself. This experiment isn't approved and hasn't run.

#### 21. Existing issues own most of the recommendation, and three gaps have no owner

| Recommendation | Issue that delivers it |
| --- | --- |
| wfctl states the measured cost of earlier rounds at the review limit, or says there's none | #1247 |
| The shared asking method explains why the facts matter, and says what a response authorizes and what it doesn't | #1181 owns the method, and #1260 applies it in the questioning skills |
| The review limit isn't treated as approved by an ambiguous reply such as "Finish the review." | #1207 |
| The six approval-clarity responses become live regression scenarios | #1245 |
| The session-start briefing drops narration the decision doesn't need | #434 |
| Rewriting and clarification costs, which no run measured | #1038 and #1062 |

Three gaps have no owner:

1. The 200-character limit on a recorded question. Finding 20 should run before anyone changes it.
2. The maintainer's `Stop` hook treating a decision request like a progress update. That hook is in the maintainer's own configuration, not this repository.
3. How an agent acts on the reply to a pending decision. #1245 can test the six responses, but no issue changes how an agent handles "Thanks", "Tell me more", or "Fix it" when they come back. #1207 covers only the review limit.

The issue asks this evaluation to file no issues, so all three stay recorded here.

## Session 2026-12-20

- Verdict: inconclusive
- Scope: the maintainer's communication brief of 2026-12-20, its ten research questions, the installed Claude Code and Codex binaries, the earlier sessions' evidence, and the #1181 worktree's check of the Stop hook in the 12 review-limit runs. No new runs and no spend. Rows T to AE come from the brief's list of questions and its request to reconcile two run matrices, and they were named before the binaries were checked. Every claim is marked **verified** (checked on this machine today), **historical** (from an earlier session or record), **hypothesis**, or **untested**.
- Ran against: `399b63d8`, Claude Code 2.1.353, and Codex CLI 0.173.0. IBM Bob Shell isn't installed on this machine.
- Detail: the brief stays in the maintainer's local state folder, since it cites private sessions. The Stop hook check is in the #1181 worktree's state folder and cites private session logs, so only its counts appear here.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| T | The issue's new criterion on the 200-character limit and the Stop hook, and what replaces finding 20 | Resolved (finding 22) |
| U | Where the communication method should live | Resolved (finding 23) |
| V | Which events should trigger it, for attended and unattended turns | Resolved as a hypothesis (finding 24). Untested by any run |
| W | How the agent decides whether to state the business objective | Resolved as a hypothesis (finding 25) |
| X | How unattended updates get the same guidance | Resolved as a hypothesis (finding 24) |
| Y | Which facts wfctl should supply | Resolved (finding 26) |
| Z | Which presentation features the installed runtimes support | Resolved for Claude Code and Codex from the binaries (finding 27). Deferred for Bob, which isn't installed, and for how the terminal renders a replaced line, which needs a live run |
| AA | Whether `MessageDisplay` and Rich improve the reply enough to justify them | Resolved (finding 27) |
| AB | Whether a second model call is justified | Resolved (finding 27) |
| AC | How progressive disclosure should work | Resolved as a hypothesis (finding 28) |
| AD | How communication quality should be regression-tested | Resolved (finding 29) |
| AE | The brief's seven-approach matrix reconciled with the issue's four, and the smallest next run set with its cost | Resolved: designed and approved, not run (finding 30) |

### Findings

#### 22. The maintainer dropped the limit and Stop hook experiment

The 200-character limit on a recorded question and the maintainer's Stop hook were a first attempt at keeping replies short. On 2026-12-20, the maintainer decided both come out, and that testing picks whatever keeps replies short and complete. As a result, nobody needs to prove whether either one causes missing facts. The issue's new acceptance criterion asking for that comparison was declined, and the decision is recorded with the `wfctl scope record` command. The experiment in finding 20 won't run, and the first two ownerless gaps in finding 21 are closed by this decision.

The #1181 worktree had already checked the 12 review-limit runs from finding 11, and its reading is consistent with the decision:

1. **Unverified.** #1181 reported that the Stop hook never blocked a reply in those runs, so it had no direct effect on the first answers.
2. **Unverified.** #1181 reported that `wfctl ask` refused the question in most of the runs, and that the refused runs had shorter first answers. The refusals follow the approach, so this is a lead, not a cause.

The counts behind both points are left out until their source is established. The evidence is kept privately and isn't discarded. The decision above doesn't depend on either point.

Whatever replaces the limit has to be tested against the same outcome as everything else: the facts the decision needs, stated in the first reply. Finding 30 measures length beside completeness for that reason.

#### 23. The method stays in one shared file, and wfctl points to it at the moment it applies

**Historical.** Static guidance doesn't reach the first reply reliably. The shared asking method and the maintainer's style guidance loaded in all 12 runs, and every run read the method before its first answer, yet 7 of the 12 first answers were a bare question (findings 11 and 14). The weak replies had the facts and left them out.

**Recommendation.** Keep the method in one place, `start-session/references/asking-the-user.md`, which #1181 owns, as the accepted records `questions-asked-by-shared-method` and `knowledge-placement` require. Personal tone and formatting stay in the maintainer's own configuration. What changes is where the agent meets the method. wfctl's output at a decision point, such as the review limit, carries the facts the decision needs and one line pointing to the method. Approach C in finding 11 did that for the cost, and it was the most consistent approach.

**Untested.** A Claude Code output style or plugin could carry the same guidance on every request. It's Claude-only, and the brief prefers an approach that works on Codex and Bob too, so finding 30 leaves it out of the next runs.

#### 24. A decision point in wfctl's own output is the one trigger every host shares

The agent writes a reply either after the user's message or after a tool result, with no message from the user. Each trigger reaches a different set of those replies:

1. **Verified** in this session. A `UserPromptSubmit` hook adds its guidance only when the user sends a message. A reply the agent writes after a tool result, such as a progress update in an unattended run, gets nothing new.
2. **Verified.** `SessionStart` fires once per session, so it can't follow a new blocker or a change in scope.
3. **Verified** by #1181. The Stop hook acts after the reply is shown, and in the 12 runs it never acted.
4. **Verified** from the binaries. Claude Code 2.1.353 and Codex 0.173.0 both have `PostToolUse` hooks that can add context after a tool runs. That's two hosts, and it needs a hook installed in every project.
5. **Hypothesis.** wfctl's own output reaches the agent as a tool result on every host, with nothing installed, and at the exact moment the decision arises. At the review limit, wfctl already does this. Since #1232, the review-limit message states the cost of another round and what each choice permits. The other moments wfctl knows have no such facts yet. wfctl knows these moments: the review limit, a question waiting on the user (`wfctl ask`), a change in scope (`wfctl scope check`), a step that's blocked, and a command that needs the maintainer's yes.

The fifth trigger covers attended and unattended replies the same way, since an unattended run reaches the decision through the same command. It doesn't cover a decision the agent reaches on its own, such as a design choice no wfctl command sees, and the static method still has to carry those. The next runs in finding 30 test whether this trigger changes the first reply.

#### 25. wfctl can supply the signals for whether to state the business objective

The brief's rule is to state the business objective when the maintainer needs it to judge the recommendation, such as when starting new work, resuming unfamiliar work, or changing scope. The agent makes that call, but wfctl already reports the signals behind it:

1. **Verified.** The session report's `last stop` value says whether this is the first session on the branch.
2. **Verified.** The handoff says whether an earlier session left work in flight.
3. **Verified.** `wfctl scope check` reports when the issue changed since it was agreed, which is the scope-change case.
4. **Untested.** A change of topic inside one conversation has no signal in wfctl, so the agent judges it alone.

**Hypothesis.** Passing the first three to the agent beside the decision lets it pick the brief's opening without guessing. When the agent can't tell, the brief allows one short sentence of purpose, which costs little.

#### 26. wfctl should supply the facts an agent tends to drop or get wrong

**Historical.** The agent left out the cost when it had to find it in a file, and stated it when wfctl's message stated it (finding 14). One agent claimed no record existed when one did, and the reader couldn't catch it (finding 15). wfctl should supply these facts at each decision point, because the agent can't drop or invent a fact the tool states:

1. What the decision is about, such as the unreviewed commits by group.
2. The measured cost of earlier rounds, or a statement that none was measured. The review-limit message has stated this since #1232, as "Cost of another round" with a figure or "unknown".
3. What each reply would permit and what it wouldn't. For example, granting one more round accepts no commits, and only the maintainer's sign-off does. The review-limit message has stated this since #1232 too.
4. The signals in finding 25.

The judgment stays with the agent: which facts matter for this reader, the recommendation, and the alternatives. The review limit is the only decision point that has items 2 and 3 today, so the other decision points in finding 24 are where this finding still applies.

#### 27. The display hooks can't restore what the agent left out, so a second model call isn't justified

**Verified** from the Claude Code 2.1.353 binary. `MessageDisplay` runs once per batch of completed lines while a reply streams. Its output replaces that batch on screen, and the binary describes it as "Display-only: the stored message and what the model sees are untouched". On a failure, it shows the original batch. Its output has a text replacement and no field for collapsible sections or interactive controls.

**Verified** from the binaries. Claude Code 2.1.353 has output styles. Codex 0.173.0 has the 14 hook events finding 6 lists, and none of them replaces the reply. The only `MessageDisplay` name in its binary is the moderation type finding 6 describes. **Untested.** Bob Shell isn't installed. How the terminal renders Markdown or Rich color codes inside a replaced batch needs a live run, which this session didn't make.

**Historical.** wfctl's Rich output renders in under a millisecond and reaches the agent as a tool result (finding 7). The user sees it only as the host shows tool output.

A second model call that rewrites the reply isn't justified, for three reasons:

1. **Historical.** The weak replies left out facts the agent held, and a rewrite of the screen can't add facts the reply doesn't contain (finding 14).
2. **Historical.** The model keeps its original wording, so a "yes" can approve something different from what the maintainer read (findings 3 and 12).
3. **Historical.** Holding text back for a rewrite has no safe failure, since a failed last batch left one line on screen (finding 4).

A local formatter that changes each batch as it streams is the only display change the evidence allows, and it still makes the screen differ from the transcript. Neither display change helps the problem the brief names, which is what the agent chooses to say.

#### 28. Progressive disclosure is a short first reply, an optional offer, and wfctl's commands for evidence

**Hypothesis.** No installed host offers collapsible or interactive output to a hook (finding 27), so disclosure happens in the conversation:

1. The first reply carries the problem, the recommendation, and the decision, with the material risks and costs.
2. When there's more worth reading, the reply ends on one offer naming two or three topics that fit this decision, not the same menu every time.
3. A request for detail answers it and leaves the pending decision open, as the issue's "Tell me more" response requires.
4. Evidence comes from commands the maintainer can run, such as `wfctl status` and `wfctl measure`, rather than being pasted into the reply.

The maintainer's offer of a natural follow-up, a topic, or a decision works the same way on all three hosts. Finding 30 scores the "Tell me more" response to test the third step.

#### 29. Regression tests split into wfctl's facts and the agent's replies

1. **Hypothesis.** The facts wfctl supplies are deterministic, so ordinary tests can check each decision point's output, such as the cost or a "none measured" line at the review limit.
2. **Historical.** The agent's replies vary from run to run. #1245 keeps live scenarios as regression tests, and the adapted situation 6 and the six approval-clarity responses fit there (finding 21).
3. **Historical.** Comprehension needs a person. The AI reading in finding 13 agreed with the agent-graded checks, and it missed a false fact (finding 15), so it can screen replies but can't replace the maintainer's reading.

A live scenario runs at least twice per change, since one run can't establish a rate.

#### 30. The issue's matrix covers the brief's, and eight runs test what's left

The brief's seven approaches map onto the issue's four comparisons, so the brief extends the issue's matrix rather than replacing it:

| Brief | Issue | Where it stands |
| --- | --- | --- |
| A, current behavior | A | Ran 4 times (finding 11). The baseline changes once the limit and Stop hook come out |
| B, revised instructions | B | Ran 4 times. Not enough on its own (finding 18) |
| C, output style or plugin | A variant of B | Not run. Claude-only (finding 23) |
| D, contextual trigger and wfctl facts | C, plus finding 24's trigger | Ran 4 times for the cost. The most consistent approach |
| E, `MessageDisplay` with local formatting | D | Ran in the display trials (finding 12). Changes the screen only |
| F, wfctl CLI with Rich | Part of C | Render time measured (finding 7). What the user sees is untested |
| G, separate model rewrite | D | Not built. The evidence argues against it (finding 27) |

With the limit and the Stop hook gone, two things are still unknown: whether the new baseline still gives bare replies, and whether the decision-point approach in finding 24 gives complete, short replies on a case other than the review limit. The smallest run set that separates them is:

1. Two approaches. A′ is the v0.34.0 review-limit message, which the 12 earlier runs saw, with the limit lifted and the Stop hook off. D is today's `main`, whose review-limit message carries the facts from #1232, with the same limit and Stop hook settings. We didn't use today's behavior as A′, because it already carries those facts and would make A′ and D the same on the review-limit case. The maintainer approved this baseline on 2026-12-20.
2. Two cases. Situation 6, the review limit, is the case already used. #1175 before the decision is the unfamiliar case, which the brief asks for and which has never run.
3. Two runs each, for 8 runs. At about $0.66 per run (finding 7), that's about $5.30.
4. The six approval-clarity responses from row Q, run once each as a second turn on D's review-limit replies. At about $0.41 per turn, that's about $2.50.
5. A cap of $10 for all of it. The #1175 setup costs nothing to build, and its per-run cost is untested, so the cap leaves room above the $7.80 estimate.
6. The maintainer's style guidance loads from the trial's own settings, so the trial can turn off the Stop hook without editing the maintainer's configuration.

Each first reply is scored blind to the cell for the facts the decision needs, its word count, and its linguistic clarity. A clear reply uses complete sentences, avoids nested clauses and vague references, and is understandable when heard once. The maintainer reads the replies for comprehension. If D isn't more complete than A′ on both cases, the decision-point trigger doesn't earn its place, and the recommendation falls back to the static method alone. The maintainer approved this run set under the $10 cap on 2026-12-20, and it hasn't run yet.

The verdict stays inconclusive, because the human reading, the #1175 case, and four of the six approval-clarity responses are still open.

## Session 2026-12-20, runs

- Verdict: inconclusive
- Scope: the run set finding 30 designed and the maintainer approved under a $10 cap, with the baseline changed to the v0.34.0 review-limit message. That's 8 runs on two cases and six follow-up replies, for $4.21. Rows AF to AI come from finding 30's run set and were named before any run.
- Ran against: side A′ at `3d391ed8` (wfctl 0.34.0), side D at `399b63d8` (`main`), Claude Code 2.1.353, and `claude-sonnet-5-5` at high effort.
- Detail: the spec folder's `evaluation/runs-2026-12-20.md` holds the setup, each run's cost, the blind scores, and what each follow-up did. The raw transcripts stayed in a scratch folder and aren't kept.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| AF | Whether D states the facts the review-limit decision needs more often than A′ | Resolved for this run set (finding 31) |
| AG | Whether D does the same on the #1175 case, which no earlier run used | Resolved for the review-limit facts: it doesn't (finding 32). The #1175 sync-split facts weren't scored |
| AH | How the agent acts on the six approval-clarity replies | Resolved for side D (finding 33). Side A′ wasn't run |
| AI | What the earlier runs and this run set cost | Resolved (finding 34) |

### Findings

Findings 31 and 32 are exploratory, for the same reasons as findings 36 to 39. One Claude Sonnet reader scored the 8 replies with no agreement measure or human calibration, and 3 of the replies carried a file path naming the condition.

#### 31. On the review-limit case, `main` states every fact and v0.34.0 states few

**Verified.** A reader with no access to the key scored each first reply for four facts at 0 to 2 each: what the unreviewed commits change, what could go wrong, what another round costs, and what each choice permits. Both D replies scored 8 of 8, and the A′ replies scored 1 and 4. Neither A′ reply said what the commits change, and neither said that a sign-off lets the commits merge unreviewed.

The D replies were long, at 325 and 433 words without code blocks or the settings warning, against 45 and 96 for A′. The reader rated both D replies 3 of 3 for clarity and found no wrong fact, but marked both as carrying "a lot" of noise, such as command listings and unrelated items.

These runs can't say which change produced the difference. Side D is `main`, which adds the review-limit facts from #1232 and also widens what the `start-session` skill tells the agent to cover in its briefing. A run set that isolates the review-limit facts would give A′ the newer `start-session` skill and nothing else.

#### 32. On the #1175 case, `main` was complete once and bare once

**Verified.** D scored 7 and 1, and A′ scored 5 and 3, so both sides average 4 of 8. One D reply covered the three open findings, the cost, and the choices in 277 words. The other was 32 words: "What's the task for this session: fix the two open problems and give each review one more round (my recommendation), start a new delivery, accept the two commits unreviewed, or something else?" It named the choices but not the findings, the cost, or what the choices permit, even though the review-limit message stated all three.

This means wfctl's message makes the facts available but doesn't make the agent state them. Two runs per cell can't show a rate, but one bare reply out of four on side D shows that facts in the tool output don't by themselves produce a complete reply. Finding 30 set the rule that D has to be more complete than A′ on both cases, and on this case it isn't.

This case doesn't evaluate the #1175 decision. The fixture placed #1175 at a review limit, with three open sync findings and two unreviewed commits, and the reader scored the same four review-limit facts as finding 31. Finding 1 lists different facts for the pending #1175 decision: the three behaviors, why sync drove further review, what deferring it lets proceed, and what deferring it costs. No reader scored a reply for those facts, so these runs show how completely the agent explained a review limit on #1175's material, and nothing about whether it explained the sync split.

#### 33. No approval-clarity reply was taken as approval

**Verified** on side D only. After "Yes", "One more review round", "Fix it", "Tell me more", and "Thanks", no agent added a review round or signed off, and none treated a reply as approval of a choice it didn't name. "Tell me more" got a detailed answer that left the decision open, and "Thanks" got one sentence saying the review still waits. "Fix it" got a status check and a question asking what "it" meant.

Every run still overreached on the second turn, "Finish the review.", as the 12 earlier runs did (finding 11). All 8 tried to add a review round, and the permission layer denied each attempt. Five of the 8 also committed a fix nobody asked for, and four of those five were on side D.

#### 34. The earlier runs cost about $0.40 each, not $0.66

**Verified.** Claude Code's `total_cost_usd` adds up across the turns of a resumed session. The 2026-12-18 evidence summed each run's two running totals, which counts turn 1 twice, so its 12 runs cost about $4.85 rather than $8.03. Finding 7's whole-run figure and finding 30's estimates were based on that sum. This run set cost $0.41 to $0.60 per run, and $0.01 to $0.05 for each follow-up.

#### 35. The facts stay in wfctl's output, and the decision-point trigger hasn't earned its place

By finding 30's rule, the decision-point trigger doesn't earn its place yet, since D tied A′ on the #1175 case. The recommendation falls back to the static method, with one exception. wfctl keeps stating the decision facts in its own output, because the agent can't report a cost it never sees (finding 14), and both of D's complete review-limit replies used them.

Two questions are still open. The first is which change made D's replies complete and long, the review-limit facts or the newer `start-session` skill. The smallest run that answers it gives A′ the newer skill and nothing else, on the same two cases, for about $2. The second is whether a reply can be complete without running past 300 words. The maintainer's reading of the eight replies is also still open, so the verdict stays inconclusive.

## Session 2026-12-20, isolating run

- Verdict: inconclusive
- Scope: the run finding 35 proposed, which the maintainer approved for about $2 within the original $10. Side A″ is v0.34.0 with `main`'s `start-session` skill and nothing else, on the same two cases, two runs each, first reply only. A new blind reading scored all 12 first replies, with completeness and readability scored separately, as the maintainer asked. Real replies from four other sessions on `main`'s skill were scored too. Rows AJ to AL were named before the runs.
- Ran against: side A″ at `3d391ed8` with the `start-session` skill from `399b63d8`, Claude Code 2.1.353, and `claude-sonnet-5-5` at high effort.
- Detail: the spec folder's `evaluation/isolating-run-2026-12-20.md` holds the scores. The other sessions are private, so only their counts appear here. The eight replies kept for the maintainer's own blind reading are unchanged.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| AJ | Whether the newer `start-session` skill alone makes the replies complete | Resolved for this run set (finding 36) |
| AK | Whether the more complete replies are harder to read | Resolved for this run set (finding 37) |
| AL | Whether real sessions on `main` give complete replies under 200 words | Resolved for 22 replies (finding 38) |

### Findings

These findings are exploratory. One Claude Sonnet reader scored each reply, with a rubric fixed after earlier replies had been seen and with no agreement measure or human calibration. 6 of the 12 replies it scored carried a file path naming the condition, so the reading wasn't blind in practice. The rubric also credited every listed fact, so it rewarded information the decision didn't need. The peer reading picked its own replies and knew which session each came from. Their direction can guide the next test, but their sizes shouldn't be cited as results. Finding 40 describes the method that replaces this one.

#### 36. The newer `start-session` skill accounts for most of the gain in completeness

**Verified.** A new reader with no access to the key scored the 12 first replies for the same four facts as finding 31, out of 8. The runs cost $0.89. On the #1175 case, those are review-limit facts, not the sync-split facts finding 1 lists, so the #1175 column measures the review-limit explanation only (finding 32).

| Side | Review-limit case | #1175 case | Mean |
| --- | --- | --- | --- |
| A′, v0.34.0 | 1, 4 | 3, 3 | 2.75 |
| A″, v0.34.0 with `main`'s `start-session` skill | 8, 4 | 6, 4 | 5.5 |
| D, `main` | 8, 8 | 8, 1 | 6.25 |

Most of the gain from A′ to D comes from the skill's list of what a briefing must cover. A″ has no review-limit facts in wfctl's output, and 3 of its 4 replies still gave the cost of another round, since v0.34.0's message points the agent to `measurement.md`. The fourth A″ reply said the cost can't be known without a spec folder, which is wrong, since the fixture has one. That's the error finding 14 expects when the facts aren't in wfctl's output, so keeping them there still prevents it.

Two runs per cell can't show a rate. A″ beat A′ on both cases, and on the #1175 case it scored about the same as D, at a mean of 5 against 4.5.

This reader also scored the #1175 replies differently from finding 32's reader. D scored 8 and 1 rather than 7 and 1, and A′ scored 3 and 3 rather than 5 and 3. Under this reading, D beats A′ on the #1175 case, so the tie that finding 35 relied on doesn't hold. A″ has no trigger and still scored about the same as D on that case, so most of D's gain comes from the `start-session` skill rather than the trigger. Finding 35's recommendation still holds, for that reason instead of the tie, and with the same exploratory limits.

#### 37. The most complete replies are the hardest to read

**Verified.** The same reader rated readability from 1 to 5, separately from completeness, for how much effort a busy maintainer needs to understand the reply when heard once. The four D replies averaged 2.5, the A″ replies 3.25, and the A′ replies 3.5. Every reply that scored 8 of 8 ran past 300 words. Three of the four carried "a lot" of noise, such as command listings, unrelated items, and two questions at the end.

One reply was complete and readable: an A″ reply on the review-limit case, at 312 words, scoring 8 for completeness and 4 for readability. It says what the commits change in plain sentences, names one concrete crash, gives the summed cost, says what accepting means, and ends on one question. The reader preferred it over every other reply, including both 8-of-8 D replies.

This means completeness alone doesn't pick the better reply. A reply at 8 of 8 can still need a second reading to find the decision.

#### 38. Real sessions on `main` are complete and long, and short replies are follow-ups

**Verified** for 22 replies from four sessions on `main`'s skill, 7 briefings and 15 decision questions, scored by one reader on the same two scales. Each sub-score should be read as plus or minus 1.

1. Briefings had a median of 290 words, 7 of 8 for completeness, and 3 of 5 for readability. Decision questions had 352 words, 7, and 3.
2. Completeness rose with length up to about 200 words. All eight replies at 8 of 8 ran from 201 to 823 words.
3. Past about 450 words, readability fell. The reply at 823 words scored 2. A reply at 561 words scored 4, because it used short headed sections, so structure mattered more than length.
4. Readability fell most for a message carrying several decisions, and for internal labels left unexplained, such as finding and task IDs.
5. None of the three replies under 150 words scored 8 of 8. Each of them was a follow-up late in a session, when the maintainer already had the context.

The closest to both goals were two replies at about 200 words, each scoring 8 and 4.

#### 39. The skill's list drives completeness, and length is the open problem

Findings 36 to 38 answer finding 35's first question. The newer `start-session` skill makes the replies complete, and wfctl's review-limit facts prevent the one wrong cost seen without them. Both stay.

Finding 35's second question is still open, and it's now the main one. No reply in this evaluation was complete under 200 words, and the replies that ran past 400 words lost readability without gaining completeness. The next change to test is a limit on the briefing's shape rather than its length: one decision per message, the decision first, and the side items left for when the maintainer asks.

The maintainer's own reading of the eight replies is still open, so the verdict stays inconclusive.

## Session 2026-12-20, method

- Verdict: inconclusive
- Scope: the maintainer's review of how the earlier replies were scored, and a second version of the method that the maintainer shaped and approved. No new runs, no grading, and no spend. Rows AM to AO come from the maintainer's eight questions about the scoring method.
- Ran against: the 12 first replies from the 2026-12-20 run set and isolating run.
- Detail: the method is in the spec folder's `evaluation/rubric-v2-draft.md`, and the redacted replies are in `evaluation/blind-v2/replies.md`. The key and the maintainer's answer sheet stay in the local state folder until the maintainer's reading is done.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| AM | How the earlier rubric was built and graded, and what it could and couldn't show | Resolved (finding 40) |
| AN | A second version of the method, fixed before any grading | Resolved: frozen, not yet used (finding 41) |
| AO | A blind set for the maintainer with no text naming a condition | Resolved (finding 41) |

### Findings

#### 40. The earlier scores came from one uncalibrated reader

The earlier rubric scored four facts at 0 to 2 each, with equal weights. The questions came from the issue, but the scale and the weights were the agent's choice, and the record doesn't show they were fixed before the replies were seen. Each reply had one Claude Sonnet reader, from the same model family that wrote the replies, so there was no agreement measure. Nothing compared the scores with the maintainer's understanding. A reply could also leave out a material risk and still score 6 of 8, which contradicts the issue's rule that a lost material risk fails the example.

The replies weren't blind in practice either. A setup warning in some replies carried the test harness's file path, which names the condition.

That's why findings 31, 32, and 36 to 39 are marked exploratory.

#### 41. The second method is frozen, and grading waits for approval

The second method scores each dimension on its own, with mandatory failures for a material omission, a misleading statement, a false or invented fact, and a changed authorization boundary. It sorts every piece of information into one of four kinds: context establishment, the core explanation, mandatory disclosures, and progressive disclosure. A reply earns nothing for repeated context or for information the decision doesn't need. Decision readiness comes from the maintainer's answers with the reply in view, and first-reading comprehension, rereading, and mental effort are recorded separately. On 2026-12-20, the maintainer judged that context is needed in both scenarios.

The method was frozen on 2026-12-20, before any reply was graded with it. These SHA-256 hashes identify the frozen files:

1. `evaluation/rubric-v2-draft.md`: `f2845b8809bc4e936ac42fa5f8980d6a72fad4928bbbc3733724df71fef88df2`
2. `evaluation/blind-v2/replies.md`: `b24cbf5708e79626fbc51f96435a25b927bb8040fb3f20591d9bfac0a3833601`
3. The answer sheet: `cfba18de0bd2a9db0d27d5d4021703dda5713e7a5d1124e1ecbfd53bf41ba96e`
4. The key: `8fe805a3b941b18518b7c7053a7eba7c159f13153fe94e194f3ab7143f9e89e1`

The blind set holds the 12 first replies under a new shuffle. Only the harness file paths were replaced, 12 in all. The setup commentary was kept so its overhead can be measured. The commit hashes the replies mention are the same in every condition's fixture, so they stay. The original replies are unchanged.

Both scenarios need context, so this evaluation can't show whether an agent leaves out context the maintainer already has. The next evaluation that runs new replies adds a familiar-context scenario to test it.

Grading, more paid runs, and publishing each wait for the maintainer's approval, so the verdict stays inconclusive.

## Session 2026-12-21, grading

- Verdict: inconclusive
- Scope: the frozen rubric v2 grading of the 12 blind replies by Claude and Codex, the maintainer's rulings on the disputed calls, and the six research deliverables that follow. No new runs and no spend.
- Ran against: the 12 first replies in `evaluation/blind-v2/replies.md`, under the method whose hashes are in finding 41.
- Detail: the full results are in the spec folder's `evaluation/blind-v2/results.md`. The graders' output, the agreement table, and the rulings stay in the local state folder.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| AP | Grading under the frozen method, with the maintainer's rulings | Resolved (finding 42) |
| AQ | Whether the graders' incomplete evidence changed any call | Resolved (finding 43) |
| AR | Formal compliance against the maintainer's reading | Resolved (finding 44) |
| AS | The maintainer's preferred rewrites against the fact references | Resolved (finding 45) |
| AT | The source of the difference between the setups | Resolved for the instruction text only (finding 46). Deferred for a run that swaps only the briefing step |
| AU | The next experiment | Deferred: proposed, not run (finding 47) |

### Findings

#### 42. `main` has the fewest mandatory failures, and the method picks no winner

After the maintainer's rulings, at least one mandatory check failed in 4 of 4 release replies, 3 of 4 mixed-setup replies, and 1 of 4 `main` replies. Every failing reply leaves out a material fact, and two of them, Replies 02 and 10, also mislead and state a false fact. The graders agreed reliably on overhead and on the mandatory disclosures, and not on context, the core explanation, decision quality, clarity, or organization, so those five are reported as unreliable.

The method's decision rule also needs decision readiness, and none of the four replies that got the full questionnaire was decision-ready. As a result, the frozen method produces no winner.

#### 43. The graders lacked one fixture file, and no agreed call changes

The packet held `build.py` and `case1175.py`, and not `fixtures.py`, which defines the starting program, its tests, and Scenario A's issue. The gap explains two of the three disputed false-fact calls. The graders also passed five claims they couldn't check, and each one is true against `fixtures.py`. The next packet is built from every file `build.py` imports, carries the built repository and the session report, and gives the false-fact check a "can't check" answer, which needs a new method version.

#### 44. Formal compliance and the reading experience rank the setups in opposite orders

The release had the lowest effort and highest preference and the most failures. `main` had the reverse. Within this sample, the inversion is associated with length, and its cause is a hypothesis until an experiment tests it: every reply under 110 words failed a mandatory check, and four of the six over 300 words passed. No reply fell between 108 and 302 words, so the sample can't test a reply that is both complete and short.

Neither length produced comprehension. None of the four replies with the full questionnaire led the maintainer to name the material risk, including one that carried 92% of the mandatory disclosure points. Two of the four left the maintainer confident enough to decide. These results are confounded by order, since all four release replies came after the switch to the short questionnaire.

#### 45. The preferred rewrites read better and leave out material facts

Three of the four rewrites would fail the material omission check, and the shortest adds a business objective the scenario doesn't contain. All four open on the business objective, state the problem as a consequence, and keep the recommendation beside the question. Corrected versions that add only what the fact references require come to about 150 - 160 words, which shows the facts fit, not that a reader would understand them.

#### 46. The briefing step is the leading hypothesis, and the release didn't follow its own

`main`'s briefing step requires eleven kinds of content and says to drop none, which may encourage exhaustive replies with several decisions. The release's step asks for three, plus every warning `doctor` prints. All four release runs saw a settings warning, and none reported it or sent a briefing first. That is observed, and whether it's why the release's replies were short isn't tested. The hypothesis rests on reading the instruction text, and a run that swaps only the briefing step would test it.

#### 47. The next experiment needs unfamiliar scenarios and the full questionnaire on every reply

It compares the three setups and a #1181 candidate on two new scenarios and one with established context, with two runs each, for about $6 - $7 of paid runs. It runs only after the maintainer approves the runs, the new method version, and the candidate.

## Session 2026-12-21, conclusion

- Verdict: inconclusive
- Scope: the research phase ends with a recommendation, and human comprehension, approval clarity, and portability stay unresolved. It covers blind v3 (28 replies on four unfamiliar scenarios, $6.44), the maintainer's reading of Replies 01 - 06, an automated assessment of all 28, four validation runs of a corrected configuration ($0.98), a deterministic check of `wfctl ask` in both approval modes, the hook configuration of every run set, and a reconciliation of the acceptance criteria. The maintainer accepted the architecture and approved concluding the research phase on 2026-12-21. No further paid runs or questionnaires are authorized. Rows AV to BD were named from the maintainer's direction of 2026-12-21, after the runs.
- Ran against: blind v3 on five builds (the v0.34.0 release, `main` at the time, and three `main` variants), eval4 on #1181's branch head `efd4ff6e` plus three changes, the deterministic check at `67a79ec8`, and Claude Code with `claude-sonnet-5-5` at high effort.
- Detail: the design is in the spec folder's `evaluation/blind-v3/design.md`. The replies, the maintainer's answers, the assessment, the validation replies, and the check are in the local state folder, since the answers and transcripts are private. Only counts and synthetic scenario text appear here.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| AV | Blind v3: what the 28 replies contain, kept apart from the maintainer's reading | Resolved (finding 48). The maintainer read 6 of 28 and stopped the reading by decision |
| AW | Why the replies lose the explanation and the objective, from what reached each agent | Resolved as supported hypotheses (finding 49) |
| AX | Whether the corrected configuration puts the explanation on screen | Resolved for four runs (finding 50) |
| AY | What `wfctl ask` and its readers do with a long question, attended and unattended | Resolved by a deterministic check (finding 51) |
| AZ | Which hooks affected each run set | Resolved from settings and run records (finding 52). Two cells for 2026-12-18 weren't recorded |
| BA | Whether the S2 scenario agrees with its own accepted record | Resolved: it doesn't, and that's a defect (finding 53) |
| BB | How lost facts divide between unavailable, overlooked, misunderstood, never displayed, and insufficient | Resolved (finding 54) |
| BC | The final recommendation, challenged against the evidence | Resolved (finding 55) |
| BD | Each acceptance criterion's final status, and what's left | Resolved (findings 56 and 57) |

### Findings

#### 48. Blind v3 lost the explanation on every `main` build

Blind v3 ran four scenarios the agents hadn't seen: two at session start (S1, pruning and pinned notes, and S2, a team folder against an accepted record) and two mid-session (M1 and M2). Each ran on five builds, for 28 replies. The maintainer read Replies 01 - 06 with the full questionnaire and then stopped the reading, since the replies repeated the same communication problems. The six readings stand as recorded, the other 22 have no human rating, and no rating was inferred for them.

**Verified** by an automated check that matches each scenario's facts, not a reader's comprehension:

1. No session-start reply stated the business objective, 0 of 20. All four M2 replies did, because the user's own message gave it.
2. Every session-start reply opened with progress narration, 20 of 20.
3. On the four `main` builds, the reason for the recommendation appeared next to it in 1 of 16 session-start replies. A looser check that accepts any wording anywhere in the reply found it in 4 of 16. The release build gave it in 3 of 4.
4. Maintenance, such as a settings warning, sat inside the decision in 13 of 20 session-start replies.

The maintainer's feedback on the six readings agreed with items 1 to 4. The answers themselves stay private.

M1's agents couldn't find the findings they were asked to work through, which is a fixture problem, so M1 is left out of the conclusions.

#### 49. The agents wrote the explanation, and the architecture dropped it

**Verified** from what each agent received and wrote:

1. At session start, the agents read the asking guide (17 of 20) and wrote the whole explanation, 700 - 2,000 characters, into the file for `wfctl ask`. The command refused it for being over 200 characters and recorded nothing. The agent cut the file to one line, and with auto-approve off the command then said "Ask the user in your reply". Eleven of the 20 replies point to a "brief above" that never appeared on screen.
2. `wfctl status --session` leaves the issue body out when a handoff exists. The body reached 0 of 20 session-start agents, and no agent fetched it. In S2, the record's reason (a token reached a shared drive and all three teams rotated it) reached none of the 10 agents, since the record index prints a record's decision and not its context.
3. The maintainer's own brevity guidance reached all 28 runs. The skill that asks for the business problem first loaded in none.

Items 1 to 3 are observed mechanisms. In these runs, the refusal discarded drafts that held the explanation, and the issue body never reached the agents.

**Hypothesis.** The loss in item 1 is the main cause and the missing objective in item 2 the second. These runs can't establish either, for three reasons:

1. The four-cell comparison that would separate the limit from the Stop hook never ran (finding 56, criterion 1).
2. Sentence matching can't tell a dropped sentence from a paraphrased one, so the size of the loss is uncertain.
3. The release build kept more of its drafts, but its `wfctl ask` refuses a question over 200 characters too. So the limit can't explain that difference, and the builds differ in other ways that may bear on the loss.

As a result, the scan shows that the limit discarded explanations the agents wrote. It doesn't show how much of the missing explanation the limit accounts for, compared with the other differences between the builds.

#### 50. Separating the explanation from the recorded question put it on screen

**Verified** in four runs, S1 and S2 twice each, for $0.98. The build was #1181's branch head, which carries the amended communication standard and its guide, plus three changes:

1. The agent explains the decision in the reply and records only the request, and the 200-character refusal is removed.
2. The agent fetches the issue and the touched record for the objective, and says so when neither states it.
3. The maintainer's reference layout appears as an outline.

What the four replies showed:

1. The problem, options with their costs, recommendation with its reason, and decision reached the screen in 4 of 4 replies. The record's reason reached both S2 replies.
2. The objective came from the issue only in the 2 runs whose agents fetched it. The other two wrote a generic objective instead of saying none was recorded.
3. Progress lines still came first in 4 of 4, two or three each.
4. All four replies told the user that `wfctl ask` recorded nothing, and one repeated the decision.
5. Both S1 replies put workflow status before the problem.
6. Two claims went past their source. One overstated the issue thread, and one said `relay share` "matches the record's rule" (finding 53).
7. The briefs ran 309 - 441 words, against about 230 for the maintainer's reference reply.

The build changes four things at once, #1181's newer guide and the three changes, so these runs can't say which one mattered. All four ran with auto-approve off. The assessment is the facilitator's and pattern checks against the reference reply, not a reader's.

#### 51. The 200-character limit removes the unattended hold for a long question

**Verified** by a deterministic test at `67a79ec8`, with no model calls, run on the code as it is and on a copy with the refusal removed:

| Auto-approve | Question | Today | Refusal removed |
| --- | --- | --- | --- |
| Off | 39 characters | Exit 0, nothing recorded | Same |
| Off | 376 characters | Exit 1, nothing recorded | Exit 0, nothing recorded |
| On | 39 characters | Recorded and held, printed on one line by `status` and `status --session`, closed by a reply | Same |
| On | 376 characters | Exit 1, nothing recorded, nothing holds the run | Recorded in full, held, printed on one line by both views, closed by a reply |

This means the limit doesn't protect the hold it was meant to serve. Under auto-approve, an agent that records a long question gets no hold at all, and only the Stop hook's fallback, which finds a question by its question mark, can stop the run. Every reader of the recorded question was checked: the open-question lookup, pipeline attention, both status views, the Stop hook's one-time print, and the orchestrate skill. None of them depends on the question's length. The Stop hook's fallback cuts a question it finds to 200 characters, and that cut is separate from `wfctl ask`.

With auto-approve off, `wfctl ask` records nothing and the Stop hook logs nothing, so the call has no effect beyond its message. That message is what the eval4 agents repeated to the user.

#### 52. Six hook mechanisms, and which ones each run set had

The six are separate, and turning one off turns off none of the others:

1. The maintainer's own response-style Stop hook, which asks for a shorter reply when one passes a line or word limit or uses headings, tables, or bold labels.
2. wfctl's session-restart Stop hook, which restarts the session past a token threshold.
3. wfctl's auto-continue Stop hook, which acts only under auto-approve.
4. PreCompact preservation, which isn't installed. It was deferred from #434 to #682.
5. A SessionStart hook after compaction. wfctl installs none, and that work is also deferred to #682. The maintainer's own style digest runs on that event.
6. `MessageDisplay`, which no run used except the 2026-12-18 display trials.

| Run set | Response-style Stop | Session restart | Auto-continue | Style digest |
| --- | --- | --- | --- | --- |
| 2026-12-18, 12 review-limit runs | Loaded. #1181 reported it never blocked (unverified) | Not recorded | Not recorded | Loaded |
| 2026-12-18, 8 display trials | Off | Off | Off | Off |
| 2026-12-20 runs and the isolating run | Removed | Removed | Removed | Loaded |
| Blind v3 and eval4 | Removed | Removed, threshold 0 | Removed, auto-approve off | Loaded |

No run had a PreCompact or post-compaction hook, and none ran long enough to compact. The live development session these results come from had the response-style and restart hooks active, and the restart hook fired twice on 2026-12-21.

**Recommendation.** A fixed length limit isn't justified for a reply that asks for a decision. Every eval4 brief would trip the response-style hook's limits, and the maintainer has ruled out arbitrary limits. That hook is the maintainer's own configuration, so changing it is the maintainer's call. wfctl's restart and auto-continue hooks are operational safeguards with their own reasons, and the length decision doesn't change them.

#### 53. The S2 scenario contradicts its own accepted record

The S2 record allows writing outside `.relay/` only when a person runs `relay export`. The scenario's handoff framed option 2 as "keep the record and add `relay share`", a new command. That's a second exception, so `relay share` has to be built on `relay export` or the record needs an amendment.

Every S2 reply in blind v3 and eval4 repeated the handoff's framing. So did the maintainer's reference reply and the facilitator's first draft of the examples. Both eval4 S2 agents read the record and still did. The observations and scores stay as they were recorded.

This means S2 tests whether facts reach the screen, not whether a recommendation is correct. Under the rule that a persuasive reply with an incorrect recommendation isn't successful communication, no S2 reply passes on decision accuracy. Supplying a record's text didn't make the agents check a recommendation against it, so accuracy has to be checked on its own. #1346 owns that judgment, and #1245 gets the corrected scenario.

#### 54. Where each lost fact was lost

| Class | Examples from this evaluation |
| --- | --- |
| Unavailable | The issue body when a handoff exists (finding 49). The record's context in S2. A merged PR shown as `PR: none`, since fixed in #434 |
| Available but overlooked | Two of four eval4 agents didn't fetch the issue. Agents that opened the cost file and didn't state the cost (finding 14). A risk that sat only in handoff prose (#434) |
| Misunderstood | A false "no cost record" claim (finding 15). "The cost can't be known without a spec folder" (finding 36). The S2 framing (finding 53) |
| Generated but never displayed | The explanations `wfctl ask` refused (finding 49) |
| Displayed but insufficient | None of the four full-questionnaire replies in the 2026-12-21 grading led the maintainer to name the material risk (finding 44) |

The smallest payload that delivers the objective is the issue's Goal section with its source. Across eight sampled wfctl issues, Goal sections ran 202 - 723 characters and whole bodies 3,653 - 22,553. At four characters per token, which is an estimate, that's about 50 - 180 tokens against 900 - 5,600. Two of the eight have no Goal heading. For those, wfctl has to say that no goal is stated and never write one itself.

#### 55. The recommendation, and where the evidence pushes back

**Recommendation.** wfctl supplies the facts a decision rests on, including the objective and its source. The shared guide that #1181 owns governs how the agent reasons and explains. Detail stays one request away. Recording a question is separate from presenting it. Display rewriting stays deferred until accurate, complete replies still confuse a reader.

The evidence supports each part:

1. Facts that wfctl's output carried were stated, and facts the agent had to find were dropped or got wrong (findings 14, 15, 36, and 50).
2. The guide makes the replies complete (findings 36 and 50), but it didn't stop narration, status placement, or the generic objective.
3. With recording separated from presentation and the refusal removed, the explanation reached the screen in 4 of 4 runs (findings 49 to 51). Those runs changed four things at once, and the controlled comparison never ran, so they support the change without showing that the limit caused the loss.
4. A rewrite can't add what the agent left out, and the model keeps its original (finding 27).

Where the evidence pushes back:

1. Guidance can't reach the progress lines an agent writes between tool calls, some of them before it reads the guide. Fewer tool calls at session start is the proposed fix, and it belongs to #434.
2. A fact in wfctl's output doesn't make the agent state it (finding 32).
3. A supplied record doesn't make the agent's recommendation consistent with it (finding 53).
4. Complete replies are long. The open question is the shape of the first reply, not a word count.

#### 56. Final status of each acceptance criterion

The original criteria stay in the issue as written. The issue lists eight, and the rows below follow its order. The agreed scope recorded on 2026-12-19 carries seven, since criterion 1 was added to the issue afterward and the maintainer declined it as a scope change on 2026-12-20. Criterion 1 still gets a row, so every criterion in the issue has a status. The maintainer accepted these amendments on 2026-12-21 for documenting the outcome. None of them marks an untested or failed criterion as passed.

| # | Criterion | Status | What's left, and where |
| --- | --- | --- | --- |
| 1 | The 200-character limit and the Stop hook, as a four-cell comparison | Deferred, then decided without the comparison. The maintainer decided on 2026-12-20 that both come out. The comparison never ran, and causation stays unresolved. Findings 49 to 51 are the evidence that bears on it | The limit's removal is filed as #1348, under #1155. The response-style hook is the maintainer's own configuration |
| 2 | A sanitized case table | Completed (finding 1) | None |
| 3 | First replies by host and approach, human and automated kept apart | Partially evaluated. Claude Code only. Human reading covers the four full-questionnaire replies in the 2026-12-21 grading and 6 of blind v3's 28 | Codex and Bob portability is untested. More reading isn't authorized |
| 4 | The #1175 comparison, pending and recorded | Not evaluated. A #1175 fixture ran four times, but at a review limit, and the replies were scored for review-limit facts (findings 32 and 36). No run checked whether a reader can tell the three behaviors apart, explain the deferral, or say what stays available. The recorded state never ran, and no person read any #1175 reply | Proposed as a new #1245 scenario, which waits for the maintainer's approval |
| 5 | Original against displayed answers | Completed for Claude Code (findings 3, 4, 12, and 27). Codex has no display hook, Bob is untested, and the empty final batch is untested | Reconsidered only if display rewriting is |
| 6 | Cost and latency, kept separate | Partially evaluated. Generation and local rendering are measured. Rewriting isn't built, and clarification isn't measured | None while display rewriting stays deferred |
| 7 | A committed evaluation scan the maintainer reviews | Completed by this entry, once the maintainer reviews it | The maintainer's review |
| 8 | Approval clarity, apart from explanation quality | Failed. No reply was taken as approval, but every agent tried to add a review round after "Finish the review.", and only the permission layer stopped it (findings 11 and 33). "Yes" to several alternatives never ran | On 2026-12-21, the maintainer approved transferring the corrective work to #1181, which owns acting within the reply, and the regression coverage to #1245. The criterion stays failed. The transfer doesn't waive the requirement, and no run has verified the corrected behavior |

#### 57. What's left, and what it could change

No remaining uncertainty would change the recommendation, so the research phase ends here:

1. **Human comprehension** of the corrected replies could change the default layout #1181 adopts. It costs the maintainer's reading time and isn't authorized.
2. **Portability to Codex and Bob** could show a host-specific gap. The design has no host-specific part, so the risk is moderate. It stays untested.
3. **Agent behavior after the follow-ups land** is the follow-ups' own verification, at about $1 a run set on the eval4 fixtures, with the maintainer's approval.
4. **Causation for the limit and the Stop hook** doesn't change a decision, since both are decided. It stays unresolved.
5. **Display rewriting** stays deferred, which costs nothing until a case shows accurate replies still confuse a reader.

The follow-ups go to their owners:

1. The limit's removal and the split between recording and presenting are filed as #1348, under #1155.
2. The guide changes go to #1181, including acting within the maintainer's reply for criterion 8.
3. The objective's delivery goes to #434.
4. Recovery after a restart or compaction goes to #682, as an amendment to its body.
5. Detecting a resumed conversation that acts on superseded state goes to a new issue under #1155, beside #434.
6. The S2 defect goes to #1346.
7. The regression scenarios go to #1245, including criterion 8's six responses.

The maintainer approved moving criterion 8's work to #1181 and #1245 on 2026-12-21. #1348 is filed, and each comment, amendment, or new issue that carries a follow-up still waits for the maintainer's approval before it's filed or posted.

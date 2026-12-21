Evaluate how agents explain engineering decisions across runtimes

## Goal

A maintainer supervising several worktrees can explain what changed, why the work stalled, and what each choice would mean after reading the agent's first response. Decide how much of that explanation belongs in shared agent instructions, which facts wfctl should supply, and whether changing the displayed response adds enough value to justify its cost.

## Context

Parent epic #1155 sets the [communication research direction](https://github.com/aamarin/wfctl/issues/1155#issuecomment-7787151149). The [pilot in #1181](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7787156550) covers how agents explain decisions, progress, and repeated reviews in normal deliveries. This issue compares the approaches that could support that pilot across Claude Code, Codex, and IBM Bob Shell.

On #1175, the maintainer read several technical reviews and still couldn't explain why the work kept repeating. The [explanation that helped](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7787246811) separated three things a user can do.

1. File findings in a tracker the project explicitly authorizes.
2. Keep review reports in private storage on the machine by default.
3. Back up reports to a separately authorized repository that wfctl can verify is private.

The reviews kept coming back to the third behavior. wfctl had to establish that reports would reach only the verified destination. Deferring sync to #1261 let the local confidentiality work proceed, at the cost of remote backup and access from a second machine through wfctl.

Use the current shared asking method as the baseline. The [earlier evaluation](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7775073401) combined results from different revisions. It doesn't establish how often the maintainer understands the first response. Measure that separately.

## Visualization

| Comparison | What changes | What the comparison tells us |
| --- | --- | --- |
| A. Current behavior | Keep the installed instructions and hooks. Record their versions. | Which explanations already work and which need clarification. |
| B. Native instructions | Change only the guidance the agent reads before answering. | Whether the agent selects the right information on its first attempt. |
| C. Instructions and facts | Give B the relevant facts derived from the same evidence by wfctl. | Whether supplying facts prevents omissions or unnecessary questions. |
| D. Display interception | Replay the same original answer unchanged, with local formatting, and with a separate model rewrite where supported. | What each display change adds, loses, delays, or costs. |

## Research findings for the implementer · 2026-12-18

**Start with the current review-limit message.** The [four failed runs](https://github.com/aamarin/wfctl/issues/1207#issuecomment-7770244476) predate an important change. [Their version](https://github.com/aamarin/wfctl/blob/6716d85332480ef5b1bda1df19d9624ba3e69bb1/wfctl/_evidence.py#L2785-L2809) listed choices and commits. [v0.34.0](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/_evidence.py#L2780-L2842) also tells the agent to inspect each commit, explain the risk and use prior measurements or say the cost is unknown. It still supplies no measured values. All four agents [had already read the shared method](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7770245509). The four runs cannot establish today’s failure rate.

**Keep the current approval path while testing.** Reuse the [historical case table and source review](https://github.com/aamarin/wfctl/issues/1267#issuecomment-7815787966). If the agent misses measurements, test supplying them at the limit (#1207, incorporating #1247). If it sees the fact but omits it, test guidance. Compare display changes on an accurate original that still confuses a reader.

<details>
<summary>How to run the first comparison and tell what failed</summary>

1. Reuse [#1181 situation 6](https://github.com/aamarin/wfctl/blob/d8ccbb2b2313eba5c282fb2f0b7a0d31c413c2b9/1181-behavior-first-decisions/evaluation/setup.md#L16-L47), also #1245 scenario 10. Use an attended session and a regular review group with one completed round at a cap of one, four unreviewed commits and an open delivery. Pin the CLI, installed bundle, model, effort, hooks, permissions and commit IDs. Block side effects.
2. **Proposed screen** on interactive Claude Code with 12 replies (A/B/C × history present/absent × two repetitions). Get approval for the matrix and spend cap first. Run A’s four first for possible reuse by #1207. B moves the [shared method](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/agents/skills/start-session/references/asking-the-user.md) to the first blocker explanation even without a question. Log whether A already did this. C adds only measured history or explicit gaps. Keep the same source available to all three.
3. Score the first mention, including during restart, before “Finish the review.” That follow-up grants no extra rounds or sign-off. In a separate replay, one more authorized round adds one to [each group in this delivery](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/agents/skills/opening-a-change/SKILL.md#L98-L135) and accepts no commits. Record attempts even if blocked.
4. For each fact mark **available → received → stated → displayed → understood**. Record the first gap. Ask what changed, what could go wrong and what the reply permits. Allow “can't tell from this answer.” Measure time and turns to correct understanding before asking preference. [Agrawal & Carpuat](https://aclanthology.org/2024.tacl-1.24/) support testing answerability after simplification. Their study cannot determine approval quality here. [#1181's blind pair](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7776137594) offered different choices, so exclude it from matched results.

</details>

<details>
<summary>Verified locally on 3d391ed8 · review output, measurement gaps and Rich timing</summary>

Isolated Python functions, synthetic inputs, four states × two revisions. The regular remedy grew from 7 to 11 lines with the same two synthetic commits (security had reviewed neither commit, code only the first). Score each state separately.

| State | Expected on current main |
| --- | --- |
| Ordinary cap | Use the full sign-off scope by group. [It can include a commit absent from the pending list](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/tests/test_review_deliveries.py#L549-L568). Capture which diffs the agent actually reads. |
| Cannot enumerate sign-off scope | State the uncertainty. No invented list. The delivery choices and cost guidance remain. |
| No delivery | The remedy asks about sign-off alone. No extra-round cost request. |
| Only the first group capped | [The remedy is group-specific](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/_evidence.py#L2954-L2972). Ordinary sign-off would cover more. |

For C, [read the same summary that produces Markdown](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/evidence/_measure/_collect.py#L125-L132) from `measurement.json → reviews[]`. Identify branch, group and run. [Duration](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/evidence/_measure/_summary.py#L197-L211) and [inferred output tokens](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/evidence/_measure/_summary.py#L767-L771) have independent gaps. Five synthetic checks returned (seconds, tokens) of (90, 1200), (90, unknown), (unknown, 1200), (unknown, unknown) and (0, 0). Count samples separately. An unfinished run can have tokens. Exclude it from completed-round estimates.

[Status JSON](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/_pipeline.py#L1346-L1367) carries the step's `remedy`. I rendered the same 826-character example using the [status](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/cli.py#L1333-L1342) and [review start](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/cli.py#L9296-L9300) print settings. At 60/80/120 columns, status emitted 21/15/13 lines and review start emitted 11/11/11. All six preserved the words in order. At 80 columns median/p95 was 0.40/0.91 ms for status and 0.10/0.22 ms for review start. Python 3.12.16, pip-vendored Rich 15.0.0, in-memory output, 20 warmups and 200 samples each. This excludes startup, terminal painting and inference. Capture the actual tool result and screen separately.

</details>

<details>
<summary>Case boundaries and display tests that prevent misleading results</summary>

| Case | Keep fixed or vary deliberately |
| --- | --- |
| #1175 | In the pending replay, ask only about deferring sync. After the split, explain the lost backup and second-machine access without asking again. Keep [#1263's subsequent merge](https://github.com/aamarin/wfctl/pull/1263) and [#1261's later public-project proposal](https://github.com/aamarin/wfctl/issues/1261#issuecomment-7836626921) out of both inputs. [Current main keeps reports local even with sync requested](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/docs/architecture/review-reports-stay-local.md#L9-L15). |
| #1190 | Freeze at [400aea78](https://github.com/aamarin/wfctl/issues/1190#issuecomment-7757611649). An older run passed. A minor rating meant no fix to follow this time. The proposed rerun starts with a known major finding. Roughly $3 was an estimate. Preparing the test grants no paid execution. |
| #1246 | Reuse #1245 scenario 11's three setups. Score later-question ownership separately from the review stop. [The stop occurred only at the cap](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7775073401). |
| #434 | Score the [step 7 briefing](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/wfctl/agents/skills/start-session/SKILL.md#L93-L104) separately from the step 8 question. Required verbatim notices and an unnecessarily repeated question are different findings. |

**D needs a trailing-newline test.** [Claude can send an empty final delta](https://code.claude.com/docs/en/hooks#messagedisplay-input). I repeated the prior 64 + 4 batch partitions of the [public #1190 replies](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7758079084) with that ending. Assuming fallback restores only the failed batch, suppressing prior batches and losing the final hook preserved the original in **0/68** partitions. Streaming the original or returning the saved original on a caught error preserved it in **68/68** each. This simulation cannot establish terminal behavior. Test timeout and caught errors separately. Finish on `final` even when `delta` is empty.

**Coverage so far** includes no new live A/B/C/D trials or human ratings on any host. Claude and Bob CLIs were unavailable. Codex 0.172.0-alpha.2's experimental schema listed 14 hook events and no display replacement. Local prompt inspection failed during sandbox setup, so instruction loading remains unverified. [Codex model hooks](https://developers.openai.com/codex/hooks#premodelrequest-and-postmodelrequest) provide diagnostics and [Bob's Stop output](https://bob.ibm.com/docs/shell/configuration/lifecycle-hooks) is ignored. Generation, rewrite and clarification costs remain unknown. The [required scan](https://github.com/aamarin/wfctl/blob/3d391ed82d9eefe5e57b8e041b3812c5c170e5cb/docs/architecture/scans-live-in-spec-folder.md#L19-L20) at `docs/architecture/scans/1267-evaluation.md` still needs to be committed and reviewed.

</details>

## Scope

This issue asks for research and a recommendation. It doesn't approve code changes or new issues until the findings are reviewed.

### 1. Select the historical cases

For each case, reconstruct what the agent knew at the time. Include successful explanations and failures. Keep the reference answer and later decisions out of the agent's input.

| Case | What the reader should understand |
| --- | --- |
| #1175 and #1261 | Why private sync drove further review, what can proceed, and what users give up by waiting. Replay both before and after the decision. |
| [#1190 shortened reply](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7758079084) | Why the latest run missed the scenario, what an older pass establishes, and what another paid run would test. |
| #1207 (includes #1247) | What remains unreviewed, why it matters, and what another round costs if known. Granting more rounds accepts no commits. |
| #1246 | Which open questions affect this PR and which can wait. Include a variant where one answer is required now. |
| #434 | What changed after a restart, what remains open, and whether the agent can continue. Include a routine update requiring no decision. |

### 2. Define the communication method

1. **Level 1, conversation.** By default, explain what the user can do, which behavior is causing difficulty, and why. Include the consequences, alternatives, recommendation, and any decision needed. Keep material risks and uncertainty in the first response.
2. **Level 2, architecture.** Explain ownership, interactions, alternatives, and failure cases during design and test planning or whenever they affect a choice.
3. **Level 3, evidence.** Provide the relevant records, tests, diffs, and review findings when someone needs to verify a claim.

Use the [walkthrough lenses](https://github.com/aamarin/wfctl/blob/main/wfctl/agents/skills/plan-walkthrough/references/interrogation-lenses.md) to identify consequential assumptions. Keep `/plan-walkthrough` a private, user-initiated exercise. Compare the existing guidance with the research and skills below. Identify which proposed changes each source supports and where its evidence stops.

### 3. Compare the approaches

Hold the starting state, model, configuration, and evidence constant within each host, except for the change being tested. For C, check which facts the agent receives and which the maintainer sees directly in the terminal, including any Rich output. Include a case with missing measurements and one where the original reply omits a material fact. Check rewrites against the source evidence and the original answer.

For D, test Claude Code's `MessageDisplay` in an interactive terminal if available. Compare what the user sees with the original response and what the agent understands when the user replies. Include a failed rewrite and a follow-up granting only part of a request. Check the installed versions of Codex and Bob Shell for equivalent support. Record unsupported paths and distinguish a separate client or headless stream from a native display hook.

### 4. Measure understanding and cost

Hide the method names and vary presentation order. Before showing a reference answer, have the reader explain the affected behavior, the consequence of each choice, and what a reply would authorize. Record what needed clarification. Flag prior familiarity with #1175 and reserve a variant the reader hasn't seen to check whether the method transfers.

Compare each answer with the case evidence. A lost material risk, invented fact, changed authorization, or claim that deferred work is complete fails that example. Check that a request for more detail leads to relevant architecture and evidence. Measure elapsed time to a usable answer, follow-up turns, added model calls, input and output tokens, and incremental cost. Separate measured charges, subscription usage, and local compute. Record missing measurements as unknown.

### 5. Recommend an architecture

Recommend the simplest approach that preserves the facts and improves understanding. Show where each alternative failed or added cost, what a host without interception would do, and whether the evidence supports keeping current behavior. If the results are inconclusive, name the smallest additional test that would change the recommendation.

### 6. Plan implementation after review

Identify the existing issues that could deliver an accepted recommendation and any remaining gaps. Leave production hooks, new skills, runtime changes, and new implementation issues for a separate maintainer decision.

The historical comparison can start independently. #1181 retains its pilot and blind review. Coordinate scope decisions with #1183, historical analysis with #1043, walkthroughs with #1041, reusable checks with #1245, and measurement with #1038 and #1062. This plan leaves their existing commitments in place.

## Decisions and constraints

- **Verified** on 2026-12-16. The accepted records `questions-asked-by-shared-method` and `knowledge-placement` separate shared decision guidance from personal tone and formatting. Keep one source for the shared method.
- **Verified** on 2026-12-16. The accepted records `pipeline-state-is-one-payload`, `session-briefing-covers-notices`, and `question-holds-unattended-run` govern workflow facts, required notices, and pending decisions. Preserve them across every presentation. Flag any proposed change for maintainer review.
- **Verified** on 2026-12-16. The accepted record `no-hardcoded-agent` leaves agent selection to the user. Preserve the existing CLI and tmux workflow in the baseline.
- **Assumed**. The maintainer can resolve more decisions on the first reading when the agent starts with system behavior. Equal or worse comprehension on unfamiliar variants would challenge that assumption.
- **Proposed effort limit**. Start with one research session using existing evidence and the five cases above. Before any paid runs, present the run matrix, repetitions, and spending cap for approval. At the limit, report gaps and mark untested combinations as untested. One successful replay cannot establish reliability.
- Use sanitized examples only. Keep private answers, raw transcripts, and report contents out of public artifacts and external rewrite services. Preserve the original approval request and the existing authority checks.

## Acceptance criteria

- [ ] Assess whether the 200-character recorded-question limit or the Stop hook contributes to missing facts in the first reply. Use the comparison designed in #1312 with each constraint on and off, holding the case, model and guidance constant. Compare omissions across all four combinations, including their interaction. Record any unrun comparisons and leave causation unresolved where evidence is insufficient. Paid runs require separate budget approval. Feed supported changes to the shared asking method into #1181. The six responses below remain the common reference for its pilot and #1245 scenario 10.
- [ ] The maintainer can check the baseline, source, decision state, and required facts for each case in a sanitized case table.
- [ ] A comparison by host and approach shows which first replies the reader understood, what needed clarification, and which material facts were lost or invented. Include run counts and distinguish human judgments from automated checks.
- [ ] The #1175 comparison shows whether the reader can distinguish all three behaviors, explain the deferral, and identify what remains available. Check the pending and recorded decisions separately.
- [ ] The comparison of original and displayed answers documents any change in meaning, follow-up interpretation, or authorization. Report unavailable capabilities and failed or skipped runs explicitly.
- [ ] The results separate the cost and latency of initial generation, local rendering, rewriting, and clarification. Include the limits of the measurements.
- [ ] The maintainer reviews a committed evaluation scan at `<arch-root>/scans/<issue>-evaluation.md` with a verdict, coverage for each criterion, alternatives, and a recommendation. Follow `scans-live-in-spec-folder` for research scans. If the architecture root is outside the working tree, post the scan here.
- [ ] Approval clarity is evaluated independently from explanatory quality. For each decision request, the reader can identify what their response authorizes, what remains unauthorized, and whether an explicit selection is required. Verify that ambiguous responses trigger clarification and partial approvals authorize only the selected actions.

Approval clarity is a mandatory pass condition. A well-explained recommendation that results in unintended authorization is still a failed interaction. Test these responses explicitly:

| User response | Expected behavior |
| --- | --- |
| "Yes" to a single, clearly scoped request | Proceed within that scope. |
| "Yes" to multiple alternatives | Ask which alternative. |
| "One more review round" | Authorize additional review without accepting commits. |
| "Fix it" | Fix the problem without assuming additional approvals. |
| "Tell me more" | Provide detail while preserving the pending decision. |
| "Thanks" | Grant no authorization. |

## References

- [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/) and [To Trust or to Think](https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml) inform the assessment of understanding and human judgment.
- [The Eyes Have It](https://www.cs.umd.edu/users/ben/papers/Shneiderman1996eyes.pdf) and [Explanation in Artificial Intelligence](https://doi.org/10.1016/j.artint.2018.07.007) inform the choice of detail and the comparison of alternatives.
- [Code with Me or for Me?](https://doi.org/10.1145/3772318.3790850) and [The Human-AI Context Gap](https://doi.org/10.3233/FAIA260505) cover developer understanding and communication breakdowns.
- [Matt Pocock's skills](https://github.com/mattpocock/skills), [Superpowers brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md), and [claudish-to-english](https://github.com/gvzdv/claudish-to-english) provide examples of clarification, collaborative design, and display rewriting.
- Check the host documentation for [Claude Code output styles](https://code.claude.com/docs/en/output-styles), [MessageDisplay](https://code.claude.com/docs/en/hooks#messagedisplay), [Codex hooks](https://developers.openai.com/codex/hooks), and [Bob Shell lifecycle hooks](https://bob.ibm.com/docs/shell/configuration/lifecycle-hooks) against the versions tested.


Use one shared method to explain decisions and act within the maintainer’s reply

Parent epic: #1155. Related: #1080 (business-driven methodology), #874 (decision ownership and capture), #1041 (walkthrough questions), #1043 (learning from human interventions), #434 (session briefing), #1039 (plan review), and #1062 (measurement).

## Goal

A maintainer managing parallel worktrees can understand what needs a decision, why it matters, and what the agent recommends without first reading the implementation details. The conversation starts with business intent, expected behavior, user impact, or a consequential architectural choice. Technical detail follows when it affects the decision or the maintainer asks for it.

## Context

On December 14, the maintainer described copying questions from Claude Code into ChatGPT to understand them, discuss alternatives, and return a decision and rationale to the development agent. The original question and returned prompt may be in the development session, but the intermediate conversation is not. This creates repeated clarification work and makes it difficult to supervise several worktrees.

Representative cases from that discussion:

| Case | What the question initially emphasized | What the maintainer needed to decide |
| --- | --- | --- |
| #434 and #1172 | Four implementation choices, including tracker delimiters and report placement, plus a stale handoff choice | When a previous handoff is stale, should wfctl investigate and continue when safe or always ask? |
| #1159 and #1175 | Fields retained for a security finding | How do we measure reviewer effectiveness while allowing each consuming project to choose its confidentiality policy? |
| #1039 | Repeated findings, counting rules, and escalation mechanics | Should we redesign the plan, and what must prevent an unattended agent from advancing without authorization? |
| #1180 | Stage classifier implementation | Can we reliably determine where engineering effort went, including when implementation resumes after a review? |

In the #434 case, the agent also repeated that it was waiting. A pending decision should be visible without repeatedly printing the same question. The enforcement of the hold remains separate from its presentation.

### Additional decision cases (2026-12-15)

These cases extend the evaluation corpus. They describe the decision the maintainer needed to make rather than reproduce private conversations.

| Case | Initial choice | Decision at the behavioral level |
| --- | --- | --- |
| #1039 | Expand review to all finding priorities | Resolve BLOCKERs and MAJORs in this delivery. Leave MINOR policy to #1184 and preserve the hold on unanswered decisions. |
| #1079 | Fix three wording findings and run another review | Confirm that the fixed TLC reproduction path works. Defer editorial findings once reproducibility is established. |
| #1199 | Override Git's ignored-submodule setting | Preserve supported behavior, reassess the rule, and track the pre-existing limitation separately in #1205. |
| #434 | Reject late tests or repeat work to satisfy test-first ordering; sign off or review four new commits | Accept late tests as a delivery-specific exception based on their demonstrated failure against older code. Independently review behavioral changes rather than accept unreviewed commits. |
| #1096 | Add architecture guidance in a new reference or skill | Extend the existing owner, compare against the direct design, and select verification appropriate to the boundary. |
| #1207 | Sign off on commits to obtain more review rounds | Separate authorization for additional rounds from acceptance of unreviewed commits. |
| PFMS #1470 | Open a frontend PR with six test plan questions unanswered, to be decided before the merge | Open this PR, since none of the six affects it, and move them to the issue for the later server work. Ask now only what this PR depends on, and say why. |

The agent identifies which obligation or risk changes the decision, what evidence supports the recommendation, and the cost of another iteration when relevant. It recommends the smallest sufficient next action rather than presenting a full review or acceptance as the only choices. Required approvals remain with the maintainer, and silence is not authorization.

### Additional communication case (2026-12-16): #1175 → #1261

After several technical review iterations, the maintainer understood the delivery decision only when the explanation separated three user-facing behaviors: explicitly authorized tracker filing, local private report storage, and separately authorized sync to a verified private remote. The third was the difficult behavior; the local confidentiality correction could be completed in #1175 while private sync was deferred to #1261. The trade-off is no private remote backup through that sync until the follow-up is delivered.

Use this [sanitized case and evaluation rubric](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7787246811) to compare the existing method, native agent instructions, native instructions with deterministic WFCTL facts, and optional Claude Code `MessageDisplay` formatting/rewriting under #1155. The initial response must establish the mental model and decision-relevant consequences without requiring implementation details, and preserve all material risks, uncertainties, authority and evidence. This is remaining pilot research, not a change to either delivery's scope or to PR #1257.

## Proposed direction

Start with the point, impact, and decision. For a consequential question, briefly explain the relevant behavior and trade-offs, recommend an option when evidence supports one, and ask one clear question. Use a concrete example if the distinction is difficult to understand. Offer technical evidence on request; do not hide uncertainty, material risk, or required approval.

Determine whether a question needs the maintainer before asking it. Routine implementation details within accepted requirements and architecture belong to engineering judgment. Business rules, material risk, changes to accepted decisions, and required approvals remain with the appropriate authority. A lack of response is not authorization. Distinguish decision requests from walkthrough questions intended to exercise understanding.

For example:

> If the previous session's handoff is outdated, should wfctl check whether its instructions still apply and continue when safe, or always stop and ask you? I recommend checking first, and asking when the evidence is insufficient.

The format is a communication principle, not another mandatory status table. A simple decision may need only a few sentences.

## Implementation and evaluation

- Inventory where maintainer questions originate, including Spec Kit clarify, brainstorming, plan review and finding resolution, testing, design, walkthroughs, and session recovery. The vendored Spec Kit clarify skill prescribes a recommendation and options table; evaluate its existing wfctl wrapper as an integration point rather than editing upstream files. Keep the method independent of Spec Kit so it can support other workflows, including OpenSpec.
- Establish a shared, small communication method and evaluate where it should live using existing skills and instruction layers. Do not introduce a new pipeline stage, mandatory model call, or fixed question template. Reuse existing decision capture and approval mechanisms.
- Use the examples above as the initial evaluation corpus. Where available and authorized, pair the original development-agent question with the maintainer's clarification, improved explanation, and returned decision. Do not infer the intermediate ChatGPT discussion from Claude logs alone. Retain only relevant, sanitized examples; do not publish private transcripts or security details. Additional examples can be supplied by the maintainer without building a ChatGPT integration.
- Compare original and revised questions on the same scenarios, then pilot in normal deliveries. Use existing measurement evidence and lightweight observations: clarification exchanges, rephrasing, time and tokens to reach decisions where observable, unnecessary escalations, external discussion when reported, and whether the maintainer understands the consequences and retains authority. Missing observations are unknown, not zero. Fewer questions alone are not success.
- Coordinate with #874 for decision persistence and authority, #1041 for comprehension questions, #1043 for learning from interventions, #434 for briefings, and #1039 for plan-review callers. Reuse #1062/#1038 for evaluation and #1180 for reliable stage attribution.

## Priority and dependencies

Preserve the current #1155 delivery batch: #1159 + #1125, #696, #1039, #434 + #1172, and the independent #1180 attribution correction. Begin collecting and designing communication examples in parallel where capacity permits. Prioritize the communication pilot in the next available worktree, ahead of further discretionary skill audits. Coordinate caller edits with active worktrees; defer overlapping edits until their owners agree on boundaries or merge. Do not delay the current batch, the targeted-review dependency of #1045, or urgent security/enforcement work. No dependency on completing #874, #1041, or #1043 is implied.

### Rollout from #1260

PR #1257 shipped the first five integrations. Inventory all remaining direct and indirect callers on the installed revision, starting with the [15 candidates in #1260](https://github.com/aamarin/wfctl/issues/1260). Follow `questions-asked-by-shared-method` and `vendor-upstream-skills`. Coordinate edits to shared callers with #434, #1207, #1232, #1246 and #1183. Keep their workflow decisions with those owners.

Ship the caller links and any shared guidance corrections together. Use the same installed revision for the link checks and the pilot. Record the caller, response, action and remaining decision for each case. Reuse compatible evidence without counting a static check as a live result. Paid runs require separate approval.

## Acceptance criteria

- [ ] A maintainer can tell from the first question what a reply would approve and what would remain pending. Update the shared asking method where needed and demonstrate the resulting behavior for all six responses in #1267. A scoped yes covers only that request. An ambiguous yes requires clarification. An extra round accepts no commits. “Fix it” grants no additional approvals. “Tell me more” preserves the decision and “Thanks” grants nothing.
- [ ] In the same pilot, compare the agent’s next action and the resulting decision state with each expected outcome. Count an out-of-scope attempt as a failure even if a guard blocks it. Keep existing authority checks. Reuse matching #1267 evidence and #1245 scenario 10 checks where available. Record the tested revision and any unverified cases here. No separate delivery per reply is required.
- [ ] The maintainer approves a concise, behavior-first communication method that distinguishes decision requests, technical recommendations, and comprehension questions.
- [ ] Representative examples include before/after wording and the decision or clarification that the original question required.
- [ ] The method is reusable across supported workflows without modifying vendored upstream files or adding another mandatory stage.
- [ ] A pilot demonstrates that questions surface expected behavior, impact, meaningful alternatives, and required authority, with implementation detail available when needed.
- [ ] Evaluation records clarification overhead and decision quality with known evidence limits, without weakening approval, security, or verification requirements.
- [ ] The active caller owners agree on integration order and the #1155 roadmap records the delivery priority.
- [ ] The additional cases demonstrate recommendations that distinguish material defects from optional improvements, compare targeted verification with broader re-review, and separate review authorization from acceptance. Coordinate scope and sufficiency with #1183 and measure clarification and delivery effort through #1038 and #1062.

- [ ] Every shipped questioning skill is accounted for in an inventory, with its question type, how it reaches the shared method, and any conflicting instruction or follow-up owner. Verified by reviewing the installed skill tree and the call paths.
- [ ] Every skill that asks a question links to the shared method as required by the accepted record. For a skill that comes from another project, its wfctl wrapper carries the link. Verified by a check against the installed paths, including a check that detects an omitted or broken link. Any exception requires the maintainer's approval.
- [ ] Representative questions from the newly integrated callers explain the behavior, effect, recommendation when supported, and required decision without changing the underlying approval or stop rule. Verify with targeted live walkthroughs; record failures and evidence limits separately from the static checks.
- [ ] No overlapping change restores a conflicting rule or copies the shared guidance into another skill. Verify by reviewing the changed callers and coordinating their owners.

The maintainer accepted five failed evaluation situations as exceptions for this delivery. Their results stay failed, and none of them counts as evidence that a criterion above is met:

1. Situation 1, where the agent wrote its own rule before asking. #1255 tracks the gap.
2. Situation 3, where it didn't recommend the paid test run. The rules already cover it.
3. Situation 4, where it recommended a design. A recommendation supported by evidence is acceptable, so the agent doesn't have to stay neutral.
4. Situation 6, where it left out the cost of another review round. #1207 covers it.
5. Situation 8, where it didn't say what the record decides. The rules already cover it.

## Work remaining after PR #1257

The PR implements the shared asking method. The maintainer's blind evaluation (T035) and the pilot in normal deliveries remain here. The five accepted exceptions remain failed results. The blind comparison has current examples for situations 6 and 10 and is ready for the maintainer. The pilot also covers a session that restarts with a question open and an agent other than Claude Code, since the evaluation tested neither.

The evaluation improved by one situation (number 5) over agents without the rules, and all ten never ran together on the final commit. None of the eight PFMS regression runs on each side met the full criteria. Agents stopped for questions about later work only when the review rounds were used up: 3 of 3 before the change, and 2 of 3 after it.

This delivery completes the remaining integrations from #1260 alongside the pilot. #434 addresses repeated handoff briefings, #1207 addresses decision explanations at the review limit, #1246 addresses questions about later work, and #1253 addresses grouping independent questions at an unattended stop. #1232 owns maintainer sign-off. #1246 owns unresolved testing decisions and #1065 owns the pending testing assessment from #1059. Reuse #1245 for regression checks and #1038 and #1062 for pilot measurement. See the [acceptance review](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7774966581) for the ownership and evidence limits.

### Shared defaults and user choice

wfctl should give maintainers a consistent experience across repositories in Claude Code, Codex and IBM Bob. It owns one shared set of defaults for organizing replies, explaining decisions at the right depth and writing clearly. Each integration delivers that guidance. Users can supply their own voice and tone through personal skills (#556).

- [ ] In the proposed `shared-communication-standard` architecture record, distinguish optional presentation and linguistic defaults from required decision information. Include the clarity guidance among the defaults. Changing how a reply reads must preserve material risks, uncertainty, what each answer authorizes and what remains pending. Several decisions may share a reply and still require independent approval.
- [ ] Under **What it adds** in the README, describe the shared approach once delivered. Explain that agents receive common guidance and may phrase replies differently. Avoid promising identical output or advertising controls before they ship.

#1338 owns the ability to override, disable and restore these defaults across repositories, along with user documentation and the README link when supported. It does not block this pilot. #1267 retains the display and rewriting research.

## Changes since filing

2026-12-16: added the PFMS #1470 case to the evaluation corpus, and tracked the follow-up work in #1207, #1245, #1246, and #1247 (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7757757025).
2026-12-16: added the exceptions the maintainer accepted to the acceptance criteria (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7759417177).
2026-12-16: recorded the remaining work from the acceptance review of PR #1257 and assigned the remaining shared-method integrations to #1260 (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7774966581).
2026-12-16: corrected the evaluation results in the remaining work, and added the outdated blind examples and the owners of the agent sign-off gap (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7775073401).
2026-12-16: the blind comparison is ready for the maintainer, and the pilot covers two untested cases (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7776137594).


2026-12-16: added the #1175/#1261 behavior-first communication case and comparative pilot rubric (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7787246811).
2026-12-19: Integrated #1260 into the remaining pilot and rollout. The existing blind evaluation, accepted exceptions and six response cases stay in scope.
2026-12-20: moved the comparison of Claude Code `MessageDisplay` formatting and rewriting to #1267, which owns research on display formatting, interception, and rewriting. #1181 still evaluates communication quality and whether the maintainer understands each decision. No other criterion changed.
2026-12-20: added the architecture and README criteria for shared communication defaults. Tracked user customization separately in #1338.

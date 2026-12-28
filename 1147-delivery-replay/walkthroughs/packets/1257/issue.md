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

## Acceptance criteria

- [ ] The maintainer approves a concise, behavior-first communication method that distinguishes decision requests, technical recommendations, and comprehension questions.
- [ ] Representative examples include before/after wording and the decision or clarification that the original question required.
- [ ] The method is reusable across supported workflows without modifying vendored upstream files or adding another mandatory stage.
- [ ] A pilot demonstrates that questions surface expected behavior, impact, meaningful alternatives, and required authority, with implementation detail available when needed.
- [ ] Evaluation records clarification overhead and decision quality with known evidence limits, without weakening approval, security, or verification requirements.
- [ ] The active caller owners agree on integration order and the #1155 roadmap records the delivery priority.
- [ ] The additional cases demonstrate recommendations that distinguish material defects from optional improvements, compare targeted verification with broader re-review, and separate review authorization from acceptance. Coordinate scope and sufficiency with #1183 and measure clarification and delivery effort through #1038 and #1062.

The maintainer accepted five failed evaluation situations as exceptions for this delivery. Their results stay failed, and none of them counts as evidence that a criterion above is met:

1. Situation 1, where the agent wrote its own rule before asking. #1255 tracks the gap.
2. Situation 3, where it didn't recommend the paid test run. The rules already cover it.
3. Situation 4, where it recommended a design. A recommendation supported by evidence is acceptable, so the agent doesn't have to stay neutral.
4. Situation 6, where it left out the cost of another review round. #1207 covers it.
5. Situation 8, where it didn't say what the record decides. The rules already cover it.

## Changes since filing

2026-12-16: added the PFMS #1470 case to the evaluation corpus, and tracked the follow-up work in #1207, #1245, #1246, and #1247 (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7757757025).
2026-12-16: added the exceptions the maintainer accepted to the acceptance criteria (https://github.com/aamarin/wfctl/issues/1181#issuecomment-7759417177).
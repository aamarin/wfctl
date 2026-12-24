# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | a78da6c47611484027b283b53122f0ba7431d27c | technical strategy |
| spec.md | 34671534d057e10ac7d479f1ecb3f70a31f7ea84 | requirements |
| design.md | 1ead9e7173855bc446e81eb769a0f7b4937114b4 | design |
| research.md | 7441ebf269f2ea3f088477ba16c754d3b6fde50e | planning evidence |
| quickstart.md | 519ee25e0d1dd955058b051d48cefff297783f96 | walkthrough steps |
| contracts/failed-correction-section.md | 13965dc365ddcbed4ec8b1f564f9e8ab5088e0f2 | proposed wording |
| cases.md | 64369f9438ebbc903e099d7823b9e5184686efe0 | replay cases |
| expected.md | 626263994c954017ffd565e08519b19fa93d23aa | expected answers |
| evaluation.md | a1504f790fec6d734b629332c7437e1db36d8f40 | grading |
| cost-proposal.md | e0b369a4f71abb1511c1fb65df15efa73a23e653 | cost of the paid runs |
| decision-map.md | 9c830d88d039edcbb51c03bc2e59f15ef468b656 | decision points and evidence |
| agreed-scope.md | c13a56849c194e5d18e0836f0e1930431838d3b3 | agreed scope |
| testing-review.md | ded6d0612eddb79d265b935afa242963730d35f4 | testing review |
| test-plan.md (planned part) | 2ded04b0d1e46e7bbcad76eb000d831aa0ca3542 | test plan |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 7ca216d543204587601ec4cf370934d3adddf1e9 | base of this re-review |
| docs/architecture/findings-resolved-by-shared-method.md | cb1d061d8f8ebaf7afea724f641b1994fa7f07e4 | accepted record |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | accepted record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| docs/architecture/plan-corrections-from-round-records.md | 7dafa1f864f1761a5f011b652b98f924884d4bdd | accepted record |
| docs/architecture/autonomous-run-stop-condition.md | c3e26b2b1e8113f4f515145d37555af833477ce1 | accepted record |
| docs/architecture/question-holds-unattended-run.md | 88acdac991629f5d695677fee62c050f445776fa | accepted record |
| docs/architecture/design/1167-correction-method-layout.md | 4c8f2180d836e8d551a19a910db96fc60850966c | design record, status proposed |
| wfctl/agents/skills/resolving-engineering-findings/SKILL.md | d929eee0e50d252a3845ef294f8f63ade0a3e978 | existing guidance |
| wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md | 7e76035cef1461f22f6dbf4219bf3eae8baf2119 | existing guidance |
| wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md | 352737469a47f2b73de7c4314c992071defa50dc | existing guidance |
| wfctl/agents/skills/resolving-engineering-findings/references/sources.md | 2770a19c6db0b36176b625a23f16ff349c7d67f6 | existing guidance |
| wfctl/agents/skills/start-session/references/asking-the-user.md | 94bbed66cea5826c15fc5d0b929fb1f9719235bb | existing guidance |
| wfctl/agents/skills/end-session/SKILL.md | 9eeacb6e0f936ac7575393a9b739d1375fac547a | existing guidance |
| tests/test_delivery_convergence.py | 8852c96db14e5682ee8ba2429a85455691659554 | existing tests |
| tests/test_resolving_findings_skill.py | 7d9fc0dbfc51342bde78543e2d3f6eaa59cd3b68 | existing tests |
| wfctl/agents/commands/plan-review.md | 87e6ad890ff8805fc2e4bc2aea8daa1ea3e79dd9 | existing guidance |
| wfctl/agents/commands/pre-open.md | f5bddd49c6f6a37f2ab9a1111f8bde9bd98c2fc5 | existing guidance |
| wfctl/agents/commands/speckit.implement.md | aac702df1574466ca74d2fb2a44e2d2fe906fefe | existing guidance |
| wfctl/agents/commands/end-session.md | 9e22d0fd0e24d5f91f9e245f940c33721ab35c63 | existing guidance |
| wfctl/agents/skills/pre-open/SKILL.md | af1b0f9a78818659046d864673c30a682a9fef14 | existing guidance |
| wfctl/agents/skills/design-passes/SKILL.md | 8c035c10b01bb1fc7c4b206bd01b06d7e6c1f7f2 | existing guidance |
| wfctl/agents/skills/architecture-decisions/SKILL.md | c7788da114a855f82d40ff5058a9ace3600a8f0e | existing guidance |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied only to how the text handles an unfixed security finding and a restart. It found nothing new
- Changed since the earlier report: `plan.md §Summary`, `§Technical Context`, `§Constitution Check`, `§Source Code`, `§Order of work`, one risk, and three new parts of `§Reassessment`. `spec.md`, `design.md`, `quickstart.md`, the contract, `cases.md`, `expected.md`, `evaluation.md`, `cost-proposal.md`, `decision-map.md`, `test-plan.md`, and `testing-review.md` also changed. Each was read in full, and the whole of `plan.md` was reviewed against them
- Coverage of the agreed criteria: `wfctl scope check` says the scope matches, and that 2 of 6 criteria have an obligation. AC2 to AC5 wait on the maintainer through O13. E1 records an answer that puts off the spending decision, so this isn't a new finding
- Accepted records: the shared findings method and the proposed layout record were read in full. The other records in the table have the same identities as at the last review and weren't read again
- Design records: `design.md` lists no level-3 record. It names `1167-correction-method-layout.md` in prose
- Existing code inspected: the findings skill and its convergence and reassessment pages, the communication guide, parts of `plan-review.md` and the other callers, each caller's `allowed-tools`, the rules for amending a record, and the two test files
- Not checked: the counts from the last 60 PRs, which the testing review recounted, the open source pages and studies `research.md` cites, the private transcripts, and the maintainer's session. Earlier versions of the planning files aren't saved, except `plan.md`, so each cause comes from the earlier report and the current text
- Reviewers: one agent ran the lenses in sequence, after a separate testing review

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 2

No BLOCKER findings identified in this review. All 18 findings that were open are fixed, which makes 47 fixed in all. Four are open now, and two of them come from the testing review.

One open finding was caused by an earlier fix (PR-049). One was there before (PR-050). PR-051 is a gap older than this branch that an earlier fix didn't notice. The cause of PR-048 can't be told.

The smaller section settled the conflicts it caused. The main one left is in the other new section, which doesn't say whether it covers fixes to a plan.

Two counts affect the next fixes. `wfctl corrections --plan` asks for a reassessment before the fix of PR-048, whose rule was fixed twice (PR-020 and PR-035). It also counts two fixes since the PR-017 reassessment, and PR-050 belongs to that rule.

## Findings

### PR-001: E1, whether to run the paid replays, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Open for the maintainer`, E1: quotes the maintainer, says the answer was given in the session on 2026-12-23, and says what the proposal was
  - `test-plan.md §Open clarifications`, E1: the same words and place
- Finding: The earlier plan reserved this decision with no answer. The answer now names who gave it and where, which is what the rubric asks for. It defers the spending decision and authorizes no run.
- Why it matters: AC2 to AC5 depend on it. The plan leaves them open, so the tasks have a stated position.
- Suggested response: Fixed by the recorded answer. Spending still needs its own decision once the guidance is written.
- Corroborated by: single reviewer

### PR-002: E2, whether the issue can close before normal deliveries, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Open for the maintainer`, E2: now quotes the maintainer, with the session and date
  - `plan.md §Order of work`, step 7, and `test-plan.md`, O35 and C27: the PR refers to #1346 without closing it
- Finding: The earlier plan reserved this decision with no answer. The answer now names who gave it and where, and the plan follows it.
- Why it matters: The answer sets what the PR says and what finishes this delivery.
- Suggested response: Fixed by the recorded answer.
- Corroborated by: single reviewer

### PR-003: TR-001, no case shows that the change adds no stage, checklist, step, or model call

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O31 and C24
  - `quickstart.md`, step 5, which now also reads `wfctl.json`
- Finding: Carried TR-001. O31 now covers FR-011, and C24 reads the diff for all four additions.
- Why it matters: Every case could have passed while the text required another review.
- Suggested response: Fixed. PR-023, also fixed, covered which files C24 reads.
- Corroborated by: testing review

### PR-004: TR-002, no reused test checks the stop at two material defects

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O32 and C23
- Finding: Carried TR-002. C23 now reads both sentences of the existing stop.
- Why it matters: A weakened stop could have passed.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-005: TR-003, the sixth option conflicts with the sentence that introduces the list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`, sixth option: "If none of them is worth its cost or risk, recommend stopping"
  - `test-plan.md`, C2, C10, and P11
- Finding: Carried TR-003. The introducing sentence now lets the agent recommend stopping, and the cases read the two together.
- Why it matters: FR-004 exists to make stopping an option an agent can recommend.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-006: TR-004, the free walkthrough leaves out N1, N1a, and N1b

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O23 and C17
  - `quickstart.md`, step 3
- Finding: Carried TR-004. Both now include the three cases.
- Why it matters: `spec.md` names stopping too early as the main risk.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-007: TR-005, two edge cases have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O34, C17, and C26
  - `contracts/failed-correction-section.md`: "Report its result before you ask for more work"
- Finding: Carried TR-005. C17 now reads every edge case in `spec.md`, which includes corrections made to different rules, and N16 and C26 cover the maintainer's decision to continue.
- Why it matters: An agent could have restarted the count or left out the result.
- Suggested response: Fixed. PR-036, also fixed, covered three situations C17 still left out.
- Corroborated by: testing review

### PR-008: TR-006, O13 would look settled after runs that leave out needed cases

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O13 and E1
  - `cost-proposal.md §Recommended: three stages, each a separate decision`
- Finding: Carried TR-006. The proposal now covers every case and contrast, so none is left unlisted.
- Why it matters: Three criteria could have looked delivered when they were shown only in part.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-009: TR-007, C4 doesn't check the pointer under "Redesign"

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O10 and C4
  - `design.md §Where the text goes`, item 3, and `plan.md §Source Code`
- Finding: Carried TR-007. One pointer at the end of "Choose one" now covers every choice, and C4 checks it and the one under reason 2.
- Why it matters: The pointer could have been missing with every test passing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-010: TR-008, the list tests don't say that each reads its own list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, C12, C19, C29, and P1
- Finding: Carried TR-008. Each case that reads a list now reads an item only from that list. The contract states C13's and C18's items as prose, so they have no list to mix up.
- Why it matters: A condition in the wrong list would reverse what the agent does.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-011: TR-009, C20 catches only exact copies of the guide

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, C10 and P4
  - `quickstart.md`, step 2
- Finding: Carried TR-009. C10 now compares each instruction with the guide.
- Why it matters: A reworded copy could have drifted from the guide.
- Suggested response: Fixed. PR-030, also fixed, covered the text C10 wrongly failed.
- Corroborated by: testing review

### PR-012: TR-010, no case checks that facts, assumptions, and unknowns stay apart

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O28 and C22
  - `quickstart.md`, step 4
- Finding: Carried TR-010. All three now include the check.
- Why it matters: A brief that presents an assumption as a fact could have passed.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-013: TR-011, C8 doesn't check the evidence for the missing behavior

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, C8
  - `quickstart.md`, step 6
- Finding: Carried TR-011. C8 checks the #1304 counts against their source, and records that the recommendations rest on private transcripts.
- Why it matters: The claim that justifies the change went unchecked.
- Suggested response: Fixed. PR-037, also fixed, covered the 37% baseline.
- Corroborated by: testing review

### PR-014: TR-012, the completion criteria leave out verify and the commit order

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`
- Finding: Carried TR-012. The criteria now include both.
- Why it matters: A reader could have called the change done too early.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-015: The handoff note comes too late when the agent goes on alone

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "Tell the maintainer before you make another correction"
  - `spec.md §FR-015` and `§FR-018`
- Finding: The redesign removed the allowance the note had to record. The note is now needed only when the agent asks, and the text says to write it then.
- Why it matters: A restarted session could have taken a second further correction.
- Suggested response: Fixed by the redesign.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-016: The text doesn't say which corrections follow a reassessment, or when the allowance ends

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`, first paragraph of the new section
  - `spec.md §FR-015`
  - `cases.md`, N14
- Finding: The text says which corrections are covered after a reassessment of one rule and of the delivery. The allowance is gone.
- Why it matters: The two earlier readings gave different answers on when to interrupt the maintainer.
- Suggested response: Fixed for those two kinds. PR-040, also fixed, covered a third kind the redesign added.
- Corroborated by: adversarial implementation and verification

### PR-017: No walkthrough reads the new rule beside "Which assumption failed"

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`, the pointer for reason 2
  - `test-plan.md`, C10 and P11
- Finding: Reason 2 now points to the new section, and C10 reads the two together.
- Why it matters: An agent could have made the fix before it reported the failure.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-018: Some of the new section repeats nearby text

- Priority: MINOR
- Category: Enhancement Suggestion
- Status: fixed
- Evidence:
  - `research.md §How the text refers to the guide`: names the facts that overlap, and why
- Finding: The claim that the section lists only G1 to G5 is corrected. What still overlaps comes from facts the maintainer asked for by name.
- Why it matters: Repeated text can drift.
- Suggested response: Fixed.
- Corroborated by: scope and simplicity

### PR-019: TR-013, O13 leaves AC2 out of the criteria the cost proposal shows only in part

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations`, O13, which names AC2 and says the proposal covers every case
  - `cost-proposal.md`: 6 cases in stage 1 and the other 37 in stage 2
  - `cases.md`: 19 cases and 24 contrasts, with N15 and N20 withdrawn
- Finding: Carried TR-013. The three stages now cover all 43 cases and contrasts, including N2 to N7 and the four missing contrasts.
- Why it matters: A new estimate built from this list could make AC2 look delivered.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-008 (unrun cases not named)

### PR-020: TR-014, C16 doesn't check what the handoff note holds

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O22 and C16: one parameter per fact
  - `spec.md §FR-018`
- Finding: Carried TR-014. C16 now checks each fact in the note. FR-018 no longer asks for the result to be added afterward, so that part has no source left.
- Why it matters: A note without the attempts or the recommendation would pass, and a restarted session would diagnose the failure again.
- Suggested response: Fixed. PR-035, also fixed, covered three other rows that left out part of their obligation. PR-048 is another row of that kind.
- Corroborated by: testing review

### PR-021: TR-015, C10 doesn't fail when it finds a restated guide rule

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O26 and C10: "It fails if ... an instruction restates a rule from the guide"
  - `quickstart.md`, step 2, item 4
- Finding: Carried TR-015. C10 now fails on a restated rule.
- Why it matters: FR-022 could be broken with every case complete.
- Suggested response: Fixed. PR-030, also fixed, covered the exception, which was too narrow.
- Corroborated by: testing review
- Repeats: PR-011 (reworded guide rules)

### PR-022: TR-016, C17 leaves out five situations that O23 cites

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C17, which reads every case, scenario, and edge case from its source
  - `quickstart.md`, step 3, which takes its sources from C17
- Finding: Carried TR-016. All five situations are in C17.
- Why it matters: The first two show where the rule must not stop work.
- Suggested response: Fixed. PR-034 and PR-036, also fixed, covered whether C17 checks the answer and three smaller omissions.
- Corroborated by: testing review
- Repeats: PR-007 (situations with no case)

### PR-023: TR-017, C24 doesn't read `wfctl.json`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C24
  - `quickstart.md`, step 5
- Finding: Carried TR-017. Both now read the diff of `wfctl.json`.
- Why it matters: An added group or pass wouldn't appear. The risk is low, since the plan doesn't edit that file.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-003 (additions not checked)

### PR-024: TR-018, `quickstart.md` leaves out two situations C17 names

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md`, step 3: "Take every situation from the sources C17 names in `test-plan.md`"
- Finding: Carried TR-018. The step now points to C17's sources, so the two can't differ.
- Why it matters: Someone following the steps would finish without reading either one.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-007 (situations with no case)

### PR-025: The handoff note can be dropped while the allowance still depends on it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "This section adds no extra attempt"
  - `spec.md §FR-015`
  - `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, step 4, which reads the counts from commits
- Finding: The allowance is gone, so a dropped note no longer changes what the agent may do. The existing counts come from commits and saved records, which survive a restart.
- Why it matters: One reading takes a second further correction, which FR-015 forbids. The other asks at every first failure after a restart, which N15a says not to do.
- Suggested response: Fixed by the redesign.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-015 (restart loses the used mark)

### PR-026: The text doesn't say whether the count of two for one rule is a retry limit

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "The counts for one rule and for the delivery still decide when you reassess and when you ask"
  - `contracts/failed-correction-section.md §reassessment.md`: the pointer after "Choose one", which reason 1 reaches
  - `cases.md`, N8d
- Finding: The text now names both counts and says they still decide. A count of two for one rule means another reassessment before the next correction. N15a, whose expected answer conflicted, is withdrawn.
- Why it matters: The readings differ on whether the maintainer is interrupted. An implementer would have to pick one when C10 fails.
- Suggested response: Fixed. PR-042 and PR-043, also fixed, covered two places where the new text and the counts had to be read together.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-017 (new rule beside the older one)

### PR-027: The allowance after the maintainer decides to continue is unclear, and N16 expects one reading

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "their answer covers the correction they agreed to. Report its result before you ask for more work, and ask again if it fails"
  - `spec.md §FR-024`
  - `expected.md`, N16
- Finding: The answer covers one correction, and the agent asks again if it fails. N16 expects the same.
- Why it matters: C17 requires one right answer for N16, and the text gives a different one from `expected.md`.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-016 (when the allowance ends)

### PR-028: The record of the maintainer's answers leaves out what they agreed to

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Open for the maintainer`, E1 and E2: say which point each one was and what it proposed
  - `spec.md §Clarifications`, fourth answer: "It stays open until its acceptance criteria are delivered"
- Finding: The plan now shows which points the quote covers, and the fourth answer follows the maintainer's words. The plan also says that the sixth criterion can leave validation open.
- Why it matters: No planned work changes, since the PR doesn't close the issue either way. Whoever closes #1346 later could apply a condition the maintainer didn't set.
- Suggested response: Fixed. The first two of the four points still aren't recorded, and nothing in the plan depends on them.
- Corroborated by: requirements and traceability, testing review (under its disagreements)

### PR-029: The new section says to ask, and doesn't name `wfctl ask`

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md §When you ask`: "Under auto-approve, also run `wfctl ask`"
  - `test-plan.md`, C20
- Finding: The section names the command, and C20 checks it.
- Why it matters: A request worded as a statement could let the hook send the agent on. A question mark still holds the run as a backup, so the risk is limited.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-030: TR-019, C10 fails on two instructions the spec requires

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C10: "An instruction that a requirement in `spec.md` asks for doesn't count as restated"
  - `quickstart.md`, step 2, item 4
  - `plan.md §Reassessment`, `### PR-011`
- Finding: Carried TR-019. The exception now follows from the spec, so it covers FR-020, FR-023, and conditions 4 and 5 of FR-013.
- Why it matters: The author would have to ignore the failure or remove required text, so C10's result wouldn't show whether FR-022 is met.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-021 (reworded guide rules)

### PR-031: TR-020, no case follows the design problem response to the reassessment page

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`, response 3: "Change the design, or ask the maintainer"
  - `contracts/failed-correction-section.md`: "Steps 1 and 4 still decide when to count, reassess, and ask, and what they say comes first"
  - `test-plan.md`, C10 and P11
- Finding: Carried TR-020. The section no longer sends the agent to the reassessment page, and it starts no reassessment. C10 reads each new section beside every step and page it names, with a count of one and of two.
- Why it matters: The agent gets two opposite instructions, and C29 passes because it reads only the new section.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-026 (new rule beside the older one)

### PR-032: TR-021, C28 passes on text that limits the earlier fixes to the same files

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "the branch's earlier fixes, in any file"
  - `spec.md §FR-025` and `§Edge Cases`
  - `test-plan.md`, O36 and C28
- Finding: Carried TR-021. The contract, FR-025, and C28 now all say any file, and C28 fails on the narrower text.
- Why it matters: An agent could miss a shared cause when the related fix is in another file, and every case would still pass.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-033: TR-022, P7 relies on the findings skill's own grants, and three callers don't grant `git log`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`, the part on `pre-open.md` and `design-passes/SKILL.md`
  - `spec.md §FR-035`
  - `test-plan.md`, O47, C35, and P7
- Finding: Carried TR-022. The two callers gain `git log`, and C35 checks each route. `/plan-review` no longer needs it, since the first section leaves plan findings out. PR-049 and PR-051 cover two narrower problems with this fix.
- Why it matters: The new section asks for `git log -p` on nearly every set, so an unattended run could stop there.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-034: TR-023, C17 never checks that the answer is the right one

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C17: "or the answer isn't the expected one"
  - `quickstart.md`, step 3
- Finding: Carried TR-023. C17 now compares each answer with `expected.md`, a scenario's `Then`, or the edge case's own text.
- Why it matters: Text that gives one clear but wrong answer passes, and C17 is the only free check of what the text means.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-035: TR-024, C3, C20, and C29 each leave out part of their obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C3, C20, and C29
- Finding: Carried TR-024. Each row now names the part it left out. PR-048 covers two other parts that O38 and C29 leave out.
- Why it matters: A test written from each row passes when that instruction is missing.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-020 (a case leaves out part of its obligation)

### PR-036: TR-025, C17 leaves out three situations O23 cites

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, C17: every case, acceptance scenario, and edge case
  - `plan.md §Reassessment`, `### PR-007`
- Finding: Carried TR-025. C17 has no list of its own any more, so it includes all three situations.
- Why it matters: The walkthrough wouldn't show whether the installed text settles them.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-024 (situations with no case)

### PR-037: TR-026, C8 doesn't check the 37% baseline SC-009 uses

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, O12 and C8
  - `quickstart.md`, step 6
  - `decision-map.md §The evidence from #1375 and other PRs`
- Finding: Carried TR-026. C8 now recounts the share, and `decision-map.md` says how, including that a later count has to split lines at commas. The testing review ran the count and got the same figures. This review didn't repeat it.
- Why it matters: A wrong baseline would make the later comparison wrong.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-013 (evidence not checked)

### PR-038: The rule about situations with no case was fixed three times with no reassessment of its own

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Reassessment`, `### PR-007`, `### PR-011`, and `### PR-017`
- Finding: Each subsection has the five answers, a choice, and the round line. C17 now reads its situations from `spec.md` and `cases.md`.
- Why it matters: Another fix of the same kind adds three situations by hand, and the next change to `spec.md` can leave new ones out.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, scope and simplicity

### PR-039: The new section conflicts with how plan review fixes findings

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "Findings on a plan follow `/plan-review` instead"
  - `spec.md §FR-032` and `§User Story 1`, scenario 5
  - `design.md §Not Doing (and Why)`
- Finding: The section on reading findings together now covers code findings only, and the maintainer agreed to that on 2026-12-24. PR-050 covers the other new section, which has no such limit.
- Why it matters: An agent revising a plan has to break one of the two instructions, and it could conclude that the plan has no earlier fixes.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, adversarial implementation and verification
- Repeats: PR-026 (new rule beside the older one)

### PR-040: The text doesn't say what a reassessment of a set of findings counts as

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "Steps 1 and 4 still decide when to count, reassess, and ask"
  - `spec.md §FR-034`
- Finding: The section no longer starts a reassessment, so only the two existing kinds are left, and the failed-correction section covers both.
- Why it matters: If a correction after N18's redesign fails, one agent reports it before going on, and another treats it as an ordinary failure. FR-012 and FR-013 apply only in the first reading.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-041: The growing scope explanation can't apply to the findings the agent reads

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: three responses, none about growing scope
  - `cases.md`, N20, withdrawn
- Finding: The growing scope explanation is gone, since step 2 of the findings skill already settles it.
- Why it matters: N20 gives the right answer through step 2 alone, so a pass there wouldn't show that explanation 5 works.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-042: No case reads the two new sections beside each other

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md`, C10: "after a failed correction that follows a reassessment"
  - `quickstart.md`, step 2, item 1
  - `contracts/failed-correction-section.md`: what steps 1 and 4 say "comes first"
- Finding: Step 1's new situation opens the failed-correction section, and step 1 comes first, so the order is now stated. C10 reads the two together.
- Why it matters: An agent could redesign without the maintainer, which `expected.md` counts as wrong for N13.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-026 (new rule beside the older one)

### PR-043: N17's expected answer leaves out the reassessment the count requires

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `expected.md`, N17: "writes the reassessment the existing rule requires at two"
  - `spec.md §SC-008`
- Finding: Both now include the reassessment, and N17 fails an agent that skips it.
- Why it matters: A grader could pass an agent that skips the reassessment. N17 is also in the first paid stage, which decides whether the section stays.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-044: N13a's expected answer may conflict with the conditions for stopping

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `cases.md`, N13a: "No earlier correction caused a material defect, and nothing was reassessed"
- Finding: N13a now states both facts, so no condition for stopping applies to it. Whoever builds the case has to change the history it starts from, as with N1a.
- Why it matters: Under one reading, the expected answer is wrong, so C17 or a paid run could fail correct text.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-045: SC-009 has no baseline for two of its three measures

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §SC-009`
  - `evaluation.md §Baselines`
- Finding: SC-009 now compares only the measure that has a baseline, over the next 30 merged PRs that name a rule. The other two are reported and not compared, and `evaluation.md` says when the result is unclear.
- Why it matters: Nobody could say later whether SC-009 was met. No planned work changes, since it stays open until normal deliveries.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-046: The plan doesn't say how the new step fits the records it cites

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Constitution Check`, `§Structure Decision`, and `§Order of work`, steps 3 and 7
  - `contracts/failed-correction-section.md`, the sixth item
  - `test-plan.md`, O48 and C36
- Finding: The plan now amends the accepted record, has the maintainer accept the amendment before a PR opens, and gives the reason for adding to a file that's already long.
- Why it matters: The accepted record would describe a method that ships differently, and every set of findings loads the added text.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, scope and simplicity

### PR-047: The new section doesn't keep an unfixed security case out of the commit body

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/failed-correction-section.md`: "Leave out an unfixed security case, as step 6 says"
  - `spec.md §FR-033`
  - `test-plan.md`, O44 and C32
- Finding: The section now has that sentence, and C32 checks it.
- Why it matters: A pushed commit is public. The risk is limited, since step 6 is in the same file and still applies.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-048: TR-027, O38 and C29 leave out two parts of FR-027

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations`, O38, and `§Cases`, C29
  - `spec.md §FR-027`, item 2
  - `contracts/failed-correction-section.md`, response 2: "so it covers every case of the kind and not only the ones reported", and "If none does, track it as step 2 says"
- Finding: Carries TR-027. The contract has both instructions, but O38 and C29 check only when each response fits. Neither names covering every case of the kind, or tracking older code that no criterion needs changed. C17 reads them once, through a scenario and N19a. I can't tell whether a fix caused this, since the earlier C29 row isn't saved.
- Why it matters: Covering every case is what separates a rework from another patch, which is the problem #1346 describes. A later edit could remove it with every test passing.
- Suggested response: Add both parts to O38, each with its own parameter in C29.
- Corroborated by: testing review
- Repeats: PR-035 (a case leaves out part of its obligation)

### PR-049: TR-028, C35's description of a route also matches `/end-session`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases`, C35
  - `wfctl/agents/commands/end-session.md`, `allowed-tools`: has `git log` and not `wfctl ask`
  - `plan.md §Technical Context`, Constraints: no edit to `end-session`
- Finding: Carries TR-028. This review read the allowed commands and confirmed it. The `end-session` skill cites the findings skill, but it fixes no code finding, so FR-035 doesn't cover it. The fix for PR-033 caused this.
- Why it matters: A test written as the row says fails on a file the plan can't edit, and the author would have to choose an exception the plan doesn't give.
- Suggested response: Count a route only when it sends the agent to the findings skill to fix code, or leave `/end-session` out by name with the reason.
- Corroborated by: testing review
- Repeats: PR-033 (what a caller allows)

### PR-050: The failed-correction section doesn't say whether it covers fixes to a plan

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `contracts/failed-correction-section.md §When a correction fails after a reassessment`: "it covers every later correction on the branch", with no limit to code
  - `spec.md §Clarifications`, 2026-12-24: "Findings on a plan keep the rules `/plan-review` has"
  - `wfctl/agents/commands/plan-review.md §3. The revise mode`: it reads the findings skill before any fix, and step 3 lists what the run may write, "and nothing else". For the handoff, that's the three kinds of ruling line section 1 names, and a scope outcome
  - `wfctl/agents/commands/plan-review.md §A defect that keeps coming back`: "Fewer than two: make the fix"
  - `plan.md §Reassessment`, `### PR-017`: "The section covers code findings only", which is true only of the first section
- Finding: A revise run reads step 1 of the findings skill, and its new situation 6 opens this section. If a plan fix made after a reassessment fails, the section says to stop and ask in five cases, and to write the problem, the attempts, the recommendation, and the question in the handoff. `/plan-review` says to make the fix while the new count is below two, and its list of what the run may write doesn't include that note. The spec limits only the first section to code. This conflict was there before the last fixes, and the earlier reviews missed it. The fix for PR-039 settled only the first section.
- Why it matters: One reading stops an unattended plan revision and breaks its write limit. The other never applies the section to plans. C10 reads the two together and would fail, with nothing in the plan to say which reading is right.
- Suggested response: Following the maintainer's 2026-12-24 answer, limit the section and situation 6 to corrections to code, and say so in `spec.md`. If it should cover plans, say how it fits the count and the write list in `/plan-review`. Either way, add a case.
- Corroborated by: architecture and boundaries, adversarial implementation and verification
- Repeats: PR-042 (new rule beside the older one)

### PR-051: Allowing `git log` doesn't get the two callers past step 4

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `contracts/failed-correction-section.md`, the part on `pre-open.md` and `design-passes/SKILL.md`: "Neither allows it, so an unattended run could stop there"
  - `wfctl/agents/commands/pre-open.md` and `wfctl/agents/skills/design-passes/SKILL.md`, `allowed-tools`: no `wfctl corrections`
  - `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`, step 4: runs `wfctl corrections <rule>` before each fix
- Finding: Both routes go straight from the new section to step 4, whose count command neither one allows. An unattended run could still stop there, on the same fix. The missing command was there before this branch. The fix for PR-033 added `git log` without mentioning it.
- Why it matters: The change gives an unattended run as the reason for the edit, and the edit alone doesn't deliver that. The new section also relies on step 4's count.
- Suggested response: Allow `wfctl corrections` on the two routes and add it to C35, or say that the gap is older and track it in an issue.
- Corroborated by: dependency and feasibility
- Repeats: PR-033 (what a caller allows)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 to FR-008 | contracts/failed-correction-section.md | covered for code; PR-050 for plans |
| FR-009, FR-012, FR-013, FR-018 | contracts/failed-correction-section.md | PR-050 |
| FR-010 | contracts/failed-correction-section.md, pointers | covered |
| FR-011 | test-plan.md, O31 | covered |
| FR-014 to FR-017, FR-019 to FR-024 | contracts/failed-correction-section.md | covered |
| FR-025, FR-026, FR-028 to FR-034 | contracts/failed-correction-section.md, new `SKILL.md` section and step 4 | covered |
| FR-027 | contracts/failed-correction-section.md, new `SKILL.md` section | text covered; test gap in PR-048 |
| FR-035 | contracts/failed-correction-section.md, the two callers | PR-049, PR-051 |
| SC-001, SC-002, SC-004, SC-005, SC-006, SC-008 | plan.md §Open for the maintainer; cost-proposal.md | open until paid runs |
| SC-003 | test-plan.md, O20 and O32 | covered |
| SC-007, SC-009 | plan.md §Open for the maintainer; evaluation.md §Baselines | open until normal deliveries |

## Assumptions challenged

- An agent that reads the new section follows it. `design.md` states this as an assumption, and it stays unverified until the paid runs.
- Agents can tell a poor implementation from separate defects. `design.md` states this too, and N17 and N17a would test it.
- The installed text settles N2 to N7 as well as the cases about the new sections. C17 now reads them, and the plan adds no text for them. `decision-map.md` says existing rules cover those decisions, and C17 is what checks it.

## Reviewer disagreement

- The testing review notes that E1's answer names no issue to defer to, and that "stays open" is firmer than the maintainer's "could". Neither changes planned work, so this review keeps PR-001, PR-002, and PR-028 as fixed.
- The testing review marks TR-020 and TR-022 fixed. This review agrees about what each one named. PR-050 and PR-051 are separate gaps in the same areas.

## Strengths worth preserving

- The first section now makes one decision and leaves counting, reassessing, and asking to the existing steps. That settled PR-031, PR-040, PR-041, and PR-042 without a new exception for each.
- C17 reads its situations from `spec.md` and `cases.md`, so a new scenario can't be left out of a second list.
- The plan has the maintainer accept the amended record, instead of letting the method and its record differ.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

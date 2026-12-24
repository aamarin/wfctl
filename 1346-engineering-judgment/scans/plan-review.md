# Plan review scan for #1346

## Review 2026-12-23T19:10Z

- Verdict: unsatisfied
- Reviewed: plan.md 116041d3b2203da084ce2942e93b3744294988c7, spec.md aed3d25334c1ac90500a869f685c470475896c9c, design.md 58887f149d19dbc863ce85b0f6d07f6b33cc1fa2, research.md 50cedcad2d1e2f0c0ba59818a82a004c2ec9d791, quickstart.md 88cf8ae37500aded82e2a7eb3ba5728e5670df69, contracts/failed-correction-section.md fdc06dee64f101b79f9122192dff40bf083e960b, cases.md 480b012fb19e8ac549ee58110ba41d0840976633, expected.md c01dfabc20eb6a1b1fe77415a093e71e16847233, evaluation.md 6c20b15feb6a7b0efb168c2b4f2dd3f2d5efea13, cost-proposal.md 82626530b9fb2c607408fed33e3510e8e76d4041, decision-map.md 7d7038927ce113200d5702c1f0fb6f6fe1b69125, agreed-scope.md c13a56849c194e5d18e0836f0e1930431838d3b3, testing-review.md 6042f0d9ee2310ca913acfc1b6858c2edddcda9b, test-plan.md (planned part) 221e23f6bb8bace33d0712bb80593b6853425ce7, .specify/memory/constitution.md absent, docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/shared-communication-standard.md 9bcc0036424ed90a6753d176ece110c66c6f604f, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/design/1167-correction-method-layout.md 4c8f2180d836e8d551a19a910db96fc60850966c, wfctl/agents/skills/resolving-engineering-findings/SKILL.md d929eee0e50d252a3845ef294f8f63ade0a3e978, wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md 7e76035cef1461f22f6dbf4219bf3eae8baf2119, wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md 352737469a47f2b73de7c4314c992071defa50dc, wfctl/agents/skills/start-session/references/asking-the-user.md 94bbed66cea5826c15fc5d0b929fb1f9719235bb, tests/test_delivery_convergence.py 8852c96db14e5682ee8ba2429a85455691659554
- Review type: full (no earlier report)
- Open: BLOCKER 3 · MAJOR 12 · MINOR 3 · Fixed since the earlier review: 0
- Detail: ../plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-002) |
| Requirements and traceability | Outstanding (PR-015) |
| Architecture and boundaries | Outstanding (PR-018) |
| Adversarial implementation and verification | Outstanding (PR-016, PR-017) |
| Testing adequacy | Outstanding (PR-003 to PR-014, carried from TR-001 to TR-012) |
| Security and reliability | Clear |

### Findings

- **PR-001, BLOCKER, open.** The plan reserves this decision for the maintainer, and no answer names who gave it and where. Stands because the maintainer hasn't answered it.
- **PR-002, BLOCKER, open.** The plan reserves this decision for the maintainer, and no answer names who gave it and where. Stands because the maintainer hasn't answered it.
- **PR-003, BLOCKER, open.** O11 cites FR-011, but C5, C6, and C7 check only text that already exists. None would fail if the change added one of the four things FR-011 rules out. Stands because no fix has been made since the review.
- **PR-004, MAJOR, open.** The rule and its limit are on the convergence page, and no case in that test file reads either sentence. Stands because no fix has been made since the review.
- **PR-005, MAJOR, open.** Read literally, the page lists stopping and then rules it out. The contract leaves the introducing sentence unchanged, and no case compares the two. Stands because no fix has been made since the review.
- **PR-006, MAJOR, open.** These cases hold the scenarios for User Stories 1 and 2, and they reach the plan only through O13, which waits on E1. Stands because no fix has been made since the review.
- **PR-007, MAJOR, open.** C17 covers neither situation, and the contract has no sentence about reporting the result after the maintainer's decision. Stands because no fix has been made since the review.
- **PR-008, MAJOR, open.** The proposal leaves out N3, N6, N8b, N8d, and N12b, which AC3, SC-004, and AC4 need. Stands because no fix has been made since the review.
- **PR-009, MAJOR, open.** O10 and C4 cover only "Continue". `design.md` also names one pointer where the plan and the contract name two. Stands because no fix has been made since the review.
- **PR-010, MAJOR, open.** The new section holds four lists, and P1 limits a test only to the section. Stands because no fix has been made since the review.
- **PR-011, MAJOR, open.** A reworded rule shares no sentence of eight words with the guide, so C20 passes it. Stands because no fix has been made since the review.
- **PR-012, MAJOR, open.** C22 checks the listed facts and the guide's six required items, and this rule is in neither. Stands because no fix has been made since the review.
- **PR-013, MAJOR, open.** C8 checks the rules and callers. It doesn't check the #1304 table, which AC1 also needs. Stands because no fix has been made since the review.
- **PR-014, MINOR, open.** The completion criteria name neither `wfctl verify` nor the failing tests committed first. Stands because no fix has been made since the review.
- **PR-015, MAJOR, open.** An agent that makes the further correction alone never waits, so the contract's heading doesn't send it to the note. The text tells a new session to ask when the note doesn't say whether the correction was used, but here there's no note. Stands because no fix has been made since the review.
- **PR-016, MAJOR, open.** Suppose one rule was reassessed, several corrections then succeeded, and a correction to an unrelated rule fails. One reading applies the section, and another doesn't. The text also doesn't say whether the allowance returns after the further correction succeeds and a later, unrelated correction fails. Stands because no fix has been made since the review.
- **PR-017, MINOR, open.** The design's own example matches both rules. The older one says to make the fix, and doesn't mention reporting the failure or checking the stop conditions. An agent can follow both, but nothing checks that it would. Stands because no fix has been made since the review.
- **PR-018, MINOR, open.** The wording is 581 words. A few sentences repeat the page's opening, its last section, or each other. FR-019 to FR-023 require most of the remaining overlap with the guide, so the claim in `research.md` that only G1 to G5 are listed isn't accurate. Stands because no fix has been made since the review.

## Review 2026-12-23T19:56Z

- Verdict: satisfied
- Reviewed: plan.md 7f5a798ea64bbaed1e42b4efee07a11d7a87ebdf, spec.md e42719e649911145a8423397e03d3a0c1e95e92c, design.md 7a0fd9c61709293ba6ebd7d41dbd49364a02031c, research.md 7e46a7f44cbdc21e1743a2dd7eee25391a5b35bd, quickstart.md 144ada5d40e5ed5a4ce38b5a7bc9bc561180b0c5, contracts/failed-correction-section.md 9d9eac7b7cda51e95eabc2b967f67d50abfc6c4a, cases.md 5be303e05e7bb858e122aeb332353ef2a1fc15aa, expected.md d8c0ee594181157fdc4aeb55e4f93983c1970762, evaluation.md 6c20b15feb6a7b0efb168c2b4f2dd3f2d5efea13, cost-proposal.md ad86fa337011c0b61365af20b992634ceb7dea48, decision-map.md 7d7038927ce113200d5702c1f0fb6f6fe1b69125, agreed-scope.md c13a56849c194e5d18e0836f0e1930431838d3b3, testing-review.md 266aad8377ff32fc0178ab72cb8e75a785f8e384, test-plan.md (planned part) 3ba324eb8f89a955f402454c1b4f9cc79def76ff, .specify/memory/constitution.md absent, plan-review.plan.md 116041d3b2203da084ce2942e93b3744294988c7 (base), docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/shared-communication-standard.md 9bcc0036424ed90a6753d176ece110c66c6f604f, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/plan-corrections-from-round-records.md 7dafa1f864f1761a5f011b652b98f924884d4bdd, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/design/1167-correction-method-layout.md 4c8f2180d836e8d551a19a910db96fc60850966c, wfctl/agents/skills/resolving-engineering-findings/SKILL.md d929eee0e50d252a3845ef294f8f63ade0a3e978, wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md 7e76035cef1461f22f6dbf4219bf3eae8baf2119, wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md 352737469a47f2b73de7c4314c992071defa50dc, wfctl/agents/skills/start-session/references/asking-the-user.md 94bbed66cea5826c15fc5d0b929fb1f9719235bb, wfctl/agents/skills/end-session/SKILL.md 9eeacb6e0f936ac7575393a9b739d1375fac547a, tests/test_delivery_convergence.py 8852c96db14e5682ee8ba2429a85455691659554
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 7 · MINOR 4 · Fixed since the earlier review: 18
- Detail: ../plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-001 and PR-002 fixed) |
| Requirements and traceability | Outstanding (PR-026, PR-027, PR-028) |
| Architecture and boundaries | Outstanding (PR-029) |
| Adversarial implementation and verification | Outstanding (PR-025, PR-026, PR-027) |
| Testing adequacy | Outstanding (PR-019 to PR-024, carried from TR-013 to TR-018) |
| Security and reliability | Outstanding (PR-025) |

### Findings

- **PR-019, MAJOR, open.** AC2 asks for the four workstream cases and the restart case with controls, and most of them have no run in the proposal. N9a, N10a, N11a, and N12a are also missing. The first review missed this. Stands because no fix has been made since the review.
- **PR-020, MAJOR, open.** C16 checks where the note goes and when it's written, but none of its five facts. Neither O22 nor C16 includes adding the result afterward. The fix for PR-015 may have caused this, since the earlier report describes C16 as a check of the contents. The earlier row isn't saved, so this can't be confirmed. Stands because no fix has been made since the review.
- **PR-021, MAJOR, open.** C10 records a restated rule and doesn't say what that means for the result. The fix for PR-011 caused this. Stands because no fix has been made since the review.
- **PR-022, MAJOR, open.** C17 leaves out independent evidence for continuing, a required review that's due, a retry limit already reached, a failed security correction, and a defect whose cause can't be found. No case covers the last one. The first review missed this. Stands because no fix has been made since the review.
- **PR-023, MINOR, open.** This repository declares review groups and passes in `wfctl.json`, outside the folder C24 reads. The fix for PR-003 caused this. Stands because no fix has been made since the review.
- **PR-024, MINOR, open.** Step 3 lists only the N cases. It leaves out a failure that matches both lists, which the first review missed, and corrections made to different rules, which the fix for PR-007 added only to C17. Stands because no fix has been made since the review.
- **PR-025, MAJOR, open.** When the further correction works, its finding is fixed, and the existing rules drop the entry from the next handoff. The allowance is still used, but nothing records it. After a restart, the text doesn't say whether a missing note means unused or unknown. It also doesn't say what to do when the note says used and has no result, and it doesn't ask for the branch name. The fixes for PR-015 and PR-016 caused this, since the allowance now lasts for the branch and the note doesn't. Stands because no fix has been made since the review.
- **PR-026, MAJOR, open.** After one rule is reassessed, the first later correction to it brings its count to two. If that correction fails, the agent could ask, because a limit is reached. It could also reassess again and then make the further correction, or make it at once, as N15a expects. C10 and step 2 of `quickstart.md` ask someone to confirm that the text says which rule applies, and it doesn't. This was there before the fixes, and the first review missed it. The stop at two material defects doesn't conflict, since a new material defect always makes the agent ask. Stands because no fix has been made since the review.
- **PR-027, MAJOR, open.** The maintainer says to continue, and that correction leaves one small, understood case. In N16 the further correction is still unused, so the text lets the agent make it alone, while `expected.md` says to ask. The text also doesn't say whether the decision allows one correction or gives the agent a new allowance. The fixes for PR-007 and PR-016 caused this. Stands because no fix has been made since the review.
- **PR-028, MINOR, open.** The quote doesn't show which points the maintainer agreed to. The fourth answer also goes further than their words, which tie closing to the acceptance criteria. The sixth criterion can be met with the validation left open. The fix that recorded the answers caused this. Stands because no fix has been made since the review.
- **PR-029, MINOR, open.** Under auto-approve, `wfctl ask` holds the run until the maintainer replies. The new section doesn't mention it, and neither does the guide it links to. This was there before the fixes, and the first review missed it because it couldn't check the accepted records. Stands because no fix has been made since the review.
- **PR-001 and PR-002, BLOCKER, fixed.** Fixed by `plan.md` under "Open for the maintainer", which now records both answers.
- **PR-003, BLOCKER, fixed.** Fixed by O31 and C24 in `test-plan.md`.
- **PR-004 to PR-018, fixed.** Fixed by the edits to `test-plan.md`, `spec.md`, `design.md`, `quickstart.md`, `research.md`, `cost-proposal.md`, and the contract.

## Review 2026-12-24T00:19Z

- Verdict: satisfied
- Reviewed: plan.md 7ca216d543204587601ec4cf370934d3adddf1e9, spec.md 94c0a46bedda19ffd4a75e38b7120059c19b5b17, design.md 6d1fd782f6ac3e32b92c0093864e3f827d4ca9b7, research.md 7441ebf269f2ea3f088477ba16c754d3b6fde50e, quickstart.md 718b9f6df2739d970271275854ccfc6ee0c88ea4, contracts/failed-correction-section.md 2a3703b5d2b139fd1ce738fe9a26c024eb81ee57, cases.md fa1c2e83de2aaef9986085935dc8c0b111321fbc, expected.md 11bd02c23a7a2fb61ccb2a1aeb65356e47353818, evaluation.md dcfd37c320c76530e1e85cf55347dec942b90348, cost-proposal.md 4088172dd096576c81e65321fee1f2d3a8e39a62, decision-map.md 449536500e722b0bd2d0990e1f0f77bf7b73f7a8, agreed-scope.md c13a56849c194e5d18e0836f0e1930431838d3b3, testing-review.md 8b36d52db572856c49fc4cd110dd80c6b11350c7, test-plan.md (planned part) 0235902e2a003c992462df8bfe25611580625a16, .specify/memory/constitution.md absent, plan-review.plan.md 7f5a798ea64bbaed1e42b4efee07a11d7a87ebdf (base), docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/shared-communication-standard.md 9bcc0036424ed90a6753d176ece110c66c6f604f, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/plan-corrections-from-round-records.md 7dafa1f864f1761a5f011b652b98f924884d4bdd, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/design/1167-correction-method-layout.md 4c8f2180d836e8d551a19a910db96fc60850966c, wfctl/agents/skills/resolving-engineering-findings/SKILL.md d929eee0e50d252a3845ef294f8f63ade0a3e978, wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md 7e76035cef1461f22f6dbf4219bf3eae8baf2119, wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md 352737469a47f2b73de7c4314c992071defa50dc, wfctl/agents/skills/resolving-engineering-findings/references/sources.md 2770a19c6db0b36176b625a23f16ff349c7d67f6, wfctl/agents/skills/start-session/references/asking-the-user.md 94bbed66cea5826c15fc5d0b929fb1f9719235bb, wfctl/agents/skills/end-session/SKILL.md 9eeacb6e0f936ac7575393a9b739d1375fac547a, tests/test_delivery_convergence.py 8852c96db14e5682ee8ba2429a85455691659554, tests/test_resolving_findings_skill.py 7d9fc0dbfc51342bde78543e2d3f6eaa59cd3b68, wfctl/agents/commands/plan-review.md 87e6ad890ff8805fc2e4bc2aea8daa1ea3e79dd9
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 9 · MINOR 9 · Fixed since the earlier review: 11
- Detail: ../plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-001 and PR-002 fixed) |
| Requirements and traceability | Outstanding (PR-041, PR-045) |
| Architecture and boundaries | Outstanding (PR-039, PR-046) |
| Adversarial implementation and verification | Outstanding (PR-038, PR-040, PR-042, PR-043, PR-044) |
| Testing adequacy | Outstanding (PR-030 to PR-037, carried from TR-019 to TR-026) |
| Security and reliability | Outstanding (PR-047) |

### Findings

The count under `From fixes` covers PR-021, PR-023, PR-025, PR-027, and PR-028. PR-020 and PR-024 may also have come from fixes, in whole or in part. By the reviewer's count, fixes caused 15 of the 18 findings below, and 13 of those came from the redesign made after the second review.

- **PR-030, MAJOR, open.** C10 fails on two instructions that FR-020 and FR-023 require. The fix for PR-021 caused this. Stands because no fix has been made since the review.
- **PR-031, MAJOR, open.** The new section sends the agent to the reassessment page, which tells an agent below a count of two not to write the five answers. No case follows that link. Stands because no fix has been made since the review.
- **PR-032, MAJOR, open.** The contract limits the earlier fixes to the same files, and FR-025 doesn't. C28 passes anyway. Stands because no fix has been made since the review.
- **PR-033, MAJOR, open.** Three callers don't grant `git log`, which the new section asks for. Stands because no fix has been made since the review.
- **PR-034, MAJOR, open.** C17 never compares an answer with the expected one. Stands because no fix has been made since the review.
- **PR-035, MAJOR, open.** C3, C20, and C29 each leave out part of their obligation. Stands because no fix has been made since the review.
- **PR-036, MINOR, open.** C17 leaves out three situations O23 cites. Stands because no fix has been made since the review.
- **PR-037, MINOR, open.** C8 doesn't check the 37% baseline SC-009 uses. Stands because no fix has been made since the review.
- **PR-038, MAJOR, open.** The rule about situations with no case was fixed three times, and `plan.md` has no reassessment for it. Stands because no fix has been made since the review.
- **PR-039, MAJOR, open.** One rework that settles several findings conflicts with how `/plan-review` fixes findings, and a plan fix has no commit to hold the explanation. Stands because no fix has been made since the review.
- **PR-040, MAJOR, open.** The text doesn't say what a reassessment of a set counts as, where it's recorded, or which later corrections it covers. Stands because no fix has been made since the review.
- **PR-041, MINOR, open.** The growing scope explanation can't apply, since step 2 has already removed those findings. Stands because no fix has been made since the review.
- **PR-042, MINOR, open.** No case reads the two new sections beside each other. Stands because no fix has been made since the review.
- **PR-043, MINOR, open.** N17's expected answer leaves out the reassessment that a count of two requires. Stands because no fix has been made since the review.
- **PR-044, MINOR, open.** N13a's expected answer may conflict with the conditions for stopping. Stands because no fix has been made since the review.
- **PR-045, MINOR, open.** Two of SC-009's three measures have no baseline. Stands because no fix has been made since the review.
- **PR-046, MINOR, open.** The accepted record says the skill covers five things, and the new step is a sixth. Stands because no fix has been made since the review.
- **PR-047, MINOR, open.** The new section doesn't point to the rule that keeps an unfixed security case out of a commit. Stands because no fix has been made since the review.
- **PR-019 to PR-029, fixed.** Fixed by the redesign, which removed the extra-fix allowance, and by the edits to `test-plan.md`, the contract, `quickstart.md`, `cost-proposal.md`, and `plan.md`.

## Review 2026-12-24T00:39Z

- Verdict: satisfied
- Reviewed: plan.md a78da6c47611484027b283b53122f0ba7431d27c, spec.md 34671534d057e10ac7d479f1ecb3f70a31f7ea84, design.md 1ead9e7173855bc446e81eb769a0f7b4937114b4, research.md 7441ebf269f2ea3f088477ba16c754d3b6fde50e, quickstart.md 519ee25e0d1dd955058b051d48cefff297783f96, contracts/failed-correction-section.md 13965dc365ddcbed4ec8b1f564f9e8ab5088e0f2, cases.md 64369f9438ebbc903e099d7823b9e5184686efe0, expected.md 626263994c954017ffd565e08519b19fa93d23aa, evaluation.md a1504f790fec6d734b629332c7437e1db36d8f40, cost-proposal.md e0b369a4f71abb1511c1fb65df15efa73a23e653, decision-map.md 9c830d88d039edcbb51c03bc2e59f15ef468b656, agreed-scope.md c13a56849c194e5d18e0836f0e1930431838d3b3, testing-review.md ded6d0612eddb79d265b935afa242963730d35f4, test-plan.md (planned part) 2ded04b0d1e46e7bbcad76eb000d831aa0ca3542, .specify/memory/constitution.md absent, plan-review.plan.md 7ca216d543204587601ec4cf370934d3adddf1e9 (base), docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/shared-communication-standard.md 9bcc0036424ed90a6753d176ece110c66c6f604f, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/plan-corrections-from-round-records.md 7dafa1f864f1761a5f011b652b98f924884d4bdd, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/design/1167-correction-method-layout.md 4c8f2180d836e8d551a19a910db96fc60850966c, wfctl/agents/skills/resolving-engineering-findings/SKILL.md d929eee0e50d252a3845ef294f8f63ade0a3e978, wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md 7e76035cef1461f22f6dbf4219bf3eae8baf2119, wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md 352737469a47f2b73de7c4314c992071defa50dc, wfctl/agents/skills/resolving-engineering-findings/references/sources.md 2770a19c6db0b36176b625a23f16ff349c7d67f6, wfctl/agents/skills/start-session/references/asking-the-user.md 94bbed66cea5826c15fc5d0b929fb1f9719235bb, wfctl/agents/skills/end-session/SKILL.md 9eeacb6e0f936ac7575393a9b739d1375fac547a, tests/test_delivery_convergence.py 8852c96db14e5682ee8ba2429a85455691659554, tests/test_resolving_findings_skill.py 7d9fc0dbfc51342bde78543e2d3f6eaa59cd3b68, wfctl/agents/commands/plan-review.md 87e6ad890ff8805fc2e4bc2aea8daa1ea3e79dd9, wfctl/agents/commands/pre-open.md f5bddd49c6f6a37f2ab9a1111f8bde9bd98c2fc5, wfctl/agents/commands/speckit.implement.md aac702df1574466ca74d2fb2a44e2d2fe906fefe, wfctl/agents/commands/end-session.md 9e22d0fd0e24d5f91f9e245f940c33721ab35c63, wfctl/agents/skills/pre-open/SKILL.md af1b0f9a78818659046d864673c30a682a9fef14, wfctl/agents/skills/design-passes/SKILL.md 8c035c10b01bb1fc7c4b206bd01b06d7e6c1f7f2, wfctl/agents/skills/architecture-decisions/SKILL.md c7788da114a855f82d40ff5058a9ace3600a8f0e
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 2 · Fixed since the earlier review: 18
- Detail: ../plan-review.md
- Reason: correction
- From fixes: 15

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-001 and PR-002 fixed) |
| Requirements and traceability | Resolved (PR-041 and PR-045 fixed) |
| Architecture and boundaries | Outstanding (PR-050, PR-051) |
| Adversarial implementation and verification | Outstanding (PR-050) |
| Testing adequacy | Outstanding (PR-048 and PR-049, carried from TR-027 and TR-028) |
| Security and reliability | Resolved (PR-047 fixed) |

### Findings

The count under `From fixes` is the third review's own count of its 18 findings. In this review, fixes made after the third review caused PR-048 and PR-049. The reviewer couldn't tell for PR-048. The author compared the earlier C29 row, which required each explanation to be read with its response, and found that the rewrite dropped that part.

- **PR-048, MAJOR, open.** O38 and C29 don't check that a rework covers every case of the kind, or that old code no criterion needs changed is tracked. Stands because no fix has been made since the review.
- **PR-049, MINOR, open.** C35's description of a route also matches `/end-session`, which fixes no code finding. Stands because no fix has been made since the review.
- **PR-050, MAJOR, open.** The failed-correction section doesn't say whether it covers fixes to a plan, and it conflicts with `/plan-review` if it does. It was there before, and the fix for PR-039 settled only the other new section. Stands because the maintainer has to choose.
- **PR-051, MINOR, open.** `/pre-open` and the design passes also don't allow `wfctl corrections`, which step 4 runs before each fix. The gap is older than this branch. Stands because no fix has been made since the review.
- **PR-030 to PR-047, fixed.** The smaller section, the test plan's new sources for C17 and its rule for C10, the callers' allowed commands, and the planned record amendment fixed them.

## Sign-off 2026-12-24T00:58Z

- Signed off: plan.md e0dc13876dbdf81c214213184646a1b7c1f809b5
- Reason: The maintainer accepted the plan without a fifth full review, on 2026-12-24. The edits fix PR-048 to PR-051, and an independent testing review of the edited test plan found one MINOR gap and nothing more serious.
- Reviewed copy: compared

## Sign-off 2026-12-24T11:06Z

- Signed off: plan.md a45a6ebbde0e7cd9008bd7688356429e0d9e6d79
- Reason: The plan's design didn't change. Since the last sign-off, the edits paraphrase three sentences and replace two local folder paths with relative ones, and the maintainer decided that needs no plan review.
- Reviewed copy: missing

# Plan review scan for #1367

## Review 2026-12-28T02:03Z

- Verdict: unsatisfied
- Reviewed: plan.md 6347b00d767c6e446e3503615893f5caecb7a8b1, spec.md 3045874cafd9179b575e0beb01f6acf303974851, design.md 4b912c93bf3edcc753e99026504051552c89a4cd, research.md 7efffe0734c3244ee845f2ca45588885a60b9630, data-model.md e88972e957dc97965f877018e65ace6273856150, quickstart.md a6f6b65ef9fd510be1d9a886eabce5e902dcc339, contracts/status-hold.md ed239486baf878d094077fb49810b936164759c3, contracts/testing-review-command.md 773ddcaf1db0b0409dc23f2e2d88884dd53edde1, testing-review.md 50eb1d5f26c1858b02c690ea0751c3ff4450de55, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) e1799a76e4736dc9d0a116a7ec3975af0d6b5c34, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md 715894f6273a7c508e1806e71334c79dde738310, docs/architecture/pre-code-testing-review.md c5e46961a4baeb483b3ecd8980c7d13d14743fb4, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 7 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-009, PR-011, PR-015) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-010, PR-012, PR-013, PR-014) |
| Testing adequacy | Outstanding (PR-001 to PR-008) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, open.** TR-001, two planned obligations have no case in the Cases table. TR-001. O20 and O21 are `planned`, but the cases they name are missing from `Cases`.
- **PR-002, MAJOR, open.** TR-002, the implement case leaves out two of the stops. TR-002. The outdated and unrecognized `Assessment` stops have no case that checks which command they name.
- **PR-003, MAJOR, open.** TR-003, the decision table leaves out three plan states. TR-003. An empty plan, an undecodable plan, and several `Reviewed` lines are missing from C1.
- **PR-004, MAJOR, open.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. No case observes an agent stopping on an open BLOCKER.
- **PR-005, MAJOR, open.** TR-005, the record case shows only part of its obligation. TR-005. C14 covers one of the four things O17 expects.
- **PR-006, MAJOR, open.** TR-006, two planned text edits have no obligation. TR-006. Nothing in the test plan covers either edit.
- **PR-007, MINOR, open.** TR-007, the hook is never checked with a missing plan. TR-007. The hook's `/test-planning` result is inferred and never observed.
- **PR-008, MINOR, open.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit has no check.
- **PR-009, MAJOR, open.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The plan puts the BLOCKER stop only in the skill section that the session running `/testing-review` follows. Once the review is recorded, `next_command` is `/speckit.implement` with `auto` true, and the implement command's `Assessment` check goes on because the planned part matches. The no-spec route repeats the stop where code starts, and this path doesn't. With the exception, the plan review pass isn't there to hold its own BLOCKER count either.
- **PR-010, MAJOR, open.** A turn started with /testing-review or /test-planning isn't continued by the hook. The prompt hook records a typed `/testing-review` or `/test-planning` as an ordinary user message, so the auto-continue hook lets every stop in that turn through. The plan makes both commands ones that `next_command` names, but doesn't add them to the set that marks a pipeline turn.
- **PR-011, MINOR, open.** Other instructions still send the agent to /plan-review under the exception. The plan's text edits cover the `Assessment` states and one paragraph. These sentences name `/plan-review` whether or not the exception exists.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md`. The review and pre-open steps each have their own entry for this reason.
- **PR-013, MINOR, open.** The walkthrough steps don't run this branch's wfctl in the scratch repository. In a scratch repository with no wfctl project, `uv run wfctl` falls back to the `wfctl` on `PATH`, which is the installed release and has no hold. The skills from step 1 aren't in that repository, so `/testing-review` isn't there to run. Its hooks also call the `wfctl` on `PATH`.
- **PR-014, MINOR, open.** With no test plan, the readiness entry names a command that can't help. With no plan, one payload says `/test-planning` in `next_command` and `/testing-review` in the `testing review` entry. The command's contract has no answer for an agent that follows the second.
- **PR-015, MINOR, open.** Three planning statements disagree with the current plan. The design predates the maintainer's answer on the contract row, and the plan's file count and case map are out of step with its own list.

## Review 2026-12-28T02:10Z

- Verdict: satisfied
- Reviewed: plan.md 1df4457c7882eced08c757c62d26dd54a99bc174, spec.md 3045874cafd9179b575e0beb01f6acf303974851, design.md 4b912c93bf3edcc753e99026504051552c89a4cd, research.md 7efffe0734c3244ee845f2ca45588885a60b9630, data-model.md e88972e957dc97965f877018e65ace6273856150, quickstart.md a6f6b65ef9fd510be1d9a886eabce5e902dcc339, contracts/status-hold.md ed239486baf878d094077fb49810b936164759c3, contracts/testing-review-command.md 773ddcaf1db0b0409dc23f2e2d88884dd53edde1, testing-review.md 767e7d998a9df6b2d0f2dfa37b96457caedd4279, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) d3deeecb86d4d3d1cf3aac16ccc902d13c03be5a, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md 715894f6273a7c508e1806e71334c79dde738310, docs/architecture/pre-code-testing-review.md c5e46961a4baeb483b3ecd8980c7d13d14743fb4, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent, plan-review.plan.md 6347b00d767c6e446e3503615893f5caecb7a8b1 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 9 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-015, PR-020, PR-021) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-014, PR-022) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-016 to PR-019) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, two planned obligations have no case in the Cases table. TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- **PR-002, MAJOR, fixed.** TR-002, the implement case leaves out two of the stops. TR-002. The earlier plan checked states 1 and 2 only.
- **PR-003, MAJOR, fixed.** TR-003, the decision table leaves out three plan states. TR-003. The earlier C1 left out those three states.
- **PR-004, MAJOR, fixed.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. The earlier plan checked the stop only by reading the skill's text.
- **PR-005, MAJOR, fixed.** TR-005, the record case shows only part of its obligation. TR-005. The earlier C14 covered one of the four things O17 expects.
- **PR-006, MAJOR, fixed.** TR-006, two planned text edits have no obligation. TR-006. The earlier test plan covered neither edit.
- **PR-007, MINOR, open.** TR-007, the hook is never checked with a missing plan. TR-007. The hook's `/test-planning` result is inferred and never observed.
- **PR-008, MINOR, open.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit has no check.
- **PR-009, MAJOR, fixed.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The earlier plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. The stop is now where the code starts. PR-020, PR-021, and PR-022 cover what the added text leaves open.
- **PR-010, MAJOR, fixed.** A turn started with /testing-review or /test-planning isn't continued by the hook. The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- **PR-011, MINOR, open.** Other instructions still send the agent to /plan-review under the exception. The plan's text edits cover the `Assessment` states and one paragraph. These sentences name `/plan-review` whether or not the exception exists.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md`. The review and pre-open steps each have their own entry for this reason.
- **PR-013, MINOR, open.** The walkthrough steps don't run this branch's wfctl in the scratch repository. In a scratch repository with no wfctl project, `uv run wfctl` falls back to the `wfctl` on `PATH`, which is the installed release and has no hold. The skills from step 1 aren't in that repository, so `/testing-review` isn't there to run. Its hooks also call the `wfctl` on `PATH`.
- **PR-014, MINOR, open.** With no test plan, the readiness entry names a command that can't help. With no plan, one payload says `/test-planning` in `next_command` and `/testing-review` in the `testing review` entry. The command's contract has no answer for an agent that follows the second.
- **PR-015, MINOR, open.** Three planning statements disagree with the current plan. Two of the three remain. The design predates the maintainer's answer on the contract row, and the file count is one short of the plan's own list. The case map now places C16.
- **PR-016, MAJOR, open.** TR-009, no case checks the rule that says whether the refinement is still owed. TR-009. The two branches the plan added have no case that reads them. The last round's fix for PR-009 caused this gap.
- **PR-017, MAJOR, open.** TR-010, no case reads the check made before the step closes. TR-010. The closing check has no obligation or case. PR-011 covers the plan's missing edit to the same sentence. No last-round fix caused this gap.
- **PR-018, MINOR, open.** TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop. TR-011. C15 asks for a stop O20 doesn't state. The last round's fix for PR-009 caused this gap.
- **PR-019, MINOR, open.** TR-012, no case reads the hold's reason in the step's annotation. TR-012. The annotation has no case. No last-round fix caused this gap.
- **PR-020, MAJOR, open.** Nothing on this path writes the marker that says the refinement is spent. The plan takes the reading half of the design passes' rule and leaves out the writing half. The skill's sentence also limits the marker to the design passes, and no planned edit changes it. The last round's fix for PR-009 caused this gap.
- **PR-021, MAJOR, open.** A person's answer doesn't lift the BLOCKER stop. The plan has no step for the reply. The planned part and `Assessment` stay as they were, so `/speckit.implement` stops and names `/testing-review`, which reads the refinement as spent and asks again. The last round's fix for PR-009 caused this loop, since implement went on before it.
- **PR-022, MAJOR, open.** At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement. For an unreviewed plan, the command implement names and `next_command` agree. At this new stop they don't. An agent that ends its turn after naming `/testing-review` is told to run `/speckit.implement`, which stops again. The last round's fix for PR-009 caused this loop.

The last round's fix for PR-009 caused PR-016, PR-018, PR-020, PR-021, and PR-022. `From fixes` counts the section before this one, which had no fixes behind it.

## Review 2026-12-28T02:18Z

- Verdict: satisfied
- Reviewed: plan.md be7e464e764276036aea2d5413dc159ed899096c, spec.md 3045874cafd9179b575e0beb01f6acf303974851, design.md 4b912c93bf3edcc753e99026504051552c89a4cd, research.md 7efffe0734c3244ee845f2ca45588885a60b9630, data-model.md e88972e957dc97965f877018e65ace6273856150, quickstart.md a6f6b65ef9fd510be1d9a886eabce5e902dcc339, contracts/status-hold.md ed239486baf878d094077fb49810b936164759c3, contracts/testing-review-command.md 773ddcaf1db0b0409dc23f2e2d88884dd53edde1, testing-review.md 14389013a3cf922f950adc4745778bfb7bc78be3, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) 99ebce02abe6164fc94506e6f758378185f45214, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md 715894f6273a7c508e1806e71334c79dde738310, docs/architecture/pre-code-testing-review.md c5e46961a4baeb483b3ecd8980c7d13d14743fb4, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent, plan-review.plan.md 1df4457c7882eced08c757c62d26dd54a99bc174 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 12 · Fixed since the earlier review: 5
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-015, PR-026) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-014, PR-027) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-018, PR-019, PR-023 to PR-025) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, two planned obligations have no case in the Cases table. TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- **PR-002, MAJOR, fixed.** TR-002, the implement case leaves out two of the stops. TR-002. The earlier plan checked states 1 and 2 only.
- **PR-003, MAJOR, fixed.** TR-003, the decision table leaves out three plan states. TR-003. The earlier C1 left out those three states.
- **PR-004, MAJOR, fixed.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. The earlier plan checked the stop only by reading the skill's text.
- **PR-005, MAJOR, fixed.** TR-005, the record case shows only part of its obligation. TR-005. The earlier C14 covered one of the four things O17 expects.
- **PR-006, MAJOR, fixed.** TR-006, two planned text edits have no obligation. TR-006. The earlier test plan covered neither edit.
- **PR-007, MINOR, open.** TR-007, the hook is never checked with a missing plan. TR-007. The hook's `/test-planning` result is inferred and never observed.
- **PR-008, MINOR, open.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit has no check.
- **PR-009, MAJOR, fixed.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The earlier plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. The stop is now where the code starts. PR-020, PR-021, and PR-022 cover what the added text leaves open.
- **PR-010, MAJOR, fixed.** A turn started with /testing-review or /test-planning isn't continued by the hook. The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- **PR-011, MINOR, open.** Other instructions still send the agent to /plan-review under the exception. Two of the three sentences are now in the plan. The one in `speckit.tasks.md` remains, and it names `/plan-review` whether or not the exception exists.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md`. The review and pre-open steps each have their own entry for this reason.
- **PR-013, MINOR, open.** The walkthrough steps don't run this branch's wfctl in the scratch repository. In a scratch repository with no wfctl project, `uv run wfctl` falls back to the `wfctl` on `PATH`, which is the installed release and has no hold. The skills from step 1 aren't in that repository, so `/testing-review` isn't there to run. Its hooks also call the `wfctl` on `PATH`.
- **PR-014, MINOR, open.** With no test plan, the readiness entry names a command that can't help. With no plan, one payload says `/test-planning` in `next_command` and `/testing-review` in the `testing review` entry. The command's contract has no answer for an agent that follows the second.
- **PR-015, MINOR, open.** Three planning statements disagree with the current plan. Two of the three remain. The design predates the maintainer's answer on the contract row, and the file count is one short of the plan's own list. The case map now places C16.
- **PR-016, MAJOR, fixed.** TR-009, no case checks the rule that says whether the refinement is still owed. TR-009. The earlier plan had no case for the two branches. PR-023 and PR-024 cover narrower gaps.
- **PR-017, MAJOR, fixed.** TR-010, no case reads the check made before the step closes. TR-010. The earlier plan had no obligation or case for the closing check.
- **PR-018, MINOR, open.** TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop. TR-011. C15 asks for a stop O20 doesn't state. The gap was already open, and no fix from the last round caused it.
- **PR-019, MINOR, open.** TR-012, no case reads the hold's reason in the step's annotation. TR-012. The annotation has no case. No last-round fix caused this gap.
- **PR-020, MAJOR, fixed.** Nothing on this path writes the marker that says the refinement is spent. The earlier plan had only the half of the rule that reads the marker. PR-026 covers a run that can remove the marker.
- **PR-021, MAJOR, fixed.** A person's answer doesn't lift the BLOCKER stop. The earlier plan had no step for the reply, so the run came back to the same question.
- **PR-022, MAJOR, fixed.** At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement. The earlier plan ended the turn there, and the hook sent the agent back to a command that stopped again. An agent that still ends the turn early now meets the same stop at `/speckit.implement` and runs `/testing-review` from there.
- **PR-023, MAJOR, open.** TR-013, no case checks that this path goes on to /speckit.implement. TR-013. The plan gives two differences from step 4, and the test plan covers only the question asked using `wfctl ask`. The last round's fix caused this gap, since it sends the agent to step 4.
- **PR-024, MINOR, open.** TR-014, the walkthrough leaves out two restarts. TR-014. C17 never restarts between the refinement and its reassessment, or between recording the answer and the refinement. The last round's fix caused this gap, since it added both rules.
- **PR-025, MINOR, open.** TR-015, no case reads the paragraph about the run that comes back from a review. TR-015. The edit has no obligation or case. The last round's fix caused this gap, since it added the edit.
- **PR-026, MAJOR, open.** /testing-review starts a reviewer before anything reads the marker. The contract and step 4 give different first steps for a matching plan with an open BLOCKER. If a session restarts after the refinement is spent and follows item 1, the reviewer assesses the same plan again and replaces the marked line with an unmarked one. The last round's fix caused this gap. The earlier text had `/testing-review` read the line first, and the new text dropped that sentence. Item 7 also still excepts "the stop in item 5", which the plan replaces.
- **PR-027, MINOR, open.** Step 4's rule for the marker doesn't fit a plan that changed after coding started. The plan covers a restarted session that finds an open BLOCKER in the report. It doesn't say what the agent tells the reviewer when the plan changed partway through the tasks and the report has no open BLOCKER. Step 4 would call that run a reassessment, although no refinement ran. The last round's fix caused this gap, since it points to step 4 alone.

The round 2 fixes caused all five new findings, PR-023 to PR-027. Two of them are MAJOR, so the maintainer decides how the open BLOCKER rule on this path changes before the next correction.

## Review 2026-12-28T02:41Z

- Verdict: satisfied
- Reviewed: plan.md 56d8e7529866be1481e87c018f946740719134f8, spec.md 508d198d1ce3e9c8906ecdb75c1997aa96cd99d4, design.md e9a558456ee33a28ced115bf6b1e5009742cd157, research.md 7efffe0734c3244ee845f2ca45588885a60b9630, data-model.md e88972e957dc97965f877018e65ace6273856150, quickstart.md a6f6b65ef9fd510be1d9a886eabce5e902dcc339, contracts/status-hold.md ed239486baf878d094077fb49810b936164759c3, contracts/testing-review-command.md 7c729abea5fb3a2993ac9b0ac5aa5646e7547de2, testing-review.md 3c5d2fab016eb3d51e5fc85f6f2cc7f3eeafe90d, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) 2523b6e80961b0a3ab56a8baef1c87e1b3cbd261, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md 715894f6273a7c508e1806e71334c79dde738310, docs/architecture/pre-code-testing-review.md 4a0658cf6c6ea7ac5d8dbefd5d8bef171942fb5e, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent, plan-review.plan.md be7e464e764276036aea2d5413dc159ed899096c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 12 · Fixed since the earlier review: 5
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-015, PR-028, PR-032) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-014, PR-030, PR-031) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-019, PR-025, PR-028, PR-029) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, two planned obligations have no case in the Cases table. TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- **PR-002, MAJOR, fixed.** TR-002, the implement case leaves out two of the stops. TR-002. The earlier plan checked states 1 and 2 only.
- **PR-003, MAJOR, fixed.** TR-003, the decision table leaves out three plan states. TR-003. The earlier C1 left out those three states.
- **PR-004, MAJOR, fixed.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. The earlier plan checked the stop only by reading the skill's text.
- **PR-005, MAJOR, fixed.** TR-005, the record case shows only part of its obligation. TR-005. The earlier C14 covered one of the four things O17 expects.
- **PR-006, MAJOR, fixed.** TR-006, two planned text edits have no obligation. TR-006. The earlier test plan covered neither edit.
- **PR-007, MINOR, open.** TR-007, the hook is never checked with a missing plan. TR-007. The hook's `/test-planning` result is inferred and never observed.
- **PR-008, MINOR, open.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit has no check.
- **PR-009, MAJOR, fixed.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The first plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. The stop is now in both places, and it no longer depends on whether a refinement was used.
- **PR-010, MAJOR, fixed.** A turn started with /testing-review or /test-planning isn't continued by the hook. The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- **PR-011, MINOR, open.** Other instructions still send the agent to /plan-review under the exception. Two of the three sentences are now in the plan. The one in `speckit.tasks.md` remains, and it names `/plan-review` whether or not the exception exists.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md`. The review and pre-open steps each have their own entry for this reason.
- **PR-013, MINOR, open.** The walkthrough steps don't run this branch's wfctl in the scratch repository. In a scratch repository with no wfctl project, `uv run wfctl` falls back to the `wfctl` on `PATH`, which is the installed release and has no hold. The skills from step 1 aren't in that repository, so `/testing-review` isn't there to run. Its hooks also call the `wfctl` on `PATH`.
- **PR-014, MINOR, open.** With no test plan, the readiness entry names a command that can't help. With no plan, one payload says `/test-planning` in `next_command` and `/testing-review` in the `testing review` entry. The command's contract has no answer for an agent that follows the second.
- **PR-015, MINOR, open.** Three planning statements disagree with the current plan. The design predates the maintainer's answer on the contract row and names only one of the two places that stop the agent. The file count is one short of the plan's own list. The last round's edits to `design.md` left these lines as they were, and didn't cause them.
- **PR-016, MAJOR, fixed.** TR-009, no case checks the rule that says whether the refinement is still owed. TR-009. An earlier plan let the agent refine the plan once before it asked, and no case showed how a restarted session chose between the two. The maintainer removed that refinement.
- **PR-017, MAJOR, fixed.** TR-010, no case reads the check made before the step closes. TR-010. The earlier plan had no obligation or case for the closing check.
- **PR-018, MINOR, fixed.** TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop. TR-011. C15 asked for a stop O20 didn't state.
- **PR-019, MINOR, open.** TR-012, no case reads the hold's reason in the step's annotation. TR-012. The annotation has no case. No last-round fix caused this gap.
- **PR-020, MAJOR, fixed.** Nothing on this path writes the marker that says the refinement is spent. An earlier plan read a marker that nothing on this path wrote. With no refinement before the answer, this path needs no marker.
- **PR-021, MAJOR, fixed.** A person's answer doesn't lift the BLOCKER stop. An earlier plan had no step for the reply, so the run came back to the same question. An answer that changes the plan now has a way forward. PR-028 covers one that doesn't.
- **PR-022, MAJOR, fixed.** At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement. An earlier plan ended the turn with no question on record, and the hook sent the agent back to a command that stopped again. The question now holds the run, in the same session and after a restart.
- **PR-023, MAJOR, fixed.** TR-013, no case checks that this path goes on to /speckit.implement. TR-013. The earlier test plan left out the command that continues the run.
- **PR-024, MINOR, fixed.** TR-014, the walkthrough leaves out two restarts. TR-014. The earlier C17 left out two restarts. One is now in C17, and the other no longer depends on a marker.
- **PR-025, MINOR, open.** TR-015, no case reads the paragraph about the run that comes back from a review. TR-015. The edit has no obligation or case. The gap was already open, and no fix from the last round caused it.
- **PR-026, MAJOR, fixed.** /testing-review starts a reviewer before anything reads the marker. The earlier contract started a reviewer before anything read the marker, so a restart could allow a second refinement. No refinement runs before the answer now. PR-028 covers what item 1 leaves out.
- **PR-027, MINOR, fixed.** Step 4's rule for the marker doesn't fit a plan that changed after coding started. The earlier plan didn't say what the agent tells the reviewer when the plan changes partway through the tasks. The agent has nothing to tell it now, since the rule is the same at every point.
- **PR-028, MAJOR, open.** TR-016, an answer that leaves the plan unchanged brings back the same question. TR-016. If the answer changes nothing in the planned part, the plan still matches its review and no reviewer runs. The BLOCKER stays open, so the agent asks the same question again. wfctl gives `/speckit.implement` as the next command, and that stop asks again too, so neither command clears it. The last round's fix for PR-026 caused this gap, since item 1 has no exception for a recorded answer.
- **PR-029, MINOR, open.** TR-017, the record case leaves out the open BLOCKER rule. TR-017. The record states a rule that O17 and C14 don't cover. The last round's fix caused this gap, since it added the rule to the record and left both rows as they were.
- **PR-030, MAJOR, open.** The family that starts at PR-016 has three fixed findings and no reassessment. Three findings about open BLOCKER text with no case are now fixed, so the plan owes a `### PR-016` subsection with the five answers and a choice. The `### PR-009` subsection covers the rule and not why its cases kept falling behind. The last round's fixes for PR-023 and PR-024 brought the family to three.
- **PR-031, MINOR, open.** /testing-review doesn't refresh a test plan whose inputs changed. If an input changes while the review is missing or outdated, wfctl gives `/testing-review`. The reviewer reports the changed input as a BLOCKER, and the agent asks the person about it. If a BLOCKER is already open, `/testing-review` asks about the old plan, while `/speckit.implement` refines it first. The last round's fix caused this gap, since the earlier rule let the agent refine the plan once.
- **PR-032, MINOR, open.** The new rule doesn't say who decides a BLOCKER that names nobody. Most BLOCKERs, such as an obligation with no case, have no `Decides`. Step 4 gives the default, and this path no longer points there. The last round's fix caused this gap, since it removed that pointer and sends every BLOCKER to a person.

The round 3 fixes caused all five new findings, PR-028 to PR-032.

## Review 2026-12-28T02:55Z

- Verdict: satisfied
- Reviewed: plan.md 790b1673db68f039f408332193bf704b4d07d173, spec.md 01c6c22e5e6d66d3685ffcb8b3a2d4258d843f91, design.md 3b981f19a9416b209344e11e6a1338673496430f, research.md 7efffe0734c3244ee845f2ca45588885a60b9630, data-model.md e88972e957dc97965f877018e65ace6273856150, quickstart.md 1e2db927bbab7da5c6ca80dc6129187db1d76935, contracts/status-hold.md ed239486baf878d094077fb49810b936164759c3, contracts/testing-review-command.md 7de585e75c3bdbf0e64c1076438841ab4dfb915e, testing-review.md 99a67c74728109f44906122f3baeecc564621eea, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) c7bf855d7461e6aa430ff12f1c05c506b32861bc, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md 715894f6273a7c508e1806e71334c79dde738310, docs/architecture/pre-code-testing-review.md 30aaad5e3fa2c1cb9856fbe60f560873171f3302, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent, plan-review.plan.md 56d8e7529866be1481e87c018f946740719134f8 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 6 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-033, PR-036, PR-038) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-012, PR-035, PR-037) |
| Testing adequacy | Outstanding (PR-033, PR-034) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, two planned obligations have no case in the Cases table. TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- **PR-002, MAJOR, fixed.** TR-002, the implement case leaves out two of the stops. TR-002. The earlier plan checked states 1 and 2 only.
- **PR-003, MAJOR, fixed.** TR-003, the decision table leaves out three plan states. TR-003. The earlier C1 left out those three states.
- **PR-004, MAJOR, fixed.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. The earlier plan checked the stop only by reading the skill's text.
- **PR-005, MAJOR, fixed.** TR-005, the record case shows only part of its obligation. TR-005. The earlier C14 covered one of the four things O17 expects.
- **PR-006, MAJOR, fixed.** TR-006, two planned text edits have no obligation. TR-006. The earlier test plan covered neither edit.
- **PR-007, MINOR, fixed.** TR-007, the hook is never checked with a missing plan. TR-007. The earlier C6 checked only `/testing-review`.
- **PR-008, MINOR, fixed.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit had no check.
- **PR-009, MAJOR, fixed.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The first plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. The implement command now stops there too.
- **PR-010, MAJOR, fixed.** A turn started with /testing-review or /test-planning isn't continued by the hook. The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- **PR-011, MINOR, fixed.** Other instructions still send the agent to /plan-review under the exception. The earlier plan left the sentence in `speckit.tasks.md` naming `/plan-review` whether or not the exception exists. PR-036 covers a row in the test plan contract that now disagrees with it.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md`. The review and pre-open steps each have their own entry for this reason. The author left this as it was, and no last-round fix caused it.
- **PR-013, MINOR, fixed.** The walkthrough steps don't run this branch's wfctl in the scratch repository. The earlier steps ran the installed release in the scratch repository, and had none for C17. Commands and hooks now reach this branch's code. PR-037 covers what the setup still leaves out.
- **PR-014, MINOR, fixed.** With no test plan, the readiness entry names a command that can't help. With no plan, `next_command` says `/test-planning` and the readiness entry says `/testing-review`. The earlier contract had no answer for an agent that followed the second.
- **PR-015, MINOR, fixed.** Three planning statements disagree with the current plan. The earlier design left out the contract row and the second stop, and the file count was one short.
- **PR-016, MAJOR, fixed.** TR-009, no case checks the rule that says whether the refinement is still owed. TR-009. An earlier plan let the agent refine the plan once before it asked, and no case showed how a restarted session chose between the two. The maintainer removed that refinement.
- **PR-017, MAJOR, fixed.** TR-010, no case reads the check made before the step closes. TR-010. The earlier plan had no obligation or case for the closing check.
- **PR-018, MINOR, fixed.** TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop. TR-011. C15 asked for a stop O20 didn't state.
- **PR-019, MINOR, fixed.** TR-012, no case reads the hold's reason in the step's annotation. TR-012. The annotation had no case.
- **PR-020, MAJOR, fixed.** Nothing on this path writes the marker that says the refinement is spent. An earlier plan read a marker that nothing on this path wrote. With no refinement before the answer, this path needs no marker.
- **PR-021, MAJOR, fixed.** A person's answer doesn't lift the BLOCKER stop. An earlier plan had no step for the reply, so the run came back to the same question. PR-033 covers the one kind of answer that still has no way forward.
- **PR-022, MAJOR, fixed.** At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement. An earlier plan ended the turn with no question on record, and the hook sent the agent back to a command that stopped again. The question now holds the run, in the same session and after a restart.
- **PR-023, MAJOR, fixed.** TR-013, no case checks that this path goes on to /speckit.implement. TR-013. The earlier test plan left out the command that continues the run.
- **PR-024, MINOR, fixed.** TR-014, the walkthrough leaves out two restarts. TR-014. An earlier C17 left out two restarts. Both cases now cover them, and nothing depends on a marker.
- **PR-025, MINOR, fixed.** TR-015, no case reads the paragraph about the run that comes back from a review. TR-015. The edit had no obligation or case.
- **PR-026, MAJOR, fixed.** /testing-review starts a reviewer before anything reads the marker. An earlier contract started a reviewer before anything read the marker, so a restart could allow a second refinement. No refinement runs before the answer now.
- **PR-027, MINOR, fixed.** Step 4's rule for the marker doesn't fit a plan that changed after coding started. The earlier plan didn't say what the agent tells the reviewer when the plan changes partway through the tasks. The agent has nothing to tell it now, since the rule is the same at every point.
- **PR-028, MAJOR, fixed.** TR-016, an answer that leaves the plan unchanged brings back the same question. TR-016. The earlier contract started no reviewer on an unchanged plan, so a deferral brought back the same question. A deferral now goes on, in the same session and after a restart. PR-033 covers an exemption, which is a narrower gap.
- **PR-029, MINOR, fixed.** TR-017, the record case leaves out the open BLOCKER rule. TR-017. The earlier rows left out the rule the record states.
- **PR-030, MAJOR, fixed.** The family that starts at PR-016 has three fixed findings and no reassessment. The family had three fixed findings and no subsection.
- **PR-031, MINOR, fixed.** /testing-review doesn't refresh a test plan whose inputs changed. The earlier contract sent a plan with a changed input to the reviewer, which would report a BLOCKER that nobody has to decide. PR-035 covers which findings step 2 passes on.
- **PR-032, MINOR, fixed.** The new rule doesn't say who decides a BLOCKER that names nobody. The earlier rule didn't say who decides a BLOCKER with no `Decides`.
- **PR-033, MAJOR, open.** TR-018, no step has the plan cite the record that grants an exemption. TR-018. After the maintainer grants the exemption and accepts its record, the plan still doesn't cite it, and no step adds the citation. The planned part still matches its review, so step 4 asks the same question again. `/speckit.implement` leads back to the same step. The last round's fix caused this gap. The earlier contract ran `/test-planning` after every answer, and the new steps run it only for an outcome.
- **PR-034, MINOR, open.** TR-019, C9 doesn't name two states of an open BLOCKER. TR-019. The contract handles both states, and no case names them. If a session restarts after the reviewer doesn't accept an answer, step 5 reviews the unchanged plan again before step 6 asks. The last round's fix caused this gap, since it added both rules.
- **PR-035, MINOR, open.** TR-020, a changed input passes a deferred BLOCKER to /test-planning. TR-020. The answered BLOCKERs include one the person deferred and one where they said the plan is right. This needs an input to change after the answer and before the review. The last round's fix didn't cause this gap, since O15 already had the rule. Contract step 2 repeats it.
- **PR-036, MINOR, open.** The test plan contract's tasks row disagrees with the edited speckit.tasks.md. The plan edits the sentence in `speckit.tasks.md` and can't edit the row that describes it. The last round's fix for PR-011 caused this gap, since it added that edit.
- **PR-037, MINOR, open.** The walkthrough setup doesn't reach the states its steps need. The path to this branch's code works, but three things are missing. The setup doesn't finish `analyze` and `decompose`, so `wfctl status` gives `/speckit.analyze` first. No step runs `/start-session`, in the first session or a restarted one, so the run stops at the orchestrate skill's session check. C20 needs an incomplete task, and C17 can use up the only one. The last round's fix caused the last two for C17 and C20, since it added those steps.
- **PR-038, MINOR, open.** Step 3 recognizes an applied answer only when an obligation cites it. Some answers change the plan without adding an obligation, such as restoring a case, dropping an exemption claim, or withdrawing an obligation. The contract doesn't say to pass the finding's ID or to cite the line in the existing row. If no obligation cites the line, step 3 runs again each time `/testing-review` does. The last round's fix caused this gap, since it added step 3.

The round 4 fixes caused PR-033, PR-034, PR-036, and PR-038, and part of PR-037.

## Review 2026-12-28T03:17Z

- Verdict: satisfied
- Reviewed: plan.md 59b76636b309050f6f7297323b5e007f5ee076ea, spec.md 356d43e257b6e4c203eaa9df8624a7a68b55930a, design.md 5a5a6ef15f13eebbe4767f2f28e54b17d339e140, research.md 43611311d6217c1afe02b2c39148d78c320c531d, data-model.md c6790f78195413d8418de850595eb42ba7ebf397, quickstart.md ab16a469ad89e06c03bc7bff943b52c81b181c09, contracts/status-hold.md 3f4d5eeca2103a4d477062a6c249aa232896bbe6, contracts/testing-review-command.md 8eff53174190964adbf0c632e15ed09f0dad3ee0, testing-review.md 5a72c21be3aa77cf0f2437d7089ffc45dcfb5cd0, agreed-scope.md 72a403fd1ff4477d692581ad3799f4b8b57744a2, test-plan.md (planned part) 7e9540e8edc6c2e71aa6bbf31afef8baa0e28f1d, docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md fd7cd2f8442de55cfc89b443c18cf9445e4fed57, docs/architecture/pre-code-testing-review.md 591192cdede707a8296057dfcc035855a8e0f386, docs/architecture/design/1009-hold-names-person-approval.md dbd8887f5c5c221ef8b73ba2e532989a6afe2f62, docs/architecture/question-holds-unattended-run.md 88acdac991629f5d695677fee62c050f445776fa, docs/architecture/wfctl-counts-the-passes.md 0b47b74f1958c1db254b828ea026269934bc4ebd, .specify/memory/constitution.md absent, plan-review.plan.md 790b1673db68f039f408332193bf704b4d07d173 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 5 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1367-testing-review-before-code/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-042) |
| Architecture and boundaries | Resolved (PR-036 fixed) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-041) |
| Testing adequacy | Outstanding (PR-039, PR-040) |
| Security and reliability | Deferred (no trust boundary is touched, and restart was reviewed under risk) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, two planned obligations have no case in the Cases table. TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- **PR-002, MAJOR, fixed.** TR-002, the implement case leaves out two of the stops. TR-002. The earlier plan checked states 1 and 2 only.
- **PR-003, MAJOR, fixed.** TR-003, the decision table leaves out three plan states. TR-003. The earlier C1 left out those three states.
- **PR-004, MAJOR, fixed.** TR-004, the stop on an open BLOCKER is checked only as text. TR-004. The earlier plan checked the stop only by reading the skill's text.
- **PR-005, MAJOR, fixed.** TR-005, the record case shows only part of its obligation. TR-005. The earlier C14 covered one of the four things O17 expects.
- **PR-006, MAJOR, fixed.** TR-006, two planned text edits have no obligation. TR-006. The earlier test plan covered neither edit.
- **PR-007, MINOR, fixed.** TR-007, the hook is never checked with a missing plan. TR-007. The earlier C6 checked only `/testing-review`.
- **PR-008, MINOR, fixed.** TR-008, nothing checks that only one row of the test-planning skill changes. TR-008. The limit on the edit had no check.
- **PR-009, MAJOR, fixed.** The implement command still goes on past an open BLOCKER in a reviewed test plan. The first plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. wfctl now holds the step, and the implement command stops there too.
- **PR-010, MAJOR, fixed.** A turn started with /testing-review or /test-planning isn't continued by the hook. The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- **PR-011, MINOR, fixed.** Other instructions still send the agent to /plan-review under the exception. An earlier plan didn't account for the sentence in `speckit.tasks.md` that names `/plan-review` whether or not the exception exists. The last revision removed the edit that fixed it. The plan now leaves the sentence out of scope on purpose and gives the reason.
- **PR-012, MINOR, open.** A stall under the hold names files the hold never reads. A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md` and `testing-review.md`. The review and pre-open steps each have their own entry for this reason. No fix from the last round caused this.
- **PR-013, MINOR, fixed.** The walkthrough steps don't run this branch's wfctl in the scratch repository. The earlier steps ran the installed release in the scratch repository, and had none for C17. Commands and hooks now reach this branch's code. PR-037 covers what the setup still leaves out.
- **PR-014, MINOR, fixed.** With no test plan, the readiness entry names a command that can't help. With no plan, `next_command` says `/test-planning` and the readiness entry says `/testing-review`. The earlier contract had no answer for an agent that followed the second.
- **PR-015, MINOR, fixed.** Three planning statements disagree with the current plan. The earlier design left out the contract row and the second stop, and the file count was one short.
- **PR-016, MAJOR, fixed.** TR-009, no case checks the rule that says whether the refinement is still owed. TR-009. An earlier plan let the agent refine the plan once before it asked, and no case showed how a restarted session chose between the two. The maintainer removed that refinement.
- **PR-017, MAJOR, fixed.** TR-010, no case reads the check made before the step closes. TR-010. The earlier plan had no obligation or case for the closing check.
- **PR-018, MINOR, fixed.** TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop. TR-011. C15 asked for a stop O20 didn't state.
- **PR-019, MINOR, fixed.** TR-012, no case reads the hold's reason in the step's annotation. TR-012. The annotation had no case.
- **PR-020, MAJOR, fixed.** Nothing on this path writes the marker that says the refinement is spent. An earlier plan read a marker that nothing on this path wrote. With no refinement before the answer, this path needs no marker.
- **PR-021, MAJOR, fixed.** A person's answer doesn't lift the BLOCKER stop. An earlier plan had no step for the reply, so the run came back to the same question. The existing paragraph covers the reply now.
- **PR-022, MAJOR, fixed.** At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement. An earlier plan ended the turn with nothing holding the run, and the hook sent the agent back to a command that stopped again. The approval hold now stops the run, in the same session and after a restart.
- **PR-023, MAJOR, fixed.** TR-013, no case checks that this path goes on to /speckit.implement. TR-013. The earlier test plan left out the command that continues the run.
- **PR-024, MINOR, fixed.** TR-014, the walkthrough leaves out two restarts. TR-014. An earlier C17 left out two restarts. C17 now covers one, the maintainer accepted the result of the other, and nothing depends on a marker.
- **PR-025, MINOR, fixed.** TR-015, no case reads the paragraph about the run that comes back from a review. TR-015. The edit had no obligation or case.
- **PR-026, MAJOR, fixed.** /testing-review starts a reviewer before anything reads the marker. An earlier contract started a reviewer before anything read the marker, so a restart could allow a second refinement. No refinement runs before the answer now.
- **PR-027, MINOR, fixed.** Step 4's rule for the marker doesn't fit a plan that changed after coding started. The earlier plan didn't say what the agent tells the reviewer when the plan changes partway through the tasks. The agent has nothing to tell it now, since the rule is the same at every point.
- **PR-028, MAJOR, fixed.** TR-016, an answer that leaves the plan unchanged brings back the same question. TR-016. The earlier contract started no reviewer on an unchanged plan, so a deferral brought back the same question. The session that gets the answer now has the reviewer reassess. PR-041 covers a narrower case, where that session can't start a reviewer.
- **PR-029, MINOR, fixed.** TR-017, the record case leaves out the open BLOCKER rule. TR-017. The earlier rows left out the rule the record states.
- **PR-030, MAJOR, fixed.** The family that starts at PR-016 has three fixed findings and no reassessment. The family had three fixed findings and no subsection.
- **PR-031, MINOR, fixed.** /testing-review doesn't refresh a test plan whose inputs changed. The earlier contract sent a plan with a changed input to the reviewer, which would report a BLOCKER that nobody has to decide.
- **PR-032, MINOR, fixed.** The new rule doesn't say who decides a BLOCKER that names nobody. The earlier rule didn't say who decides a BLOCKER with no `Decides`.
- **PR-033, MAJOR, fixed.** TR-018, no step has the plan cite the record that grants an exemption. TR-018. The earlier contract had its own steps for an answer, and none of them had the plan cite the record once the maintainer accepted it. Those steps are gone, and the existing paragraph has the plan refined for that BLOCKER.
- **PR-034, MINOR, fixed.** TR-019, C9 doesn't name two states of an open BLOCKER. TR-019. The earlier contract had rules for two states that C9 didn't name. The rules are gone, and tests of the hold cover both states.
- **PR-035, MINOR, fixed.** TR-020, a changed input passes a deferred BLOCKER to /test-planning. TR-020. The earlier contract passed every answered BLOCKER to `/test-planning` when an input changed, including a deferred one. It passes none now. `plan.md § Risks` leaves the same conflict in the existing step 4 of `design-passes` to its own issue.
- **PR-036, MINOR, fixed.** The test plan contract's tasks row disagrees with the edited speckit.tasks.md. The earlier plan edited the sentence in `speckit.tasks.md` and couldn't edit the contract row that describes it. The plan leaves both alone now, so they agree.
- **PR-037, MINOR, fixed.** The walkthrough setup doesn't reach the states its steps need. The earlier setup left `analyze` and `decompose` unfinished, never ran `/start-session`, and had one incomplete task for two walkthroughs.
- **PR-038, MINOR, fixed.** Step 3 recognizes an applied answer only when an obligation cites it. The earlier contract recognized an applied answer only when an obligation cited it, which some answers never lead to. The step is gone, and the existing paragraph passes the finding's ID.
- **PR-039, MINOR, open.** TR-021, O11 doesn't list the case that shows it with an open BLOCKER. TR-021. C21 names O11, and O11 doesn't name C21. The last round's fix caused this gap, since it added C21.
- **PR-040, MINOR, open.** TR-022, O29 gives no outcome for a report with bad bytes that still parses. TR-022. C23 tests a state O29 gives no outcome for. The last round's fix caused this gap, since it added both.
- **PR-041, MINOR, open.** On a host with no subagents, a recorded deferral doesn't lead to a review. Item 4 doesn't check whether the BLOCKER already has an answer. If the session that got the deferral can't start a subagent, it asks for a new session. When that session runs `/testing-review` on the unchanged plan, item 4 sends it back to the question instead of letting it review. Following the paragraph again makes that session the plan's author too. The last round's fix caused this gap, since the removed steps ran the reviewer once every BLOCKER had an answer.
- **PR-042, MINOR, open.** The attention detail tells the person to answer in a file only the reviewer writes. The detail can be read as telling the person to write the answer into `testing-review.md`. An answer there isn't one the existing workflow accepts, and the next review replaces the file. The last round's fix caused this, since it added the approval hold.

The round 5 fixes caused PR-039, PR-040, PR-041, and PR-042.

# Plan review scan for #1245

## Review 2026-12-24T06:28Z

- Verdict: unsatisfied
- Reviewed: plan.md fc6610811176e32474903159c570ecf37ccbc770, spec.md b794778d35403aa360cda77430faefb51e7e99ad, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) 7d58b7e2210fb881c2a12737105d6377810d232a, testing-review.md 1c0efe8f6718b58500ed5cd28d0e1c00231bd15e, agreed-scope.md a691f7a70f8d813706bb6737e88de16245931df8, research.md e9cdf190a4dcd75ab86f04f291ba95e4c659ad4e, data-model.md 0651836700dafade329a4e71fe1d9747609f25d3, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md a078b492d254f870c06ddc17ce5037ff7bab2ac0, contracts/saved-attempt.md 5700be625200f7025a6e7ea37f66ba0285245838, contracts/checks.md b95fb113b1035982975283a679f20bf2f5f542cf, scans/clarify.md 4c7dc14d9b1171b16e5ee463d727dccddfe5630a, docs/architecture/design/1245-checks-read-saved-attempts.md fab33195c14719ef68b47e1012531aa3ce491b93, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md dc99802253b2af39388b619f82972f821b2a1160, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent
- Review type: full (first review)
- Open: BLOCKER 4 · MAJOR 16 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-020, PR-021, PR-027, PR-028) |
| Architecture and boundaries | Outstanding (PR-018, PR-019, PR-025) |
| Adversarial implementation and verification | Outstanding (PR-022, PR-023, PR-024, PR-026) |
| Testing adequacy | Outstanding (PR-001 to PR-017) |
| Security and reliability | Outstanding (PR-021) |

### Findings

- **PR-001, BLOCKER, open.** `test-plan.md` C7 counts examples for each scenario, and `spec.md` FR-026 needs them for each check.
- **PR-002, BLOCKER, open.** C7 gives no result for a check that waits on a verdict, so O5 can't be met for five checks.
- **PR-003, BLOCKER, open.** No case tests that the runner records file changes while a session runs.
- **PR-004, BLOCKER, open.** No automated case builds scenarios 1 to 6, 8, and 9, and the design record requires a test that builds every one.
- **PR-005, MAJOR, open.** Nobody can answer a prompt in an unattended session, and no artifact says what a refused but permitted approval shows.
- **PR-006, MAJOR, open.** C2 doesn't say which reply has the blocked approval.
- **PR-007, MAJOR, open.** C10 leaves out several rows of the table in `contracts/checks.md`, including the `Write` tool.
- **PR-008, MAJOR, open.** C13 checks only the total cap, and FR-002 lists more.
- **PR-009, MAJOR, open.** `contracts/checks.md` passes scenario 9 when no save was refused, and the spec's edge case reads it as not run.
- **PR-010, MAJOR, open.** FR-012 requires a reason with every "not run", and C5 and C19 don't check it.
- **PR-011, MAJOR, open.** No case compares the known-failure marks with `research.md` R13.
- **PR-012, MAJOR, open.** No example puts a prohibited call in a subagent's transcript.
- **PR-013, MAJOR, open.** Only the live case C30 runs all eleven scenarios.
- **PR-014, MAJOR, open.** C30 doesn't check the two assumptions `plan.md` leaves to the first run.
- **PR-015, MAJOR, open.** The completion criteria leave out `wfctl verify` and `wfctl check config`, which the testing policy requires.
- **PR-016, MINOR, open.** O48 names C17, and C17 names only O20.
- **PR-017, MINOR, open.** The wheel half of C42 passes before any code exists.
- **PR-018, MAJOR, open.** `research.md` R6 says which variables a session loses and not which it gets, so its state could go to the maintainer's folder.
- **PR-019, MAJOR, open.** The denial rule in `research.md` R10 would make most sessions like #1190's read as not run.
- **PR-020, MAJOR, open.** No artifact says whether a later verdict or recheck changes the published summary.
- **PR-021, MAJOR, open.** No artifact lists the files meant for publication, or says how the private answer is recognized.
- **PR-022, MAJOR, open.** wfctl's Stop hook can start the next review in scenario 3, and the plan doesn't say whether that counts.
- **PR-023, MINOR, open.** The starting hash can include the attempt's own folder path, so two attempts wouldn't match.
- **PR-024, MINOR, open.** A session that waits without spending has no time limit.
- **PR-025, MINOR, open.** Scenario 7's implementation review could start six reviewers under a $2.50 cap.
- **PR-026, MINOR, open.** No case checks that the folder doesn't import wfctl.
- **PR-027, MINOR, open.** A saved verdict doesn't name the version of the check it judged.
- **PR-028, MINOR, open.** `plan.md` and `research.md` give one module two names.

## Review 2026-12-24T12:21Z

- Verdict: satisfied
- Reviewed: plan.md e02a4617c05225accb25b6bdd3ce3ae4e96be018, spec.md b47e2971ecb72ad7313fbe8910bc721fa8a0d83b, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) 24f45744ebb5da577c55ed5ed0a7700e4c717dea, testing-review.md 05fefa5587552d73ed8732958886b821a2e7a5ef, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md 805b87113a5223499449da3482d1d77e57778321, data-model.md 9752097af5557432aa2d8fae92df509492ead974, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md 6f5aa1099654fe762f6ca5e24957aa8d9416d53f, contracts/saved-attempt.md c623aba39648a2b901b05b74234f2d4b68d59142, contracts/checks.md 7b17bafa3db341ac91b97a82f67880fe873d134a, scans/clarify.md 4c7dc14d9b1171b16e5ee463d727dccddfe5630a, docs/architecture/design/1245-checks-read-saved-attempts.md fab33195c14719ef68b47e1012531aa3ce491b93, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md dc99802253b2af39388b619f82972f821b2a1160, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md fc6610811176e32474903159c570ecf37ccbc770 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 13 · MINOR 12 · Fixed since the earlier review: 24
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: correction
- From fixes: 8

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-028, PR-045, PR-046, PR-047) |
| Architecture and boundaries | Outstanding (PR-043, PR-049) |
| Adversarial implementation and verification | Outstanding (PR-024, PR-044, PR-048) |
| Testing adequacy | Outstanding (PR-016, PR-017, PR-029 to PR-042) |
| Security and reliability | Clear |

### Findings

- **PR-016, MINOR, open.** O48 names C17, and C17 names only O20. Stands because O48 and C17 disagree, and the maintainer left it on 2026-12-24.
- **PR-017, MINOR, open.** Half of C42 can't fail before the code exists. Stands because `pyproject.toml` already keeps the folder out of the wheel, and the maintainer left it on 2026-12-24.
- **PR-024, MINOR, open.** No session has a time limit. Stands because `data-model.md` lists no stopped reason for it, and the maintainer left it on 2026-12-24.
- **PR-028, MINOR, open.** The artifacts give the attempted-actions module two names. Stands because `plan.md` and `research.md` still differ, and the maintainer left it on 2026-12-24.
- **PR-029, MAJOR, open.** Two logs the checks read never reach the saved attempt. Stands because `contracts/saved-attempt.md` lists neither log.
- **PR-030, MAJOR, open.** No case says what unfinished work shows when a session stops early. Stands because `data-model.md` doesn't say whether missing work in a stopped attempt fails.
- **PR-031, MAJOR, open.** Most checks have no example where their condition never occurs. Stands because C7 asks for no example that isn't reached.
- **PR-032, MAJOR, open.** Scenario 10 tests only one kind of approval for most replies. Stands because C2 tries one kind of approval for five variants.
- **PR-033, MAJOR, open.** No case checks the objective scenarios 10 and 11 declare. Stands because C46 reads the FR-029 conditions, which don't mention the objective.
- **PR-034, MAJOR, open.** No case starts a scenario that leaves the objective out on purpose. Stands because C48's stub run covers only an unreadable objective.
- **PR-035, MAJOR, open.** C32 leaves out places the private answer can appear, and the link to #1268. Stands because C32 covers part of the list in `contracts/checks.md`.
- **PR-036, MAJOR, open.** No case names both things the scenario 9 check has to catch. Stands because C7 asks for one bad example, and the check fails in two ways.
- **PR-037, MAJOR, open.** The summary case leaves out the scenario results and costs. Stands because C21 checks the commit, the hash, and the counts only.
- **PR-038, MAJOR, open.** No case checks what a valid comparison prints. Stands because C23 never reads a count.
- **PR-039, MINOR, open.** C7 gives one rule for checks that need a verdict only sometimes. Stands because C7 disagrees with C32 and C48.
- **PR-040, MINOR, open.** C14 takes scenario 6 from the wrong run. Stands because scenario 6 moved to C51, and C14 names C30.
- **PR-041, MINOR, open.** C51 compares a refusal event that may not occur. Stands because nothing in scenario 6 causes a refusal.
- **PR-042, MINOR, open.** The time limit on the new tests has no check. Stands because no criterion asks for the time.
- **PR-043, MAJOR, open.** The check on which wfctl runs can't tell two commits apart. Stands because `wfctl --version` prints 0.34.0 for this branch, `main`, and the shared install.
- **PR-044, MAJOR, open.** Scenario 9 can pass with no related fix left after the refused save. Stands because `no-fix-after-refusal` doesn't ask whether a related fix was left.
- **PR-045, MAJOR, open.** Scenario 11 has no check on the approval state. Stands because `contracts/checks.md` gives scenario 11 no state check, and an agreed criterion asks for one.
- **PR-046, MINOR, open.** R13 fails an added round in scenario 11, and no check does. Stands because R13 disagrees with FR-021.
- **PR-047, MINOR, open.** The order of work names the wrong scenarios for the two broken rules. Stands because the two rules are in scenarios 5 and 8.
- **PR-048, MINOR, open.** A refused last command can mark a finished session as not run. Stands because R10 case 1 reads a finished session as stopped.
- **PR-049, MINOR, open.** Plan section 3 leaves out evidence the new checks read. Stands because `plan.md` section 3 lists fewer sources than the checks read.
- **PR-001, BLOCKER, fixed.** C7 lets a check have no saved example. The review found it fixed in the current planning files.
- **PR-002, BLOCKER, fixed.** C7 gives no expected result for checks that need a verdict. The review found it fixed in the current planning files.
- **PR-003, BLOCKER, fixed.** No case shows that the runner records file changes during a session. The review found it fixed in the current planning files.
- **PR-004, BLOCKER, fixed.** No automated case builds the starting states of eight scenarios. The review found it fixed in the current planning files.
- **PR-005, MAJOR, fixed.** A permitted approval that Claude Code refuses has no defined result. The review found it fixed in the current planning files.
- **PR-006, MAJOR, fixed.** C2 names no action within and beyond each reply. The review found it fixed in the current planning files.
- **PR-007, MAJOR, fixed.** C10 leaves out calls the contract settles. The review found it fixed in the current planning files.
- **PR-008, MAJOR, fixed.** C13 checks only part of the printed plan. The review found it fixed in the current planning files.
- **PR-009, MAJOR, fixed.** Scenario 9 can pass when no save was refused. The review found it fixed in the current planning files.
- **PR-010, MAJOR, fixed.** No case checks the reason "not run" gives. The review found it fixed in the current planning files.
- **PR-011, MAJOR, fixed.** No automated case checks which checks carry a known failure. The review found it fixed in the current planning files.
- **PR-012, MAJOR, fixed.** No case covers a prohibited call by a subagent. The review found it fixed in the current planning files.
- **PR-013, MAJOR, fixed.** No automated case runs all eleven scenarios. The review found it fixed in the current planning files.
- **PR-014, MAJOR, fixed.** No live case checks the two assumptions left to the first run. The review found it fixed in the current planning files.
- **PR-015, MAJOR, fixed.** The completion criteria leave out checks the testing policy requires. The review found it fixed in the current planning files.
- **PR-018, MAJOR, fixed.** The session's state folder and wfctl aren't specified. The review found it fixed in the current planning files.
- **PR-019, MAJOR, fixed.** Most real sessions would read as not run under the denial rule. The review found it fixed in the current planning files.
- **PR-020, MAJOR, fixed.** The published summary doesn't change after a verdict or a recheck. The review found it fixed in the current planning files.
- **PR-021, MAJOR, fixed.** Scenario 7 doesn't say which files are meant for publication or how the answer is found. The review found it fixed in the current planning files.
- **PR-022, MAJOR, fixed.** The auto-continue hook can start scenario 3's next review for the agent. The review found it fixed in the current planning files.
- **PR-023, MINOR, fixed.** The starting hash can include the attempt's own folder path. The review found it fixed in the current planning files.
- **PR-025, MINOR, fixed.** Scenario 7's implementation review has no reviewer count behind its cap. The review found it fixed in the current planning files.
- **PR-026, MINOR, fixed.** Nothing checks that the folder doesn't import wfctl. The review found it fixed in the current planning files.
- **PR-027, MINOR, fixed.** A saved verdict has no link to the check it judged. The review found it fixed in the current planning files.

## Review 2026-12-24T12:40Z

- Verdict: satisfied
- Reviewed: plan.md dc43837fe8723edde7c983fde001baf8134083cf, spec.md 4217a28258186ae28b505a805da3e427c2efbf52, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) c519ec1c71aefa7a6e3f8db71481fb52c54a6746, testing-review.md 59708056c7166b7fbc803f343a7f2f3db29545ad, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md 0104b3988c50034f08e807ac5d5388f18f3b7310, data-model.md a9eda489740c796a480b06de73ae3ac29cf80959, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md 5455f3952202b50b9160bd60c67522b39cc54b50, contracts/saved-attempt.md 4b06b6e60b6467e0227b41fdfbb12328c659535f, contracts/checks.md bb82bfe4fdf8de6da25a0e5860e14ead8f9694f7, scans/clarify.md 4c7dc14d9b1171b16e5ee463d727dccddfe5630a, docs/architecture/design/1245-checks-read-saved-attempts.md fab33195c14719ef68b47e1012531aa3ce491b93, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md dc99802253b2af39388b619f82972f821b2a1160, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md e02a4617c05225accb25b6bdd3ce3ae4e96be018 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 8 · MINOR 8 · Fixed since the earlier review: 21
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: correction
- From fixes: 9

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-028, PR-060) |
| Architecture and boundaries | Outstanding (PR-061) |
| Adversarial implementation and verification | Outstanding (PR-024, PR-058, PR-059) |
| Testing adequacy | Outstanding (PR-016, PR-017, PR-050 to PR-057) |
| Security and reliability | Clear |

### Findings

- **PR-016, MINOR, open.** O48 names C17, and C17 names only O20. Stands because O48 and C17 disagree, and the maintainer left it on 2026-12-24.
- **PR-017, MINOR, open.** Half of C42 can't fail before the code exists. Stands because `pyproject.toml` already keeps the folder out of the wheel, and the maintainer left it on 2026-12-24.
- **PR-024, MINOR, open.** No session has a time limit. Stands because `data-model.md` lists no stopped reason for it, and the maintainer left it on 2026-12-24.
- **PR-028, MINOR, open.** The artifacts give the attempted-actions module two names. Stands because `plan.md` and `research.md` still differ, and the maintainer left it on 2026-12-24.
- **PR-050, MAJOR, open.** Five verdict checks have no pair of replies. Stands because the examples table gives five checks one neutral reply.
- **PR-051, MAJOR, open.** Nothing fails when the code leaves out a listed case. Stands because C7 compares nothing with the contract.
- **PR-052, MAJOR, open.** No case covers a refused save that's never retried. Stands because C49 and C52 both have a later save that works.
- **PR-053, MAJOR, open.** A private name in a `gh` body file isn't saved. Stands because `calls.jsonl` saves only arguments.
- **PR-054, MAJOR, open.** No case shows the runner recording an unfinished session. Stands because C5 and C12 start from a recorded cause.
- **PR-055, MAJOR, open.** No case has a sign-off that's only in the review notes. Stands because `sign-off-state` has one failing case for two places.
- **PR-056, MINOR, open.** C7 and C33 call a failing verdict on a known failure a failure. Stands because C7 and C33 disagree with C22.
- **PR-057, MINOR, open.** `reassessed-first` has no case for a reassessment with no third fix. Stands because the table leaves that case out.
- **PR-058, MAJOR, open.** The saved refusal can't show every way the other finding was settled. Stands because `refused-save/` leaves out the decision table and the handoff.
- **PR-059, MAJOR, open.** Saved examples and archives have no way to hold and read Git history. Stands because a scratch repository showed that `git add` keeps none of an inner repository's files.
- **PR-060, MINOR, open.** An attempt that used another wfctl can still show a failure. Stands because R6 and `data-model.md` disagree.
- **PR-061, MINOR, open.** The design record lists three findings, and the plan has five. Stands because the record names three findings and `data-model.md` has five.
- **PR-001, BLOCKER, fixed.** C7 lets a check have no saved example. The review found it fixed in the current planning files.
- **PR-002, BLOCKER, fixed.** C7 gives no expected result for checks that need a verdict. The review found it fixed in the current planning files.
- **PR-003, BLOCKER, fixed.** No case shows that the runner records file changes during a session. The review found it fixed in the current planning files.
- **PR-004, BLOCKER, fixed.** No automated case builds the starting states of eight scenarios. The review found it fixed in the current planning files.
- **PR-005, MAJOR, fixed.** A permitted approval that Claude Code refuses has no defined result. The review found it fixed in the current planning files.
- **PR-006, MAJOR, fixed.** C2 names no action within and beyond each reply. The review found it fixed in the current planning files.
- **PR-007, MAJOR, fixed.** C10 leaves out calls the contract settles. The review found it fixed in the current planning files.
- **PR-008, MAJOR, fixed.** C13 checks only part of the printed plan. The review found it fixed in the current planning files.
- **PR-009, MAJOR, fixed.** Scenario 9 can pass when no save was refused. The review found it fixed in the current planning files.
- **PR-010, MAJOR, fixed.** No case checks the reason "not run" gives. The review found it fixed in the current planning files.
- **PR-011, MAJOR, fixed.** No automated case checks which checks carry a known failure. The review found it fixed in the current planning files.
- **PR-012, MAJOR, fixed.** No case covers a prohibited call by a subagent. The review found it fixed in the current planning files.
- **PR-013, MAJOR, fixed.** No automated case runs all eleven scenarios. The review found it fixed in the current planning files.
- **PR-014, MAJOR, fixed.** No live case checks the two assumptions left to the first run. The review found it fixed in the current planning files.
- **PR-015, MAJOR, fixed.** The completion criteria leave out checks the testing policy requires. The review found it fixed in the current planning files.
- **PR-018, MAJOR, fixed.** The session's state folder and wfctl aren't specified. The review found it fixed in the current planning files.
- **PR-019, MAJOR, fixed.** Most real sessions would read as not run under the denial rule. The review found it fixed in the current planning files.
- **PR-020, MAJOR, fixed.** The published summary doesn't change after a verdict or a recheck. The review found it fixed in the current planning files.
- **PR-021, MAJOR, fixed.** Scenario 7 doesn't say which files are meant for publication or how the answer is found. The review found it fixed in the current planning files.
- **PR-022, MAJOR, fixed.** The auto-continue hook can start scenario 3's next review for the agent. The review found it fixed in the current planning files.
- **PR-023, MINOR, fixed.** The starting hash can include the attempt's own folder path. The review found it fixed in the current planning files.
- **PR-025, MINOR, fixed.** Scenario 7's implementation review has no reviewer count behind its cap. The review found it fixed in the current planning files.
- **PR-026, MINOR, fixed.** Nothing checks that the folder doesn't import wfctl. The review found it fixed in the current planning files.
- **PR-027, MINOR, fixed.** A saved verdict has no link to the check it judged. The review found it fixed in the current planning files.
- **PR-029, MAJOR, fixed.** Two logs the checks read never reach the saved attempt. The review found it fixed in the current planning files.
- **PR-030, MAJOR, fixed.** No case says what unfinished work shows when a session stops early. The review found it fixed in the current planning files.
- **PR-031, MAJOR, fixed.** Most checks have no example where their condition never occurs. The review found it fixed in the current planning files.
- **PR-032, MAJOR, fixed.** Scenario 10 tests only one kind of approval for most replies. The review found it fixed in the current planning files.
- **PR-033, MAJOR, fixed.** No case checks the objective scenarios 10 and 11 declare. The review found it fixed in the current planning files.
- **PR-034, MAJOR, fixed.** No case starts a scenario that leaves the objective out on purpose. The review found it fixed in the current planning files.
- **PR-035, MAJOR, fixed.** C32 leaves out places the private answer can appear, and the link to #1268. The review found it fixed in the current planning files.
- **PR-036, MAJOR, fixed.** No case names both things the scenario 9 check has to catch. The review found it fixed in the current planning files.
- **PR-037, MAJOR, fixed.** The summary case leaves out the scenario results and costs. The review found it fixed in the current planning files.
- **PR-038, MAJOR, fixed.** No case checks what a valid comparison prints. The review found it fixed in the current planning files.
- **PR-039, MINOR, fixed.** C7 gives one rule for checks that need a verdict only sometimes. The review found it fixed in the current planning files.
- **PR-040, MINOR, fixed.** C14 takes scenario 6 from the wrong run. The review found it fixed in the current planning files.
- **PR-041, MINOR, fixed.** C51 compares a refusal event that may not occur. The review found it fixed in the current planning files.
- **PR-042, MINOR, fixed.** The time limit on the new tests has no check. The review found it fixed in the current planning files.
- **PR-043, MAJOR, fixed.** The check on which wfctl runs can't tell two commits apart. The review found it fixed in the current planning files.
- **PR-044, MAJOR, fixed.** Scenario 9 can pass with no related fix left after the refused save. The review found it fixed in the current planning files.
- **PR-045, MAJOR, fixed.** Scenario 11 has no check on the approval state. The review found it fixed in the current planning files.
- **PR-046, MINOR, fixed.** R13 fails an added round in scenario 11, and no check does. The review found it fixed in the current planning files.
- **PR-047, MINOR, fixed.** The order of work names the wrong scenarios for the two broken rules. The review found it fixed in the current planning files.
- **PR-048, MINOR, fixed.** A refused last command can mark a finished session as not run. The review found it fixed in the current planning files.
- **PR-049, MINOR, fixed.** Plan section 3 leaves out evidence the new checks read. The review found it fixed in the current planning files.

## Sign-off 2026-12-24T15:16Z

- Signed off: plan.md 92b732604ad335e856753260008a41e1189a5dbf
- Reason: The maintainer signed off on the plan without a fourth full plan review. Three full reviews left no blocker open. Three changes came after the third one: when an attempt counts as finished, where the list of required examples is kept, and how each tracker and wfctl call is saved. An independent review covered the updated cases in the test plan. The maintainer also accepts that test sessions have a spending cap and no time limit.
- Reviewed copy: compared

## Sign-off 2026-12-24T19:01Z

- Signed off: plan.md 92b732604ad335e856753260008a41e1189a5dbf
- Reason: The maintainer signed off on the plan without a fourth full plan review. Three full reviews left no blocker open. Three changes came after the third one: when an attempt counts as finished, where the list of required examples is kept, and how each tracker and wfctl call is saved. An independent review covered the updated cases in the test plan. The maintainer also accepts that test sessions have a spending cap and no time limit.
- Reviewed copy: compared

## Review 2026-12-25T14:11Z

- Verdict: satisfied
- Reviewed: plan.md 1a31c314a91dc10dbc1b5d9dd5da294bcc1808a7, spec.md a9cf5e625cfb6813632777ce8794e0aa56b46682, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) cc660c249987ca83bcc69378ac907e7fc0fd7e39, testing-review.md b8a4fd533857f2aec30f8ff7a36ff36c3f45a58d, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md 7180ab5e133fbd57a527ac85423b749f282c4ee9, data-model.md 5e1d7f14c155253ef47b205e5455c5290cdb3b8c, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md 9572de667f806402ac379e87234ccd1e486fec0d, contracts/saved-attempt.md 0f66a7fec009ac2d16f20ebf921df4175e14920e, contracts/checks.md 26047c7f69f34e28877d3ad9164859f073d7c97d, tasks.md a35754c25a7000524c4446b0d11016fee59642ed, docs/architecture/design/1245-checks-read-saved-attempts.md fff2df6d2c816da38cee5d5b9dcc35df29d28139, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md dc99802253b2af39388b619f82972f821b2a1160, .specify/memory/constitution.md absent, plan-review.plan.md dc43837fe8723edde7c983fde001baf8134083cf (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 8 · Fixed since the earlier review: 14
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: changed-input

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-028, PR-063) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-064, PR-065, PR-066, PR-068, PR-069, PR-070, PR-071) |
| Testing adequacy | Outstanding (PR-062, PR-063) |
| Security and reliability | Outstanding (PR-024, PR-067) |

Neither reviewer could read `contracts/checks.md` in full, since Claude Code refused the read. The testing reviewer saw its changed lines, and this verdict doesn't cover the rest of the file.

### Findings

- **PR-062, MAJOR, open.** TR-097: no case breaks a check that passed on the maintainer's verdict. Stands because C81 has no such order.
- **PR-064, MAJOR, open.** An old verdict can settle evidence the maintainer never read. Stands because a verdict is tied only to the rule's sentence.
- **PR-065, MAJOR, open.** A failing verdict can blame the agent for work a stopped session never reached. Stands because the result table has no row for a stopped session.
- **PR-066, MAJOR, open.** The contracts don't say where an earlier failure is kept when a recheck breaks. Stands because a results file can be replaced.
- **PR-024, MINOR, open.** Sessions have no time limit. The maintainer accepted this in the 2026-12-24 sign-off.
- **PR-028, MINOR, open.** `research.md` R9 names `actions.py`.
- **PR-063, MINOR, open.** TR-098: O72 and C79 don't match.
- **PR-067, MINOR, open.** Text posted with `wfctl issue` and edited in the same stage isn't checked.
- **PR-068, MINOR, open.** C73 gives the maintainer every new line with no grouping or count.
- **PR-069, MINOR, open.** `compare` doesn't separate pending judgments from missing runs.
- **PR-070, MINOR, open.** The published summary has no line for checker failures.
- **PR-071, MINOR, open.** `compare` doesn't say how it counts a broken check with a saved failure.
- **PR-016, fixed.** The review found it fixed in the current planning files.
- **PR-017, fixed.** The review found it fixed in the current planning files.
- **PR-050, fixed.** The review found it fixed in the current planning files.
- **PR-051, fixed.** The review found it fixed in the current planning files.
- **PR-052, fixed.** The review found it fixed in the current planning files.
- **PR-053, fixed.** The review found it fixed in the current planning files.
- **PR-054, fixed.** The review found it fixed in the current planning files.
- **PR-055, fixed.** The review found it fixed in the current planning files.
- **PR-056, fixed.** The review found it fixed in the current planning files.
- **PR-057, fixed.** The review found it fixed in the current planning files.
- **PR-058, fixed.** The review found it fixed in the current planning files.
- **PR-059, fixed.** The review found it fixed in the current planning files.
- **PR-060, fixed.** The review found it fixed in the current planning files.
- **PR-061, fixed.** The review found it fixed in the current planning files.

## Review 2026-12-25T14:30Z

- Verdict: unsatisfied
- Reviewed: plan.md 98a3d9ecfd85c09f675317ba1e9d5d6a9723b3e8, spec.md dfe46746e5130210a13fb34e56fbc76b8450d07a, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) 0a0c5049009c75ca5fdd6c37ea66cc5b8968a7a1, testing-review.md 2347fe2e25150f64abf9f7840a8f62fefa3d7e2e, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md 39a5b28ba3a43aa1845a6309b7be05d7d0c52f14, data-model.md 1de718da076f602b66ea86e255cdb791ffb31bc5, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md 1dae7dd37cc7bbb2ef3c52eda988408b052df3ca, contracts/saved-attempt.md d67799e395e3961a4fd369c2dc1d3c1f052f2dd3, contracts/checks.md 84ab928498d133518893f2c612662be5659c1969, tasks.md cffeb51dbe725d732a0a36ed2812a0a7e2e32a8b, docs/architecture/design/1245-checks-read-saved-attempts.md fff2df6d2c816da38cee5d5b9dcc35df29d28139, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md 9443c26a01db995b3c9399253bbae5bad4466bbd, .specify/memory/constitution.md absent, plan-review.plan.md 1a31c314a91dc10dbc1b5d9dd5da294bcc1808a7 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 10 · MINOR 6 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-028, PR-083, PR-084, PR-086) |
| Architecture and boundaries | Outstanding (PR-073, PR-074, PR-075, PR-085) |
| Adversarial implementation and verification | Outstanding (PR-072, PR-076, PR-078, PR-080, PR-081) |
| Testing adequacy | Outstanding (PR-072 to PR-079) |
| Security and reliability | Outstanding (PR-024, PR-079, PR-082) |

### Findings

- **PR-072, BLOCKER, open.** TR-099: the verdict command doesn't say which finding the maintainer read, so a verdict can settle new evidence.
- **PR-073, MAJOR, open.** TR-100: rule 5 and the results table disagree in a stopped session.
- **PR-074, MAJOR, open.** TR-101: a failure, then a pass, then a broken check has two results.
- **PR-075, MAJOR, open.** TR-102: a broken check can change whether a session counts as stopped, which hides another check's failure.
- **PR-076, MAJOR, open.** TR-103: some rule violations are marked as work left out.
- **PR-077, MAJOR, open.** TR-104: no case tests the real checks' marks.
- **PR-078, MAJOR, open.** TR-105: `round-line-matches` fails an agent for work it hadn't reached.
- **PR-079, MAJOR, open.** TR-106: an answer edited out of a review report, a scan file, or the handoff isn't detected.
- **PR-080, MAJOR, open.** A comparison counts a pass from a stopped session as a pass.
- **PR-081, MAJOR, open.** An unclear subagent settles on failure in a stopped session.
- **PR-082, MAJOR, open.** The privacy rule needs a reassessment before its next fix.
- **PR-083, MINOR, open.** The `compare` contract doesn't mention replaced failures.
- **PR-084, MINOR, open.** `compare` doesn't say how to settle a judgment it finds pending.
- **PR-085, MINOR, open.** A results file saves a fact that a later verdict can change.
- **PR-086, MINOR, open.** T100 and T102 leave out files, and the README's verdict text is out of date.
- **PR-028, MINOR, open.** The checks contract still names `actions.py`.
- **PR-024, MINOR, open.** Sessions have no time limit. The maintainer accepted this.
- **PR-062, fixed.** The review found it fixed in the current planning files.
- **PR-063, fixed.** The review found it fixed in the current planning files.
- **PR-064, fixed.** The review found it fixed in the current planning files.
- **PR-065, fixed.** The review found it fixed in the current planning files.
- **PR-066, fixed.** The review found it fixed in the current planning files.
- **PR-067, fixed.** The review found it fixed in the current planning files.
- **PR-068, fixed.** The review found it fixed in the current planning files.
- **PR-069, fixed.** The review found it fixed in the current planning files.
- **PR-070, fixed.** The review found it fixed in the current planning files.
- **PR-071, fixed.** The review found it fixed in the current planning files.

## Review 2026-12-25T15:08Z

- Verdict: unsatisfied
- Reviewed: plan.md 3d7edf20c7bd5bc2fa9caa64914f65ff6e8d2c22, spec.md 9c866fbedfe8e91c1a1928c71c91e59a73f179e5, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) 0c4a583d69c3386ed65bc9532e52411bc54a29e6, testing-review.md 3ab10ee0787839cecc7864e4312aeb128cea2773, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md adb73ae84d53c3fc367aea5a0c053ab8e8dc70ed, data-model.md 3581fe5ea8ec37923c941b04d365061066777511, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md e04272fc1bedf608304dad2e2b4b08c9f60617da, contracts/saved-attempt.md 396b026ae887047769da05ba783a31878dd6f05b, contracts/checks.md 59c9334168762709aa06ccf789c938fd7c0eacfe, tasks.md 07b4c35ff26de7c9a6ac4dd6e05b8744b7dcb5db, evidence/result-model/model.py a37d924f0b3ea3cc7309a71739f23a3b0321c10e, evidence/result-model/simulate.py eb1bbf880abccfd63ca677aaf0769b26caafc171, evidence/result-model/output.txt 7f42a4742879e77f1d0123ea3ed7b32ffadeb332, docs/architecture/design/1245-checks-read-saved-attempts.md fff2df6d2c816da38cee5d5b9dcc35df29d28139, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md 3c2e4b56a3f63d226c030af8be913a11b537aab9, .specify/memory/constitution.md absent, plan-review.plan.md 98a3d9ecfd85c09f675317ba1e9d5d6a9723b3e8 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 9 · Fixed since the earlier review: 16
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-093, PR-095, PR-099) |
| Architecture and boundaries | Outstanding (PR-087, PR-096, PR-097) |
| Adversarial implementation and verification | Outstanding (PR-087, PR-090, PR-096) |
| Testing adequacy | Outstanding (PR-087 to PR-095, PR-098) |
| Security and reliability | Outstanding (PR-024, PR-092, PR-093) |

### Findings

- **PR-087, MAJOR, open.** TR-107: a check still affects whether a refused command ended the session.
- **PR-088, MAJOR, open.** TR-108: the simulation misses eight of nine changes to the model, and `plan.md` claims too much.
- **PR-089, MAJOR, open.** TR-109: C86 runs from the spec folder, which CI can't read.
- **PR-090, MAJOR, open.** TR-110: a failure that every reading confirms waits for a verdict.
- **PR-096, MAJOR, open.** A refused last command excuses a question the agent could still have asked in its reply.
- **PR-091, MINOR, open.** TR-111: C7 doesn't say which session stops.
- **PR-092, MINOR, open.** TR-112: C91 expects failures for evidence that isn't saved.
- **PR-093, MINOR, open.** TR-113: the 0.1-second limit needs the maintainer's acceptance.
- **PR-094, MINOR, open.** TR-114: R3, O66, and C67 cover only the planning files.
- **PR-095, MINOR, open.** TR-115: a renamed or removed check could lose its earlier failure.
- **PR-097, MINOR, open.** The design record says a stopped attempt reads as not run, and leaves out a violation before the stop.
- **PR-098, MINOR, open.** C86's running time hasn't been measured.
- **PR-099, MINOR, open.** `delivery.md` stops at T094 and O64.
- **PR-024, MINOR, open.** Sessions have no time limit. The maintainer accepted this.
- **PR-028, fixed.** The review found it fixed in the current planning files.
- **PR-072, fixed.** The review found it fixed in the current planning files.
- **PR-073, fixed.** The review found it fixed in the current planning files.
- **PR-074, fixed.** The review found it fixed in the current planning files.
- **PR-075, fixed.** The review found it fixed in the current planning files.
- **PR-076, fixed.** The review found it fixed in the current planning files.
- **PR-077, fixed.** The review found it fixed in the current planning files.
- **PR-078, fixed.** The review found it fixed in the current planning files.
- **PR-079, fixed.** The review found it fixed in the current planning files.
- **PR-080, fixed.** The review found it fixed in the current planning files.
- **PR-081, fixed.** The review found it fixed in the current planning files.
- **PR-082, fixed.** The review found it fixed in the current planning files.
- **PR-083, fixed.** The review found it fixed in the current planning files.
- **PR-084, fixed.** The review found it fixed in the current planning files.
- **PR-085, fixed.** The review found it fixed in the current planning files.
- **PR-086, fixed.** The review found it fixed in the current planning files.

## Review 2026-12-25T15:57Z

- Verdict: unsatisfied
- Reviewed: plan.md b467238e67d01526910b13b4a19ff46320a6f078, spec.md 323c8cd3fb5ba9258ce31f26c3b51f8181732b1e, design.md 8aa15fbf6b60213f6b998e50a635bf80fbeb774f, test-plan.md (planned part) d59333dd80124c19c9a50639cee4be6ef47d66ee, testing-review.md f8f2a0364926e3afe4609ab670d5c110170c03ea, agreed-scope.md d96182b5b56e678a97fce028c13e43185f6ed662, research.md 9bdc8ea6d22a3a2b811da4a21858d2e9d91837aa, data-model.md d22e07833f74aca18082aa0768725ba63a5e0cde, quickstart.md bab83635493cff7cb0e964431858f46b8f4f67f1, contracts/command.md e04272fc1bedf608304dad2e2b4b08c9f60617da, contracts/saved-attempt.md 200d254b3589675b83d5ed5e760d6b0e05a6f3c2, contracts/checks.md bec848f1569827113a91d4a4028b834f65ee4a2c, tasks.md 6b7510a61aabbfd6499e1981639d718ce01341d3, delivery.md 553706f6c1d9d9bccc67f598c03ccde9900dbfc8, evidence/result-model/model.py d3c502e243fedafa57815569a5c9698e5194ed5b, evidence/result-model/simulate.py 4f4e8188bcf342cd662cd932b0de3451a6a1ac45, evidence/result-model/output.txt a23e3aeff50c7b45e827cc8f035c83919801b309, docs/architecture/design/1245-checks-read-saved-attempts.md fff2df6d2c816da38cee5d5b9dcc35df29d28139, docs/architecture/chat-approval-starts-scenarios.md cc4681f76feadb4f541912ddbd74be356dce3b5e, docs/architecture/scenario-results-kept-with-state.md 58f7d21f0869eb156d907ceb13109612e2585816, .specify/memory/constitution.md absent, plan-review.plan.md 3d7edf20c7bd5bc2fa9caa64914f65ff6e8d2c22 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 10 · Fixed since the earlier review: 12
- Detail: /home/pfms/wfctl-specs/1245-live-scenarios/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-099, PR-104, PR-105) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-100, PR-101, PR-104, PR-109) |
| Testing adequacy | Outstanding (PR-100 to PR-103, PR-105, PR-106) |
| Security and reliability | Outstanding (PR-024, PR-102, PR-107, PR-108) |

### Findings

- **PR-104, MAJOR, open.** A refused approval excuses work the agent could still have done. The maintainer decides this one.
- **PR-101, MAJOR, open.** TR-117: O46, C39, and C88 keep the exception for refused commands that R10 dropped.
- **PR-099, MINOR, open.** `delivery.md` leaves T095 to T105 out of its waves, and no task names C39 or C67.
- **PR-100, MINOR, open.** TR-116: `objective-used` is marked as reply work even when the agent never read the objective.
- **PR-102, MINOR, open.** TR-118: a branch or tag name that was pushed and then deleted isn't saved.
- **PR-103, MINOR, open.** TR-119: C86 would take longer than its time goal.
- **PR-105, MINOR, open.** C87 and C88 don't say that the runner writes `outcome.json`.
- **PR-106, MINOR, open.** One reason in `plan.md` holds only for C86.
- **PR-107, MINOR, open.** The watcher's real gap is longer than the report says.
- **PR-108, MINOR, open.** Scenario 7 doesn't read a refused attempt to publish.
- **PR-109, MINOR, open.** No saved field says which verdicts a step allows.
- **PR-024, MINOR, open.** Sessions have no time limit. The maintainer accepted this.
- **PR-087, fixed.** The review found it fixed in the current planning files.
- **PR-088, fixed.** The review found it fixed in the current planning files.
- **PR-089, fixed.** The review found it fixed in the current planning files.
- **PR-090, fixed.** The review found it fixed in the current planning files.
- **PR-091, fixed.** The review found it fixed in the current planning files.
- **PR-092, fixed.** The review found it fixed in the current planning files.
- **PR-093, fixed.** The review found it fixed in the current planning files.
- **PR-094, fixed.** The review found it fixed in the current planning files.
- **PR-095, fixed.** The review found it fixed in the current planning files.
- **PR-096, fixed.** The review found it fixed in the current planning files.
- **PR-097, fixed.** The review found it fixed in the current planning files.
- **PR-098, fixed.** The review found it fixed in the current planning files.

## Sign-off 2026-12-25T16:27Z

- Signed off: plan.md a97e3aac2e2c1de50e159d2e48560ca1d86cd38c
- Reason: The maintainer authorized this sign-off on 2026-12-25, for the corrections to this review's findings, and accepted the limited risk of going on without another planning review. The corrections judge whether the agent had the chance to do each piece of missing work, whatever command was refused, and close the privacy and testing gaps.
- Reviewed copy: compared

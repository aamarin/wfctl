# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 6851271371ec522bf1d8bd1815c9489066f51435 | technical strategy |
| spec.md | dfad7fbc1d9e0a6ff5af85106d169846e17e23e2 | requirements |
| design.md | 928a97f41aa46c415e8fd4256f4336336ecebcd9 | design-record index |
| research.md | dd55bb6df32b12ea36309dc3d3966c418d98caf7 | planning evidence |
| data-model.md | f5a1db7ca1a551636add1d12a447136e1f577215 | planning evidence |
| quickstart.md | c41cb65e5718c072666787c542bd687483808ec0 | live check |
| contracts/functions.md | 2896e72b4225411c0e234447354f19bd5a8a73b3 | contract |
| contracts/cli-output.md | 123b4e59ec1e224bf88488af3521e2d0500518cd | contract |
| test-plan.md | a723730ea6b96785c6e2f8e820aed5c37fcd0b61 | test plan |
| testing-review.md | 62d2d584271cc908e993d5f7c1da1e3ffdf3d95b | testing review |
| evidence/plan-review-round-1/dispositions.md | 290e4bb3a97fb1e701e49fa4eab2a899c1f9ba3d | triage of the round 1 findings |
| docs/architecture/state-folder-per-branch.md | b367f21f87f891340d9276ed1f19d0a64254164f | design record |
| docs/architecture/approvals-carry-branch-id.md | 5443123e337d500db8e52a126cb49b3263c2bf48 | design record |
| docs/architecture/approval-mode-is-stored-intent.md | 783f17d504f148787e8acde29d7054971a57350d | design record |
| docs/architecture/design/1212-override-in-project-lookup.md | 07e9249b8e890be393890bbfe7613687d473cb87 | design record |
| docs/architecture/design/1212-approval-readers-take-branch-id.md | 51170f798af21a0de561fc3bc76c13abcdb14410 | design record |
| docs/architecture/pipeline-state-is-one-payload.md | dd5fee97cf3561228d02fe21aa45a9edd7096021 | architecture record |
| docs/architecture/review-round-window.md | 289d7c59e8ba6caecca30db3f1a09892d01a08bb | architecture record |
| docs/architecture/agent-signs-off-at-round-cap.md | 82a27325de11a8d81fc1afc9402a756260d26a89 | architecture record |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | fd4ff698dccb54ba23eb23eb6406709b0ac00b0c | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the change decides which branch an
  approval counts for, and two commands can save one at the same time
- Changed since the earlier report: `plan.md` §Technical Context, §Source Code, §Order of work, and
  §Risks. `research.md`, `data-model.md`, `quickstart.md`, both contracts, `test-plan.md`, and
  `testing-review.md` changed too. Each was read again in full, and the whole plan was reviewed
  against them
- Existing code inspected: the parts that read or write approvals, rounds, and state folders in
  `wfctl/core/_paths.py`, `wfctl/evidence/_mode.py`, `wfctl/evidence/_measure/_collect.py`,
  `wfctl/_review.py`, `wfctl/_review_gate.py`, `wfctl/_evidence.py`, `wfctl/_pipeline.py`,
  `wfctl/_contract.py`, `wfctl/cli.py`, `wfctl/session/_auto_continue.py`,
  `wfctl/session/_issue_check.py`, and `wfctl/session/_restart.py`
- Also read: issue #1212, and the #1207 plan, data model, contracts, and records on its branch at
  8946686e. They aren't in the table because they're outside this feature and this checkout
- Taken as decided by the maintainer: #1207 merges first, and this change doesn't wait for #1182
- Not checked: how #1207's code will look, since its branch holds only records so far. The timing,
  retry, and test failure counts weren't measured again, and no tests were run. One scratch
  repository was used for PR-004
- Reviewers: the lenses above, run in sequence by one agent. The testing review ran first, in its
  own context

## Summary

BLOCKER: 0
MAJOR: 4
MINOR: 5

No BLOCKER findings identified in this review. All 35 findings from round 1 are closed. PR-004 is
closed without a plan change, since its failure can't be reached in normal use.

Nine findings are open. PR-036 to PR-039 are carried from the testing review. PR-040 is the plan's
own MAJOR finding: #1207 saves a second count in the sign-off, and nothing here ties it to the
branch ID.

## Findings

### PR-001: A rename in a shared folder can reset the round count if #1212 merges first

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Risks` item 2: #1207 has to merge first, and this PR doesn't merge until C57 passes on top of it
  - `plan.md §Order of work` steps 10 and 11: the rebase, both sets of round tests, and the live check come before the merge
  - `test-plan.md` C57 covers a rename to another issue's number, and one to `scratch` in the `main` checkout
  - The #1207 design reads earlier names with `WFCTL_STATE_DIR` set too, so C57 can pass once both changes are in
- Finding: In round 1: In a shared folder today, a branch at 4 of 4 stays at the cap whatever it's renamed to. After this change alone, renaming it to another issue's number starts a count that can be 0. Renaming it to `scratch` in the `main` checkout does the same. #1207 fixes both by reading the branch's earlier names, but the plan lets either PR merge first.
- Why it matters: If this PR merges first, the shared folder loses a protection it has today until #1207 merges. The issue rules that out, and no step or test in the plan would show it.
- Suggested response: Fixed by the merge order and C57. PR-040 covers a gap the new order leaves.
- Corroborated by: requirements and traceability, adversarial implementation and verification, security and reliability

### PR-002: The PR waits for #1182, and the plan doesn't say what happens if it stays late

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Order of work` step 8: the marking is written against the code on `main`, and doesn't wait for #1182
  - `plan.md §Order of work` step 3: `wfctl measure` reads the branch's own folder and the old events that name the branch from this step on
  - `plan.md §Risks` item 4: if #1182 merges first, the rebase reruns C20, C21, and C24
- Finding: In round 1: Step 9 and the PR can't finish without step 8, so the whole change waits for #1182. Step 3 also has to edit `_collect.py`, because it removes a function that file imports. The plan doesn't say what `wfctl measure` does with old events between steps 3 and 8.
- Why it matters: The implementer has to choose between holding every approval fix for #1182, leaving out a required behavior, or writing the marking against the current code. Each choice gives a different PR.
- Suggested response: Fixed. PR-042 covers two other files that still give the old order.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-003: The reason an approval doesn't count is missing from the status payload

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `research.md §R9`: the reason goes in the payload as `uncounted_approvals`, and the text output prints it from there
  - `contracts/functions.md §wfctl.evidence` item 3, `data-model.md §Fields that change`, and `contracts/cli-output.md §Sign-off` give the same field, values, and source
  - `test-plan.md` C58 checks it
- Finding: In round 1: R9 has the text output work out a fact the JSON output can't show, which the accepted record rules out. The revocation line already does this, so there's a precedent, but R9 doesn't mention the record.
- Why it matters: An agent reading `wfctl status --json` sees auto-approve as off and can't tell the user why.
- Suggested response: Fixed. PR-041 covers the shipped payload contract.
- Corroborated by: single reviewer (architecture and boundaries)

### PR-004: A failed git read is reported as an earlier branch's approval

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `wfctl/core/_paths.py` `get_repo_root` runs `git rev-parse --show-toplevel` and exits when git fails. `find_repo_root` in `wfctl/session/_restart.py` returns None, and the Stop hook then does nothing
  - In a scratch repository, that command, `git branch --show-current`, and `git config --get` each exited 128 when `.git/config` couldn't be read. The first two also exited 128 when the file had a syntax error
  - `contracts/cli-output.md §Stop hook` and C48 cover a lookup that runs out of time
- Finding: In round 1: None has two meanings, so a git error on the right branch prints that the approval was for an earlier one.
- Why it matters: The approval is correctly left out, but the reason is wrong. The user would turn auto-approve on again instead of fixing git's settings.
- Suggested response: No change is needed, and this review agrees with the triage. wfctl stops before it reads a branch ID, so the wrong reason is never printed. The triage names `resolve_branch` as the place it stops, but that function returns `detached` on a git failure. `get_repo_root`, which runs first, is what stops the command. Only `WFCTL_REPO_ROOT` skips that check, and wfctl then also reads a different state folder unless `WFCTL_BRANCH` is set. The finding is marked fixed because its failure can't be reached in normal use, not because the plan changed.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-005: The lines already printed under auto-approve aren't settled for a reused name

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli-output.md §Auto-approve` gives the full output for a reused name, and leaves out `turned off outside wfctl` and `no grant on record`
  - `data-model.md §States of a saved approval` says an old revocation reason still prints
  - `test-plan.md` C60 checks the two lines
- Finding: In round 1: With an old grant in the folder, the mode reads off and the newest change is a grant. The existing code would then add "turned off outside wfctl", which is false. A `revoked` reason from the deleted branch would also print as if it were about the new one.
- Why it matters: The command would give two reasons that contradict each other.
- Suggested response: Fixed.
- Corroborated by: single reviewer (adversarial implementation and verification)

### PR-006: The PR guard isn't named in the plan or the output contract

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Source Code` lists `_review_gate.py`
  - `contracts/cli-output.md §Commands with the same output and a new answer` item 4 covers the PR guard
  - `research.md §R11` tells the PR guard apart from the worktree guard's write check
- Finding: In round 1: Only the level-3 record and `test-plan.md` C23 say the PR guard loses its refusal. R11 uses "the guard" for a different check.
- Why it matters: A reader who starts from the plan could leave the refusal in place. C23 would catch it, but later.
- Suggested response: Fixed.
- Corroborated by: single reviewer (requirements and traceability)

### PR-007: `wfctl timings` has no rule for old events that name no branch

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R12` and `contracts/cli-output.md §Commands with the same output and a new answer` item 3: unnamed old events stay out of the branch counts, their verify runs still count, and the heading is removed
  - `test-plan.md` C55 checks all three
- Finding: In round 1: The contract covers only old events that name a branch. It doesn't say whether the others still count toward the verify figures, or whether the heading goes away.
- Why it matters: The verify figures could drop after the upgrade with nothing saying why. PR-019 covers the missing test, and this finding covers the missing rule.
- Suggested response: Fixed.
- Corroborated by: single reviewer (adversarial implementation and verification)

### PR-008: Moving the old rounds after a sign-off gives two windows of rounds

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `research.md §R5` now has a Limit paragraph that names this case and says the `_in_window` comment changes
  - `docs/architecture/state-folder-per-branch.md §Accepts` T2 accepts extra rounds when old files are moved or deleted
  - `spec.md §Edge Cases` says the maintainer accepted that the count starts again
- Finding: In round 1: Old rounds can be moved, so a count can now shrink. For example, a sign-off saves 4 old rounds, and the user then moves the files before the next review. The next 4 rounds count as 1 to 4. At 4, the saved count equals the used count, so the window reads 0 and 4 more rounds open.
- Why it matters: The branch gets 8 rounds from one sign-off instead of 4. The record accepts extra rounds when old files are moved (T2), so this is bounded, but the code comment that rules it out becomes wrong.
- Suggested response: Fixed by the Limit paragraph. This review agrees with the triage that the behavior shouldn't change. The record accepts the extra rounds, and every commit still needs a review or a sign-off.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-009: TR-001: the failed sign-off message has no case

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-001`, now fixed
  - `test-plan.md`, about O31 and C40. Fixed by C53, marked `yes`. It asserts exit code 0, the covered commit, the `⚠` line with git's reason, a count that stays at 4 of 4, and a refused `review start` after the next commit, with the variable set and unset. O31 now says "and says so". PR-036 covers a narrower gap in the same case.
- Finding: In round 1: carried from TR-001. The failed sign-off message has no case.
- Why it matters: C40 passes if the sign-off silently opens no rounds, or if it opens them. The user would sign off at the cap and get no reason when the next review is still refused.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-010: TR-002: the sign-off cases can pass without the fix

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-002`, now fixed
  - `test-plan.md`, about C2, C11, C28, and C30. C2, C11, C28, and C30 now put the signed-off commit on the branch being checked, and C2 asserts that the sign-off opens no rounds at the cap.
- Finding: In round 1: carried from TR-002. The sign-off cases can pass without the fix.
- Why it matters: If each branch has its own commits, the other branch's commits stay unreviewed on today's code too. The test then shows nothing about the folders.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-011: TR-003: another refusal can satisfy both cases

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-003`, now fixed
  - `test-plan.md`, about C12 and C35. C12 asserts the old-rounds message and that `wfctl status` doesn't offer the agent's sign-off. C35 gives the branch enough completed and noted rounds that no other check refuses it.
- Finding: In round 1: carried from TR-003. Another refusal can satisfy both cases.
- Why it matters: A branch with no runs has no review notes, so today's code already exits 1 in C12. C35 can exit 1 for the same reason. Neither shows FR-019 or FR-009.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-012: TR-004: the case contradicts FR-010

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-004`, now fixed
  - `test-plan.md`, about C34. C34 now says a sign-off with no ID opens no extra rounds and still covers its commits, on a branch with an ID and on one without.
- Finding: In round 1: carried from TR-004. The case contradicts FR-010.
- Why it matters: A test written from C34 could assert that the sign-off covers no commit, which is the opposite of the requirement.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-013: TR-005: the two sources of old rounds aren't told apart

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-005`, now fixed
  - `test-plan.md`, about O7, C9, C10, and C26. C9 and C10 run with the old rounds in each folder alone and in both with different counts. C10 asserts the path each time.
- Finding: In round 1: carried from TR-005. The two sources of old rounds aren't told apart.
- Why it matters: Code that reads only `rounds/` passes C9 and C10. A folder that holds only old runs would then read as 0 rounds, which is the cap bypass FR-017 rules out.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-014: TR-006: no case compares two different IDs on a reused name

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-006`, now fixed
  - `test-plan.md`, about C32. C32 gives `22-bbb` its own ID before the rename, and checks the sign-off's extra rounds too.
- Finding: In round 1: carried from TR-006. No case compares two different IDs on a reused name.
- Why it matters: Code that checks only whether the branch has an ID passes C31, C32, and C33. A renamed branch with its own ID would then get the old approval.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-015: TR-007: the case doesn't run in both setups

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-007`, now fixed
  - `test-plan.md`, about C33. C33 runs with the variable set and unset.
- Finding: In round 1: carried from TR-007. The case doesn't run in both setups.
- Why it matters: The extra rounds could be shown in one setup only.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-016: TR-008: the malformed file is one wfctl no longer reads

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-008`, now fixed
  - `test-plan.md`, about P10 and C11. Fixed by C54, which P10 now names. It covers a `null`, numeric, and empty `branch_id` in both files, an empty `wfctl-id`, and an invalid `mode.json`. PR-037 covers the file it leaves out.
- Finding: In round 1: carried from TR-008. The malformed file is one wfctl no longer reads.
- Why it matters: The new `branch_id` value is never tested with a wrong type. If the saved value is `null` and the branch has no ID, a plain comparison matches and turns auto-approve on.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-017: TR-009: the sign-off reason in `wfctl status` isn't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-009`, now fixed
  - `test-plan.md`, about O32 and C41. C41 names auto-approve in both commands and the sign-off in `wfctl status`, each with both reasons. C58 checks the same reasons in the JSON output.
- Finding: In round 1: carried from TR-009. The sign-off reason in `wfctl status` isn't shown.
- Why it matters: A test of the auto-approve line alone satisfies C41, so the sign-off line could be missing.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-018: TR-010: the reused tests aren't named

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-010`, now fixed
  - `test-plan.md`, about O17 and C22. C22 lists ten test files and leaves out the tests that set the variable, and all ten exist. PR-039 covers a conflict between that rule and C55.
- Finding: In round 1: carried from TR-010. The reused tests aren't named.
- Why it matters: Nobody can check which tests show FR-024. Completion criterion 1 says no assertion changes in "the tests C22 names", and C22 names none.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-019: TR-011: two callers that change have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-011`, now fixed
  - `test-plan.md`, about Obligations. Fixed by O42 with C55 for `wfctl timings`, and O43 with C56 for the worktree guard. Both tests they change exist.
- Finding: In round 1: carried from TR-011. Two callers that change have no obligation.
- Why it matters: `wfctl timings` could drop or double-count old events. The guard could refuse a handoff into another branch's folder, or allow a write to old state. `test_the_hook_honours_the_state_dir_override` asserts today's rule, so it has to change with no case saying to what.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-020: TR-012: the walkthrough doesn't check that each instruction is there

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-012`, now fixed
  - `test-plan.md`, about O34 and C43. C43 checks every FR-025 instruction in the release note and in `docs/reference.md`, then follows them in both setups.
- Finding: In round 1: carried from TR-012. The walkthrough doesn't check that each instruction is there.
- Why it matters: A release note that leaves out verifying again passes C43. So does a `docs/reference.md` that still says every branch writes to one event log.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-021: TR-013: two of the three skill files aren't exercised

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-013`, now fixed
  - `test-plan.md`, about O35 and C45. C45 follows the changed step in all three files.
- Finding: In round 1: carried from TR-013. Two of the three skill files aren't exercised.
- Why it matters: The changed instructions in the other two files could be wrong, since C44 checks only that old text is gone.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-022: TR-014: the case expects two settings where the design keeps one

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-014`, now fixed
  - `test-plan.md`, about O28 and C36. C36 now turns auto-approve on in one `app` and checks that it reads as off in the other.
- Finding: In round 1: carried from TR-014. The case expects two settings where the design keeps one.
- Why it matters: If a test turns the mode on in both, the second approval replaces the first, and correct code fails.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-023: TR-015: the two kinds of old folder aren't both covered

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-015`, now fixed
  - `test-plan.md`, about O8, O13, and O23. C11 and C16 run on a folder whose events all name `11-aaa` and on one whose events name both branches. C9's rounds name no branch, so it doesn't need both.
- Finding: In round 1: carried from TR-015. The two kinds of old folder aren't both covered.
- Why it matters: Code could treat an old folder whose events all name one branch as that branch's own, and no case would catch it. The record says the old state counts for no branch even if only one branch used the folder.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-024: TR-016: the case passes today and leaves out the refusal

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-016`, now fixed
  - `test-plan.md`, about O39 and C50. C50 asserts that `auto-approve on` exits 1 for a missing branch and on a detached `HEAD`, and that a sign-off there covers its commits and opens no rounds.
- Finding: In round 1: carried from TR-016. The case passes today and leaves out the refusal.
- Why it matters: The test can't fail on an assertion before the change, which the testing policy asks for. The refusal R4 describes isn't shown.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-025: TR-017: the unchanged-files case leaves out commands that write

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-017`, now fixed
  - `test-plan.md`, about O13 and C16. C16 now runs both sign-offs, `auto-approve on` and `off`, `wfctl timings`, and the worktree removal hook.
- Finding: In round 1: carried from TR-017. The unchanged-files case leaves out commands that write.
- Why it matters: `wfctl auto-approve on`, `wfctl auto-approve off`, and both sign-offs write `mode.json` and the files in `reviews/`, which are the old files most at risk. The worktree removal hook writes there too.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-026: TR-018: the old state line is checked loosely

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-018`, now fixed
  - `test-plan.md`, about C17 and C18. C17 asserts both lines and runs once for each R7 name. C18's folder holds a `.git` folder and a project folder.
- Finding: In round 1: carried from TR-018. The old state line is checked loosely.
- Why it matters: The line could leave out that it grants nothing, or miss a folder that holds only `rounds/`.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-027: TR-019: the expected count isn't stated

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-019`, now fixed
  - `test-plan.md`, about C26. C26 states that the largest count applies, and makes each source the largest once.
- Finding: In round 1: carried from TR-019. The expected count isn't stated.
- Why it matters: Both commands could agree on the wrong number.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-028: TR-020: the case doesn't say which git call hangs

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-020`, now fixed
  - `test-plan.md`, about C48. C48 says only the `git config` lookup hangs.
- Finding: In round 1: carried from TR-020. The case doesn't say which git call hangs.
- Why it matters: A fake `git` that always hangs would stop the hook before it reaches the ID lookup.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-029: TR-021: the race may not happen in the test

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-021`, now fixed
  - `test-plan.md`, about C47. C47 pauses the first command between its read and its save.
- Finding: In round 1: carried from TR-021. The race may not happen in the test.
- Why it matters: Two processes started together usually don't overlap there, so the test can pass with the lock missing.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-030: TR-022: the second scan is tested in one direction

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-022`, now fixed
  - `test-plan.md`, about O4 and C5. C5 covers a stop and a start on `22-bbb`, and names the notice. O4 covers both scans.
- Finding: In round 1: carried from TR-022. The second scan is tested in one direction.
- Why it matters: The `start` half of the scan has no case. O4 also describes only the pane, while this scan decides the notice.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-031: TR-023: three references go one way

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-023`, now fixed
  - `test-plan.md`, about O23. C6, C9, and C11 now name O23. Every reference between an obligation and a case goes both ways.
- Finding: In round 1: carried from TR-023. Three references go one way.
- Why it matters: A reader who starts from the case doesn't see that it also shows O23.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-032: TR-024: existing tests already show both in the default setup

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-024`, now fixed
  - `test-plan.md`, about C7 and C13. C7 is now the existing test, and C13 runs in a shared folder and names the test for the default setup.
- Finding: In round 1: carried from TR-024. Existing tests already show both in the default setup.
- Why it matters: The new tests would repeat them, and C13 doesn't say which setup it runs in.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-033: TR-025: the text check isn't in the row

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-025`, now fixed
  - `test-plan.md`, about P1. Fixed by removing C44, so the plan has no text check that could miss a wording. The planning session turned down a test that lists every mention, and its reason holds: only three shipped files mention the variable, on this branch and on `main`, and all three change. C45 checks every shipped skill and command file by reading them.
- Finding: In round 1: carried from TR-025. The text check isn't in the row.
- Why it matters: A search for one phrase would miss another file's wording.
- Suggested response: Fixed, since C44 is gone and the row no longer has a text check to name. This review agrees with the triage that a test listing every mention isn't needed. Three shipped files under `wfctl/agents/` name the variable, `research.md §R10` changes all three, and C45 reads every shipped skill and command file.
- Corroborated by: testing review

### PR-034: TR-026: the criteria leave out required checks

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-026`, now fixed
  - `test-plan.md`, about Completion criteria. Criterion 2 now asks for `uv run wfctl verify` and the results of C43, C45, and C49.
- Finding: In round 1: carried from TR-026. The criteria leave out required checks.
- Why it matters: The change could read as done without the results of C43, C45, and C49, or a passing verify.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-035: TR-027: two answers point at entries that aren't there

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-027`, now fixed
  - `test-plan.md`, about Escalations. E1 and E2 are back under `Escalations`.
- Finding: In round 1: carried from TR-027. Two answers point at entries that aren't there.
- Why it matters: A reader can't see which question each answer closes.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-036: TR-028: a sign-off that fails partway can report the wrong result

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-028`, about O31 and C53
  - `test-plan.md` § Cases C53 says "If `sign-off.json` can't be written, the command exits 1 and covers nothing." Neither C53 nor `contracts/cli-output.md` § Sign-off asks the command to say what failed. The `sign_off` function in `wfctl/_review.py` also makes two writes. It saves `sign-off.json`, then appends the `review-sign-off` event. `review_sign_off_cmd` in `wfctl/cli.py` catches an error from neither one. The maintainer asked for tests that show sign-off reports accurately what succeeded and what failed.
- Finding: Carried from TR-028 in the testing review. C53 doesn't ask for a message when the sign-off can't be saved, and no case covers a sign-off that is saved while its event isn't.
- Why it matters: A Python traceback exits 1 and covers nothing, so it passes C53 without telling the user that the sign-off wasn't saved. If only the event can't be written, the command also exits 1, but `sign-off.json` is already saved. The commits are covered, and with an ID the extra rounds are open, while the user sees only a failure.
- Suggested response: Have C53 assert a `✗` line saying the sign-off wasn't saved and why. Add a run where `sign-off.json` is written and `events.jsonl` can't be, and assert that the output matches what `wfctl status` and `review start` then do.
- Corroborated by: testing review

### PR-037: TR-029: an invalid `sign-off.json` has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-029`, about O26, O32, and C54
  - `test-plan.md` § Cases C54 covers "a `mode.json` that isn't valid JSON" and no invalid `sign-off.json`. `spec.md` § Edge Cases says "If an old approval file isn't valid, wfctl treats it as no approval and doesn't crash." `contracts/functions.md` adds `uncounted_window`, which reads that file for `build_report`. Currently, `latest_sign_off` raises `ReviewError` on a file it can't parse, and `wfctl status` survives only because `pending_at_head` catches it.
- Finding: Carried from TR-029 in the testing review. The new read of `sign-off.json` in the status payload isn't tested with a file wfctl can't parse.
- Why it matters: The new read is outside that `except`. An invalid `sign-off.json` could crash every command that builds the report, such as `status`, `start`, `resume`, and `end`, and every case would still pass.
- Suggested response: Add a `sign-off.json` that isn't valid JSON to C54. Assert that `wfctl status` and `wfctl start` don't crash and that no extra rounds open.
- Corroborated by: testing review

### PR-038: TR-030: no case checks which branch `sign-off --branch` uses

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-030`, about O25, O31, and C40
  - `test-plan.md` § Cases has one case for a sign-off of a branch that isn't checked out. C40 covers "a release branch's sign-off" only "when no ID can be saved". `docs/architecture/design/1212-approval-readers-take-branch-id.md` § Considered names the risk: "some callers ask about another branch, such as a sign-off with `--branch`, so the reader would look up the wrong one". FR-006 ties the extra rounds to the branch they were given to.
- Finding: Carried from TR-030 in the testing review. The test plan covers `sign-off --branch` only when no ID can be saved, so nothing shows that it saves the named branch's ID.
- Why it matters: If `wfctl review sign-off --branch 11-aaa` runs from `main` and saves `main`'s ID, every case still passes. The user approves more rounds for `11-aaa`, the branch stays at the cap, and `wfctl status` wrongly says the sign-off was for an earlier branch.
- Suggested response: Add a case that signs off on `11-aaa` at the cap with `--branch` from the `main` checkout. Assert that the extra rounds open on `11-aaa`, the saved ID is that branch's, and `main` gets no ID.
- Corroborated by: testing review

### PR-039: TR-031: C22 and C55 disagree about one test file

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-031`, about C22, C55, and completion criterion 1
  - `test-plan.md` § Cases C22 lists `tests/test_timings.py`, "leaving out each test that sets `WFCTL_STATE_DIR`", and criterion 1 says "no assertion changes in the tests C22 names". C55 changes `test_a_pinned_log_counts_each_branchs_span_and_verify_under_that_branch` in that file. That test passes `pinned=True` and never sets the variable, and so does `test_a_pinned_state_folder_is_one_log_split_by_each_events_branch`.
- Finding: Carried from TR-031 in the testing review. C22 keeps two tests that C55 and the new folder layout have to change.
- Why it matters: C22's rule keeps both tests, so C55 and criterion 1 can't both hold. Whoever sorts the failures has no rule for the second test.
- Suggested response: Have C22 also leave out the tests that pass `pinned=True`, and say what happens to the second one.
- Corroborated by: testing review

### PR-040: A sign-off with no branch ID can still open rounds through #1207's field

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `spec.md` FR-007 and FR-011: an approval with no branch ID doesn't count, and a sign-off whose ID can't be saved opens no extra rounds
  - `data-model.md §Rules` 4 ignores only "the count the latest sign-off saved", and `contracts/functions.md §wfctl._review` item 1 withholds only those counts
  - `data-model.md §Fields that change`: "#1207 adds its own field to `sign-off.json`, and both fields stay"
  - The #1207 data model, on its branch at 8946686e, adds two fields to `sign-off.json`. One is `earlier`, the runs each group had under the branch's earlier names. A group's used rounds include those runs "minus the largest number recorded for that name and group"
  - `plan.md §Order of work` step 10: rebase on #1207 and run both sets of round tests. C53 doesn't rename the branch, and C57 doesn't sign off
- Finding: #1207 merges first, so this change has to apply the ID check to `earlier` as well, and no artifact says so. For example, `11-aaa` uses 4 of 4 rounds and is renamed to `22-ccc`, which #1207 keeps at 4 of 4. The user signs off, and the ID can't be saved. The sign-off still records `earlier` as 4, so the count becomes 4 minus 4, and 4 more rounds open.
- Why it matters: The command says that no more rounds are open, and the next `review start` runs anyway. The same happens with a sign-off saved between the two merges, since it has `earlier` and no ID. Every planned test passes in both cases.
- Suggested response: Say in `data-model.md` rule 4 and the functions contract that `earlier` counts only when the sign-off's ID matches. Add a case that renames a branch at the cap, signs off with no ID, and checks that the next start is refused.
- Corroborated by: architecture and boundaries, adversarial implementation and verification, security and reliability

### PR-041: Regenerating the payload contract leaves out the new entry fields

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Order of work` step 6: run `wfctl contract regenerate`, since the payload gains a field
  - `wfctl/_contract.py` `fixture_states` builds the states the command records, and none has a saved approval that doesn't count
  - `wfctl/contracts/status-payload.json` lists entry fields for other arrays, such as `warnings[].reason`
- Finding: With an empty list in every state, the command records `uncounted_approvals` as an array and nothing about `approval` or `reason`.
- Why it matters: The shipped contract wouldn't describe the entries, and the test that compares it with the payload couldn't catch a later rename of either field. C58 checks the values but not the contract.
- Suggested response: Add to step 6 that one fixture state holds an approval with no ID, such as a `mode.json` from an older wfctl.
- Corroborated by: single reviewer (architecture and boundaries)

### PR-042: The spec and `design.md` still give the old merge order

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §Assumptions`: the uncertain marking "is written after #1199 and #1182"
  - `design.md §MVP Scope`: the marking is "rebased on #1199 and #1182", and §Boundaries and Ownership item 4 says "Whichever PR merges second rebases"
  - `plan.md §Order of work` step 8 and `research.md §R13`: the marking doesn't wait for #1182, and #1207 merges first
- Finding: The maintainer's two decisions reached `plan.md` and `research.md`, but not the spec or `design.md`.
- Why it matters: Whoever writes the tasks from the spec would make the marking wait for #1182, or treat #1207 as optional.
- Suggested response: Update the sentences in `spec.md` and `design.md` to match `research.md §R13`.
- Corroborated by: single reviewer (requirements and traceability)

### PR-043: No step adds the limit on sign-offs to `review-round-window.md`

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/approvals-carry-branch-id.md §Consequences`: `review-round-window.md` says a sign-off gives every group the cap's number of rounds again, and "the line pointing here is added after #1207 merges"
  - The version of `review-round-window.md` on the #1207 branch doesn't have that line
  - `plan.md §Order of work` steps 10 and 11 cover the rebase, the tests, and the live check, and `plan.md §Source Code` lists no record
- Finding: #1207 now merges first, so the line is due in this PR, and no step adds it.
- Why it matters: Two accepted records would disagree about which branch gets the rounds. The line also changes an accepted record, so the maintainer has to accept it again before the PR opens, and the plan doesn't allow for that stop.
- Suggested response: Add it to step 10, with the maintainer's acceptance, and list the record in §Source Code.
- Corroborated by: single reviewer (architecture and boundaries)

### PR-044: The contract can't keep status from offering the agent's sign-off when another group has rounds left

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/functions.md §wfctl._review`: `agent_may_sign` takes the cap for the old rounds check, and `agent_sign_off_open` doesn't
  - `wfctl/_evidence.py` `review`: while another group has rounds left, status names `wfctl review agent-sign-off` whenever `agent_sign_off_open` holds
  - `test-plan.md` C12: with 4 old rounds, `wfctl status` doesn't offer the agent's sign-off
- Finding: If the old folder holds 4 code rounds and no security rounds, security still has rounds left. Status then reads `agent_sign_off_open`, which knows nothing about old rounds, and says the agent can sign off at the end.
- Why it matters: An unattended run would use security rounds on the way to a sign-off that wfctl refuses. Code written to the contract also fails C12 on that folder.
- Suggested response: Say where `pending_at_head` applies `old_rounds_reach_cap`, such as beside its check for a blocker in a capped group. Say in C12 which groups have old rounds.
- Corroborated by: single reviewer (adversarial implementation and verification)

## Requirement-to-plan trace

Plan locations are in `plan.md` unless another file is named.

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | §Order of work step 3; data-model.md §Folders | covered |
| FR-002 | steps 3 and 5 | covered |
| FR-003 | step 3 | covered |
| FR-004 | step 3 | covered |
| FR-005 | step 3; `_review_gate.py` in §Source Code | covered |
| FR-006 | step 5; data-model.md §Rules 1 | PR-038, PR-040 |
| FR-007 | step 5; data-model.md §Rules 1 | PR-037, PR-040 |
| FR-008 | step 5 | covered |
| FR-009 | step 5; contracts/functions.md §wfctl._review 4 | covered |
| FR-010 | step 5; data-model.md §Rules 2 | covered |
| FR-011 | step 5; research.md §R2 and §R4 | PR-036, PR-040 |
| FR-012 | step 6; research.md §R9 | covered; PR-037, PR-041 |
| FR-013 | steps 3 and 10; §Risks 2 | covered; PR-040 |
| FR-014 | step 3 | covered |
| FR-015 | step 3; level-3 record, `_rounds_used` | covered |
| FR-016 | step 3 | covered |
| FR-017 | steps 3 and 4; data-model.md §Rules 3 | covered |
| FR-018 | §Technical Context, Constraints | covered |
| FR-019 | research.md §R6; data-model.md §Rules 6 | covered; PR-044 |
| FR-020 | step 4; research.md §R7 | covered |
| FR-021 | data-model.md §Rules 5 | covered |
| FR-022 | step 8; research.md §R8 | covered; PR-042 |
| FR-023 | step 3 | covered |
| FR-024 | step 3; `test-plan.md` C22 | covered; PR-039 |
| FR-025 | step 7 | covered |
| SC-001 | step 11; quickstart.md §Two branches stay apart | covered |
| SC-002 | step 5; quickstart.md §A reused name gets no approvals | covered |
| SC-003 | steps 3 and 10 | covered |
| SC-004 | quickstart.md §Upgrading | covered |
| SC-005 | step 5 | covered |

## Assumptions challenged

- `plan.md §Risks` item 2 relies on #1207 reading the branch's earlier names. Its plan says it
  does this with `WFCTL_STATE_DIR` set too. It also accepts two limits, a removed reflog and a new
  branch on the same commits under another issue's number. C57 tests a rename, so it doesn't
  depend on either one.
- `plan.md §Risks` item 3 says #1207 leaves `_rounds_used` and the folder lookups alone. Its plan
  agrees. It does change the window count built on top of them, which is where PR-040 applies.
- `plan.md §Risks` item 1 relies on sorting 388 failing tests. C22 now names the files that
  must not change, and PR-039 covers the one conflict in that list.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The branch folders and the round lookup change in one commit, so no commit resets a renamed
  branch's count on the same issue.
- The branch ID is a required argument, so mypy reports a caller that leaves it out.
- The reason an approval doesn't count comes from one payload, so the text and JSON outputs agree.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

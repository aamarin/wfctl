# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | fd4ff698dccb54ba23eb23eb6406709b0ac00b0c | technical strategy |
| spec.md | dfad7fbc1d9e0a6ff5af85106d169846e17e23e2 | requirements |
| design.md | 928a97f41aa46c415e8fd4256f4336336ecebcd9 | design-record index |
| research.md | fae7e915339bf7b14e2ccf5c4d12c968ac8cf389 | planning evidence |
| data-model.md | afa96278259534a3d89b738b75ccfe3948d27bcf | planning evidence |
| quickstart.md | fe1080314636c27819c3d4c99e0eee8eb4bcb99d | live check |
| contracts/functions.md | 842e62f54f29e9517dc7aec550762f685ab0c72a | contract |
| contracts/cli-output.md | 3a66081985587cc3b82ab5c38f20b7efe10a3cb2 | contract |
| test-plan.md | 37cfa5a482b50646c9fb33bd6139704513c69524 | test plan |
| testing-review.md | f1204d84e201c9b0b32d8dc3ee426c972beadf0a | testing review |
| docs/architecture/state-folder-per-branch.md | b367f21f87f891340d9276ed1f19d0a64254164f | design record |
| docs/architecture/approvals-carry-branch-id.md | 5443123e337d500db8e52a126cb49b3263c2bf48 | design record |
| docs/architecture/approval-mode-is-stored-intent.md | 783f17d504f148787e8acde29d7054971a57350d | design record |
| docs/architecture/design/1212-override-in-project-lookup.md | 07e9249b8e890be393890bbfe7613687d473cb87 | design record |
| docs/architecture/design/1212-approval-readers-take-branch-id.md | 51170f798af21a0de561fc3bc76c13abcdb14410 | design record |
| docs/architecture/pipeline-state-is-one-payload.md | dd5fee97cf3561228d02fe21aa45a9edd7096021 | architecture record |
| docs/architecture/review-round-window.md | 289d7c59e8ba6caecca30db3f1a09892d01a08bb | architecture record |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Full review: no earlier report
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the change decides which branch an
  approval counts for, and two commands can save one at the same time
- Existing code inspected: the parts of these files that read or write branch
  state: `wfctl/core/_paths.py`, `wfctl/evidence/_mode.py`,
  `wfctl/evidence/_timings.py`, `wfctl/evidence/_measure/`, `wfctl/_review.py`,
  `wfctl/_review_gate.py`, `wfctl/_pipeline.py`, `wfctl/cli.py`,
  `wfctl/guard/_hook.py`, `wfctl/session/_auto_continue.py`,
  `wfctl/session/_issue_check.py`, and `wfctl/session/_state_store.py`
- Also read: issue #1212, the other accepted records as `wfctl arch context`
  prints them, and the #1207 design records on its branch
- Not checked: the timing, retry, and test failure counts in `research.md` and the
  level-3 records. This review ran no tests and repeated no measurement
- Reviewers: the lenses above, run in sequence by one agent. The testing review ran
  first, in its own context

## Summary

BLOCKER: 1
MAJOR: 18
MINOR: 16

The one BLOCKER is PR-009, carried from the testing review: no test shows that a
sign-off says it opened no extra rounds. The plan's own two MAJOR findings are about
other work it depends on. It gives no merge order with #1207 (PR-001), and it doesn't
say what happens if #1182 stays late (PR-002). PR-009 to PR-035 are the testing
review's 27 open findings.

## Findings

### PR-001: A rename in a shared folder can reset the round count if #1212 merges first

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Risks` item 2: "Whichever PR merges second reruns both sets of round tests", with no merge order
  - `data-model.md §Folders`: rounds move from the top of the folder to `.issues/<key>/rounds/<group>/`
  - `wfctl/core/_paths.py` `resolve_round_dir`: with the variable set, every branch name currently reads one tally
  - `wfctl/session/_issue_check.py` `names_no_issue`: returns False in the `main` checkout and in a repository with no tracker, so a name with no issue isn't refused there
  - Issue #1212 §Scope: "Neither PR can merge in a state that permits a review-cap bypass"
- Finding: In a shared folder today, a branch at 4 of 4 stays at the cap whatever it's renamed to. After this change alone, renaming it to another issue's number starts a count that can be 0. Renaming it to `scratch` in the `main` checkout does the same. #1207 fixes both by reading the branch's earlier names, but the plan lets either PR merge first.
- Why it matters: If this PR merges first, the shared folder loses a protection it has today until #1207 merges. The issue rules that out, and no step or test in the plan would show it.
- Suggested response: State the merge order, such as #1207 first. If #1212 may go first, have the maintainer accept the gap and record it in `spec.md §Edge Cases`.
- Corroborated by: requirements and traceability, adversarial implementation and verification, security and reliability

### PR-002: The PR waits for #1182, and the plan doesn't say what happens if it stays late

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §Risks` item 3: "Only step 8 depends on it, so the other steps don't wait"
  - `plan.md §Order of work` step 8 adds the uncertain marking "once #1182 merges", and step 9 runs the live check and the full verify after it
  - `design.md §MVP Scope`: everything is in one PR, and the uncertain marking comes last
  - `spec.md` FR-022 is a MUST
  - `contracts/functions.md §wfctl.core` item 5 removes `state_dir_pinned`, which `wfctl/evidence/_measure/_collect.py` imports. #1182 is open with no PR (checked 2026-12-15)
- Finding: Step 9 and the PR can't finish without step 8, so the whole change waits for #1182. Step 3 also has to edit `_collect.py`, because it removes a function that file imports. The plan doesn't say what `wfctl measure` does with old events between steps 3 and 8.
- Why it matters: The implementer has to choose between holding every approval fix for #1182, leaving out a required behavior, or writing the marking against the current code. Each choice gives a different PR.
- Suggested response: Choose the fallback now. For example, write step 8 against the current code if #1182 hasn't merged when step 7 is done, and move reading the old events that name the branch (FR-023) into step 3.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-003: The reason an approval doesn't count is missing from the status payload

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `research.md §R9`: "It's a line in the text output. The JSON payload doesn't change"
  - `docs/architecture/pipeline-state-is-one-payload.md §Decision`: "neither computes anything the other cannot see"
  - `wfctl/cli.py` `status_cmd` already reads the revocation reason outside the payload
- Finding: R9 has the text output work out a fact the JSON output can't show, which the accepted record rules out. The revocation line already does this, so there's a precedent, but R9 doesn't mention the record.
- Why it matters: An agent reading `wfctl status --json` sees auto-approve as off and can't tell the user why.
- Suggested response: Add the reason to `PipelineReport` and the payload, or say in R9 why this line follows the revocation line instead of the record.
- Corroborated by: single reviewer (architecture and boundaries)

### PR-004: A failed git read is reported as an earlier branch's approval

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `contracts/functions.md §wfctl.core` item 3: `branch_id` "returns None when there's no ID or git fails"
  - `data-model.md §States of a saved approval`: a saved ID with no branch ID reads as "It belongs to an earlier branch with this name"
  - `spec.md` FR-012: the commands say why a saved approval doesn't count
- Finding: None has two meanings, so a git error on the right branch prints that the approval was for an earlier one.
- Why it matters: The approval is correctly left out, but the reason is wrong. The user would turn auto-approve on again instead of fixing git's settings.
- Suggested response: Have `branch_id` tell a missing ID from a git failure, and add a line for the failure to `contracts/cli-output.md`.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-005: The lines already printed under auto-approve aren't settled for a reused name

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/cli-output.md §Auto-approve` gives the new line and the line after it only
  - `wfctl/cli.py` `_show_auto_approve`: prints "turned off outside wfctl" when the mode reads off and the newest change turned it on
  - `data-model.md §States of a saved approval` has no row for a mode file holding a `revoked` reason
- Finding: With an old grant in the folder, the mode reads off and the newest change is a grant. The existing code would then add "turned off outside wfctl", which is false. A `revoked` reason from the deleted branch would also print as if it were about the new one.
- Why it matters: The command would give two reasons that contradict each other.
- Suggested response: Show the full output for both cases in `contracts/cli-output.md`, and say whether an old revocation prints.
- Corroborated by: single reviewer (adversarial implementation and verification)

### PR-006: The PR guard isn't named in the plan or the output contract

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md` FR-005: the PR guard uses the named branch's folder when the variable is set
  - `wfctl/_review_gate.py`: refuses another branch when `WFCTL_STATE_DIR` is set
  - `plan.md §Source Code` leaves out `_review_gate.py`, and `contracts/cli-output.md §Commands with the same output and a new answer` leaves out the guard
  - `research.md §R11`: "The guard needs no change", meaning the worktree guard's write check
- Finding: Only the level-3 record and `test-plan.md` C23 say the PR guard loses its refusal. R11 uses "the guard" for a different check.
- Why it matters: A reader who starts from the plan could leave the refusal in place. C23 would catch it, but later.
- Suggested response: Add `_review_gate.py` to the source tree and the guard to the contract's list, and have R11 say "the worktree guard's write check".
- Corroborated by: single reviewer (requirements and traceability)

### PR-007: `wfctl timings` has no rule for old events that name no branch

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/cli-output.md §Commands with the same output and a new answer` item 3: the old log's events go to "the branches they name"
  - `wfctl/evidence/_timings.py` `compute_summary`: an event with no branch stays out of the branch counts, "while its verify runs still count toward the verify figures"
  - `wfctl/evidence/_timings.py` `render_summary`: the heading says "one state folder for every branch"
- Finding: The contract covers only old events that name a branch. It doesn't say whether the others still count toward the verify figures, or whether the heading goes away.
- Why it matters: The verify figures could drop after the upgrade with nothing saying why. PR-019 covers the missing test, and this finding covers the missing rule.
- Suggested response: Say that old events with no branch keep counting toward the verify figures, and that the heading is removed.
- Corroborated by: single reviewer (adversarial implementation and verification)

### PR-008: Moving the old rounds after a sign-off gives two windows of rounds

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `research.md §R5`: a sign-off saves a count that includes the old rounds
  - `docs/architecture/state-folder-per-branch.md §Consequences`: the user signs off, or moves the old files out
  - `wfctl/_review.py` `_in_window`: a saved count above the used count returns the full count, since "both counts only grow"
- Finding: Old rounds can be moved, so a count can now shrink. For example, a sign-off saves 4 old rounds, and the user then moves the files before the next review. The next 4 rounds count as 1 to 4. At 4, the saved count equals the used count, so the window reads 0 and 4 more rounds open.
- Why it matters: The branch gets 8 rounds from one sign-off instead of 4. The record accepts extra rounds when old files are moved (T2), so this is bounded, but the code comment that rules it out becomes wrong.
- Suggested response: Name this case under T2's limit in `spec.md §Edge Cases`, and correct the `_in_window` comment.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-009: TR-001: the failed sign-off message has no case

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-001`, about O31 and C40
  - `test-plan.md` § Cases C40 says "a release branch's sign-off covers its commits when no ID can be saved", and leaves `Fails before` blank. `spec.md` FR-011 says "A sign-off MUST open no extra rounds and say so", and `contracts/cli-output.md` § Sign-off gives the `⚠` line and exit code 0.
- Finding: Carried from TR-001 in the testing review. the failed sign-off message has no case.
- Why it matters: C40 passes if the sign-off silently opens no rounds, or if it opens them. The user would sign off at the cap and get no reason when the next review is still refused.
- Suggested response: Add a case marked `yes` where the ID can't be saved at the cap. It asserts exit code 0, the `⚠` line with its reason, and that the next `review start` is still refused. Add "and says so" to O31.
- Corroborated by: testing review

### PR-010: TR-002: the sign-off cases can pass without the fix

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-002`, about C2, C11, C28, and C30
  - `test-plan.md` § Cases C2 says "a sign-off on `11-aaa` leaves every commit on `22-bbb` unreviewed", marked `yes`, and doesn't say the branches share a commit. C3 does say it. A sign-off covers only the commits under the one it names, as `unreviewed` in `wfctl/_review.py` works today. `state-folder-per-branch.md` E2 is `wfctl review start code on 22-bbb after a sign-off on 11-aaa`.
- Finding: Carried from TR-002 in the testing review. the sign-off cases can pass without the fix.
- Why it matters: If each branch has its own commits, the other branch's commits stay unreviewed on today's code too. The test then shows nothing about the folders.
- Suggested response: In C2, C11, C28, and C30, put the signed-off commit on the branch being checked. Have C2 also assert that the sign-off on `11-aaa` opens no rounds for `22-bbb` at the cap.
- Corroborated by: testing review

### PR-011: TR-003: another refusal can satisfy both cases

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-003`, about C12 and C35
  - `test-plan.md` § Cases C12 says "`agent-sign-off` on a branch with no runs refuses when 4 old rounds reached the cap", and C35 says it "refuses, with the old grant in the event log". Both are marked `yes`. The command already refuses a branch whose review notes hold fewer rounds than the cap (`agent_sign_off_counts`, the shortfall check in `wfctl/cli.py`).
- Finding: Carried from TR-003 in the testing review. another refusal can satisfy both cases.
- Why it matters: A branch with no runs has no review notes, so today's code already exits 1 in C12. C35 can exit 1 for the same reason. Neither shows FR-019 or FR-009.
- Suggested response: Have C12 assert the message in `contracts/cli-output.md` § Agent's sign-off, and that `wfctl status` doesn't offer the agent's sign-off. Have C35 give the new branch enough completed and noted rounds that only the grant's ID can refuse it, or assert the auto-approve reason.
- Corroborated by: testing review

### PR-012: TR-004: the case contradicts FR-010

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-004`, about C34
  - `test-plan.md` § Cases C34 says "a `mode.json` and a `sign-off.json` with no ID count for nothing". `spec.md` FR-010 says "A sign-off in the branch's own folder MUST cover its commits, with or without a branch ID".
- Finding: Carried from TR-004 in the testing review. the case contradicts FR-010.
- Why it matters: A test written from C34 could assert that the sign-off covers no commit, which is the opposite of the requirement.
- Suggested response: Reword C34 so the sign-off with no ID opens no extra rounds and still covers its commits. Run it on a branch with an ID and on one without, since neither may match.
- Corroborated by: testing review

### PR-013: TR-005: the two sources of old rounds aren't told apart

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-005`, about O7, C9, C10, and C26
  - `test-plan.md` § Cases C9 says "old rounds of 0, 3, 4, and 5 at the top of the folder" and doesn't say where they're saved. `data-model.md` rule 3 says "Old rounds are the larger of the old tally and the old runs", and `contracts/cli-output.md` says the path is `<folder>/reviews/code/runs` when that folder holds the larger count.
- Finding: Carried from TR-005 in the testing review. the two sources of old rounds aren't told apart.
- Why it matters: Code that reads only `rounds/` passes C9 and C10. A folder that holds only old runs would then read as 0 rounds, which is the cap bypass FR-017 rules out.
- Suggested response: Run C9 and C10 with the old rounds only in `rounds/code`, only in `reviews/code/runs`, and in both with different counts. Assert the count and the path each time.
- Corroborated by: testing review

### PR-014: TR-006: no case compares two different IDs on a reused name

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-006`, about C32
  - `test-plan.md` § Cases C32 says "`22-bbb` renamed to the deleted `11-aaa` reads auto-approve as off" and doesn't give `22-bbb` an ID. The new branches in C31 and C33 have none. `data-model.md` lists "Different, or none" for the branch's ID.
- Finding: Carried from TR-006 in the testing review. no case compares two different IDs on a reused name.
- Why it matters: Code that checks only whether the branch has an ID passes C31, C32, and C33. A renamed branch with its own ID would then get the old approval.
- Suggested response: Give `22-bbb` its own approval, and so its own ID, before the rename in C32. Assert the same for the extra rounds of the deleted branch's sign-off.
- Corroborated by: testing review

### PR-015: TR-007: the case doesn't run in both setups

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-007`, about C33
  - `test-plan.md` § Cases C33 doesn't say whether the variable is set, while C31 says "with the variable set and unset". Issue #1212 says the new branch gets neither "in the default setup and a shared folder", "Verified by a test for each", and SC-002 says the same.
- Finding: Carried from TR-007 in the testing review. the case doesn't run in both setups.
- Why it matters: The extra rounds could be shown in one setup only.
- Suggested response: Run C33 with the variable set and unset.
- Corroborated by: testing review

### PR-016: TR-008: the malformed file is one wfctl no longer reads

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-008`, about P10 and C11
  - `test-plan.md` § Failure families P10 reads "C11, extended with an old `mode.json` that isn't valid JSON", and C11's file sits at the top of the folder. After the change, no approval reader opens that file. `spec.md` § Edge Cases says "If an old approval file isn't valid, wfctl treats it as no approval and doesn't crash".
- Finding: Carried from TR-008 in the testing review. the malformed file is one wfctl no longer reads.
- Why it matters: The new `branch_id` value is never tested with a wrong type. If the saved value is `null` and the branch has no ID, a plain comparison matches and turns auto-approve on.
- Suggested response: Add a case with a `branch_id` of `null`, a number, and an empty string in the branch's own `mode.json` and `sign-off.json`, and with an empty `wfctl-id` in git's settings. Assert that none of them counts and nothing crashes.
- Corroborated by: testing review

### PR-017: TR-009: the sign-off reason in `wfctl status` isn't shown

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-009`, about O32 and C41
  - `test-plan.md` § Cases C41 says "both commands say the approval belongs to an earlier branch, or has no ID". Only `wfctl status` reports a sign-off, with its own line in `contracts/cli-output.md` § Sign-off. `spec.md` defines an approval as "auto-approve, or the extra rounds a sign-off opens".
- Finding: Carried from TR-009 in the testing review. the sign-off reason in `wfctl status` isn't shown.
- Why it matters: A test of the auto-approve line alone satisfies C41, so the sign-off line could be missing.
- Suggested response: Name each combination in C41: auto-approve in both commands, and the sign-off in `wfctl status`, each with an ID that differs and with none.
- Corroborated by: testing review

### PR-018: TR-010: the reused tests aren't named

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-010`, about O17 and C22
  - `test-plan.md` § Obligations marks O17 `reused`, and C22 is "the existing tests that run with the variable unset, with changes only to the calls that now take a branch ID and the approvals they set up". The plan contract asks for `path::name`. The shared fixtures in `tests/conftest.py` set `WFCTL_STATE_DIR`, so many tests of default behavior run with it set.
- Finding: Carried from TR-010 in the testing review. the reused tests aren't named.
- Why it matters: Nobody can check which tests show FR-024. Completion criterion 1 says no assertion changes in "the tests C22 names", and C22 names none.
- Suggested response: List the files or tests C22 covers, such as `tests/test_review_rename.py` and the default layout tests in `tests/test_paths.py`, and save the list before the fixtures change.
- Corroborated by: testing review

### PR-019: TR-011: two callers that change have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-011`, about Obligations
  - `test-plan.md` § Obligations has no row for `wfctl timings` or for the folder the worktree guard exempts. `contracts/cli-output.md` says `wfctl timings` "reads every branch's folder, and adds the old log's events to the branches they name". `research.md` R11 says writes allowed today still are, "except at the top of a shared folder". C25 shows only what the lookups return.
- Finding: Carried from TR-011 in the testing review. two callers that change have no obligation.
- Why it matters: `wfctl timings` could drop or double-count old events. The guard could refuse a handoff into another branch's folder, or allow a write to old state. `test_the_hook_honours_the_state_dir_override` asserts today's rule, so it has to change with no case saying to what.
- Suggested response: Add an obligation and a case for each: `wfctl timings` with branch folders and an old log, and the guard with the shared folder inside the `main` checkout.
- Corroborated by: testing review

### PR-020: TR-012: the walkthrough doesn't check that each instruction is there

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-012`, about O34 and C43
  - `test-plan.md` § Cases C43 says "check that each step it gives works", for the release note only. `spec.md` FR-025 says the release note and the docs must cover auto-approve, the old sign-off, and, for a shared folder, signing off and verifying again.
- Finding: Carried from TR-012 in the testing review. the walkthrough doesn't check that each instruction is there.
- Why it matters: A release note that leaves out verifying again passes C43. So does a `docs/reference.md` that still says every branch writes to one event log.
- Suggested response: Have C43 list the FR-025 instructions and check each one in the release note and in `docs/reference.md`, then follow them in the default setup and in a shared folder.
- Corroborated by: testing review

### PR-021: TR-013: two of the three skill files aren't exercised

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-013`, about O35 and C45
  - `test-plan.md` § Cases C45 installs the skills and ends a session, which uses only `end-session`. `research.md` R10 also changes `commands/plan-review.md` and `resolving-engineering-findings/SKILL.md`. `testing-policy.md` says the author "exercises what changed".
- Finding: Carried from TR-013 in the testing review. two of the three skill files aren't exercised.
- Why it matters: The changed instructions in the other two files could be wrong, since C44 checks only that old text is gone.
- Suggested response: Extend C45 to follow the changed handoff step in `plan-review` and in `resolving-engineering-findings`.
- Corroborated by: testing review

### PR-022: TR-014: the case expects two settings where the design keeps one

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-014`, about O28 and C36
  - `test-plan.md` § Cases C36 says the two repositories "keep separate auto-approve settings". They share one state folder, so they share one `mode.json`. `spec.md` § Edge Cases says only that "they don't share auto-approve".
- Finding: Carried from TR-014 in the testing review. the case expects two settings where the design keeps one.
- Why it matters: If a test turns the mode on in both, the second approval replaces the first, and correct code fails.
- Suggested response: Reword C36: auto-approve turned on in one `app` reads as off in the other.
- Corroborated by: testing review

### PR-023: TR-015: the two kinds of old folder aren't both covered

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-015`, about O8, O13, and O23
  - `test-plan.md` § Cases C9, C11, and C16 describe one kind of old folder. Issue #1212 says of the upgrade, "Verify with both a legacy single-branch folder and a multi-branch folder".
- Finding: Carried from TR-015 in the testing review. the two kinds of old folder aren't both covered.
- Why it matters: Code could treat an old folder whose events all name one branch as that branch's own, and no case would catch it. The record says the old state counts for no branch even if only one branch used the folder.
- Suggested response: Run the upgrade cases on a folder whose events all name `11-aaa`, and on one whose events name both branches.
- Corroborated by: testing review

### PR-024: TR-016: the case passes today and leaves out the refusal

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-016`, about O39 and C50
  - `test-plan.md` § Cases C50 says saving an approval for a missing branch "writes no setting, and a branch created later with that name has no ID", marked `yes`. Today's code writes no ID for any branch. `research.md` R4 says "`auto-approve on` fails on a detached `HEAD`, and a sign-off there covers its commits but opens no rounds".
- Finding: Carried from TR-016 in the testing review. the case passes today and leaves out the refusal.
- Why it matters: The test can't fail on an assertion before the change, which the testing policy asks for. The refusal R4 describes isn't shown.
- Suggested response: Have C50 assert that `auto-approve on` exits 1 for a missing branch and on a detached `HEAD`, and that a sign-off there covers its commits but opens no rounds.
- Corroborated by: testing review

### PR-025: TR-017: the unchanged-files case leaves out commands that write

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-017`, about O13 and C16
  - `test-plan.md` § Cases C16 runs "start, status, doctor, review start, verify, measure, and end". `spec.md` FR-018 says wfctl must not change old state, with no exception.
- Finding: Carried from TR-017 in the testing review. the unchanged-files case leaves out commands that write.
- Why it matters: `wfctl auto-approve on`, `wfctl auto-approve off`, and both sign-offs write `mode.json` and the files in `reviews/`, which are the old files most at risk. The worktree removal hook writes there too.
- Suggested response: Add those commands, `wfctl timings`, and the worktree removal hook to C16.
- Corroborated by: testing review

### PR-026: TR-018: the old state line is checked loosely

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-018`, about C17 and C18
  - `test-plan.md` § Cases C17 says the commands "print a line naming the old state". `spec.md` FR-020 also asks the line to say that it grants nothing, and `research.md` R7 lists nine names that count as old state.
- Finding: Carried from TR-018 in the testing review. the old state line is checked loosely.
- Why it matters: The line could leave out that it grants nothing, or miss a folder that holds only `rounds/`.
- Suggested response: Assert both lines from `contracts/cli-output.md`, run C17 once for each R7 name, and give C18 a folder with `.git` and a project folder in it.
- Corroborated by: testing review

### PR-027: TR-019: the expected count isn't stated

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-019`, about C26
  - `test-plan.md` § Cases C26 says the two commands "give one count". `spec.md` § Edge Cases says "the largest one counts".
- Finding: Carried from TR-019 in the testing review. the expected count isn't stated.
- Why it matters: Both commands could agree on the wrong number.
- Suggested response: State that the count is the largest, and make each of the three sources the largest once.
- Corroborated by: testing review

### PR-028: TR-020: the case doesn't say which git call hangs

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-020`, about C48
  - `test-plan.md` § Cases C48 says "a `git` that hangs". `contracts/cli-output.md` covers only the ID lookup. The hook also runs git to find the repository and the branch, with no time limit on the branch lookup.
- Finding: Carried from TR-020 in the testing review. the case doesn't say which git call hangs.
- Why it matters: A fake `git` that always hangs would stop the hook before it reaches the ID lookup.
- Suggested response: Say that only the `git config` lookup hangs.
- Corroborated by: testing review

### PR-029: TR-021: the race may not happen in the test

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-021`, about C47
  - `test-plan.md` § Cases C47 says "two approvals saved at once". `research.md` R3 describes two commands that each find no ID before either saves one.
- Finding: Carried from TR-021 in the testing review. the race may not happen in the test.
- Why it matters: Two processes started together usually don't overlap there, so the test can pass with the lock missing.
- Suggested response: Pause the first command between its read and its save, then start the second.
- Corroborated by: testing review

### PR-030: TR-022: the second scan is tested in one direction

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-022`, about O4 and C5
  - `test-plan.md` § Cases C5 covers "a stop on `22-bbb`". Issue #1132 says another branch's `start` also brings the ownership notice back when it isn't needed.
- Finding: Carried from TR-022 in the testing review. the second scan is tested in one direction.
- Why it matters: The `start` half of the scan has no case. O4 also describes only the pane, while this scan decides the notice.
- Suggested response: Have C5 cover a `start` on `22-bbb` too, and name the notice as what it checks.
- Corroborated by: testing review

### PR-031: TR-023: three references go one way

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-023`, about O23
  - `test-plan.md` § Obligations O23 lists C6, C9, and C11. Their `Shows` cells name only O5, O7, and O8.
- Finding: Carried from TR-023 in the testing review. three references go one way.
- Why it matters: A reader who starts from the case doesn't see that it also shows O23.
- Suggested response: Add O23 to the three `Shows` cells.
- Corroborated by: testing review

### PR-032: TR-024: existing tests already show both in the default setup

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-024`, about C7 and C13
  - `test-plan.md` § Cases marks both `new`. `tests/test_review_rename.py::test_a_rename_keeps_the_round_count` renames a branch at 4 of 4 with the variable unset, and `test_a_second_branch_on_the_same_issue_shares_the_count` covers a second branch.
- Finding: Carried from TR-024 in the testing review. existing tests already show both in the default setup.
- Why it matters: The new tests would repeat them, and C13 doesn't say which setup it runs in.
- Suggested response: Mark C7 as the existing test, and say that C13 runs in a shared folder.
- Corroborated by: testing review

### PR-033: TR-025: the text check isn't in the row

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-025`, about P1
  - `test-plan.md` § Failure families P1 names only C25. C44 is a text check over the skill files, which word the shared handoff in different ways and wrap it across lines.
- Finding: Carried from TR-025 in the testing review. the text check isn't in the row.
- Why it matters: A search for one phrase would miss another file's wording.
- Suggested response: Add C44 to P1, and have it check every mention of `WFCTL_STATE_DIR` in the shipped files.
- Corroborated by: testing review

### PR-034: TR-026: the criteria leave out required checks

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-026`, about Completion criteria
  - `test-plan.md` § Completion criteria asks for the output of C27 only. `quickstart.md` ends "Put the output of each section in the PR", and `testing-policy.md` requires the five `wfctl verify` commands.
- Finding: Carried from TR-026 in the testing review. the criteria leave out required checks.
- Why it matters: The change could read as done without the results of C43, C45, and C49, or a passing verify.
- Suggested response: Add `uv run wfctl verify` and the results of C43, C45, and C49.
- Corroborated by: testing review

### PR-035: TR-027: two answers point at entries that aren't there

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-027`, about Escalations
  - `test-plan.md` § Escalations says "None.", while § Open clarifications has "E1 answered" and "E2 answered". The plan contract says to leave an answered entry as it is.
- Finding: Carried from TR-027 in the testing review. two answers point at entries that aren't there.
- Why it matters: A reader can't see which question each answer closes.
- Suggested response: Restore E1 and E2 under `Escalations`.
- Corroborated by: testing review

## Requirement-to-plan trace

Plan locations are in `plan.md` unless another file is named.

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | §Order of work step 3; data-model.md §Folders | covered |
| FR-002 | steps 3 and 5 | covered; PR-010 |
| FR-003 | step 3 | covered |
| FR-004 | step 3 | covered; PR-030 |
| FR-005 | step 3, "every caller" | PR-006 |
| FR-006 | step 5; data-model.md §Rules 1 | covered; PR-014, PR-015, PR-022 |
| FR-007 | step 5 | covered; PR-012, PR-016 |
| FR-008 | step 5 | covered |
| FR-009 | step 5; contracts/functions.md §wfctl._review 4 | covered; PR-011 |
| FR-010 | step 5; data-model.md §Rules 2 | covered; PR-012 |
| FR-011 | step 5; research.md §R2 and §R4 | covered; PR-009, PR-024 |
| FR-012 | step 6; contracts/cli-output.md §Auto-approve and §Sign-off | PR-003, PR-004, PR-005, PR-017 |
| FR-013 | step 3; research.md §R5 | PR-001, PR-008 |
| FR-014 | step 3 | covered for a worktree; PR-001 covers the `main` checkout |
| FR-015 | step 3; level-3 record, `_rounds_used` | covered; PR-027 |
| FR-016 | step 3 | covered; PR-010, PR-023 |
| FR-017 | steps 3 and 4; data-model.md §Rules 3 | covered; PR-013 |
| FR-018 | §Technical Context, Constraints | covered; PR-025 |
| FR-019 | research.md §R6; data-model.md §Rules 6 | covered; PR-011 |
| FR-020 | step 4; research.md §R7 | covered; PR-026 |
| FR-021 | data-model.md §Rules 5 | covered |
| FR-022 | step 8; research.md §R8 | PR-002 |
| FR-023 | step 8; `_measure/` in §Source Code | PR-002 |
| FR-024 | step 3 | covered; PR-018 |
| FR-025 | step 7 | covered; PR-020 |
| SC-001 | step 9; quickstart.md §Two branches stay apart | covered |
| SC-002 | step 5; quickstart.md §A reused name gets no approvals | covered; PR-015 |
| SC-003 | step 3 | covered for a rename on the same issue; PR-001 covers other renames |
| SC-004 | quickstart.md §Upgrading | covered; PR-025 |
| SC-005 | step 5 | covered |

## Assumptions challenged

- `research.md §R6` says the old folder never changes. An older wfctl still installed
  on the machine would keep writing there. Those rounds only raise the count, so this
  gives fewer rounds and never more.
- `plan.md §Risks` item 2 says #1207's latest design leaves `_rounds_used` and the
  folder lookups alone. Its design records on that branch agree.
- `plan.md §Risks` item 1 relies on sorting 388 failing tests. PR-018 asks for the
  list of tests that must not change, which is what makes that sorting checkable.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The branch folders and the round lookup change in one commit, so no commit resets a
  renamed branch's count on the same issue.
- The branch ID is a required argument, so mypy reports a caller that leaves it out.
- Every read that can't confirm an approval leaves it out.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

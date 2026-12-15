# Testing review: Each branch keeps its own state in a shared folder

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | debad086a91c1f9e1cdb369d0c8850d3d116f501 | test plan |
| spec.md | dfad7fbc1d9e0a6ff5af85106d169846e17e23e2 | requirements |
| design.md | 928a97f41aa46c415e8fd4256f4336336ecebcd9 | design |
| plan.md | fd4ff698dccb54ba23eb23eb6406709b0ac00b0c | plan |
| research.md | fae7e915339bf7b14e2ccf5c4d12c968ac8cf389 | research |
| data-model.md | afa96278259534a3d89b738b75ccfe3948d27bcf | data model |
| quickstart.md | fe1080314636c27819c3d4c99e0eee8eb4bcb99d | live check |
| contracts/functions.md | 842e62f54f29e9517dc7aec550762f685ab0c72a | contract |
| contracts/cli-output.md | 3a66081985587cc3b82ab5c38f20b7efe10a3cb2 | contract |
| issue #1212 | 9dcc763571048dd47a905cd166f8ffce7b2987ca | issue |
| docs/architecture/state-folder-per-branch.md | b367f21f87f891340d9276ed1f19d0a64254164f | architecture record |
| docs/architecture/design/1212-override-in-project-lookup.md | 07e9249b8e890be393890bbfe7613687d473cb87 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/approvals-carry-branch-id.md | 5443123e337d500db8e52a126cb49b3263c2bf48 | architecture record |
| docs/architecture/approval-mode-is-stored-intent.md | 783f17d504f148787e8acde29d7054971a57350d | architecture record |
| docs/architecture/design/1212-approval-readers-take-branch-id.md | 51170f798af21a0de561fc3bc76c13abcdb14410 | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: first
- Context: fresh
- Rubric: every part. At the caller's request, the review also read the current
  code and tests where a finding depends on them. It ran no tests.

## Findings

### TR-001 · BLOCKER · open

- About: O31 and C40
- Evidence: `test-plan.md` § Cases C40 says "a release branch's sign-off covers its commits when no ID can be saved", and leaves `Fails before` blank. `spec.md` FR-011 says "A sign-off MUST open no extra rounds and say so", and `contracts/cli-output.md` § Sign-off gives the `⚠` line and exit code 0.
- Why it matters: C40 passes if the sign-off silently opens no rounds, or if it opens them. The user would sign off at the cap and get no reason when the next review is still refused.
- Response: Add a case marked `yes` where the ID can't be saved at the cap. It asserts exit code 0, the `⚠` line with its reason, and that the next `review start` is still refused. Add "and says so" to O31.

### TR-002 · MAJOR · open

- About: C2, C11, C28, and C30
- Evidence: `test-plan.md` § Cases C2 says "a sign-off on `11-aaa` leaves every commit on `22-bbb` unreviewed", marked `yes`, and doesn't say the branches share a commit. C3 does say it. A sign-off covers only the commits under the one it names, as `unreviewed` in `wfctl/_review.py` works today. `state-folder-per-branch.md` E2 is `wfctl review start code on 22-bbb after a sign-off on 11-aaa`.
- Why it matters: If each branch has its own commits, the other branch's commits stay unreviewed on today's code too. The test then shows nothing about the folders.
- Response: In C2, C11, C28, and C30, put the signed-off commit on the branch being checked. Have C2 also assert that the sign-off on `11-aaa` opens no rounds for `22-bbb` at the cap.

### TR-003 · MAJOR · open

- About: C12 and C35
- Evidence: `test-plan.md` § Cases C12 says "`agent-sign-off` on a branch with no runs refuses when 4 old rounds reached the cap", and C35 says it "refuses, with the old grant in the event log". Both are marked `yes`. The command already refuses a branch whose review notes hold fewer rounds than the cap (`agent_sign_off_counts`, the shortfall check in `wfctl/cli.py`).
- Why it matters: A branch with no runs has no review notes, so today's code already exits 1 in C12. C35 can exit 1 for the same reason. Neither shows FR-019 or FR-009.
- Response: Have C12 assert the message in `contracts/cli-output.md` § Agent's sign-off, and that `wfctl status` doesn't offer the agent's sign-off. Have C35 give the new branch enough completed and noted rounds that only the grant's ID can refuse it, or assert the auto-approve reason.

### TR-004 · MAJOR · open

- About: C34
- Evidence: `test-plan.md` § Cases C34 says "a `mode.json` and a `sign-off.json` with no ID count for nothing". `spec.md` FR-010 says "A sign-off in the branch's own folder MUST cover its commits, with or without a branch ID".
- Why it matters: A test written from C34 could assert that the sign-off covers no commit, which is the opposite of the requirement.
- Response: Reword C34 so the sign-off with no ID opens no extra rounds and still covers its commits. Run it on a branch with an ID and on one without, since neither may match.

### TR-005 · MAJOR · open

- About: O7, C9, C10, and C26
- Evidence: `test-plan.md` § Cases C9 says "old rounds of 0, 3, 4, and 5 at the top of the folder" and doesn't say where they're saved. `data-model.md` rule 3 says "Old rounds are the larger of the old tally and the old runs", and `contracts/cli-output.md` says the path is `<folder>/reviews/code/runs` when that folder holds the larger count.
- Why it matters: Code that reads only `rounds/` passes C9 and C10. A folder that holds only old runs would then read as 0 rounds, which is the cap bypass FR-017 rules out.
- Response: Run C9 and C10 with the old rounds only in `rounds/code`, only in `reviews/code/runs`, and in both with different counts. Assert the count and the path each time.

### TR-006 · MAJOR · open

- About: C32
- Evidence: `test-plan.md` § Cases C32 says "`22-bbb` renamed to the deleted `11-aaa` reads auto-approve as off" and doesn't give `22-bbb` an ID. The new branches in C31 and C33 have none. `data-model.md` lists "Different, or none" for the branch's ID.
- Why it matters: Code that checks only whether the branch has an ID passes C31, C32, and C33. A renamed branch with its own ID would then get the old approval.
- Response: Give `22-bbb` its own approval, and so its own ID, before the rename in C32. Assert the same for the extra rounds of the deleted branch's sign-off.

### TR-007 · MAJOR · open

- About: C33
- Evidence: `test-plan.md` § Cases C33 doesn't say whether the variable is set, while C31 says "with the variable set and unset". Issue #1212 says the new branch gets neither "in the default setup and a shared folder", "Verified by a test for each", and SC-002 says the same.
- Why it matters: The extra rounds could be shown in one setup only.
- Response: Run C33 with the variable set and unset.

### TR-008 · MAJOR · open

- About: P10 and C11
- Evidence: `test-plan.md` § Failure families P10 reads "C11, extended with an old `mode.json` that isn't valid JSON", and C11's file sits at the top of the folder. After the change, no approval reader opens that file. `spec.md` § Edge Cases says "If an old approval file isn't valid, wfctl treats it as no approval and doesn't crash".
- Why it matters: The new `branch_id` value is never tested with a wrong type. If the saved value is `null` and the branch has no ID, a plain comparison matches and turns auto-approve on.
- Response: Add a case with a `branch_id` of `null`, a number, and an empty string in the branch's own `mode.json` and `sign-off.json`, and with an empty `wfctl-id` in git's settings. Assert that none of them counts and nothing crashes.

### TR-009 · MAJOR · open

- About: O32 and C41
- Evidence: `test-plan.md` § Cases C41 says "both commands say the approval belongs to an earlier branch, or has no ID". Only `wfctl status` reports a sign-off, with its own line in `contracts/cli-output.md` § Sign-off. `spec.md` defines an approval as "auto-approve, or the extra rounds a sign-off opens".
- Why it matters: A test of the auto-approve line alone satisfies C41, so the sign-off line could be missing.
- Response: Name each combination in C41: auto-approve in both commands, and the sign-off in `wfctl status`, each with an ID that differs and with none.

### TR-010 · MAJOR · open

- About: O17 and C22
- Evidence: `test-plan.md` § Obligations marks O17 `reused`, and C22 is "the existing tests that run with the variable unset, with changes only to the calls that now take a branch ID and the approvals they set up". The plan contract asks for `path::name`. The shared fixtures in `tests/conftest.py` set `WFCTL_STATE_DIR`, so many tests of default behavior run with it set.
- Why it matters: Nobody can check which tests show FR-024. Completion criterion 1 says no assertion changes in "the tests C22 names", and C22 names none.
- Response: List the files or tests C22 covers, such as `tests/test_review_rename.py` and the default layout tests in `tests/test_paths.py`, and save the list before the fixtures change.

### TR-011 · MAJOR · open

- About: Obligations
- Evidence: `test-plan.md` § Obligations has no row for `wfctl timings` or for the folder the worktree guard exempts. `contracts/cli-output.md` says `wfctl timings` "reads every branch's folder, and adds the old log's events to the branches they name". `research.md` R11 says writes allowed today still are, "except at the top of a shared folder". C25 shows only what the lookups return.
- Why it matters: `wfctl timings` could drop or double-count old events. The guard could refuse a handoff into another branch's folder, or allow a write to old state. `test_the_hook_honours_the_state_dir_override` asserts today's rule, so it has to change with no case saying to what.
- Response: Add an obligation and a case for each: `wfctl timings` with branch folders and an old log, and the guard with the shared folder inside the `main` checkout.

### TR-012 · MAJOR · open

- About: O34 and C43
- Evidence: `test-plan.md` § Cases C43 says "check that each step it gives works", for the release note only. `spec.md` FR-025 says the release note and the docs must cover auto-approve, the old sign-off, and, for a shared folder, signing off and verifying again.
- Why it matters: A release note that leaves out verifying again passes C43. So does a `docs/reference.md` that still says every branch writes to one event log.
- Response: Have C43 list the FR-025 instructions and check each one in the release note and in `docs/reference.md`, then follow them in the default setup and in a shared folder.

### TR-013 · MAJOR · open

- About: O35 and C45
- Evidence: `test-plan.md` § Cases C45 installs the skills and ends a session, which uses only `end-session`. `research.md` R10 also changes `commands/plan-review.md` and `resolving-engineering-findings/SKILL.md`. `testing-policy.md` says the author "exercises what changed".
- Why it matters: The changed instructions in the other two files could be wrong, since C44 checks only that old text is gone.
- Response: Extend C45 to follow the changed handoff step in `plan-review` and in `resolving-engineering-findings`.

### TR-014 · MAJOR · open

- About: O28 and C36
- Evidence: `test-plan.md` § Cases C36 says the two repositories "keep separate auto-approve settings". They share one state folder, so they share one `mode.json`. `spec.md` § Edge Cases says only that "they don't share auto-approve".
- Why it matters: If a test turns the mode on in both, the second approval replaces the first, and correct code fails.
- Response: Reword C36: auto-approve turned on in one `app` reads as off in the other.

### TR-015 · MAJOR · open

- About: O8, O13, and O23
- Evidence: `test-plan.md` § Cases C9, C11, and C16 describe one kind of old folder. Issue #1212 says of the upgrade, "Verify with both a legacy single-branch folder and a multi-branch folder".
- Why it matters: Code could treat an old folder whose events all name one branch as that branch's own, and no case would catch it. The record says the old state counts for no branch even if only one branch used the folder.
- Response: Run the upgrade cases on a folder whose events all name `11-aaa`, and on one whose events name both branches.

### TR-016 · MAJOR · open

- About: O39 and C50
- Evidence: `test-plan.md` § Cases C50 says saving an approval for a missing branch "writes no setting, and a branch created later with that name has no ID", marked `yes`. Today's code writes no ID for any branch. `research.md` R4 says "`auto-approve on` fails on a detached `HEAD`, and a sign-off there covers its commits but opens no rounds".
- Why it matters: The test can't fail on an assertion before the change, which the testing policy asks for. The refusal R4 describes isn't shown.
- Response: Have C50 assert that `auto-approve on` exits 1 for a missing branch and on a detached `HEAD`, and that a sign-off there covers its commits but opens no rounds.

### TR-017 · MAJOR · open

- About: O13 and C16
- Evidence: `test-plan.md` § Cases C16 runs "start, status, doctor, review start, verify, measure, and end". `spec.md` FR-018 says wfctl must not change old state, with no exception.
- Why it matters: `wfctl auto-approve on`, `wfctl auto-approve off`, and both sign-offs write `mode.json` and the files in `reviews/`, which are the old files most at risk. The worktree removal hook writes there too.
- Response: Add those commands, `wfctl timings`, and the worktree removal hook to C16.

### TR-018 · MINOR · open

- About: C17 and C18
- Evidence: `test-plan.md` § Cases C17 says the commands "print a line naming the old state". `spec.md` FR-020 also asks the line to say that it grants nothing, and `research.md` R7 lists nine names that count as old state.
- Why it matters: The line could leave out that it grants nothing, or miss a folder that holds only `rounds/`.
- Response: Assert both lines from `contracts/cli-output.md`, run C17 once for each R7 name, and give C18 a folder with `.git` and a project folder in it.

### TR-019 · MINOR · open

- About: C26
- Evidence: `test-plan.md` § Cases C26 says the two commands "give one count". `spec.md` § Edge Cases says "the largest one counts".
- Why it matters: Both commands could agree on the wrong number.
- Response: State that the count is the largest, and make each of the three sources the largest once.

### TR-020 · MINOR · open

- About: C48
- Evidence: `test-plan.md` § Cases C48 says "a `git` that hangs". `contracts/cli-output.md` covers only the ID lookup. The hook also runs git to find the repository and the branch, with no time limit on the branch lookup.
- Why it matters: A fake `git` that always hangs would stop the hook before it reaches the ID lookup.
- Response: Say that only the `git config` lookup hangs.

### TR-021 · MINOR · open

- About: C47
- Evidence: `test-plan.md` § Cases C47 says "two approvals saved at once". `research.md` R3 describes two commands that each find no ID before either saves one.
- Why it matters: Two processes started together usually don't overlap there, so the test can pass with the lock missing.
- Response: Pause the first command between its read and its save, then start the second.

### TR-022 · MINOR · open

- About: O4 and C5
- Evidence: `test-plan.md` § Cases C5 covers "a stop on `22-bbb`". Issue #1132 says another branch's `start` also brings the ownership notice back when it isn't needed.
- Why it matters: The `start` half of the scan has no case. O4 also describes only the pane, while this scan decides the notice.
- Response: Have C5 cover a `start` on `22-bbb` too, and name the notice as what it checks.

### TR-023 · MINOR · open

- About: O23
- Evidence: `test-plan.md` § Obligations O23 lists C6, C9, and C11. Their `Shows` cells name only O5, O7, and O8.
- Why it matters: A reader who starts from the case doesn't see that it also shows O23.
- Response: Add O23 to the three `Shows` cells.

### TR-024 · MINOR · open

- About: C7 and C13
- Evidence: `test-plan.md` § Cases marks both `new`. `tests/test_review_rename.py::test_a_rename_keeps_the_round_count` renames a branch at 4 of 4 with the variable unset, and `test_a_second_branch_on_the_same_issue_shares_the_count` covers a second branch.
- Why it matters: The new tests would repeat them, and C13 doesn't say which setup it runs in.
- Response: Mark C7 as the existing test, and say that C13 runs in a shared folder.

### TR-025 · MINOR · open

- About: P1
- Evidence: `test-plan.md` § Failure families P1 names only C25. C44 is a text check over the skill files, which word the shared handoff in different ways and wrap it across lines.
- Why it matters: A search for one phrase would miss another file's wording.
- Response: Add C44 to P1, and have it check every mention of `WFCTL_STATE_DIR` in the shipped files.

### TR-026 · MINOR · open

- About: Completion criteria
- Evidence: `test-plan.md` § Completion criteria asks for the output of C27 only. `quickstart.md` ends "Put the output of each section in the PR", and `testing-policy.md` requires the five `wfctl verify` commands.
- Why it matters: The change could read as done without the results of C43, C45, and C49, or a passing verify.
- Response: Add `uv run wfctl verify` and the results of C43, C45, and C49.

### TR-027 · MINOR · open

- About: Escalations
- Evidence: `test-plan.md` § Escalations says "None.", while § Open clarifications has "E1 answered" and "E2 answered". The plan contract says to leave an answered entry as it is.
- Why it matters: A reader can't see which question each answer closes.
- Response: Restore E1 and E2 under `Escalations`.

## Disagreements

None.

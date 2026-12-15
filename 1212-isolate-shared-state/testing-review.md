# Testing review: Each branch keeps its own state in a shared folder

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 970f19dc6ae7c7ef9633cfcf76ce222cf4304e6c | test plan |
| spec.md | dfad7fbc1d9e0a6ff5af85106d169846e17e23e2 | requirements |
| design.md | 928a97f41aa46c415e8fd4256f4336336ecebcd9 | design |
| plan.md | 6851271371ec522bf1d8bd1815c9489066f51435 | plan |
| research.md | dd55bb6df32b12ea36309dc3d3966c418d98caf7 | research |
| data-model.md | f5a1db7ca1a551636add1d12a447136e1f577215 | data model |
| quickstart.md | c41cb65e5718c072666787c542bd687483808ec0 | live check |
| contracts/functions.md | 2896e72b4225411c0e234447354f19bd5a8a73b3 | contract |
| contracts/cli-output.md | 123b4e59ec1e224bf88488af3521e2d0500518cd | contract |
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
- Review type: re-review of debad086a91c1f9e1cdb369d0c8850d3d116f501
- Context: fresh
- Rubric: every part. At the caller's request, the review also read the current
  code and tests where a finding depends on them, and checked the reasons in
  `evidence/plan-review-round-1/dispositions.md`. It ran no tests.

## Findings

### TR-001 · BLOCKER · fixed

- About: O31 and C40
- Evidence: In round 1, `test-plan.md` § Cases C40 says "a release branch's sign-off covers its commits when no ID can be saved", and leaves `Fails before` blank. `spec.md` FR-011 says "A sign-off MUST open no extra rounds and say so", and `contracts/cli-output.md` § Sign-off gives the `⚠` line and exit code 0.
- Why it matters: C40 passes if the sign-off silently opens no rounds, or if it opens them. The user would sign off at the cap and get no reason when the next review is still refused.
- Response: Fixed by C53, marked `yes`. It asserts exit code 0, the covered commit, the `⚠` line with git's reason, a count that stays at 4 of 4, and a refused `review start` after the next commit, with the variable set and unset. O31 now says "and says so". TR-028 covers a narrower gap in the same case.

### TR-002 · MAJOR · fixed

- About: C2, C11, C28, and C30
- Evidence: In round 1, `test-plan.md` § Cases C2 says "a sign-off on `11-aaa` leaves every commit on `22-bbb` unreviewed", marked `yes`, and doesn't say the branches share a commit. C3 does say it. A sign-off covers only the commits under the one it names, as `unreviewed` in `wfctl/_review.py` works today. `state-folder-per-branch.md` E2 is `wfctl review start code on 22-bbb after a sign-off on 11-aaa`.
- Why it matters: If each branch has its own commits, the other branch's commits stay unreviewed on today's code too. The test then shows nothing about the folders.
- Response: Fixed. C2, C11, C28, and C30 now put the signed-off commit on the branch being checked, and C2 asserts that the sign-off opens no rounds at the cap.

### TR-003 · MAJOR · fixed

- About: C12 and C35
- Evidence: In round 1, `test-plan.md` § Cases C12 says "`agent-sign-off` on a branch with no runs refuses when 4 old rounds reached the cap", and C35 says it "refuses, with the old grant in the event log". Both are marked `yes`. The command already refuses a branch whose review notes hold fewer rounds than the cap (`agent_sign_off_counts`, the shortfall check in `wfctl/cli.py`).
- Why it matters: A branch with no runs has no review notes, so today's code already exits 1 in C12. C35 can exit 1 for the same reason. Neither shows FR-019 or FR-009.
- Response: Fixed. C12 asserts the old-rounds message and that `wfctl status` doesn't offer the agent's sign-off. C35 gives the branch enough completed and noted rounds that no other check refuses it.

### TR-004 · MAJOR · fixed

- About: C34
- Evidence: In round 1, `test-plan.md` § Cases C34 says "a `mode.json` and a `sign-off.json` with no ID count for nothing". `spec.md` FR-010 says "A sign-off in the branch's own folder MUST cover its commits, with or without a branch ID".
- Why it matters: A test written from C34 could assert that the sign-off covers no commit, which is the opposite of the requirement.
- Response: Fixed. C34 now says a sign-off with no ID opens no extra rounds and still covers its commits, on a branch with an ID and on one without.

### TR-005 · MAJOR · fixed

- About: O7, C9, C10, and C26
- Evidence: In round 1, `test-plan.md` § Cases C9 says "old rounds of 0, 3, 4, and 5 at the top of the folder" and doesn't say where they're saved. `data-model.md` rule 3 says "Old rounds are the larger of the old tally and the old runs", and `contracts/cli-output.md` says the path is `<folder>/reviews/code/runs` when that folder holds the larger count.
- Why it matters: Code that reads only `rounds/` passes C9 and C10. A folder that holds only old runs would then read as 0 rounds, which is the cap bypass FR-017 rules out.
- Response: Fixed. C9 and C10 run with the old rounds in each folder alone and in both with different counts. C10 asserts the path each time.

### TR-006 · MAJOR · fixed

- About: C32
- Evidence: In round 1, `test-plan.md` § Cases C32 says "`22-bbb` renamed to the deleted `11-aaa` reads auto-approve as off" and doesn't give `22-bbb` an ID. The new branches in C31 and C33 have none. `data-model.md` lists "Different, or none" for the branch's ID.
- Why it matters: Code that checks only whether the branch has an ID passes C31, C32, and C33. A renamed branch with its own ID would then get the old approval.
- Response: Fixed. C32 gives `22-bbb` its own ID before the rename, and checks the sign-off's extra rounds too.

### TR-007 · MAJOR · fixed

- About: C33
- Evidence: In round 1, `test-plan.md` § Cases C33 doesn't say whether the variable is set, while C31 says "with the variable set and unset". Issue #1212 says the new branch gets neither "in the default setup and a shared folder", "Verified by a test for each", and SC-002 says the same.
- Why it matters: The extra rounds could be shown in one setup only.
- Response: Fixed. C33 runs with the variable set and unset.

### TR-008 · MAJOR · fixed

- About: P10 and C11
- Evidence: In round 1, `test-plan.md` § Failure families P10 reads "C11, extended with an old `mode.json` that isn't valid JSON", and C11's file sits at the top of the folder. After the change, no approval reader opens that file. `spec.md` § Edge Cases says "If an old approval file isn't valid, wfctl treats it as no approval and doesn't crash".
- Why it matters: The new `branch_id` value is never tested with a wrong type. If the saved value is `null` and the branch has no ID, a plain comparison matches and turns auto-approve on.
- Response: Fixed by C54, which P10 now names. It covers a `null`, numeric, and empty `branch_id` in both files, an empty `wfctl-id`, and an invalid `mode.json`. TR-029 covers the file it leaves out.

### TR-009 · MAJOR · fixed

- About: O32 and C41
- Evidence: In round 1, `test-plan.md` § Cases C41 says "both commands say the approval belongs to an earlier branch, or has no ID". Only `wfctl status` reports a sign-off, with its own line in `contracts/cli-output.md` § Sign-off. `spec.md` defines an approval as "auto-approve, or the extra rounds a sign-off opens".
- Why it matters: A test of the auto-approve line alone satisfies C41, so the sign-off line could be missing.
- Response: Fixed. C41 names auto-approve in both commands and the sign-off in `wfctl status`, each with both reasons. C58 checks the same reasons in the JSON output.

### TR-010 · MAJOR · fixed

- About: O17 and C22
- Evidence: In round 1, `test-plan.md` § Obligations marks O17 `reused`, and C22 is "the existing tests that run with the variable unset, with changes only to the calls that now take a branch ID and the approvals they set up". The plan contract asks for `path::name`. The shared fixtures in `tests/conftest.py` set `WFCTL_STATE_DIR`, so many tests of default behavior run with it set.
- Why it matters: Nobody can check which tests show FR-024. Completion criterion 1 says no assertion changes in "the tests C22 names", and C22 names none.
- Response: Fixed. C22 lists ten test files and leaves out the tests that set the variable, and all ten exist. TR-031 covers a conflict between that rule and C55.

### TR-011 · MAJOR · fixed

- About: Obligations
- Evidence: In round 1, `test-plan.md` § Obligations has no row for `wfctl timings` or for the folder the worktree guard exempts. `contracts/cli-output.md` says `wfctl timings` "reads every branch's folder, and adds the old log's events to the branches they name". `research.md` R11 says writes allowed today still are, "except at the top of a shared folder". C25 shows only what the lookups return.
- Why it matters: `wfctl timings` could drop or double-count old events. The guard could refuse a handoff into another branch's folder, or allow a write to old state. `test_the_hook_honours_the_state_dir_override` asserts today's rule, so it has to change with no case saying to what.
- Response: Fixed by O42 with C55 for `wfctl timings`, and O43 with C56 for the worktree guard. Both tests they change exist.

### TR-012 · MAJOR · fixed

- About: O34 and C43
- Evidence: In round 1, `test-plan.md` § Cases C43 says "check that each step it gives works", for the release note only. `spec.md` FR-025 says the release note and the docs must cover auto-approve, the old sign-off, and, for a shared folder, signing off and verifying again.
- Why it matters: A release note that leaves out verifying again passes C43. So does a `docs/reference.md` that still says every branch writes to one event log.
- Response: Fixed. C43 checks every FR-025 instruction in the release note and in `docs/reference.md`, then follows them in both setups.

### TR-013 · MAJOR · fixed

- About: O35 and C45
- Evidence: In round 1, `test-plan.md` § Cases C45 installs the skills and ends a session, which uses only `end-session`. `research.md` R10 also changes `commands/plan-review.md` and `resolving-engineering-findings/SKILL.md`. `testing-policy.md` says the author "exercises what changed".
- Why it matters: The changed instructions in the other two files could be wrong, since C44 checks only that old text is gone.
- Response: Fixed. C45 follows the changed step in all three files.

### TR-014 · MAJOR · fixed

- About: O28 and C36
- Evidence: In round 1, `test-plan.md` § Cases C36 says the two repositories "keep separate auto-approve settings". They share one state folder, so they share one `mode.json`. `spec.md` § Edge Cases says only that "they don't share auto-approve".
- Why it matters: If a test turns the mode on in both, the second approval replaces the first, and correct code fails.
- Response: Fixed. C36 now turns auto-approve on in one `app` and checks that it reads as off in the other.

### TR-015 · MAJOR · fixed

- About: O8, O13, and O23
- Evidence: In round 1, `test-plan.md` § Cases C9, C11, and C16 describe one kind of old folder. Issue #1212 says of the upgrade, "Verify with both a legacy single-branch folder and a multi-branch folder".
- Why it matters: Code could treat an old folder whose events all name one branch as that branch's own, and no case would catch it. The record says the old state counts for no branch even if only one branch used the folder.
- Response: Fixed. C11 and C16 run on a folder whose events all name `11-aaa` and on one whose events name both branches. C9's rounds name no branch, so it doesn't need both.

### TR-016 · MAJOR · fixed

- About: O39 and C50
- Evidence: In round 1, `test-plan.md` § Cases C50 says saving an approval for a missing branch "writes no setting, and a branch created later with that name has no ID", marked `yes`. Today's code writes no ID for any branch. `research.md` R4 says "`auto-approve on` fails on a detached `HEAD`, and a sign-off there covers its commits but opens no rounds".
- Why it matters: The test can't fail on an assertion before the change, which the testing policy asks for. The refusal R4 describes isn't shown.
- Response: Fixed. C50 asserts that `auto-approve on` exits 1 for a missing branch and on a detached `HEAD`, and that a sign-off there covers its commits and opens no rounds.

### TR-017 · MAJOR · fixed

- About: O13 and C16
- Evidence: In round 1, `test-plan.md` § Cases C16 runs "start, status, doctor, review start, verify, measure, and end". `spec.md` FR-018 says wfctl must not change old state, with no exception.
- Why it matters: `wfctl auto-approve on`, `wfctl auto-approve off`, and both sign-offs write `mode.json` and the files in `reviews/`, which are the old files most at risk. The worktree removal hook writes there too.
- Response: Fixed. C16 now runs both sign-offs, `auto-approve on` and `off`, `wfctl timings`, and the worktree removal hook.

### TR-018 · MINOR · fixed

- About: C17 and C18
- Evidence: In round 1, `test-plan.md` § Cases C17 says the commands "print a line naming the old state". `spec.md` FR-020 also asks the line to say that it grants nothing, and `research.md` R7 lists nine names that count as old state.
- Why it matters: The line could leave out that it grants nothing, or miss a folder that holds only `rounds/`.
- Response: Fixed. C17 asserts both lines and runs once for each R7 name. C18's folder holds a `.git` folder and a project folder.

### TR-019 · MINOR · fixed

- About: C26
- Evidence: In round 1, `test-plan.md` § Cases C26 says the two commands "give one count". `spec.md` § Edge Cases says "the largest one counts".
- Why it matters: Both commands could agree on the wrong number.
- Response: Fixed. C26 states that the largest count applies, and makes each source the largest once.

### TR-020 · MINOR · fixed

- About: C48
- Evidence: In round 1, `test-plan.md` § Cases C48 says "a `git` that hangs". `contracts/cli-output.md` covers only the ID lookup. The hook also runs git to find the repository and the branch, with no time limit on the branch lookup.
- Why it matters: A fake `git` that always hangs would stop the hook before it reaches the ID lookup.
- Response: Fixed. C48 says only the `git config` lookup hangs.

### TR-021 · MINOR · fixed

- About: C47
- Evidence: In round 1, `test-plan.md` § Cases C47 says "two approvals saved at once". `research.md` R3 describes two commands that each find no ID before either saves one.
- Why it matters: Two processes started together usually don't overlap there, so the test can pass with the lock missing.
- Response: Fixed. C47 pauses the first command between its read and its save.

### TR-022 · MINOR · fixed

- About: O4 and C5
- Evidence: In round 1, `test-plan.md` § Cases C5 covers "a stop on `22-bbb`". Issue #1132 says another branch's `start` also brings the ownership notice back when it isn't needed.
- Why it matters: The `start` half of the scan has no case. O4 also describes only the pane, while this scan decides the notice.
- Response: Fixed. C5 covers a stop and a start on `22-bbb`, and names the notice. O4 covers both scans.

### TR-023 · MINOR · fixed

- About: O23
- Evidence: In round 1, `test-plan.md` § Obligations O23 lists C6, C9, and C11. Their `Shows` cells name only O5, O7, and O8.
- Why it matters: A reader who starts from the case doesn't see that it also shows O23.
- Response: Fixed. C6, C9, and C11 now name O23. Every reference between an obligation and a case goes both ways.

### TR-024 · MINOR · fixed

- About: C7 and C13
- Evidence: In round 1, `test-plan.md` § Cases marks both `new`. `tests/test_review_rename.py::test_a_rename_keeps_the_round_count` renames a branch at 4 of 4 with the variable unset, and `test_a_second_branch_on_the_same_issue_shares_the_count` covers a second branch.
- Why it matters: The new tests would repeat them, and C13 doesn't say which setup it runs in.
- Response: Fixed. C7 is now the existing test, and C13 runs in a shared folder and names the test for the default setup.

### TR-025 · MINOR · fixed

- About: P1
- Evidence: In round 1, `test-plan.md` § Failure families P1 names only C25. C44 is a text check over the skill files, which word the shared handoff in different ways and wrap it across lines.
- Why it matters: A search for one phrase would miss another file's wording.
- Response: Fixed by removing C44, so the plan has no text check that could miss a wording. The planning session rejected a test that lists every mention, and its reason holds: only three shipped files mention the variable, on this branch and on `main`, and all three change. C45 checks every shipped skill and command file by reading them.

### TR-026 · MINOR · fixed

- About: Completion criteria
- Evidence: In round 1, `test-plan.md` § Completion criteria asks for the output of C27 only. `quickstart.md` ends "Put the output of each section in the PR", and `testing-policy.md` requires the five `wfctl verify` commands.
- Why it matters: The change could read as done without the results of C43, C45, and C49, or a passing verify.
- Response: Fixed. Criterion 2 now asks for `uv run wfctl verify` and the results of C43, C45, and C49.

### TR-027 · MINOR · fixed

- About: Escalations
- Evidence: In round 1, `test-plan.md` § Escalations says "None.", while § Open clarifications has "E1 answered" and "E2 answered". The plan contract says to leave an answered entry as it is.
- Why it matters: A reader can't see which question each answer closes.
- Response: Fixed. E1 and E2 are back under `Escalations`.

### TR-028 · MAJOR · open

- About: O31 and C53
- Evidence: `test-plan.md` § Cases C53 says "If `sign-off.json` can't be written, the command exits 1 and covers nothing." Neither C53 nor `contracts/cli-output.md` § Sign-off asks the command to say what failed. The `sign_off` function in `wfctl/_review.py` also makes two writes. It saves `sign-off.json`, then appends the `review-sign-off` event. `review_sign_off_cmd` in `wfctl/cli.py` catches an error from neither one. The maintainer asked for tests that show sign-off reports accurately what succeeded and what failed.
- Why it matters: A Python traceback exits 1 and covers nothing, so it passes C53 without telling the user that the sign-off wasn't saved. If only the event can't be written, the command also exits 1, but `sign-off.json` is already saved. The commits are covered, and with an ID the extra rounds are open, while the user sees only a failure.
- Response: Have C53 assert a `✗` line saying the sign-off wasn't saved and why. Add a run where `sign-off.json` is written and `events.jsonl` can't be, and assert that the output matches what `wfctl status` and `review start` then do.

### TR-029 · MAJOR · open

- About: O26, O32, and C54
- Evidence: `test-plan.md` § Cases C54 covers "a `mode.json` that isn't valid JSON" and no invalid `sign-off.json`. `spec.md` § Edge Cases says "If an old approval file isn't valid, wfctl treats it as no approval and doesn't crash." `contracts/functions.md` adds `uncounted_window`, which reads that file for `build_report`. Currently, `latest_sign_off` raises `ReviewError` on a file it can't parse, and `wfctl status` survives only because `pending_at_head` catches it.
- Why it matters: The new read is outside that `except`. An invalid `sign-off.json` could crash every command that builds the report, such as `status`, `start`, `resume`, and `end`, and every case would still pass.
- Response: Add a `sign-off.json` that isn't valid JSON to C54. Assert that `wfctl status` and `wfctl start` don't crash and that no extra rounds open.

### TR-030 · MAJOR · open

- About: O25, O31, and C40
- Evidence: `test-plan.md` § Cases has one case for a sign-off of a branch that isn't checked out. C40 covers "a release branch's sign-off" only "when no ID can be saved". `docs/architecture/design/1212-approval-readers-take-branch-id.md` § Considered names the risk: "some callers ask about another branch, such as a sign-off with `--branch`, so the reader would look up the wrong one". FR-006 ties the extra rounds to the branch they were given to.
- Why it matters: If `wfctl review sign-off --branch 11-aaa` runs from `main` and saves `main`'s ID, every case still passes. The user approves more rounds for `11-aaa`, the branch stays at the cap, and `wfctl status` wrongly says the sign-off was for an earlier branch.
- Response: Add a case that signs off on `11-aaa` at the cap with `--branch` from the `main` checkout. Assert that the extra rounds open on `11-aaa`, the saved ID is that branch's, and `main` gets no ID.

### TR-031 · MINOR · open

- About: C22, C55, and completion criterion 1
- Evidence: `test-plan.md` § Cases C22 lists `tests/test_timings.py`, "leaving out each test that sets `WFCTL_STATE_DIR`", and criterion 1 says "no assertion changes in the tests C22 names". C55 changes `test_a_pinned_log_counts_each_branchs_span_and_verify_under_that_branch` in that file. That test passes `pinned=True` and never sets the variable, and so does `test_a_pinned_state_folder_is_one_log_split_by_each_events_branch`.
- Why it matters: C22's rule keeps both tests, so C55 and criterion 1 can't both hold. Whoever sorts the failures has no rule for the second test.
- Response: Have C22 also leave out the tests that pass `pinned=True`, and say what happens to the second one.

## Disagreements

None.

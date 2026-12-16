# Plan review scan for #1212

## Review 2026-12-15T14:41Z

- Verdict: unsatisfied
- Reviewed: plan.md fd4ff698dccb54ba23eb23eb6406709b0ac00b0c, spec.md dfad7fbc1d9e0a6ff5af85106d169846e17e23e2, design.md 928a97f41aa46c415e8fd4256f4336336ecebcd9, research.md fae7e915339bf7b14e2ccf5c4d12c968ac8cf389, data-model.md afa96278259534a3d89b738b75ccfe3948d27bcf, quickstart.md fe1080314636c27819c3d4c99e0eee8eb4bcb99d, contracts/functions.md 842e62f54f29e9517dc7aec550762f685ab0c72a, contracts/cli-output.md 3a66081985587cc3b82ab5c38f20b7efe10a3cb2, test-plan.md 37cfa5a482b50646c9fb33bd6139704513c69524, testing-review.md f1204d84e201c9b0b32d8dc3ee426c972beadf0a, docs/architecture/state-folder-per-branch.md b367f21f87f891340d9276ed1f19d0a64254164f, docs/architecture/approvals-carry-branch-id.md 5443123e337d500db8e52a126cb49b3263c2bf48, docs/architecture/approval-mode-is-stored-intent.md 783f17d504f148787e8acde29d7054971a57350d, docs/architecture/design/1212-override-in-project-lookup.md 07e9249b8e890be393890bbfe7613687d473cb87, docs/architecture/design/1212-approval-readers-take-branch-id.md 51170f798af21a0de561fc3bc76c13abcdb14410, docs/architecture/pipeline-state-is-one-payload.md dd5fee97cf3561228d02fe21aa45a9edd7096021, docs/architecture/review-round-window.md 289d7c59e8ba6caecca30db3f1a09892d01a08bb, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 18 · MINOR 16 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1212-isolate-shared-state/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-002, PR-006) |
| Architecture and boundaries | Outstanding (PR-003) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-004, PR-005, PR-007, PR-008) |
| Testing adequacy | Outstanding (PR-009 to PR-035) |
| Security and reliability | Outstanding (PR-001, PR-004, PR-008) |

### Findings

- **PR-001, MAJOR, open.** A rename in a shared folder can reset the round count if #1212 merges first. Stands because it isn't fixed yet. If this PR merges first, the shared folder loses a protection it has today until #1207 merges. The issue rules that out, and no step or test in the plan would show it.
- **PR-002, MAJOR, open.** The PR waits for #1182, and the plan doesn't say what happens if it stays late. Stands because it isn't fixed yet. The implementer has to choose between holding every approval fix for #1182, leaving out a required behavior, or writing the marking against the current code. Each choice gives a different PR.
- **PR-003, MINOR, open.** The reason an approval doesn't count is missing from the status payload. Stands because it isn't fixed yet. An agent reading `wfctl status --json` sees auto-approve as off and can't tell the user why.
- **PR-004, MINOR, open.** A failed git read is reported as an earlier branch's approval. Stands because it isn't fixed yet. The approval is correctly left out, but the reason is wrong. The user would turn auto-approve on again instead of fixing git's settings.
- **PR-005, MINOR, open.** The lines already printed under auto-approve aren't settled for a reused name. Stands because it isn't fixed yet. The command would give two reasons that contradict each other.
- **PR-006, MINOR, open.** The PR guard isn't named in the plan or the output contract. Stands because it isn't fixed yet. A reader who starts from the plan could leave the refusal in place. C23 would catch it, but later.
- **PR-007, MINOR, open.** `wfctl timings` has no rule for old events that name no branch. Stands because it isn't fixed yet. The verify figures could drop after the upgrade with nothing saying why. PR-019 covers the missing test, and this finding covers the missing rule.
- **PR-008, MINOR, open.** Moving the old rounds after a sign-off gives two windows of rounds. Stands because it isn't fixed yet. The branch gets 8 rounds from one sign-off instead of 4. The record accepts extra rounds when old files are moved (T2), so this is bounded, but the code comment that rules it out becomes wrong.
- **PR-009, BLOCKER, open.** Carried from TR-001: the failed sign-off message has no case. Stands because it isn't fixed yet. C40 passes if the sign-off silently opens no rounds, or if it opens them. The user would sign off at the cap and get no reason when the next review is still refused.
- **PR-010, MAJOR, open.** Carried from TR-002: the sign-off cases can pass without the fix. Stands because it isn't fixed yet. If each branch has its own commits, the other branch's commits stay unreviewed on today's code too. The test then shows nothing about the folders.
- **PR-011, MAJOR, open.** Carried from TR-003: another refusal can satisfy both cases. Stands because it isn't fixed yet. A branch with no runs has no review notes, so today's code already exits 1 in C12. C35 can exit 1 for the same reason. Neither shows FR-019 or FR-009.
- **PR-012, MAJOR, open.** Carried from TR-004: the case contradicts FR-010. Stands because it isn't fixed yet. A test written from C34 could assert that the sign-off covers no commit, which is the opposite of the requirement.
- **PR-013, MAJOR, open.** Carried from TR-005: the two sources of old rounds aren't told apart. Stands because it isn't fixed yet. Code that reads only `rounds/` passes C9 and C10. A folder that holds only old runs would then read as 0 rounds, which is the cap bypass FR-017 rules out.
- **PR-014, MAJOR, open.** Carried from TR-006: no case compares two different IDs on a reused name. Stands because it isn't fixed yet. Code that checks only whether the branch has an ID passes C31, C32, and C33. A renamed branch with its own ID would then get the old approval.
- **PR-015, MAJOR, open.** Carried from TR-007: the case doesn't run in both setups. Stands because it isn't fixed yet. The extra rounds could be shown in one setup only.
- **PR-016, MAJOR, open.** Carried from TR-008: the malformed file is one wfctl no longer reads. Stands because it isn't fixed yet. The new `branch_id` value is never tested with a wrong type. If the saved value is `null` and the branch has no ID, a plain comparison matches and turns auto-approve on.
- **PR-017, MAJOR, open.** Carried from TR-009: the sign-off reason in `wfctl status` isn't shown. Stands because it isn't fixed yet. A test of the auto-approve line alone satisfies C41, so the sign-off line could be missing.
- **PR-018, MAJOR, open.** Carried from TR-010: the reused tests aren't named. Stands because it isn't fixed yet. Nobody can check which tests show FR-024. Completion criterion 1 says no assertion changes in "the tests C22 names", and C22 names none.
- **PR-019, MAJOR, open.** Carried from TR-011: two callers that change have no obligation. Stands because it isn't fixed yet. `wfctl timings` could drop or double-count old events. The guard could refuse a handoff into another branch's folder, or allow a write to old state. `test_the_hook_honours_the_state_dir_override` asserts today's rule, so it has to change with no case saying to what.
- **PR-020, MAJOR, open.** Carried from TR-012: the walkthrough doesn't check that each instruction is there. Stands because it isn't fixed yet. A release note that leaves out verifying again passes C43. So does a `docs/reference.md` that still says every branch writes to one event log.
- **PR-021, MAJOR, open.** Carried from TR-013: two of the three skill files aren't exercised. Stands because it isn't fixed yet. The changed instructions in the other two files could be wrong, since C44 checks only that old text is gone.
- **PR-022, MAJOR, open.** Carried from TR-014: the case expects two settings where the design keeps one. Stands because it isn't fixed yet. If a test turns the mode on in both, the second approval replaces the first, and correct code fails.
- **PR-023, MAJOR, open.** Carried from TR-015: the two kinds of old folder aren't both covered. Stands because it isn't fixed yet. Code could treat an old folder whose events all name one branch as that branch's own, and no case would catch it. The record says the old state counts for no branch even if only one branch used the folder.
- **PR-024, MAJOR, open.** Carried from TR-016: the case passes today and leaves out the refusal. Stands because it isn't fixed yet. The test can't fail on an assertion before the change, which the testing policy asks for. The refusal R4 describes isn't shown.
- **PR-025, MAJOR, open.** Carried from TR-017: the unchanged-files case leaves out commands that write. Stands because it isn't fixed yet. `wfctl auto-approve on`, `wfctl auto-approve off`, and both sign-offs write `mode.json` and the files in `reviews/`, which are the old files most at risk. The worktree removal hook writes there too.
- **PR-026, MINOR, open.** Carried from TR-018: the old state line is checked loosely. Stands because it isn't fixed yet. The line could leave out that it grants nothing, or miss a folder that holds only `rounds/`.
- **PR-027, MINOR, open.** Carried from TR-019: the expected count isn't stated. Stands because it isn't fixed yet. Both commands could agree on the wrong number.
- **PR-028, MINOR, open.** Carried from TR-020: the case doesn't say which git call hangs. Stands because it isn't fixed yet. A fake `git` that always hangs would stop the hook before it reaches the ID lookup.
- **PR-029, MINOR, open.** Carried from TR-021: the race may not happen in the test. Stands because it isn't fixed yet. Two processes started together usually don't overlap there, so the test can pass with the lock missing.
- **PR-030, MINOR, open.** Carried from TR-022: the second scan is tested in one direction. Stands because it isn't fixed yet. The `start` half of the scan has no case. O4 also describes only the pane, while this scan decides the notice.
- **PR-031, MINOR, open.** Carried from TR-023: three references go one way. Stands because it isn't fixed yet. A reader who starts from the case doesn't see that it also shows O23.
- **PR-032, MINOR, open.** Carried from TR-024: existing tests already show both in the default setup. Stands because it isn't fixed yet. The new tests would repeat them, and C13 doesn't say which setup it runs in.
- **PR-033, MINOR, open.** Carried from TR-025: the text check isn't in the row. Stands because it isn't fixed yet. A search for one phrase would miss another file's wording.
- **PR-034, MINOR, open.** Carried from TR-026: the criteria leave out required checks. Stands because it isn't fixed yet. The change could read as done without the results of C43, C45, and C49, or a passing verify.
- **PR-035, MINOR, open.** Carried from TR-027: two answers point at entries that aren't there. Stands because it isn't fixed yet. A reader can't see which question each answer closes.

## Review 2026-12-15T15:12Z

- Verdict: satisfied
- Reviewed: plan.md 6851271371ec522bf1d8bd1815c9489066f51435, spec.md dfad7fbc1d9e0a6ff5af85106d169846e17e23e2, design.md 928a97f41aa46c415e8fd4256f4336336ecebcd9, research.md dd55bb6df32b12ea36309dc3d3966c418d98caf7, data-model.md f5a1db7ca1a551636add1d12a447136e1f577215, quickstart.md c41cb65e5718c072666787c542bd687483808ec0, contracts/functions.md 2896e72b4225411c0e234447354f19bd5a8a73b3, contracts/cli-output.md 123b4e59ec1e224bf88488af3521e2d0500518cd, test-plan.md a723730ea6b96785c6e2f8e820aed5c37fcd0b61, testing-review.md 62d2d584271cc908e993d5f7c1da1e3ffdf3d95b, evidence/plan-review-round-1/dispositions.md 290e4bb3a97fb1e701e49fa4eab2a899c1f9ba3d, docs/architecture/state-folder-per-branch.md b367f21f87f891340d9276ed1f19d0a64254164f, docs/architecture/approvals-carry-branch-id.md 5443123e337d500db8e52a126cb49b3263c2bf48, docs/architecture/approval-mode-is-stored-intent.md 783f17d504f148787e8acde29d7054971a57350d, docs/architecture/design/1212-override-in-project-lookup.md 07e9249b8e890be393890bbfe7613687d473cb87, docs/architecture/design/1212-approval-readers-take-branch-id.md 51170f798af21a0de561fc3bc76c13abcdb14410, docs/architecture/pipeline-state-is-one-payload.md dd5fee97cf3561228d02fe21aa45a9edd7096021, docs/architecture/review-round-window.md 289d7c59e8ba6caecca30db3f1a09892d01a08bb, docs/architecture/agent-signs-off-at-round-cap.md 82a27325de11a8d81fc1afc9402a756260d26a89, .specify/memory/constitution.md absent, plan-review.plan.md fd4ff698dccb54ba23eb23eb6406709b0ac00b0c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 5 · Fixed since the earlier review: 35
- Detail: /home/pfms/wfctl-specs/1212-isolate-shared-state/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-042) |
| Architecture and boundaries | Outstanding (PR-040, PR-041, PR-043) |
| Adversarial implementation and verification | Outstanding (PR-040, PR-044) |
| Testing adequacy | Outstanding (PR-036, PR-037, PR-038, PR-039) |
| Security and reliability | Outstanding (PR-040) |

### Findings

- **PR-036, MAJOR, open.** TR-028: a sign-off that fails partway can report the wrong result. Stands because no case asks the command to say what failed.
- **PR-037, MAJOR, open.** TR-029: an invalid `sign-off.json` has no case. Stands because the status payload reads the file outside the check that protects `wfctl status` today.
- **PR-038, MAJOR, open.** TR-030: no case checks which branch `sign-off --branch` uses. Stands because the only case for another branch covers an ID that can't be saved.
- **PR-039, MINOR, open.** TR-031: C22 and C55 disagree about one test file. Stands because C22 keeps two tests that C55 has to change.
- **PR-040, MAJOR, open.** A sign-off with no branch ID can still open rounds through #1207's field. Stands because `data-model.md` rule 4 doesn't mention #1207's `earlier` count.
- **PR-041, MINOR, open.** Regenerating the payload contract leaves out the new entry fields. Stands because no fixture state holds an approval that doesn't count.
- **PR-042, MINOR, open.** The spec and `design.md` still give the old merge order. Stands because `spec.md` and `design.md` still give the old order.
- **PR-043, MINOR, open.** No step adds the limit on sign-offs to `review-round-window.md`. Stands because no plan step adds the line the accepted record calls for.
- **PR-044, MINOR, open.** The contract can't keep status from offering the agent's sign-off when another group has rounds left. Stands because `agent_sign_off_open` has no check for old rounds.
- **PR-001 to PR-035, fixed.** Each one's fix or reason is in
  `evidence/plan-review-round-1/dispositions.md`. PR-009, the BLOCKER, is fixed by C53.

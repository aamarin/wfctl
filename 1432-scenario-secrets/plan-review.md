# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 3991a15ce1026164ad52eca5a772f0ed939e0a27 | technical strategy |
| spec.md | 6abe044b1dde12eb5143ef874f6120b6fd49b244 | requirements |
| design.md | 12e7aaac853c6ddf4f8ba8fccdba8333ddd30322 | design-record index |
| research.md | 874ddbd6ff1a6de44d9217de7ddc8739ab64a754 | planning evidence |
| data-model.md | 0d16214918ef06bf374e8fb534c9b2db2fd2c1fe | planning evidence |
| quickstart.md | e22b6980cd6363fdb255da805293e3508d86fad0 | planning evidence |
| agreed-scope.md | de7903bad01cfa1988726050fa56fa857591c78a | agreed scope |
| testing-review.md | 17c25feef80a04db4c010de537357547e95ce1e8 | testing review |
| contracts/cli.md | 6c896a04c20d7d9101c8cef1902cd8d77b1351b8 | contract |
| contracts/scanner.md | absent | contract, deleted since the last review |
| docs/architecture/scenario-evidence-stays-local.md | 202c9234ae9dc44e7f8923e07fe0c1b6da62e424 | design record |
| docs/architecture/scenario-results-from-evidence.md | b64e69a55029366b3240bd9123ddebd74f384ec9 | design record |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a | design record |
| docs/architecture/design/1432-clean-finished-attempt.md | 8fb1da8c1b95e131f4d41532ecd576b52006eaa9 | design record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/contexts-are-packages.md | ea2417c58f3a66d5876039016768e3656040a9c4 | architecture record |
| test-plan.md (planned part) | fd0cbb852fd7f1963020acb4bfdb98dc7b36ab87 | test plan |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 5941dce89e9574075f8634b716a2972441f4ddb1 | base of this re-review |

## Review scope

- The design was replaced on 2026-12-31, and almost every line of `plan.md` changed. This review read all of `plan.md` against every input
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, security and trust boundaries, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the change handles credentials, private data, and runs that can overlap
- Changed since the earlier report: every input except the constitution, which is still absent. `contracts/scanner.md` was deleted
- Existing code inspected: `wfctl/core/_private.py`, `_sync.py` and `_publish.py` in `wfctl/evidence/_measure/`, the callers of the sync in `wfctl/cli.py`, `.github/scripts/check_imports.py`, and `_attempt.py`, `_cli.py`, `_look.py`, `_results.py`, and `_runner.py` in `live_scenarios/`
- Trials: one script with made-up attempts and the 258 saved examples, in a temporary folder. It covered a deleted step, a deleted mark, and the `finds_work` field. No agent session or live scenario was started, no login file was opened, and no test suite was run
- Agreed criteria: `wfctl scope check` printed `✓ acceptance-coverage: 7 of 7 agreed criteria have an obligation in the test plan`
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 5
MAJOR: 16
MINOR: 8

All 5 BLOCKER findings are carried from the testing review, and each one needs a change to `test-plan.md`. None waits for the maintainer.

1. **The plan itself:** PR-055 to PR-061 are about `plan.md` and its planning files. Most of them are about records that outlive the code or the run that wrote them.
2. **The test plan:** PR-042 to PR-054, PR-025, and PR-033 are carried from the testing review.
3. **Earlier findings:** 39 of the 41 are fixed, and PR-039, PR-040, and PR-041 are now among them. PR-025 and PR-033 are open again, since the new test plan has the same gaps.

## Findings

### PR-001: The runner cuts text before the removal, so part of a secret can be stored

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md` § `record.json`: no field holds text from a session, so a cut value can't leave the machine
  - `plan.md` § Part 2, item 2: evidence is saved as the session left it, and nothing is removed from it
- Finding: As first reported: The runner cuts these texts before it searches them. If the cut falls inside a secret, neither the removal nor the second search finds the full value, so the attempt reads as clean and the rest of the secret is stored. The record of started programs has the same kind of cut, since `RECORDER` passes `-s 65536`.
- Why it matters: Most of a live token would reach the state folder and be pushed, with no marker and no message. The threat model accepts a secret that the agent split. Here, the runner splits it.
- Suggested response: Fixed. Nothing is searched, so a cut can't hide anything from a search.
- Corroborated by: requirements and traceability, security and reliability

### PR-002: The plan doesn't say what happens when an attempt breaks while its sessions run

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Why an attempt has no full evidence: gives `not set up`, `broke off`, and `not written`, keeps the files that were saved, and says that the attempt doesn't count
- Finding: As first reported: Step 3 has no failure path. Three failures can happen there after a session was paid for: the watcher can't save a file, a later session's setup fails, or the known secrets can't be read before a later session. No reason in the list fits the first two. The plan also doesn't say whether the attempt is stored as stopped early or discarded, or whether the run goes on.
- Why it matters: Two implementers would choose differently, and one of the choices loses paid evidence. Today, `run` catches these errors and prints their text, which FR-013 no longer allows.
- Suggested response: Fixed. PR-046 covers the missing tests for these reasons.
- Corroborated by: adversarial implementation and verification

### PR-003: The second search isn't given the values that gitleaks found

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the code this was about, the second search
- Finding: As first reported: As the calls are written, `verify` gets the list from before the removal, unless `clean` changes `known` in place. The plan doesn't say that it does.
- Why it matters: The second search would miss a leftover copy in a form gitleaks can't read, such as `strace`'s escapes.
- Suggested response: Fixed. The plan of 2026-12-31 has nothing left for it to apply to.
- Corroborated by: adversarial implementation and verification

### PR-004: Ctrl-C while an attempt is cleaned also ends gitleaks

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the code this was about, `_cleaning.py` and its calls to gitleaks
- Finding: As first reported: A terminal sends Ctrl-C to every program in the runner's group. The runner handles it, but gitleaks and `git cat-file` would end, and the search would count as failed.
- Why it matters: A second Ctrl-C during the cleaning discards a paid attempt that the design says is kept.
- Suggested response: Fixed. The plan of 2026-12-31 has nothing left for it to apply to.
- Corroborated by: single reviewer

### PR-005: The new stop reason `no login` isn't in the plan's list of changes

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `live_scenarios/_look.py`, `STOPS`: has `no login`, and the plan keeps it
  - `data-model.md` § `record.json`: "Why it stopped" is a name from a list
- Finding: As first reported: The report fails on a stored attempt that stopped for this reason. The run would also go on, and FR-018 says it has to stop.
- Why it matters: The change is small, but the plan and the data model don't show it.
- Suggested response: Fixed. The code has the reason, and Part 1 doesn't delete it.
- Corroborated by: single reviewer

### PR-006: Replacing an ID doesn't cover the files that are named by it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the code this was about, the replacement of IDs in saved files
- Finding: As first reported: If a saved version loses a secret, `files.jsonl` gets the new ID while the file keeps its old name.
- Why it matters: The check then can't find the version, so it waits for the maintainer for no reason. C10 would probably show this.
- Suggested response: Fixed. The plan of 2026-12-31 has nothing left for it to apply to.
- Corroborated by: single reviewer

### PR-007: The pass's own Git call doesn't say that it keeps today's protections

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the code this was about, the cleaning's own Git call. `GitData` keeps its protections
- Finding: As first reported: R5 replaces `GitData.objects` and doesn't mention its environment. It also doesn't say which files under `objects/` are expected, such as a pack's index or a commit graph.
- Why it matters: Without the protections, a repository the agent configured could start a program with the maintainer's environment. Without the list, an ordinary `git gc` could make an attempt impossible to store.
- Suggested response: Fixed. The plan of 2026-12-31 has nothing left for it to apply to.
- Corroborated by: security and reliability

### PR-008: The home folder is per attempt in the plan and per session in the spec

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 4: each session's home stays in the temporary folder
  - `live_scenarios/_runner.py`, `_set_up`: makes a home for each session number, and the plan keeps it
- Finding: As first reported: In an attempt with two sessions, the second one finds the first one's Claude files in its home. Build commands also use that folder before the first session.
- Why it matters: The second session could read what the first one left. The messages of one session do need to share a home, since `--resume` reads the transcript there.
- Suggested response: Fixed. The code already does this.
- Corroborated by: requirements and traceability

### PR-009: A read-only folder stops the deletion

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `live_scenarios/_runner.py`, `_CLEANUP` and `delete`: both make folders writable before they delete them, and the command stops after a minute
  - `plan.md` § Part 2, item 4: the command now deletes only the temporary folder
- Finding: As first reported: If a session leaves a read-only folder, `shutil.rmtree` and `rm -rf` both fail. The plan has no path for a failure in step 7, and the cleanup command would repeat forever.
- Why it matters: Raw files would outlive the runner, which FR-019 rules out. It takes an unusual session to cause it.
- Suggested response: Fixed. The code already does this.
- Corroborated by: security and reliability

### PR-010: Nothing runs gitleaks on the scenarios' own starting repositories

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the code this was about, the search with gitleaks
- Finding: As first reported: Every attempt saves its starting repository. If gitleaks reports ordinary text in a committed file there, every attempt at that scenario is discarded after it's paid for.
- Why it matters: L1 and L2 say that ordinary work has to get through, and no offline test covers the repositories a real run uses.
- Suggested response: Fixed. The plan of 2026-12-31 has nothing left for it to apply to.
- Corroborated by: single reviewer

### PR-011: The kill case passes with a session that has no child program

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` § R6: the cleanup command ends `strace`, which has `--kill-on-exit`
  - `test-plan.md` § Cases, C21: changes the existing test, whose stand-in starts a background program and one with `setsid`
  - `live_scenarios/_runner.py`, `_CLEANUP`: finds the recorder by the temporary folder in its command line. This still matches once evidence moves, since `--add-dir` names a folder there
- Finding: As first reported: Carried from TR-001. C28 can pass while a real session's commands outlive the runner. The case is blind to it, and the command in the plan causes it. `setpriv` ends only the first process. With `-DD`, that process isn't the recorder, so `--kill-on-exit` never takes effect.
- Why it matters: FR-019, SC-004, and I7 need the session to end when the runner is killed. A command that survives keeps the Claude token in its environment and can go on writing files.
- Suggested response: Fixed. TR-001 is fixed in the testing review.
- Corroborated by: testing review, and this review's trial

### PR-012: No case watches the state folder between the end of a session and the second search

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the clean copy in the state folder
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-002. Code that copies the attempt to `.partial`, searches it there, and deletes it on a failure passes every case.
- Why it matters: A sync in that moment pushes files nobody searched, and Git history keeps them.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-013: No case has the second search find a secret

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the second search
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-003. A second search that ignores what it finds passes every case.
- Why it matters: The last check before an automatic push could do nothing, and no test would show it.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-014: No case shows that the GitHub login and the refresh token are removed

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search for known logins
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-004. No case uses the GitHub login or the refresh token as the secret to remove.
- Why it matters: Code that never reads the GitHub login passes. A token in GitHub's usual format would hide the gap, since gitleaks finds it alone.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-015: Several cases don't say which search has to find the secret

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, both searches
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-005. C8 and C38 don't say that their token is one only gitleaks knows. C3 to C5 don't say that gitleaks can't find their known secret.
- Why it matters: Each case can pass because of the other search while the protection it's meant to test is missing.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-016: The removal cases skip four places and don't check that the attempt was stored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the removal of secrets
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-006. C3 leaves out `calls.jsonl`, the refused commands in `outcome.json`, `refused-save.tar.gz`, and the evidence in `steps/`. No removal case expects a stored attempt with its marker.
- Why it matters: A runner that refuses every attempt with a secret passes, and so does a leak in one of those places.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-017: C4's forms can all be the same text

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search for encoded forms
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-007. For a token with only letters, digits, `-`, and `_`, the JSON, `strace`, and URL forms match the plain one.
- Why it matters: C4 can pass when three forms are never searched.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-018: No case tests the 8-character limit

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the length limit
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-008. No obligation or case mentions length.
- Why it matters: A limit of 20 would pass every case and save a 12-character password.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-019: C12 doesn't match how the search runs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search with gitleaks
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-009. One call covers all files, so there's no first or middle file. C12 also doesn't say how the search fails.
- Why it matters: A search that reads an empty or cut-off answer as "nothing found" passes. T1 names that threat.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-020: No case checks the reason or the message for an attempt that isn't stored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes four of the reasons this was about
  - `data-model.md` § Why an attempt has no full evidence
- Finding: As first reported: Carried from TR-010. The cases check the state folder and the cost. None checks the fixed reason, the printed line, or the report.
- Why it matters: A runner that discards a paid attempt without saying so passes, and AC3 requires it to say so.
- Suggested response: Fixed for the first design. PR-046 and PR-047 cover the same kind of gap in the new test plan.
- Corroborated by: testing review

### PR-021: Three obligations have only unit cases

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the comparison of raw and clean results
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-011. Nothing shows that the runner calls the comparison, or that it refuses an attempt with a file it can't open.
- Why it matters: The false passes in T2 could be stored while C18 and C19 pass.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-022: C24 doesn't test two addresses on one remote

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, `_destination.py`, the check of the state repository's addresses
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-012. C24 doesn't say where the second address is, and no case has an address in the three settings that R11 names.
- Why it matters: A runner that reads only each remote's first push address passes, and a public second address is missed.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-023: C16 and C34 don't check that the message leaves the value out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search of a note
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-013. C16 checks only that a note is refused, and C34 only that the run stops or the attempt isn't stored.
- Why it matters: A refusal that repeats the note prints the secret, and every case passes.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-024: C1 doesn't show that a session gets only the listed variables

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C1: keeps the test that compares every variable's name with the list
  - `tests/test_live_scenarios_storing.py`, `test_a_session_gets_the_listed_variables_and_no_others`
- Finding: As first reported: Carried from TR-014. One unlisted variable is tested, not the full set.
- Why it matters: A longer list of dropped names passes C1, and `DATABASE_URL` would still reach a session.
- Suggested response: Fixed. TR-014 is fixed in the testing review.
- Corroborated by: testing review

### PR-025: C28 doesn't name the steps where it kills the runner

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C21: changes `test_a_killed_runner_leaves_no_program_and_no_raw_file` and names no step
  - `spec.md` § User Story 4: "Kill the runner at each step", and § SC-003: "30 kills at random moments"
  - `plan.md` § Part 1: deletes the code behind three of the test's seven steps
- Finding: Carried from TR-015, which is open again. The first design's plan had fixed this, and the new test plan has the same gap in C21, which replaced C28. No case or completion criterion has SC-003's 30 kills.
- Why it matters: The new steps, such as writing the record, could be left out, and nobody would see it from the plan.
- Suggested response: Name C21's steps, with one while the record is being written. Add the 30 kills as a case or a completion criterion.
- Corroborated by: testing review

### PR-026: O10 doesn't list C28

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations and § Cases: both tables were replaced, and every obligation and case names the other
- Finding: As first reported: Carried from TR-016. The two tables disagree.
- Why it matters: A reader who checks O10 by its row misses the case for a killed runner.
- Suggested response: Fixed. TR-016 is fixed in the testing review.
- Corroborated by: testing review

### PR-027: A cut piece of a login can be stored, and nobody has decided whether that is allowed

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the removal of pieces of a login
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-017. The plan accepts a piece of a secret that Claude Code cut, and the record accepts only one that the agent split. A transcript line cut off when a session is ended has the same result. The plan says that only the short-lived Claude token could be cut, but an agent can also open the maintainer's login files by full path. The fix for PR-001 added the risk without a decision. The cut transcript line was there before.
- Why it matters: Every case can pass while most of a live login is pushed with no marker and no message.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review
- Repeats: PR-001 (cut secret)

### PR-028: C7 can pass without the second read of the logins

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the second read of the logins
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-018. C7 doesn't say that neither gitleaks nor our Claude pattern knows the two values. No earlier fix caused this. The first testing review missed it.
- Why it matters: A runner that reads the logins only once passes, and a renewed login in another format would be saved.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review
- Repeats: PR-015 (which search finds the secret)

### PR-029: C44 leaves out other logins in the same two files

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search for known logins
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-019. C44 covers the two named Claude fields and one GitHub account. No earlier fix caused this. It's what remains after the fix for PR-014.
- Why it matters: If an agent prints either file, a login for another service or a second account could be pushed, and every case would pass.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review
- Repeats: PR-014 (login source not tested)

### PR-030: No case puts a token in the repository's Git settings

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the removal of secrets from an archive
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-020. The record's example for I3 writes a token to `.git/config` in the saved archive, and no case has a secret there. No earlier fix caused this.
- Why it matters: The pass handles a Git folder separately, so code that skips `config` passes every case and pushes the record's own example.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review
- Repeats: PR-016 (place not tested)

### PR-031: No case has a secret in a file under `objects/` that Git doesn't list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search under `objects/`
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-021. No case has a leftover `tmp_obj_*` file, or a secret in a `.keep` file or in `info/`. The fix for PR-007 caused part of this, because its list of expected files reads as if those aren't searched. The missing case for a leftover was there before.
- Why it matters: A leftover is compressed, so a search of its bytes finds nothing. Code that skips it passes every case and pushes the secret.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review

### PR-032: No case shows that the messages of one session share a home folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C1: keeps `test_each_session_starts_with_an_empty_home`, which sends two messages in one session and finds what the first one left
- Finding: As first reported: Carried from TR-022. C2 checks only that two sessions don't share a home. The fix for PR-008 caused this.
- Why it matters: Code that makes a new home for each message passes C2, and then `--resume` fails in a paid run of scenario 10 or 11.
- Suggested response: Fixed. TR-022 is fixed in the testing review.
- Corroborated by: testing review

### PR-033: No case runs without `pkill`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/cli.md` § Problems that stop a run: "`strace` or `pkill` is missing"
  - `test-plan.md` § Cases, C23: covers only the login tests and the plan's lines
- Finding: Carried from TR-023, which is open again. The first design's plan had fixed this, and the new test plan has the same gap. The existing test uses `gitleaks` as its other value, so it could be deleted with the gitleaks tests.
- Why it matters: The cleanup runs after the runner is gone, so nobody sees its error. Without `pkill`, a killed run's session could go on with a live login.
- Suggested response: Name that test as kept for `pkill`, and use `strace` in place of `gitleaks`.
- Corroborated by: testing review

### PR-034: C51 leaves out `not set up` and the cost

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases: C51 was replaced
- Finding: As first reported: Carried from TR-024. C51 covers three of the table's four rows and doesn't check the cost. The fix for PR-002 caused this.
- Why it matters: A failed setup could still print the error's text, and a paid attempt could be recorded as costing nothing.
- Suggested response: Fixed for the first design. PR-046 covers `not set up` and the cost in the new test plan.
- Corroborated by: testing review

### PR-035: O14 doesn't list C34

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations and § Cases: both tables were replaced and agree
- Finding: As first reported: Carried from TR-025. The fix for PR-023 caused this.
- Why it matters: A reader who checks O14 by its row misses the case for a login file's text.
- Suggested response: Fixed. TR-025 is fixed in the testing review.
- Corroborated by: testing review
- Repeats: PR-026 (test plan tables disagree)

### PR-036: The plan discards a finished session when the next one can't be set up

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `data-model.md` § Why an attempt has no full evidence: `not set up` covers only the attempt's first session
  - `live_scenarios/_runner.py`, `_attempt`: a later session that can't be set up ends the attempt with `no setup`, and its evidence stays
- Finding: As first reported: The plan's reason for discarding is that a check could read missing evidence as something the agent didn't do. That holds when the watcher or the transcript can't save a file. It doesn't hold here, because the first session's evidence is complete before the second setup starts. The accepted record keeps an attempt that stops early. The fix for PR-002 caused this.
- Why it matters: A paid session is lost, along with any failure it showed. The agent can cause it too, since setup reads and commits in the repository the agent just changed, such as a damaged `.claude/settings.json`. The run would then hide a failure the record says to report.
- Suggested response: Fixed. The code already does this, and the plan keeps it.
- Corroborated by: single reviewer; the requirements lens and the architecture lens both found it

### PR-037: The replacement table leaves out `design.md`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md`: the replacement table is gone, since every planning file was rewritten on 2026-12-31
- Finding: As first reported: Two parts of `design.md` differ from the plan. The text of Part 5 explains the `setpriv` one, and nothing explains the reasons. The fixes for PR-002 and PR-011 caused this.
- Why it matters: The plan says which file is right only for the rows in the table. A reader of `design.md` could leave `broke off` out of the fixed list.
- Suggested response: Fixed. PR-066 covers lines that are out of date now.
- Corroborated by: single reviewer
- Repeats: PR-005 (planning files out of step)

### PR-038: Base64 output with line breaks isn't found, so a whole login can be stored

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1: deletes what the case tested, the search for encoded forms
  - `test-plan.md` § Cases: the case was replaced on 2026-12-31
- Finding: As first reported: Carried from TR-026. Both `plan.md` and `test-plan.md` need a change. An implementer who follows Part 1 and the data model exactly builds a search that misses the threat model's own example. The runner's Claude pattern doesn't make up for it, since each line decodes alone to about half the token. No earlier fix caused this. Both earlier reviews missed it.
- Why it matters: It breaks AC2, FR-004, and I2. An ordinary command puts the live Claude login in the transcript, the second search passes, and the login is pushed to the state repository with no marker and no message.
- Suggested response: Fixed. Its testing review finding is fixed too, since the new plan has nothing of this kind to test.
- Corroborated by: testing review
- Repeats: PR-017 (an encoded form not tested)

### PR-039: C16 doesn't show O14

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations and § Cases: both tables were replaced. O13 and O14 each list the case that shows them
  - `testing-review.md` § TR-027: fixed
- Finding: As first reported: Carried from TR-027. The fix for PR-035 added C16 to O14's row and left C16's row as it was.
- Why it matters: A reader who checks C16 by its row doesn't see that it also covers FR-013's rule about messages. The case itself already checks that rule, so nothing goes untested.
- Suggested response: Fixed. The rows it was about are gone.
- Corroborated by: testing review
- Repeats: PR-035 (test plan tables disagree)

### PR-040: The piece rule can treat an ordinary web address as a login

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: moves only the session's token, the login file's path, and `NoLogin` to `_login.py`, and deletes the rest of `_secrets.py`, which has the piece rule
- Finding: As first reported: The plan assumes that every value it takes from Claude's login file is a login. If one is a web address, its first 16 characters can match ordinary addresses. For example, `https://github.c` would match every GitHub address in the installed skills. The fix for PR-027 caused this.
- Why it matters: It could break L1 and L2, which let ordinary work through. The attempt would be stored with markers in ordinary text, or discarded after it's paid for if the address is in Git history. No secret would leak, and the printed line would show it. It happens only if the maintainer's file has such a value and it matches, which this review couldn't show.
- Suggested response: Fixed. No rule looks for pieces of a login anymore.
- Corroborated by: single reviewer. The testing review noted it under Disagreements and didn't make it a finding

### PR-041: C58 tests a split login from only one starting position and with only newlines

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 1: deletes the search for encoded forms
  - `testing-review.md` § TR-028: fixed
- Finding: As first reported: Carried from TR-028. C58 shows the record's own example and not the whole rule. No case has a line break in the other two base64 alignments, at another place in the login, or with a carriage return. No earlier fix caused the gap. It's what remains after the fix for PR-038, which added C58. Split logins had no case before that.
- Why it matters: A session that runs `env | base64` puts other text before the login. A search that handles only C58's layout passes every planned case and pushes the whole encoded login with no marker. The rule in `plan.md` is right, so this isn't a BLOCKER.
- Suggested response: Fixed. C58 and the search it tested are gone. The maintainer had deferred this one.
- Corroborated by: testing review; this review confirmed it from the text of C4, C58, and Part 1
- Repeats: PR-038 (an encoded form not tested)

### PR-042: C22 keeps a test that kills nothing and contradicts C17

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C22: keeps `test_a_killed_run_says_that_its_attempt_started`, which finishes a run and then deletes the attempt's folder
  - `test-plan.md` § Cases, C17: expects the recorded result for a run whose evidence was deleted
  - `spec.md` § FR-021 and § FR-022
- Finding: Carried from TR-029. C22 and C17 expect different reports from the same files. Nothing shows what a report says after a real kill. PR-058 covers the part of this that the plan leaves undefined.
- Why it matters: No code passes both cases. A report could judge incomplete evidence, or say that a paid attempt never started.
- Suggested response: Change C22 to report on a run that C21 killed. Expect that the attempt started, that its cost is unknown, and that it isn't a pass.
- Corroborated by: testing review; this review read the test and confirmed it

### PR-043: No case shows that a report with the evidence here runs today's checks

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C16, C17, C18, and C20: none reports on whole evidence
  - `plan.md` § Part 5, item 1
  - `live_scenarios/_cli.py`, `_report`: prints the saved results today and runs no check
- Finding: Carried from TR-030. Code that keeps today's report and adds the label "checked again here" passes every case.
- Why it matters: An old result would read as confirmed by the current checks. The label exists to prevent that.
- Suggested response: Add a case that changes a check after the run and then runs a report. Expect the new result, the label, and no change to a saved file.
- Corroborated by: testing review; this review confirmed it in the code

### PR-044: No case reads a valid record on a machine without the evidence

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `docs/architecture/scenario-evidence-stays-local.md` § Must let through, L1
  - `test-plan.md` § Cases, C17: the record is still in the private folder, and C9: expects a refusal
  - `plan.md` § Part 4, item 5
- Finding: Carried from TR-031. No case reports or compares a record that is only in the private repository's clone.
- Why it matters: Code that never reads the clone passes every case, and a second machine could then show nothing.
- Suggested response: Add a case with a valid record in the clone and nothing for that run in the private folder. Expect a report and a comparison that use it.
- Corroborated by: testing review

### PR-045: No case sends a record that changed after it was sent

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-014
  - `test-plan.md` § Cases, C10, C13, and C15
  - `wfctl/evidence/_measure/_publish.py`, `_goes`: asks `may_replace` only when the remote has a different copy
- Finding: Carried from TR-032. C10 and C13 never reach `may_replace`, and C15 passes if it always answers no. PR-059 covers a problem in the rule itself.
- Why it matters: Every recheck after the first send could stay on this machine, and two machines couldn't compare runs.
- Suggested response: Add a case that sends a run, checks it again with a changed check, and expects both results in the private repository. In C15, also use a start and a cost that this machine doesn't have.
- Corroborated by: testing review; this review confirmed it in the code

### PR-046: Nothing covers an attempt with missing evidence

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `data-model.md` § Why an attempt has no full evidence: `not set up`, `broke off`, and `not written`
  - `spec.md` § Edge Cases: a full disk
  - `test-plan.md` § Obligations and § Cases: none of these
- Finding: Carried from TR-033. No obligation or case covers the three reasons, or a full disk while the record is written.
- Why it matters: Incomplete evidence now stays where a recheck can judge it, so a check could record a false pass or a false failure.
- Suggested response: Add an obligation, with a case for each reason and one for a full disk while the record is written. Expect the reason, the cost, the saved files, and an attempt that never counts.
- Corroborated by: testing review

### PR-047: C8 doesn't check the message or a failure partway through a run

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `agreed-scope.md` § Acceptance criteria, the third one: "and the runner says so"
  - `test-plan.md` § Cases, C8: checks only what the record keeps, at unit level
  - `contracts/cli.md` § After a run or a recheck
- Finding: Carried from TR-034. No case checks that the runner names the field and leaves the value out, or that the other attempts keep their results.
- Why it matters: A runner that drops an attempt's results without a word, or prints the value, passes.
- Suggested response: Add an integration case where the second of three attempts has a bad field.
- Corroborated by: testing review
- Repeats: PR-020 (reason or message not checked)

### PR-048: C2 has no check that quotes the secret and doesn't say that the record was sent

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `docs/architecture/scenario-evidence-stays-local.md` § Must keep catching, I5
  - `test-plan.md` § Cases, C2
- Finding: Carried from TR-035. A check's quoted evidence is the shortest way for session text to reach the record, and C2 leaves it out. C2 also searches the private repository without saying that anything arrived there.
- Why it matters: A leak through a check's quote passes. If the send was refused, the search passes too.
- Suggested response: In C2, add a check that quotes the secret and one that breaks with it in its error. Expect the record in the private repository before searching it.
- Corroborated by: testing review
- Repeats: PR-030 (place not tested)

### PR-049: C2 doesn't show that the runner writes nothing in the state folder

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-010
  - `test-plan.md` § Cases, C2: checks only that the secret isn't there
  - `live_scenarios/_cli.py`, `results_root`: puts every run there today
- Finding: Carried from TR-036. A runner that still writes `run.json` or a copy of the record there passes C2.
- Why it matters: The state repository would get the costs, which `measurements-stay-private.md` keeps out of it.
- Suggested response: Compare the files in the state folder before and after the run, the recheck, and the send.
- Corroborated by: testing review

### PR-050: C11 leaves out two of the sync's checks

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-012: "every check that sync makes"
  - `test-plan.md` § Cases, C11
  - `wfctl/evidence/_measure/_sync.py`, `_share_commits` and `inherited_git_location`
  - `plan.md` § Source Code: promises "one new test for the shared checks", and no case is that test
- Finding: Carried from TR-037. C11 has no repository that shares commits with one of the three, and no run with Git's hook variables set.
- Why it matters: A new function with a shorter list of checks passes. A local clone of the spec store could then get the records.
- Suggested response: Add both to C11, or add the promised test as a case.
- Corroborated by: testing review

### PR-051: C19's expected results contradict design.md

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C19: "Only the last kind compares nothing"
  - `design.md` § Recorded and checked again: with both sets of evidence and any checks, the runner compares the counts
- Finding: Carried from TR-038. Read one way, C19 expects a refusal where design.md expects a comparison. Read the other way, it allows a comparison of results from different checks.
- Why it matters: The case could enforce the wrong behavior, or allow T2.
- Suggested response: List C19's six combinations with the result of each.
- Corroborated by: testing review

### PR-052: C18 and C19 leave out changed evidence in a comparison and the labels

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `agreed-scope.md` § Acceptance criteria, the sixth one
  - `test-plan.md` § Cases, C18 and C19
- Finding: Carried from TR-039. No case compares a run whose evidence changed, and none checks the label on each side. C18 doesn't say that the recorded result still shows.
- Why it matters: A comparison that never checks the digest passes, so changed evidence would count as checked again.
- Suggested response: Add a run with changed evidence to C19, and check both labels. In C18, expect the recorded result too.
- Corroborated by: testing review

### PR-053: No case compares records whose setup or model differs

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `docs/architecture/scenario-results-from-evidence.md` § When two results can be compared
  - `test-plan.md` § Cases, C19
  - `live_scenarios/_results.py`, `differences`: reads the setup from the evidence today
- Finding: Carried from TR-040. C19 varies only the evidence and the version of the checks.
- Why it matters: A comparison from records that skips the setup check passes, and a changed model would look like a change in wfctl's instructions.
- Suggested response: Add a case with a different value for each of the four, one with two records that both say `other`, and one with two that say `not shown`.
- Corroborated by: testing review

### PR-054: C23 keeps login tests that expect the first design's behavior

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C23: names no test
  - `tests/test_live_scenarios_storing.py`: some login tests expect a marker, the reason "search failed", or a check of the GitHub login
- Finding: Carried from TR-041. Several of the tests that C23 keeps can't stay as they are.
- Why it matters: Keeping one of them keeps code that reads the maintainer's GitHub login. Dropping a whole test could lose the check before each later attempt.
- Suggested response: Name each login test, and say whether it's kept, changed, or deleted.
- Corroborated by: testing review

### PR-055: Old records can't be read once a check or a known failure leaves the code

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md` § `record.json`: a variant and a check are "A name in the runner's code", a known failure is "An issue number from the runner's code", and a reader refuses a record with "a value that breaks its rule"
  - `plan.md` § Part 3, item 3: `read` applies the same rules
  - `live_scenarios/_results.py`, `judge`: keeps the results of checks "that were renamed or removed after they failed here"
  - `live_scenarios/scenarios/s04.py`, `s10.py`, and `s11.py`: tie checks to #912, #1207, and #1246. A fixed issue's number is removed from the code
  - `docs/architecture/scenario-results-from-evidence.md` § Consequences, item 2: an older runner reads a newer run
- Finding: The rules use the lists in the runner that's reading, and the plan doesn't say what happens to a name that another version wrote. Every branch shares the private folder, so a branch without a new check would also refuse the records of a branch that has it.
- Why it matters: Read literally, one renamed check or one fixed issue makes every older record that names it unreadable, with its costs. Comparing over time is the reason records exist. Accepting any name instead would let text through.
- Suggested response: Decide how a reader treats a name it doesn't know. One choice is a list that only grows, with a test that no name is ever removed. Another is to have the reader leave out that check's result, say so, and keep the rest.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-056: The record and the steps folder both hold the history, and nothing says which one counts

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `data-model.md` § The digest: leaves out `steps/`
  - `live_scenarios/_results.py`, `result_of`: a failure in an earlier step counts until a check finds a pass, and it reads those steps from `steps/`
  - `live_scenarios/_attempt.py`, `steps`: checks each step file by itself, and doesn't notice one that's gone
  - `plan.md` § Ownership: doesn't list the history
  - `spec.md` § FR-019
- Finding: Each recheck goes in `steps/` and in the record. The digest covers neither copy, and the plan doesn't say which one a report reads or what happens when they differ. In a trial with a made-up attempt, deleting the step file with the failure changed the result from "fail" to "not run". Its digest would still match.
- Why it matters: A report could say "checked again here" while a failure that still counts is missing. The next recheck could then write the record without it, which FR-019 rules out.
- Suggested response: Name one owner for the history. For example, the record owns it, `steps/` only adds quotes, and a step that's in one and not the other reads as changed evidence.
- Corroborated by: architecture and boundaries, security and reliability

### PR-057: Deleting evidence as the design says to stops its record from ever being sent

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md` § Keeping and losing evidence, item 2: delete "everything in its folder except `record.json`"
  - `data-model.md` § The private folder: `.written-by/` is in that folder
  - `plan.md` § Part 4, item 2: offers "only runs that this checkout alone marked"
  - `wfctl/core/_private.py`, `recorded_checkouts`: gives an empty list when the folder is gone
  - `spec.md` § FR-014 and § FR-024
- Finding: The instructions delete the mark that lets a record be sent. In a trial with the existing functions, a run passed the sync's test for marks before the deletion and failed it after. `run.json` goes too, so a report has to work from the record alone.
- Why it matters: A run that wasn't sent before the deletion stays on this machine for good, for example if the maintainer names a repository later. If the machine is then lost, its results and costs are lost too. The README would repeat the instructions.
- Suggested response: Tell the maintainer to keep `.written-by/` too, or to delete only the attempts' folders. Add an unsent run to C17.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-058: The data model has no form for an attempt that started and never ended

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md` § Part 3, item 4: writes the record when an attempt starts, and § Part 2, item 3: computes the digest after the last session and the first checks
  - `data-model.md` § `record.json`: a reader refuses "a missing field", and the digest is "A SHA-256 the runner computed"
  - `data-model.md` § Labels: has no row for evidence with no digest
  - `data-model.md` § Why an attempt has no full evidence: no reason for a killed runner
  - `spec.md` § FR-017 and § FR-022
- Finding: At the start, the digest, the results, and the cost don't exist yet. The data model doesn't say how the record shows that. After a kill, the evidence is here and nothing can vouch for it. The plan doesn't give its label or say whether a recheck is refused.
- Why it matters: Two implementers would choose differently. One would write a record that its own reader refuses. Another would let a recheck judge half an attempt.
- Suggested response: Say which fields can be unknown until an attempt ends. Give a killed attempt a label, and say that a recheck refuses it. PR-042 covers the test.
- Corroborated by: adversarial implementation, risk and recovery

### PR-059: A record that's sent while its run is going can block the finished one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md` § Part 4, item 2: offers each run's record, and item 3: replaces a copy only if "every start, result, and cost" in it is also in ours
  - `data-model.md` § `record.json`: a cost can be unknown
  - `live_scenarios/_cli.py`, `_say`: a run "goes on in the background"
  - `plan.md` § Part 3, item 4: a run and a recheck both write the whole record
- Finding: A recheck or a second run that ends while another run is going sends that run's unfinished record. Its cost is still unknown there. Once the run ends, the unknown cost isn't in our copy, and the plan doesn't say whether that counts as missing. The plan also doesn't say what happens when a recheck and a run write one record at the same time.
- Why it matters: Read literally, the private repository keeps the unfinished record for good, and the runner says that the other copy has results this machine doesn't. Two writers can also lose a result, although each file is written whole.
- Suggested response: Offer only runs that have ended or whose runner is gone. Say that a known cost may replace an unknown one. Refuse a recheck of a run that's still going, or lock the record while it's written.
- Corroborated by: adversarial implementation, security and reliability

### PR-060: The record leaves out a field that a result depends on

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `live_scenarios/_results.py`, `judge`: for an attempt that was locked out, it reads `finds_work` from each step
  - `data-model.md` § `record.json`: lists "locked out" and not `finds_work`, and a reader refuses a field that isn't listed
  - `docs/architecture/scenario-evidence-stays-local.md` § Must let through, L1
  - `research.md` § R3: the trial used "fields like these"
- Finding: A finished attempt whose last command was refused passes only if every check that looks for work passed. In a trial with a made-up attempt, the result was "pass" with that field and "not run" without it. Only 2 of the 258 saved examples were locked out. For both, dropping the field left the result the same, so C16 wouldn't show the gap.
- Why it matters: A recorded result can differ from the one the evidence gave. L1 and SC-002 rule that out.
- Suggested response: Add the field as a yes or no, and add an example for C16 that's locked out and passes. Then compare the data model with every value `judge` and `result_of` read.
- Corroborated by: requirements and traceability, verification

### PR-061: The plan's one new function can't give the lines the command has to print

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `contracts/cli.md` § The plan: before a run, says whether the repository passes or why it's refused
  - `plan.md` § Part 4, item 1: `send_beside_measurements` checks and sends in one call
  - `wfctl/evidence/_measure/_sync.py`: `measurement_repo` finds a tracked setting only, and `_problem` is private
  - `wfctl/cli.py`, `_state_repos`: works out `state_repos` from session continuity, and says that "evidence can't import it"
  - `plan.md` § Source Code: names only `_sync.py` in `wfctl/evidence/`
- Finding: FR-023 needs an answer before the first session, without sending anything. No planned function gives one. The plan also doesn't say where the runner gets `state_repos`. An empty list would skip the check for the state repository with no message. `check_imports.py` reads only `wfctl/`, so it allows any import from `live_scenarios/` and won't show a wrong one.
- Why it matters: An implementer has to reach into a private function, write a second check, or leave the line out. FR-012 rules out the second.
- Suggested response: Add a function that only checks, and have the send use it. Say where `state_repos` comes from. List the two `__init__.py` files that export both functions.
- Corroborated by: architecture and boundaries, dependency and feasibility

### PR-062: Two families of repeated findings have no reassessment of their own

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - This report: PR-026, PR-035, and PR-039 are fixed (test plan tables disagree), and so are PR-017, PR-038, and PR-041 (an encoded form not tested)
  - `plan.md` § Reassessment: has only `### Delivery`
  - `.agents/skills/plan-review/SKILL.md` § 6: a family with three fixed findings needs a subsection headed with its first ID
- Finding: Both families reached three fixed findings when the new plan replaced their text. The Delivery section explains the redesign, which removed the cause of the second family. It names neither family.
- Why it matters: The rule exists so that a third fix of one kind isn't made without asking why it keeps happening. The substance is mostly there already.
- Suggested response: Add `### PR-026` and `### PR-017`, each with the five answers and a choice. They can be short and point to the Delivery section. The second one is about security, so it needs only the IDs, the choice, and who has the answers.
- Corroborated by: single reviewer

### PR-063: A recheck with a bad field would drop the earlier results

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` § FR-009: the record keeps "only a predefined reason and the validated cost for that attempt"
  - `spec.md` § FR-019: a recheck never replaces an earlier result
  - `plan.md` § Part 3, item 2
- Finding: If a value from a recheck breaks its rule, FR-009 removes results that FR-019 says to keep. The plan doesn't say which one applies.
- Why it matters: Recorded results could be lost. It takes a mistake in the runner to cause it, and the steps stay with the evidence.
- Suggested response: Say that a recheck with a bad field leaves the record as it was, and that the runner names the field.
- Corroborated by: single reviewer

### PR-064: Opening the run's folder first gets around the check that a run is new

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md` § Part 2, item 1: calls `open_private_folder` on the run's folder
  - `wfctl/core/_private.py`, `_make`: creates the folder, and doesn't mind if it exists
  - `live_scenarios/_attempt.py`, `SavedRun.create`: refuses a folder that exists
  - `live_scenarios/_runner.py`, `run_name`: a time in seconds and a commit
- Finding: Once the folder is opened, `SavedRun.create` always refuses it, so that check has to change. If it's only relaxed, two runs that start in the same second share a folder. The plan also doesn't say whether a printed plan, without `--start`, creates a folder.
- Why it matters: `scenario-results-from-evidence.md` says that the runner never overwrites an attempt.
- Suggested response: Keep one step that fails if the run exists, such as creating `run.json` only if it isn't there. Say that a printed plan leaves nothing behind.
- Corroborated by: single reviewer

### PR-065: A model or effort the record can't hold is found only after the session

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `data-model.md` § `record.json`: "A full Claude model ID", and an effort from a list
  - `live_scenarios/_cli.py`, `_parser`: takes any text for `--model` and `--effort`
  - `contracts/cli.md` § Problems that stop a run: has neither
- Finding: `--model opus` or a mistyped effort breaks a rule in every attempt. The plan makes that `bad field`, once each session has been paid for.
- Why it matters: The run's results are never recorded. Its evidence and costs stay, so a report here still works.
- Suggested response: Check both before the first session, and add them to the problems that stop a run.
- Corroborated by: single reviewer

### PR-066: The plan and the design still list questions the maintainer answered

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md` § Open for the maintainer, § Constitution Check, and § Summary: both records and implementation still wait
  - `design.md` § Decisions that stay open, items 1 and 2
  - `docs/architecture/scenario-evidence-stays-local.md` and `scenario-results-from-evidence.md` § Log: both accepted on 2026-12-31
  - The branch's `session-summary.md` § In Flight: the maintainer's answer in chat on 2026-12-31 after 04:07Z covers both records, the private repository, implementation, and 2 more security rounds after this review
- Finding: The answers are recorded, with who gave them and where, but not in the plan. This isn't a BLOCKER, because nothing waits for an answer.
- Why it matters: A reader of the plan alone would stop and ask again.
- Suggested response: Write each answer under its item, with the date and the place. Tick the threat model gate, and call the records accepted.
- Corroborated by: single reviewer
- Repeats: PR-037 (planning files out of step)

### PR-067: A report or a recheck unpacks evidence outside the private folder

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md` § R5: a killed runner "would otherwise leave that copy in `/tmp`, outside the private folder"
  - `live_scenarios/_cli.py`: only `_run` changes `tempfile.tempdir`
  - `live_scenarios/_attempt.py`, `unpack`
  - `plan.md` § Part 5, item 1: a report now runs the checks too
- Finding: R5 covers a run only. A recheck, a report, and a comparison all unpack archives in the system's temporary folder. The archives are no longer cleaned.
- Why it matters: If one of them is killed, a copy of the evidence stays there, and the README won't mention it. Only the maintainer's account can read it.
- Suggested response: Use a temporary folder inside the private folder for these commands, or name this limit in the README.
- Corroborated by: security and reliability

### PR-068: A record isn't checked again before it's sent

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md` § Part 4, items 2 and 3: offers `record.json`, and reads both copies only when the private repository's differs
  - `plan.md` § Part 3: checks values when they're written and when they're read
- Finding: The first send of a run copies the file as it is on the disk. A file that was edited or damaged after it was written would be sent without a check.
- Why it matters: The record's rules are the only thing that keeps session text here. The threat model accepts an agent that sets out to rewrite the record, so this only adds a cheap safeguard.
- Suggested response: Have `offer` read each record with `read`, and leave out one that breaks a rule, with a message.
- Corroborated by: security and reliability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md § Part 1 and § Part 2, item 4 | covered by code that stays |
| FR-004, FR-007 | plan.md § Part 2 | covered |
| FR-005 | plan.md § Part 2, item 1 | covered, PR-064 |
| FR-006 | research.md § R2 | covered, PR-067 |
| FR-008, SC-001 | plan.md § Part 3 | PR-048, PR-060, PR-068 |
| FR-009 | plan.md § Part 3, item 2 | PR-047, PR-063, PR-065 |
| FR-010 | plan.md § Part 2 | PR-049 |
| FR-011 | plan.md § Part 3, item 3 | PR-055 |
| FR-012 | plan.md § Part 4, item 1 | PR-050, PR-061 |
| FR-013 | plan.md § Part 4, item 4 | covered |
| FR-014 | plan.md § Part 4, items 2 and 3 | PR-045, PR-057, PR-059 |
| FR-015 | plan.md § Part 5, item 3 | covered |
| FR-016, SC-002 | plan.md § Part 5 | PR-043, PR-044, PR-052, PR-060 |
| FR-017 | plan.md § Part 5, item 1 | PR-056, PR-058 |
| FR-018 | plan.md § Part 5, item 2 | PR-051, PR-053 |
| FR-019 | plan.md § Part 3, item 4 | PR-056, PR-059, PR-063 |
| FR-020 | plan.md § Part 1, item 1 | covered by code that stays, PR-054 |
| FR-021, SC-003 | plan.md § Part 2, item 4 | PR-025, PR-033 |
| FR-022 | plan.md § Part 3, item 4 | PR-042, PR-046, PR-058 |
| FR-023 | contracts/cli.md § The plan | PR-061 |
| FR-024 | plan.md § Order of the work | covered, PR-057 |

## Assumptions challenged

- The sync's checks can be shared. This holds. `_sync` runs the setting, the hook variables, and `_problem` before it looks at any measurement, and `publish` takes any folders of named files. PR-061 covers what the split still needs.
- `live_scenarios/` may import from `wfctl.core` and `wfctl.evidence`. This holds. `check_imports.py` reads only `wfctl/`, and the plan uses the packages.
- The code that Part 1 deletes has no other caller. This holds for `git_environment` and `git_objects`, whose only other caller is `_cleaning.py`. The names of the reasons in `_cleaning.py` are used by `_results.py` and `_runner.py`, so the ones that stay need a new home.
- Evidence can sit beside the projects' folders. This holds. `_measurement_folders` searches only inside a project's folder, and wfctl already keeps `.edits` in the same place.
- The commit in a record names the checks. This isn't always true. If the runner has uncommitted edits, the commit is wrong and only the hash is right, and the printed plan warns about edits in `wfctl/` only.
- A real session works with the short list of variables, the empty home, and the short-lived token. `plan.md` § Risks says so, and only the first live run can show it.
- The repository the maintainer names is private. The maintainer decided on 2026-12-31 that naming it is enough, and `measurements-stay-private.md` accepts the same risk.

## Reviewer disagreement

- None identified. This review confirmed TR-029, TR-030, and TR-032 in the code, and found nothing against the others.

## Strengths worth preserving

- One module writes the file that syncs, and it builds the record field by field. A reviewer can see in one place what can leave the machine.
- Measurements and records go through the same checks, so there's no second privacy check to keep in step.
- The runner opens the private folder before the first session, so a refusal costs nothing.
- The plan removes more code than it adds, and the scope lens found no addition without a requirement behind it.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

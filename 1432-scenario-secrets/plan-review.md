# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 95ee4046de356cd884d920bb997188357037a2bd | technical strategy |
| spec.md | 9ef89fcd4131d3c4015733963b9ec3f584f4fb75 | requirements |
| design.md | 5981c806ae26db040b605f4554ccb248c2bd96d4 | design-record index |
| research.md | a0d49a18b607aa2fe947533143022c3f4d646836 | planning evidence |
| data-model.md | e8084d04362ddf9966afd7b0148969d902b214f8 | planning evidence |
| quickstart.md | e22b6980cd6363fdb255da805293e3508d86fad0 | planning evidence |
| agreed-scope.md | de7903bad01cfa1988726050fa56fa857591c78a | agreed scope |
| testing-review.md | 0a9ff7fc5398fb8b594ad1f886091656e3ad9539 | testing review |
| contracts/cli.md | 1f8fe688cb65b49997af9a58a7bc901edae718af | contract |
| tasks.md | 81ccd6eb5c81cc4b5311b9aeb8968e20a5816e57 | tasks, read for the order of the work |
| delivery.md | fce68a2b141b8dca3d6bed5e123c2bc785731cc1 | delivery plan, read for the number of PRs |
| docs/architecture/scenario-evidence-stays-local.md | 202c9234ae9dc44e7f8923e07fe0c1b6da62e424 | design record |
| docs/architecture/scenario-results-from-evidence.md | b64e69a55029366b3240bd9123ddebd74f384ec9 | design record |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a | design record |
| docs/architecture/design/1432-clean-finished-attempt.md | 8fb1da8c1b95e131f4d41532ecd576b52006eaa9 | design record |
| docs/architecture/design/1245-checks-read-saved-attempts.md | 33ddc6eb007d1de28a9f424c6f637507f0cc8c60 | design record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/contexts-are-packages.md | ea2417c58f3a66d5876039016768e3656040a9c4 | architecture record |
| test-plan.md (planned part) | 499c79bd65cdfbd94e3c4e24626c51406228e7c6 | test plan |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 3991a15ce1026164ad52eca5a772f0ed939e0a27 | base of this re-review |

## Review scope

- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `testing-review.md`, and the planned part of `test-plan.md`. This review read each one in full, and all of `plan.md` against them
- Unchanged: `docs/architecture/design/1432-clean-finished-attempt.md` and the other records the earlier report listed. `contracts/scanner.md` was deleted before the earlier review, and nothing refers to it
- New rows: `docs/architecture/design/1245-checks-read-saved-attempts.md`, since the plan now relies on its exception, and `tasks.md` and `delivery.md`
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, security and trust boundaries, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the change handles credentials, private data, and runs that can overlap
- Existing code inspected: `wfctl/core/_private.py`, `_sync.py` and `_publish.py` in `wfctl/evidence/_measure/`, `_state_repos` in `wfctl/cli.py`, and `_attempt.py`, `_cli.py`, `_look.py`, `_results.py`, and `_runner.py` in `live_scenarios/`, at b9d61269
- Trials: none. No test, agent session, or live scenario was started
- Agreed criteria: `wfctl scope check` printed `✓ acceptance-coverage: 7 of 7 agreed criteria have an obligation in the test plan`
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 8
MINOR: 5

No BLOCKER findings identified in this review.

1. **Earlier findings:** all 29 that were open are fixed: PR-025, PR-033, and PR-042 to PR-068. Every finding from the earlier report is now fixed.
2. **The plan itself:** PR-079 to PR-081 are new. PR-079 matters most, since a recheck from another branch could drop a recorded result.
3. **The test plan:** PR-069 to PR-078 are carried from the testing review. PR-070 also needs a change in `data-model.md`, because its rule refuses a record that FR-009 requires.
4. **Caused by earlier fixes:** 10 of the 13 open findings, which are all except PR-071, PR-075, and PR-081.

## Findings

### PR-001: The runner cuts text before the removal, so part of a secret can be stored

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md` § `record.json`: no field holds text from a session, so a cut value can't leave the machine
  - `plan.md` § Part 2, item 4: evidence is saved as the session left it, and nothing is removed from it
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
  - `plan.md` § Part 2, item 6: each session's home stays in the temporary folder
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
  - `plan.md` § Part 2, item 6: the command now deletes only the temporary folder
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
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C21: names five steps, with one while the record is written
  - `test-plan.md` § Completion criteria, item 5: the 30 kills
  - `testing-review.md` § TR-015: fixed
- Finding: As first reported: Carried from TR-015, which is open again. The first design's plan had fixed this, and the new test plan has the same gap in C21, which replaced C28. No case or completion criterion has SC-003's 30 kills.
- Why it matters: The new steps, such as writing the record, could be left out, and nobody would see it from the plan.
- Suggested response: Fixed. C21 names its steps, and a completion criterion has the 30 kills.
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
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C37: keeps `pkill`, and `strace` replaces `gitleaks`
  - `testing-review.md` § TR-023: fixed
- Finding: As first reported: Carried from TR-023, which is open again. The first design's plan had fixed this, and the new test plan has the same gap. The existing test uses `gitleaks` as its other value, so it could be deleted with the gitleaks tests.
- Why it matters: The cleanup runs after the runner is gone, so nobody sees its error. Without `pkill`, a killed run's session could go on with a live login.
- Suggested response: Fixed. C37 names the test and both programs.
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
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C22: reports on each run that C21 killed, and C17 has the deleted evidence
  - `data-model.md` § Labels: has two rows for an attempt that never ended
  - `testing-review.md` § TR-029: fixed
- Finding: As first reported: Carried from TR-029. C22 and C17 expect different reports from the same files. Nothing shows what a report says after a real kill. PR-058 covers the part of this that the plan leaves undefined.
- Why it matters: No code passes both cases. A report could judge incomplete evidence, or say that a paid attempt never started.
- Suggested response: Fixed. The two cases no longer contradict each other. PR-069 covers one step where C22 expects the wrong result.
- Corroborated by: testing review; this review read the test and confirmed it

### PR-043: No case shows that a report with the evidence here runs today's checks

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C26: a check changes after a run, and the report gives the new result
  - `testing-review.md` § TR-030: fixed
- Finding: As first reported: Carried from TR-030. Code that keeps today's report and adds the label "checked again here" passes every case.
- Why it matters: An old result would read as confirmed by the current checks. The label exists to prevent that.
- Suggested response: Fixed. C26 fails if the report still prints saved results.
- Corroborated by: testing review; this review confirmed it in the code

### PR-044: No case reads a valid record on a machine without the evidence

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C27: the record is only in the clone
  - `testing-review.md` § TR-031: fixed
- Finding: As first reported: Carried from TR-031. No case reports or compares a record that is only in the private repository's clone.
- Why it matters: Code that never reads the clone passes every case, and a second machine could then show nothing.
- Suggested response: Fixed. C27 covers a report and a comparison from the clone.
- Corroborated by: testing review

### PR-045: No case sends a record that changed after it was sent

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C31 and C15
  - `testing-review.md` § TR-032: fixed
- Finding: As first reported: Carried from TR-032. C10 and C13 never reach `may_replace`, and C15 passes if it always answers no. PR-059 covers a problem in the rule itself.
- Why it matters: Every recheck after the first send could stay on this machine, and two machines couldn't compare runs.
- Suggested response: Fixed. C31 sends a run again after a recheck, and C15 has a start and a cost that this machine lacks.
- Corroborated by: testing review; this review confirmed it in the code

### PR-046: Nothing covers an attempt with missing evidence

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C32 and C33, and § Obligations, O15
  - `spec.md` § FR-028
  - `testing-review.md` § TR-033: fixed
- Finding: As first reported: Carried from TR-033. No obligation or case covers the three reasons, or a full disk while the record is written.
- Why it matters: Incomplete evidence now stays where a recheck can judge it, so a check could record a false pass or a false failure.
- Suggested response: Fixed. C32 covers the three reasons, and C33 covers a full disk.
- Corroborated by: testing review

### PR-047: C8 doesn't check the message or a failure partway through a run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C29: the second of three attempts has a bad field
  - `testing-review.md` § TR-034: fixed
- Finding: As first reported: Carried from TR-034. No case checks that the runner names the field and leaves the value out, or that the other attempts keep their results.
- Why it matters: A runner that drops an attempt's results without a word, or prints the value, passes.
- Suggested response: Fixed. C29 checks the message and the other attempts. PR-070 covers what the record itself holds afterwards.
- Corroborated by: testing review
- Repeats: PR-020 (reason or message not checked)

### PR-048: C2 has no check that quotes the secret and doesn't say that the record was sent

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C2: one check quotes the secret, another breaks with it, and the record has to arrive
  - `testing-review.md` § TR-035: fixed
- Finding: As first reported: Carried from TR-035. A check's quoted evidence is the shortest way for session text to reach the record, and C2 leaves it out. C2 also searches the private repository without saying that anything arrived there.
- Why it matters: A leak through a check's quote passes. If the send was refused, the search passes too.
- Suggested response: Fixed. C2 expects one file with only listed fields in the private repository before it searches there.
- Corroborated by: testing review
- Repeats: PR-030 (place not tested)

### PR-049: C2 doesn't show that the runner writes nothing in the state folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C2: the state folder has the same files as before the run
  - `testing-review.md` § TR-036: fixed
- Finding: As first reported: Carried from TR-036. A runner that still writes `run.json` or a copy of the record there passes C2.
- Why it matters: The state repository would get the costs, which `measurements-stay-private.md` keeps out of it.
- Suggested response: Fixed. C2 compares the files.
- Corroborated by: testing review

### PR-050: C11 leaves out two of the sync's checks

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C11 and C30
  - `testing-review.md` § TR-037: fixed
- Finding: As first reported: Carried from TR-037. C11 has no repository that shares commits with one of the three, and no run with Git's hook variables set.
- Why it matters: A new function with a shorter list of checks passes. A local clone of the spec store could then get the records.
- Suggested response: Fixed. C11 has the shared commits and the hook variables, and C30 is the shared test the plan promised.
- Corroborated by: testing review

### PR-051: C19's expected results contradict design.md

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § What C19 expects: eight rows that agree with `design.md` § Recorded and checked again
  - `testing-review.md` § TR-038: fixed
- Finding: As first reported: Carried from TR-038. Read one way, C19 expects a refusal where design.md expects a comparison. Read the other way, it allows a comparison of results from different checks.
- Why it matters: The case could enforce the wrong behavior, or allow T2.
- Suggested response: Fixed. Each combination has its own expected result. PR-071 covers what remains.
- Corroborated by: testing review

### PR-052: C18 and C19 leave out changed evidence in a comparison and the labels

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § What C19 expects: two rows with changed evidence and a label for each side
  - `test-plan.md` § Cases, C18
  - `testing-review.md` § TR-039: fixed
- Finding: As first reported: Carried from TR-039. No case compares a run whose evidence changed, and none checks the label on each side. C18 doesn't say that the recorded result still shows.
- Why it matters: A comparison that never checks the digest passes, so changed evidence would count as checked again.
- Suggested response: Fixed. Both cases check the label and the recorded result.
- Corroborated by: testing review

### PR-053: No case compares records whose setup or model differs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C28
  - `plan.md` § Part 5, item 4
  - `testing-review.md` § TR-040: fixed
- Finding: As first reported: Carried from TR-040. C19 varies only the evidence and the version of the checks.
- Why it matters: A comparison from records that skips the setup check passes, and a changed model would look like a change in wfctl's instructions.
- Suggested response: Fixed. C28 differs in each of the six values. PR-075 covers the Claude Code version.
- Corroborated by: testing review

### PR-054: C23 keeps login tests that expect the first design's behavior

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § What happens to the login tests: names each test
  - `testing-review.md` § TR-041: fixed
- Finding: As first reported: Carried from TR-041. Several of the tests that C23 keeps can't stay as they are.
- Why it matters: Keeping one of them keeps code that reads the maintainer's GitHub login. Dropping a whole test could lose the check before each later attempt.
- Suggested response: Fixed. Each test is kept, changed, or deleted by name. PR-077 and PR-078 cover two small gaps in that table.
- Corroborated by: testing review

### PR-055: Old records can't be read once a check or a known failure leaves the code

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Part 3, item 4: the list of names only grows, and a report leaves out a name it doesn't know
  - `data-model.md` § `record.json`: a known failure is any whole number up to 999,999
  - `spec.md` § FR-026
- Finding: As first reported: The rules use the lists in the runner that's reading, and the plan doesn't say what happens to a name that another version wrote. Every branch shares the private folder, so a branch without a new check would also refuse the records of a branch that has it.
- Why it matters: Read literally, one renamed check or one fixed issue makes every older record that names it unreadable, with its costs. Comparing over time is the reason records exist. Accepting any name instead would let text through.
- Suggested response: Fixed. An older or newer record stays readable. PR-079 covers a record with such a name that's written or sent again.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-056: The record and the steps folder both hold the history, and nothing says which one counts

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` § Part 3, item 5, and § Ownership: the record owns the history
  - `spec.md` § FR-025
  - `test-plan.md` § Cases, C20
- Finding: As first reported: Each recheck goes in `steps/` and in the record. The digest covers neither copy, and the plan doesn't say which one a report reads or what happens when they differ. In a trial with a made-up attempt, deleting the step file with the failure changed the result from "fail" to "not run". Its digest would still match.
- Why it matters: A report could say "checked again here" while a failure that still counts is missing. The next recheck could then write the record without it, which FR-019 rules out.
- Suggested response: Fixed. The history has one owner, and a missing step file changes no result.
- Corroborated by: architecture and boundaries, security and reliability

### PR-057: Deleting evidence as the design says to stops its record from ever being sent

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `design.md` § Keeping and losing evidence, item 2: deletes only the attempts' folders (using `rm -r <run>/*/`), which leaves `.written-by/`, `record.json`, and `run.json`
  - `test-plan.md` § Cases, C17: a run that was never sent is sent after the deletion
- Finding: As first reported: The instructions delete the mark that lets a record be sent. In a trial with the existing functions, a run passed the sync's test for marks before the deletion and failed it after. `run.json` goes too, so a report has to work from the record alone.
- Why it matters: A run that wasn't sent before the deletion stays on this machine for good, for example if the maintainer names a repository later. If the machine is then lost, its results and costs are lost too. The README would repeat the instructions.
- Suggested response: Fixed. The mark survives the deletion, since `*/` doesn't match a folder whose name starts with a dot.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-058: The data model has no form for an attempt that started and never ended

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § `record.json`: a column says what's empty until an attempt ends
  - `data-model.md` § Labels: two rows for an attempt that never ended
  - `plan.md` § Part 5, item 2
- Finding: As first reported: At the start, the digest, the results, and the cost don't exist yet. The data model doesn't say how the record shows that. After a kill, the evidence is here and nothing can vouch for it. The plan doesn't give its label or say whether a recheck is refused.
- Why it matters: Two implementers would choose differently. One would write a record that its own reader refuses. Another would let a recheck judge half an attempt.
- Suggested response: Fixed. The data model has a form and a label for it, and a recheck leaves it alone.
- Corroborated by: adversarial implementation, risk and recovery

### PR-059: A record that's sent while its run is going can block the finished one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 3: one lock for a run and a recheck
  - `plan.md` § Part 4, items 3 and 4: a run whose lock is held isn't offered, and an unknown cost can be filled in
  - `test-plan.md` § Cases, C31 and C39
- Finding: As first reported: A recheck or a second run that ends while another run is going sends that run's unfinished record. Its cost is still unknown there. Once the run ends, the unknown cost isn't in our copy, and the plan doesn't say whether that counts as missing. The plan also doesn't say what happens when a recheck and a run write one record at the same time.
- Why it matters: Read literally, the private repository keeps the unfinished record for good, and the runner says that the other copy has results this machine doesn't. Two writers can also lose a result, although each file is written whole.
- Suggested response: Fixed. An unfinished record isn't sent, and two programs can't write one record.
- Corroborated by: adversarial implementation, security and reliability

### PR-060: The record leaves out a field that a result depends on

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` § `record.json`: has "Looks for finished work"
  - `test-plan.md` § Cases, C16: a new example is locked out and passes
  - `live_scenarios/_results.py`, `judge` and `result_of`: this review compared each value they read with the list, and every one that isn't text is there
- Finding: As first reported: A finished attempt whose last command was refused passes only if every check that looks for work passed. In a trial with a made-up attempt, the result was "pass" with that field and "not run" without it. Only 2 of the 258 saved examples were locked out. For both, dropping the field left the result the same, so C16 wouldn't show the gap.
- Why it matters: A recorded result can differ from the one the evidence gave. L1 and SC-002 rule that out.
- Suggested response: Fixed. The field is in the record.
- Corroborated by: requirements and traceability, verification

### PR-061: The plan's one new function can't give the lines the command has to print

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` § Part 4, items 1 and 2: `private_repo` only checks, `send_private_files` sends, and `state_repos` moves to `wfctl.session`
  - `plan.md` § Source Code: lists the `__init__.py` files
  - `wfctl/cli.py`, `_state_repos`: reads only session continuity, so the move adds no import between contexts
- Finding: As first reported: FR-023 needs an answer before the first session, without sending anything. No planned function gives one. The plan also doesn't say where the runner gets `state_repos`. An empty list would skip the check for the state repository with no message. `check_imports.py` reads only `wfctl/`, so it allows any import from `live_scenarios/` and won't show a wrong one.
- Why it matters: An implementer has to reach into a private function, write a second check, or leave the line out. FR-012 rules out the second.
- Suggested response: Fixed. The plan's line, the send, and the measurement sync use one check.
- Corroborated by: architecture and boundaries, dependency and feasibility

### PR-062: Two families of repeated findings have no reassessment of their own

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md` § Reassessment: `### PR-026` and `### PR-017`, each with five answers and a choice
- Finding: As first reported: Both families reached three fixed findings when the new plan replaced their text. The Delivery section explains the redesign, which removed the cause of the second family. It names neither family.
- Why it matters: The rule exists so that a third fix of one kind isn't made without asking why it keeps happening. The substance is mostly there already.
- Suggested response: Fixed. Both subsections are there. The families that PR-005 and PR-016 start have one each too.
- Corroborated by: single reviewer

### PR-063: A recheck with a bad field would drop the earlier results

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Part 3, item 2, and `spec.md` § FR-009: the record stays as it was
  - `test-plan.md` § Cases, C38
- Finding: As first reported: If a value from a recheck breaks its rule, FR-009 removes results that FR-019 says to keep. The plan doesn't say which one applies.
- Why it matters: Recorded results could be lost. It takes a mistake in the runner to cause it, and the steps stay with the evidence.
- Suggested response: Fixed. The earlier results stay. PR-080 covers the line the runner prints.
- Corroborated by: single reviewer

### PR-064: Opening the run's folder first gets around the check that a run is new

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 2: `SavedRun.create` still refuses a folder that exists, and a printed plan creates nothing
  - `test-plan.md` § Cases, C36 and C43
- Finding: As first reported: Once the folder is opened, `SavedRun.create` always refuses it, so that check has to change. If it's only relaxed, two runs that start in the same second share a folder. The plan also doesn't say whether a printed plan, without `--start`, creates a folder.
- Why it matters: `scenario-results-from-evidence.md` says that the runner never overwrites an attempt.
- Suggested response: Fixed. The order keeps the check that a run is new.
- Corroborated by: single reviewer

### PR-065: A model or effort the record can't hold is found only after the session

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 3, item 8, and `spec.md` § FR-029
  - `contracts/cli.md` § Problems that stop a run
  - `test-plan.md` § Cases, C42
- Finding: As first reported: `--model opus` or a mistyped effort breaks a rule in every attempt. The plan makes that `bad field`, once each session has been paid for.
- Why it matters: The run's results are never recorded. Its evidence and costs stay, so a report here still works.
- Suggested response: Fixed. Both values are checked before the first session.
- Corroborated by: single reviewer

### PR-066: The plan and the design still list questions the maintainer answered

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Open for the maintainer: each answer, with its date and place
  - `plan.md` § Constitution Check: the threat model gate is ticked
  - `design.md` § What's still unknown: points to the plan
- Finding: As first reported: The answers are recorded, with who gave them and where, but not in the plan. This isn't a BLOCKER, because nothing waits for an answer.
- Why it matters: A reader of the plan alone would stop and ask again.
- Suggested response: Fixed. The answers are in one place.
- Corroborated by: single reviewer
- Repeats: PR-037 (planning files out of step)

### PR-067: A report or a recheck unpacks evidence outside the private folder

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 7, and `research.md` § R5
  - `test-plan.md` § Cases, C41
- Finding: As first reported: R5 covers a run only. A recheck, a report, and a comparison all unpack archives in the system's temporary folder. The archives are no longer cleaned.
- Why it matters: If one of them is killed, a copy of the evidence stays there, and the README won't mention it. Only the maintainer's account can read it.
- Suggested response: Fixed. These commands unpack inside the private folder.
- Corroborated by: security and reliability

### PR-068: A record isn't checked again before it's sent

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 4, item 3: leaves out a record that `read` refuses
  - `test-plan.md` § Cases, C44
- Finding: As first reported: The first send of a run copies the file as it is on the disk. A file that was edited or damaged after it was written would be sent without a check.
- Why it matters: The record's rules are the only thing that keeps session text here. The threat model accepts an agent that sets out to rewrite the record, so this only adds a cheap safeguard.
- Suggested response: Fixed. Each record is read before it's offered. PR-079 covers the one kind of value that `read` lets through.
- Corroborated by: security and reliability

### PR-069: C22 expects an unknown cost for an attempt that ended

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C21: the last step is the deletion, and C22 reports on every run C21 killed
  - `plan.md` § Part 3, item 6: the record is written when an attempt ends
  - `data-model.md` § Labels: only an attempt that never ended has an unknown cost
  - `live_scenarios/_runner.py`, `_keep`: deletes the temporary files after the attempt is stored
- Finding: Carried from TR-042. An attempt killed during the deletion has ended, and its cost is recorded. C22 expects that its cost is unknown and that it isn't a pass. The fixes for PR-025 and PR-042 caused this together.
- Why it matters: Code that passes C22 has to delete the files before it records the attempt. A kill at that moment would then lose a paid result.
- Suggested response: In C22, expect the recorded result and cost for that step. In C21, say which write of the record it interrupts.
- Corroborated by: testing review; this review confirmed the order in the code
- Repeats: PR-042 (what a report says after a kill)

### PR-070: The reader refuses the record of an attempt with a bad field

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C9 and C29
  - `spec.md` § FR-009: such an attempt keeps "only a predefined reason and the validated cost"
  - `data-model.md` § `record.json`: the fields that are empty until an attempt ends "are all empty or all filled. A reader refuses any other mix"
  - `plan.md` § Part 4, item 3: leaves out a record that `read` refuses
- Finding: Carried from TR-043. The reason and the cost are two of the ending fields, so an attempt with only those is the mix the reader refuses. C29 never reads or sends that record. The gap is in `data-model.md` as well as the test plan. The data model also doesn't say whether the attempt keeps its digest, and without one no label in § Labels fits it. The rule about ending fields came with the fix for PR-058.
- Why it matters: One bad field would keep the whole run, with its other results and costs, from being sent or read.
- Suggested response: In `data-model.md`, say which ending fields a `bad field` attempt has, with the digest among them, and that the reader takes that form. In C29, send the run and read its record without the evidence. In C9, leave this form out of what's refused.
- Corroborated by: testing review; this review found the same contradiction in the planning files

### PR-071: C19 can pass with code that mixes versions of the checks

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § What C19 expects: no row says that a run also has a newer version
  - `plan.md` § Part 5, item 3
- Finding: Carried from TR-044. If each run has only one version, code that compares each run's newest results passes. This is what remains after the fix for PR-051.
- Why it matters: After a recheck of one run, results from two versions would be compared, which is T2.
- Suggested response: In the rows that share a version, check one run again with a newer version that gives another result. Expect the shared version's result for both.
- Corroborated by: testing review
- Repeats: PR-051 (expected results of C19)

### PR-072: No case has a step's file that's cut off or that the record doesn't name

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-025: "a deleted or cut-off file of quotes changes no result"
  - `plan.md` § Part 3, item 5
  - `test-plan.md` § Cases, C20: covers only a deleted one
  - `live_scenarios/_attempt.py`, `steps`: raises an error on a damaged file
- Finding: Carried from TR-045. The fix for PR-056 added the rule, and C20 tests one of its three situations.
- Why it matters: With today's `steps`, a cut-off file turns a recorded failure into "not run". The digest leaves out `steps/`, so it wouldn't show the damage.
- Suggested response: In C20, also cut off the file, and add one that the record doesn't name. Expect the same result each time.
- Corroborated by: testing review; this review confirmed it in the code

### PR-073: No case has a variant the reader doesn't know

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-026 and `data-model.md` § `record.json`: cover a variant or a check
  - `test-plan.md` § Cases, C34: has only a check
- Finding: Carried from TR-046. The fix for PR-055 added FR-026, and C34 covers half of it.
- Why it matters: Code that refuses the record because of an unknown variant, or prints its name, passes. A run from a branch with a new variant couldn't be read or sent.
- Suggested response: In C34, add a record with an unknown variant beside a known one.
- Corroborated by: testing review

### PR-074: No case checks the plan's line that says where evidence stays

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` § FR-023
  - `contracts/cli.md` § The plan, the first line
  - `test-plan.md` § Cases, C36: covers only the lines about the repository
- Finding: Carried from TR-047. The fix for PR-054 caused this, since the case it replaced covered every line.
- Why it matters: A plan that names the wrong folder passes. The maintainer agrees to a run from that plan, and the evidence can hold a credential.
- Suggested response: In C36, expect the evidence line, with the folder a started run then uses.
- Corroborated by: testing review

### PR-075: No case compares two records with different Claude Code versions

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `docs/architecture/scenario-results-from-evidence.md` § When two results can be compared, item 4
  - `test-plan.md` § Cases, C28
  - `plan.md` § Part 5, item 4: leaves the version out too
  - `live_scenarios/_results.py`, `compare`: reads it from the evidence today
- Finding: Carried from TR-048. The record has the version, but neither the plan nor a case says that a comparison of two records warns when it differs. No earlier fix caused this.
- Why it matters: A comparison of two recorded runs could leave out a warning that the accepted record asks for.
- Suggested response: In C28, add two records that differ only in that version, and expect a comparison with the warning. Add the version to Part 5, item 4.
- Corroborated by: testing review; this review confirmed it in the code
- Repeats: PR-053 (setup compared from records)

### PR-076: No case reports on a run that's still going

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `data-model.md` § Labels: "Still going"
  - `test-plan.md` § Cases, C39: has a recheck and a send
  - `contracts/cli.md` § Reports: gives only `it started and never ended`
- Finding: Carried from TR-049. The fix for PR-059 added the lock, and the label came without a case or a printed line.
- Why it matters: The maintainer could take a running session for a dead one.
- Suggested response: In C39, add a report while the lock is held. Give its line in `contracts/cli.md`.
- Corroborated by: testing review

### PR-077: C23 doesn't mark the new login warning as a test that fails first

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § What happens to the login tests: `test_a_login_the_maintainer_set_has_no_known_end` now expects the plan to warn
  - `test-plan.md` § Cases, C23: nothing under `Fails before`
  - `docs/architecture/testing-policy.md`
- Finding: Carried from TR-050. The warning is new behavior. The fix for PR-054 caused this.
- Why it matters: A reader would take this test for one that passes today.
- Suggested response: Give the warning its own case marked `yes`, or say in C23 that this test has to fail first.
- Corroborated by: testing review

### PR-078: Two login tests marked as kept read a class the plan deletes

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § What happens to the login tests: two tests are "Kept, moved from the deleted files"
  - `plan.md` § Part 1, item 1: deletes `_secrets.py`, which has `Known`
- Finding: Carried from TR-051. Both tests call `Known.read()`, so they have to change. The fix for PR-054 caused this.
- Why it matters: These tests keep a real login away from the stand-in `claude`, and the plan doesn't say what they have to go on checking.
- Suggested response: Mark both as changed, and list the places where they still find no real login.
- Corroborated by: testing review

### PR-079: A name the reader doesn't know can be dropped from the record, or sent without a check

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md` § Part 3, item 4: a reader that meets an unknown name "leaves out that check"
  - `plan.md` § Part 3, item 1: `written(run)` builds the whole record again, and item 5: the record owns the history
  - `plan.md` § Part 4, items 3 and 4: `read` decides what's sent, and `may_replace` compares two copies
  - `data-model.md` § `record.json`: an unknown variant or check is "the one exception" to refusing a value
  - `spec.md` § FR-008, § FR-019, and § FR-026
  - `docs/architecture/scenario-results-from-evidence.md` § Decision: every branch shares the private folder
  - `test-plan.md` § Cases, C34, C38, and C44: none writes or sends a record with an unknown name
- Finding: The plan says what a report does with an unknown name. It doesn't say what a recheck or a send does. A recheck from a branch without the check reads the record, leaves that check out, and writes the record again. If `may_replace` reads both copies the same way, it misses the loss and replaces the copy in the private repository too. The other direction is also open. If `read` accepts any text as an unknown name, a record edited to hold text in that field is sent. The fix for PR-055 caused this.
- Why it matters: A recorded failure could disappear, which FR-019 rules out. Once the evidence is gone, the attempt could then read as a pass. The evidence is on the machine when a recheck runs, and Git history keeps the older copy, so a person could still recover it.
- Suggested response: Say that a recheck keeps each result it doesn't know as it was, and that `may_replace` counts those too. Give an unknown name a shape it has to match, such as small letters, digits, and hyphens up to a set length. Add a recheck and a send to C34, and text in a check's name to C44.
- Corroborated by: architecture and boundaries, adversarial implementation, security and reliability
- Repeats: PR-055 (names another version wrote)

### PR-080: The contract has the wrong line, or none, for two things the runner has to say

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md` § After a run or a recheck: for a bad field, "so only its cost was recorded"
  - `plan.md` § Part 3, item 2: when a recheck finds the bad value, the record stays as it was
  - `plan.md` § Part 4, item 3: the runner says when it leaves out a record that `read` refuses, and the contract has no line for it
  - `test-plan.md` § Cases, C38 and C44: both check what the runner says
- Finding: After a recheck, the line for a bad field is untrue, since the earlier results are still recorded. The fixes for PR-063 and PR-068 added both situations and didn't change the contract.
- Why it matters: The maintainer could think that a recheck removed results. The implementer has to make up the second line.
- Suggested response: Add a line for a bad field found by a recheck, and one for a record that was left out.
- Corroborated by: requirements and traceability

### PR-081: The plan doesn't say how to compare a version that only some attempts have

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md` § Part 5, item 3: "the newest version of the checks that both records have"
  - `plan.md` § Part 5, item 2, and `spec.md` § FR-017: a recheck leaves out an attempt that changed, never ended, or is incomplete
  - `test-plan.md` § What C19 expects: its rows are about whole runs
- Finding: After a recheck, a run can have a newer version for two attempts and only the older one for the third, because the third one's evidence changed. The record then has the newer version, and the third attempt has no result from it. The plan doesn't say whether that attempt counts as not run or whether an older shared version is used. The rule was in the earlier plan too, so no fix caused this.
- Why it matters: The counts, such as 2 of 3 or 3 of 3, depend on the choice. It takes changed evidence and a recheck to reach it, and either choice keeps two versions from being mixed.
- Suggested response: Say which one applies, for example that the attempt counts as not run and the report names it.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md § Part 1 and § Part 2, item 6 | covered by code that stays |
| FR-004, FR-007 | plan.md § Part 2, items 4 and 6 | covered |
| FR-005 | plan.md § Part 2, item 2 | covered |
| FR-006 | research.md § R2 | covered |
| FR-008, SC-001 | plan.md § Part 3, items 1 to 4 | PR-079 |
| FR-009 | plan.md § Part 3, item 2 | PR-070, PR-080 |
| FR-010 | plan.md § Part 2 | covered |
| FR-011 | plan.md § Part 3, item 3 | PR-070 |
| FR-012 | plan.md § Part 4, items 1 and 2 | covered |
| FR-013 | plan.md § Part 4, item 5 | covered |
| FR-014 | plan.md § Part 4, items 3 to 5 | PR-079 |
| FR-015 | plan.md § Part 5, item 5 | covered |
| FR-016, SC-002 | plan.md § Part 5, item 1 | covered |
| FR-017 | plan.md § Part 5, item 1 | PR-081 |
| FR-018 | plan.md § Part 5, items 3 and 4 | PR-071, PR-075, PR-081 |
| FR-019 | plan.md § Part 3, item 5 | PR-079 |
| FR-020 | plan.md § Part 1, item 1 | covered by code that stays, PR-077, PR-078 |
| FR-021, SC-003 | plan.md § Part 2, item 6 | covered |
| FR-022 | plan.md § Part 3, item 6 | PR-069 |
| FR-023 | contracts/cli.md § The plan | PR-074, PR-077 |
| FR-024 | plan.md § Order of the work | covered |
| FR-025 | plan.md § Part 3, item 5 | PR-072 |
| FR-026 | plan.md § Part 3, item 4 | PR-073, PR-079 |
| FR-027 | plan.md § Part 2, item 3, and § Part 4, item 3 | PR-076 |
| FR-028 | plan.md § Part 5, item 2 | covered |
| FR-029 | plan.md § Part 3, item 8 | covered |

## Assumptions challenged

- The lock ends with the runner. This holds if the lock is one the system ties to the open file, as the plan says. Python doesn't pass that file to the programs it starts, so a session can't keep the lock after a kill.
- `publish` can send a record as it is. This holds. It takes any folders of named files, asks `may_replace` only about a copy that differs, and builds its commit without the clone's files.
- The state repositories can be worked out in `wfctl.session`. This holds. `_state_repos` calls only `session.state_repo`.
- One module in `live_scenarios/` can import wfctl. The design record names the exception and is still `proposed`, as the plan says. It's a level 3 record, so no accepted decision is contradicted.
- A machine sees another machine's records only after `git pull` in the clone, since the sync doesn't update the clone's files. `design.md` says so.
- A real session works with the short list of variables, the empty home, and the short-lived token. `plan.md` § Risks says so, and only the first live run can show it.

## Reviewer disagreement

- PR-070 keeps the testing review's priority, MAJOR, as the pipeline requires for a carried finding. Its contradiction is between `data-model.md` and `spec.md` § FR-009, and by this method's own tests, two sources that contradict each other can be a BLOCKER. The intended result is clear from FR-009 and C29, so no decision is missing.

## Strengths worth preserving

- One module writes the file that syncs, and it builds the record field by field. A reviewer can see in one place what can leave the machine.
- Measurements and records go through one check of the repository, and the plan's line comes from that check too.
- One lock covers a run and a recheck, and the system drops it when the runner dies, so no saved flag can be wrong.
- The scope lens found no addition without a requirement behind it. Each row of the plan's Complexity Tracking table gives a reason and an alternative.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

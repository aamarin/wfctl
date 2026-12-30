# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 5941dce89e9574075f8634b716a2972441f4ddb1 | technical strategy |
| spec.md | 6f809f4aed4af5ad5a3a9606dc22017eb8b18992 | requirements |
| design.md | 07bde76cbefa00084479006c91e01c41a1ac8ce0 | design-record index |
| research.md | 4f92feb46cc3866d0b41495c767f6e82d0ea00fe | planning evidence |
| data-model.md | a72bc92218543a7812053b1f840aa1d45bc9130a | planning evidence |
| quickstart.md | eb8c08dc606502a8adb1c6ef07eb03300f49e4f2 | planning evidence |
| contracts/cli.md | 4b880025a484ea92d41f45db4bde5b85a4d17710 | contract |
| contracts/scanner.md | 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6 | contract |
| testing-review.md | 1d792352a9e9e3c84b8b2bf4b585bb061876c19c | testing review |
| agreed-scope.md | 46a9d5ae3f732c6a61482fe9062ca3afacf81e01 | agreed scope |
| docs/architecture/scenario-secrets-removed-first.md | 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495 | design record |
| docs/architecture/scenario-results-kept-with-state.md | 83732571760678a0c170becda2e9be3ad8bcd755 | design record |
| docs/architecture/design/1432-clean-finished-attempt.md | 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d | design record |
| test-plan.md (planned part) | 0a9fed290a34530400f8690a86922411c5ab90ea | test plan |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 60994d18318ed027c3613849b8e0a3baf95a4af3 | base of this re-review |

## Review scope

- Limited scope: the maintainer allowed this one round to check only the fix for PR-038 and TR-026, which covers base64 and hexadecimal forms of a known login that are split across lines. This review looked for no new threats, didn't expand the threat model, and reopened no settled finding
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk and recovery, security and trust boundaries, dependency and feasibility, scope and simplicity, each applied to that fix only
- Conditional lenses: security and reliability applied, since the change handles credentials
- Changed since the earlier report: `plan.md`, `test-plan.md`, and `testing-review.md`. In `plan.md`, the changes are Part 1, item 2 and the Known secret row of the replacement table. In `test-plan.md`, they are O3 and C58. Every other input matches the identity in the earlier report
- Checked against the fix: the accepted record `scenario-secrets-removed-first`, `data-model.md` § Known secret, `contracts/scanner.md`, `research.md` § R3, `design.md` § Scanner coverage, and the parts of `plan.md` that use the same search
- Threat model: the one in `docs/architecture/scenario-secrets-removed-first.md`, unchanged
- Trials: none in this review. The testing review ran a search built from the revised rule over 1,452 outputs of `base64` and `xxd -p`, and this review relies on that result. No login file was opened, and no live scenario or Claude session was started
- Agreed criteria: `wfctl scope check` printed `✓ acceptance-coverage: 4 of 4 agreed criteria have an obligation in the test plan`
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 2

No BLOCKER findings identified in this review. PR-038 is fixed, so 38 of the 41 findings are now fixed. PR-041 is new, and it's carried from TR-028. It needs a change to `test-plan.md` only, and no decision from the maintainer. PR-039 and PR-040 stay open, and the session left both unfixed on purpose.

1. **Unmet acceptance criteria:** none in the plan. PR-041 is a gap in how AC2 is tested.
2. **Material security or correctness defects:** none in the plan's rule. PR-041 is material because a wrong search could pass every planned case.
3. **Nonblocking improvements and residual limitations:** PR-039, PR-040, and the limits listed under Assumptions challenged.

## Findings

### PR-001: The runner cuts text before the removal, so part of a secret can be stored

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 5, step 4: the text of a refused call and of an error is now saved whole, and shortened only when it's shown. The program record keeps 131,072 characters of each argument
  - `test-plan.md` § Cases, C50
  - This review searched `live_scenarios/` for other places that cut saved text and found only the two that step 4 names. It also ran `strace -s 131072` with an argument of 131,071 characters, and the record had all of it
- Finding: As first reported: The runner cuts these texts before it searches them. If the cut falls inside a secret, neither the removal nor the second search finds the full value, so the attempt reads as clean and the rest of the secret is stored. The record of started programs has the same kind of cut, since `RECORDER` passes `-s 65536`.
- Why it matters: Most of a live token would reach the state folder and be pushed, with no marker and no message. The threat model accepts a secret that the agent split. Here, the runner splits it.
- Suggested response: Fixed. PR-027 covers the pieces that Claude Code's own shortening can leave.
- Corroborated by: requirements and traceability, security and reliability

### PR-002: The plan doesn't say what happens when an attempt breaks while its sessions run

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Part 5: step 3 is now in the failure rule, and a table gives the reason and what the run does next
  - `test-plan.md` § Cases, C51
- Finding: As first reported: Step 3 has no failure path. Three failures can happen there after a session was paid for: the watcher can't save a file, a later session's setup fails, or the known secrets can't be read before a later session. No reason in the list fits the first two. The plan also doesn't say whether the attempt is stored as stopped early or discarded, or whether the run goes on.
- Why it matters: Two implementers would choose differently, and one of the choices loses paid evidence. Today, `run` catches these errors and prints their text, which FR-013 no longer allows.
- Suggested response: Fixed. One of the table's first choices caused PR-036, which is fixed too.
- Corroborated by: adversarial implementation and verification

### PR-003: The second search isn't given the values that gitleaks found

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, items 2 and 3: `clean` returns the full list of known secrets, and `verify` searches with it
  - `test-plan.md` § Cases, C46
- Finding: As first reported: As the calls are written, `verify` gets the list from before the removal, unless `clean` changes `known` in place. The plan doesn't say that it does.
- Why it matters: The second search would miss a leftover copy in a form gitleaks can't read, such as `strace`'s escapes.
- Suggested response: Fixed by the revised Part 2.
- Corroborated by: adversarial implementation and verification

### PR-004: Ctrl-C while an attempt is cleaned also ends gitleaks

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 6: gitleaks and `git cat-file` each start in a session of their own
  - `test-plan.md` § Cases, C29
- Finding: As first reported: A terminal sends Ctrl-C to every program in the runner's group. The runner handles it, but gitleaks and `git cat-file` would end, and the search would count as failed.
- Why it matters: A second Ctrl-C during the cleaning discards a paid attempt that the design says is kept.
- Suggested response: Fixed by the new item 6.
- Corroborated by: single reviewer

### PR-005: The new stop reason `no login` isn't in the plan's list of changes

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Part 5, step 3: the run stops, and `_look.STOPS` gets `no login`
  - `plan.md` § What this replaces in the other planning files: adds it to `stopped`
- Finding: As first reported: The report fails on a stored attempt that stopped for this reason. The run would also go on, and FR-018 says it has to stop.
- Why it matters: The change is small, but the plan and the data model don't show it.
- Suggested response: Fixed by the revised step 3.
- Corroborated by: single reviewer

### PR-006: Replacing an ID doesn't cover the files that are named by it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 2: a file in `versions/` is renamed to its new Git ID
  - `test-plan.md` § Cases, C10
- Finding: As first reported: If a saved version loses a secret, `files.jsonl` gets the new ID while the file keeps its old name.
- Why it matters: The check then can't find the version, so it waits for the maintainer for no reason. C10 would probably show this.
- Suggested response: Fixed by the revised Part 2.
- Corroborated by: single reviewer

### PR-007: The pass's own Git call doesn't say that it keeps today's protections

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 5: the call uses the environment of `GitData._git`, and the files Git makes itself are listed
  - `live_scenarios/_attempt.py`, `GitData._git`: that environment sets `GIT_NO_LAZY_FETCH` and an empty `GIT_ALLOW_PROTOCOL`
  - `test-plan.md` § Cases, C53
- Finding: As first reported: R5 replaces `GitData.objects` and doesn't mention its environment. It also doesn't say which files under `objects/` are expected, such as a pack's index or a commit graph.
- Why it matters: Without the protections, a repository the agent configured could start a program with the maintainer's environment. Without the list, an ordinary `git gc` could make an attempt impossible to store.
- Suggested response: Fixed. PR-031 covers a gap in how the new list is tested.
- Corroborated by: security and reliability

### PR-008: The home folder is per attempt in the plan and per session in the spec

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Part 4, item 2: each session gets `homes/<n>/`, and build commands use `homes/build/`
  - `test-plan.md` § Cases, C2
- Finding: As first reported: In an attempt with two sessions, the second one finds the first one's Claude files in its home. Build commands also use that folder before the first session.
- Why it matters: The second session could read what the first one left. The messages of one session do need to share a home, since `--resume` reads the transcript there.
- Suggested response: Fixed by the revised Part 4.
- Corroborated by: requirements and traceability

### PR-009: A read-only folder stops the deletion

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Part 5, step 7 and the cleanup command: both make the folders writable before they delete them, and the command stops after a minute
  - `test-plan.md` § Cases, C28 and C29
- Finding: As first reported: If a session leaves a read-only folder, `shutil.rmtree` and `rm -rf` both fail. The plan has no path for a failure in step 7, and the cleanup command would repeat forever.
- Why it matters: Raw files would outlive the runner, which FR-019 rules out. It takes an unusual session to cause it.
- Suggested response: Fixed by the revised Part 5.
- Corroborated by: security and reliability

### PR-010: Nothing runs gitleaks on the scenarios' own starting repositories

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C52: each scenario's starting repository goes through the pass, which finds nothing
- Finding: As first reported: Every attempt saves its starting repository. If gitleaks reports ordinary text in a committed file there, every attempt at that scenario is discarded after it's paid for.
- Why it matters: L1 and L2 say that ordinary work has to get through, and no offline test covers the repositories a real run uses.
- Suggested response: Fixed by C52.
- Corroborated by: single reviewer

### PR-011: The kill case passes with a session that has no child program

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 5: the cleanup command ends `strace`, and `--kill-on-exit` then ends every program it follows. `setpriv` is gone
  - `test-plan.md` § Cases, C28: the stand-in has a background command and one started with `setsid`
  - This review killed a stand-in runner 65 times with these steps and `sleep` commands: 30 kills within about 4 ms of starting `strace -DD`, 30 within 30 ms, and 5 after half a second. No program, `strace`, read-only folder, or partial copy was left
- Finding: As first reported: Carried from TR-001. C28 can pass while a real session's commands outlive the runner. The case is blind to it, and the command in the plan causes it. `setpriv` ends only the first process. With `-DD`, that process isn't the recorder, so `--kill-on-exit` never takes effect.
- Why it matters: FR-019, SC-004, and I7 need the session to end when the runner is killed. A command that survives keeps the Claude token in its environment and can go on writing files.
- Suggested response: Fixed. TR-001 is fixed in the testing review.
- Corroborated by: testing review, and this review's trial

### PR-012: No case watches the state folder between the end of a session and the second search

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C11, C12, and C28: another process commits the state folder until the attempt ends, and C12 looks at it while the last search is paused
- Finding: As first reported: Carried from TR-002. Code that copies the attempt to `.partial`, searches it there, and deletes it on a failure passes every case.
- Why it matters: A sync in that moment pushes files nobody searched, and Git history keeps them.
- Suggested response: Fixed. TR-002 is fixed in the testing review.
- Corroborated by: testing review

### PR-013: No case has the second search find a secret

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C46
- Finding: As first reported: Carried from TR-003. A second search that ignores what it finds passes every case.
- Why it matters: The last check before an automatic push could do nothing, and no test would show it.
- Suggested response: Fixed. TR-003 is fixed in the testing review.
- Corroborated by: testing review

### PR-014: No case shows that the GitHub login and the refresh token are removed

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations, O30, and § Cases, C44
- Finding: As first reported: Carried from TR-004. No case uses the GitHub login or the refresh token as the secret to remove.
- Why it matters: Code that never reads the GitHub login passes. A token in GitHub's usual format would hide the gap, since gitleaks finds it alone.
- Suggested response: Fixed. TR-004 is fixed in the testing review. PR-029 is a narrower gap.
- Corroborated by: testing review

### PR-015: Several cases don't say which search has to find the secret

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C3, C4, C5, C8, and C38: each one names the kind of secret
- Finding: As first reported: Carried from TR-005. C8 and C38 don't say that their token is one only gitleaks knows. C3 to C5 don't say that gitleaks can't find their known secret.
- Why it matters: Each case can pass because of the other search while the protection it's meant to test is missing.
- Suggested response: Fixed. TR-005 is fixed in the testing review. PR-028 is the same gap in C7.
- Corroborated by: testing review

### PR-016: The removal cases skip four places and don't check that the attempt was stored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C3: adds the four places and expects a stored attempt with the marker
- Finding: As first reported: Carried from TR-006. C3 leaves out `calls.jsonl`, the refused commands in `outcome.json`, `refused-save.tar.gz`, and the evidence in `steps/`. No removal case expects a stored attempt with its marker.
- Why it matters: A runner that refuses every attempt with a secret passes, and so does a leak in one of those places.
- Suggested response: Fixed. TR-006 is fixed in the testing review.
- Corroborated by: testing review

### PR-017: C4's forms can all be the same text

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C4: the value has all five kinds of characters
- Finding: As first reported: Carried from TR-007. For a token with only letters, digits, `-`, and `_`, the JSON, `strace`, and URL forms match the plain one.
- Why it matters: C4 can pass when three forms are never searched.
- Suggested response: Fixed. TR-007 is fixed in the testing review.
- Corroborated by: testing review

### PR-018: No case tests the 8-character limit

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C45
- Finding: As first reported: Carried from TR-008. No obligation or case mentions length.
- Why it matters: A limit of 20 would pass every case and save a 12-character password.
- Suggested response: Fixed. TR-008 is fixed in the testing review.
- Corroborated by: testing review

### PR-019: C12 doesn't match how the search runs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C12 and C41
- Finding: As first reported: Carried from TR-009. One call covers all files, so there's no first or middle file. C12 also doesn't say how the search fails.
- Why it matters: A search that reads an empty or cut-off answer as "nothing found" passes. T1 names that threat.
- Suggested response: Fixed. TR-009 is fixed in the testing review.
- Corroborated by: testing review

### PR-020: No case checks the reason or the message for an attempt that isn't stored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C9, C12, C13, C30, C46, and C48
- Finding: As first reported: Carried from TR-010. The cases check the state folder and the cost. None checks the fixed reason, the printed line, or the report.
- Why it matters: A runner that discards a paid attempt without saying so passes, and AC3 requires it to say so.
- Suggested response: Fixed. TR-010 is fixed in the testing review.
- Corroborated by: testing review

### PR-021: Three obligations have only unit cases

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C47, C48, and C49: each one runs a whole attempt
- Finding: As first reported: Carried from TR-011. Nothing shows that the runner calls the comparison, or that it refuses an attempt with a file it can't open.
- Why it matters: The false passes in T2 could be stored while C18 and C19 pass.
- Suggested response: Fixed. TR-011 is fixed in the testing review.
- Corroborated by: testing review

### PR-022: C24 doesn't test two addresses on one remote

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C24
- Finding: As first reported: Carried from TR-012. C24 doesn't say where the second address is, and no case has an address in the three settings that R11 names.
- Why it matters: A runner that reads only each remote's first push address passes, and a public second address is missed.
- Suggested response: Fixed. TR-012 is fixed in the testing review.
- Corroborated by: testing review

### PR-023: C16 and C34 don't check that the message leaves the value out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C16 and C34
- Finding: As first reported: Carried from TR-013. C16 checks only that a note is refused, and C34 only that the run stops or the attempt isn't stored.
- Why it matters: A refusal that repeats the note prints the secret, and every case passes.
- Suggested response: Fixed. TR-013 is fixed in the testing review.
- Corroborated by: testing review

### PR-024: C1 doesn't show that a session gets only the listed variables

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C1: compares every variable name with the list
- Finding: As first reported: Carried from TR-014. One unlisted variable is tested, not the full set.
- Why it matters: A longer list of dropped names passes C1, and `DATABASE_URL` would still reach a session.
- Suggested response: Fixed. TR-014 is fixed in the testing review.
- Corroborated by: testing review

### PR-025: C28 doesn't name the steps where it kills the runner

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C28: names six steps
- Finding: As first reported: Carried from TR-015. The plan says that the steps are named, and never names them.
- Why it matters: The test could skip the steps where raw files or `.partial` exist.
- Suggested response: Fixed. TR-015 is fixed in the testing review.
- Corroborated by: testing review

### PR-026: O10 doesn't list C28

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations, O10: lists C28
- Finding: As first reported: Carried from TR-016. The two tables disagree.
- Why it matters: A reader who checks O10 by its row misses the case for a killed runner.
- Suggested response: Fixed. TR-016 is fixed in the testing review.
- Corroborated by: testing review

### PR-027: A cut piece of a login can be stored, and nobody has decided whether that is allowed

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Open for the maintainer: the maintainer's answer of 2026-12-30 from the Claude Code conversation, "Include the proposed protection for truncated credentials of 16 or more characters and its regression tests"
  - `plan.md` § Part 1, item 6, and § Risks, item 3: each piece of 16 or more characters is removed, and the README names what can stay
  - `spec.md` § FR-004
  - `test-plan.md` § Obligations, O33, § Cases, C55 to C57, and § Open clarifications, E1
- Finding: As first reported: Carried from TR-017. The plan accepts a piece of a secret that Claude Code cut, and the record accepts only one that the agent split. A transcript line cut off when a session is ended has the same result. The plan says that only the short-lived Claude token could be cut, but an agent can also open the maintainer's login files by full path. The fix for PR-001 added the risk without a decision. The cut transcript line was there before.
- Why it matters: Every case can pass while most of a live login is pushed with no marker and no message.
- Suggested response: Fixed by the maintainer's answer and Part 1, item 6. PR-040 covers a side effect of the new rule. TR-017 is fixed in the testing review.
- Corroborated by: testing review
- Repeats: PR-001 (cut secret)

### PR-028: C7 can pass without the second read of the logins

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C7: neither gitleaks nor the Claude pattern knows either value
- Finding: As first reported: Carried from TR-018. C7 doesn't say that neither gitleaks nor our Claude pattern knows the two values. No earlier fix caused this. The first testing review missed it.
- Why it matters: A runner that reads the logins only once passes, and a renewed login in another format would be saved.
- Suggested response: Fixed. TR-018 is fixed in the testing review.
- Corroborated by: testing review
- Repeats: PR-015 (which search finds the secret)

### PR-029: C44 leaves out other logins in the same two files

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C44: has a login for another service and a second GitHub account
- Finding: As first reported: Carried from TR-019. C44 covers the two named Claude fields and one GitHub account. No earlier fix caused this. It's what remains after the fix for PR-014.
- Why it matters: If an agent prints either file, a login for another service or a second account could be pushed, and every case would pass.
- Suggested response: Fixed. TR-019 is fixed in the testing review.
- Corroborated by: testing review
- Repeats: PR-014 (login source not tested)

### PR-030: No case puts a token in the repository's Git settings

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C6: runs `git remote add` with a token and finds the marker in the stored archive's `.git/config`
- Finding: As first reported: Carried from TR-020. The record's example for I3 writes a token to `.git/config` in the saved archive, and no case has a secret there. No earlier fix caused this.
- Why it matters: The pass handles a Git folder separately, so code that skips `config` passes every case and pushes the record's own example.
- Suggested response: Fixed. TR-020 is fixed in the testing review.
- Corroborated by: testing review
- Repeats: PR-016 (place not tested)

### PR-031: No case has a secret in a file under `objects/` that Git doesn't list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 2, item 5: every file under `objects/` that Git doesn't read as a loose object or a pack is searched, and a leftover is decompressed first
  - `test-plan.md` § Cases, C54
- Finding: As first reported: Carried from TR-021. No case has a leftover `tmp_obj_*` file, or a secret in a `.keep` file or in `info/`. The fix for PR-007 caused part of this, because its list of expected files reads as if those aren't searched. The missing case for a leftover was there before.
- Why it matters: A leftover is compressed, so a search of its bytes finds nothing. Code that skips it passes every case and pushes the secret.
- Suggested response: Fixed. TR-021 is fixed in the testing review.
- Corroborated by: testing review

### PR-032: No case shows that the messages of one session share a home folder

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations, O2, and § Cases, C2: the second message of one session sees what the first one left
- Finding: As first reported: Carried from TR-022. C2 checks only that two sessions don't share a home. The fix for PR-008 caused this.
- Why it matters: Code that makes a new home for each message passes C2, and then `--resume` fails in a paid run of scenario 10 or 11.
- Suggested response: Fixed. TR-022 is fixed in the testing review.
- Corroborated by: testing review

### PR-033: No case runs without `pkill`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C26: a missing `pkill` stops the run
- Finding: As first reported: Carried from TR-023. The fix for PR-011 caused this.
- Why it matters: The cleanup runs after the runner is gone, so nobody sees its error. Without `pkill`, a killed run's session would go on with a live login.
- Suggested response: Fixed. TR-023 is fixed in the testing review.
- Corroborated by: testing review

### PR-034: C51 leaves out `not set up` and the cost

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases, C51: covers `not set up` and the cost
- Finding: As first reported: Carried from TR-024. C51 covers three of the table's four rows and doesn't check the cost. The fix for PR-002 caused this.
- Why it matters: A failed setup could still print the error's text, and a paid attempt could be recorded as costing nothing.
- Suggested response: Fixed. TR-024 is fixed in the testing review.
- Corroborated by: testing review

### PR-035: O14 doesn't list C34

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations, O14: lists C34
- Finding: As first reported: Carried from TR-025. The fix for PR-023 caused this.
- Why it matters: A reader who checks O14 by its row misses the case for a login file's text.
- Suggested response: Fixed. TR-025 is fixed in the testing review. The same edit caused PR-039.
- Corroborated by: testing review
- Repeats: PR-026 (test plan tables disagree)

### PR-036: The plan discards a finished session when the next one can't be set up

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md` § Part 5, the table of failures in step 3: the attempt is stored as one that stopped early, with `no setup` as the reason it stopped, and `broke off` covers lost evidence only
  - `docs/architecture/scenario-results-kept-with-state.md` § What each attempt saves: agrees with the revised table
  - `live_scenarios/_runner.py`, `_attempt`: `_save_state` saves the earlier session's end state before the next setup starts, so its evidence is complete
  - `test-plan.md` § Obligations, O32, and § Cases, C51
- Finding: As first reported: The plan's reason for discarding is that a check could read missing evidence as something the agent didn't do. That holds when the watcher or the transcript can't save a file. It doesn't hold here, because the first session's evidence is complete before the second setup starts. The accepted record keeps an attempt that stops early. The fix for PR-002 caused this.
- Why it matters: A paid session is lost, along with any failure it showed. The agent can cause it too, since setup reads and commits in the repository the agent just changed, such as a damaged `.claude/settings.json`. The run would then hide a failure the record says to report.
- Suggested response: Fixed by the revised table in Part 5.
- Corroborated by: single reviewer; the requirements lens and the architecture lens both found it

### PR-037: The replacement table leaves out `design.md`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § What this replaces in the other planning files: has a row for `design.md` that covers `broke off` and the cleanup command
- Finding: As first reported: Two parts of `design.md` differ from the plan. The text of Part 5 explains the `setpriv` one, and nothing explains the reasons. The fixes for PR-002 and PR-011 caused this.
- Why it matters: The plan says which file is right only for the rows in the table. A reader of `design.md` could leave `broke off` out of the fixed list.
- Suggested response: Fixed by the new row.
- Corroborated by: single reviewer
- Repeats: PR-005 (planning files out of step)

### PR-038: Base64 output with line breaks isn't found, so a whole login can be stored

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md` § Part 1, item 2: "A base64 or hexadecimal form is also found when line breaks split it, and the whole run becomes one marker." It defines a line break as "a newline, a carriage return, or either one as JSON escapes it"
  - `plan.md` § What this replaces in the other planning files: the Known secret row now adds "base64 and hexadecimal forms with line breaks inside them", so the plan applies where `data-model.md` says nothing about line breaks
  - `docs/architecture/scenario-secrets-removed-first.md` § Must keep catching, I2: the rule now catches its example, `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`
  - `data-model.md` § Known secret, `forms`: base64 at all three alignments in both alphabets. The new rule applies to each of these forms, so the two agree
  - `contracts/scanner.md` § What the cleaning pass opens: text is searched as it is and as the text inside its JSON strings. The new rule covers a line break in either one
  - `test-plan.md` § Obligations, O3, and § Cases, C58
  - `testing-review.md` § TR-026: a search built from this rule found the login in all 1,452 outputs tried, and a search for unbroken forms only fails C58
- Finding: As first reported: Carried from TR-026. Both `plan.md` and `test-plan.md` need a change. An implementer who follows Part 1 and the data model exactly builds a search that misses the threat model's own example. The runner's Claude pattern doesn't make up for it, since each line decodes alone to about half the token. No earlier fix caused this. Both earlier reviews missed it.
- Why it matters: It breaks AC2, FR-004, and I2. An ordinary command puts the live Claude login in the transcript, the second search passes, and the login is pushed to the state repository with no marker and no message.
- Suggested response: Fixed by the revised Part 1, item 2. The rule names the forms, the kinds of line break, and what gets replaced, so an implementer who follows it builds a search that catches the record's example. The rule is part of the same search, so Git history, the second search, and recommendations get it too. TR-026 is fixed in the testing review. PR-041 covers what C58 leaves untested.
- Corroborated by: testing review
- Repeats: PR-017 (an encoded form not tested)

### PR-039: C16 doesn't show O14

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations, O14: lists C16
  - `test-plan.md` § Cases, C16: shows only "O13"
- Finding: Carried from TR-027. The fix for PR-035 added C16 to O14's row and left C16's row as it was.
- Why it matters: A reader who checks C16 by its row doesn't see that it also covers FR-013's rule about messages. The case itself already checks that rule, so nothing goes untested.
- Suggested response: Add O14 to what C16 shows.
- Corroborated by: testing review
- Repeats: PR-035 (test plan tables disagree)

### PR-040: The piece rule can treat an ordinary web address as a login

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md` § Part 1, item 6: "A login here is a value from Claude's login file", and other variables are left out "since one can hold ordinary text such as a path"
  - `research.md` § R8: takes each text value whose field name has one of FR-005's words, and `AUTH` is one of them
  - `test-plan.md` § Cases, C56: tests ordinary text only in a listed variable
  - The installed Claude Code program, 2.1.358, has the name `authorizationServerUrl` beside names for reading its saved logins. That suggests such a field, and doesn't show that the login file has one. This review didn't open the file
  - `wfctl/agents/`, which `install-skills` copies into each test repository, has 33 lines with an address that starts with `https://github.com`
- Finding: The plan assumes that every value it takes from Claude's login file is a login. If one is a web address, its first 16 characters can match ordinary addresses. For example, `https://github.c` would match every GitHub address in the installed skills. The fix for PR-027 caused this.
- Why it matters: It could break L1 and L2, which let ordinary work through. The attempt would be stored with markers in ordinary text, or discarded after it's paid for if the address is in Git history. No secret would leak, and the printed line would show it. It happens only if the maintainer's file has such a value and it matches, which this review couldn't show.
- Suggested response: Keep a value that's a web address out of the piece rule, and add one to C56. The whole-value rule can stay as it is.
- Corroborated by: single reviewer. The testing review noted it under Disagreements and didn't make it a finding

### PR-041: C58 tests a split login from only one starting position and with only newlines

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases, C58: encodes the login by itself, so it's the first thing encoded each time. The breaks are newlines, plain or escaped by JSON
  - `test-plan.md` § Cases, C4: covers all three base64 alignments, and doesn't say that any of them has a line break
  - `plan.md` § Part 1, item 2: promises that a form is found "when line breaks split it", and counts a carriage return as a line break
  - `data-model.md` § Known secret, `forms`: base64 at all three alignments
  - `testing-review.md` § TR-028: three wrong searches each pass C58 and the alignment part of C4, and miss 1,436, 480, and 726 of the 1,452 outputs
- Finding: Carried from TR-028. C58 shows the record's own example and not the whole rule. No case has a line break in the other two base64 alignments, at another place in the login, or with a carriage return. No earlier fix caused the gap. It's what remains after the fix for PR-038, which added C58. Split logins had no case before that.
- Why it matters: A session that runs `env | base64` puts other text before the login. A search that handles only C58's layout passes every planned case and pushes the whole encoded login with no marker. The rule in `plan.md` is right, so this isn't a BLOCKER.
- Suggested response: In C58, also encode the login with 1 and with 2 characters before it, in both `base64` and `xxd -p`. Save one copy whose lines end in a carriage return and a newline, in the changed file and in the transcript, and expect the same result. `plan.md` needs no change, and the sources already state the outcome, so this needs no decision from the maintainer.
- Corroborated by: testing review; this review confirmed it from the text of C4, C58, and Part 1
- Repeats: PR-038 (an encoded form not tested)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Part 4 | covered |
| FR-002 | plan.md § Part 4 | covered |
| FR-003 | plan.md § Part 4 | covered |
| FR-004, SC-001 | plan.md § Part 1, § Part 2, and § Risks | covered, PR-040, PR-041 |
| FR-005 | plan.md § Part 1, research.md § R8 | covered |
| FR-006 | research.md § R1, contracts/scanner.md | covered |
| FR-007 | plan.md § Part 2 | covered |
| FR-008 | plan.md § Part 2, research.md § R6 | covered |
| FR-009 | plan.md § Part 2 and § Part 5 | covered |
| FR-010 | plan.md § Part 5, data-model.md § Reasons | covered |
| FR-011 | plan.md § Part 2, research.md § R5 | covered |
| FR-012 | plan.md § Part 5 | covered |
| FR-013 | plan.md § Part 1 and § Part 5 | covered, PR-039 |
| FR-014, FR-015, SC-003 | plan.md § Part 3 | covered |
| FR-016, SC-002 | contracts/scanner.md | covered, PR-040 |
| FR-017 | research.md § R11 | covered |
| FR-018 | plan.md § Part 5 | covered |
| FR-019, SC-004 | plan.md § Part 5, research.md § R9 | covered |
| FR-020 | plan.md § Part 3 and § Part 5 | covered |
| FR-021 | plan.md § Project Structure and § Order of the work | covered |

## Assumptions challenged

- A real session works with an empty home, the listed variables, and the short-lived token. This is explicit in `plan.md` § Risks, and only the first paid run can show it.
- A piece of a login shorter than 16 characters, an encoded piece of a login that was cut, and a piece of a secret the runner doesn't know can stay. `plan.md` § Risks, item 3 says so, and C31 checks that the README does too.
- The rule for split forms covers line breaks only, as `plan.md` § Part 1, item 2 says. It doesn't cover other text between the encoded lines. The record accepts a format that neither search knows, as I11.
- A cleanup command that's ended along with the runner leaves raw files until the next boot. That's close to I14, which the record accepts.
- An attempt is lost when it has a file the pass can't open. `plan.md` § Risks, item 2 says so, and the run's record gives the reason.
- AC3 no longer waits for the maintainer. The amended wording asks for a predefined reason, a validated cost, and no text from the session. FR-010, O11, C14, and C47 cover all three.

## Reviewer disagreement

- The testing review noted the web address in Claude's login file and didn't make it a finding, since it couldn't show that the file has one. This review records it as PR-040 at MINOR, because the plan's own reason for leaving out other variables applies here too. Neither review showed that it happens.
- None about the fix for PR-038. Both reviews find that the rule in `plan.md` is right and that C58 doesn't test all of it.

## Strengths worth preserving

- The rules for cut logins and for split encoded forms are part of the same search, so Git history, the second search, and recommendations get it without code of their own.
- `no setup` goes back to the accepted record's rule for an attempt that stops early, so a paid session's evidence is kept.
- `plan.md` § Part 2 now searches every other file under `objects/`, which leaves no list of expected files to keep up to date.
- The scope lens found no part to remove. Each addition cites a requirement or a measured reason.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | be930ca84417ef962b044c41965059c546953404 | technical strategy |
| spec.md | 001abb841673fbd4235168b5c1597bc68d2f98b4 | requirements |
| design.md | 291dcca8ec4e8ed1c3b33e2ead00e356e9d72142 | design-record index |
| research.md | 3466b723f2f7eefa43457cbe5cb155e0c141d2fd | planning evidence |
| data-model.md | 8bbf24211985105e76982be3dede4da4fb22d053 | data model |
| contracts/cli.md | 209055e91f4b8aa108b0ea2223eb9c2bba7d078d | command contract |
| quickstart.md | d9c1dae07c78b054640e1ac6d35d6a2f266e2512 | walkthroughs |
| scans/clarify.md | 1a47770a01a13c2c13185245ca177cb9fd0df2fe | clarify scan |
| test-plan.md | c0c33efa12420b907bc62273dba06f05ca31921b | test plan |
| testing-review.md | 8470dd633f0e9939105286455b14e7538a225732 | testing review |
| docs/architecture/design/756-accept-checks-before-writing.md | 80c6cb98786a5ac581db36c8a060312a1705801a | design record |
| docs/architecture/prompt-approves-person-commands.md | bb8b6cb9e5dcbca42c20d2d0b83e4ac75f68edcd | architecture record |
| docs/architecture/accept-supersedes-predecessor.md | 0da9a3721ea6a9b812c1a9d10108d03c69d981dc | architecture record |
| docs/architecture/amended-record-needs-new-accept.md | 5706e00703094a127c5c10650345dd5d4ca71367 | architecture record |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 3b75369625ce5e90e6eaa24c951f734d2139dd56 | base of this re-review |

## Review scope

- Limit: the user allowed this review past the usual three, for the corrections
  to PR-027 to PR-039 only. Text that didn't change was in scope only for a
  BLOCKER, and the decisions the user already made weren't reopened
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the accept is
  gated on a person's yes, writes several files in one run, and can stop
  partway
- Changed since the earlier report: `plan.md § How the accept runs`, `§ What a
  failed write prints`, `§ A record that changes during the run`, and `§
  Reassessment`
- Changed inputs: `research.md`, `contracts/cli.md`, `test-plan.md`, and
  `testing-review.md`. Each was read in full and compared with `plan.md`. Every
  other input row matches the earlier report
- Existing code inspected: `_accept_record`, the three accept commands, and
  `_refuse_unprotected` in `wfctl/cli.py`; `parse_record`, `load_records`,
  `accept`, `redraw`, `_set_status`, `_refuse_if_changed`, `_sign_offs`,
  `needs_redraw`, `needs_reaccept`, `accept_problems`, and
  `predecessor_outcome` in `wfctl/arch/_records.py`; and the existing accept,
  dry run, `agent-accept`, and settings check tests
- Checks run: a scratch test for PR-040 and PR-041, which give the results, and a
  scratch script that showed an interrupt exits 130, as C38 expects
- Reviewers: the lenses above, run in sequence by one agent. PR-001 to PR-014,
  PR-021 to PR-024, PR-027 to PR-033, and PR-040 to PR-043 are carried from the
  testing reviewer's report at the priority it gave them

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 2

No BLOCKER findings identified in this review. The revision fixed all 13
findings the earlier report left open, so PR-001 to PR-039 are all fixed. The
four open findings are new, and all four come from the testing review. The new
text in `plan.md`, `research.md`, and `contracts/cli.md` matches the code and
agrees with the other planning files.

Both MAJOR findings are the kind of gap that `plan.md § Reassessment` covers: a
source promises a result, and no case would fail without it. That section says
what comes next if this review finds another one, which is to reassess the
method with the user instead of fixing the rows the review names. PR-040 and
PR-041 meet that condition.

## Findings

### PR-001: No case shows that the accept reads the records again before each write (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O28, `§ Cases` C29, and P6 under `§ Failure
    families`
- Finding: The earlier case changed nothing between the check and the write.
- Why it matters: Code that wrote from the in-memory copy would write an
  `accepted` line that can't be taken back.
- Suggested response: Fixed by O28 and C29.
- Corroborated by: testing review, security and reliability

### PR-002: No case covers the user's own terminal with Claude Code's variable set (TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O31 and `§ Cases` C32
- Finding: No case set both a terminal and `CLAUDECODE`.
- Why it matters: Code that checks for Claude Code first would claim a prompt
  that never appeared.
- Suggested response: Fixed by O31 and C32.
- Corroborated by: testing review

### PR-003: C2, C18, and C26 pass before the code exists (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C2, C18, and C26 assert the refusal and exit 1
- Finding: The three cases described only what doesn't change.
- Why it matters: The testing policy asks for a test that fails first.
- Suggested response: Fixed in C2, C18, and C26.
- Corroborated by: testing review

### PR-004: No case covers an empty accepted or outstanding list (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O32 and `§ Cases` C33 and C34
- Finding: Neither boundary had a case.
- Why it matters: Code that always prints the resume command would print one
  with no names.
- Suggested response: Fixed by O32, C33, and C34.
- Corroborated by: testing review

### PR-005: Nothing shows that a killed run prints no count (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O33 and `§ Cases` C38
- Finding: The edge case in `spec.md` had no obligation and no case.
- Why it matters: The missing count is the only sign in the output that a run
  was killed.
- Suggested response: Fixed by O33 and C38.
- Corroborated by: testing review

### PR-006: The reused agent-accept tests don't show that its output is unchanged (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C16, C35, and C36
- Finding: No test passed two names or compared the full output.
- Why it matters: Text meant for several records could leak into
  `agent-accept`'s output.
- Suggested response: Fixed by C16, C35, and C36.
- Corroborated by: testing review

### PR-007: Nothing keeps the guard's existing `--agreed` tests (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § Project Structure`: `tests/test_review_gate.py` keeps every
    `--agreed` row
  - `test-plan.md § Obligations` O18 and `§ Cases` C37
- Finding: The plan moved these tests to a different flag, although the guard
  still reads `--agreed`.
- Why it matters: The guard would keep code no test covers.
- Suggested response: Fixed in both files.
- Corroborated by: testing review, architecture and boundaries

### PR-008: The check's exit code for several records is untested (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O16 and `§ Cases` C15
- Finding: No case checked the exit code.
- Why it matters: Code that returns the last record's result would exit 0 when
  an earlier record failed.
- Suggested response: Fixed in O16 and C15.
- Corroborated by: testing review

### PR-009: No case checks the listing's last line (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O21 and `§ Cases` C12
- Finding: The listing could still print `--agreed` with every case passing.
- Why it matters: That line is the command the user copies.
- Suggested response: Fixed in O21 and C12.
- Corroborated by: testing review

### PR-010: The installed skill is searched, not exercised (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C22
  - `plan.md § Order of work`, step 5
- Finding: No case followed the installed skill's closing lines.
- Why it matters: A closing line with the wrong option order would pass a
  search.
- Suggested response: Fixed in C22 and step 5.
- Corroborated by: testing review

### PR-011: C25 doesn't show that doctor still reads the fingerprint (TR-011)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C25 now also names the test that checks `doctor`'s
    warning is gone
- Finding: The second half of O24 had no case.
- Why it matters: `doctor` could stop reading the line with every case passing.
- Suggested response: Fixed in C25.
- Corroborated by: testing review

### PR-012: P4 names the wrong case for the dry run and the accept (TR-012)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Failure families`: P4 names C28 for the dry run and the
    accept
  - `test-plan.md § Cases`: C26 also runs its refusal as a dry run
- Finding: The row pointed at a case that doesn't compare the two.
- Why it matters: A reader would think C15 shows that they agree.
- Suggested response: Fixed in P4 and C26.
- Corroborated by: testing review

### PR-013: C5 replaces the write, so it can't show a whole record after a failure (TR-013)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C5 and `§ Assumptions`: `os.replace` raises inside
    `write_atomic`
- Finding: The file was unchanged only because the replaced function wrote
  nothing.
- Why it matters: The case didn't show that a real failed write leaves the
  record whole.
- Suggested response: Fixed in C5 and the assumption.
- Corroborated by: testing review

### PR-014: The test plan's inputs leave out the amended record (TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Assumptions`: says why the record has no row, and that the
    test plan has to be refined if its `Decision` changes
- Finding: Nothing said what happens if the record's text changes.
- Why it matters: The tests could check wording the record no longer has.
- Suggested response: Fixed by the assumption.
- Corroborated by: testing review

### PR-015: The plan doesn't say what happens when a named record changes after its check

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`, step 7, and `§ A record that changes during
    the run`
  - `test-plan.md § Obligations` O29 and O30
- Finding: The plan left the outcome to the implementer.
- Why it matters: The two possible outcomes gave the user different results.
- Suggested response: Fixed by the section, which states the user's decision.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-016: The in-memory copy can't supply the name two messages need

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R2` and `data-model.md § What one run holds in memory`: the
    copy also gets the `superseded` line, built with `format_log_line`
  - `test-plan.md § Cases`: C28 covers two records that supersede the same one
- Finding: With only the status changed, the copy didn't hold which record did
  the superseding.
- Why it matters: The dry run and the real run gave different text.
- Suggested response: Fixed in R2. PR-037 covered which older records the copy
  marked.
- Corroborated by: adversarial implementation and verification

### PR-017: The shared write's failure message contradicts the summary after it

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § What a failed write prints`: one line for each reason, and
    `RecordChanged` tells a changed record apart
  - `contracts/cli.md § wfctl arch accept`: the same three lines
- Finding: The shared function said nothing was written, and the summary then
  said `1 of 3 accepted`.
- Why it matters: The user saw two instructions, and only one worked.
- Suggested response: Fixed by the new section. PR-034 covered one error it had
  no line for.
- Corroborated by: adversarial implementation and verification

### PR-018: The run order leaves out two things the accept does today

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`: step 1 is the settings check, and the
    `agent-accept` paragraph says it keeps its own listing
  - `test-plan.md § Obligations` O35 and `§ Cases` C39
- Finding: The order didn't place the settings check, and it would have removed
  the listing from `agent-accept`.
- Why it matters: The settings check stops an accept that would run with no
  prompt.
- Suggested response: Fixed in step 1 and the paragraph after the steps.
- Corroborated by: architecture and boundaries, security and reliability

### PR-019: The output for several failing names isn't fully stated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`, step 5 and the paragraph about unknown names
  - `contracts/cli.md`: a dry run leaves out `Nothing was accepted.`, and the
    listing prints once
  - `test-plan.md § Cases` C15 and C40
- Finding: The plan and the contract differed on the dry run's last line, and
  neither said how often the listing prints.
- Why it matters: A repeated listing would hide the other records' problems.
- Suggested response: Fixed in both files.
- Corroborated by: requirements and traceability

### PR-020: Two lists of affected tests don't match the test files

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `docs/architecture/design/756-accept-checks-before-writing.md §
    Verification`: excepts the tests that use `--agreed`
  - `plan.md § Project Structure`: now lists `tests/test_prompted.py` and says
    what changes in `tests/test_arch_agent_accept.py`. Every test file that
    passes `--agreed` is listed
- Finding: The design record said no `agent-accept` test changes, and the plan
  left out one file.
- Why it matters: A reviewer comparing the diff with the record would read the
  removed test as a broken promise.
- Suggested response: Fixed in both files.
- Corroborated by: adversarial implementation and verification

### PR-021: C30 doesn't show that a changed record stops the run (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O29 and `§ Cases` C30: the count, both lists,
    exit 1, and the unchanged third file
- Finding: C30 checked only the first two records and the message.
- Why it matters: Code that skips the changed record and accepts the third one
  passed.
- Suggested response: Fixed in O29 and C30.
- Corroborated by: testing review
- Repeats: PR-009 (a case leaves out an outcome its source states)

### PR-022: C23 and C34 don't show that the replacement counts as accepted (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O22, and `§ Cases` C23 (`1 of 2 accepted`) and
    C34 (`2 of 2 accepted`)
- Finding: No obligation or case stated the count or the accepted list.
- Why it matters: The user could read that a record isn't in force when its file
  says `accepted`.
- Suggested response: Fixed in O22, C23, and C34.
- Corroborated by: testing review
- Repeats: PR-009 (a case leaves out an outcome its source states)

### PR-023: A drawing that changes just before the write is still signed off (TR-017)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § A record that changes during the run`, item 2, and `research.md §
    R9`: `expect_drawings` compares the fingerprints that go on the `Log` line
  - `test-plan.md § Cases`: C30 has rows for an edit just before the write
- Finding: `expect` compares only the record's text, so a drawing edited after
  the comparison was signed off.
- Why it matters: The user decided that wfctl accepts only the version it
  checked.
- Suggested response: Fixed for the user's accept. `agent-accept` keeps the gap
  on purpose, and #925 describes it. PR-027 covered the one row C30 still lacked.
- Corroborated by: testing review, adversarial implementation and verification,
  security and reliability
- Repeats: PR-015 (a change after the check is accepted)

### PR-024: C11, C14, and C18 repeat existing tests that move to `--yes` (TR-018)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: all three rows name the existing test and what
    changes in it
- Finding: Two tests would have covered one obligation.
- Why it matters: The user asked that each test cover its own obligation.
- Suggested response: Fixed in the three rows.
- Corroborated by: testing review

### PR-025: Step 6 can be read to stop a run when the older record is ended

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`, step 7, item 2: names the `refuse` outcome,
    and says a retired older record doesn't stop the write
  - `test-plan.md § Cases`: C29 covers both outcomes
- Finding: The step's condition was wider than the one in R3.
- Why it matters: The two readings gave the user different results.
- Suggested response: Fixed in step 7. PR-035 covered a drawing sign-off, which
  the same step didn't mention.
- Corroborated by: adversarial implementation and verification

### PR-026: The other planning files don't describe the new comparison

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md § What one run holds in memory`, `contracts/cli.md`, and
    `756-accept-checks-before-writing.md § Decision`, step 3, and `§
    Verification`: each one now describes the comparison
- Finding: The user's decision was recorded only in `plan.md`.
- Why it matters: The design record is the file that stays in the repository.
- Suggested response: Fixed in all three files.
- Corroborated by: requirements and traceability

### PR-027: C30 has no row for a drawing that changes just before a drawing sign-off (TR-019)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C30 covers every combination of record, edit, and
    moment, plus two drawing edits another check would refuse
  - `test-plan.md § Promised outcomes`: one row for each combination
- Finding: No case changed the drawing just before `redraw` wrote.
- Why it matters: Code that gives `expect_drawings` to `accept` and not to
  `redraw` passed every case.
- Suggested response: Fixed in C30. If `redraw` ignores `expect_drawings`, the
  second record gains a `Log` line and C30 fails.
- Corroborated by: testing review, security and reliability
- Repeats: PR-022 (a case leaves out an outcome its source states)

### PR-028: Four existing dry run tests contradict the new closing line (TR-020)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C42 names the four dry run tests, and C4 names the
    test that counted two lines
  - `test-plan.md § Assumptions`: now says which tests change what they expect
  - `tests/test_arch_accept.py` and `tests/test_arch_accept_dry_run.py`: apart
    from the citation tests, which go away, no other existing test compares the
    accept's full output
- Finding: The five tests would have failed on correct code, and no case showed
  `Nothing was accepted.` for one name.
- Why it matters: Leaving the sentence out for one record would have passed
  every case.
- Suggested response: Fixed in C4, C42, and the assumption.
- Corroborated by: testing review, requirements and traceability
- Repeats: PR-022 (a case leaves out an outcome its source states)

### PR-029: No case covers a named record that can't be read before its write (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C5 has a row where the second file is moved away
    while the first is written
- Finding: No case moved a named record between its check and its write.
- Why it matters: Code that doesn't expect this ends in a traceback after the
  first record is accepted.
- Suggested response: Fixed in C5. PR-041 covers the other way the same read can
  fail.
- Corroborated by: testing review
- Repeats: PR-022 (a case leaves out an outcome its source states)

### PR-030: C15 can't show that a dry run skips the two refusals (TR-022)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O16 and `§ Cases` C15: also run at a terminal
    with Claude Code's variable set, no `ask` rules, and no `--yes`
  - `wfctl/evidence/_prompted.py`, `claude_code_shell`: reads the variable and
    not the terminal, so the settings check can refuse in that setting
- Finding: C15 passed whether the dry run skipped the two refusals or not.
- Why it matters: `check-accept` is what an unattended agent runs, so a refusal
  there would stop it.
- Suggested response: Fixed in O16 and C15.
- Corroborated by: testing review
- Repeats: PR-022 (a case leaves out an outcome its source states)

### PR-031: C4 and C10 repeat two existing tests (TR-023)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C4 and C10 now change the existing tests
- Finding: Two tests would have covered one obligation in each case.
- Why it matters: The user asked that each test cover its own obligation.
- Suggested response: Fixed in both rows.
- Corroborated by: testing review
- Repeats: PR-024 (a new case repeats an existing test)

### PR-032: Five cases leave out results the section says every case states (TR-024)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C27, C28, and C38 give their exit codes, C2 names the
    failing record, and C30 quotes the contract's line
- Finding: The rows didn't carry what the section's opening says they do.
- Why it matters: The person who writes the test had to find the missing results
  in other files.
- Suggested response: Fixed in the five rows.
- Corroborated by: testing review
- Repeats: PR-022 (a case leaves out an outcome its source states)

### PR-033: The edit just before the write can miss the drawing comparison (TR-025)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Assumptions`: the edit now happens in a wrapper around
    `accept` or `redraw`, and the text says why a later point is too late
- Finding: On `accept`, the edit could land after the fingerprints were compared.
- Why it matters: The test would have expected a refusal that correct code
  doesn't make.
- Suggested response: Fixed in the assumption.
- Corroborated by: testing review
- Repeats: PR-013 (the way a test causes a failure can't show the result)

### PR-034: A drawing edited just before the write can fail with an error the table doesn't cover

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § A record that changes during the run`, item 2, and `research.md §
    R9`: the fingerprints are compared before any other check
  - `plan.md § What a failed write prints`: the first row now covers any other
    refusal from the write
- Finding: Three edits to a drawing raised a plain `ValueError` with no line in
  the table.
- Why it matters: A missed `ValueError` would end the run with no count and no
  resume command.
- Suggested response: Fixed in both sections. Each of the three edits changes the
  fingerprint text that `_sign_off_note` builds, so comparing it first catches
  all three.
- Corroborated by: adversarial implementation and verification, security and
  reliability
- Repeats: PR-017 (a failed write with no correct message)

### PR-035: Step 7 doesn't say that a drawing sign-off skips the older record

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`, step 7, item 2, and `research.md § R3`: a
    drawing sign-off skips the older record, in the check and in the write
  - `test-plan.md § Obligations` O37 and `§ Cases` C43
- Finding: Read literally, step 7 refused a drawing sign-off whose older record
  is gone.
- Why it matters: The check would have passed the record and the write would
  always have failed.
- Suggested response: Fixed in both files. The text matches `_accept_record`,
  which sets `pred` to `None` for a drawing sign-off.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-025 (the condition for a failed write is wider than it should be)

### PR-036: `agent-accept` isn't listed as skipping step 5

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § How the accept runs`, the `agent-accept` paragraph: it also leaves
    out step 5's sentence
- Finding: By the step list, a refused `agent-accept` would have printed a new
  line.
- Why it matters: FR-016 keeps that command as it is.
- Suggested response: Fixed in the paragraph.
- Corroborated by: requirements and traceability
- Repeats: PR-018 (the step list doesn't match what `agent-accept` does)

### PR-037: R2 marks the older record superseded even when the accept wouldn't

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R2`: the copy marks the older record only if
    `predecessor_outcome` returned `mark`
  - `contracts/cli.md § wfctl arch accept`: a proposed record named second is
    accepted, which now agrees with R2
- Finding: R2 gave the copy a status the files wouldn't have.
- Why it matters: Code that followed R2 would have refused a record the contract
  accepts.
- Suggested response: Fixed in R2.
- Corroborated by: testing review
- Repeats: PR-016 (what the in-memory copy holds)

### PR-038: The reassessment's table has the weakness the reassessment describes

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `test-plan.md § Promised outcomes`: each row names a defect its case must
    detect, and a result gets a row for each path or setting it has to hold on
  - `plan.md § Reassessment`, items 3 - 5: say why the first table fell short, and
    item 5 gives the right additions
  - `test-plan.md § Completion criteria`: the author makes the named defect once
    for the rows checked by C5, C15, C30, C41, and C43
- Finding: A row counted as covered once it named a case, whether or not the case
  could fail.
- Why it matters: The same gap could return in the next edit.
- Suggested response: Fixed by the new column. PR-042 covers three rows where the
  column is filled in wrongly. PR-040 and PR-041 show its limit, since the column
  can't help with a result that has no row.
- Corroborated by: adversarial implementation and verification

### PR-039: A blank name beside a real one has no stated result

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md § wfctl arch accept` and `plan.md § How the accept runs`,
    step 2: a blank name beside another is refused, and a blank name alone acts
    as no names
  - `test-plan.md § Obligations` O36 and `§ Cases` C41 and C42
- Finding: The accept could have dropped the blank name or refused the run.
- Why it matters: A script with an unset variable produces this command.
- Suggested response: Fixed in both files. A blank-only name matches what
  `_accept_record` does today.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (the output for some names isn't stated)

### PR-040: No case shows that `agent-accept` still makes the settings check (TR-026)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § How the accept runs`: `agent-accept` "runs step 1 as it does
    today", and `spec.md § FR-016` keeps that command as it is
  - `test-plan.md § Promised outcomes`: the row for a missing protection names
    C39, and its defect is about the user's accept only
  - `tests/test_prompted_needs_ask_rule.py`: the `COMMANDS` list behind C39's test
    leaves out `agent-accept`
  - `tests/test_arch_agent_accept.py`, which C16 reuses: every test runs with the
    `ask_rules_installed` fixture, which makes the check find no gaps
- Finding: The split moves this check, since it now runs once for the command and
  not once for each record. If it ends up only in the user's accept, every case
  in the plan and every existing test still passes. A scratch test confirmed that
  `agent-accept` refuses today, under Claude Code and under Bob Shell.
- Why it matters: `agent-accept` asks nobody. The comment in `_accept_record` says
  why it needs the check: without the `ask` rule for `wfctl auto-approve on`, the
  agent could turn on the mode that `agent-accept` trusts.
- Suggested response: Add `agent-accept` to `COMMANDS`, which also covers the Bob
  Shell test that uses the list. Have C39 show O17 too, and add a `Promised
  outcomes` row for this command. `plan.md § Project Structure` then lists that
  test file, since it changes.
- Corroborated by: testing review, security and reliability
- Repeats: PR-032 (a case leaves out an outcome its source states)

### PR-041: No case saves unreadable bytes before the first read ahead of a write (TR-027)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § What a failed write prints`: a file that couldn't be read prints
    `✗ wfctl couldn't write record-b.`
  - `plan.md § How the accept runs`, step 7: reads the records again before each
    write, and then `accept` or `redraw` reads the file once more
  - `test-plan.md § Cases`: C5 moves the file away before the first of those
    reads, and saves bytes that aren't UTF-8 before the second
  - `wfctl/arch/_records.py`, `parse_record`: returns an empty text for a file it
    can't decode
- Finding: No case saves those bytes before the first read. A scratch test
  confirmed that the two ways to read the file differ. Opening it raises a
  `ValueError` that isn't an `OSError`, while `load_records` returns the record
  with an empty text.
- Why it matters: Code that handles only `OSError` there ends in a traceback after
  the first record is accepted, with no count and no resume command. Code that
  uses the reloaded record finds that its text differs, and says the record
  changed, which isn't the line the plan gives. Today's `agent-accept` handles
  both errors at that read, so code that reuses its handler is correct.
- Suggested response: Add a row to C5 where the second file is saved with those
  bytes while the first is written, and a `Promised outcomes` row for it. It
  expects the same line and the same summary as the other three.
- Corroborated by: testing review
- Repeats: PR-032 (a case leaves out an outcome its source states)

### PR-042: Three `Promised outcomes` rows name a defect their case wouldn't detect (TR-028)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Promised outcomes`: a case "counts only if that defect would
    show up in the setup it describes"
  - The C5 row, "sorts either list": C5's accepted list holds one name
  - The C6 row, "accepts an accepted record again": C6's command doesn't name the
    accepted record
  - The C38 row, "saves every record at the end of the run": an interrupt during
    the second save leaves the files C38 expects
- Finding: The three rows don't meet the table's own rule.
- Why it matters: A reader would trust rows that can't fail for the reason they
  give. No promised result goes unchecked once C34 states the order of its
  accepted list, since C7 detects the second defect and the third breaks no
  promise.
- Suggested response: Have C34 list both records in the order named, with its own
  row. Give the C6 and C38 rows defects those cases can detect.
- Corroborated by: testing review
- Repeats: PR-038 (the table marks a result as covered when it isn't shown)

### PR-043: Two results in the contract have no `Promised outcomes` row (TR-029)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/cli.md § wfctl arch accept`: a run stopped by an older record
    prints `✗ record-b cannot be accepted yet.` and the reason
  - `contracts/cli.md § Text that shows the old form`: `docs/reference.md` shows
    both `Log` wordings and the resume output
  - `test-plan.md § Cases`: C29 and C22 reach these results
- Finding: The table has no row for either one. C29 also says only that the run
  "gives that reason", so a test could pass with the wrong line above it.
- Why it matters: The completion criteria count the table's rows, so a test could
  leave these out and still meet them.
- Suggested response: Add the two rows, each with its defect, and quote the
  contract's first line in C29. No new case is needed.
- Corroborated by: testing review
- Repeats: PR-038 (the table marks a result as covered when it isn't shown)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §How the accept runs, step 2 | covered |
| FR-002 | plan.md §How the accept runs, step 4 | covered |
| FR-003 | plan.md §How the accept runs, step 5 | covered |
| FR-004 | plan.md §How the accept runs, step 2 | covered |
| FR-005 | plan.md §How the accept runs, step 3 | covered |
| FR-006 | plan.md §How the accept runs, step 3; data-model.md §The approval wording | covered |
| FR-007 | plan.md §How the accept runs, step 6 | covered |
| FR-008 | research.md §R1; plan.md §Order of work, step 3 | covered |
| FR-009 | data-model.md §The approval wording | covered |
| FR-010 | data-model.md §The three cases | covered |
| FR-011 | plan.md §How the accept runs, steps 4 and 7; research.md §R2, §R3 | covered |
| FR-012 | plan.md §How the accept runs, step 8 | covered |
| FR-013 | plan.md §How the accept runs, step 8; plan.md §What a failed write prints | PR-041, PR-042, and PR-043 for its tests |
| FR-014 | plan.md §A record that changes during the run; research.md §R4, §R9 | PR-042 for its tests |
| FR-015 | plan.md §How the accept runs, steps 1 - 5 | covered |
| FR-016 | plan.md §How the accept runs, last paragraph; research.md §R7 | PR-040 for its tests |
| FR-017 | plan.md §Project Structure; contracts/cli.md §Text that shows the old form | PR-043 for its tests |
| SC-001 | plan.md §Summary | covered |
| SC-002 | research.md §R1 | covered |
| SC-003 | plan.md §How the accept runs, steps 4 and 5 | covered |
| SC-004 | plan.md §How the accept runs, step 8 | covered |
| SC-005 | quickstart.md §The approval prompt | covered by a walkthrough |

## Assumptions challenged

- A write rarely fails once every check has passed. Explicit in `spec.md` and
  the design record, and reasonable.
- Comparing the fingerprints first catches every edit to a drawing that lands
  before that comparison. Checked: the fingerprint text leaves out an SVG that's
  missing or broken, so removing or breaking one changes it. An edit that lands
  after the comparison can still fail a later check. The table's first row covers
  that, and the values on the `Log` line are still the checked ones.
- A file with bytes that aren't UTF-8 raises a `ValueError`. Checked, and the plan
  now says so.
- `agent-accept` can still sign off a drawing that changes just before its write.
  Explicit in `plan.md`, and the user chose to leave it to #925.
- The existing tests move to `--yes` without changing what they check. Mostly
  checked. `test_a_redraw_of_the_revision_leaves_the_predecessor_alone` replaces
  `redraw` with a function that takes only `expect`, so it also has to take
  `expect_drawings`. The test would fail at once without it, so this isn't a
  finding.
- The author can make the named defects with `wfctl fault run`. Checked: the
  command takes patches, and the trunk's `wfctl.json` declares the test command
  it runs.
- Claude Code shows every name in its prompt. Explicit in `design.md`, and the
  walkthrough tests it with two names.

## Reviewer disagreement

- None on PR-040, PR-041, or PR-042. The scratch test supports the first two.
- On PR-043, the testing review says the cases already check both results. This
  review agrees that they reach both, but C29 doesn't quote the line above the
  reason. The priority stays the same.

## Strengths worth preserving

- The write returns a reason and each command picks its own words, so the user's
  accept can change its messages without changing `agent-accept`.
- Naming a defect for each result found three gaps no review had reported, such as
  cases that named their records in alphabetical order.
- C30 now covers both kinds of record, both kinds of edit, and both moments, which
  are the paths the earlier gaps came from.
- The plan says why the drawings are compared first, so a later edit is less
  likely to move the comparison.
- No correction added a component. The only new mechanisms are still
  `RecordChanged` and `expect_drawings`, which trace to the user's decision of
  2026-12-15.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

# Testing review: Accept several records with one approval

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 9b947a1dd5f62eaf9baccebfd86dc19512316cc1 | test plan |
| spec.md | 001abb841673fbd4235168b5c1597bc68d2f98b4 | requirements |
| design.md | 291dcca8ec4e8ed1c3b33e2ead00e356e9d72142 | design |
| plan.md | be930ca84417ef962b044c41965059c546953404 | implementation plan |
| research.md | 3466b723f2f7eefa43457cbe5cb155e0c141d2fd | research |
| data-model.md | 8bbf24211985105e76982be3dede4da4fb22d053 | data model |
| quickstart.md | d9c1dae07c78b054640e1ac6d35d6a2f266e2512 | walkthroughs |
| contracts/cli.md | 209055e91f4b8aa108b0ea2223eb9c2bba7d078d | contract |
| issue #756 | 1d47501672eecf29691c05f1057b2efdc8c6ca15 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/amended-record-needs-new-accept.md | 5706e00703094a127c5c10650345dd5d4ca71367 | record |
| docs/architecture/accept-supersedes-predecessor.md | 0da9a3721ea6a9b812c1a9d10108d03c69d981dc | record |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 | record |
| docs/architecture/design/756-accept-checks-before-writing.md | 80c6cb98786a5ac581db36c8a060312a1705801a | design record |
| docs/architecture/prompt-approves-person-commands.md | bb8b6cb9e5dcbca42c20d2d0b83e4ac75f68edcd | record this branch edits, left out of the plan's Inputs on purpose |

Every identity in the plan's `Inputs` table matches the file or issue as it reads now.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 726abb5ed114878bf9b999bbe1991d09dbce9fcd
- Context: fresh
- Rubric: every part, limited to the corrections the user named: TR-019 to TR-025, the text changed to fix them, and the `Promised outcomes` table. Exemption claims had nothing to check, since the plan claims none. A script checked the cross-references for all 37 obligations, 43 cases, and 132 rows. Every reference names a row that exists, and the obligations and cases name each other in both directions.

For each of the 132 rows, the reviewer pictured the code with the named defect and checked whether the case, with the setup it describes, would fail. 129 rows hold. TR-028 gives the three that don't. TR-026 and TR-027 are promised results that no row or case covers on one path.

## Findings

### TR-001 · BLOCKER · fixed

- About: O9, P6
- Evidence: test-plan.md § Failure families gave P6 the case C9, which changes nothing between the check and the write.
- Why it matters: code that writes from the in-memory copy in research R2 passed every case.
- Response: fixed by O28 and C29, which change the older record while the first record is written. P6 names C29.

### TR-002 · MAJOR · fixed

- About: O10, O11, O12
- Evidence: test-plan.md § Cases had no case at a terminal with `CLAUDECODE` set.
- Why it matters: code that checks for Claude Code first would claim a prompt that never appeared.
- Response: fixed by O31 and C32.

### TR-003 · MAJOR · fixed

- About: C2, C18, C26 (O2, O19, O25)
- Evidence: test-plan.md § Cases described all three only by what doesn't change, so they passed before the code exists.
- Why it matters: the testing policy asks for a test that fails first.
- Response: fixed in C2, C18, and C26, which assert the refusal and exit 1. Today, each one exits 2.

### TR-004 · MAJOR · fixed

- About: O5, O22
- Evidence: test-plan.md § Cases covered neither an empty accepted list nor an empty outstanding list.
- Why it matters: code that always prints the resume command would print one with no names.
- Response: fixed by O32, C33, and C34.

### TR-005 · MAJOR · fixed

- About: P2, spec.md Edge Cases
- Evidence: test-plan.md § Obligations had no row for a run killed partway.
- Why it matters: code that prints the summary from a `finally` block would pass every case.
- Response: fixed by O33 and C38.

### TR-006 · MAJOR · fixed

- About: O17, C16
- Evidence: test-plan.md § Cases C16 reused tests that only look for a line inside the output, and none passed two names.
- Why it matters: a count or a `--yes` hint could leak into `agent-accept`'s output.
- Response: fixed by C35, C36, and C16's listing test. TR-026 covers one refusal they don't reach.

### TR-007 · MAJOR · fixed

- About: O18, C17
- Evidence: test-plan.md § Obligations O18 covered only the plain form, and plan.md moved the guard's `--agreed` tests to `--yes`.
- Why it matters: the guard would keep reading `--agreed` with no test for it.
- Response: fixed by C37, O18, and plan.md § Project Structure.

### TR-008 · MAJOR · fixed

- About: O16, C15
- Evidence: test-plan.md § Obligations O16 and § Cases C15 named no exit code.
- Why it matters: code that returns the last record's result would exit 0 when an earlier record failed.
- Response: fixed in O16 and C15.

### TR-009 · MAJOR · fixed

- About: O13, O21, C12, C22
- Evidence: test-plan.md § Obligations O21 left out the listing, and no case read its last line.
- Why it matters: the listing could still print `--agreed`, which the option parser now refuses.
- Response: fixed in O21 and C12.

### TR-010 · MAJOR · fixed

- About: O21, C22, P11
- Evidence: test-plan.md § Cases C22 only searched the installed skill, and testing-policy.md says the author "exercises what changed".
- Why it matters: a closing line with the wrong option order would pass a search.
- Response: fixed in C22, which runs the command the closing lines give.

### TR-011 · MINOR · fixed

- About: O24, C25
- Evidence: test-plan.md § Obligations O24 says `doctor` still reads the fingerprint, and C25 named only a test that checks the `Log` line.
- Why it matters: the second half of O24 had no case.
- Response: fixed in C25, which now also names `test_accepting_a_changed_record_appends_a_redrawn_line_and_clears_the_warning`. That test checks that the warning is gone.

### TR-012 · MINOR · fixed

- About: P4, C15, C26
- Evidence: test-plan.md § Failure families gave P4 "C15 for the dry run and the accept", but C15 compares the dry run with `check-accept`.
- Why it matters: a reader would think C15 shows that the dry run and the accept agree.
- Response: fixed in P4, which names C28 for that, and in C26, which also runs its refusal as a dry run.

### TR-013 · MINOR · fixed

- About: O5, C5, Assumptions
- Evidence: test-plan.md § Assumptions made a write fail by replacing the arch package's write function.
- Why it matters: C5 didn't show that a real failed write leaves the record whole.
- Response: fixed in C5 and § Assumptions. The failure now happens in `os.replace`, inside `write_atomic`.

### TR-014 · MINOR · fixed

- About: Inputs
- Evidence: test-plan.md § Inputs leaves out `docs/architecture/prompt-approves-person-commands.md`.
- Why it matters: if its text changes before the accept, no step sends the plan back for a refinement.
- Response: fixed in § Assumptions, which says why it has no row and when the plan has to be refined. The test plan contract gives no row to a file the change edits.

### TR-015 · MAJOR · fixed

- About: O29, C30
- Evidence: test-plan.md § Cases C30 named three records and said nothing about the third, the count, the lists, or the exit code.
- Why it matters: code that skips the changed record, accepts the third, and exits 0 passed C30.
- Response: fixed in O29 and C30, which now assert all four.

### TR-016 · MAJOR · fixed

- About: O22, C23, C34
- Evidence: test-plan.md § Cases C23 and C34 didn't check that a record counts as accepted when its older record can't be marked.
- Why it matters: code that prints `0 of 2 accepted` passed both cases.
- Response: fixed in O22, C23 (`1 of 2 accepted`), and C34 (`2 of 2 accepted`).

### TR-017 · MAJOR · fixed

- About: O29, C30
- Evidence: test-plan.md § Cases C30 had one row for an edit just before the write, and it covered only the text on an unnamed path.
- Why it matters: wfctl could sign off a drawing no check read.
- Response: fixed in C30, which covers the text and the drawing just before the write, for a proposed record and for a drawing sign-off. plan.md says how the write compares the drawing, with `expect_drawings`.

### TR-018 · MINOR · fixed

- About: C11, C14, C18
- Evidence: test-plan.md § Cases marked all three `new`, and they repeated existing tests.
- Why it matters: two tests would cover one obligation.
- Response: fixed in all three rows, which now name the existing test and what changes in it.

### TR-019 · MAJOR · fixed

- About: O29, C30
- Evidence: test-plan.md § Cases C30 had no row for a drawing that changes just before a drawing sign-off.
- Why it matters: code that gives `expect_drawings` to `accept` and not to `redraw` passed every case.
- Response: fixed in C30, which now covers all eight combinations of record, edit, and moment, plus two drawing edits that another check would refuse. If `redraw` ignores `expect_drawings`, it signs off the new drawing, and C30 fails because the second record gained a `Log` line.

### TR-020 · MAJOR · fixed

- About: O2, C2, Assumptions
- Evidence: test-plan.md § Assumptions moved four existing dry run tests and one two-line test to `--yes` without changing what they check. No case showed `Nothing was accepted.` for one name.
- Why it matters: the four tests would fail on correct code and pass on code that leaves the sentence out.
- Response: fixed by C42, which names the four tests, by C4, which names the two-line test, and by the corrected assumption.

### TR-021 · MAJOR · fixed

- About: O5, C5
- Evidence: test-plan.md § Cases C5 made only the write fail. No case moved a named record between its check and its write.
- Why it matters: code that doesn't handle a missing record ends in a traceback after the first record is accepted.
- Response: fixed in C5, which moves the second file away while the first is written. TR-027 covers the other way that same read can fail.

### TR-022 · MAJOR · fixed

- About: O16, C15
- Evidence: test-plan.md § Cases C15 ran only where the missing `--yes` refusal and the settings check couldn't refuse.
- Why it matters: C15 passed on a dry run that makes either refusal.
- Response: fixed in C15, which adds a terminal with Claude Code's variable set and no `ask` rules. `claude_code_shell` is true there whether or not there's a terminal, so both refusals would fire if the dry run didn't skip them.

### TR-023 · MINOR · fixed

- About: C4, C10
- Evidence: test-plan.md § Cases marked both `new`, and they repeated parts of two existing tests.
- Why it matters: the user asked that each test cover its own obligation.
- Response: fixed in both rows, which now change the existing tests.

### TR-024 · MINOR · fixed

- About: C2, C27, C28, C30, C38
- Evidence: test-plan.md § Cases left results out of five rows that it says every row states.
- Why it matters: the person who writes the test had to find them in other files.
- Response: fixed in all five rows. C38's exit 130 matches what typer returns for an interrupt.

### TR-025 · MINOR · fixed

- About: C30, Assumptions
- Evidence: test-plan.md § Assumptions made the edit in a wrapper around the function that reads the record's lines, which `accept` calls after it builds the fingerprint.
- Why it matters: the test could have expected a refusal that correct code doesn't make.
- Response: fixed in § Assumptions. The edit now happens in a wrapper around `accept` or `redraw`.

### TR-026 · MAJOR · open

- About: O17, O35, C16, C35, C39
- Evidence: plan.md § How the accept runs says `agent-accept` "runs step 1 as it does today". Step 1 refuses when the guard hook or an `ask` rule is missing. spec.md FR-016 says `agent-accept` must behave as it does today. test-plan.md § Promised outcomes has a row for that refusal on the user's accept (C39, "drops the settings check from the accept") and none for `agent-accept`. No existing test shows it either:
  1. Every test in `tests/test_arch_agent_accept.py`, which C16 reuses, runs with the `ask_rules_installed` fixture. That fixture makes the check report no gaps.
  2. The `COMMANDS` list behind C39's test, in `tests/test_prompted_needs_ask_rule.py`, leaves out `agent-accept`.
  3. C35 runs one accept that succeeds and one refusal, and doesn't say the settings lack a protection.
- Why it matters: the split moves this check, since it runs once for the command instead of once for each record. If it moves into the user's accept alone, `agent-accept` loses it, and every case still passes. The comment in `_accept_record` says why the agent's accept needs it: without the `ask` rule for `wfctl auto-approve on`, the agent could grant itself the mode that `agent-accept` trusts.
- Response: add `agent-accept` to the commands C39's test runs, have C39 show O17 too, and add a row to `Promised outcomes` with the defect "runs the settings check only for the user's accept".

### TR-027 · MAJOR · open

- About: O5, C5
- Evidence: plan.md § What a failed write prints gives one result for a file that "couldn't be read or written". The accept reads a named record twice after its check: once for its own comparison, and once inside `accept` or `redraw`. test-plan.md § Cases C5 moves the file away before the first read, and saves bytes that aren't UTF-8 before the second. No case saves those bytes before the first read. § Promised outcomes names the moment in its row, "can't be decoded just before its write", and has no row for the earlier one.
- Why it matters: Python raises a `ValueError` for those bytes, not an `OSError`. Code that handles only `OSError` around the first read passes C5, then ends in a traceback after the first record is accepted, with no count and no resume command. Code that uses the reloaded record instead gets an empty text, since `parse_record` returns one for a file it can't decode. It then prints that the record changed, which isn't the line the plan gives. No test in `tests/test_arch_agent_accept.py` saves a file that can't be decoded, so C16 doesn't catch either one.
- Response: add a row to C5 where the second file is saved with those bytes while the first is written. It prints the same line and the same summary.

### TR-028 · MINOR · open

- About: C5, C6, C38
- Evidence: test-plan.md § Promised outcomes says a case "counts only if that defect would show up in the setup it describes". Three rows don't meet that:
  1. C5, "sorts either list". C5's accepted list holds one name, so sorting it changes nothing. C34 is the only failed run with two accepted names, and it says only that the run "lists both as accepted", without the order.
  2. C6, "accepts an accepted record again". C6 runs a command that names only the two outstanding records, so nothing asks wfctl to accept the first one again. C7 would catch this defect.
  3. C38, "saves every record at the end of the run". With that defect, an interrupt during the second save still leaves the first record accepted and the second proposed, so C38 passes. The defect doesn't break the row's result either.
- Why it matters: a reader would trust three rows that can't fail for the reason they give. The priority is MINOR because another case covers the second defect, the third one breaks no promise, and C34's records are already named out of alphabetical order, so its test shows the first once it states the order.
- Response: have C34 list both records in the order named, and give it its own row for the accepted list. Give the C6 row a defect C6 can catch, such as a failed write that leaves its `Log` line behind. Give the C38 row one too, such as code that catches the interrupt and still writes the second record.

### TR-029 · MINOR · open

- About: C22, C29
- Evidence: test-plan.md § Promised outcomes has no row for two results that contracts/cli.md gives. The cases already check both:
  1. A run stopped by an older record prints `✗ record-b cannot be accepted yet.` and the reason. C29 checks the reason.
  2. `docs/reference.md` shows both `Log` wordings and the output after a failed write. C22 checks them.
- Why it matters: the completion criteria count the table's rows, so a test could leave these out and still meet them.
- Response: add the two rows, each with its defect. No new case is needed.

## Disagreements

- C30's two extra rows remove a proposed record's drawing and put a signed-off record's drawing back. No row removes the drawing of a drawing sign-off. That isn't a finding, since the defect both rows name, comparing the fingerprints after the other checks, already fails C30 for `accept` and for `redraw`.
- C30 doesn't use an amended record. That isn't a finding, since an amended record and a proposed one go through the same call to `accept`.
- C42's blank name row compares the dry run with the real run and doesn't name the line both print. It still detects its defect, since a blank name read as an unknown record adds `Nothing was accepted.` to the real run alone.
- C7 and C2 both name a set of records where one fails its check. They stay separate, since C7 starts from the files a failed write leaves.
- C30 repeats three `agent-accept` tests for the user's accept. That isn't a duplicate, since the current code makes the comparison only for the agent.
- `agent-accept` can still sign off a drawing that changes just before its write. That isn't a finding here, since #925 covers it and the user asked for the command to stay as it is.
- The corrections contradict nothing in spec.md, data-model.md, the contract, or the design record. research.md R2 now marks the older record only when `predecessor_outcome` returns `mark`, so it agrees with the contract about a proposed older record named second.

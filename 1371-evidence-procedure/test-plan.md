# Test plan: Correct the four rules in the evidence procedure

Route: no-spec
Depth: light

The change edits the procedure in `docs/architecture/scans/1304-evaluation.md`, adds a script that holds the same rules (`docs/architecture/scans/1371-evidence-rules/evidence_rules.py`), its tests (`tests/test_evidence_rules.py`), and a scan (`docs/architecture/scans/1371-evaluation.md`). The script takes made-up labels and returns results. The draft rules at `149cfc0a` and the corrected ones are two settings of the same script, so each correction can be turned off alone.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 796f99717b18e5384caf0dc13045436653941178 |
| preparation.md | 752185db94a6aa93947a97b31375ca9a976942b1 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. Documentation is exempt from a new behavioral test, but this plan claims no exemption, since #1371 asks for the check and #1438 will call the script. The failing tests are committed before the corrected rules.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, examples 1a and 1b | Content that was never permitted is deleted when it's found, with its copy, excerpts, and notes. Content whose permission was withdrawn later is set aside, then deleted when the storage time runs out | unit | planned | C1, C2 |
| O2 | AC2, examples 2a and 2b | A record with a human coauthor is Unknown until the developer names their part, and then counts only for that part | unit | planned | C1, C2 |
| O3 | AC3, examples 3a and 3b | A coding claim counts only while its own code record is supported | unit | planned | C1, C2 |
| O4 | AC4, examples 4a to 4c | A sign whose source is withdrawn can't make a choice count, and still counts against "I wrote it" | unit | planned | C1, C2 |
| O5 | AC5, examples 5 to 10 | Each combined example gives the listed judgment, coding, and content results | unit | planned | C1 |
| O6 | AC5, the five statements | Each statement holds for every combination of the examples' inputs, over every sequence of up to two losses | unit | planned | C4, C5 |
| O7 | AC6 | The rules at `149cfc0a` give the wrong result for 1a, 2a, 3a, and 4a, and the right one for their controls | unit | planned | C2 |
| O8 | AC6 | Turning off any one corrected rule makes at least one example fail | unit | planned | C3 |
| O9 | AC7, finding 3's results table | The 18 rows give the group, judgment, and coding results the report lists | unit | planned | C6 |
| O10 | AC7, finding 6's six problems | The six cases give the results the report requires | unit | planned | C7 |
| O11 | AC8 | Someone who didn't write the corrections works out every result from the text before seeing the expected ones, records each difference, and adds at least three examples that combine two or more rules | walkthrough | planned | C10 |
| O12 | AC9 | The scan lists each of known limits 13 to 22 as corrected or kept, with a reason | walkthrough | planned | C11 |
| O13 | AC10 | The script reads no file, process, or network, and the scan lists every input | unit | planned | C8 |
| O14 | AC11 | The maintainer approves the procedure in a dated comment that names the commit | walkthrough | escalated | — |
| O15 | issue #1371, "make the table part of the procedure" | The decision table in the procedure and the script give the same answer for every combination in the table | unit | planned | C9 |
| O16 | Procedure, "The default is Unknown" and step 2 | A review comment the developer wrote counts for judgment and never for coding | unit | planned | C12 |
| O17 | Procedure, step 1's facts kept without storage, and step 8's "Storage never granted" row | A source without storage stops supporting a choice when the run ends, and its limits stay | unit | planned | C12 |
| O18 | Procedure, "The default is Unknown", with example 6 | Words found beside never-permitted content don't count until the developer says they give nothing away about it | unit | planned | C12 |
| O19 | Known limit 17, with examples 4a and 4b | An answer given after seeing a source rests on that source, unless the developer says they remember it | unit | planned | C12 |
| O20 | Procedure, "not covered here is Unknown" | A label outside the listed values is refused with a message naming it, never read as a value | unit | planned | C13 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: each example 1a to 10 gives its listed results under the corrected rules, checked after each step where the example has several (1b set aside then deleted, 4a before and after the withdrawal) | O1, O2, O3, O4, O5 | yes |
| C2 | new: under the draft rules, 1a, 2a, 3a, and 4a give the wrong result and 1b, 2b, 3b, 4b, and 4c the right one | O1, O2, O3, O4, O7 | |
| C3 | new: with each corrected rule turned off alone, at least one example gives a different result from the listed one | O8 | yes |
| C4 | new: the five statements hold for every combination, with each statement worked out from the raw inputs and not from the script's own helpers. The test also asserts that the sweep holds both choices that count and choices that don't | O6 | yes |
| C5 | new: the sweep can fail. The draft rules break statements 1, 2, and 4, limits that vanish with their source break statement 3, and a loss that brings deleted content back breaks statement 5 | O6 | |
| C6 | new: finding 3's 18 rows, under the draft and the corrected rules | O9 | |
| C7 | new: finding 6's six problems, under the draft and the corrected rules | O10 | |
| C8 | new: the script imports only modules that do no input or output, and calls no `open`, `exec`, `eval`, or `__import__` | O13 | |
| C9 | new: the test reads the decision table from the procedure and compares each row with the script. A missing table, or a combination no row covers, fails | O15 | yes |
| C10 | walkthrough: a fresh-context subagent gets the corrected procedure and the examples with no expected results | O11 | |
| C11 | walkthrough: read the scan's list of limits 13 to 22 against the procedure's changes | O12 | |
| C12 | new: four added examples, one each for O16 to O19, with the opposite label as a control | O16, O17, O18, O19 | yes |
| C13 | new: a misspelled, empty, or wrongly typed label raises an error that names the label | O20 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9: the table's cells are matched exactly, so an unknown cell fails instead of being skipped |
| P2 silence reads as success | C4 and C9: an empty sweep, a missing table, and an uncovered combination each fail |
| P3 presence stands in for the condition | C4: the sweep asserts both kinds of outcome occur, not only that it ran |
| P4 two components disagree | C9: the table and the script are compared. C10 checks the rest of the text, which no test can |
| P5 gate trusts an input the actor can change | no: the script is a check on labels and gates nothing |
| P6 fallback inherits another's state | no: each evaluation starts from its own labels and keeps no state |
| P7 shipped step can't be invoked | no: no step or skill ships |
| P8 second host behaves like the first | no: plain Python with no shell |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C13 |
| P11 instructions contradict the code | C9 and C10 |

## Escalations

- E1  Whether the corrected procedure is approved for use. Decides: maintainer. Held: the scan and the PR say it isn't approved, and the PR uses no closing keyword.

## Assumptions

- The labels are right. Whether someone can recognize private content or a constraint in a real project is known limits 2 and 5.
- Granting a permission again after a loss isn't modeled, since step 8 has deleted content read again from the start.
- Step 6's periods and step 7's threshold of three aren't in the script, because no correction changes how they count.

## Completion criteria

- C1, C3, C4, C9, C12, and C13 fail on the draft rules and pass on the corrected ones.
- Every other test case passes under the rules it names.
- C10 is recorded with every difference. A new material defect stops the work and goes to the maintainer.
- The full `wfctl verify` passes, and ruff and mypy pass on the script's folder, which the repository's commands don't cover.
- E1 is answered before the issue closes.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) O20 and C13 don't cover a label the caller leaves out, so a missing permission could read as granted.
- TR-002 (MAJOR) No case checks the copy, excerpts, and notes of a private part one by one, or limit 13's correction.
- TR-003 (MAJOR) No case has a human coauthor beside a sign of an agent, or beside "an agent wrote it", before a loss.
- TR-004 (MAJOR) No case covers a sign whose source expired, and O6 doesn't name the kinds of loss.
- TR-005 (MAJOR) No case covers a settled conflict whose source is then lost.
- TR-006 (MAJOR) Example 6's inputs lack the answer O18 requires, so O5 and O18 disagree.
- TR-007 (MAJOR) C7 doesn't assert "not read", and F6-4 has the same labels as example 1a.
- TR-008 (MAJOR) C10 leaves out the three added examples and doesn't keep the expected results from the checker.
- TR-009 (MAJOR) No case reads the scan's list of inputs, which is AC10's evidence.
- TR-010 (MAJOR) The change to one dated confirmation has no obligation.
- TR-011 (MINOR) Two of C12's examples already pass on the draft rules, and C13 doesn't test a rule.
- TR-012 (MINOR) O6 leaves out the exceptions in known limits 10 and 11.
- TR-013 (MINOR) O20 cites a rule that gives Unknown, not a refusal.
- TR-014 (MINOR) P1 leaves out C8, and nothing shows that C8 can fail.
- TR-015 (MINOR) C3 doesn't list the rules it turns off.

Reviewed: test-plan.md (planned part) 04f876cc1f69069d2688f8928bb284686870d8f7 on 2026-12-28T15:54Z

## Open clarifications

None.

## Implementation

Coverage: pending. The gap analysis runs once the rules are final. The smaller rules replaced the tests on 2026-12-28 (faf965e6 fails, 138b18cb passes), and the planned part above still describes the earlier ones. It's updated once the maintainer decides what happens after the third check.

### Case evidence

Every new test is in `tests/test_evidence_rules.py`.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | test_each_example_gives_its_listed_result | failed at 6fb2adf6: `AssertionError` from `assert differences(name, er.CORRECTED) == []` on 1a, 2a, 3a, 4a, 5, 6, 8, 9, and 10; passes at 08e9f664 |
| C2 | test_the_draft_gets_exactly_the_four_reported_problems_wrong | can't fail before: it shows what the draft does; passes at 08e9f664 |
| C3 | test_turning_off_any_one_correction_breaks_something | failed at 6fb2adf6 for all seven corrections; passes at 08e9f664 |
| C4 | test_the_five_statements_hold_for_every_combination | failed at 6fb2adf6: `assert {1: 37, 2: 19824, 4: 4804, ...} == {1: 0, 2: 0, ...}`; passes at 08e9f664 |
| C5 | test_the_sweep_can_fail | can't fail before: it shows that broken rules are caught; passes at 08e9f664 |
| C6 | test_finding_3s_results_still_hold | can't fail before: shows behavior the change keeps; passes at 08e9f664 |
| C7 | test_finding_6s_six_problems_stay_fixed | can't fail before: shows behavior the change keeps; passes at 08e9f664 |
| C8 | test_the_script_reads_nothing | can't fail before: the script never read anything; passes at 08e9f664 |
| C9 | test_the_procedures_decision_table_matches_the_script | failed at 6fb2adf6: `assert set() == {...}`, since the procedure had no table; passes at 08e9f664 |
| C10 | walkthrough: `independent-check/result.md` and `independent-check-2/result.md` | The first ran at 08e9f664: 42 of 42 cases match, and four gaps found. The second ran at bb150d7d: 51 of 51 cases match, and five material problems found. The third (`independent-check-3/result.md`) ran at 138b18cb: 61 of 61 cases match, and nine material problems found. Not accepted. Decides: maintainer |
| C11 | walkthrough: limits 13 to 22 | not written: the scan waits for the maintainer's answer on C10. Decides: maintainer |
| C12 | test_each_example_gives_its_listed_result (the `ADDED` examples) and test_a_source_without_storage_stops_supporting_when_the_run_ends | failed at 6fb2adf6 for O17, O18, and O19. The draft already gave O16's result; passes at 08e9f664 |
| C13 | test_a_label_the_procedure_doesnt_name_is_refused and test_a_label_left_out_is_refused | can't fail before: the script refused bad labels from its first commit; passes at 08e9f664 |

### Gaps

Pending with the coverage above.

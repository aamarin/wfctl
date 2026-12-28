# Test plan: Correct the evidence procedure for the first evaluation

Route: no-spec
Depth: light

The change rewrites the procedure in `docs/architecture/scans/1304-evaluation.md` for #1305's first evaluation: personal projects, in one run. It also changes the script that holds the same rules (`docs/architecture/scans/1371-evidence-rules/evidence_rules.py`), its tests (`tests/test_evidence_rules.py`), and a scan that isn't written yet (`docs/architecture/scans/1371-evaluation.md`). The script takes made-up labels and returns results. #1304's draft rules and the corrected ones are two settings of the same script, so each rule can be turned off alone.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 0bc44d7977db076100a124cc911e3c8dd7f15287 |
| narrow-first-version.md | 9e40912a2ac6ddcce9f31c188c79564c5908f802 |
| preparation.md | 752185db94a6aa93947a97b31375ca9a976942b1 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. Documentation is exempt from a new behavioral test, but this plan claims no exemption, since #1371 asks for the check and #1438 will call the script. The failing tests are committed before the corrected rules.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC2, examples 1a and 1b | Everything from the run is deleted when private content is found, and when a permission is withdrawn | unit | planned | C1, C2 |
| O2 | AC4, examples 2a and 2b | A record from a shared commit is Unknown until the developer names their part, and then counts only for that part. A sign of an agent, or "an agent wrote it", doesn't change that | unit | planned | C1, C2, C15 |
| O3 | AC5, examples 3a and 3b | A coding claim needs code that shows the choice, so a comment can't stand in for it. Losing either record discards the run | unit | planned | C1, C2 |
| O4 | AC6, examples 4a to 4c | Nothing from the run counts after a permission is withdrawn, whether the source helped the choice or counted against it. Before that, judgment is Yes in 4a and 4b | unit | planned | C1, C2, C16 |
| O5 | AC7, examples 5 to 10 | Each combined example gives the listed judgment, coding, and content results | unit | planned | C1 |
| O6 | AC7, the six statements | Each statement holds for every combination of a record's labels, over every sequence of up to two events: private content, client or employer material, a permission that ends, a request to delete, lost evidence, a stop, and a crash. It covers one run, since known limit 24 is about two | unit | planned | C4, C5 |
| O7 | AC8 | The draft's rules give the wrong result for 1a, 2a, 3a, and 4a, and also for 1b, 3b, and 4b, since what those require changed | unit | planned | C2 |
| O8 | AC8 | Turning off any one of the five corrected rules makes a check fail: out-of-scope sources left out, the named part, support for each record, any loss discards the run, and deletion at the finish | unit | planned | C3 |
| O9 | AC9, finding 3's results table | The 18 rows give the group, judgment, and coding results the report lists | unit | planned | C6 |
| O10 | AC9, finding 6's six problems | None of the six comes back. For the ones about permission, the source isn't read | unit | planned | C7 |
| O11 | AC10 | Someone who didn't write the corrections works out every result from the text before seeing the expected ones, records each difference, and adds at least three examples that combine two or more rules. The expected results are kept from them until they finish | walkthrough | planned | C10 |
| O12 | AC13 | The report lists each of known limits 13 to 22 as corrected, kept, or no longer applying, with a reason | walkthrough | planned | C11 |
| O13 | AC14 | The script reads no file, process, or network | unit | planned | C8 |
| O14 | AC15 | The maintainer approves the procedure for the first evaluation in a dated comment that names the commit | walkthrough | escalated | — |
| O15 | issue #1371, "make the table part of the procedure" | The procedure's tables and the script give the same answers: who wrote the record, shared commits, and what ends a run | unit | planned | C9, C17 |
| O16 | Procedure, step 2 | A review comment the developer wrote counts for judgment and never for coding, even on a commit that isn't theirs | unit | planned | C12 |
| O17 | Procedure, step 1's facts kept without storage | A source without storage stops supporting a choice when the run ends | unit | withdrawn (one permission now covers storage, and a source without it isn't read, which O21 covers) | — |
| O18 | Procedure, example 6 | Words found beside never-permitted content don't count until the developer says they give nothing away | unit | withdrawn (the content now discards the run, which O1 and O5 cover) | — |
| O19 | Known limit 17, examples 4a and 4b | An answer given after seeing a source rests on that source | unit | withdrawn (no answer outlives its source, since any loss discards the run) | — |
| O20 | AC1, "each refused", with step 1's "missing" answer | A label outside the listed values, or one that's left out, is refused with a message naming it, and never read as a permission | unit | planned | C13 |
| O21 | AC1 | Out of every combination of a source's labels, only the developer's own repositories and pull requests are read, with permission, and either public or with every contributor's agreement | unit | planned | C14 |
| O22 | AC3 | After a run finishes, only the report and the skill stay. They can't be used while the deletion hasn't succeeded, and no other run starts until it has | unit | planned | C18 |
| O23 | AC3 | After a crash or a failed deletion, the next start deletes what's left before it reads anything | unit | planned | C18, C19 |
| O24 | Step 3, "or may have" | A commit that names only the developer counts only for the part they name if they can't rule out that another person wrote some of it | unit | planned | C1, C9 |
| O25 | Step 3, group 3 | Settling a conflict never credits a commit that doesn't name the developer | unit | planned | C15 |
| O26 | Step 8, known limit 24 | A new run keeps nothing from the one before, and what that costs is shown | unit | planned | C16 |
| O27 | AC11 and AC12 | The report keeps the first evaluation apart from the skill's long-term goal, and lists the safeguards, what they can't detect, and each risk that's left | walkthrough | planned | C11 |
| O28 | AC14 | The scan lists every input the work used, and none is real history | walkthrough | planned | C11 |
| O29 | Procedure, step 7 | A preference needs one explicit, dated confirmation, and no text still asks for two | walkthrough | planned | C10 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: each example 1a to 10, and each added one, gives its listed judgment, coding, and content results | O1, O2, O3, O4, O5, O24 | yes |
| C2 | new: under the draft's rules, the listed examples give the wrong result and the controls that didn't change give the right one | O1, O2, O3, O4, O7 | |
| C3 | new: with each corrected rule turned off alone, a check fails | O8 | yes |
| C4 | new: the six statements hold for every combination, with statement 4 worked out from the raw labels and not from the script's own helpers. The test also asserts that the sweep holds both choices that count and choices that don't | O6 | yes |
| C5 | new: the sweep can fail. The draft's rules break statements 1, 2, 4, and 6, a sign that vanishes with its source breaks statement 3, and a stop that brings the evidence back breaks statement 5 | O6 | |
| C6 | new: finding 3's 18 rows, under the draft's and the corrected rules | O9 | |
| C7 | new: finding 6's six problems, with "not read" asserted for each one about permission | O10 | yes |
| C8 | new: the script imports only modules that do no input or output, and calls no `open`, `exec`, `eval`, or `__import__`. Three samples that break the rule are caught | O13 | |
| C9 | new: the tests read the record table and the shared-commit table from the procedure and compare every row with the script. A missing table, an unknown cell, or a combination no row covers fails | O15, O24 | yes |
| C10 | walkthrough: a fresh-context subagent gets the corrected procedure and the examples, the added ones included, with no expected results | O11, O29 | |
| C11 | walkthrough: read the report and the scan against the issue's criteria | O12, O27, O28 | |
| C12 | new: the added examples for a review comment on someone else's commit, and for a comment whose code doesn't show the choice | O16 | |
| C13 | new: a misspelled, empty, missing, or wrongly typed label raises an error that names the label | O20 | |
| C14 | new: every combination of a source's five labels, compared with the ten that may be read | O21 | yes |
| C15 | new: a settled conflict on the developer's own commit counts, and one on a commit that doesn't name them doesn't. A shared commit beside a sign stays Unknown | O2, O25 | |
| C16 | new: 4a and 4b count for judgment before the withdrawal. A new run without the source that held the sign has no trace of it | O4, O26 | yes |
| C17 | new: every row of the table of what ends a run, during the run and after it, compared with the script | O15 | yes |
| C18 | new: finishing deletes the evidence and leaves the results, and a failed deletion keeps the report and the skill from being used and blocks the next run | O22, O23 | yes |
| C19 | new: after a crash, including one during the final deletion, a start is refused until the cleanup is done | O23 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9 and C17: the tables' cells are matched exactly, so an unknown cell fails instead of being skipped. C8 checks the import list against samples that break it |
| P2 silence reads as success | C4 and C9: an empty sweep, a missing table, and an uncovered combination each fail |
| P3 presence stands in for the condition | C4: the sweep asserts both kinds of outcome occur, not only that it ran |
| P4 two components disagree | C9 and C17: the tables and the script are compared. C10 checks the rest of the text, which no test can |
| P5 gate trusts an input the actor can change | no: the script is a check on labels and gates nothing |
| P6 fallback inherits another's state | C16: a new run starts from nothing |
| P7 shipped step can't be invoked | no: no step or skill ships |
| P8 second host behaves like the first | no: plain Python with no shell |
| P9 install leaves state behind | no: nothing installs. C18 and C19 check what a run leaves, on labels |
| P10 hand-edited value crashes | C13 |
| P11 instructions contradict the code | C9, C17, and C10 |

## Escalations

- E1  Whether the corrected procedure is approved for the first evaluation. Decides: maintainer. Held: the scan and the PR say it isn't approved, and the PR uses no closing keyword.

## Assumptions

- The labels are right. Whether someone can recognize private content or a constraint in a real project is known limits 2 and 5.
- Deleting a run's folder deletes each copy, excerpt, note, and session record in it. The script has one label for all of them, and #1438 tests the deletion on files.
- An agent's session records can be kept in the run's folder. Nobody has tested it (known limit 27).
- Step 6's periods, step 7's threshold of three, and the limit of one restart aren't in the script. The independent check covers them in the text.

## Completion criteria

- Each case marked `yes` fails on the draft's rules and passes on the corrected ones.
- Every other test case passes under the rules it names.
- C10 is recorded with every difference. It needs the maintainer's approval to run. A new material defect stops the work and goes to the maintainer.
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

Coverage: `uv run pytest -q tests/test_evidence_rules.py --cov=docs/architecture/scans/1371-evidence-rules --cov-branch --cov-report=term-missing` at 205f783a: 179 statements and 64 branches, all covered

### Case evidence

Every test is in `tests/test_evidence_rules.py`. The tests for the earlier rules, committed from 6fb2adf6 to 138b18cb, were replaced on 2026-12-28 for the narrower scope.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | test_each_example_gives_its_listed_result | failed at 08b68c78: `assert differences(name, er.CORRECTED) == []` on 23 of the 30 examples; passes at 205f783a |
| C2 | test_the_draft_gets_the_four_reported_problems_wrong | can't fail before: it shows what the draft does; passes at 205f783a |
| C3 | test_turning_off_any_one_rule_breaks_something | failed at 08b68c78: three of the five rules; passes at 205f783a |
| C4 | test_the_six_statements_hold_for_every_combination | failed at 08b68c78: statements were broken; passes at 205f783a |
| C5 | test_the_sweep_can_fail | can't fail before: it shows that broken rules are caught; passes at 205f783a |
| C6 | test_finding_3s_results_still_hold | can't fail before: shows behavior the change keeps; passes at 205f783a |
| C7 | test_finding_6s_six_problems_stay_fixed | failed at 08b68c78: an employer's public repository was read; passes at 205f783a |
| C8 | test_the_script_reads_nothing | can't fail before: the script never read anything; passes at 205f783a |
| C9 | test_the_procedures_decision_table_matches_the_script and test_the_shared_commit_table_matches_the_script | failed at 08b68c78: the procedure had no table with the new columns, and a colleague's code counted; passes at 205f783a |
| C10 | walkthrough: the first three checks are in `independent-check/`, `independent-check-2/`, and `independent-check-3/`, and read the earlier rules | not run on the narrower rules: the check needs the maintainer's approval. Decides: maintainer |
| C11 | walkthrough: the report and the scan | not run: the scan waits for C10. Decides: maintainer |
| C12 | test_each_example_gives_its_listed_result, for "the developer's review of that commit" and "the message shows it, and the code doesn't" | failed at 08b68c78: the second one gave coding a Yes. The first can't fail before, since the draft already gave its result; passes at 205f783a |
| C13 | test_a_label_the_procedure_doesnt_name_is_refused and test_a_label_left_out_is_refused | failed at 08b68c78: a discarded run could still finish. The refused labels themselves can't fail before; passes at 205f783a |
| C14 | test_only_a_permitted_personal_project_is_read | failed at 08b68c78: sources out of scope were read; passes at 205f783a |
| C15 | test_settling_a_conflict_never_credits_a_commit_that_doesnt_name_the_developer, and the added examples | can't fail before: the draft already gave these results, apart from the shared commits in C1; passes at 205f783a |
| C16 | test_a_sign_counts_for_judgment_until_the_run_is_discarded and test_a_new_run_keeps_nothing_from_the_one_before | failed at 08b68c78: the second test: `ValueError: the earlier run is open`, since the withdrawal hadn't discarded it. The first can't fail before; passes at 205f783a |
| C17 | test_the_table_of_what_ends_a_run_matches_the_script | failed at 08b68c78: the procedure had no such table; passes at 205f783a |
| C18 | test_finishing_leaves_only_the_report_and_the_skill and test_the_report_isnt_usable_until_the_deletion_succeeds | failed at 08b68c78: the evidence was still held after the finish; passes at 205f783a |
| C19 | test_after_a_crash_the_next_start_cleans_up_before_it_reads | failed at 08b68c78: the finish left evidence held; passes at 205f783a |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.

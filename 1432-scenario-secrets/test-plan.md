# Test plan: Live scenario evidence stays private, and only fixed results sync

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | b448a0143cac82eb3bf2a13154bc7cf94662447c |
| spec.md | 8cc6e0c9af82286969d0d23bc2bae27ff681f517 |
| plan.md | 95ee4046de356cd884d920bb997188357037a2bd |
| research.md | a0d49a18b607aa2fe947533143022c3f4d646836 |
| data-model.md | 8cb3ba8e169057cb5b28b44d140d77fa34f9d59f |
| quickstart.md | e22b6980cd6363fdb255da805293e3508d86fad0 |
| contracts/cli.md | 38f62856a5f65f96601ea38b67f4c96502c88a9f |
| agreed-scope.md | 5180053ab2927ffb64ec83977b71d54706769655 |
| docs/architecture/scenario-evidence-stays-local.md | 0edb5084ba1eefa59f0058200c8aec25c2810c6e |
| docs/architecture/scenario-results-from-evidence.md | a03de5041e6b40f5f051f8b69bff0cfc1cdc9d0b |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/design/1245-checks-read-saved-attempts.md | 33ddc6eb007d1de28a9f424c6f637507f0cc8c60 |

## Policy

`docs/architecture/testing-policy.md` applies. A behavior change commits a failing test before the code that makes it pass. Deleting code deletes its tests with it. This plan claims no exemption.

`docs/architecture/security-change-needs-threat-model.md` applies too. Codes such as I1, T1, and L1 below name items in the threat model of `docs/architecture/scenario-evidence-stays-local.md`. Every item it must keep catching or must let through has a case here.

This plan replaces the one for the first design. No case tests a search for secrets, since nothing searches for them.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, FR-002, FR-003, I1 | A session gets the listed variables and no others, an empty home, and only the short-lived login. A build command has no login | integration | planned | C1 |
| O2 | AC2, FR-004, FR-008, FR-010, FR-011, I2, I3, I5, I6, SC-001 | A secret in anything a session wrote, in any field Claude Code reports, or in a note is in the private folder and nowhere else. No hash or ID in a record comes from a session. The runner writes nothing in the state folder | integration | planned | C2, C7, C9, C44, C45 |
| O3 | AC5, FR-005, FR-006, I7, I8 | Evidence is where only the user's account can read it and no sync looks. No session starts if the folder is refused | integration | planned | C3, C4, C5, C43 |
| O4 | AC3, FR-009, I4 | A value that breaks its rule leaves a predefined reason and the validated cost, the runner names the field and not the value, and other attempts keep their results | integration | planned | C8, C29, C38 |
| O5 | FR-004, FR-007 | Evidence is saved exactly as the session left it | integration | planned | C6 |
| O6 | AC7, FR-012, FR-014, I10, I11 | A record goes only to the named repository, after every check the measurement sync makes. It's sent once, and again when it changed | integration | planned | C10, C11, C12, C15, C30, C31 |
| O7 | AC7, FR-013, L2 | With no repository, a refused one, or a failed send, the record stays here, and the result and exit code don't change | integration | planned | C13, C17 |
| O8 | AC7, FR-015, I12 | The public summary has no cost | unit | planned | C14 |
| O9 | AC6, FR-016, FR-017, T1, L1, SC-002 | Each result has the right label with the evidence present, missing, and changed. A result that's checked again comes from today's checks, and a record alone gives the recorded result on any machine | integration | planned | C16, C17, C18, C26, C27 |
| O10 | AC6, FR-018, FR-019, FR-025, T2 | Two runs are compared only when their setups match and today's checks gave a decided result of every attempt from its complete evidence on this machine. Otherwise, the command says why, exits 2, and prints no counts. Neither a recheck nor a deleted file removes a result | integration | planned | C19, C20, C28, C38 |
| O11 | FR-021, FR-022, I9, SC-003 | After a kill, no session is running and no login file is left. The evidence saved so far stays, and the report says that the attempt started | integration | planned | C21, C22, C37 |
| O12 | FR-020, FR-023, FR-029 | No session starts with a login that's missing, unreadable, or about to end, or with a model or effort the record can't hold. The plan says where evidence and records go | integration | planned | C23, C36, C42 |
| O13 | AC4, FR-024 | The README covers retention, removal, a lost machine, readable credentials, and what a run doesn't protect | walkthrough | planned | C24 |
| O14 | spec.md, Assumptions | A real session works with only the listed variables and the short-lived token | end-to-end | planned | C25 |
| O15 | FR-009, FR-028, data-model.md § Why an attempt has no full evidence, spec.md § Edge Cases | An attempt whose evidence is incomplete keeps its files, its reason, and its cost, and never counts. A record that can't be written stops the run | integration | planned | C32, C33 |
| O16 | FR-026 | A name the reader doesn't know leaves the record readable, isn't printed, and never lets an attempt pass | unit | planned | C34, C35 |
| O17 | FR-027 | A run that's still going isn't sent or checked again, and a killed one is sent | integration | planned | C39 |
| O18 | docs/architecture/design/1245-checks-read-saved-attempts.md | Only `_storage.py` imports wfctl | unit | planned | C40 |
| O19 | research.md § R5 | A recheck, a report, and a comparison leave no copy of evidence outside the private folder | integration | planned | C41 |

## Cases

All made-up secrets are built at run time. No case starts an agent session or uses the network except C25.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_live_scenarios_storing.py::test_a_session_gets_the_listed_variables_and_no_others, with tests/test_live_scenarios_storing.py::test_each_session_starts_with_an_empty_home, both kept | O1 | |
| C2 | new: a stand-in session puts a made-up secret in the transcript, a command's arguments, a changed file, a commit, error output, a refused command, and a subagent's transcript. One check quotes it, another breaks with it in its error, and a note quotes it too. After the run, a recheck, and a send, the private repository has the run's `record.json` and nothing else new, with only listed fields in it. The secret is in none of its files or Git objects, and not in the spec folder. The state folder has the same files as before the run. The private folder has the secret | O2 | yes |
| C3 | new: a private folder inside the state repository, one that a repository could commit, and one a link leads out of each stop the run before a session, with wfctl's own reason | O3 | yes |
| C4 | new: the private folder's root has mode 0700 | O3 | yes |
| C5 | new: evidence has a folder called `measurement` with the three measurement files in it, and the measurement sync sends none of it | O3 | yes |
| C6 | new: a color code, a compiled Python file, a Git index, and a damaged Git object are each in the saved evidence byte for byte | O5 | yes |
| C7 | new: for each name in `FROM_CLAUDE`, such as the model, the stop reason, the error, and the cost, a made-up secret in it isn't in `record.json`. The test also fails if the writer reads a value from Claude Code that isn't in that tuple | O2 | yes |
| C8 | new: for each field, a value just inside its rule is kept, and one just outside leaves `bad field` and the cost. Costs that are missing, negative, infinite, over $1,000, or text read as unknown, and one with 17 digits is rounded | O4 | yes |
| C9 | new: a record from the private repository with an extra field, a missing one, a bad value, or an attempt with only some of its ending fields is refused, and the message doesn't have the value | O2 | yes |
| C10 | new: with a good repository, one commit adds `live-scenarios/<project>/<run>/record.json` and nothing else. A second send adds no commit | O6 | yes |
| C11 | new: a run is given a repository that is the state repository, the spec store, or the code repository, one that shares a remote with each, one that shares commits with each, and one whose remote changed to the spec store after it was named. Another run starts with one of Git's hook variables set. Each is refused with its reason, and nothing is pushed | O6 | yes |
| C12 | new: a setting in a manifest that Git tracks is refused | O6 | yes |
| C13 | new: with no repository, a refused one, and a remote that can't be reached, the record is here, the line gives the reason, and the exit code is the same as with a good one. The next recheck sends it | O7 | yes |
| C14 | new: a run that cost money writes a summary with counts and no cost or dollar sign | O8 | yes |
| C15 | new: three copies in the private repository, one with a start, one with a result, and one with a known cost that this machine doesn't have, each stay. A run that another checkout marked isn't sent | O6 | yes |
| C16 | new: every saved example gives the same result, pending reviews, and cost from its record as from its evidence. A new example, whose last command was refused and whose work all passed, passes both ways | O9 | yes |
| C17 | new: a run that was never sent has its evidence deleted the way the README says. A report shows the recorded result with its date and checks, and says that quotes aren't here. Once a repository is named, a recheck of another run sends it | O7, O9 | yes |
| C18 | new: one changed byte, one added file, and one removed file each show the label for changed evidence beside the recorded result. A recheck of that attempt is refused. A recommendation or a recheck's own files don't count as a change | O9 | yes |
| C19 | new: `compare` gives the result in "What C19 expects" for each of its rows, whichever run the attempt is in | O10 | yes |
| C20 | new: a recheck after a check changed keeps the earlier result in the record, and an earlier failure still counts. With that failure's file in `steps/` deleted, it still counts, and the report says its quote isn't there | O10 | yes |
| C21 | tests/test_live_scenarios_storing.py::test_a_killed_runner_leaves_no_program_and_no_raw_file, changed: the steps are a session, between sessions, a check, while the record is written, and the deletion. The evidence stays, and the temporary folder and the login go | O11 | yes |
| C22 | new, in place of tests/test_live_scenarios_storing.py::test_a_killed_run_says_that_its_attempt_started, whose files C17 covers now: a report on each run that C21 killed says that the attempt started, that its cost is unknown, and that it isn't a pass. A recheck changes nothing | O11 | yes |
| C23 | the login tests in "What happens to the login tests", as listed there | O12 | |
| C24 | walkthrough: read the README against FR-024, AC4's list of what a run doesn't protect, and the record's threat model, and run its command for deleting evidence on a made-up run | O13 | |
| C25 | walkthrough: the first live run, once the maintainer approves it | O14 | |
| C26 | new: a check changes after a run, and a report with the evidence here gives the new check's result, labeled as checked again here. No saved file changes | O9 | yes |
| C27 | new: the private repository's clone has a good record, and the private folder has nothing for that run. A report gives the recorded result, its date, and its checks, and a comparison stops, since the evidence is elsewhere | O9 | yes |
| C28 | new: two records that differ in the starting repository, the prompts, the allowed tools, the effort, the permission mode, or the model aren't compared, and the runner names the one that differs. Two that both have `other` as the model aren't compared, and neither are two that have `not shown` | O10 | yes |
| C29 | new: the second of three attempts has a bad field. The runner prints the contract's line with the field and without the value. The record has that attempt's reason and cost and the other two results, and a report from the evidence still judges all three | O4 | yes |
| C30 | new, in `tests/test_measure_sync.py`: each repository that file's tests refuse is refused for a measurement and for a record, with the same reason | O6 | yes |
| C31 | new: a run is sent, and a recheck with a changed check sends it again. The private repository's copy has both results. A copy with an unknown cost is replaced by one where it's known | O6 | yes |
| C32 | new, in place of tests/test_live_scenarios_storing.py::test_an_attempt_that_lost_evidence_is_not_stored: attempts that end as `not set up`, `broke off`, and `not written` each keep their saved files, their reason, and their validated cost. None counts, in a report or after a recheck | O15 | yes |
| C33 | new: the disk fills up while the record is written. The earlier record is still whole, the runner prints the attempt's cost, no later attempt starts, and the exit code is 2 | O15 | yes |
| C34 | new: a record names a check this version doesn't know, and every other check passed. The report leaves it out, says how many it left out, doesn't print the name, and doesn't show a pass | O16 | yes |
| C35 | new: every variant and check in the scenarios is on the list in `_record.py`, and a name that's only on the list still reads | O16 | yes |
| C36 | new: before a run, the plan's line for each kind of repository in `contracts/cli.md` is right, nothing is pushed, and no folder is created | O12 | yes |
| C37 | tests/test_live_scenarios_storing.py::test_a_missing_program_stops_the_run_and_says_how_to_install_it, changed: `strace` replaces `gitleaks`, and `pkill` stays | O11 | |
| C38 | new: a recheck finds a value that breaks its rule. The record is the same as before, and the runner names the field | O4, O10 | yes |
| C39 | new: while a run holds its lock, a recheck of it is refused with the exit code 2, and a recheck of another run doesn't send it. After a kill, the next recheck sends it | O17 | yes |
| C40 | tests/test_live_scenarios_cli.py::test_no_module_in_the_folder_imports_wfctl, changed: it allows `_storage.py` and no other file | O18 | |
| C41 | new: a check that unpacks an archive records where. During a report, a recheck, and a comparison, that's inside the private folder, and nothing is left there afterwards | O19 | yes |
| C42 | new: `--model opus`, a model over 64 characters, and `--effort hgih` each stop the run before a session | O12 | yes |
| C43 | new: a run whose folder exists already is refused, and the files in it don't change | O3 | |
| C44 | new: a `record.json` edited to hold text isn't sent, and the runner says which run it left out without quoting the text | O2 | yes |
| C45 | tests/test_live_scenarios_sending.py::test_a_key_that_would_fit_a_field_is_not_sent: a session repeats a made-up key of 40 and of 64 hex characters everywhere it can write, and a check quotes it. The key isn't in the record or the private repository | O2 | |

### What C19 expects

| The two runs | Result |
| --- | --- |
| The setups match, and today's checks decided every attempt in both from its complete evidence | Compares them, and exits 1 if a failure stands, or 0 |
| The setups differ | Names each difference, prints no counts, and exits 2 |
| An attempt in either run has evidence that's gone, changed, or incomplete, or no record | Names the attempt and the reason, prints no counts, and exits 2 |
| An attempt in either run never started, never ended, stopped early, had an invalid setup, or never named its model | The same |
| An attempt in either run has a broken or unknown check, or failed a removed one | The same |
| An attempt in either run is undecided. One with a failure that today's checks found is decided, even beside an open check. One with only a known failure beside a check that waits for the maintainer isn't, and neither is one whose failure only earlier checks found | The same |
| A variant has no checks in this version, or this version doesn't know it | The same, for the whole comparison |

### What happens to the login tests

All are in `tests/test_live_scenarios_storing.py` or move there.

| Test | What happens |
| --- | --- |
| `test_a_login_that_could_end_during_a_session_starts_none` | Kept |
| `test_a_login_that_runs_low_between_sessions_keeps_the_first_ones_evidence` | Kept |
| `test_no_live_scenario_test_can_find_a_real_login` and `test_a_live_scenario_test_cannot_reach_the_login_of_whoever_runs_it` | Kept, moved from the deleted files |
| `test_a_login_the_maintainer_set_has_no_known_end` | Changed: the session starts, the plan warns, and the evidence isn't changed |
| `test_a_check_that_fails_partway_starts_no_later_attempt` | Changed: the `login` value stays, and the `scanner` value goes |
| `test_a_login_nobody_can_read_beforehand_starts_nothing` | Changed: the values for Claude's login file stay, and the values for `gh-login/hosts.yml` go |
| `test_a_login_nobody_can_read_afterwards_stops_the_run` | Deleted: nothing reads a login after a session except the check before the next one |
| `test_a_login_renewed_during_a_session_is_removed_with_the_old_one` and `test_the_token_a_session_got_is_removed_after_the_login_was_renewed_twice` | Deleted: nothing is removed |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: no text is searched. C7 and C8 check values against fixed rules |
| P2 silence reads as success | C13, C17, C32, C34 |
| P3 presence stands in for the condition | C18, C22 |
| P4 two components compute the same fact and disagree | C16, C20, C30 |
| P5 a gate trusts an input its actor can change | C7, C9, C12, C44 |
| P6 a fallback inherits state that belongs to something else | C15, C27 |
| P7 a shipped step can't be invoked | C24 runs the README's own command |
| P8 a second host behaves like the first | no: the runner needs `strace`, so it runs on Linux only |
| P9 an install leaves state behind | no: nothing is installed. Leftover temporary files are C21 and C41 |
| P10 a wrongly typed value crashes code | C8, C9 |
| P11 instructions contradict the code | C24 |

## Escalations

None.

## Assumptions

- A local bare repository behaves like the private one for the sync, as the measurement tests already assume.
- `tests/test_measure_sync.py` passes unchanged after its checks are shared, apart from the new C30.

## Completion criteria

1. Every case except C24 and C25 passes, and each one marked `yes` was seen failing first.
2. C24 is read at the final commit.
3. C25 stays open until the maintainer approves a live run, and the PR body says so.
4. Each finding of security run 008 is recorded against the commit that deleted its code.
5. The runner is killed 30 times at random moments (SC-003), and `Implementation` has the result.

## Assessment

Verdict: gaps

- TR-042 (MAJOR) C22 expects an unknown cost and no pass for a run that's killed after its attempt ended.
- TR-043 (MAJOR) No case reads or sends a record with a `bad field` attempt, and C9's rule would refuse it.
- TR-044 (MAJOR) C19 doesn't say that one run also has a newer version of the checks, so mixed versions could pass.
- TR-045 (MAJOR) C20 deletes a step's file, and no case has one that's cut off or that the record doesn't name.
- TR-046 (MAJOR) C34 has an unknown check and no unknown variant.
- TR-047 (MAJOR) C36 doesn't check the plan's line that says where evidence stays.
- TR-048 (MAJOR) No case compares two records that differ in the Claude Code version.
- TR-049 (MINOR) C39 has no report on a run that's still going.
- TR-050 (MINOR) C23 doesn't mark the new login warning as a test that fails first.
- TR-051 (MINOR) Two login tests marked as kept read a class that the plan deletes.

Reviewed: test-plan.md (planned part) 499c79bd65cdfbd94e3c4e24626c51406228e7c6 on 2026-12-31T13:25Z

## Open clarifications

None.

## Implementation

The evidence for the first design is in this file's earlier versions on `specs-trunk`.

| Case | Before the code | After |
| --- | --- | --- |
| C1, C23, C37 | They already held | passes at 62ae709e |
| C2, evidence stays in the private folder | failed at 169e08f4: `assert []` | passes at 90451b3e |
| C3 | failed at 169e08f4: `assert 0 == 2` | passes at 90451b3e |
| C4 | failed at 169e08f4: `assert []` | passes at 90451b3e |
| C5 | failed at 169e08f4: `assert 0 == 1` | passes at 90451b3e |
| C6 | failed at 7a6da6ff: `assert (0 == 1)` | passes at 62ae709e |
| C7 | failed at 2cbd1774: `assert 'zq…' == None` | passes at e0add4f9 |
| C8, C9 | failed at 2cbd1774: `DID NOT RAISE RecordRefused` | passes at e0add4f9 |
| C21, during a session, between sessions, and during a check | failed at 7a6da6ff: `assert (0 == 1)` | passes at 62ae709e |
| C21, while the record is written and during the deletion, with C22 and A1 | failed at 7af1f84f, with the tests of 27fc8b23: `assert (2 == 2 and …)`, the report doesn't say that the attempt started and never ended | passes at 881d0650 |
| A kill during setup, which T121 found | failed at 27fc8b23: `assert [PosixPath('…')] == []` | passes at a6f3536f |
| C29, with A2 | failed at 2cbd1774: `assert "5:main: \`answers\` isn't a value the record can hold…" in […]` | passes at e0add4f9 |
| C32 | failed at 2cbd1774: `AssertionError: the run has no record` | passes at e0add4f9 |
| C33 | failed at 2cbd1774: `assert 0 == 2` | passes at e0add4f9 |
| C34 and A5, the record is read | failed at 2cbd1774: `DID NOT RAISE RecordRefused` | passes at e0add4f9 |
| C35 | It can't fail first, since the lists were written from the current names | passes at e0add4f9 |
| C38, with A12 | failed at 2cbd1774: `assert False`, the run has no record | passes at e0add4f9 |
| C39, a recheck of a run that's still going | failed at 169e08f4: `assert 0 == 2` | passes at 90451b3e |
| C40, C43 | They already held | passes at 90451b3e |
| C42 | failed at 2cbd1774: `assert 0 == 2` | passes at e0add4f9 |
| C2, what reaches the private repository | failed at 6de0eb1d: `assert [] == ['….json']` | passes at 3ed407bb |
| C10 | failed at 6de0eb1d: the last line isn't `Sent 1 record…` | passes at 3ed407bb |
| C11, C12 | failed at 6de0eb1d: `assert (False)`, no line says that the record stays | passes at 3ed407bb |
| C13 | failed at 6de0eb1d: `assert ('The next run or recheck sends it' in …)` | passes at 3ed407bb |
| C14 | failed at 6de0eb1d: `assert (False)`, the summary has a cost | passes at 3ed407bb |
| C15, with A11 and other evidence | failed at 6de0eb1d: `assert [] == ['The private…']` | passes at 3ed407bb |
| C30 | failed at 6de0eb1d: `assert ('unset' == 'refused')` | passes at 3ed407bb |
| C31 | failed at 6de0eb1d: `assert ('Sent 1 record' in …)` | passes at 3ed407bb |
| C36, with A6 and A9 | failed at 6de0eb1d: the plan doesn't have the line | passes at 3ed407bb |
| C39, a run that's still going isn't sent | failed at 6de0eb1d: `assert [] == ['20270101T00…']` | passes at 3ed407bb |
| C44, with A12 | failed at 6de0eb1d: the last lines aren't the contract's | passes at 3ed407bb |
| A2, the run is sent with its other results | failed at 6de0eb1d: `assert [] == ['….json']` | passes at 3ed407bb |
| A11, a recheck keeps a result it doesn't recognize | failed at 2cbd1774: `assert False`, the run has no record | passes at e0add4f9 |
| C16 | failed at 7af1f84f: the record had a second reason and `['pass', 'not run'] == ['pass', 'pass']` | passes at 881d0650 |
| C17 | failed at 7af1f84f: `assert 2 == 1` | passes at 881d0650 |
| C18 | failed at 7af1f84f: `assert ('5-main, attempt 1: fail (evidence changed, …)' in …)` | passes at 881d0650 |
| C19 | failed at 7af1f84f: the first lines have no label | passes at 881d0650 |
| C20 | failed at 7af1f84f: `assert 2 == 1` | passes at 881d0650 |
| C26 | failed at 7af1f84f: `assert ('… pass (checked again here)' in …)` | passes at 881d0650 |
| C27 | failed at 7af1f84f: `assert (2 == 1)` | passes at 881d0650 |
| C28 | failed at 7af1f84f: `assert (0 == 2)` | passes at 881d0650 |
| C34 and A5, what a report says | failed at 7af1f84f: `assert "this version doesn't know 1 of its checks…" in …`, and `assert 2 == 0` for a variant | passes at 881d0650 |
| C41 | failed at 7af1f84f: `assert 2 == 0`, a check unpacked outside the private folder | passes at 881d0650 |
| A3 | failed at 7af1f84f: `assert (0 == 0 and …)`, the newer version was compared | passes at 881d0650 |
| A4 | failed at 7af1f84f: `assert (2 == 1)` | passes at 881d0650 |
| A7 | failed at 7af1f84f: the warning has the versions in another form | passes at 881d0650 |
| A8 | failed at 7af1f84f: the report has no line about it | passes at 881d0650 |
| A13 | failed at 7af1f84f: `assert '… has no result from the checks that both runs have' in …` | passes at 881d0650 |

### Tests that the reviews added

The reviews of the new design found these. Each test was committed before its fix.

| What the test covers | Failed at | Passes at |
| --- | --- | --- |
| C41, a recommendation unpacks only in the private folder | 670ac7c8 | 6a157b29 |
| C7, a session can't choose what a later attempt records | 670ac7c8 | 088d155c |
| C19, a variant with no current checks is reported and compared from the record | 04e1da93 | 3fbf2afc |
| C19, every run without today's checks is named | 04e1da93 | 36f750ff |
| C17, a recorded cost outlives a damaged attempt, and a cost the record refuses is unknown with the evidence too | 04e1da93 | 06200592 |
| C19, a comparison says when it can't list refused commands | 04e1da93 | 2e25b4ca |
| A8, an attempt that hasn't started in a run that's still going | 04e1da93 | 88e91ade |
| C8, instructions the record can't hold stop the run before a session | 04e1da93 | e5e757cc |
| C20, a recheck saves a deleted quote again | 04e1da93 | c6ddcff5 |
| C19, each variant is compared by itself, and one that can't be is named with a step that works | c1f40dbe | cd83c685 |
| C19, refused commands need the evidence of every attempt that counts | c1f40dbe | cd83c685 |
| C17, a damaged attempt stops no comparison | c1f40dbe | cd83c685 |
| C17, a recheck with no checks and no evidence says so | c1f40dbe | cd83c685 |
| C20, a deleted quote with no checks takes no recommendation | c1f40dbe | ed34ea92 |
| C8, a refused value is named, and a refused cost is printed as unknown | c1f40dbe | 8947de3f |
| O10, C19, a recheck of some attempts loses no failure | de9adaa5 | 6389631e |
| C19, results that aren't compared come from one version of the checks, and a run with no result isn't compared | de9adaa5 | 6389631e |
| C20, a deleted quote takes no recommendation from the command either | de9adaa5 | 1b691809 |
| O10, C19, a failure that no shared version saw is named | 106e94bc | 89fdac21 |
| O10, C19, a failure that only newer or only older checks found is named, whether or not the runs are compared | 35afa937 | c2dc6125 |
| C19, a comparison gives 1 when a failure stands in either run, and 2 when its counts can't be relied on | 35afa937, 4ccf5a51 | c2dc6125 |
| C19, a failure that a later pass cleared stays listed and doesn't change the exit code | 35afa937 | c2dc6125 |
| C19, the newest version counts between equals, and an invalid attempt has no say | 35afa937, 5146c919 | c2dc6125 |
| C20, no recommendation about an earlier failure whose quote is gone | 35afa937 | 914a3b1d |
| C19, random pairs of runs: a comparison shows every failure that a report of either run does | 35afa937, 5146c919 | c2dc6125 |
| C19, C34, a comparison names a check this version doesn't know, a broken check, and a cleared failure, as a report does | 0f7e4429 | ee5af821 |
| C19, checks that only an invalid attempt has compare nothing | 0f7e4429 | ee5af821 |
| C19, C34, an attempt that the counts can't show in full is printed as a report prints it: a cleared failure, a removed check, an invalid setup | f852b269 | 6f08d4b8 |
| C19, a check that broke in the counted results gives 2 | f852b269 | 6f08d4b8 |
| C19, a run with no attempt that shows a result compares nothing | f852b269, dec5f4a6 | 6f08d4b8 |
| C19, random pairs of runs: the counts show all of an attempt, or the comparison prints what a report says of it | f852b269 | 6f08d4b8 |
| C19, two runs with no check settled in both compare nothing | 24e0b00e | 9c3fefc3 |
| C19, a newer reason that a check is open is named, and so is an attempt that only one version calls complete | 24e0b00e | 9c3fefc3 |
| C19, random pairs of runs: every result and reason in a report is counted or printed | 24e0b00e | 9c3fefc3 |
| C19, a check's limit is said, and a run without a record gets no advice that can't work | 24e0b00e | 9c3fefc3 |
| T2, C19, a removed check's pass compares nothing, and its failure still stands | 395ef1ef | 9fa0e82d |
| O10, C19, a run whose attempts have results from two versions isn't compared, and they're never added up | 395ef1ef | 9fa0e82d |
| C19, evidence that's here needs no recheck first, and a recorded result from today's checks is compared with it | 395ef1ef | 9fa0e82d |
| C19, each step that the comparison gives works: a recheck on the other machine, or a checkout of the older checks | 395ef1ef | 9fa0e82d |
| T1, a record edited from a failure to a pass doesn't change a result, for the newest look or an earlier one | 395ef1ef | 9fa0e82d |
| C34, a report gives 2 for a check it doesn't know, beside a known failure too | 395ef1ef | 9fa0e82d |
| C19, an attempt nobody can read makes no comparison succeed | 395ef1ef | 9fa0e82d |
| C19, random pairs of runs, now with checks that are removed, and one version in every count | 395ef1ef | 9fa0e82d |
| C19, the older counts beside today's stay apart for each version | f8a67bfb | 5ab31dfb |

On 2026-12-31, we also compared 400 random pairs of made-up runs at 89fdac21, using one reviewer's script. No failure was missing from a comparison when a shared version of the checks had a result for every attempt.

The maintainer approved the change to the comparison on 2026-12-31, so where the table "What C19 expects" gives 0 and a failure stands, the command now gives 1, or 2 if its counts leave the failure out. The random pairs are supplementary evidence. The suite runs 60 with fixed seeds, and 1,500 passed at ee5af821, with broken checks, invalid attempts, and unknown checks among them. An earlier version of that script flagged pairs that we wrongly read as expected, and the named tests above now cover what they showed.

On 2027-01-01, the maintainer approved a comparison that uses only the results each report shows. It replaces these rows of "What C19 expects":

| Evidence here | The two runs' results | Result | Labels |
| --- | --- | --- | --- |
| One, or both and one changed | The recorded one is from today's checks | Compares them | Recorded or evidence changed, and checked again here |
| One, or both and one changed | The recorded one is from older checks, whether or not the other run has them too | Compares nothing, and names what to do next | Each run's own |
| Neither | The newest results are from one version | Compares that version's results | Recorded, both |
| Neither | The newest results are from different versions | Compares nothing, and names both runs | Recorded, both |

Rows above that name an older version both runs share, or what its counts leave out, describe tests that were rewritten for this rule or removed with the code they covered. 1,500 random pairs passed at 5ab31dfb.

Later on 2027-01-01, the maintainer retired every comparison without complete evidence, so the table above no longer describes `compare`. O10, C19, C27, C28, and "What C19 expects" were updated to match, after the code:

| What a test shows | Fails at | Passes at |
| --- | --- | --- |
| C19, C27, C28, T2, every reason an attempt doesn't qualify stops the comparison, in either run | 792aa196 | 9994cfe1 |
| C19, one variant or attempt that doesn't qualify stops the rest | 792aa196 | 9994cfe1 |
| C19, a failure decides an attempt that has an open check | already held | 137139de, 9994cfe1 |
| T1, an edited version of the checks changes no result | 792aa196 | 9994cfe1 |
| T2, today's checks judge both runs, even after a look with a wrong clock | 792aa196 | 9994cfe1 |
| C19, random pairs of runs: what both reports show decides whether they're compared, and every count matches them | 792aa196 | 9994cfe1 |

Rows above that compare recorded results, some of the variants, or an older version of the checks describe tests that were removed with that code. 1,500 random pairs passed at 9994cfe1, and half of them had to be compared. Each of the 11 conditions was also removed in turn, and at least one test failed each time.

The deleted quote test in c6ddcff5's row expected the wrong time at first, so it passes only with the correction in the commit after c6ddcff5.

Later on 2027-01-01, the maintainer agreed to the reworded issue, which limits the goal to accidental disclosure. These rows are for its criteria 2, 4, and 6:

| Case | Before the code | After |
| --- | --- | --- |
| C45 | can't fail before: the runner already worked out these values itself | passes at b82b63a2 |
| C19, a failure that only an earlier check found stops the comparison | failed at 4298bdea | passes at b82b63a2 |
| C19, a known failure beside a check that waits for the maintainer stops the comparison | can't fail before: the code already stopped. It failed with the rule taken out | passes at b82b63a2 |
| C19, a broken check beside a failure stops the comparison | can't fail before: the code already stopped. It failed with the rule taken out | passes at b82b63a2 |

### Case evidence

Two walkthroughs have no test. The tables above have the evidence of every other case.

| Case | Test | Evidence |
| --- | --- | --- |
| C24 | walkthrough | ran at eb81d72c: the README covers each point of FR-024 and of criterion 4 under "Where a run is kept", "What a run doesn't protect", and "Compare two commits". Its command for deleting evidence, run on a made-up run with two attempts, removed both attempts' folders and kept `run.json`, `record.json`, and `.lock` |
| C25 | walkthrough | not run. Nothing shows yet that a real session works with the listed variables, the empty home folder, and the short-lived token. The first live run is blocked until this change is merged and the maintainer approves the run. If it fails, no scenario can run, and nothing leaves the machine. Next: the maintainer approves the first live run. Decides: the maintainer |

On 2027-01-01, at eb81d72c, `quickstart.md` passed (195 tests, and the plan names the private folder and the private repository), and so did `wfctl verify` (17,567 tests and the other four checks). `uv run wfctl doctor` showed both skill layers current.

### What still holds from the first design

1. **Kills:** on 2026-12-31, we killed the runner 30 times at random moments of a run that was still going (SC-003). Each time, every program and temporary file was gone within 2.3 seconds, and the evidence stayed. The first try left temporary files after 3 early kills, before any session or login existed. a6f3536f fixed that, and the 30 kills are from after it.
2. **A real login in a test run:** on 2026-12-30, the older runner tests ran with the new runner before they had a made-up login. The runner gave the maintainer's short-lived token to the stand-in `claude`, which wrote its environment to a file in pytest's temporary folder. That folder was private to the maintainer's account and was already deleted when we looked. As far as we can tell, the token never left the machine, and we can't prove that nobody read it. Every live scenario test now gets a made-up login and home folder, and two tests check it. Those tests stay.
3. **An exception to the testing policy:** 6320f723 has its failing tests and its fixes in one commit. The code it fixed is deleted, but the commit stays in the branch, so the PR body still names it.

### The walkthrough and what stays open

1. **C24:** on 2026-12-31, we read the README against FR-024 and the threat model in `scenario-evidence-stays-local`. Each point has its text under "Where a run is kept". The command for deleting evidence removed only the attempts of a made-up run, and kept `run.json`, `record.json`, and `.lock`. On 2027-01-01, at eb81d72c, we read it again against the reworded criterion 4. "What a run doesn't protect" covers what the agent can open, send out, and change, and "Compare two commits" lists which edits go unnoticed.
2. **C25 is open.** Only a real session can show that Claude Code works with the listed variables, the empty home folder, and the short-lived token. It needs the maintainer's yes, and the PR body says so.

### Gap analysis

On 2026-12-31, we read the branch coverage of the changed lines in `live_scenarios/` and `wfctl/` against the diff. The tests added at 469b6ab0 cover these guards, which already held:

1. A copy in the private repository that's for another run, has another plan, or has a format this version can't read stays as it is.
2. A record that has one variant twice is refused.
3. An attempt with a bad value keeps its cost and reason once its evidence is deleted.
4. Changed evidence takes no recommendation, and a damaged file of recommendations changes no result.
5. Two dates of one model aren't compared, and a comparison says that it left a variant out.

The lines still not covered print or raise an error when something outside the runner fails, such as a private folder that can't be made. We left those out, since each one only passes the error on.

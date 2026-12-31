# Test plan: Live scenario evidence stays private, and only fixed results sync

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 12e7aaac853c6ddf4f8ba8fccdba8333ddd30322 |
| spec.md | 6abe044b1dde12eb5143ef874f6120b6fd49b244 |
| plan.md | 3991a15ce1026164ad52eca5a772f0ed939e0a27 |
| research.md | 874ddbd6ff1a6de44d9217de7ddc8739ab64a754 |
| data-model.md | 0d16214918ef06bf374e8fb534c9b2db2fd2c1fe |
| quickstart.md | e22b6980cd6363fdb255da805293e3508d86fad0 |
| contracts/cli.md | 6c896a04c20d7d9101c8cef1902cd8d77b1351b8 |
| agreed-scope.md | de7903bad01cfa1988726050fa56fa857591c78a |
| docs/architecture/scenario-evidence-stays-local.md | b4c78ca0dbc2c96d5e38bc94727586ef5bc29124 |
| docs/architecture/scenario-results-from-evidence.md | 13d2c27b2034ab36cda65dc50d352d3be2e4bc79 |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. A behavior change commits a failing test before the code that makes it pass. Deleting code deletes its tests with it. This plan claims no exemption.

`docs/architecture/security-change-needs-threat-model.md` applies too. Codes such as I1, T1, and L1 below name items in the threat model of `docs/architecture/scenario-evidence-stays-local.md`. Every item it must keep catching or must let through has a case here.

This plan replaces the one for the first design. No case tests a search for secrets, since nothing searches for them.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, FR-002, FR-003, I1 | A session gets the listed variables and no others, an empty home, and only the short-lived login. A build command has no login | integration | planned | C1 |
| O2 | AC2, FR-004, FR-008, FR-010, FR-011, I2, I3, I5, I6, SC-001 | A secret in anything a session wrote, in any field Claude Code reports, or in a note is in the private folder and nowhere else | integration | planned | C2, C7, C9 |
| O3 | AC5, FR-005, FR-006, I7, I8 | Evidence is where only the user's account can read it and no sync looks. No session starts if the folder is refused | integration | planned | C3, C4, C5 |
| O4 | AC3, FR-009, I4 | A value that breaks its rule leaves a predefined reason and the validated cost, and the runner names the field and not the value | unit | planned | C8 |
| O5 | FR-004, FR-007 | Evidence is saved exactly as the session left it | integration | planned | C6 |
| O6 | AC7, FR-012, FR-014, I10, I11 | A record goes only to the named repository, after every check the measurement sync makes, and is sent once | integration | planned | C10, C11, C12, C15 |
| O7 | AC7, FR-013, L2 | With no repository, a refused one, or a failed send, the record stays here, and the result and exit code don't change | integration | planned | C13 |
| O8 | AC7, FR-015, I12 | The public summary has no cost | unit | planned | C14 |
| O9 | AC6, FR-016, FR-017, T1, L1, SC-002 | Each result has the right label with the evidence present, missing, and changed, and a record alone gives the recorded result | integration | planned | C16, C17, C18 |
| O10 | AC6, FR-018, FR-019, T2 | Results from different checks are never compared, and a recheck never replaces a result | integration | planned | C19, C20 |
| O11 | FR-021, FR-022, I9, SC-003 | After a kill, no session is running and no login file is left. The evidence saved so far stays, and the report says that the attempt started | integration | planned | C21, C22 |
| O12 | FR-020, FR-023 | No session starts with a login that's missing, unreadable, or about to end. The plan says where evidence and records go | integration | planned | C23 |
| O13 | AC4, FR-024 | The README covers retention, removal, a lost machine, and readable credentials | walkthrough | planned | C24 |
| O14 | spec.md, Assumptions | A real session works with only the listed variables and the short-lived token | end-to-end | planned | C25 |

## Cases

All made-up secrets are built at run time. No case starts an agent session or uses the network except C25.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | kept: `test_a_session_gets_the_listed_variables_and_no_others` and `test_each_session_starts_with_an_empty_home` | O1 | no: they pass today |
| C2 | new: a stand-in session puts a made-up secret in the transcript, a command's arguments, a changed file, a commit, error output, a refused command, and a subagent's transcript. A note quotes it too. After the run, a recheck, and a send, the state folder, the spec folder, and the private repository don't have it, in files or in Git objects. The private folder does | O2 | yes |
| C3 | new: a private folder inside the state repository, one that a repository could commit, and one a link leads out of each stop the run before a session, with wfctl's own reason | O3 | yes |
| C4 | new: the evidence folder's root has mode 0700 | O3 | yes |
| C5 | new: evidence has a folder called `measurement` with the three measurement files in it, and the measurement sync sends none of it | O3 | yes |
| C6 | new: a color code, a compiled Python file, a Git index, and a damaged Git object are each in the saved evidence byte for byte | O5 | yes |
| C7 | new: a made-up secret is in each field that Claude Code reports: the model, the version, the stop reason, the error, the cost, and the session's own ID. None is in `record.json`. The test reads the list of reported fields from the runner, so a new one needs a case | O2 | yes |
| C8 | new: for each field, a value just inside its rule is kept, and one just outside leaves `bad field` and the cost. Costs that are missing, negative, infinite, over $1,000, or text read as unknown, and one with 17 digits is rounded | O4 | yes |
| C9 | new: a record from the private repository with an extra field, a missing one, or a bad value is refused, and the message doesn't have the value | O2 | yes |
| C10 | new: with a good repository, one commit adds `live-scenarios/<project>/<run>/record.json` and nothing else. A second send adds no commit | O6 | yes |
| C11 | new: a repository that is the state repository, the spec store, or the code repository, one that shares a remote with each, and one whose remote changed to the spec store after it was named are each refused, and nothing is pushed | O6 | yes |
| C12 | new: a setting in a manifest that Git tracks is refused | O6 | yes |
| C13 | new: with no repository, a refused one, and a remote that can't be reached, the record is here, the line gives the reason, and the exit code is the same as with a good one. The next recheck sends it | O7 | yes |
| C14 | new: a run that cost money writes a summary with counts and no cost or dollar sign | O8 | yes |
| C15 | new: a copy with a result this machine doesn't have isn't replaced. A run that another checkout marked isn't sent | O6 | yes |
| C16 | new: every saved example gives the same result, pending reviews, and cost from its record as from its evidence | O9 | yes |
| C17 | new: with the evidence deleted, a report shows the recorded result with its date and checks, and says that quotes aren't here | O9 | yes |
| C18 | new: one changed byte, one added file, and one removed file each read as changed evidence. A recheck is refused, and a recommendation or a recheck's own files don't count as a change | O9 | yes |
| C19 | new: `compare` with both sets of evidence, with one, and with none, for runs that share a version of the checks and runs that don't. Only the last kind compares nothing, and it names the run to check again | O10 | yes |
| C20 | new: a recheck after a check changed keeps the earlier result in the record, and an earlier failure still counts | O10 | yes |
| C21 | changed: `test_a_killed_runner_leaves_no_program_and_no_raw_file` now expects the evidence to stay, and the temporary folder and the login to go | O11 | yes |
| C22 | kept: `test_a_killed_run_says_that_its_attempt_started` | O11 | no: it passes today |
| C23 | kept and new: the login tests in `tests/test_live_scenarios_storing.py`, and new ones for the plan's lines in `contracts/cli.md` | O12 | the new ones |
| C24 | walkthrough: read the README against FR-024 and the record's threat model | O13 |  |
| C25 | walkthrough: the first live run, once the maintainer approves it | O14 |  |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: no text is searched. C7 and C8 check values against fixed rules |
| P2 silence reads as success | C13, C17 |
| P3 presence stands in for the condition | C18 |
| P4 two components compute the same fact and disagree | C11, C16 |
| P5 a gate trusts an input its actor can change | C7, C9, C12 |
| P6 a fallback inherits state that belongs to something else | C15 |
| P7 a shipped step can't be invoked | no: the change adds no command or skill step |
| P8 a second host behaves like the first | no: the runner needs `strace`, so it runs on Linux only |
| P9 an install leaves state behind | no: nothing is installed. Leftover temporary files are C21 |
| P10 a wrongly typed value crashes code | C8, C9 |
| P11 instructions contradict the code | C24 |

## Escalations

None.

## Assumptions

- A local bare repository behaves like the private one for the sync, as the measurement tests already assume.
- `tests/test_measure_sync.py` passes unchanged after its checks are shared.

## Completion criteria

1. C1 to C23 pass, and each new or changed one was seen failing first.
2. C24 is read at the final commit.
3. C25 stays open until the maintainer approves a live run, and the PR body says so.
4. Each finding of security run 008 is recorded against the commit that deleted its code.

## Assessment

Not reviewed yet. The testing review of the first design's plan doesn't cover this one.

## Open clarifications

None.

## Implementation

Nothing here is implemented yet. The evidence for the first design is in this file's earlier versions on `specs-trunk`.

### What still holds from the first design

1. **Kills:** on 2026-12-30, we killed the runner 30 times at random moments. Each time, every program and temporary file was gone within 4 seconds. T121 repeats this.
2. **A real login in a test run:** on 2026-12-30, the older runner tests ran with the new runner before they had a made-up login. The runner gave the maintainer's short-lived token to the stand-in `claude`, which wrote its environment to a file in pytest's temporary folder. That folder was private to the maintainer's account and was already deleted when we looked. As far as we can tell, the token never left the machine, and we can't prove that nobody read it. Every live scenario test now gets a made-up login and home folder, and two tests check it. Those tests stay.
3. **An exception to the testing policy:** 6320f723 has its failing tests and its fixes in one commit. The code it fixed is deleted, but the commit stays in the branch, so the PR body still names it.

# Test plan: Live scenario results never save a secret

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 07bde76cbefa00084479006c91e01c41a1ac8ce0 |
| spec.md | a153d4512624fd8966ee38e0d3c2d62669c4a39e |
| agreed-scope.md | 67a231ed9993a697341627f2d819186fc938c97f |
| docs/architecture/scenario-secrets-removed-first.md | 5cbc7057ba3eb05596b1772e9c799bef745a1da5 |
| docs/architecture/scenario-results-kept-with-state.md | 32c343d5f04d688a4476c688f79b8e52c06895d8 |
| docs/architecture/design/1432-clean-finished-attempt.md | 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. A behavior change commits a failing test before the code that makes it pass. This plan claims no exemption.

`docs/architecture/security-change-needs-threat-model.md` applies too. Codes such as I1, T1, and L1 below name items in the threat model of `docs/architecture/scenario-secrets-removed-first.md`. Every item it must keep catching or must let through has a case here.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, I1 | A variable that isn't on the list is missing from the session's environment, and each listed one is there | integration | planned | C1 |
| O2 | FR-002, FR-003 | The session's home is empty at the start, the refresh token and the GitHub login are nowhere in its environment or home, and a build command has no Claude token | integration | planned | C2 |
| O3 | AC2, FR-004, I2, SC-001 | A known secret in any file an attempt saves is in no stored file, in any listed form | integration | planned | C3, C4, C5 |
| O4 | AC2, FR-004, I3 | A common token format with no known value is removed, and so is a Claude token the runner didn't read | integration | planned | C6 |
| O5 | FR-005 | A login that changes during a session is removed in both its old and its new value | integration | planned | C7 |
| O6 | FR-006, I5 | A secret beside `gitleaks:allow`, or in an attempt with its own `.gitleaks.toml`, is still removed | integration | planned | C8 |
| O7 | FR-007, I4 | An attempt with a secret in a Git object, a branch name, or a file name isn't stored | integration | planned | C9 |
| O8 | FR-008 | After a removal, a changed file is still found by its Git ID and its SHA-256, and the check that reads it gives the same finding | unit | planned | C10 |
| O9 | FR-009, I6 | A sync at any moment of a session commits nothing the session produced | integration | planned | C11 |
| O10 | AC3, FR-010, T1 | A search that fails partway leaves nothing the session produced in the state folder, and the runner says so | integration | planned | C12, C13 |
| O11 | FR-010, AC3 | The run's record keeps a reason from the fixed list and a valid cost, and reads a missing, negative, or non-number cost as unknown | unit | planned | C14 |
| O12 | FR-011 | A compressed file in an unknown format, or a damaged Git object, keeps the attempt from being stored | unit | planned | C15 |
| O13 | FR-012, I8 | A recommendation that holds a secret isn't saved, and neither is one when the search can't run | integration | planned | C16 |
| O14 | FR-013, I10 | No runner output holds a secret's value, and an attempt that isn't stored prints no text from its files | integration | planned | C17 |
| O15 | FR-014, T2, SC-003 | Each of the 4 false passes reads "review pending" on the first look | unit | planned | C18, C19 |
| O16 | FR-015, T2, SC-003 | Each of them still reads "review pending" after a recheck and in a comparison, and so does a check added or changed later | unit | planned | C20, C21, C22 |
| O17 | FR-016, L1, L2, SC-002 | All 247 saved examples, with their IDs and hashes, are stored byte for byte | integration | planned | C23 |
| O18 | FR-017, I9 | No session starts when a push address is public, isn't on GitHub, or can't be checked, and the plan names a private destination | integration | planned | C24, C25 |
| O19 | FR-018 | No session starts when gitleaks is missing or misses a made-up secret, or when the Claude token is missing or has less than an hour left | integration | planned | C26, C27 |
| O20 | FR-019, I7, SC-004 | After `kill -9` on the runner, no session is running, and no raw file or partial copy is left | integration | planned | C28 |
| O21 | FR-019 | The temporary files are gone after an attempt is stored, after one that is not stored, and after Ctrl-C | integration | planned | C29 |
| O22 | FR-020 | A killed run reports that its attempt started and its cost is unknown, and never that it did not start | integration | planned | C30 |
| O23 | AC4, FR-021 | The README says what is removed, what can still get through, and what to do if a secret is saved | walkthrough | planned | C31 |
| O24 | spec.md, Assumptions | A real session works with only the listed variables and the short-lived token | end-to-end | planned | C32 |

## Cases

All made-up secrets are built at run time, so the test files hold no text a scanner would report. No case starts an agent session except C32.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a session gets each listed variable and not an unlisted one | O1 | yes |
| C2 | new: a session's home starts empty, and a build command has no Claude token | O2 | yes |
| C3 | new: a secret in the transcript, a command's arguments, a changed file, error output, a subagent transcript, a status file, a file version, and an archive is in no stored file | O3 | yes |
| C4 | new: each form of a known secret is removed, with base64 at all three alignments and a line `strace` split in two | O3 | yes |
| C5 | new: a saved file whose kind the runner has never seen is searched too | O3 | yes |
| C6 | new: a sample of common token formats and an unknown Claude token are removed | O4 | yes |
| C7 | new: the stand-in session renews the login file, and both values are removed | O5 | yes |
| C8 | new: `gitleaks:allow` and a `.gitleaks.toml` hide nothing | O6 | yes |
| C9 | new: a token in a commit, an unreachable object, a tag message, a branch name, and a file name each keep the attempt from being stored | O7 | yes |
| C10 | new: a plan and a review report that each lose a secret are still matched by the check that reads them | O8 | yes |
| C11 | new: another process commits the state folder every 50 ms during a session, and no commit has session text | O9 | yes |
| C12 | new: the search fails on its first file, on a middle one, and in the last pass, and the state folder has only `run.json` | O10 | yes |
| C13 | new: a full disk while the attempt is being stored leaves no partial copy | O10 | yes |
| C14 | new: a missing, negative, infinite, or text cost reads as unknown, and a valid one is kept | O11 | yes |
| C15 | new: an unknown compressed format and a damaged Git object each count as not verified | O12 | yes |
| C16 | new: a note with a token is refused, and so is any note while gitleaks is broken | O13 | yes |
| C17 | new: all output of a stored run and of one that failed with an error quoting a secret has no value in it | O14 | yes |
| C18 | new: the 4 trial cases that became a pass each read "review pending" on the first look | O15 | yes |
| C19 | new: a difference in only the chance, only the answers, or only the calls also reads "review pending", and raw files that break the check do too | O15 | yes |
| C20 | new: the 4 trial cases still read "review pending" after two rechecks and in `compare` | O16 | yes |
| C21 | new: a check added after an attempt with a removal reads "review pending", and one added after a clean attempt gives its own result | O16 | yes |
| C22 | new: a changed check that now fails, or now passes, reads "review pending" when the first look found something else | O16 | yes |
| C23 | new: every saved example goes through the pass and comes out byte for byte the same | O17 | yes |
| C24 | new: one public address of two, an `INTERNAL` repository, an address that isn't on GitHub, a rewritten address, a missing `gh`, and a failed request each stop the run | O18 | yes |
| C25 | new: the plan names a private repository, and says when nothing can be pushed | O18 | yes |
| C26 | new: gitleaks that's missing, exits 0 without searching, or skips the line with `gitleaks:allow` stops the run | O19 | yes |
| C27 | new: a missing token and one with 59 minutes left each stop the session, and one with 61 minutes left does not | O19 | yes |
| C28 | new: the runner is killed at each step of an attempt, and the session, the raw files, and the partial copy are all gone | O20, O10 | yes |
| C29 | new: no temporary file is left after an attempt is stored, is not stored, or is stopped with Ctrl-C | O21 | yes |
| C30 | new: the report of a killed run says that its attempt started | O22 | yes |
| C31 | walkthrough: read the README against the record's threat model | O23 |  |
| C32 | walkthrough: the first paid live run, once the maintainer approves it | O24 |  |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4, C6, C8, C24 |
| P2 silence reads as success | C12, C26, C30 |
| P3 presence stands in for the condition | C13, C26 |
| P4 two components compute the same fact and disagree | C10, C20 |
| P5 a gate trusts an input its actor can change | C8 |
| P6 a fallback inherits state that belongs to something else | C2, C7 |
| P7 a shipped step can't be invoked | no: the change adds no command or skill step |
| P8 a second host behaves like the first | no: the runner needs `strace`, so it runs on Linux only |
| P9 an install leaves state behind | no: nothing is installed. Leftover temporary files are C28 and C29 |
| P10 a wrongly typed value crashes code | C14, C15 |
| P11 instructions contradict the code | C31 |

## Escalations

None.

## Assumptions

- The 4 trial cases can be rebuilt from the saved examples and the trial scripts. Each one becomes a permanent test, so it no longer depends on those scripts.
- Killing the runner at each step covers the moments that matter. The 30 random kills in `design.md` were a trial, and C28 repeats the kill at named steps so that a failure can be reproduced.
- CI has no gitleaks today. The cases that need it have to run in CI with one fixed version, since a skipped security test would read as a pass. The plan step decides how it's installed.
- No offline case shows that a real session accepts the short login and the empty home folder. Only C32 does.

## Completion criteria

1. Every case from C1 to C30 passes, each one seen failing first.
2. No case is skipped in CI because gitleaks or `strace` is missing.
3. C31 is read at the final commit.
4. C32 stays open until the maintainer approves a paid run, and the PR body says so.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

- Q1  AC3 says that nothing from the attempt is saved in the synced folder. The maintainer approved keeping a predefined reason and the cost on 2026-12-29, and asked to approve the exact wording before the issue changes. Asked in the session on 2026-12-29. Decides: maintainer.

## Implementation

Pending: implementation hasn't started.

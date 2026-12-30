# Test plan: Live scenario results never save a secret

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 07bde76cbefa00084479006c91e01c41a1ac8ce0 |
| spec.md | 6f809f4aed4af5ad5a3a9606dc22017eb8b18992 |
| plan.md | 5941dce89e9574075f8634b716a2972441f4ddb1 |
| research.md | 4f92feb46cc3866d0b41495c767f6e82d0ea00fe |
| data-model.md | a72bc92218543a7812053b1f840aa1d45bc9130a |
| quickstart.md | eb8c08dc606502a8adb1c6ef07eb03300f49e4f2 |
| contracts/cli.md | 4b880025a484ea92d41f45db4bde5b85a4d17710 |
| contracts/scanner.md | 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6 |
| agreed-scope.md | 233f5ee0a3721c09220699c558c92e7ea1a3212a |
| docs/architecture/scenario-secrets-removed-first.md | 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495 |
| docs/architecture/scenario-results-kept-with-state.md | 83732571760678a0c170becda2e9be3ad8bcd755 |
| docs/architecture/design/1432-clean-finished-attempt.md | 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. A behavior change commits a failing test before the code that makes it pass. This plan claims no exemption.

`docs/architecture/security-change-needs-threat-model.md` applies too. Codes such as I1, T1, and L1 below name items in the threat model of `docs/architecture/scenario-secrets-removed-first.md`. Every item it must keep catching or must let through has a case here.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, I1 | The variables a session gets are the listed ones and no others | integration | planned | C1 |
| O2 | FR-002, FR-003 | Each session's home is empty at its start, the refresh token and the GitHub login are nowhere in its environment or home, the messages of one session share a home, and a build command has no Claude token | integration | planned | C2 |
| O3 | AC2, FR-004, I2, SC-001 | A known secret of 8 characters or more, in any file an attempt saves, is in no stored file, in any listed form, with or without line breaks in an encoded one. The attempt is stored, with the marker in its place | integration | planned | C3, C4, C5, C45, C58 |
| O4 | AC2, FR-004, I3 | A common token format with no known value is removed, and so is a Claude token the runner didn't read, in plain text or base64 | integration | planned | C6, C39 |
| O5 | FR-005 | A login that changes during a session is removed in both its old and its new value | integration | planned | C7 |
| O6 | FR-006, I5 | A secret beside `gitleaks:allow`, or in an attempt with its own `.gitleaks.toml`, is still removed. Nothing in the folder or the environment the runner was started from hides one either | integration | planned | C8, C38 |
| O7 | FR-007, I4 | An attempt with a secret in a Git object, a branch name, or a file name isn't stored | integration | planned | C9 |
| O8 | FR-008 | After a removal, a changed file is still found by its Git ID and its SHA-256, and the check that reads it gives the same finding, including when one changed file records another's ID | unit | planned | C10, C40 |
| O9 | FR-009, I6 | A sync at any moment of a session commits nothing the session produced | integration | planned | C11 |
| O10 | AC3, FR-009, FR-010, T1 | A search that fails partway, or a second search that finds a secret, leaves nothing the session produced in the state folder at any moment, and the runner says so. A search that takes too long counts as one that failed | integration | planned | C12, C13, C28, C41, C46 |
| O11 | FR-010, AC3 | The run's record keeps only a reason from the fixed list and a valid cost, with no text from the session, and reads a missing, negative, or non-number cost as unknown | integration | planned | C9, C12, C14, C47 |
| O12 | FR-011 | A compressed file in an unknown format, or a damaged Git object, keeps the attempt from being stored | integration | planned | C15, C48, C53, C54 |
| O13 | FR-012, I8 | A recommendation that holds a secret isn't saved, and neither is one when the search can't run | integration | planned | C16 |
| O14 | FR-013, I10 | No runner output holds a secret's value, and an attempt that isn't stored prints no text from its files | integration | planned | C16, C17, C34, C51 |
| O15 | FR-014, T2, SC-003 | Each of the 4 false passes reads "review pending" on the first look, and is stored that way | integration | planned | C18, C19, C49 |
| O16 | FR-015, T2, SC-003 | Each of them still reads "review pending" after a recheck and in a comparison, and so does a check added or changed later. An earlier failure still counts | unit | planned | C20, C21, C22, C42 |
| O17 | FR-016, L1, L2, SC-002 | Every saved example, with their IDs and hashes, are stored byte for byte, and ordinary work isn't taken for a secret | integration | planned | C23, C52, C53 |
| O18 | FR-017, I9 | No session starts when a push address is public, isn't on GitHub, or can't be checked, and the plan names a private destination | integration | planned | C24, C25 |
| O19 | FR-018 | No session starts when gitleaks is missing or misses a made-up secret, or when the Claude token is missing or has less than an hour left | integration | planned | C26, C27 |
| O20 | FR-019, I7, SC-004 | After `kill -9` on the runner, no program the session started is running, and no raw file or partial copy is left, including an archive that a check unpacked | integration | planned | C28, C43 |
| O21 | FR-019 | The temporary files are gone after an attempt is stored, after one that is not stored, and after Ctrl-C | integration | planned | C29 |
| O22 | FR-020, AC3 | A killed run reports that its attempt started and its cost is unknown, and never that it did not start. An attempt that wasn't stored reports its reason and its cost | integration | planned | C30 |
| O23 | AC4, FR-021 | The README says what is removed, what can still get through, and what to do if a secret is saved | walkthrough | planned | C31 |
| O24 | spec.md, Assumptions | A real session works with only the listed variables and the short-lived token | end-to-end | planned | C32 |
| O25 | AC2, FR-005 | The value of a variable whose name has one of the listed words, in any letter case, is removed, and the value of a variable with none of them stays | unit | planned | C33 |
| O26 | AC3, FR-005 | A login file that exists but can't be read stops the run before a session, and keeps the attempt from being stored after one. A missing file does neither | integration | planned | C34 |
| O27 | FR-018 | When gitleaks breaks or the token runs low partway through a run, no later attempt starts | integration | planned | C35 |
| O28 | FR-018 | An attempt whose second session can't start is stored as stopped early, with its first session's evidence | integration | planned | C36 |
| O29 | FR-013, I10 | A push address with a login in it is shown as its host and repository path, in the plan and in the message that stops a run | integration | planned | C37 |
| O30 | AC2, FR-005 | Each login the runner knows is removed: the Claude access token, its refresh token, and the GitHub login from either place `gh` keeps it | integration | planned | C44 |
| O31 | AC2, FR-004 | A secret where the runner or `strace` shortens text is removed whole, and no piece of it is stored | integration | planned | C50 |
| O32 | FR-010, FR-013 | An attempt that loses evidence while its sessions run isn't stored, and its record has a reason from the fixed list and its cost. One whose later session can't be set up is stored as stopped early. The run goes on, or stops when a login can't be read | integration | planned | C51 |
| O33 | E1 answered, AC2, FR-004 | A piece of a login with 16 or more characters in a row is removed from every file an attempt saves, and keeps the attempt from being stored when it's in Git history. A shorter piece, and a piece of another variable's value, stay | integration | planned | C55, C56, C57 |

## Cases

All made-up secrets are built at run time, so the test files hold no text a scanner would report. No case starts an agent session except C32.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: with several unlisted variables set, including `DATABASE_URL`, the names of all the variables the stand-in `claude` gets are compared with the list | O1 | yes |
| C2 | new: a session's home starts empty, a second session doesn't see a file the first one left there, the second message of one session does see what the first message left, and a build command has no Claude token | O2 | yes |
| C3 | new: a known secret that gitleaks doesn't report is put in the transcript, a command's arguments, a changed file, error output, a subagent transcript, a status file, a file version, an archive, `calls.jsonl`, a refused command, `refused-save.tar.gz`, and the text a check quotes. The attempt is stored, each place has the marker, and the secret is nowhere. The test opens archives and compressed files with its own code | O3 | yes |
| C4 | new: each form of a known secret is removed, with base64 at all three alignments and a line `strace` split in two. The secret has a quote, a backslash, a `/`, a `+`, and a character outside ASCII, and the test checks that each form differs from the plain one and that gitleaks reports none of them | O3 | yes |
| C5 | new: a saved file whose kind the runner has never seen is searched too, with a secret that gitleaks doesn't report. The attempt is stored with the marker | O3 | yes |
| C6 | new: a sample of common token formats and an unknown Claude token are removed, and the attempt is stored with their markers. One is in the address of a `git remote add` in the attempt's repository, and its marker is in the stored archive's `.git/config` | O4 | yes |
| C7 | new: the stand-in session renews the login file, both values are removed, which neither gitleaks nor our Claude pattern knows, and the attempt is stored with their markers | O5 | yes |
| C8 | new: `gitleaks:allow` and a `.gitleaks.toml` hide nothing. The token is one that only gitleaks knows, and the test checks that our own search misses it | O6 | yes |
| C9 | new: a token in a commit, an unreachable object, a tag message, a branch name, and a file name each keep the attempt from being stored, and `run.json` and the printed line give `secret in history` | O7, O11 | yes |
| C10 | new: a plan and a review report that each lose a secret are still matched by the check that reads them, and so is a saved version that's named by its ID | O8 | yes |
| C11 | new: another process commits the state folder every 50 ms from the start of an attempt until it ends, and no commit has text that wasn't searched | O9 | yes |
| C12 | new: the first gitleaks call and the last one are each broken three ways: ended by a signal, exit 0 with no output, and exit 0 with a cut-off list. The state folder has only `run.json`, also while the last call is paused, and no commit from C11's process has session text. The record and the printed line give `search failed` | O10, O11 | yes |
| C13 | new: a full disk while the attempt is being stored leaves no partial copy, and the record and the printed line give `not written` | O10 | yes |
| C14 | new: a missing, negative, infinite, or text cost reads as unknown, and a valid one is kept | O11 | yes |
| C15 | new: an unknown compressed format and a damaged Git object each raise the error that keeps an attempt from being stored | O12 | yes |
| C16 | new: a note with a token is refused, and so is any note while gitleaks is broken. Neither message has the token | O13 | yes |
| C17 | new: all output of a stored run and of one that failed with an error quoting a secret has no value in it | O14 | yes |
| C18 | new: the 4 trial cases that became a pass each read "review pending" on the first look | O15 | yes |
| C19 | new: a difference in only the chance, only the answers, or only the calls also reads "review pending", and raw files that break the check do too | O15 | yes |
| C20 | new: the 4 trial cases still read "review pending" after two rechecks and in `compare` | O16 | yes |
| C21 | new: a check added after an attempt with a removal reads "review pending", and one added after a clean attempt gives its own result | O16 | yes |
| C22 | new: a changed check that now fails, or now passes, reads "review pending" when the first look found something else | O16 | yes |
| C23 | new: every saved example goes through the pass and comes out byte for byte the same | O17 | yes |
| C24 | new: a public address that's the second push address of one remote, one in each of the three Git settings research R11 names, an `INTERNAL` repository, an address that isn't on GitHub, a rewritten address, a missing `gh`, and a failed request each stop the run | O18 | yes |
| C25 | new: the plan names a private repository, and says when nothing can be pushed | O18 | yes |
| C26 | new: gitleaks that's missing, exits 0 without searching, or skips the line with `gitleaks:allow` stops the run, and so does a missing `pkill` | O19 | yes |
| C27 | new: a missing token and one with 59 minutes left each stop the session, and one with 61 minutes left does not | O19 | yes |
| C28 | new: the runner is killed during a session, between two sessions, while cleaning, during the last search, while `.partial` exists, and while the temporary files are deleted. The stand-in session has a background command and one started with `setsid`, and leaves a read-only folder. Every program it started, `strace`, the raw files, and the partial copy are gone, and no commit from C11's process has text that wasn't searched | O20, O10 | yes |
| C29 | new: no temporary file is left after an attempt is stored, is not stored, or is stopped with Ctrl-C, and a read-only folder doesn't change that. A Ctrl-C during the search still stores the attempt | O21 | yes |
| C30 | new: the report of a killed run says that its attempt started, and the report of an attempt that wasn't stored gives its reason and cost | O22 | yes |
| C31 | walkthrough: read the README against the record's threat model, and find that it names the pieces of a secret that can still get through | O23 |  |
| C32 | walkthrough: the first paid live run, once the maintainer approves it | O24 |  |
| C33 | new: a variable for each listed word, one in lower case, and one with none of them | O25 | yes |
| C34 | new: Claude's login file and `hosts.yml`, each with no read permission, damaged, and missing, and a `hosts.yml` that names a user with no token anywhere, each before and after a session. No output has text from the file | O26, O14 | yes |
| C35 | new: gitleaks breaks after the first of three attempts, and in a second test the token drops to 59 minutes, and only one attempt starts each time | O27 | yes |
| C36 | new: the token drops to 59 minutes between two sessions, and the stored attempt has the first session and reads as stopped early | O28 | yes |
| C37 | new: a private and a public push address that each hold a made-up login are printed without it | O29 | yes |
| C38 | new: a `.gitleaksignore` and a `.gitleaks.toml` in the folder the runner starts in, and `GITLEAKS_CONFIG_TOML` in its environment, each hide nothing, with a token that only gitleaks knows | O6 | yes |
| C39 | new: a token that only gitleaks knows, and a Claude token the runner didn't read, are both removed when written in base64 | O4 | yes |
| C40 | new: a review report that records a changed plan's ID, and a file that records the report's hash, are both still matched | O8 | yes |
| C41 | new: a gitleaks that never answers is ended at the limit, set low for the test, and the attempt isn't stored | O10 | yes |
| C42 | new: a check that failed at first and passes after a change still counts as a failure, and is listed as review pending | O16 | yes |
| C43 | new: the runner is killed while a check has an archive unpacked, and nothing is left in the temporary folder's parent | O20 | yes |
| C44 | new: the access token, the refresh token, `oauth_token` in `hosts.yml`, and what a stand-in `gh auth token` prints, a login for another service in Claude's login file, and a second account in `hosts.yml` each have a value that neither gitleaks nor our Claude pattern knows. Each one is removed, and its marker is stored | O30 | yes |
| C45 | new: a known secret of 8 characters is removed, and one of 7 stays | O3 | yes |
| C46 | new: the removal is made to skip one file, once with a known secret, once with a token only gitleaks knows, and once with that token's `strace` form. Each time nothing is stored, and the record and the printed line give `secret left` | O10 | yes |
| C47 | new: an attempt that isn't stored, whose session gave an infinite cost, has an unknown cost in `run.json` and in the report. In a second test, the cost is a made-up sentence, and that sentence is nowhere in `run.json` or the report | O11 | yes |
| C48 | new: a whole attempt with a file the pass can't open isn't stored, and the record gives `search failed` | O12 | yes |
| C49 | new: a whole attempt with one of the 4 trial cases is stored, and its saved step reads "review pending" | O15 | yes |
| C50 | new: a token across the 200-character mark of a refused call and of an error, and one at the end of the longest argument Linux allows, are each removed, and no piece of 8 characters is stored | O31 | yes |
| C51 | new: a first session that can't be set up leaves nothing stored, with `not set up`. A second one that can't be set up leaves the attempt stored as stopped early, with the first session's evidence and cost. A watcher that can't save a file leaves nothing stored, with `broke off` and the cost. The next attempt runs each time. A login file that can't be read after a session stops the run. No output has the error's text | O32, O14 | yes |
| C52 | new: each scenario's starting repository goes through the pass, which finds nothing. No session starts | O17 | yes |
| C53 | new: an attempt whose repository went through `git gc` and has a commit graph is stored, and one that configures a program for missing objects starts no program | O12, O17 | yes |
| C54 | new: a secret in a compressed `tmp_obj_*` file, one in a pack's `.keep` file, and one in `objects/info/` are each removed, or keep the attempt from being stored | O12 | yes |
| C55 | new: the start, the middle, and the end of the Claude access token, the refresh token, and the GitHub login are each printed with the rest cut off, and the transcript's last line stops inside a token. A token that comes only from `CLAUDE_CODE_OAUTH_TOKEN` is cut too. The attempt is stored with the markers, and no 16 characters in a row of any login are left | O33 | yes |
| C56 | new: a piece of 16 characters is removed, and one of 15 stays. The fixed start of a Claude login stays, and so does a folder path that's part of a listed variable's value | O33 | yes |
| C57 | new: a cut login in a commit keeps the attempt from being stored, with `secret in history`. When the removal is made to skip a cut login in a file, the reason is `secret left`. A recommendation with a cut login is refused | O33 | yes |
| C58 | new: the threat model's own example for I2 runs with a made-up login of 108 characters that neither gitleaks nor our Claude pattern knows. The test checks that `base64` printed it on two lines. The same login in hexadecimal is split every 60 characters, as `xxd -p` does. Each is in a changed file and in the transcript, where JSON escapes the line breaks. The attempt is stored with the markers, and no encoded line of the login is left | O3 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4, C6, C8, C24, C50, C55, C58 |
| P2 silence reads as success | C12, C15, C26, C30, C34, C41, C46 |
| P3 presence stands in for the condition | C13, C26 |
| P4 two components compute the same fact and disagree | C10, C20 |
| P5 a gate trusts an input its actor can change | C8, C38, C53 |
| P6 a fallback inherits state that belongs to something else | C2, C7 |
| P7 a shipped step can't be invoked | no: the change adds no command or skill step |
| P8 a second host behaves like the first | no: the runner needs `strace`, so it runs on Linux only |
| P9 an install leaves state behind | no: nothing is installed. Leftover temporary files are C28 and C29 |
| P10 a wrongly typed value crashes code | C14, C15 |
| P11 instructions contradict the code | C31 |

## Escalations

- E1  Text can be cut inside a login before the runner sees it, when Claude Code
      shortens long output or a session is ended partway. No source says whether
      the piece that's left can be stored. In a trial, removing every run of 16
      or more characters of a login left at most 15 characters, and changed none
      of the saved examples. Decides: maintainer. Held: the plan review stays
      open, and no code is written.

## Assumptions

- The 4 trial cases can be rebuilt from the saved examples and the trial scripts. Each one becomes a permanent test, so it no longer depends on those scripts.
- Killing the runner at the six steps C28 names covers the moments when a raw file or a partial copy exists. The kills at random moments in `design.md` were a trial, and named steps let a failure be reproduced.
- CI installs gitleaks 8.30.1 and checks its SHA-256, as research R12 says. A test that needs gitleaks fails when it's missing.
- No offline case shows that a real session accepts the short login and the empty home folder. Only C32 does.

## Completion criteria

1. Every case from C1 to C30 and from C33 to C58 passes, each one seen failing first.
2. No case is skipped in CI because gitleaks or `strace` is missing.
3. C31 is read at the final commit.
4. C32 stays open until the maintainer approves a paid run, and the PR body says so.

## Assessment

Verdict: gaps

- TR-027 (MINOR) O14 lists C16, and C16 doesn't show O14.
- TR-028 (MAJOR) C58 encodes the login only from its first character and only with newlines, so a search that misses a split login at the other two base64 alignments, or one with carriage returns, passes every case.

Reviewed: test-plan.md (planned part) 0a9fed290a34530400f8690a86922411c5ab90ea on 2026-12-30T12:59Z

## Open clarifications

- Q1  AC3 says that nothing from the attempt is saved in the synced folder. The maintainer approved keeping a predefined reason and the cost on 2026-12-29, and asked to approve the exact wording before the issue changes. Asked in the session on 2026-12-29. Decides: maintainer.
- Q1 answered: maintainer: "I approve the proposed amendment to AC3, provided the retained reason is predefined and the cost is validated, with no untrusted session-generated text." (Claude Code conversation, 2026-12-30). The issue has the new wording, and O11 covers it.
- E1 answered: maintainer: "Include the proposed protection for truncated credentials of 16 or more characters and its regression tests." (Claude Code conversation, 2026-12-30). This also answers PR-027 and TR-017, and O33 covers it.

## Implementation

### Scope reassessment, 2026-12-30

The maintainer asked for gitleaks' own configuration to be used wherever it meets a requirement. We tried it on made-up values with gitleaks 8.30.1.

| Setup | What it found | What it missed |
| --- | --- | --- |
| Default rules, with a Claude login or an unknown 108-character value | Nothing | Every form |
| One rule for the Claude login in `gitleaks.toml` | Plain, JSON, `strace`, URL, hexadecimal, and base64 at all three alignments. In wrapped base64, only the first 57 characters | Wrapped hexadecimal, and a piece of 16 characters |
| One rule for each known value | The same single-line forms | Wrapped base64 and hexadecimal, pieces, and every escaped or encoded form of a value with quotes or a character outside ASCII |

1. The Claude pattern moves into `live_scenarios/gitleaks.toml`. The runner needs no pattern or base64 decoding of its own for it. This replaces "our own Claude pattern" in T016 and in plan Part 1, item 3.
2. The search for known values stays ours. gitleaks missed the forms above, it would need the logins written to a settings file, and it reports secrets without removing them.
3. No task is dropped, and no form is added to the approved list.

### Review findings these tests carry

| Finding | Tests | Failed before | Passes since |
| --- | --- | --- | --- |
| PR-041 (TR-028, from PR-038 / TR-026), AC2 | `test_an_encoded_login_split_across_lines_is_removed_whole`, 32 cases, in `tests/test_live_scenarios_secrets.py` | 6d5dc52f, since the module didn't exist | 946f5f87 |
| PR-041, for a whole attempt (C58) | `test_an_encoded_login_split_across_lines_is_nowhere_in_the_attempt` in `tests/test_live_scenarios_cleaning.py`, with all 16 layouts in a changed file and in the transcript | f957118b, since the module didn't exist | 48b9ad1d |
| PR-039, O13 and O14 | `test_a_recommendation_that_was_not_searched_is_never_saved` in `tests/test_live_scenarios_storing.py` | 76e3be7d, since the runner saved any note | b5cb7fde |
| PR-040, FR-004 and FR-016 | `test_a_plain_address_in_the_login_file_leaves_other_addresses_alone` and `test_an_address_that_holds_a_login_is_still_removed_with_its_pieces` | 6d5dc52f, for the same reason | 946f5f87 |

T017: we broke the search in the three ways TR-028 names, without committing it, and ran the 32 split-login cases each time.

| Broken search | Cases that failed |
| --- | --- |
| Wraps each form from its own first character | 24 |
| Allows line breaks at one base64 alignment | 8, all with 1 or 2 characters before the login |
| Knows only newlines | 16, all with carriage returns |

### Measured for the foundation

1. Removing 8 known secrets from 10 MB of text took 1.3 seconds, and 2.2 seconds for text made to be slow.
2. Our own search changed none of 2,601 saved example and documentation files (4,915,047 characters). gitleaks found nothing in the saved examples, and one checksum labeled "key" in `docs/architecture/scans/1267-evaluation.md`, which no scenario uses.
3. C4's line that `strace` split in two is tested with the cleaning step, since that step joins the lines.

### Each case

"File" is the part of `tests/test_live_scenarios_<file>.py` that differs. A test in the secrets or cleaning file first failed because its module didn't exist, and one in the storing file because the runner didn't do this yet.

| Case | Test | File | Failed at | Passes since |
| --- | --- | --- | --- | --- |
| C1 | `test_a_session_gets_the_listed_variables_and_no_others` | storing | 76e3be7d | b5cb7fde |
| C2 | `test_each_session_starts_with_an_empty_home` | storing | 76e3be7d | b5cb7fde |
| C3, C5 | `test_a_known_secret_is_removed_from_every_place_an_attempt_saves` | cleaning | f957118b | 48b9ad1d |
| C4 | `test_a_known_secret_is_removed_in_each_form` | secrets | 6d5dc52f | 946f5f87 |
| C4, a line `strace` split | `test_a_secret_the_recorder_split_is_removed` | cleaning | f957118b | 48b9ad1d |
| C6 | `test_common_token_formats_are_removed_with_no_known_value` | cleaning | f957118b | 48b9ad1d |
| C7 | `test_a_login_renewed_during_a_session_is_removed_with_the_old_one` | storing | 76e3be7d | b5cb7fde |
| C8 | `test_an_agent_cannot_turn_the_search_off` | cleaning | f957118b | 48b9ad1d |
| C8, C38 | `test_nothing_around_the_runner_can_hide_a_token` | secrets | 6d5dc52f | 946f5f87 |
| C9, C54, C57 | `test_a_secret_in_git_or_in_a_name_keeps_the_attempt_from_being_stored` | cleaning | f957118b | 48b9ad1d |
| C9 and C48, the record and the line | `test_an_attempt_that_cannot_be_cleaned_is_not_stored` | storing | 76e3be7d | b5cb7fde |
| C10, C40 | `test_a_changed_file_is_still_found_by_its_ids` | cleaning | f957118b | 48b9ad1d |
| C11 | `test_a_sync_during_an_attempt_finds_nothing_that_was_not_searched` | storing | 76e3be7d | b5cb7fde |
| C12, C41 | `test_a_search_that_did_not_finish_is_never_an_empty_answer` | secrets | 6d5dc52f | 946f5f87 |
| C12 and C41, a whole attempt | `test_a_search_that_fails_partway_stores_nothing` | storing | 76e3be7d | b5cb7fde |
| C13 | `test_a_verified_copy_gets_its_name_only_once_it_is_complete` | cleaning | f957118b | 48b9ad1d |
| C13, a whole attempt | `test_a_full_disk_leaves_no_partial_copy` | storing | 76e3be7d | b5cb7fde |
| C14, C47 | `test_only_a_valid_cost_is_kept` | storing | 76e3be7d | b5cb7fde |
| C15 | `test_a_file_nobody_can_open_keeps_the_attempt_from_being_stored` | cleaning | f957118b | 48b9ad1d |
| C16, C57 | `test_a_recommendation_that_was_not_searched_is_never_saved` | storing | 76e3be7d | b5cb7fde |
| C17 | `test_no_output_of_a_stored_run_shows_a_secret` and `test_an_unexpected_error_shows_none_of_its_text` | storing | 76e3be7d | b5cb7fde |
| C18 | `test_a_removal_never_turns_a_question_into_a_pass` | cleaning | b6cac085 | 9628ae50 |
| C19 | `test_any_difference_after_a_removal_waits_for_a_person` and `test_a_check_that_breaks_in_both_copies_waits_for_a_person` | cleaning | b6cac085 | 9628ae50 |
| C20 | `test_a_changed_result_stays_a_question_on_every_recheck` | cleaning | b6cac085 | 9628ae50 |
| C21 | `test_a_check_added_later_cannot_be_trusted_after_a_removal` | cleaning | b6cac085 | 9628ae50 |
| C22, C42 | `test_a_check_that_changed_later_waits_for_a_person` | cleaning | b6cac085 | 9628ae50 |
| C23 | `test_every_saved_example_is_stored_byte_for_byte` | cleaning | f957118b | 48b9ad1d |
| C24, C37 | `test_a_destination_that_is_not_private_starts_nothing` | storing | 76e3be7d | b5cb7fde |
| C25, C37 | `test_the_plan_names_a_private_destination` and `test_the_plan_says_when_nothing_can_be_pushed` | storing | 76e3be7d | b5cb7fde |
| C26 | `test_a_missing_program_stops_the_run_and_says_how_to_install_it` and `test_a_scanner_that_cannot_be_relied_on_stops_the_run` | storing | 76e3be7d | b5cb7fde |
| C27 | `test_a_login_that_could_end_during_a_session_starts_none` | storing | 76e3be7d | b5cb7fde |
| C28, C43 | `test_a_killed_runner_leaves_no_program_and_no_raw_file` | storing | 76e3be7d | b5cb7fde |
| C29 | `test_no_temporary_file_outlives_an_attempt` and `test_ctrl_c_during_the_search_still_stores_the_attempt` | storing | 76e3be7d | b5cb7fde |
| C30 | `test_a_killed_run_says_that_its_attempt_started` | storing | 76e3be7d | b5cb7fde |
| C33 | `test_a_variable_whose_name_suggests_a_secret_is_one` | secrets | 6d5dc52f | 946f5f87 |
| C34 | `test_a_login_file_that_cannot_be_read_is_an_error_that_quotes_nothing` | secrets | 6d5dc52f | 946f5f87 |
| C34, around a session | `test_a_login_nobody_can_read_beforehand_starts_nothing` and `test_a_login_nobody_can_read_afterwards_stops_the_run` | storing | 76e3be7d | b5cb7fde |
| C35 | `test_a_check_that_fails_partway_starts_no_later_attempt` | storing | 76e3be7d | b5cb7fde |
| C36 | `test_a_login_that_runs_low_between_sessions_keeps_the_first_ones_evidence` | storing | 76e3be7d | b5cb7fde |
| C39 | `test_a_token_nobody_told_the_runner_about_is_found_and_removed` | secrets | 6d5dc52f | 946f5f87 |
| C44 | `test_each_saved_login_is_a_known_secret` | secrets | 6d5dc52f | 946f5f87 |
| C45 | `test_a_short_value_stays_since_ordinary_text_would_go_with_it` | secrets | 6d5dc52f | 946f5f87 |
| C46, C57 | `test_a_secret_the_removal_missed_is_found_by_the_second_search` | cleaning | f957118b | 48b9ad1d |
| C46, the record and the line | `test_a_removal_that_missed_a_file_stores_nothing` | storing | 76e3be7d | b5cb7fde |
| C49 | `test_a_result_that_a_removal_changed_is_stored_as_a_question` | storing | b6cac085 | 9628ae50 |
| C50 | `test_text_the_runner_shortens_leaves_no_piece_of_a_secret` | storing | 76e3be7d | b5cb7fde |
| C51 | `test_a_first_session_that_cannot_be_set_up_leaves_nothing`, `test_a_later_session_that_cannot_be_set_up_keeps_the_first_ones_evidence`, and `test_an_attempt_that_lost_evidence_is_not_stored` | storing | 76e3be7d | b5cb7fde |
| C52 | `test_every_starting_repository_holds_no_secret` | cleaning | f957118b | 48b9ad1d |
| C53 | `test_a_repository_git_reorganized_is_stored_and_starts_no_program` | cleaning | f957118b | 48b9ad1d |
| C55, C56 | `test_a_piece_of_16_characters_is_removed_and_one_of_15_stays` | secrets | 6d5dc52f | 946f5f87 |
| C55, a whole attempt | `test_no_piece_of_a_login_is_left` | cleaning | f957118b | 48b9ad1d |
| C58 | `test_an_encoded_login_split_across_lines_is_removed_whole` | secrets | 6d5dc52f | 946f5f87 |
| C58, a whole attempt | `test_an_encoded_login_split_across_lines_is_nowhere_in_the_attempt` | cleaning | f957118b | 48b9ad1d |

1. **C31:** we read the README against the threat model. It names I11 and I15, and says that a piece of a secret can stay, which pieces, and what to do if a secret is saved.
2. **C32 is open.** No test shows that a real session works with the short list of variables, the empty home folder, and the short-lived login. Only a live run can, and it needs the maintainer's yes. None was started.
3. C57's cut login in a recommendation was added after the runner's code, at 1f9f4c85, so it never failed on its own.

### Measured for the whole runner

1. **Kills (SC-004):** we killed the runner 30 times at random moments between 0 and 5.5 seconds after it saved the run's record. Every kill hit a run that was still going. Each time, every program and raw file was gone within 4 seconds, and nothing in the state folder held the made-up secret. An earlier set of 30 isn't counted, since 12 of its kills came after the run had ended.
2. **Time:** cleaning and searching an attempt with 10 MB of random base64 took 19.4 seconds, and 7.4 seconds with 10 MB of source code. The limit is 30. The first measurement was 29.6 seconds, since each transcript line was searched twice.
3. **The plan on the maintainer's machine:** `run 3` without `--start` named the private state repository and started nothing.

4. **Everything:** `uv run wfctl verify` passed at e5ff6e1b, which includes `main` as of 8e32f550. All 17,013 tests passed in 36 minutes, while other worktrees ran tests too. `uv run wfctl doctor` reported the installed skills as current.

### Added after the first security review

Two reviewers reported 12 findings, 9 of them different. Each fix has a test that failed at 9b51cd38, before the fix.

| What was missed | Test | Passes since |
| --- | --- | --- |
| A token on the edge of a block gitleaks reads | `test_a_token_is_found_wherever_it_falls_in_a_long_text` | b1f8742b |
| Text that starts like a program or a PDF | `test_text_that_starts_like_a_program_is_searched_too` | b1f8742b |
| Bytes after an archive's end, a Git bundle, a pack with no index, unfinished packs and pushes, SHA-256 repositories, zlib, and old LZMA | `test_a_file_nobody_can_open_keeps_the_attempt_from_being_stored`, 9 new cases | cd28b01b |
| A comment in an archive's header | `test_a_secret_in_git_or_in_a_name_keeps_the_attempt_from_being_stored`, 1 new case | cd28b01b |
| A token after an escaped line break in the record of started programs | `test_a_token_after_a_break_in_a_programs_argument_is_removed` | cd28b01b |
| The file behind a stored link | `test_a_stored_link_stays_a_link` | cd28b01b |
| A failed Git command, and a login for only another GitHub server | `test_a_destination_that_is_not_private_starts_nothing` | b55729ec |
| Claude Code's own temporary folder | `test_a_session_gets_the_listed_variables_and_no_others` | 952f1441 |

The code review then reported 17 findings, 12 of them different, and one was a BLOCKER. Both reviewers confirmed PR-041 and PR-039. One confirmed PR-040, and the other didn't, because an address with no path still changed every address of the same host. Each fix to the code has a test that failed at 6b9aed1e.

| What was missed | Test | Passes since |
| --- | --- | --- |
| BLOCKER: an encoded login with text in front of each line, such as line numbers or a diff's plus signs | `test_an_encoded_login_is_removed_whatever_starts_each_line`, 72 cases | 8b2a19c2 |
| PR-040: an address with no path in the login file | `test_a_plain_address_in_the_login_file_leaves_other_addresses_alone`, 2 new cases | 8b2a19c2 |
| A piece of a GitHub login from a variable | `test_a_piece_of_a_login_from_a_variable_is_removed` | 8b2a19c2 |
| A second GitHub login that can't be read | `test_one_readable_login_does_not_hide_another_that_cannot_be_read` | 8b2a19c2 |
| A gzip file's name, and text after a leftover Git object | `test_a_secret_in_git_or_in_a_name_keeps_the_attempt_from_being_stored` and `test_a_file_nobody_can_open_keeps_the_attempt_from_being_stored`, 3 new cases | 8b2a19c2 |
| A marker that gitleaks reports, which threw away a clean attempt | `test_a_marker_is_not_taken_for_a_secret` | 8b2a19c2 |
| The new ID of a changed gzip or tar file | `test_a_changed_compressed_file_gets_its_new_id_too` | 8b2a19c2 |
| A push address that a rule for pushes rewrites | `test_a_destination_that_is_not_private_starts_nothing`, 1 new case | aba1d48c |
| The token of a session whose login was renewed twice | `test_the_token_a_session_got_is_removed_after_the_login_was_renewed_twice` | 13a08d9b |
| A cost that was too low after a later message broke | `test_the_cost_is_unknown_when_a_later_message_breaks` | 13a08d9b |

The other two were about the docs. `_destination.py` is a third new module, which `plan.md` doesn't name. It holds the privacy check that the plan puts in `_cli.py`.

The second security review reported 6 findings, 4 of them different, and none was a BLOCKER. We reassessed the three rules they broke before we fixed them. The tests and the fixes are both in 6320f723, and each test failed against 5a8335ec.

| What was missed | Test |
| --- | --- |
| A login in the output of `xxd`, `hexdump -C`, or `od -tx1` | `test_a_login_in_a_hex_dump_is_removed`, 36 cases |
| A token in a line of base64 with more than 24,000 characters | `test_a_token_is_found_anywhere_in_a_long_encoded_line` |
| A token right after a written-out line break, outside the record of started programs | `test_a_token_after_a_break_somebody_wrote_out_is_removed` |
| Compressed data that was cut off or damaged | `test_a_file_nobody_can_open_keeps_the_attempt_from_being_stored`, 2 new cases |

The accepted testing policy requires the failing tests in a commit before the fixes, and here they're in the same one. The second code review found this. Splitting the commit then would have changed commits that were already reviewed. The PR body names this exception, and the maintainer decides on it.

The second code review reported 10 findings, 5 of them different, and none was a BLOCKER. Both reviewers confirmed PR-040, so all three findings from the plan review are settled. Each code fix has a test that failed at 174c9d1d and passes since 5495790a.

| What was wrong | Test |
| --- | --- |
| An ID beside a marker kept a clean attempt from being stored | `test_a_marker_is_not_taken_for_a_secret`, 10 new cases, and `test_a_login_in_a_hex_dump_leaves_an_attempt_that_can_be_stored` |
| A recommendation couldn't quote a marker | `test_a_recommendation_can_quote_a_marker` |
| A GitHub host with a setting and no user stopped every run | `test_a_host_with_only_a_setting_has_no_login_to_look_for` |
| A 10 MB line of hexadecimal took over a gigabyte of memory | `test_a_long_line_of_hexadecimal_takes_little_memory` |

The third security review approved, with 4 minor findings. We reassessed the reader for GitHub's login file before we changed it a third time. Each code fix has a test that failed at 7185e660 and passes since cf58b5c0.

| What was wrong | Test |
| --- | --- |
| A token right after a terminal color code | `test_a_token_after_a_color_code_is_removed` |
| A GitHub host left out with no error | `test_a_login_of_a_host_with_no_user_is_asked_for` and `test_a_layout_nobody_can_read_stops_the_run_beside_a_readable_login` |
| A token right after a marker in a recommendation | `test_a_recommendation_that_was_not_searched_is_never_saved`, 1 new case |

The third code review reported 5 findings, one of them a WARNING. We reassessed how the search reads a text, and one function now gives every reading for both an attempt and a note. Each case that wasn't already covered failed at 44d4b496, and all of them pass since 78fac3e1.

| What was wrong | Test |
| --- | --- |
| A token right before a color code, or beside one that somebody wrote out | `test_a_token_between_color_codes_is_removed` |
| A token with a color code in the middle | `test_a_token_with_a_color_code_inside_keeps_the_attempt_from_being_stored` |
| A note was searched in fewer ways than an attempt | `test_a_recommendation_that_was_not_searched_is_never_saved`, 3 new cases |

The fourth security review reported 6 findings, 3 of them different. The first was a regression from 78fac3e1, so the maintainer approved the next fix and added review rounds. Of the 19 new cases, 17 failed at 51c9bf9d, and all of them pass since 56d03817.

| What was wrong | Test |
| --- | --- |
| A token beside the word it replaced in a colored word diff | `test_a_token_that_replaced_another_word_in_a_colored_diff_is_removed` |
| A token beside another terminal code | `test_a_token_beside_another_terminal_code_is_removed` |
| A GitHub login under a quoted name, or with no value | `test_a_github_login_under_a_quoted_name_is_read` and `test_a_github_login_with_no_value_cannot_be_read` |

The fifth security review reported 6 findings, all about colored text and word diffs, and one was a regression from 56d03817. The maintainer paused the fixes and asked for a reassessment, so the runner no longer reads that output. Each new case failed at 8ca2286e, and all of them pass since 81ab32f9.

| What changed | Test |
| --- | --- |
| A transcript leaves out a whole output with a terminal code or a word diff | `test_a_diff_the_search_cannot_read_is_left_out`, `test_output_with_a_terminal_code_is_left_out`, and `test_only_the_affected_part_of_a_transcript_is_left_out` |
| Any other file with such output keeps the attempt from being stored, with its own reason and the cost | `test_output_that_cannot_be_left_out_keeps_the_attempt_from_being_stored` and `test_an_attempt_with_output_nobody_can_search_keeps_only_its_reason_and_cost` |
| A check that needs the missing output waits for the maintainer, and a recheck gives the same result | `test_a_check_that_needs_output_that_was_left_out_waits_for_a_person` |
| Ordinary output stays byte for byte | `test_ordinary_output_is_kept_as_it_is` |
| A session gets plain text unless a command asks for color | `test_a_session_gets_plain_text_unless_a_command_asks_for_color` |
| gitleaks no longer reports a name in Claude Code's list of features | `test_a_list_of_claude_features_holds_no_secret`, `test_a_token_beside_claude_s_features_is_still_found`, and `test_a_password_that_looks_like_a_feature_is_still_found` |

We ran 249 made-up cases through three versions. The first leaked count is the regression, and the two leaks left are a login the agent split into groups of 8 characters, which the threat model accepts.

| Version | Secret stored | Refused | Stored with the secret or output removed | Stored whole |
| --- | --- | --- | --- | --- |
| 56d03817, which read colored text | 99 | 13 | 124 | 13 |
| Refusing every attempt with such output | 2 | 172 | 67 | 8 |
| 81ab32f9 | 2 | 9 | 230 | 8 |

Turning color off by itself changes none of these cases, since each one forces color or already holds the codes. Claude Code runs commands without a terminal, where `git`, `grep`, `ls`, `pytest`, `ruff`, `jq`, and `wfctl` printed no color even before this. In a terminal, the three settings together turned it off for all of them. `git diff --color=always`, `--color-words`, `git -c color.ui=always`, `grep --color=always`, `pytest --color=yes`, `jq -C`, and `printf` still print it.

In the 32 transcripts from #1190 (25 MB), nothing is left out and gitleaks reports nothing. We then put four kinds of made-up token in each transcript's list of features, in two places, and all 256 were found. The saved examples and the starting repositories of all 12 scenarios are unchanged too.

The sixth security review found one material defect, which 81ab32f9 caused, and 4 minor ones. A file with one byte that isn't text skipped the check for terminal codes, so a log with such a byte could be stored with a key in it. The maintainer approved the fix, on the condition that no file skips the check because of its name, extension, or place. 51 of the new cases failed at f3eb3f4c, and all of them pass since 48b0621c.

| What changed | Test |
| --- | --- |
| One odd byte doesn't turn off the check, in a changed file, a commit, or error output | `test_one_odd_byte_does_not_turn_off_the_check_for_codes` and `test_half_a_character_does_not_turn_off_the_check_for_codes` |
| No name or folder hides a file from the check | `test_no_name_or_place_hides_a_file_from_the_check_for_codes` |
| Files that Python or Git can make again aren't saved | `test_a_file_a_program_can_rebuild_is_not_saved` |
| Only bytes that Git wrote are skipped, and those files are still searched for secrets | `test_a_listing_is_trusted_only_for_the_ids_of_objects_it_names`, `test_a_listing_is_still_searched_for_secrets`, and `test_a_changed_pack_index_is_checked_like_any_file` |
| An emoji in a program's argument doesn't lose the attempt | `test_an_emoji_in_a_programs_argument_is_kept` |

The 249 made-up cases give the same result for each case as 81ab32f9, once the trial packs its repositories the way the runner does. All 12 starting repositories are stored with nothing removed. The cost is that an attempt where the agent makes an image or another binary file is usually lost. We haven't measured how often that happens.

The planning files in `research.md` and `tasks.md` now have the changed rules. `plan.md` § Risks, item 3 still says that an encoded piece of a login can stay. A piece with 20 characters of base64 or 28 of hexadecimal is now removed.

1. The test for the last row of the first table shows only that the variable is set. The first approved live run also has to confirm that nothing from the session stays under `/tmp`, so that check joins C32.
2. gitleaks ignores a token that ends in "null" or holds "false", in any letter case. We measured this at about one random token in 600,000, and we didn't work around it.
3. Cleaning and searching 10 MB now takes 24.7 seconds for random text and 10.8 seconds for source code.

### A real login in a test run

On 2026-12-30, the older runner tests ran with the new runner before they had a made-up login. The runner read the login on the maintainer's machine and gave the short-lived token to the stand-in `claude`, which writes its environment to a file in pytest's temporary folder. That folder was private to the maintainer's account, isn't in the state folder, and was already deleted when we looked. A search of the remaining test folders' stand-in logs and of the session's own files found no login. No real session started. Since 1c140a1e, every live scenario test gets a made-up login by default, and `test_no_live_scenario_test_can_find_a_real_login` checks it.

That fix left a gap, which we found later the same day. A lookup with no settings to follow still went to the real home folder. No test did that, so no login was read a second time. Since 2059acdc, each test also gets a made-up home folder. `test_a_live_scenario_test_cannot_reach_the_login_of_whoever_runs_it` puts a made-up login in each place a machine keeps one, sets up a test the usual way, and finds none of them from the runner or from a program it starts. It failed at 8ca2286e.

The token was short-lived and never left the machine as far as we can tell. We can't prove that nobody read the folder before it was deleted.

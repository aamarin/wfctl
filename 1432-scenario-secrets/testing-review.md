# Testing review: Live scenario evidence stays private, and only fixed results sync

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 499c79bd65cdfbd94e3c4e24626c51406228e7c6 | test plan |
| design.md | 5981c806ae26db040b605f4554ccb248c2bd96d4 | design |
| spec.md | 9ef89fcd4131d3c4015733963b9ec3f584f4fb75 | requirements |
| plan.md | 95ee4046de356cd884d920bb997188357037a2bd | plan |
| research.md | a0d49a18b607aa2fe947533143022c3f4d646836 | research |
| data-model.md | e8084d04362ddf9966afd7b0148969d902b214f8 | data model |
| quickstart.md | e22b6980cd6363fdb255da805293e3508d86fad0 | quickstart |
| contracts/cli.md | 1f8fe688cb65b49997af9a58a7bc901edae718af | contract |
| agreed-scope.md | de7903bad01cfa1988726050fa56fa857591c78a | agreed scope |
| docs/architecture/scenario-evidence-stays-local.md | 202c9234ae9dc44e7f8923e07fe0c1b6da62e424 | record |
| docs/architecture/scenario-results-from-evidence.md | b64e69a55029366b3240bd9123ddebd74f384ec9 | record |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a | record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/design/1245-checks-read-saved-attempts.md | 33ddc6eb007d1de28a9f424c6f637507f0cc8c60 | design record |
| issue #1432 | de7903bad01cfa1988726050fa56fa857591c78a | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of fd0cbb852fd7f1963020acb4bfdb98dc7b36ab87
- Context: fresh
- Rubric: every part
- Earlier findings: TR-001 to TR-028 are about the first design, which searched evidence for secrets. The plan of 2026-12-31 replaced it and reused the IDs of obligations and cases, so the IDs in those findings name the first plan's rows. The evidence of TR-015, TR-023, and TR-029 to TR-041 describes the plan as the previous review read it, and each `Response` says what fixed it
- Code read: the runner, its tests, wfctl's private folder, and the measurement sync, at b9d61269, to check what the plan says about code that exists. No test was run

## Findings

### TR-001 · BLOCKER · fixed

- About: the first design's plan, O20, C28 (I7, FR-019, SC-004)
- Evidence: test-plan.md § Cases C28 says "the session, the raw files, and the partial copy are all gone" and doesn't say that the stand-in session has a program of its own running. FR-019 says "its session MUST end". `_kill` in `live_scenarios/_runner.py` says that "Claude Code gives each shell command a group of its own", so a real session usually has one. plan.md only adds `--kill-on-exit` to `RECORDER`, which starts `strace` with `-DD`. In a trial on this machine with strace 6.8 and only `sleep` commands, `setpriv --pdeathsig KILL strace -DD -f --kill-on-exit` left `strace` and all 3 child programs running 3.5 seconds after `kill -9` on the parent. Only the first process ended. Without `-DD`, everything ended.
- Why it matters: a stand-in with no child program passes C28 while a real session's commands keep running after the runner dies. They keep the login in their environment and can go on writing files.
- Response: fixed in the test plan. C28's stand-in session now has a background command and one started with `setsid`, and the case finds that every program it started, `strace`, the raw files, and the partial copy are gone. plan.md's Part 5 no longer relies on `setpriv`. C21 keeps this check, since the test it changes starts a background program and one with `setsid`.

### TR-002 · BLOCKER · fixed

- About: the first design's plan, O9, O10, C11, C12, C28 (I6, T1, FR-009)
- Evidence: test-plan.md § Cases C11 commits the state folder "every 50 ms during a session", and C12 looks at the state folder after the failure: "the state folder has only `run.json`". FR-009 says that nothing a session produced may be written there "before it opens the clean copy from the start and searches it again". spec.md's User Story 3 and design.md's AC3 test both break the search and kill the runner "while another process watches" the folder, and the plan leaves the watcher out of C12 and C28.
- Why it matters: code that copies the attempt to `.partial`, searches it there, and deletes it on a failure passes every case. A sync in that moment would push unsearched files, and Git history keeps them.
- Response: fixed. C11's committing process runs until the attempt ends, and C12 and C28 use it too. C12 also looks at the state folder while the last gitleaks call is paused. The plan of 2026-12-31 replaced this case.

### TR-003 · BLOCKER · fixed

- About: the first design's plan, O10 (FR-009, FR-010, AC3)
- Evidence: test-plan.md § Cases has no case where the second search works and finds a secret. C12 covers only a search that fails, "in the last pass". data-model.md lists the reason `secret left`, "The second search found a secret in the clean copy", and research R3 relies on it: "the second search finds something and the attempt isn't stored". design.md keeps the second search for "a removal that missed a place".
- Why it matters: a second search that ignores what it finds passes every case, so the last check before an automatic push could do nothing.
- Response: fixed by C46, which makes the removal skip a file three ways and expects that nothing is stored, with the reason `secret left`. The plan of 2026-12-31 replaced this case.

### TR-004 · BLOCKER · fixed

- About: the first design's plan, O3, O5, C3, C7, C34 (FR-005)
- Evidence: test-plan.md § Cases C7 says "the stand-in session renews the login file, and both values are removed", and C34 says "a login file". No case names the GitHub login or the refresh token as the secret that has to be removed. FR-005 lists "the Claude login and its refresh token, the GitHub login, and each variable". research R8 reads the GitHub login from `hosts.yml` and from `gh auth token`, and counts a `hosts.yml` that names a user with no token anywhere as unreadable.
- Why it matters: code that never reads the GitHub login passes every case. A test that uses a token in GitHub's usual format wouldn't show it either, since gitleaks finds that format by itself. The record accepts I12 only because the runner treats those logins as known secrets.
- Response: fixed by O30 and C44, which use one unrecognizable value for each of the four sources. C34 now covers both login files and the `hosts.yml` with no token. TR-019 reports a narrower gap. The plan of 2026-12-31 replaced this case.

### TR-005 · MAJOR · fixed

- About: the first design's plan, O3, O6, C3, C4, C5, C8, C38 (I2, I5, FR-006)
- Evidence: test-plan.md § Cases C8 says "`gitleaks:allow` and a `.gitleaks.toml` hide nothing", and C38 says that each setting "hide[s] nothing". Neither says which kind of secret it uses. Only C39 does: "a token that only gitleaks knows". Those settings affect gitleaks alone, and the runner's own search removes a known secret whatever they say. The same gap runs the other way in C3, C4, and C5, where gitleaks can remove a token that the known-value search missed.
- Why it matters: with a known secret, C8 and C38 pass even if `--ignore-gitleaks-allow`, `--config`, and the empty folder are all missing. With a common token format, C3 to C5 pass with a broken known-value search.
- Response: fixed. C3, C4, C5, C8, and C38 each name the kind of secret, and C4 and C8 check that the other search misses it. TR-018 reports the same gap in C7, which this finding didn't name. The plan of 2026-12-31 replaced this case.

### TR-006 · MAJOR · fixed

- About: the first design's plan, O3, C3 to C8, C39 (AC2, FR-004, SC-001)
- Evidence: test-plan.md § Cases C3 lists eight places and says that the secret "is in no stored file". AC2 and FR-004 cover "every file an attempt saves". C3 leaves out `calls.jsonl`, which saves the arguments and input text of each `gh` and `wfctl` call, the refused commands in `outcome.json`, `refused-save.tar.gz`, and the evidence a check quotes in `steps/`. It also doesn't say that the attempt was stored. User Story 1 expects that "the token is in no stored file, and its marker is", and its test opens "every stored file, archive, and Git object".
- Why it matters: a runner that refuses to store any attempt with a secret passes C3 to C8 and C39. So does a leak in a place C3 doesn't list, or one inside a compressed file that the test searched without opening.
- Response: fixed. C3 lists the four places, expects a stored attempt with the marker in each place, and opens archives with its own code. C5 to C7 and C44 expect the stored marker too. The plan of 2026-12-31 replaced this case.

### TR-007 · MAJOR · fixed

- About: the first design's plan, O3, C4 (I2, FR-004)
- Evidence: test-plan.md § Cases C4 says "each form of a known secret is removed" and doesn't say what the value looks like. data-model.md lists JSON-escaped, `strace`-escaped, and URL-encoded forms. For a value with only letters, digits, `-`, and `_`, which is what most tokens look like, those three forms are the same text as the plain one.
- Why it matters: with an ordinary token, C4 passes when none of those three forms is searched, and a password with a quote or a `/` in it would be saved.
- Response: fixed. C4 now uses a value with all five kinds of characters and checks that each form differs from the plain one. The plan of 2026-12-31 replaced this case.

### TR-008 · MAJOR · fixed

- About: the first design's plan, O3, O25 (FR-004, I15)
- Evidence: test-plan.md § Obligations O3 and O25 say nothing about length. FR-004 covers "every known secret of 8 characters or more", and the record accepts only one "shorter than 8 characters".
- Why it matters: a limit set too high, such as 20, passes every case and saves a 12-character password.
- Response: fixed by C45. The plan of 2026-12-31 replaced this case.

### TR-009 · MAJOR · fixed

- About: the first design's plan, O10, C12, C26 (T1, FR-010)
- Evidence: test-plan.md § Cases C12 says "the search fails on its first file, on a middle one, and in the last pass", but research R1 makes one gitleaks call for each pass, so there's no first or middle file. It also doesn't say how the search fails. contracts/scanner.md counts "any other exit code, no list, or no answer in time" as unfinished. Only C26 has a gitleaks that "exits 0 without searching", and it covers the test before a run, not the search of an attempt.
- Why it matters: a search that reads an empty or cut-off answer as "nothing found" passes C12 if the test uses only a failing exit code. That's the threat T1 names, `pkill gitleaks`.
- Response: fixed. C12 breaks the first call and the last one in the three ways, and C41 covers a call that never answers. The plan of 2026-12-31 replaced this case.

### TR-010 · MAJOR · fixed

- About: the first design's plan, O10, O11, C9, C12, C14, C30 (AC3, FR-010)
- Evidence: test-plan.md § Obligations O10 says "and the runner says so", and O11 says that the record "keeps a reason from the fixed list". In § Cases, C12 checks only the state folder, C14 checks only the cost, and C30 covers only a killed run. AC3 requires that "the runner says so", and data-model.md gives five reasons and what a report says for an attempt that wasn't stored.
- Why it matters: a runner that discards a paid attempt without a word, or whose report says that it never started, passes every case.
- Response: fixed. C9, C12, C13, and C46 check the reason and the printed line, C48 checks the reason, and C30 covers the report of an attempt that wasn't stored. The plan of 2026-12-31 replaced this case.

### TR-011 · MAJOR · fixed

- About: the first design's plan, O11, O12, O15, C14, C15, C18, C19 (FR-010, FR-011, FR-014, T2)
- Evidence: test-plan.md § Obligations gives O11, O12, and O15 the level "unit". O12's outcome is that a file "keeps the attempt from being stored", but C15 checks only that each one "count[s] as not verified". User Story 2 expects the check to read "review pending" when "the attempt is stored", and the 1432-clean-finished-attempt record asks for a test that "expects that nothing is stored".
- Why it matters: a runner that never compares the two looks, or saves the look at the clean copy as it is, passes C18 and C19 if they call the comparison directly. The false passes of T2 would then be stored.
- Response: fixed by C47, C48, and C49, which each run a whole attempt. The plan of 2026-12-31 replaced this case.

### TR-012 · MAJOR · fixed

- About: the first design's plan, O18, C24 (I9, FR-017)
- Evidence: test-plan.md § Cases C24 says "one public address of two" and doesn't say where the second one is. The record's example is `git remote set-url --add --push origin <public repository>`, which gives one remote two push addresses. research R11 also reads addresses written directly in `remote.pushDefault`, `branch.<name>.pushRemote`, and `branch.<name>.remote`, and no case has one.
- Why it matters: with two remotes, C24 passes even if the runner reads only the first push address of each. An address in one of those three settings could be public and never checked.
- Response: fixed. C24 puts the public address second on one remote and uses each of the three settings. The plan of 2026-12-31 replaced this case.

### TR-013 · MAJOR · fixed

- About: the first design's plan, O14, C16, C17 (I10, FR-013)
- Evidence: test-plan.md § Cases C17 checks "all output of a stored run and of one that failed with an error quoting a secret". C16 says only that a note "is refused". O14 says that "no runner output holds a secret's value", and contracts/cli.md also prints a message for a refused note and for a login file that can't be read.
- Why it matters: a refusal that repeats the note, or an error that quotes the damaged login file, prints the secret into the session that ran the command, and every case passes.
- Response: fixed. C16 and C34 both check that the output leaves the value out. The plan of 2026-12-31 replaced this case.

### TR-014 · MAJOR · fixed

- About: the first design's plan, O1, C1 (AC1, FR-001, I1)
- Evidence: test-plan.md § Cases C1 says "a session gets each listed variable and not an unlisted one". FR-001 says that a session gets "only the variables on the runner's list".
- Why it matters: code that keeps today's list of dropped names and adds FR-005's words to it passes C1 with the record's example, `OTHER_SERVICE_KEY`. A variable such as `DATABASE_URL` would still reach the session.
- Response: fixed. C1 compares every variable name with the list and sets `DATABASE_URL`. C1 keeps this check, since the test it names compares every variable's name.

### TR-015 · MINOR · fixed

- About: O11, C21 (FR-021, SC-003)
- Evidence: this gap was fixed in the first design's plan, and the new plan has it again. test-plan.md § Cases C21 changes `test_a_killed_runner_leaves_no_program_and_no_raw_file` and doesn't name the steps where the runner is killed. That test has seven today, and three of them (`clean`, `verify`, and `partial copy`) belong to code that plan.md § Part 1 deletes. spec.md User Story 4 says "Kill the runner at each step", and SC-003 asks for "30 kills at random moments". Only T121 in tasks.md has the 30 kills, and no case or completion criterion does.
- Why it matters: the new steps, such as writing the record, could be left out, and a reader of the plan couldn't tell.
- Response: fixed. C21 names its five steps, with one while the record is written, and completion criterion 5 has the 30 kills.

### TR-016 · MINOR · fixed

- About: the first design's plan, O10, C28
- Evidence: test-plan.md § Cases C28 shows "O20, O10", and the O10 row in § Obligations lists only "C12, C13, C41".
- Why it matters: a reader who checks O10 by its row misses the case for a killed runner.
- Response: fixed. O10 lists C28. The plan of 2026-12-31 replaced this case.

### TR-017 · BLOCKER · fixed

- About: the first design's plan, O31, C50, § Escalations (I2, FR-004)
- Evidence: plan.md § Risks 3 says "Claude Code shortens very long output itself. If its cut falls inside a secret, the piece that's left isn't found." test-plan.md § Escalations says "None", and O31 covers only a place "where the runner or `strace` shortens text". No obligation, case, or named person covers the risk. The record's I2 has to catch "a known secret in any saved file", and what it accepts, I11, is a secret that "the agent split". plan.md also says that "only the session's short-lived Claude token could be cut this way". However, I12 covers an agent that opens the maintainer's own login files by full path, so a refresh token or a GitHub login could be cut too. A second cut has the same result: `add_event` in `live_scenarios/_attempt.py` saves the last transcript line of a session that was ended partway "so a line that was cut off stays cut off". An earlier fix caused part of this. The risk was added to plan.md with the fix for PR-001, and the test plan didn't take it up. The cut transcript line was there before.
- Why it matters: every case can pass while most of a live login is pushed with no marker and no message. An agent wrote this limit into the plan, and only a person can accept it.
- Response: fixed by the line "E1 answered: maintainer" in the plan's Open clarifications, which names this finding and says to remove truncated credentials of 16 or more characters. O33 states that outcome. C55 cuts each login at the start, the middle, and the end, and stops the transcript's last line inside a token. C56 tests 16 and 15 characters, and C57 covers Git history, the second search, and a recommendation.
- Decides: maintainer The plan of 2026-12-31 replaced this case.

### TR-018 · MAJOR · fixed

- About: the first design's plan, O5, C7 (FR-005)
- Evidence: test-plan.md § Cases C7 says "the stand-in session renews the login file, both values are removed", and doesn't say what the values look like. The runner's own Claude pattern and gitleaks remove a token in a usual format without knowing its value. C44 rules that out for its four values, but it doesn't renew a login. No earlier fix caused this. TR-005 named the same gap in C3 to C5, C8, and C38, and missed C7.
- Why it matters: a runner that reads the logins only once, before the first session, passes C7 with a token in Claude's usual format. A renewed login in any other format would then be saved, and O5 is the only obligation for the second read.
- Response: fixed. C7 now says that neither gitleaks nor the Claude pattern knows either value, and expects both markers in the stored attempt. The plan of 2026-12-31 replaced this case.

### TR-019 · MAJOR · fixed

- About: the first design's plan, O30, C44 (I12, FR-005)
- Evidence: test-plan.md § Cases C44 covers the access token, the refresh token, one `oauth_token` in `hosts.yml`, and what `gh auth token` prints. research.md R8 goes further: "Every text value whose field name has one of FR-005's words is a secret, which covers logins that Claude Code keeps for other services", and "each `oauth_token` in `hosts.yml`". The record accepts I12 because "the runner treats the logins in the files it knows as known secrets". No earlier fix caused this. It's what remains of TR-004 after its fix.
- Why it matters: code that reads only the two named Claude fields and the first GitHub account passes. If an agent then prints either file, the maintainer's login for another service or a second account is pushed.
- Response: fixed. C44 now has a login for another service in Claude's login file and a second account in `hosts.yml`, each with a value that neither search knows. The plan of 2026-12-31 replaced this case.

### TR-020 · MAJOR · fixed

- About: the first design's plan, O4, C3, C6 (I3)
- Evidence: test-plan.md § Cases C6 removes "a sample of common token formats" and doesn't say where they are, and C3 says only "an archive". The record's example for I3 is `git remote add x https://user:<token>@host/repo`, which writes the token to `.git/config` inside the saved archive. design.md § Scanner coverage says that the pass also reads "Git's own text files, such as `config` and the logs". No case puts a secret there. No earlier fix caused this. The first review missed it.
- Why it matters: the pass handles a Git folder separately, by its objects and refs. If it leaves out `config`, C3 passes with a secret in an ordinary file of the archive, and C9 passes with one in an object. The record's own example would be pushed.
- Response: fixed. C6 puts a token in the address of a `git remote add` and finds its marker in the stored archive's `.git/config`. The plan of 2026-12-31 replaced this case.

### TR-021 · MAJOR · fixed

- About: the first design's plan, O12, C15, C53 (FR-011, I4)
- Evidence: test-plan.md § Cases C15 covers "an unknown compressed format and a damaged Git object", and C53 covers a repository after `git gc`. Neither has a file under `objects/` that `git cat-file` doesn't list. research.md R5 says that "a leftover such as `tmp_obj_*` is decompressed and searched, or keeps the attempt from being stored". An earlier fix caused part of this. The fix for PR-007 added a list of files that plan.md § Part 2 "expects" under `objects/`, including `.keep` files and "what's in `info/`", and only "anything else" gets searched. The missing case for a leftover was there before.
- Why it matters: Git leaves such a file when a commit is ended partway, and it's compressed, so a search of its bytes finds nothing. Code that skips it passes every case and pushes the secret. The new list makes that easier to do by accident, and it could also let a secret in a `.keep` or `info/` file through.
- Response: fixed by C54, which has a secret in a compressed `tmp_obj_*` file, a pack's `.keep` file, and `objects/info/`. plan.md § Part 2 now searches every other file under `objects/` instead of a list of expected ones. The plan of 2026-12-31 replaced this case.

### TR-022 · MAJOR · fixed

- About: the first design's plan, O2, C2 (FR-002)
- Evidence: test-plan.md § Cases C2 checks that "a session's home starts empty" and that "a second session doesn't see a file the first one left there". plan.md § Part 4 also says "The messages of one session share it, since `--resume` reads the transcript there", and no case checks that. An earlier fix caused this. The fix for PR-008 replaced the attempt's one home folder with `homes/<n>/`. Scenarios 10 and 11 send two messages in one session.
- Why it matters: code that makes a new home for each message passes C2, and the stand-in `claude` doesn't need the transcript. In a paid run, `--resume` would fail on the second message in both scenarios. C32 shows it only if the first paid run uses one of them.
- Response: fixed. C2 now finds what a session's first message left in its home on the second message. C1 keeps this check, since the test it names sends two messages in one session.

### TR-023 · MINOR · fixed

- About: O11, O12, C23 (FR-021, P2)
- Evidence: this gap was fixed in the first design's plan, and the new plan has it again. contracts/cli.md § Problems that stop a run has the row "`strace` or `pkill` is missing", and the cleanup after a kill still uses `pkill`. test-plan.md § Cases C23 covers only "the login tests" and "the plan's lines", so no case runs without either program. The test exists today as `test_a_missing_program_stops_the_run_and_says_how_to_install_it`, with `gitleaks` as its other value.
- Why it matters: the cleanup runs after the runner is gone, so nobody sees its error. If this test is dropped with the gitleaks tests, a killed run's session could go on with a live login.
- Response: fixed by C37, which keeps the test's `pkill` value and replaces `gitleaks` with `strace`.

### TR-024 · MINOR · fixed

- About: the first design's plan, O32, C51 (FR-010, FR-013)
- Evidence: test-plan.md § Cases C51 covers three of the four rows in plan.md's table of failures while the sessions run. The first row, `not set up`, has no case. C51 also doesn't check the cost, which plan.md gives as "the total of the sessions that reported one, or unknown if a session that started didn't". An earlier fix caused this. The table and the cost rule came with the fix for PR-002.
- Why it matters: today, `run` prints the error's text when a setup fails, which FR-013 no longer allows. An attempt that breaks after a paid session could also be recorded as costing nothing.
- Response: fixed. C51 covers a first session that can't be set up, and checks the cost when the second session can't be set up and when the watcher can't save a file. The plan of 2026-12-31 replaced this case.

### TR-025 · MINOR · fixed

- About: the first design's plan, O14, C34
- Evidence: test-plan.md § Cases C34 shows "O26, O14", and the O14 row in § Obligations lists only C17. An earlier fix caused this. C34 got O14 with the fix for TR-013.
- Why it matters: a reader who checks O14 by its row misses the case for a login file's text.
- Response: fixed. O14 lists C34. TR-027 reports a one-way reference that the same edit left. The plan of 2026-12-31 replaced this case.

### TR-026 · BLOCKER · fixed

- About: the first design's plan, O3, C4, P1 (I2, AC2, FR-004)
- Evidence: test-plan.md § Cases C4 says "each form of a known secret is removed, with base64 at all three alignments", and doesn't cover base64 with line breaks in it. The record's own example for I2, under Must keep catching, is `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`. That command starts a new line after every 76 characters, so any value over 57 bytes comes out on two lines or more. In a trial with a made-up 108-character token in Claude's format, it printed lines of 76 and 72 characters. None of the plain, hexadecimal, or base64 forms in data-model.md was in that output, either as text or as the text inside a transcript's JSON string. The same token encoded on one line was found. The piece rule in plan.md § Part 1 found nothing either, since it looks for pieces "as they appear in the login". The two lines together decode to the whole token. No other case makes up for this: C39 says only "written in base64", and research.md § R8 and data-model.md never mention line breaks. No earlier fix caused this. Both earlier testing reviews missed it.
- Why it matters: C4 passes with a short secret or with base64 on one line, while the threat model's own example isn't caught. The agent prints the login with an ordinary command, and the login is pushed to the state repository in a form anyone who can read it can decode. The runner's Claude pattern also reads decoded base64, but it can't be relied on here. Each line decodes by itself to about half the token, and a pattern that finds the first half still leaves the second one.
- Response: fixed by C58, which runs the record's own command on a 108-character login that neither gitleaks nor the Claude pattern knows, checks that the output has two lines, and expects a stored attempt with the markers and no encoded line left. It covers `xxd -p` line lengths too. plan.md § Part 1 item 2 now finds an encoded form across line breaks, and O3 states that outcome. In this review's trial, a search for unbroken forms only fails C58. The rule in plan.md found a made-up login in all 1,452 outputs tried: `base64` and `xxd -p`, with 0 to 120 characters before the login, and with six kinds of line break. TR-028 reports a narrower gap. The plan of 2026-12-31 replaced this case.

### TR-027 · MINOR · fixed

- About: the first design's plan, O14, C16 (FR-013)
- Evidence: test-plan.md § Obligations O14 lists "C16, C17, C34, C51", and the C16 row in § Cases shows only "O13". The fix for TR-025 caused this. It added C16 to O14's row and left C16's row as it was.
- Why it matters: a reader who checks C16 by its row doesn't see that it also has to show FR-013's rule about messages.
- Response: fixed. The plan of 2026-12-31 replaced both rows, and every obligation and case in it now names the other.

### TR-028 · MAJOR · fixed

- About: the first design's plan, O3, C58, P1 (I2, AC2, FR-004)
- Evidence: test-plan.md § Cases C58 runs "the threat model's own example for I2", `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`, and splits the hexadecimal form "every 60 characters, as `xxd -p` does". The login is therefore the first thing encoded each time, so only one of the three base64 alignments has a line break in it, and every break comes at a fixed distance from the login's start. The breaks are newlines, plain or escaped by JSON. C4 covers all three alignments, but doesn't say that any has a line break. plan.md § Part 1 item 2 promises more: "A base64 or hexadecimal form is also found when line breaks split it", and "A line break is a newline, a carriage return, or either one as JSON escapes it". This review wrote three wrong searches that each pass C58 and the alignment part of C4, and ran them on the same 1,452 outputs. One wraps each form from its own first character and missed 1,436. One allows breaks at a single base64 alignment and missed 480, which is 80 of the 121 starting positions for each kind of line break. One knows only newlines and missed all 726 outputs that have a carriage return. The fix for TR-026 left this gap.
- Why it matters: a session that runs `env | base64`, or encodes a login file, puts other text before the login. With either of the first two searches, every planned case passes while the whole encoded login is pushed with no marker. This is MAJOR and not BLOCKER because C58 shows the behavior for the record's example, and plan.md states the full rule, so code that follows the plan is right.
- Response: fixed. The plan of 2026-12-31 has no O3 or C58 of this kind, since nothing searches for a login. Evidence stays on the machine unchanged, and C2 checks that a secret in it isn't in a place that syncs.

### TR-029 · BLOCKER · fixed

- About: O11, C22 (FR-022, User Story 4)
- Evidence: test-plan.md § Cases C22 keeps `test_a_killed_run_says_that_its_attempt_started` and says "it passes today". That test kills nothing. It finishes a run, deletes the attempt's folder, and expects "it started, and its evidence wasn't saved" and "Total cost: at least $0.00, with 1 unknown". In the new design, that's a run whose evidence the maintainer deleted, and C17 expects the recorded result for it. The record also has the attempt's cost. FR-021 says that a killed run's evidence stays, so its folder is there.
- Why it matters: C22 and C17 expect opposite things from the same files, so no code passes both. Nothing shows what a report says after a real kill, where the record has a start and no end and the folder is incomplete. A report could then judge the incomplete evidence, or say that the attempt never started.
- Response: fixed. C22 is a new case that reports on the runs C21 killed, and C17 covers deleted evidence. TR-042 reports a narrower gap: C22 also expects this for a run that's killed after its attempt ended.

### TR-030 · BLOCKER · fixed

- About: O9, C16, C17, C18 (AC6, FR-016, User Story 3)
- Evidence: User Story 3 says that with the evidence here, "each result reads as checked again", and scenario-results-from-evidence.md says this means "today's checks gave this result". plan.md § Part 5 adds that a report "saves nothing unless the command is `recheck`". test-plan.md § Cases has no case that reports on whole evidence. C16 compares results and not labels, C17 has no evidence, C18 has changed evidence, and C20 runs a recheck. Today, `_report` in `live_scenarios/_cli.py` prints the saved results and runs no check.
- Why it matters: code that keeps today's report and adds the label "checked again here" passes every case. An old result would then read as confirmed by the current checks, which is what the label exists to prevent.
- Response: fixed by C26, which changes a check after a run and expects the new result, its label, and no change to a saved file.

### TR-031 · BLOCKER · fixed

- About: O9, O10, C9, C17, C19 (L1, AC6)
- Evidence: The threat model must let through L1, "A result on a machine without the evidence". plan.md § Part 4, item 5 says that `report` and `compare` "look for a run here first, and then in the clone's files". test-plan.md § Cases C17 deletes the evidence on the machine that ran it, so `record.json` is still in the private folder. C9 is the only case that reads a record from the private repository, and it expects a refusal. Today, `_saved_run` in `live_scenarios/_cli.py` says "no run is called" when a run has no `run.json` here.
- Why it matters: code that never reads a record from the clone passes every case, if C9 calls the reader directly. A second machine could then show and compare nothing, which is the reason the record syncs.
- Response: fixed by C27, which has a good record in the clone and nothing in the private folder, and uses it in a report and a comparison. C17 deletes the evidence the way the README says, so `run.json` stays there.

### TR-032 · BLOCKER · fixed

- About: O6, C10, C13, C15 (FR-014)
- Evidence: FR-014 says that "A later run or recheck MUST send what's missing". test-plan.md § Cases C10 sends the same record twice, C13 sends one that was never sent, and C15 expects a copy to stay. No case sends a record that changed after it was sent. `_publish.py` asks `may_replace` only when the remote has a different copy, so C10 and C13 never reach it, and C15 passes if it always answers no.
- Why it matters: code that never updates a copy passes every case. Every recheck after the first send would then stay on the machine. scenario-results-from-evidence.md needs those rechecks sent, because two machines compare runs by checking each one again and sending its record.
- Response: fixed by C31, which sends a run, checks it again with a changed check, and expects both results in the private repository. C15 has all three kinds of copy that stay.

### TR-033 · BLOCKER · fixed

- About: O5, O9, O11 (spec.md § Edge Cases, FR-009)
- Evidence: data-model.md § Why an attempt has no full evidence lists `not set up`, `broke off`, and `not written`, and says that such an attempt "doesn't count, because a check could read missing evidence as something the agent didn't do. The files that were saved stay". spec.md lists "A full disk while evidence or the record is being written". test-plan.md § Obligations and § Cases have none of these. The existing tests for them, such as `test_an_attempt_that_lost_evidence_is_not_stored`, expect the first design's result, where the attempt's folder is gone.
- Why it matters: the incomplete evidence now stays where a report or a recheck can judge it. Code that does so passes every case and can record a false pass or a false failure. A full disk could also leave a paid attempt with no reason and no cost.
- Response: fixed by O15, with C32 for the three reasons and C33 for a full disk while the record is written.

### TR-034 · MAJOR · fixed

- About: O4, C8 (AC3, FR-009)
- Evidence: AC3 says that the record keeps only a reason and the cost, "and the runner says so. Verified by a test that makes the check fail partway". O4 repeats that "the runner names the field and not the value". test-plan.md § Cases C8 checks only what the record keeps, at unit level. contracts/cli.md gives the line to print, and data-model.md says that this machine can still report on such an attempt.
- Why it matters: a runner that drops an attempt's results without a word, or prints the value, passes C8. So does one that loses the attempt's cost or the other attempts' results when the failure comes partway through a run.
- Response: fixed by C29, which has a bad field in the second of three attempts and expects the contract's line. TR-043 reports a narrower gap: nothing reads that record back.

### TR-035 · MAJOR · fixed

- About: O2, C2 (AC2, I5, SC-001)
- Evidence: The threat model's example for I5 is `{"evidence": "<token>"}`, which is a check's quoted evidence. test-plan.md § Cases C2 lists seven places and a note, and no check in it quotes the session. data-model.md keeps "a check's quoted evidence" out of the record, and today's saved steps hold it beside the result. C2 also searches the private repository and doesn't say that the record arrived there.
- Why it matters: a check's quote is the shortest way for session text to reach the record, because the record is built from the check's result. If the sync refused the test's repository, the search there would also pass with nothing sent.
- Response: fixed. In C2, one check quotes the secret and another breaks with it, and the run's `record.json` has to be in the private repository.

### TR-036 · MAJOR · fixed

- About: O2, C2 (FR-010)
- Evidence: FR-010 says that the runner "MUST write nothing in the state folder", and O2 names it as a source. test-plan.md § Cases C2 checks only that the made-up secret isn't there. Today, `results_root` in `live_scenarios/_cli.py` puts every run in that folder.
- Why it matters: a runner that still writes `run.json` or a copy of `record.json` there passes C2, since neither holds the secret. The state repository would then get the costs, which `measurements-stay-private.md` keeps out of it.
- Response: fixed. C2 expects the same files in the state folder as before the run.

### TR-037 · MAJOR · fixed

- About: O6, C11 (FR-012, I10)
- Evidence: FR-012 requires "every check that sync makes". test-plan.md § Cases C11 covers the paths, the remotes, and a remote that changed. It leaves out a repository that shares commits with one of the three, and a run started with Git's hook variables set, which plan.md § Part 4, item 1 names. The existing tests for both run the measurement command, so they don't reach the runner's call. plan.md § Source Code promises "one new test for the shared checks" in `tests/test_measure_sync.py`, and no case here is that test.
- Why it matters: a new function with its own shorter list of checks passes C11, and the measurement tests still pass unchanged. A local clone of the spec store, whose address shows nothing, would then get the records.
- Response: fixed. C11 has shared commits and one of Git's hook variables, and C30 is the promised test of the shared checks.

### TR-038 · MAJOR · fixed

- About: O10, C19 (FR-018, T2)
- Evidence: test-plan.md § Cases C19 runs `compare` with both sets of evidence, one, and none, "for runs that share a version of the checks and runs that don't. Only the last kind compares nothing". design.md § Recorded and checked again says that with both sets of evidence and "Any" checks, the runner "Runs today's checks on both, and compares the counts". It compares nothing only for "One or neither" with "No version in common".
- Why it matters: read as "runs that don't share a version", C19 expects a refusal with both sets of evidence, which contradicts design.md. Read as only the case with no evidence, it lets one set of evidence compare results from different checks, which is T2.
- Response: fixed. "What C19 expects" gives each combination its result, and the rows match design.md. TR-044 reports a narrower gap: no row says that one run also has a newer version.

### TR-039 · MAJOR · fixed

- About: O9, O10, C18, C19 (AC6, T1, User Story 3)
- Evidence: AC6 says that "A report and a comparison say whether each result was recorded or checked again", with "tests with the evidence present, missing, and changed". test-plan.md § Cases C19 has no changed evidence and names no label. C18 has changed evidence and only a report and a recheck, and it doesn't say that the recorded result still shows, which User Story 3 expects.
- Why it matters: a comparison that judges evidence without checking its digest passes both cases, so changed evidence would count as checked again. A comparison with no labels passes too.
- Response: fixed. C19's table has two rows with changed evidence and a label for each side, and C18 expects the recorded result beside its label.

### TR-040 · MAJOR · fixed

- About: O10, C19 (scenario-results-from-evidence.md)
- Evidence: scenario-results-from-evidence.md § When two results can be compared says that the starting repository, the prompt, the model, and the settings must match, and that otherwise the runner "says which one differs and doesn't compare them". test-plan.md § Cases C19 varies only the evidence and the version of the checks. Today, `differences` in `live_scenarios/_results.py` reads those values from the evidence, so this part has to be written again for a record. A record gives the model shown only as `same`, `other`, or `not shown`.
- Why it matters: a comparison from records that skips the setup check passes every case, and a changed model or prompt would look like a change in wfctl's instructions.
- Response: fixed by C28, which differs in each of the six values, and has a pair with `other` and a pair with `not shown`. TR-048 reports the one part of that rule that C28 leaves out.

### TR-041 · MAJOR · fixed

- About: O12, C23 (FR-020)
- Evidence: test-plan.md § Cases C23 says "kept: the login tests in `tests/test_live_scenarios_storing.py`" and names none. Several can't be kept as they are. `test_a_login_nobody_can_read_beforehand_starts_nothing` expects no session when the GitHub login file is damaged, and contracts/cli.md stops a run only for Claude's login file. `test_a_login_the_maintainer_set_has_no_known_end` expects the marker the search left, `test_a_login_nobody_can_read_afterwards_stops_the_run` expects the reason "search failed", and one value of `test_a_check_that_fails_partway_starts_no_later_attempt` breaks gitleaks.
- Why it matters: keeping the first test keeps code that reads the maintainer's GitHub login, which the design no longer needs. Dropping a whole test to remove one value could also lose the check before each later attempt.
- Response: fixed. "What happens to the login tests" says for each test whether it's kept, changed, or deleted, and which values go. TR-050 and TR-051 report two smaller gaps in that table.

### TR-042 · MAJOR · open

- About: O11, C21, C22 (FR-021, FR-022, User Story 4)
- Evidence: test-plan.md § Cases C21 kills the runner at five steps, and the last one is "the deletion". C22 expects "a report on each run that C21 killed" to say that "its cost is unknown, and that it isn't a pass". Today, `_keep` in `live_scenarios/_runner.py` deletes the attempt's temporary files only after the attempt is stored, and the test that C21 changes exempts that step for the same reason. plan.md § Part 3, item 6 writes the record "when it ends". data-model.md gives an attempt that ended the label "Checked again here", and "its cost is unknown" only to one that never ended. The fixes for TR-015 and TR-029 caused this together, since C22 now takes every step in C21.
- Why it matters: C22 expects the wrong result for a paid attempt that finished. Code that passes it would have to delete the files before it records the attempt, so a kill at that moment would lose the attempt's result and cost.
- Response: in C22, leave out the deletion step, and expect the recorded result and cost for that run. Say in C21 whether "while the record is written" means the write when the attempt ends.

### TR-043 · MAJOR · open

- About: O2, O4, C9, C29 (AC3, FR-009, FR-011)
- Evidence: test-plan.md § Cases C9 refuses "an attempt with only some of its ending fields", as data-model.md says: "The fields that are empty until an attempt ends are all empty or all filled. A reader refuses any other mix." C29 expects a `bad field` attempt to have only its "reason and cost", as FR-009 requires, and that's such a mix. C29 looks at the record and at a report "from the evidence", so no case reads this record or sends it. The changes made after the last review caused this. The rule about ending fields and C29 are both new.
- Why it matters: code whose reader refuses the runner's own record passes both cases. plan.md § Part 4, item 3 leaves out a run whose record is refused, so one bad field would keep the other attempts' results and costs from ever being sent. Without the evidence, a report couldn't show them either.
- Response: in C29, send the run and read its record without the evidence. Expect the reason and cost of the second attempt and the results of the other two. In C9, say that an attempt with a reason from data-model.md § Why an attempt has no full evidence isn't the mix it refuses.

### TR-044 · MAJOR · open

- About: O10, C19 (FR-018, T2)
- Evidence: test-plan.md § What C19 expects has rows where the runs "Share a version", and doesn't say that either run also has a newer version of the checks. plan.md § Part 5, item 3 says that `compare` "finds the newest version of the checks that both records have, and uses each check's history up to the last result that version gave". This is what remains of TR-038 after its fix.
- Why it matters: if both runs in the test have only one version, code that looks for a shared version and then compares each run's newest results passes. After a recheck of one run, it would compare results from two versions, which is T2.
- Response: in the rows that share a version, have one run checked again later with a newer version that gives a different result. Expect the shared version's result for both runs.

### TR-045 · MAJOR · open

- About: O10, C20 (FR-025)
- Evidence: FR-025 says that "a deleted or cut-off file of quotes changes no result". test-plan.md § Cases C20 covers only a deleted one: "With that failure's file in `steps/` deleted, it still counts". plan.md § Part 3, item 5 also says that nothing reads a step's file "that the record doesn't name", which a recheck that was cut off leaves behind, and no case has one. Today, `steps` in `live_scenarios/_attempt.py` skips a missing file and raises an error on a damaged one, and the attempt then reads as not run. FR-025 was added after the last review, and C20 took up only part of it.
- Why it matters: code that still reads the quotes with today's `steps` passes C20. A file that's cut off would then turn a recorded failure into "not run", and the digest wouldn't show it, since it leaves out `steps/`.
- Response: in C20, also cut off that file, and add a step's file that the record doesn't name. Expect the same result each time.

### TR-046 · MAJOR · open

- About: O16, C34 (FR-026)
- Evidence: FR-026 covers "A name the reader doesn't know", and data-model.md says that "A variant or check it doesn't know is the one exception" to refusing a record. test-plan.md § Cases C34 has only "a check this version doesn't know". C35 covers variants that are on the list. The fix for a plan review finding added FR-026, and C34 covers only half of it.
- Why it matters: code that refuses a whole record because of one unknown variant, or prints the variant's name, passes both cases. A run from a branch with a new variant couldn't be read or sent.
- Response: in C34, add a record with an unknown variant beside a known one. Expect the known one's result, no name in the output, and no pass for the unknown one.

### TR-047 · MAJOR · open

- About: O12, C36 (FR-023)
- Evidence: FR-023 says that "The plan MUST say where evidence goes, whether a record will be sent, and warn if `CLAUDE_CODE_OAUTH_TOKEN` is set". O12 repeats that "The plan says where evidence and records go". test-plan.md § Cases C36 checks "the plan's line for each kind of repository in `contracts/cli.md`", which is three of that table's five lines. The login table covers the warning. No case expects `Evidence stays on this machine, in <folder>`. The fix for TR-041 caused this. The old C23 covered the plan's lines, and the case that replaced it names only the ones about the repository.
- Why it matters: a plan that names the wrong folder, or none, passes every case. The maintainer agrees to a run from that plan, and the evidence can hold a credential.
- Response: in C36, also expect the evidence line, with the folder that a started run then uses.

### TR-048 · MAJOR · open

- About: O10, C28 (scenario-results-from-evidence.md)
- Evidence: scenario-results-from-evidence.md § When two results can be compared, item 4 says: "If only the Claude Code version differs, the runner compares them and prints a warning." test-plan.md § Cases C28 compares records and leaves this out, and so does plan.md § Part 5, item 4. The existing `test_another_claude_code_version_is_only_a_warning` has both runs' evidence, and today `compare` reads the version from there. No earlier fix caused this. The last review missed it when it reported TR-040.
- Why it matters: code that still reads the version from the evidence passes both tests. A comparison of two recorded runs would then say nothing about a different Claude Code version, although the record has it.
- Response: in C28, add two records that differ only in the Claude Code version. Expect a comparison with the warning.

### TR-049 · MINOR · open

- About: O17, C39 (FR-027)
- Evidence: data-model.md § Labels has a row for an attempt that never ended while the lock is held: "Still going". test-plan.md § Cases C39 covers a recheck and a send during a run, and no report. contracts/cli.md § Reports gives only `it started and never ended`. The fix for a plan review finding added the lock and this label without a case.
- Why it matters: a report during a run could say that the attempt never ended, and the maintainer could take a running session for a dead one.
- Response: in C39, add a report while the run holds its lock, and expect it to say that the attempt is still going.

### TR-050 · MINOR · open

- About: O12, C23 (FR-023, testing-policy.md)
- Evidence: test-plan.md § What happens to the login tests changes `test_a_login_the_maintainer_set_has_no_known_end` so that "the plan warns". Nothing in `live_scenarios/` prints that warning today, so it's new behavior. C23 has no `yes` under `Fails before`, and completion criterion 1 asks for a failure only where there is one. The fix for TR-041 caused this.
- Why it matters: the testing policy asks for a failing test before the code, and a reader of the plan would take this test for one that passes today.
- Response: give the warning its own case marked `yes`, or say in C23 that this one test has to fail first.

### TR-051 · MINOR · open

- About: O12, C23
- Evidence: test-plan.md § What happens to the login tests marks `test_no_live_scenario_test_can_find_a_real_login` and `test_a_live_scenario_test_cannot_reach_the_login_of_whoever_runs_it` as "Kept, moved from the deleted files". Both read the logins with `Known.read()` from `_secrets.py`, which plan.md § Part 1 deletes, so neither can be kept as it is. The fix for TR-041 caused this.
- Why it matters: these two tests keep a developer's real login away from the stand-in `claude`. Whoever moves them has to rewrite what they check, and the plan doesn't say what has to stay.
- Response: mark both as changed. Say that they still find no real login through the environment, the home folder, `session_token`, or `gh`.

## Disagreements

- data-model.md labels an attempt by its digest, and FR-009 leaves a `bad field` attempt only its reason and cost. C29 expects a report on that attempt from the evidence and gives no label. This review reads the digest as kept, since the runner computes it and it isn't a result.
- C40 allows `_storage.py` to import wfctl, as `docs/architecture/design/1245-checks-read-saved-attempts.md` says. That record is still proposed. plan.md says so too, and it doesn't affect a case.
- C25 stays open after the merge, since only a live run can show O14. spec.md says the same, so this isn't a finding.

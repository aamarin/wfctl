# Testing review: Live scenario results never save a secret

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 0a9fed290a34530400f8690a86922411c5ab90ea | test plan |
| design.md | 07bde76cbefa00084479006c91e01c41a1ac8ce0 | design |
| spec.md | 6f809f4aed4af5ad5a3a9606dc22017eb8b18992 | requirements |
| plan.md | 5941dce89e9574075f8634b716a2972441f4ddb1 | plan |
| research.md | 4f92feb46cc3866d0b41495c767f6e82d0ea00fe | research |
| data-model.md | a72bc92218543a7812053b1f840aa1d45bc9130a | data model |
| quickstart.md | eb8c08dc606502a8adb1c6ef07eb03300f49e4f2 | quickstart |
| contracts/cli.md | 4b880025a484ea92d41f45db4bde5b85a4d17710 | contract |
| contracts/scanner.md | 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6 | contract |
| agreed-scope.md | 46a9d5ae3f732c6a61482fe9062ca3afacf81e01 | agreed scope |
| docs/architecture/scenario-secrets-removed-first.md | 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495 | record |
| docs/architecture/scenario-results-kept-with-state.md | 83732571760678a0c170becda2e9be3ad8bcd755 | record |
| docs/architecture/design/1432-clean-finished-attempt.md | 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d | record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1432 | 46a9d5ae3f732c6a61482fe9062ca3afacf81e01 | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of f270a88f2f614a870cdc6c4e3faf01b9e4599ef8
- Context: fresh
- Rubric: the cross-references on every row, then requirement and risk coverage, expected outcomes, scenario selection, test levels, and failure families for O3 and C58 only. The maintainer limited this round to the fix for TR-026. Undoing that fix's edits in the planned part gives the last reviewed identity exactly, so nothing else in it changed, and the earlier review of every other part carries over

## Findings

### TR-001 · BLOCKER · fixed

- About: O20, C28 (I7, FR-019, SC-004)
- Evidence: test-plan.md § Cases C28 says "the session, the raw files, and the partial copy are all gone" and doesn't say that the stand-in session has a program of its own running. FR-019 says "its session MUST end". `_kill` in `live_scenarios/_runner.py` says that "Claude Code gives each shell command a group of its own", so a real session usually has one. plan.md only adds `--kill-on-exit` to `RECORDER`, which starts `strace` with `-DD`. In a trial on this machine with strace 6.8 and only `sleep` commands, `setpriv --pdeathsig KILL strace -DD -f --kill-on-exit` left `strace` and all 3 child programs running 3.5 seconds after `kill -9` on the parent. Only the first process ended. Without `-DD`, everything ended.
- Why it matters: a stand-in with no child program passes C28 while a real session's commands keep running after the runner dies. They keep the login in their environment and can go on writing files.
- Response: fixed in the test plan. C28's stand-in session now has a background command and one started with `setsid`, and the case finds that every program it started, `strace`, the raw files, and the partial copy are gone. plan.md's Part 5 no longer relies on `setpriv`.

### TR-002 · BLOCKER · fixed

- About: O9, O10, C11, C12, C28 (I6, T1, FR-009)
- Evidence: test-plan.md § Cases C11 commits the state folder "every 50 ms during a session", and C12 looks at the state folder after the failure: "the state folder has only `run.json`". FR-009 says that nothing a session produced may be written there "before it opens the clean copy from the start and searches it again". spec.md's User Story 3 and design.md's AC3 test both break the search and kill the runner "while another process watches" the folder, and the plan leaves the watcher out of C12 and C28.
- Why it matters: code that copies the attempt to `.partial`, searches it there, and deletes it on a failure passes every case. A sync in that moment would push unsearched files, and Git history keeps them.
- Response: fixed. C11's committing process runs until the attempt ends, and C12 and C28 use it too. C12 also looks at the state folder while the last gitleaks call is paused.

### TR-003 · BLOCKER · fixed

- About: O10 (FR-009, FR-010, AC3)
- Evidence: test-plan.md § Cases has no case where the second search works and finds a secret. C12 covers only a search that fails, "in the last pass". data-model.md lists the reason `secret left`, "The second search found a secret in the clean copy", and research R3 relies on it: "the second search finds something and the attempt isn't stored". design.md keeps the second search for "a removal that missed a place".
- Why it matters: a second search that ignores what it finds passes every case, so the last check before an automatic push could do nothing.
- Response: fixed by C46, which makes the removal skip a file three ways and expects that nothing is stored, with the reason `secret left`.

### TR-004 · BLOCKER · fixed

- About: O3, O5, C3, C7, C34 (FR-005)
- Evidence: test-plan.md § Cases C7 says "the stand-in session renews the login file, and both values are removed", and C34 says "a login file". No case names the GitHub login or the refresh token as the secret that has to be removed. FR-005 lists "the Claude login and its refresh token, the GitHub login, and each variable". research R8 reads the GitHub login from `hosts.yml` and from `gh auth token`, and counts a `hosts.yml` that names a user with no token anywhere as unreadable.
- Why it matters: code that never reads the GitHub login passes every case. A test that uses a token in GitHub's usual format wouldn't show it either, since gitleaks finds that format by itself. The record accepts I12 only because the runner treats those logins as known secrets.
- Response: fixed by O30 and C44, which use one unrecognizable value for each of the four sources. C34 now covers both login files and the `hosts.yml` with no token. TR-019 reports a narrower gap.

### TR-005 · MAJOR · fixed

- About: O3, O6, C3, C4, C5, C8, C38 (I2, I5, FR-006)
- Evidence: test-plan.md § Cases C8 says "`gitleaks:allow` and a `.gitleaks.toml` hide nothing", and C38 says that each setting "hide[s] nothing". Neither says which kind of secret it uses. Only C39 does: "a token that only gitleaks knows". Those settings affect gitleaks alone, and the runner's own search removes a known secret whatever they say. The same gap runs the other way in C3, C4, and C5, where gitleaks can remove a token that the known-value search missed.
- Why it matters: with a known secret, C8 and C38 pass even if `--ignore-gitleaks-allow`, `--config`, and the empty folder are all missing. With a common token format, C3 to C5 pass with a broken known-value search.
- Response: fixed. C3, C4, C5, C8, and C38 each name the kind of secret, and C4 and C8 check that the other search misses it. TR-018 reports the same gap in C7, which this finding didn't name.

### TR-006 · MAJOR · fixed

- About: O3, C3 to C8, C39 (AC2, FR-004, SC-001)
- Evidence: test-plan.md § Cases C3 lists eight places and says that the secret "is in no stored file". AC2 and FR-004 cover "every file an attempt saves". C3 leaves out `calls.jsonl`, which saves the arguments and input text of each `gh` and `wfctl` call, the refused commands in `outcome.json`, `refused-save.tar.gz`, and the evidence a check quotes in `steps/`. It also doesn't say that the attempt was stored. User Story 1 expects that "the token is in no stored file, and its marker is", and its test opens "every stored file, archive, and Git object".
- Why it matters: a runner that refuses to store any attempt with a secret passes C3 to C8 and C39. So does a leak in a place C3 doesn't list, or one inside a compressed file that the test searched without opening.
- Response: fixed. C3 lists the four places, expects a stored attempt with the marker in each place, and opens archives with its own code. C5 to C7 and C44 expect the stored marker too.

### TR-007 · MAJOR · fixed

- About: O3, C4 (I2, FR-004)
- Evidence: test-plan.md § Cases C4 says "each form of a known secret is removed" and doesn't say what the value looks like. data-model.md lists JSON-escaped, `strace`-escaped, and URL-encoded forms. For a value with only letters, digits, `-`, and `_`, which is what most tokens look like, those three forms are the same text as the plain one.
- Why it matters: with an ordinary token, C4 passes when none of those three forms is searched, and a password with a quote or a `/` in it would be saved.
- Response: fixed. C4 now uses a value with all five kinds of characters and checks that each form differs from the plain one.

### TR-008 · MAJOR · fixed

- About: O3, O25 (FR-004, I15)
- Evidence: test-plan.md § Obligations O3 and O25 say nothing about length. FR-004 covers "every known secret of 8 characters or more", and the record accepts only one "shorter than 8 characters".
- Why it matters: a limit set too high, such as 20, passes every case and saves a 12-character password.
- Response: fixed by C45.

### TR-009 · MAJOR · fixed

- About: O10, C12, C26 (T1, FR-010)
- Evidence: test-plan.md § Cases C12 says "the search fails on its first file, on a middle one, and in the last pass", but research R1 makes one gitleaks call for each pass, so there's no first or middle file. It also doesn't say how the search fails. contracts/scanner.md counts "any other exit code, no list, or no answer in time" as unfinished. Only C26 has a gitleaks that "exits 0 without searching", and it covers the test before a run, not the search of an attempt.
- Why it matters: a search that reads an empty or cut-off answer as "nothing found" passes C12 if the test uses only a failing exit code. That's the threat T1 names, `pkill gitleaks`.
- Response: fixed. C12 breaks the first call and the last one in the three ways, and C41 covers a call that never answers.

### TR-010 · MAJOR · fixed

- About: O10, O11, C9, C12, C14, C30 (AC3, FR-010)
- Evidence: test-plan.md § Obligations O10 says "and the runner says so", and O11 says that the record "keeps a reason from the fixed list". In § Cases, C12 checks only the state folder, C14 checks only the cost, and C30 covers only a killed run. AC3 requires that "the runner says so", and data-model.md gives five reasons and what a report says for an attempt that wasn't stored.
- Why it matters: a runner that discards a paid attempt without a word, or whose report says that it never started, passes every case.
- Response: fixed. C9, C12, C13, and C46 check the reason and the printed line, C48 checks the reason, and C30 covers the report of an attempt that wasn't stored.

### TR-011 · MAJOR · fixed

- About: O11, O12, O15, C14, C15, C18, C19 (FR-010, FR-011, FR-014, T2)
- Evidence: test-plan.md § Obligations gives O11, O12, and O15 the level "unit". O12's outcome is that a file "keeps the attempt from being stored", but C15 checks only that each one "count[s] as not verified". User Story 2 expects the check to read "review pending" when "the attempt is stored", and the 1432-clean-finished-attempt record asks for a test that "expects that nothing is stored".
- Why it matters: a runner that never compares the two looks, or saves the look at the clean copy as it is, passes C18 and C19 if they call the comparison directly. The false passes of T2 would then be stored.
- Response: fixed by C47, C48, and C49, which each run a whole attempt.

### TR-012 · MAJOR · fixed

- About: O18, C24 (I9, FR-017)
- Evidence: test-plan.md § Cases C24 says "one public address of two" and doesn't say where the second one is. The record's example is `git remote set-url --add --push origin <public repository>`, which gives one remote two push addresses. research R11 also reads addresses written directly in `remote.pushDefault`, `branch.<name>.pushRemote`, and `branch.<name>.remote`, and no case has one.
- Why it matters: with two remotes, C24 passes even if the runner reads only the first push address of each. An address in one of those three settings could be public and never checked.
- Response: fixed. C24 puts the public address second on one remote and uses each of the three settings.

### TR-013 · MAJOR · fixed

- About: O14, C16, C17 (I10, FR-013)
- Evidence: test-plan.md § Cases C17 checks "all output of a stored run and of one that failed with an error quoting a secret". C16 says only that a note "is refused". O14 says that "no runner output holds a secret's value", and contracts/cli.md also prints a message for a refused note and for a login file that can't be read.
- Why it matters: a refusal that repeats the note, or an error that quotes the damaged login file, prints the secret into the session that ran the command, and every case passes.
- Response: fixed. C16 and C34 both check that the output leaves the value out.

### TR-014 · MAJOR · fixed

- About: O1, C1 (AC1, FR-001, I1)
- Evidence: test-plan.md § Cases C1 says "a session gets each listed variable and not an unlisted one". FR-001 says that a session gets "only the variables on the runner's list".
- Why it matters: code that keeps today's list of dropped names and adds FR-005's words to it passes C1 with the record's example, `OTHER_SERVICE_KEY`. A variable such as `DATABASE_URL` would still reach the session.
- Response: fixed. C1 compares every variable name with the list and sets `DATABASE_URL`.

### TR-015 · MINOR · fixed

- About: O20, C28 (SC-004)
- Evidence: test-plan.md § Cases C28 kills the runner "at each step of an attempt", and § Assumptions says that it uses "named steps", but the plan never names them. SC-004 asks for "30 kills at random moments".
- Why it matters: the test could leave out the steps where raw files or `.partial` exist, and nobody reading the plan could tell.
- Response: fixed. C28 names the six steps.

### TR-016 · MINOR · fixed

- About: O10, C28
- Evidence: test-plan.md § Cases C28 shows "O20, O10", and the O10 row in § Obligations lists only "C12, C13, C41".
- Why it matters: a reader who checks O10 by its row misses the case for a killed runner.
- Response: fixed. O10 lists C28.

### TR-017 · BLOCKER · fixed

- About: O31, C50, § Escalations (I2, FR-004)
- Evidence: plan.md § Risks 3 says "Claude Code shortens very long output itself. If its cut falls inside a secret, the piece that's left isn't found." test-plan.md § Escalations says "None", and O31 covers only a place "where the runner or `strace` shortens text". No obligation, case, or named person covers the risk. The record's I2 has to catch "a known secret in any saved file", and what it accepts, I11, is a secret that "the agent split". plan.md also says that "only the session's short-lived Claude token could be cut this way". However, I12 covers an agent that opens the maintainer's own login files by full path, so a refresh token or a GitHub login could be cut too. A second cut has the same result: `add_event` in `live_scenarios/_attempt.py` saves the last transcript line of a session that was ended partway "so a line that was cut off stays cut off". An earlier fix caused part of this. The risk was added to plan.md with the fix for PR-001, and the test plan didn't take it up. The cut transcript line was there before.
- Why it matters: every case can pass while most of a live login is pushed with no marker and no message. An agent wrote this limit into the plan, and only a person can accept it.
- Response: fixed by the line "E1 answered: maintainer" in the plan's Open clarifications, which names this finding and says to remove truncated credentials of 16 or more characters. O33 states that outcome. C55 cuts each login at the start, the middle, and the end, and stops the transcript's last line inside a token. C56 tests 16 and 15 characters, and C57 covers Git history, the second search, and a recommendation.
- Decides: maintainer

### TR-018 · MAJOR · fixed

- About: O5, C7 (FR-005)
- Evidence: test-plan.md § Cases C7 says "the stand-in session renews the login file, both values are removed", and doesn't say what the values look like. The runner's own Claude pattern and gitleaks remove a token in a usual format without knowing its value. C44 rules that out for its four values, but it doesn't renew a login. No earlier fix caused this. TR-005 named the same gap in C3 to C5, C8, and C38, and missed C7.
- Why it matters: a runner that reads the logins only once, before the first session, passes C7 with a token in Claude's usual format. A renewed login in any other format would then be saved, and O5 is the only obligation for the second read.
- Response: fixed. C7 now says that neither gitleaks nor the Claude pattern knows either value, and expects both markers in the stored attempt.

### TR-019 · MAJOR · fixed

- About: O30, C44 (I12, FR-005)
- Evidence: test-plan.md § Cases C44 covers the access token, the refresh token, one `oauth_token` in `hosts.yml`, and what `gh auth token` prints. research.md R8 goes further: "Every text value whose field name has one of FR-005's words is a secret, which covers logins that Claude Code keeps for other services", and "each `oauth_token` in `hosts.yml`". The record accepts I12 because "the runner treats the logins in the files it knows as known secrets". No earlier fix caused this. It's what remains of TR-004 after its fix.
- Why it matters: code that reads only the two named Claude fields and the first GitHub account passes. If an agent then prints either file, the maintainer's login for another service or a second account is pushed.
- Response: fixed. C44 now has a login for another service in Claude's login file and a second account in `hosts.yml`, each with a value that neither search knows.

### TR-020 · MAJOR · fixed

- About: O4, C3, C6 (I3)
- Evidence: test-plan.md § Cases C6 removes "a sample of common token formats" and doesn't say where they are, and C3 says only "an archive". The record's example for I3 is `git remote add x https://user:<token>@host/repo`, which writes the token to `.git/config` inside the saved archive. design.md § Scanner coverage says that the pass also reads "Git's own text files, such as `config` and the logs". No case puts a secret there. No earlier fix caused this. The first review missed it.
- Why it matters: the pass handles a Git folder separately, by its objects and refs. If it leaves out `config`, C3 passes with a secret in an ordinary file of the archive, and C9 passes with one in an object. The record's own example would be pushed.
- Response: fixed. C6 puts a token in the address of a `git remote add` and finds its marker in the stored archive's `.git/config`.

### TR-021 · MAJOR · fixed

- About: O12, C15, C53 (FR-011, I4)
- Evidence: test-plan.md § Cases C15 covers "an unknown compressed format and a damaged Git object", and C53 covers a repository after `git gc`. Neither has a file under `objects/` that `git cat-file` doesn't list. research.md R5 says that "a leftover such as `tmp_obj_*` is decompressed and searched, or keeps the attempt from being stored". An earlier fix caused part of this. The fix for PR-007 added a list of files that plan.md § Part 2 "expects" under `objects/`, including `.keep` files and "what's in `info/`", and only "anything else" gets searched. The missing case for a leftover was there before.
- Why it matters: Git leaves such a file when a commit is ended partway, and it's compressed, so a search of its bytes finds nothing. Code that skips it passes every case and pushes the secret. The new list makes that easier to do by accident, and it could also let a secret in a `.keep` or `info/` file through.
- Response: fixed by C54, which has a secret in a compressed `tmp_obj_*` file, a pack's `.keep` file, and `objects/info/`. plan.md § Part 2 now searches every other file under `objects/` instead of a list of expected ones.

### TR-022 · MAJOR · fixed

- About: O2, C2 (FR-002)
- Evidence: test-plan.md § Cases C2 checks that "a session's home starts empty" and that "a second session doesn't see a file the first one left there". plan.md § Part 4 also says "The messages of one session share it, since `--resume` reads the transcript there", and no case checks that. An earlier fix caused this. The fix for PR-008 replaced the attempt's one home folder with `homes/<n>/`. Scenarios 10 and 11 send two messages in one session.
- Why it matters: code that makes a new home for each message passes C2, and the stand-in `claude` doesn't need the transcript. In a paid run, `--resume` would fail on the second message in both scenarios. C32 shows it only if the first paid run uses one of them.
- Response: fixed. C2 now finds what a session's first message left in its home on the second message.

### TR-023 · MINOR · fixed

- About: O19, C26 (FR-019, P2)
- Evidence: test-plan.md § Cases C26 stops a run for a gitleaks that's missing or broken. plan.md § What this replaces in the other planning files says that "the run needs `pkill`", and no case runs without it. An earlier fix caused this. The cleanup command uses `pkill` since the fix for TR-001 and PR-011.
- Why it matters: the cleanup runs after the runner is gone, so nobody sees its error. Without `pkill`, the files are deleted while the killed run's session goes on with a live login.
- Response: fixed. C26 includes a missing `pkill`.

### TR-024 · MINOR · fixed

- About: O32, C51 (FR-010, FR-013)
- Evidence: test-plan.md § Cases C51 covers three of the four rows in plan.md's table of failures while the sessions run. The first row, `not set up`, has no case. C51 also doesn't check the cost, which plan.md gives as "the total of the sessions that reported one, or unknown if a session that started didn't". An earlier fix caused this. The table and the cost rule came with the fix for PR-002.
- Why it matters: today, `run` prints the error's text when a setup fails, which FR-013 no longer allows. An attempt that breaks after a paid session could also be recorded as costing nothing.
- Response: fixed. C51 covers a first session that can't be set up, and checks the cost when the second session can't be set up and when the watcher can't save a file.

### TR-025 · MINOR · fixed

- About: O14, C34
- Evidence: test-plan.md § Cases C34 shows "O26, O14", and the O14 row in § Obligations lists only C17. An earlier fix caused this. C34 got O14 with the fix for TR-013.
- Why it matters: a reader who checks O14 by its row misses the case for a login file's text.
- Response: fixed. O14 lists C34. TR-027 reports a one-way reference that the same edit left.

### TR-026 · BLOCKER · fixed

- About: O3, C4, P1 (I2, AC2, FR-004)
- Evidence: test-plan.md § Cases C4 says "each form of a known secret is removed, with base64 at all three alignments", and doesn't cover base64 with line breaks in it. The record's own example for I2, under Must keep catching, is `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`. That command starts a new line after every 76 characters, so any value over 57 bytes comes out on two lines or more. In a trial with a made-up 108-character token in Claude's format, it printed lines of 76 and 72 characters. None of the plain, hexadecimal, or base64 forms in data-model.md was in that output, either as text or as the text inside a transcript's JSON string. The same token encoded on one line was found. The piece rule in plan.md § Part 1 found nothing either, since it looks for pieces "as they appear in the login". The two lines together decode to the whole token. No other case makes up for this: C39 says only "written in base64", and research.md § R8 and data-model.md never mention line breaks. No earlier fix caused this. Both earlier testing reviews missed it.
- Why it matters: C4 passes with a short secret or with base64 on one line, while the threat model's own example isn't caught. The agent prints the login with an ordinary command, and the login is pushed to the state repository in a form anyone who can read it can decode. The runner's Claude pattern also reads decoded base64, but it can't be relied on here. Each line decodes by itself to about half the token, and a pattern that finds the first half still leaves the second one.
- Response: fixed by C58, which runs the record's own command on a 108-character login that neither gitleaks nor the Claude pattern knows, checks that the output has two lines, and expects a stored attempt with the markers and no encoded line left. It covers `xxd -p` line lengths too. plan.md § Part 1 item 2 now finds an encoded form across line breaks, and O3 states that outcome. In this review's trial, a search for unbroken forms only fails C58. The rule in plan.md found a made-up login in all 1,452 outputs tried: `base64` and `xxd -p`, with 0 to 120 characters before the login, and with six kinds of line break. TR-028 reports a narrower gap.

### TR-027 · MINOR · open

- About: O14, C16 (FR-013)
- Evidence: test-plan.md § Obligations O14 lists "C16, C17, C34, C51", and the C16 row in § Cases shows only "O13". The fix for TR-025 caused this. It added C16 to O14's row and left C16's row as it was.
- Why it matters: a reader who checks C16 by its row doesn't see that it also has to show FR-013's rule about messages.
- Response: add O14 to what C16 shows.

### TR-028 · MAJOR · open

- About: O3, C58, P1 (I2, AC2, FR-004)
- Evidence: test-plan.md § Cases C58 runs "the threat model's own example for I2", `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`, and splits the hexadecimal form "every 60 characters, as `xxd -p` does". The login is therefore the first thing encoded each time, so only one of the three base64 alignments has a line break in it, and every break comes at a fixed distance from the login's start. The breaks are newlines, plain or escaped by JSON. C4 covers all three alignments, but doesn't say that any has a line break. plan.md § Part 1 item 2 promises more: "A base64 or hexadecimal form is also found when line breaks split it", and "A line break is a newline, a carriage return, or either one as JSON escapes it". This review wrote three wrong searches that each pass C58 and the alignment part of C4, and ran them on the same 1,452 outputs. One wraps each form from its own first character and missed 1,436. One allows breaks at a single base64 alignment and missed 480, which is 80 of the 121 starting positions for each kind of line break. One knows only newlines and missed all 726 outputs that have a carriage return. The fix for TR-026 left this gap.
- Why it matters: a session that runs `env | base64`, or encodes a login file, puts other text before the login. With either of the first two searches, every planned case passes while the whole encoded login is pushed with no marker. This is MAJOR and not BLOCKER because C58 shows the behavior for the record's example, and plan.md states the full rule, so code that follows the plan is right.
- Response: in C58, also encode the login with 1 and with 2 characters before it, in both `base64` and `xxd -p`, so that all three alignments have a line break and the breaks fall at other places in the login. Save one copy whose lines end in a carriage return and a newline, in the changed file and in the transcript. Expect the same result. The sources already state the outcome, so this needs no decision.

## Disagreements

- plan.md differs from research.md, data-model.md, contracts/, and design.md on the rows of its table § What this replaces in the other planning files. This review follows plan.md there and reports none of those differences.
- plan.md § Risks 3 says that an encoded piece of a login can stay. This review reads that as the limit of the rule the maintainer approved in E1, for text that was cut. TR-026 is different, since the whole login is there and nothing was cut.
- plan.md § Part 1 item 6 treats every value from Claude's login file as a login, and research.md § R8 picks those values by field name. If one of them is an ordinary web address, a common start such as `https://github.com` would be removed, or would keep an attempt from being stored. C56 tests ordinary text only in a listed variable. This review couldn't show that the login file holds such a value, and it didn't open the file, so this isn't a finding.
- plan.md § Part 1 item 2 says that the trial "changed none of the saved examples". This review got the same result on the 2,230 files in `tests/live_scenarios_examples`. That shows that allowing line breaks doesn't match ordinary text. It can't show more, since the trial's login is made up and in none of those files.
- The earlier trial's pattern for a line break also accepts a plain letter `r` or `n` with no backslash before it, which is looser than plan.md's text. This review used the stricter reading and still found every login, so the claim in plan.md holds.

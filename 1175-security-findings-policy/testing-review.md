# Testing review: Review reports stay local unless the project allows sync

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | fdea045d89eed0d340887d4a7f7a0e91922d1419 | test plan |
| design.md | ed651ffe515b051db835fca0187626ea2786430a | design |
| spec.md | 55c002c342d4b222ed05b62ae08bea1b96ad07fb | requirements |
| plan.md | 0dd59e1fba32608fb43730733e89864f341ec140 | implementation plan |
| research.md | 3ec6edce24b22e929941273e4fdd2e889d1be73f | research |
| data-model.md | 4c749365f741e957d0ef106538380d0fdce56aa6 | data model |
| quickstart.md | e33e0d3d3025c77c1cf5b7a80675757d7246d4d2 | manual check |
| contracts/cli.md | 3049fe341a38c660158b61558f4d9c1ea648277f | contract |
| docs/architecture/review-report-single-destination.md | 50c66ac9630b9dcca241f9da5e622530018ed104 | record, threat model, accepted |
| docs/architecture/security-findings-filing-opt-in.md | 6fad4e03319b51eca739bb3afd21b7af4bbbf4dc | record, amended and accepted |
| docs/architecture/state-commit-needs-own-repo.md | 5c6d2264778826173465786ac24cde8a8f4be20d | record, amended and accepted |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e | record |
| docs/architecture/design/1175-one-release-check.md | 68a9a79128bf1f2938dc28c3356b3aa7ed91c889 | record, superseded |
| docs/architecture/design/1175-reports-join-after-push.md | 8c09b1e9549483bac554ca3ea73683802a84adfd | record, accepted |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1175 | 4d959977e654a5508a4c5a5bbd2f02497a4e608b | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c8daabb41fae305ebab5b4f25770325c589c0161
- Context: fresh
- Rubric: every part, over the fixes for TR-062 to TR-066 only. That is O4, O40, C67, C70, and C71. The cross-references were checked for every row, and every id in the Inputs table was recomputed. TR-001 to TR-061 are carried forward and weren't reviewed again.

## Findings

### TR-001 · BLOCKER · fixed

No case runs the real GitHub lookup.

- About: O9, C11, C12, C13, C17
- Evidence: test-plan.md § Assumptions says "A supplied answer stands in for GitHub's in every automated test", and § Completion criteria asks for no live check. spec.md FR-008 says "Every other answer, including no answer, means no", and research.md R5 sets the exact call: `gh api --hostname github.com`, the network timeout, and only `private` allowed. Also, `tests/conftest.py` fails any store test whose remote isn't a path under `tmp_path`, so a store test can't use a GitHub address. The plan doesn't say where C13 and C17 supply the answer, or whether address parsing still runs in them.
- Why it matters: If the lookup reads a failed `gh` as private, crashes when `gh` isn't installed, or leaves out `--hostname`, every planned case still passes, because each one replaces the lookup.
- Response: Fixed. C35 runs the real lookup with a fake `gh` and checks the answers, the arguments, and the timeout. plan.md § The GitHub lookup says where store tests supply the answer, and the completion criteria ask for a live check of a private and a public repository.

### TR-002 · BLOCKER · fixed

The setting and project cases can pass because the remote is refused.

- About: O7, O8, O11, O12, O20, O25, C9, C10, C14, C15, C22, C29
- Evidence: test-plan.md § Cases C10 says the branch's own setting keeps "the reports local" and names no remote answer. C9, C22, and C29 don't either, and C14 and C15 don't say that sync is on. quickstart.md step 5 says "A bare repository isn't on GitHub, so the reports stay local". review-report-sync-opt-in.md I7 needs "a project that allows sync".
- Why it matters: In a throwaway repository, an unconfirmed remote keeps the reports local by itself. Code that honors the branch's own setting (E1) would pass C10, and code that copies every project's reports once sync is on (I7) would pass C14. Failing before the change doesn't catch this, since today's store pushes every report.
- Response: Fixed. C9, C10, C14, C15, C22, and C29 now set the lookup's answer to private, and C14 and C15 set sync on. C9, C10, and C29 have a control that sends the reports, and C14 and C15 check that the current project's copied reports are in the commit. C17 is the control for C22.

### TR-003 · BLOCKER · fixed

No case shows a held finding staying local when the store runs.

- About: O22, C7, C25
- Evidence: test-plan.md § Obligations O22 covers only that `wfctl review hold` saves the details and prints the path. spec.md User Story 4, scenario 2 says "Given sync is off, When the state store runs, Then the held finding stays local", and no obligation traces it. data-model.md § Sensitive path lists `held-findings/` as its own case.
- Why it matters: A path rule that covers only `reviews/` would pass every planned case. A held finding already in the state repository or in an unpushed commit would then be pushed as ordinary state.
- Response: Fixed. O31 traces User Story 4, scenario 2, and C39 covers a held finding in the private folder, one staged in the state repository, and one in an unpushed commit.

### TR-004 · MAJOR · fixed

Agent sign-off reads reports, and neither C5 nor C32 covers it.

- About: O5, O28, C5, C6, C32
- Evidence: test-plan.md § Cases C5 lists `review check`, `review findings`, `relay`, the brief, and `measure`. spec.md FR-005 says "Every command that reads reports". `last_run_blocker` in `wfctl/_review.py` also reads each report, for `wfctl review agent-sign-off` and for `review start` at the round cap. C32 looks for a module that "joins a path under `reviews/`", but this reader joins `<id>.md` onto a run's folder, as design/1175-review-folders-value.md § Verified says, and data-model.md keeps `Run.path` in the state dir.
- Why it matters: If this reader is missed, it looks only in the state dir and reports "no report that counts" for a finished run, so an unattended run stops. plan.md Risk 2 relies on C32 to catch a missed reader, and C32 would pass.
- Response: Fixed. C5 and C6 cover `review agent-sign-off` and `review start` at the round cap. C32 also rejects a glob under `reviews/` and a report name joined onto a run's folder.

### TR-005 · MAJOR · fixed

The walkthrough never runs the changed finding skill.

- About: O23, C26, C27, P7, P11
- Evidence: test-plan.md § Cases C27 is "one review run with a Claude and a Codex reviewer". plan.md § Skill changes rewrites `resolving-engineering-findings` step 6 to use `wfctl review hold`, and adds a scratch file path for when the worktree guard refuses the command. docs/architecture/testing-policy.md says the author "exercises what changed".
- Why it matters: A review run with no refused security finding never reaches that step. An instruction that the guard blocks, or that loses the details, would pass C26, which checks only the skill's text.
- Response: Fixed. C27 follows the finding skill with a refused security finding, with plain details and with details the worktree guard blocks, and checks `held-findings/` and the scratch file.

### TR-006 · MAJOR · fixed

Two messages and their exit codes have no check.

- About: O7, O13, C9, C16, SC-005
- Evidence: test-plan.md § Obligations O7 says only "keeps the reports local", and O13 only that the push stops and "the commit is unchanged". contracts/cli.md gives the invalid setting an `ℹ` line with the reason and exit code 0. spec.md User Story 3, scenario 1 says the store "names the reports, says the user decides what to do with the commit, and exits 1". C30 checks only the project's name.
- Why it matters: A store that stops a push with no reason, or exits 0 after pushing nothing, would pass C16. A worktree removal could then lose a backup with no warning.
- Response: Fixed. O7 and O13 now state the printed line and the exit code, and C9 and C16 check both.

### TR-007 · MAJOR · fixed

No case has reports and sync off while checking that GitHub isn't called.

- About: O16, C7, C18, SC-003
- Evidence: test-plan.md § Cases C18 is "with no reports, the lookup is never called", and O16 cites SC-003. spec.md SC-003 also covers a user who has reports and never turns sync on: "no call to GitHub, unless an unpushed commit already holds reports".
- Why it matters: A release check that asks GitHub before it reads the setting would pass C7 and C18, and every default user with a review would contact GitHub on each store run.
- Response: Fixed. C7 and C8 have reports in the private folder and fail if the lookup is called. C17 checks that it ran twice for one address.

### TR-008 · MAJOR · fixed

The unpushed commit check is never tested on a first push.

- About: O13, C16
- Evidence: test-plan.md § Cases C16 lists three commit shapes, and none is a first commit or a branch the remote doesn't have yet. research.md R3 says "If the upstream branch doesn't exist yet, the range is every commit on the branch", and adds `log.showRoot=true` because a user's `false` "hides every file in the first commit". It also adds `-m` and `--no-renames` for two more gaps.
- Why it matters: On a first push after an upgrade, a range built from a missing upstream could fail or come back empty, and the store would publish every old report.
- Response: Fixed. C37 covers a first push whose root commit holds a report with `log.showRoot=false`, a merge commit, and a rename.

### TR-009 · MAJOR · fixed

The address cleaning case covers one form, away from the printed line.

- About: O18, C20
- Evidence: test-plan.md § Cases C20 tests only `https://user:token@github.com/o/r.git`, at unit level. spec.md FR-016 says wfctl removes "any username or token", and contracts/cli.md says this holds for "An address in any line".
- Why it matters: A token given alone, as in `https://<token>@github.com/o/r.git`, could still print. So could the address in a store line that never calls the cleaning function.
- Response: Fixed. C20 covers four address forms and checks the whole output of `wfctl store state`. How that run gets past the test guard is TR-023.

### TR-010 · MAJOR · fixed

`wfctl review hold` has only its success case.

- About: O4, O22, C4, C25
- Evidence: test-plan.md § Cases C25 covers a save and a second save. contracts/cli.md says the command "exits 1 and saves nothing if the title or the details are empty, or if the private folder is inside the state repository". C4 doesn't name which writing commands it runs.
- Why it matters: An empty standard input could print `✓ held finding 001`, and the agent would believe the details were saved. A hold that skips the folder check would write the details into the state repository.
- Response: Fixed. C36 covers an empty title and empty details, and C4 names the four commands that write.

### TR-011 · MAJOR · fixed

C10 covers two of the protections FR-007 asks for.

- About: O8, C10
- Evidence: test-plan.md § Cases C10 covers the branch's own setting and `set-head`. spec.md FR-007 asks for "the same protections as `file_security_findings`", and its Edge Cases say a store run from the main branch's own checkout keeps reports local. `trunk_security_findings` also refuses a detached HEAD, a clone that doesn't fetch every branch, and a branch whose `wfctl.json` names a local `trunk`. C23 shows none of this for the new setting.
- Why it matters: A branch could turn sync on through its own `trunk` key, and C10 would pass.
- Response: Fixed. C10 adds the main branch's own checkout, a detached HEAD, a narrow fetch, and a branch whose `trunk` key names a local branch.

### TR-012 · MINOR · fixed

C7 doesn't check the review files that should still sync.

- About: O14, C7
- Evidence: test-plan.md § Cases C7 checks that the handoff is pushed. data-model.md § Sensitive path says `run.json`, `sign-off.json`, and `last-reviewed.json` still sync.
- Why it matters: A path rule that holds back everything under `reviews/` would pass.
- Response: Fixed. C40 checks that `run.json`, `sign-off.json`, and `last-reviewed.json` reach the upstream.

### TR-013 · MAJOR · fixed

C21 doesn't check whose reports are counted.

- About: O19, C21
- Evidence: test-plan.md § Cases C21 says "the line about them prints". spec.md FR-017 asks for "the count of this project's reports", only while the project doesn't allow sync.
- Why it matters: A count that includes another project's reports would pass.
- Response: Fixed. C21 has old reports from two projects, checks that the line counts only the current project's, and checks that it doesn't print with sync on.

### TR-014 · MAJOR · fixed

C13 changes only GitHub's answer.

- About: O10, C13
- Evidence: test-plan.md § Cases C13 changes the answer "from private to public". spec.md FR-009 says the store runs "both checks" again right before it pushes.
- Why it matters: A second check that reuses the first reading of the setting would pass.
- Response: Fixed. C13 has a second run that turns the setting off on the trunk after the report commit is built.

### TR-015 · MINOR · fixed

The Inputs table leaves out a record this change amends.

- About: Inputs
- Evidence: test-plan.md § Inputs doesn't list docs/architecture/finding-records-beside-reports.md. design.md lists it fourth among the records, and plan.md's first delivery step amends it.
- Why it matters: If that record's wording changes, such as through #1182, no check shows that the test plan is out of date.
- Response: Fixed. The evidence no longer holds, because the finding was wrong. The plan contract says "A file the change will edit gets no row", since a row for an edited file always mismatches once the code is written. plan.md § Delivery order step 1 amends this record, and test-plan.md § Assumptions now says why it has no row.

### TR-016 · BLOCKER · fixed

The plan leaves one case of FR-010 unprotected, and nobody has accepted it.

- About: O11, O36, Escalations
- Evidence: test-plan.md § Escalations says "None", and O36 says a branch folder two checkouts wrote to "stays local". plan.md § Two checkouts says "One case is left": an unpushed commit from an older wfctl can hold both checkouts' reports, and if one allows sync, "the store pushes that commit". It adds that the maintainer "hears about this case when the plan's review is reported". spec.md FR-010 says the store sends "only the current project's reports", and the `Accepts` list in review-report-sync-opt-in.md doesn't have this case.
- Why it matters: Every planned case can pass while the store pushes reports from a project that never allowed sync. No source says that outcome is acceptable.
- Response: Fixed. plan.md § Two checkouts no longer leaves the case open. The store pushes a commit that holds reports only if its trailer carries the current checkout's ID. A commit from an older wfctl has no trailer, so it stops the push. C46 covered the trailer. Since then, plan.md dropped the trailer, the store stops on every unpushed commit that holds a report, and C16 shows it. No accepted risk is needed for this case.

### TR-017 · MAJOR · fixed

C44 has no case where the checkout file lets reports through.

- About: O36, C44
- Evidence: test-plan.md § Cases C44 tests only a folder that two checkouts wrote to. plan.md § Two checkouts says the store sends reports "only if that file names the current checkout and no other", and that wfctl adds "its checkout's path". It doesn't say whether a worktree records its own path or the main checkout's. `project_name` in `wfctl/core/_paths.py` treats all of a project's worktrees as one project.
- Why it matters: If each worktree records its own path, a store run from another worktree of the same project keeps the reports local and exits 1. C17 would miss this if it uses one checkout. Code that reads a missing `.checkouts` file as permission would also pass.
- Response: Fixed. plan.md puts the ID in the shared Git folder, so every worktree of a checkout has the same one. C44 sends a report from another worktree and after the checkout moves, and keeps a folder with no `.checkouts` file local.

### TR-018 · MAJOR · fixed

C41 doesn't check that the store clears its mark on an edited report.

- About: O33, C41
- Evidence: test-plan.md § Obligations O33 checks that the rest of the state is pushed and the edit is kept. plan.md § Edited reports says the store "clears the mark on every way out". In a throwaway repository, the `--assume-unchanged` mark was still set after a rebase that worked and after one git refused, and `git status` no longer listed the edited report.
- Why it matters: A mark that's left behind hides the user's edit from git, and the next store doesn't see it. C41 would pass, since the edit is still on disk.
- Response: Fixed. The store no longer sets a mark. It saves the edit and restores it, and C41 checks the content, `git status`, and the saved copy after each way the rebase can end. C47 covers a store that was killed.

### TR-019 · MAJOR · fixed

No case rewrites an older run's finding record.

- About: O2, O33, C2, C41
- Evidence: test-plan.md § Cases C2 checks that each file built from a report is written to the private folder. plan.md § Edited reports says this includes "when `wfctl review findings` rewrites an older run's record. It never edits the copy in the state dir." `_withhold_elsewhere` in `wfctl/evidence/_findings.py` writes back to the path it read.
- Why it matters: C2 can pass with a new record while the older run's `findings.json` is still edited in the state dir, which is how wfctl itself causes the edited report PR-002 describes.
- Response: Fixed. C45 rewrites an older run's record and checks the private copy, the state dir's copy, and the readers.

### TR-020 · MAJOR · fixed

C42 doesn't say whether the older private copy was ever sent.

- About: O34, C42
- Evidence: test-plan.md § Obligations O34 says "an older private copy doesn't replace a newer report". plan.md § What the copy does copies a file if the history "has never held that content at that path". An older copy that was never sent, such as one written while GitHub didn't confirm the remote, is content the history has never held.
- Why it matters: C42 passes with an older copy that was sent before. With one that wasn't, and a newer report already fetched from another machine, the rule copies the older file over the newer one, which O34 says can't happen.
- Response: Fixed. The store now never copies to a path the history has held, so whether the older copy was sent doesn't matter. C42 covers both, and reads a deleted report's history with `log.showRoot=false` and after a merge that dropped it.

### TR-021 · MAJOR · fixed

C43 checks run numbers in one direction.

- About: O35, C43
- Evidence: test-plan.md § Obligations O35 says a new run never uses a number "that either folder holds". C43 deletes only the state dir. plan.md § Run numbers also says another branch's run in a pinned state dir reads as incomplete.
- Why it matters: After an upgrade, the state dir holds runs and the private folder is empty. Code that counts only private folders would pass C43.
- Response: Fixed. C43 has a run where only the state dir holds earlier numbers, and one where a second branch uses a pinned state dir.

### TR-022 · MINOR · fixed

C40 has no near miss of a file name that can sync.

- About: O32, C40, P1
- Evidence: test-plan.md § Cases C40 uses `probe.py`, `x`, and `r1.md`. plan.md § Which files are sensitive allows `run.json` only at `reviews/<group>/runs/<number>/run.json`, and "matches the whole rest of the path".
- Why it matters: A rule that allows any file named `run.json` or `sign-off.json` under `reviews/` would pass.
- Response: Fixed. C40 includes `run.json` in a scratch folder and `sign-off.json` in a run folder, and both stay local.

### TR-023 · MINOR · fixed

C20's command run would fail on the test guard.

- About: O9, O18, C20
- Evidence: test-plan.md § Cases C20 runs `wfctl store state` with a non-GitHub address that has credentials. plan.md § The GitHub lookup says `tests/conftest.py` "refuses any other remote" than one under `tmp_path`. C20 is also the only case that names the command running with the real lookup.
- Why it matters: As written, the test stops in the guard before it checks the output. No other case shows that the command passes the real lookup to `store_state`.
- Response: Fixed. C20 uses the `real_remote` marker and the real lookup, with an address that fails locally, and checks that the line says GitHub didn't confirm it.

### TR-024 · MINOR · fixed

No case checks what the store prints for a setting that's off, or the wording for sync.

- About: O6, O7, C7, C10
- Evidence: test-plan.md § Cases C7 checks the push and the lookup, and C10 only that reports stay local. plan.md § Which remote the first check asks about says the store "prints nothing for off" and "never prints a line about filing findings". The current refusals in `wfctl/_review.py` say "file security findings from another branch".
- Why it matters: A user who never turned sync on could see a line on every store, or one about filing findings.
- Response: Fixed. C7 checks that no line about reports prints, and C10 checks that no line mentions filing a finding.

### TR-025 · MINOR · fixed

No case sends a held finding with sync on.

- About: O15, O31, C39
- Evidence: test-plan.md § Cases C39 runs only with sync off. review-report-sync-opt-in.md § Decision says wfctl sends "Review reports and held security findings" if both checks pass.
- Why it matters: A copy step that skips `held-findings/` would pass every case, and the finding would never reach the user's other machines.
- Response: Fixed. C54 saves held findings on two machines and checks that both reach the upstream, which needs the store to send `held-findings/` with sync on.

### TR-026 · MINOR · fixed

Two references between obligations and cases go one way.

- About: O11, O17, C38, C44
- Evidence: test-plan.md § Cases says C38 shows O17, and O17's `Cases` cell leaves it out. O11's cell lists C44, and C44 shows only O36. The earlier gaps for C17 and C40 are fixed.
- Why it matters: A reader who follows an obligation to its cases, or a case to its obligations, misses one.
- Response: Fixed. O17 lists C38, and C44 shows O11. A script compared every obligation's cases with every case's obligations and found no other one-way reference.

### TR-027 · BLOCKER · fixed

No case stops an earlier commit because of the setting or GitHub's answer alone.

- About: O10, O13, C13, C16, C46
- Evidence: test-plan.md § Cases C16 stops on "an unpushed commit holding a report" and doesn't say whether the commit has a trailer. C46 pushes a commit with the current ID, but only with sync on and a private answer. plan.md § Two checkouts says a commit with no trailer always stops the push. spec.md FR-012 stops a commit whose report "fails a check", and data-model.md § One store run step 5 says "If step 1 got none, get one now".
- Why it matters: A commit with no trailer stops the push whatever the setting says, so C16 can pass for that reason. Suppose a push fails, and then the trunk turns sync off or the remote becomes public. The next run has nothing to copy. Code that asks again only when it copied something would push that commit, and C13 would still pass, since its run copies a report.
- Response: Fixed. C16 stops on an unpushed commit with sync off and a private answer, with sync on and a public answer, and with both allowing it. Nothing is left to send in any run, and the test fails if the lookup is called. plan.md § One store run now stops on every such commit, and C46 is withdrawn with the trailer it checked.

### TR-028 · MAJOR · fixed

C30 passes only when project B has no reports of its own.

- About: O26, C30
- Evidence: test-plan.md § Cases C30 has B's store stop on A's commit, "and A's store then pushes it". data-model.md § One store run commits in step 4 and checks in step 5. plan.md § Two checkouts says every unpushed commit with a sensitive file "has to carry the current checkout's ID".
- Why it matters: If B also allows sync and has a report, B's store commits it before it stops on A's. A's store then stops on B's commit, and B's stops on A's. Neither one can push, so the rest of the state isn't backed up either, and the message sends the user from one project to the other.
- Response: Fixed. plan.md § One store run keeps reports off the branch until the push works, so a failed push leaves no commit that blocks another project. C50 has two projects with reports and a failed push for each, and checks that both send their reports afterward.

### TR-029 · MAJOR · fixed

No case has a merge that brings in reports the upstream already holds.

- About: O13, O14, C37
- Evidence: test-plan.md § Cases C37 has "a merge commit that adds a report" stop the push, and no case has a merge that shouldn't. research.md R3 lists unpushed files with `log -m`. spec.md FR-013 says the store pushes the rest of the state if no unpushed commit holds reports.
- Why it matters: In a throwaway repository, one machine pushed a report, and another with its own commit ran `git merge origin/main`. R3's command listed that report under the merge commit, although the upstream already had it. The merge has no trailer, so every later store would push nothing.
- Response: Fixed. plan.md § Unpushed commits lists merges with `-c`, so a report the upstream already has isn't listed. C48 merges an upstream that holds a report and checks that the store pushes, and C37's merge is the control. A throwaway repository gave the same two results.

### TR-030 · MINOR · fixed

No case runs the store after every report was sent.

- About: O16, C18, C42
- Evidence: test-plan.md § Cases C18 calls the store "with no reports". plan.md § What the copy does says that if nothing is left to copy and no unpushed commit holds a report, "the store doesn't ask GitHub and exits 0".
- Why it matters: Code that asks GitHub whenever the private folder has a report would pass. With sync on, every store would then call GitHub, and exit 1 while offline.
- Response: Fixed. C49 runs a second store after every report was sent. It checks that the store calls neither the lookup nor the network, and exits 0.

### TR-031 · MINOR · fixed

The P5 row leaves out the trailer and the checkout file.

- About: P5, O36, C46
- Evidence: test-plan.md § Failure families P5 lists only C10, E3, and S1. plan.md § Two checkouts says "An agent could write the trailer by hand", and that this is "like the ones the threat model describes". The `Accepts` list in review-report-sync-opt-in.md doesn't name it.
- Why it matters: A reader of P5 doesn't learn that the agent can change both inputs, or which checks still apply when it does.
- Response: Fixed. The trailer is no longer in plan.md. The P5 row now names the `.checkouts` file and says the trunk and GitHub still decide.

### TR-032 · MAJOR · fixed

No case has the fetch bring in a report at a path the store is about to send.

- About: O34, C42
- Evidence: test-plan.md § Cases C42 starts with the newer report already "in the state repository". plan.md § One store run step 7 checks the list again after the rebase, "since the fetch can bring in a report another machine sent". C54 has two machines, but their files have different names.
- Why it matters: Code that skips step 7 passes every case. In a throwaway repository, the path had no history before the fetch. The report commit was then built on the rebased branch, and the push replaced the other machine's newer report with the older private copy, with no message.
- Response: Fixed. C42 has a run where the newer report is only on the remote when the store starts. The upstream keeps it, and the line counts the private copy.

### TR-033 · MAJOR · fixed

No case has two push addresses where only one accepts the report commit.

- About: O37, C53
- Evidence: test-plan.md § Cases C53 has one remote that refuses the push. spec.md § Edge Cases says "The remote has several push addresses", and FR-013 says the store pushes the rest of the state. design/1175-reports-join-after-push.md assumes "A rejected push leaves nothing on the remote".
- Why it matters: That assumption fails with two addresses. In a throwaway repository, the fetch address refused the report commit and the second address accepted it. The push still exited 1, so the store would print that the reports stayed on this machine. The second address then refused the push without the reports, and the next store's new report commit, as a non-fast-forward. It would refuse every later store too, so that copy of the state stops being backed up.
- Response: Fixed. The maintainer limited report sync to one push address, so a second address never gets a report commit. C60 checks this.

### TR-034 · MAJOR · fixed

No case checks the user's index after a report commit that wasn't pushed.

- About: O39, O37, C13, C53, C55
- Evidence: test-plan.md § Obligations O39 says sending reports "leaves the user's staged changes and branch usable". C13, C17, C53, and C55 check the branch, and none checks what's staged. plan.md § One store run step 9 uses a temporary index "so the user's index, files, and branch don't change".
- Why it matters: Code that builds the commit in the user's own index passes every case. After a rejected push, the reports stay staged. If the user then runs `git commit`, the reports join the branch, and every later store stops on that commit.
- Response: Fixed. O39 covers the index, and C13 and C53 check that nothing is staged and that an edited tracked report keeps its edit.

### TR-035 · MAJOR · fixed

No case puts a file in the private folder that the store has to leave out.

- About: O11, O34, C14, C52
- Evidence: test-plan.md § Cases has no link and no file outside the sensitive paths in the private folder. plan.md § Which reports the store sends, rule 1, says "It's a regular file, its path is sensitive". It also says wfctl never sends `.checkouts`, which holds each checkout's path.
- Why it matters: plan.md builds the commit with `git hash-object -w`, which read through a link in a throwaway repository and stored the target's content. A link to another project's report, or a linked run folder, would send that project's report (I7). Code that sends everything in the folder would also pass.
- Response: Fixed. C14 has a linked report, a linked run folder, and the `.checkouts` file, and checks that none of them reaches the upstream.

### TR-036 · MAJOR · fixed

No case has an unpushed report in a pinned state dir.

- About: O13, O26, C16, C30, C31
- Evidence: test-plan.md § Cases C31 is the only store case with a pinned state dir, and it checks only new reports. plan.md § Unpushed commits says that there, "where the path names no project, the line gives the commit instead". The paths also start at `reviews/`, with no project or branch before it.
- Why it matters: A path rule that expects a folder before `reviews/` passes every case. After an upgrade, a user with a pinned state dir would then publish the old reports in an unpushed commit. Code that reads the project from the path could also crash instead of printing the line.
- Response: Fixed. C16 has a run in a pinned state dir, where the push stops and the line names the commit.

### TR-037 · MAJOR · fixed

C47 doesn't say whether the store with a new edit also has to rebase.

- About: O33, C47
- Evidence: test-plan.md § Cases C47 says that with a new edit, the next store "changes neither and prints the saved copy's path". plan.md § Edited reports saves an edit under one folder for each state repository before a rebase. It doesn't say what happens if that folder already holds a saved copy of the same report.
- Why it matters: The first store was interrupted because the remote had moved, so the next one usually has to rebase too. If it saves the new edit to the same place, it overwrites the first one. O33 says the edit is kept.
- Response: Fixed. plan.md § Edited reports gives each saved copy its own new folder. In C47, the remote moves in the second run, and both edits still exist afterward.

### TR-038 · MINOR · fixed

Signing the report commit has no obligation or case.

- About: O39, C17
- Evidence: test-plan.md § Obligations doesn't mention signing. plan.md § One store run step 9 says the store "signs the commit if `commit.gpgSign` is on", and doesn't say what happens if signing fails.
- Why it matters: `git commit-tree` ignores `commit.gpgSign`. In a throwaway repository with the setting on, it exited 0 and made an unsigned commit. A remote that requires signatures would then refuse every report.
- Response: Fixed. O41 and C58 cover a signing program that works and one that fails, and plan.md § One store run step 9 says what a failure does. TR-047 covers how C58 sets up the failure.

### TR-039 · MINOR · fixed

C52 doesn't say whether the line with the count prints.

- About: O34, C52
- Evidence: test-plan.md § Cases C52 checks only that the report stays out. plan.md § Which reports the store sends counts a file that "rule 2 or 3 left out" if its content differs, and C42 covers only rule 2.
- Why it matters: A reader of C52 can't tell that an untracked report is counted and an ignored path isn't.
- Response: Fixed. C52 says the line counts the untracked report if it differs, and never counts the ignored path.

### TR-040 · BLOCKER · fixed

No case has a single push address that differs from the fetch address.

- About: O40, C56, C57
- Evidence: test-plan.md § Cases C56 adds "an empty second push address", and C57 has "one of two push addresses". plan.md § Push addresses skips the new check only "If the only push address is the fetch address". review-report-sync-opt-in.md I4 gives the form `git remote set-url --add --push origin https://github.com/o/public.git`. In a throwaway repository, running that command once left one push address, the new one, because git stops pushing to the fetch address once a push address is set.
- Why it matters: Code that checks each address only when there are two or more passes every case. It then compares commits with the fetched upstream, finds no report, and pushes. In the throwaway repository, that push sent an old report to the new, empty address. This can happen with sync off, which breaks SC-001, through the command the threat model lists.
- Response: Fixed. C56 runs with the new, empty address as the only push address, with sync off and on, and checks that nothing is pushed. Its control is one push address that reaches the fetch address's repository under another form.

### TR-041 · MAJOR · fixed

No case sends reports to two private push addresses.

- About: O15, O40, C17, C53, C56
- Evidence: test-plan.md § Obligations O15 says "With sync on and every address private, this project's reports reach the upstream". C17 has one push address, every two-address run of C53 has a refusal, and the controls in C56 send no new report. review-report-sync-opt-in.md L2 has to let reports through if "GitHub confirms every push address is private".
- Why it matters: Code that sends the report commit to the first address only, or that keeps reports local whenever there are two addresses, passes every case. Pushing to an address also doesn't update `origin/main`. In a throwaway repository, git still counted the commit as unpushed after both addresses had it, so the next store could take the wrong path.
- Response: Fixed. The evidence no longer holds, because the maintainer limited report sync to one push address. O15 asks for one address, and C60 checks that two private addresses get no report. TR-051 covers which address the lookup asks about.

### TR-042 · MAJOR · fixed

C56 never runs with every address private, and doesn't check the lookup.

- About: O40, C56
- Evidence: test-plan.md § Obligations O40 says an address gets no old reports "whatever the setting". C56 runs "with sync off, and with sync on and a public answer for the new address". plan.md § One store run step 5 says the store then "doesn't ask GitHub".
- Why it matters: Code that asks GitHub first, and pushes the old reports if every address is private, passes C56. C16 covers a private answer, but only for commits the upstream lacks.
- Response: Fixed. C56 runs with sync on and a lookup that would answer private, and checks that the lookup is never called in any run that stops.

### TR-043 · MAJOR · fixed

C57 doesn't say that sync is on or that there are reports to send.

- About: O40, C57
- Evidence: test-plan.md § Cases C57 says the other address "gets the rest and no report", and gives no setting, no lookup answer, and no private report. plan.md § Push addresses rule 3 says "Reports stay on the machine" if an address can't be read.
- Why it matters: With sync off, no report is sent anyway. Code that sends the reports to the address it can read would pass C57.
- Response: Fixed. The evidence no longer holds. Reports never go to two addresses, and C57 now checks that nothing reaches either one. TR-055 covers the setting C57 still leaves out.

### TR-044 · MAJOR · fixed

No case has a list of unpushed files that can't be read.

- About: O13, C37, P2
- Evidence: plan.md § Unpushed commits says "If the list can't be read, or it has a status the store doesn't know, the store pushes nothing". test-plan.md § Obligations has no row for this, and § Failure families P2 doesn't list it.
- Why it matters: A failed `git log` prints nothing. In a throwaway repository, it exited 128 with 0 bytes of output. Code that doesn't check the exit code reads that as no reports, and then pushes them.
- Response: Fixed. O13 covers a list that can't be read, C61 covers a failed `git log` and an unknown status, and P2 names C61. TR-054 covers the second list the store reads.

### TR-045 · MAJOR · fixed

No case checks the new address lines for a username or token.

- About: O18, C20, C53, C56, C57
- Evidence: spec.md FR-016 says wfctl removes "any username or token from a remote's address before printing it". plan.md § Push addresses adds lines that print an address and git's own reason. test-plan.md § Cases C20 checks the whole output only for the line that says GitHub didn't confirm the address, and C53, C56, and C57 don't mention credentials.
- Why it matters: A line that prints the address or git's error as it is would show the user's token, and every case would pass.
- Response: Fixed. O18 covers a reason git gives. C62 builds each line that prints an address or a reason, and runs the store once with an address that can't be read.

### TR-046 · MAJOR · fixed

No case runs the next store after the second address refuses the reports.

- About: O37, O40, C53
- Evidence: test-plan.md § Cases C53 says "A refusal by the second prints which address has the reports" and stops there. plan.md § Push addresses says "The next store stops with `reports_held`", and 1175-reports-join-after-push.md lists this under Consequences. plan.md § One store run step 3 says a store with "no unpushed commit and no report to send" exits before it reads any address.
- Why it matters: Once the upstream holds the report commit and nothing else has changed, step 3 can end the store with exit 0 and no message, although the second address is still behind. The two rules give different results, and no test would show which one the code follows.
- Response: Fixed. The evidence no longer holds, because reports never go to a second address. C53 has one push address, and checks that the next store sends the report once the remote takes it.

### TR-047 · MINOR · fixed

C58's failing signing program can also stop the first commit.

- About: O41, C58
- Evidence: test-plan.md § Cases C58 says that with a signing program that fails, "the rest is pushed". plan.md § One store run step 1 commits the rest first, and plan.md doesn't say whether that commit is signed. In a throwaway repository with `commit.gpgSign` on and a program that fails, `git commit` exited 128.
- Why it matters: If the store commits with the user's settings, the rest is never committed, so the test fails for a reason that has nothing to do with the report commit.
- Response: Fixed. C58 says the rest is already committed before the signing program fails.

### TR-048 · MINOR · fixed

C53 gives no exit code for reports that arrived after a timeout.

- About: O37, O39, C53
- Evidence: test-plan.md § Cases C53 says the store "says they were sent if they did", with no exit code and nothing about the branch. plan.md § Push addresses rule 5 says only that "the reports were sent". spec.md FR-015 asks for exit 1 when reports stay local.
- Why it matters: A reader can't tell whether the test expects exit 0, or whether the branch should move to the pushed commit.
- Response: Fixed. C53 and plan.md § One store run step 11 say the push counts as one that worked, so the branch moves and the store exits 0.

### TR-049 · MINOR · fixed

C59 doesn't check the lookup or the exit code.

- About: O16, O42, C59
- Evidence: test-plan.md § Cases C59 says an incomplete run "keeps its reports local". spec.md FR-014 says the store doesn't contact GitHub "when there are no reports to send or check".
- Why it matters: If the incomplete run is the only one, the store has nothing to send. A reader of C59 can't tell that it should then skip the lookup and exit 0.
- Response: Fixed. C59 runs the incomplete run on its own first, and checks that the lookup is never called and the store exits 0.

### TR-050 · BLOCKER · fixed

No case has the fetch bring in an old report that a push address lacks.

- About: O40, C56, C57
- Evidence: test-plan.md § Cases C56 starts with a history that already "holds an old report the fetch address already has". plan.md § One store run checks what the push would send in step 5, then rebases in step 6. Step 7 checks only the list of reports to send again. plan.md § Push addresses rule 2 skips every address if "The branch's whole history holds no report". In a throwaway repository, the local history held no report, another machine had pushed one to the fetch address, and a second push address was empty. After the fetch and rebase, the push sent that report to the empty address.
- Why it matters: Code that follows the plan's order passes every case and still publishes the report, even with sync off. FR-012 and I13 both rule that out. One push address that isn't the fetch address has the same gap.
- Response: Fixed. plan.md § One store run step 6 runs the check again on the rebased commit, and Push addresses rule 2 reads the history of the commit being checked. C63 has the report only at the fetch address when the store starts, with the new address as the only push address and as one of two, and with sync off and on.

### TR-051 · BLOCKER · fixed

No case shows that GitHub is asked about the push address rather than the fetch address.

- About: O9, O15, C11, C17, C60
- Evidence: test-plan.md § Cases C17 uses "a local remote", and C11 changes only the answer. Neither has a push address that differs from the fetch address. C56 has one, but it stops before the lookup. spec.md FR-008 says "the remote has exactly one push address and GitHub confirms that address is private". C60's control removes "one address" without saying which one, or which address the lookup was asked about.
- Why it matters: Suppose the fetch address is private and the only push address is public, and the history holds no report. Code that asks about the fetch address passes every case and sends new reports to the public address.
- Response: Fixed. C64 has a push address that differs from the fetch address and a lookup that answers by address, in both directions. plan.md § One store run step 8 says GitHub is asked about the push address, never the fetch address.

### TR-052 · MAJOR · fixed

C57's control expects a push that git refuses.

- About: O40, C57
- Evidence: test-plan.md § Cases C57 says its control is "the second run's setup with no report in the history, where both addresses get the rest of the state". In the second run, one address "is at a commit this machine doesn't have". In a throwaway repository, git updated the first address, rejected the push to that one with "fetch first", and exited 1. O40 makes the same claim: "If the history holds no report, the rest of the state reaches every address".
- Why it matters: The test can't pass as written. Whoever writes it could force the push, which would overwrite the other machine's state, or drop the control. Without the control, code that stops on every address it can't compare passes.
- Response: Fixed. C57's control now uses the `insteadOf` run, where git can push to both addresses. O40 says the rest reaches each address that accepts the push.

### TR-053 · MAJOR · fixed

No case adds a push address between the two release checks.

- About: O9, O10, C13
- Evidence: test-plan.md § Cases C13 changes GitHub's answer and then the setting between the checks. spec.md FR-009 says the store runs "both checks" again right before it pushes, and FR-008 now makes the number of addresses part of the second one. plan.md § One store run step 10 names only "the setting or GitHub's answer".
- Why it matters: Code that reads the addresses once passes every case. `git push <remote>` reads them again, so the report commit would go to an address nobody checked.
- Response: Fixed. C65 adds a push address after the lookup's first answer and checks that nothing is pushed. plan.md § One store run step 10 reads the push addresses again.

### TR-054 · MINOR · fixed

C61 doesn't say which of the two file lists fails.

- About: O13, O40, C61, P2
- Evidence: test-plan.md § Cases C61 has "`git log` fails while the store lists files" with an unpushed commit. plan.md § Push addresses rule 2 reads a second list, over the branch's whole history, and C61's setup doesn't reach it if the only push address is the fetch address.
- Why it matters: If a failed whole-history list reads as "no report", the store skips the address check and can send old reports. plan.md uses one helper for both lists, so one fix probably covers both, but the case doesn't show it.
- Response: Fixed. C61 has a third run, with C56's setup, where the list over the whole history fails. O40 lists C61.

### TR-055 · MINOR · fixed

C57 gives no setting and doesn't check the lookup.

- About: O16, O40, C57
- Evidence: test-plan.md § Obligations O40 says nothing is pushed "whatever the setting", and plan.md § One store run step 5 says the store "doesn't ask GitHub" when it can't tell. test-plan.md § Cases C57 mentions neither. O16 covers only a stop "because a push would send old reports".
- Why it matters: A reader can't tell whether the test runs with sync on, where code could ask GitHub first and push once it answers private.
- Response: Fixed. C57 gives the setting for each run. Its fourth run has sync on and a lookup that would answer private, and checks that the lookup is never called. O16 covers a stop because the store can't tell.

### TR-056 · MINOR · fixed

C62's store run doesn't say how it gets past the test guard.

- About: O18, C62
- Evidence: test-plan.md § Cases C62 runs the store with "a push address with credentials that can't be read". `tests/conftest.py` fails a store test whose remote isn't under `tmp_path`, unless the test has the `real_remote` marker. C20 names the marker and an address that fails locally, and C62 names neither.
- Why it matters: The test could fail at the guard, or try to reach a real host.
- Response: Fixed. C62 uses the `real_remote` marker and an address that fails locally, as C20 does.

### TR-057 · MAJOR · fixed

No case changes the fetch address between the fetch and the check.

- About: O43, C65, C66
- Evidence: test-plan.md § Obligations O43 says "Every push, and every read of a push address, reaches the exact address the store checked". plan.md § Push addresses rule 1 doesn't read the address: "The address is the fetch address. The fetch already shows what it holds". Step 4 fetches by the remote's name, and plan.md doesn't say whether step 5's list is read before or after that. In a throwaway repository, the store's fetch read the first address, which held an old report. `git remote set-url origin <new>` then ran before the list was read. The new address matched the fetch address, so rule 1 found no report to send, and the push sent the old report to the new, empty address. Reading the list again before the push found no change.
- Why it matters: I14 covers a change after the check, and this change comes just before it. C65 changes the addresses at the lookup and C66 changes them at the push, so code that reads the list after the fetch passes every case. It can happen with sync off.
- Response: Fixed. plan.md § One store run step 4 records both addresses once and fetches from the recorded one by a random name, and Push addresses rule 1 uses that address. C68 changes the remote's address as the fetch starts and right after it ends, and checks that nothing reaches either address.

### TR-058 · MAJOR · fixed

C57's control sets up a rewrite that git applies before the store checks the address.

- About: O40, O43, C57
- Evidence: test-plan.md § Cases C57 says "an `insteadOf` rule would rewrite one of them to a third repository", and expects that "the third repository gets nothing, and the store exits 0". In a throwaway repository with one `insteadOf` rule on a push address, `git remote get-url --push --all` already printed the third repository. The store would check that address, find it empty, and push nothing, since the history holds an old report. The earlier text said the address "is rewritten again", and that word is gone.
- Why it matters: With the plain setup, correct code fails the control. Whoever writes the test could make it pass by reading the addresses before git's rules apply, and then wfctl would check a different address from the one the user's config names.
- Response: Fixed. C57's control says the rule matches the address as `git remote get-url --push --all` prints it, so git would rewrite it a second time.

### TR-059 · MINOR · fixed

O43 names C65, and C65 doesn't name O43.

- About: O43, C65
- Evidence: test-plan.md § Obligations O43 lists "C57, C65, C66, C67". test-plan.md § Cases C65 shows "O9, O10".
- Why it matters: A reader of C65 can't tell that it also covers O43.
- Response: Fixed. C65 shows O43. Every obligation and case now name each other.

### TR-060 · MINOR · fixed

SC-002 still counts 11 forms, and I14 makes 12.

- About: O43, Inputs
- Evidence: test-plan.md § Obligations O43 traces I14, which review-report-single-destination.md lists as the twelfth form under `Must keep catching`. spec.md SC-002 says "All 11 forms the threat model lists".
- Why it matters: A reader who checks the cases against SC-002 could stop at 11 and miss the new form.
- Response: Fixed. SC-002 says 12 forms, and spec.md's id in the plan's Inputs matches.

### TR-061 · BLOCKER · fixed

No case has an upstream whose branch is gone while the tracking branch is still there.

- About: O13, O40, C37, C56, C68
- Evidence: test-plan.md § Cases C37 covers "a first push", where no tracking branch exists yet. C56 and C68 use a fetch address that already has the old report. plan.md § Unpushed commits says the range "is every commit on the branch if the address has no such branch", and Push addresses rule 1 says the fetch "already shows what it holds". In a throwaway repository, the history held an old report that had been pushed, and the upstream was then recreated empty. The fetch exited 128 with "couldn't find remote ref" and left the tracking branch at the old commit. The list from the tracking branch to the local branch held no report, and the push sent the old report to the new upstream.
- Why it matters: A user who deletes and recreates the state repository to remove published reports would have the next store publish them again, even with sync off. Code that compares with the tracking branch whenever there is one passes every case and breaks FR-012. This gap was there before the fixes for TR-057 to TR-060. I report it now because it's a BLOCKER.
- Response: Fixed. plan.md § One store run step 4 says what an address holds comes only from what it answered in this run, and that a missing branch means it holds nothing. C69 has a leftover tracking branch with the upstream recreated empty, and again with the upstream's branch rewritten to leave the report out. It runs with sync off and on, and its control has no report in the history.

### TR-062 · MAJOR · fixed

C70 leaves out `wfctl review hold`.

- About: O4, C4, C70
- Evidence: test-plan.md § Cases C70 runs "`review start`, `relay`, and `review findings`". C4 runs `review hold`, but only with the branch's private folder inside the state repository. test-plan.md § Obligations O4 says the refusal "holds for the folder the file goes in", and spec.md FR-001 keeps "every held finding" outside the state repository.
- Why it matters: A held finding goes in `held-findings/`, not in a run's folder. If `review hold` checks only the branch's folder, a link at `held-findings/` puts the finding's details in the state repository, and every case still passes.
- Response: Fixed. C70 runs `review hold` in every setup, and its link is at `held-findings/`.

### TR-063 · MAJOR · fixed

C70's third setup can't be built as written, and it doesn't say which state repository it means.

- About: O4, C70
- Evidence: test-plan.md § Cases C70 says the state repository is "a folder inside `wfctl-private` above the project's folder". data-model.md § Private folder gives `wfctl-private/<project>/<branch>/`, so no folder is between the two. C70 also doesn't say whether the command's own `WFCTL_STATE_DIR` names that repository.
- Why it matters: If it does, the check against the state dir refuses the write, and the test never reaches the check on other repositories. A repository inside `wfctl-private` doesn't read the `.gitignore` above it. Code that asks only the repository above `wfctl-private` whether the path is ignored would write the report there and pass.
- Response: Fixed. C70 makes `wfctl-private/<project>` itself the repository, and runs the commands in a shell whose state dir is somewhere else.

### TR-064 · MAJOR · fixed

C70 expects no `.gitignore` in two setups where the planned order of checks writes one.

- About: O4, C70
- Evidence: test-plan.md § Cases C70 says that in each setup "the repository gets no new folder and no `.gitignore`". Two of them are a tracked report path and a broken repository above the private folder. tasks.md T008 writes `wfctl-private/.gitignore` and then runs `git check-ignore`, which is the check that refuses both. FR-003 needs that order, since a repository at `$HOME` ignores the folder only once the file exists. FR-004 and contracts/cli.md refuse the report, and neither says that a repository above the folder gets no `.gitignore`.
- Why it matters: Code written from T008 refuses correctly and still fails C70. Whoever fixes the test could remove the assertion from every setup, including the link into the state repository, where it catches a real mistake. I compared the texts and didn't run the two setups.
- Response: Fixed. C70 checks for a new `.gitignore` only in the three setups that involve the state repository. In the other three, the file is already there, and the case checks that no new folder is created. O4 now says that a refusal creates nothing in the state repository.

### TR-065 · MAJOR · fixed

No case has one push address accept the rest of the state while another refuses it.

- About: O40, O43, C71
- Evidence: test-plan.md § Obligations O43 says "The store never says nothing was pushed after a push that worked", and O40 says the rest "reaches each address that accepts it". plan.md § One store run says "If one fails, it still tries the others, as git does today, and exits 1". In C71, both recorded addresses accept the push. C57's unreadable address stops the store before any push.
- Why it matters: The store now makes a separate push to each address. Code that stops at the first failure, exits 0, or says nothing was pushed after the first address took the commit passes every case.
- Response: Fixed. C71 has two more runs where one address refuses the push, first the first address and then the second. The other address gets the commit, the store doesn't print that nothing was pushed, and it exits 1. C71 and O40 name each other.

### TR-066 · MINOR · fixed

C67's new run doesn't say how the store ends.

- About: O44, C67
- Evidence: test-plan.md § Cases C67 says "The store doesn't move that branch, and the local commit is still on it", and gives no exit code. plan-review.md PR-070 says "today's store stops there with a failed push", and tasks.md T024 says to "stop, and exit 1 as today's store does".
- Why it matters: A store that leaves the branch alone, pushes nothing, and exits 0 passes, and the user believes the state was backed up.
- Response: Fixed. In that run, C67 expects the store to print today's failure line and exit 1.

## Disagreements

1. C16 stops the push for every unpushed commit that holds a report, and exits 1 even with sync off. FR-015 says the store exits 0 when sync is off. I read FR-015 as covering new reports that stay local, and FR-012 as covering a push that stops, so this isn't a gap.
2. plan.md gives each checkout an ID in its shared Git folder. Copying a checkout's whole folder also copies its ID, so the two look the same. I read the copy as the same project, since it has the same repository history.
3. The earlier report graded TR-013, TR-014, and TR-021 as MINOR. Their evidence hasn't changed. I raised them to MAJOR because each one leaves part of a spec requirement or a stated outcome with no check, which is how the skill defines MAJOR.
4. The earlier report expected the plan's Inputs to need new ids once the maintainer accepted the records. The records are accepted now, and every id in the table matches the files and the issue.
5. plan.md § Push addresses counts distinct addresses, while FR-008 says "exactly one push address". I read the same address listed twice as one address. Counting it as two would only keep the reports local.
6. FR-009 says the store pushes nothing if the push addresses changed since the check, while C66 expects the push to go ahead when they change after the store's last read. The store can't see that change, and the push still reaches only the checked address, so I read the two as consistent.
7. plan.md § Unpushed commits says where git puts the newline and the empty field in the file list. The parsing rule it gives doesn't depend on that. In a throwaway repository with git 2.43.0, a parser written from the rule returned every path with the right commit, for ordinary commits, empty commits, merges, and a file name that starts with a newline.
8. I tried to redirect a push made by a random name, in a throwaway repository with git 2.43.0. I used an added push address, rewrite rules for the exact address, for an empty string, and for `wfctl-`, `remote.pushDefault`, `branch.main.pushRemote`, a `remote.*` section, `remote.origin.mirror`, and rules set through `GIT_CONFIG_COUNT` and `GIT_CONFIG_PARAMETERS`. Every push reached only the checked address. C66 catches both wrong methods: a push by the remote's name went to the other repository in each of its two runs, and a push to the plain address did in the second.
9. The earlier report read a local commit to push as part of C69's setup. C68 and C69 both say so now.
10. plan.md step 4 says `_fetch_upstream` already works this way. At the coordinator's request, I read that one function. It asks the remote with `git ls-remote` and returns nothing when the branch is missing, whatever the tracking branch says.
11. FR-004 requires a refusal only when the private folder is inside the state repository. O4 also refuses when another repository doesn't ignore the path, or is broken. I read that as following from FR-003, since a repository above the folder MUST ignore its contents, and wfctl can't meet that rule by writing the report anyway.
12. FR-009 says to push nothing if the push addresses changed since the check, while C71 expects the second push to go ahead. The change comes after the store's last read, as in item 6, and both pushes reach only checked addresses, so I read the two as consistent.
13. C14's bundle is kept out either because it isn't on the list of files to send, or because nothing lists it yet. Both are correct. The case starts to catch a shared list once `kept-review-heads/heads.bundle*` is on the protected paths, which is the mistake tasks.md point 4 guards against.
14. O44 cites plan-review.md PR-070, which has no row in the plan's Inputs. The finding is adopted in tasks.md, and plan.md is deliberately unchanged, so I read the citation as enough.
15. C70 has the file each command writes already tracked, and `review hold` puts 6 random hex digits in its file name. I read the test as fixing those digits, so the name is known before the command runs.
16. C71 expects the store to name the address that refused the push. plan.md gives the exit code and says the other addresses are still tried, but doesn't give the line. I read the name as part of saying why the push failed, so this isn't a gap.

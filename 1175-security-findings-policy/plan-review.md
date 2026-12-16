# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 0dd59e1fba32608fb43730733e89864f341ec140 | technical strategy |
| spec.md | 55c002c342d4b222ed05b62ae08bea1b96ad07fb | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2e2bf063f6dd9dc1fd92be56dab72d3485c93407 | design-record index |
| research.md | 3ec6edce24b22e929941273e4fdd2e889d1be73f | planning evidence |
| data-model.md | 4c749365f741e957d0ef106538380d0fdce56aa6 | data model |
| quickstart.md | e33e0d3d3025c77c1cf5b7a80675757d7246d4d2 | manual check |
| contracts/cli.md | 3049fe341a38c660158b61558f4d9c1ea648277f | contract |
| test-plan.md | 1f6d88e61b1f4d0d156a22b92fcd5c690576126d | test plan |
| testing-review.md | f3192dc4c6ab5e001e045a29f3574e744caa5c27 | testing review |
| docs/architecture/review-report-single-destination.md | fa3c9a2a43cd0339a439a83b224a1c8f572233a2 | architecture record, threat model, proposed |
| docs/architecture/review-report-sync-opt-in.md | b70ebd8830ef8e8b7cc133b506aa0835e2a8050b | architecture record that the one above replaces |
| docs/architecture/security-findings-filing-opt-in.md | f45b41c766d23c870564850c157ad86be41d582a | architecture record, amended |
| docs/architecture/state-commit-needs-own-repo.md | 3372ae121d0cef8253f090406b26f1ac9efc28d4 | architecture record, amended |
| docs/architecture/finding-records-beside-reports.md | bfa1aa83df44ba69853f61570b8b6918e81b8784 | architecture record |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e | design record |
| docs/architecture/design/1175-one-release-check.md | d751bf82b9769a1d629a8585666e374ae1b4f71d | design record |
| docs/architecture/design/1175-reports-join-after-push.md | 30801cac2bbd2d2643d7c086c5b53e126aef8dea | design record, proposed |
| plan-review.plan.md | 0ae8884bf362e396662068e0614fc4f5fe3ff5ed | base of this re-review |

## Review scope

- Reason: the maintainer asked that wfctl send reports only to the exact
  destination it verified, and the two findings left open were fixed
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`,
  `data-model.md`, `contracts/cli.md`, `test-plan.md`, `testing-review.md`,
  `review-report-single-destination.md`, and `1175-reports-join-after-push.md`
- Limit: the invoking session asked for a check of that correction and of PR-065
  and PR-068 only, since the maintainer asked not to restart the whole review. A
  new finding is reported only if the correction introduced it or it's a BLOCKER
- Read: the plan diff with the sections it changes, `spec.md` FR-009 and SC-002,
  the changed text in the other files above, and `test-plan.md` O43, C57, and C65
  to C69
- Unchanged inputs: the identities match the earlier report, so they weren't read
  again
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, verification and evidence,
  risk and recovery, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the change
  decides whether security findings leave the machine
- Existing code inspected: `wfctl/session/_state_store.py`, `Git`, `quiet_env`,
  and `check_remote` in `wfctl/_spec_store.py`, `without_git_location` in
  `wfctl/core/_paths.py`, and the remote guards in `tests/conftest.py`
- Checked in throwaway repositories with git 2.43.0: a small prototype that runs
  the store's own git runner with a random name. With rewrite rules for the exact
  address in the config, it listed, fetched from, and pushed to the recorded
  address, and the other repository stayed empty. An entry already in
  `GIT_CONFIG_COUNT` still applied, and the user's config didn't change
- Reviewers: one agent ran every lens in order. The testing review ran
  separately, and every `TR` finding in it is fixed

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 2

No BLOCKER findings identified in this review. PR-065 and PR-068, the two findings
that were open in the earlier report, are now fixed. Two findings are new, PR-069
and PR-070, and the correction caused both.

The store can be built this way with the code it has today. Neither open finding
lets a report reach an address that wasn't checked.

## Findings

### PR-001: Some of a reviewer's files don't count as sensitive and can still be pushed

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Which files are sensitive`: holds the fix
  - `data-model.md §Sensitive path`: a path is sensitive only inside `reviews/<group>/runs/<number>/` or `held-findings/`
  - `data-model.md §One store run` steps 1 and 2: the store copies "this project's files in the private folder", with no link to that rule, and steps 5 and 7 list only sensitive paths
  - `review-report-sync-opt-in.md §Decision`: this project's files leave only if both checks pass
  - A state dir can hold a reviewer's scratch files outside a numbered run folder, such as probe scripts and their output, and reports an older wfctl saved directly under `reviews/`
- Finding: A security reviewer's probe script is in the run's parent folder, so the path rule reads it as ordinary state. This leaves two ways out. First, a file like this in the state dir is staged and pushed with sync off. Second, with sync on, the store copies it from the private folder and commits it, and the check before the push doesn't list it. If the remote has become public by then, the store pushes it.
- Why it matters: These files can show how to exploit a defect nobody has fixed. The plan calls the rule safe because it names what can sync, but it does that only inside a numbered run folder.
- Suggested response: Fixed. Every path under a `reviews/` folder is now sensitive unless it's one of six exact paths, and one function covers the copy, the staging, and the check before the push.
- Corroborated by: security and reliability, adversarial implementation

### PR-002: An edited old report stops every later push

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`: holds the fix
  - `spec.md §FR-013`: if no unpushed commit holds reports, the store pushes the rest of the state
  - `research.md §R2`: an edited tracked report stays uncommitted, git refuses the rebase, and "No wfctl command edits those files after this change"
  - `wfctl/evidence/_findings.py` `_withhold_elsewhere`: rewrites another run's `findings.json` at the path it was read from
  - `data-model.md §One store run` steps 2 and 3: the store's own copy overwrites tracked files
  - `wfctl/session/_state_store.py` `_rebase`: runs with `--no-autostash`
- Finding: The claim in R2 doesn't hold. `wfctl review findings` can edit an older run's `findings.json` in the state dir. The store's copy can also leave a tracked report changed if the commit then fails and the next run isn't allowed to sync. A user who upgrades with an uncommitted edit to a tracked report starts in the same state. In each case the store unstages the edit and leaves it in the working tree. Once another machine pushes, every rebase fails.
- Why it matters: The user's session state stops being backed up, and the message gives git's reason without naming the report. The plan accepts this for an edit the user makes, but FR-013 makes no exception, and wfctl can cause it.
- Suggested response: Fixed. wfctl no longer edits the copy in the state dir, and the store can rebase over an edited report when nothing conflicts. A throwaway repository confirmed the rebase. PR-037 describes what happens when the rebase stops.
- Corroborated by: adversarial implementation, risk and recovery

### PR-003: The copy can overwrite a newer report or restore a deleted one

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends`: holds the fix
  - `plan.md §What the copy does when the state repository already has the file`: the store copies content the history has never held at that path, and "An older private copy never replaces a newer one that came from another machine"
  - `spec.md §User Story 2`: reports reach the user's other machines
- Finding: The rule now covers a deleted report and an older copy that was already sent. It doesn't cover an older copy that was never sent. Suppose machine A records `findings.json` again while GitHub doesn't confirm the remote, so that version stays local. Machine B then records a newer version and pushes it. Once machine A has fetched B's version, its next store finds that its own older version isn't in the history, and copies it over B's.
- Why it matters: A newer finding record is lost with no conflict, including a security mark it added. The deletion the clarification describes doesn't last when sync is on.
- Suggested response: Fixed. The store never copies a report to a path the state repository's history has held. When both machines add the same path before either one fetches, the rebase stops on a conflict instead, as PR-050 describes.
- Corroborated by: adversarial implementation

### PR-004: A run number can point at reports from a different run

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Run numbers`: holds the fix
  - `data-model.md §Private folder` rule 1: `WFCTL_STATE_DIR` doesn't change the private path
  - `data-model.md §ReviewFolders`: `find` checks the private folder first
  - `wfctl/_review.py` `start`: the next number comes from the run folders in the state dir, and `mkdir` guards only that folder
  - `wfctl/_review.py` `judge`: a report counts when it names the run's head and ends with a verdict
- Finding: The state dir chooses the run number, but the private folder holds the reports, and the two can fall out of step. If a user runs a review with a pinned state dir and another without it, both are run 001 and share one private folder. The same happens if the state dir is deleted and the private folder stays. `relay` then refuses with "already has a report". If the head hasn't changed, the old reports complete the new run. A pinned state dir also serves several branches, so one branch can find another's run and look for its reports in the wrong private folder.
- Why it matters: `review check` could mark a run complete when none of its reviewers ran, and the PR check trusts that result.
- Suggested response: Fixed. `review start` takes the next number after the highest in either folder and refuses a private run folder that exists. The round count and the blocker check in `_review.py` read a list of runs, so a gap in the numbers doesn't change them.
- Corroborated by: adversarial implementation, security and reliability

### PR-005: Two clones with the same folder name count as one project

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md §Two checkouts with the same folder name`: holds the fix
  - `spec.md §FR-010`: the store sends only the current project's reports
  - `review-report-sync-opt-in.md §Must keep catching` I7
  - `research.md §R6`: the project is the first folder under `$XDG_STATE_HOME/wfctl`
  - `wfctl/core/_paths.py` `project_name`: the name is the main checkout's folder name
- Finding: `~/work/api` and `~/oss/api` are both the project `api`. If one of them turns sync on, a store run from it sends the other's reports. The check before the push passes them too, since it compares the same name.
- Why it matters: A project that never allowed sync has its reports pushed, which FR-010 and I7 rule out. The remote still has to be private, so the exposure is limited to people who can read that repository. No record lists this form as accepted.
- Suggested response: Fixed. The `.checkouts` file keeps a shared branch folder local. The case the plan leaves open is PR-026.
- Corroborated by: architecture and boundaries, security and reliability

### PR-006: The first check doesn't say which remote it asks about

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Which remote the first check asks about`: holds the fix
  - `data-model.md §One store run` step 1: the store gets a `Release` before it stages anything
  - `wfctl/session/_state_store.py` `store_state`: reads the remote and the upstream branch after the commit, and treats some upstreams as none
  - `spec.md §FR-008`: every push address has to be private
  - `contracts/cli.md §wfctl store state`: no line covers sync on with no upstream
- Finding: The plan doesn't say that the remote lookup moves ahead of the copy, or what `Release` answers when there's no upstream. With no addresses, "every address is private" is true by default in a plain `all()` check, so the store would copy and commit the reports.
- Why it matters: The reports would then sit in a commit in a repository with no confirmed remote, which FR-008 rules out. The check before a later push still stops wfctl from sending them to a public remote, but the user is left with a commit that blocks every push.
- Suggested response: Fixed. The remote is found first, and no address means not confirmed. The values it needs are in git config before the commit, so `store_state` can read them earlier.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-007: Reviewer skills still look for `run.json` in the reports folder

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Skill changes`: holds the fix
  - `plan.md §Skill changes`: names only `resolving-engineering-findings` and `fanning-out-code-review`
  - `wfctl/agents/skills/reviewing-security/SKILL.md §What you're given`: the reviewer gets its id and the reports folder, and reads `run.json` there
  - `wfctl/agents/skills/testing-review/SKILL.md`: the run record is `<reports folder>/run.json`
  - `wfctl/agents/skills/writing-an-issue/SKILL.md`: a held finding is reported and filed nowhere else
  - `spec.md §FR-021`
- Finding: After the move, the reports folder has no `run.json`. A reviewer that follows its own skill can't find the head or the commits to review. The skill that reports a held finding also doesn't mention `wfctl review hold`.
- Why it matters: The security group runs on every branch. Its reviewers would have to guess the commits or write a report that doesn't count.
- Suggested response: Fixed. The table lists every shipped skill that reads `run.json` from the reports folder, and both places in `writing-an-issue`.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-008: `trunk_allows` can't give the reasons the store needs

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Which remote the first check asks about`: holds the fix
  - `plan.md §Which remote the first check asks about`: `trunk_allows` returns on, off, invalid, or unreadable, and the store prints the reason for the last two
  - `wfctl/_review.py` `trunk_security_findings`: refuses a detached HEAD or the trunk's own checkout before it reads the key
- Finding: The four answers and the separate wording fix most of this. The plan doesn't say which answer a detached HEAD or the trunk's own checkout gives. If it's unreadable, a user who never turned sync on sees a line on each store run from the `main` checkout.
- Why it matters: The line is noise for a user who never opted in, and it describes the wrong action.
- Suggested response: Fixed. A detached HEAD and the trunk's own checkout count as off unless the trunk sets the key to `true`.
- Corroborated by: adversarial implementation

### PR-009: Two constraints contradict the store run the plan describes

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Technical Context`: holds the fix
  - `plan.md §Technical Context`: at most two GitHub calls in one run, and the store never rewrites a commit it stops on
  - `spec.md §FR-008`: GitHub confirms every push address
  - `data-model.md §One store run`: a stop at step 7 can come after a rebase
- Finding: A remote with two push addresses needs four calls, not two. A run that stops at step 7 after a rebase has already given the commits new ids.
- Why it matters: An implementer who follows the limit of two could leave an address unchecked, and a test of either constraint as written would fail correct code.
- Suggested response: Fixed. The limit is now two checks with one call per push address. The check on unpushed commits runs before the rebase and needs no answer from GitHub.
- Corroborated by: requirements and traceability

### PR-010: The stopped push message has no project to name in a pinned state dir

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Unpushed commits`: holds the fix
  - `contracts/cli.md §wfctl store state`: one line for each project whose reports stopped the push
  - `research.md §R6`: paths in a pinned state dir don't name a project
- Finding: If `WFCTL_STATE_DIR` is set and an unpushed commit holds an old report, the push stops, but wfctl can't fill in `<project>`. Running the store from another project doesn't help either.
- Why it matters: The user can't tell which project's reports stopped the push, or how to clear it.
- Suggested response: Fixed. In a pinned state dir, the message names the commit in place of the project.
- Corroborated by: adversarial implementation

### PR-011: No case runs the real GitHub lookup (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001, about O9, C11, C12, C13, C17
  - test-plan.md § Assumptions says "A supplied answer stands in for GitHub's in every automated test", and § Completion criteria asks for no live check. spec.md FR-008 says "Every other answer, including no answer, means no", and research.md R5 sets the exact call: `gh api --hostname github.com`, the network timeout, and only `private` allowed. Also, `tests/conftest.py` fails any store test whose remote isn't a path under `tmp_path`, so a store test can't use a GitHub address. The plan doesn't say where C13 and C17 supply the answer, or whether address parsing still runs in them.
- Finding: TR-001: No case runs the real GitHub lookup.
- Why it matters: If the lookup reads a failed `gh` as private, crashes when `gh` isn't installed, or leaves out `--hostname`, every planned case still passes, because each one replaces the lookup.
- Suggested response: Fixed. C35 runs the real lookup with a fake `gh` and checks the answers, the arguments, and the timeout. plan.md § The GitHub lookup says where store tests supply the answer, and the completion criteria ask for a live check of a private and a public repository.
- Corroborated by: testing review

### PR-012: The setting and project cases can pass because the remote is refused (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002, about O7, O8, O11, O12, O20, O25, C9, C10, C14, C15, C22, C29
  - test-plan.md § Cases C10 says the branch's own setting keeps "the reports local" and names no remote answer. C9, C22, and C29 don't either, and C14 and C15 don't say that sync is on. quickstart.md step 5 says "A bare repository isn't on GitHub, so the reports stay local". review-report-sync-opt-in.md I7 needs "a project that allows sync".
- Finding: TR-002: The setting and project cases can pass because the remote is refused.
- Why it matters: In a throwaway repository, an unconfirmed remote keeps the reports local by itself. Code that honors the branch's own setting (E1) would pass C10, and code that copies every project's reports once sync is on (I7) would pass C14. Failing before the change doesn't catch this, since today's store pushes every report.
- Suggested response: Fixed. C9, C10, C14, C15, C22, and C29 now set the lookup's answer to private, and C14 and C15 set sync on. C9, C10, and C29 have a control that sends the reports, and C14 and C15 check that the current project's copied reports are in the commit. C17 is the control for C22.
- Corroborated by: testing review

### PR-013: No case shows a held finding staying local when the store runs (TR-003)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003, about O22, C7, C25
  - test-plan.md § Obligations O22 covers only that `wfctl review hold` saves the details and prints the path. spec.md User Story 4, scenario 2 says "Given sync is off, When the state store runs, Then the held finding stays local", and no obligation traces it. data-model.md § Sensitive path lists `held-findings/` as its own case.
- Finding: TR-003: No case shows a held finding staying local when the store runs.
- Why it matters: A path rule that covers only `reviews/` would pass every planned case. A held finding already in the state repository or in an unpushed commit would then be pushed as ordinary state.
- Suggested response: Fixed. O31 traces User Story 4, scenario 2, and C39 covers a held finding in the private folder, one staged in the state repository, and one in an unpushed commit.
- Corroborated by: testing review

### PR-014: Agent sign-off reads reports, and neither C5 nor C32 covers it (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-004, about O5, O28, C5, C6, C32
  - test-plan.md § Cases C5 lists `review check`, `review findings`, `relay`, the brief, and `measure`. spec.md FR-005 says "Every command that reads reports". `last_run_blocker` in `wfctl/_review.py` also reads each report, for `wfctl review agent-sign-off` and for `review start` at the round cap. C32 looks for a module that "joins a path under `reviews/`", but this reader joins `<id>.md` onto a run's folder, as design/1175-review-folders-value.md § Verified says, and data-model.md keeps `Run.path` in the state dir.
- Finding: TR-004: Agent sign-off reads reports, and neither C5 nor C32 covers it.
- Why it matters: If this reader is missed, it looks only in the state dir and reports "no report that counts" for a finished run, so an unattended run stops. plan.md Risk 2 relies on C32 to catch a missed reader, and C32 would pass.
- Suggested response: Fixed. C5 and C6 cover `review agent-sign-off` and `review start` at the round cap. C32 also refuses a glob under `reviews/` and a report name joined onto a run's folder.
- Corroborated by: testing review

### PR-015: The walkthrough never runs the changed finding skill (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-005, about O23, C26, C27, P7, P11
  - test-plan.md § Cases C27 is "one review run with a Claude and a Codex reviewer". plan.md § Skill changes rewrites `resolving-engineering-findings` step 6 to use `wfctl review hold`, and adds a scratch file path for when the worktree guard refuses the command. docs/architecture/testing-policy.md says the author "exercises what changed".
- Finding: TR-005: The walkthrough never runs the changed finding skill.
- Why it matters: A review run with no refused security finding never reaches that step. An instruction that the guard blocks, or that loses the details, would pass C26, which checks only the skill's text.
- Suggested response: Fixed. C27 follows the finding skill with a refused security finding, with plain details and with details the worktree guard blocks, and checks `held-findings/` and the scratch file.
- Corroborated by: testing review

### PR-016: Two messages and their exit codes have no check (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006, about O7, O13, C9, C16, SC-005
  - test-plan.md § Obligations O7 says only "keeps the reports local", and O13 only that the push stops and "the commit is unchanged". contracts/cli.md gives the invalid setting an `ℹ` line with the reason and exit code 0. spec.md User Story 3, scenario 1 says the store "names the reports, says the user decides what to do with the commit, and exits 1". C30 checks only the project's name.
- Finding: TR-006: Two messages and their exit codes have no check.
- Why it matters: A store that stops a push with no reason, or exits 0 after pushing nothing, would pass C16. A worktree removal could then lose a backup with no warning.
- Suggested response: Fixed. O7 and O13 now state the printed line and the exit code, and C9 and C16 check both.
- Corroborated by: testing review

### PR-017: No case has reports and sync off while checking that GitHub isn't called (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-007, about O16, C7, C18, SC-003
  - test-plan.md § Cases C18 is "with no reports, the lookup is never called", and O16 cites SC-003. spec.md SC-003 also covers a user who has reports and never turns sync on: "no call to GitHub, unless an unpushed commit already holds reports".
- Finding: TR-007: No case has reports and sync off while checking that GitHub isn't called.
- Why it matters: A release check that asks GitHub before it reads the setting would pass C7 and C18, and every default user with a review would contact GitHub on each store run.
- Suggested response: Fixed. C7 and C8 have reports in the private folder and fail if the lookup is called. C17 checks that it ran twice for one address.
- Corroborated by: testing review

### PR-018: The unpushed commit check is never tested on a first push (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-008, about O13, C16
  - test-plan.md § Cases C16 lists three commit shapes, and none is a first commit or a branch the remote doesn't have yet. research.md R3 says "If the upstream branch doesn't exist yet, the range is every commit on the branch", and adds `log.showRoot=true` because a user's `false` "hides every file in the first commit". It also adds `-m` and `--no-renames` for two more gaps.
- Finding: TR-008: The unpushed commit check is never tested on a first push.
- Why it matters: On a first push after an upgrade, a range built from a missing upstream could fail or come back empty, and the store would publish every old report.
- Suggested response: Fixed. C37 covers a first push whose root commit holds a report with `log.showRoot=false`, a merge commit, and a rename.
- Corroborated by: testing review

### PR-019: The address cleaning case covers one form, away from the printed line (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009, about O18, C20
  - test-plan.md § Cases C20 tests only `https://user:token@github.com/o/r.git`, at unit level. spec.md FR-016 says wfctl removes "any username or token", and contracts/cli.md says this holds for "An address in any line".
- Finding: TR-009: The address cleaning case covers one form, away from the printed line.
- Why it matters: A token given alone, as in `https://<token>@github.com/o/r.git`, could still print. So could the address in a store line that never calls the cleaning function.
- Suggested response: Fixed. C20 covers four address forms and checks the whole output of `wfctl store state`. How that run gets past the test guard is TR-023.
- Corroborated by: testing review

### PR-020: `wfctl review hold` has only its success case (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010, about O4, O22, C4, C25
  - test-plan.md § Cases C25 covers a save and a second save. contracts/cli.md says the command "exits 1 and saves nothing if the title or the details are empty, or if the private folder is inside the state repository". C4 doesn't name which writing commands it runs.
- Finding: TR-010: `wfctl review hold` has only its success case.
- Why it matters: An empty standard input could print `✓ held finding 001`, and the agent would believe the details were saved. A hold that skips the folder check would write the details into the state repository.
- Suggested response: Fixed. C36 covers an empty title and empty details, and C4 names the four commands that write.
- Corroborated by: testing review

### PR-021: C10 covers two of the protections FR-007 asks for (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011, about O8, C10
  - test-plan.md § Cases C10 covers the branch's own setting and `set-head`. spec.md FR-007 asks for "the same protections as `file_security_findings`", and its Edge Cases say a store run from the main branch's own checkout keeps reports local. `trunk_security_findings` also refuses a detached HEAD, a clone that doesn't fetch every branch, and a branch whose `wfctl.json` names a local `trunk`. C23 shows none of this for the new setting.
- Finding: TR-011: C10 covers two of the protections FR-007 asks for.
- Why it matters: A branch could turn sync on through its own `trunk` key, and C10 would pass.
- Suggested response: Fixed. C10 adds the main branch's own checkout, a detached HEAD, a narrow fetch, and a branch whose `trunk` key names a local branch.
- Corroborated by: testing review

### PR-022: C7 doesn't check the review files that should still sync (TR-012)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-012, about O14, C7
  - test-plan.md § Cases C7 checks that the handoff is pushed. data-model.md § Sensitive path says `run.json`, `sign-off.json`, and `last-reviewed.json` still sync.
- Finding: TR-012: C7 doesn't check the review files that should still sync.
- Why it matters: A path rule that holds back everything under `reviews/` would pass.
- Suggested response: Fixed. C40 checks that `run.json`, `sign-off.json`, and `last-reviewed.json` reach the upstream.
- Corroborated by: testing review

### PR-023: C21 doesn't check whose reports are counted (TR-013)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C21: holds the fix
  - `testing-review.md` TR-013, about O19, C21
  - test-plan.md § Cases C21 says "the line about them prints". spec.md FR-017 asks for "the count of this project's reports", only while the project doesn't allow sync.
- Finding: TR-013: C21 doesn't check whose reports are counted.
- Why it matters: A count that includes another project's reports would pass.
- Suggested response: Fixed. C21 has old reports from two projects, checks that the line counts only the current project's, and checks that it doesn't print with sync on.
- Corroborated by: testing review

### PR-024: C13 changes only GitHub's answer (TR-014)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C13 and C65: hold the fix
  - `testing-review.md` TR-014, about O10, C13
  - test-plan.md § Cases C13 changes the answer "from private to public". spec.md FR-009 says the store runs "both checks" again right before it pushes.
- Finding: TR-014: C13 changes only GitHub's answer.
- Why it matters: A second check that reuses the first reading of the setting would pass.
- Suggested response: Fixed. C13 also turns the setting off on the trunk, and C65 adds a push address after the first answer.
- Corroborated by: testing review

### PR-025: The Inputs table leaves out a record this change amends (TR-015)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Assumptions`: holds the fix
  - `testing-review.md` TR-015, about Inputs
  - test-plan.md § Inputs doesn't list docs/architecture/finding-records-beside-reports.md. design.md lists it fourth among the records, and plan.md's first delivery step amends it.
- Finding: TR-015: The Inputs table leaves out a record this change amends.
- Why it matters: If that record's wording changes, such as through #1182, no check shows that the test plan is out of date.
- Suggested response: Fixed. It says why `finding-records-beside-reports.md` has no row: this change edits the record, and the plan contract gives such a file no row.
- Corroborated by: testing review

### PR-026: The plan leaves one case of FR-010 unprotected, and nobody has accepted it (TR-016)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §One store run`: holds the fix
  - `testing-review.md` TR-016, about O11, O36, Escalations
  - test-plan.md § Escalations says "None", and O36 says a branch folder two checkouts wrote to "stays local". plan.md § Two checkouts says "One case is left": an unpushed commit from an older wfctl can hold both checkouts' reports, and if one allows sync, "the store pushes that commit". It adds that the maintainer "hears about this case when the plan's review is reported". spec.md FR-010 says the store sends "only the current project's reports", and the `Accepts` list in review-report-sync-opt-in.md doesn't have this case.
- Finding: TR-016: The plan leaves one case of FR-010 unprotected, and nobody has accepted it.
- Why it matters: Every planned case can pass while the store pushes reports from a project that never allowed sync. No source says that outcome is acceptable.
- Suggested response: Fixed. The store stops on every unpushed commit that holds a report, so a commit from an older wfctl is never pushed. C16 covers it, and no accepted risk is needed.
- Corroborated by: testing review, security and reliability

### PR-027: C44 has no case where the checkout file lets reports through (TR-017)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Two checkouts with the same folder name`: holds the fix
  - `testing-review.md` TR-017, about O36, C44
  - test-plan.md § Cases C44 tests only a folder that two checkouts wrote to. plan.md § Two checkouts says the store sends reports "only if that file names the current checkout and no other", and that wfctl adds "its checkout's path". It doesn't say whether a worktree records its own path or the main checkout's. `project_name` in `wfctl/core/_paths.py` treats all of a project's worktrees as one project.
- Finding: TR-017: C44 has no case where the checkout file lets reports through.
- Why it matters: If each worktree records its own path, a store run from another worktree of the same project keeps the reports local and exits 1. C17 would miss this if it uses one checkout. Code that reads a missing `.checkouts` file as permission would also pass.
- Suggested response: Fixed. The ID is in the shared Git folder, so every worktree of a checkout has the same one. C44 covers another worktree, a moved checkout, and a missing `.checkouts` file.
- Corroborated by: testing review

### PR-028: C41 doesn't check that the store clears its mark on an edited report (TR-018)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`: holds the fix
  - `testing-review.md` TR-018, about O33, C41
  - test-plan.md § Obligations O33 checks that the rest of the state is pushed and the edit is kept. plan.md § Edited reports says the store "clears the mark on every way out". In a throwaway repository, the `--assume-unchanged` mark was still set after a rebase that worked and after one git refused, and `git status` no longer listed the edited report.
- Finding: TR-018: C41 doesn't check that the store clears its mark on an edited report.
- Why it matters: A mark that's left behind hides the user's edit from git, and the next store doesn't see it. C41 would pass, since the edit is still on disk.
- Suggested response: Fixed. The store no longer sets a mark. C41 checks the content, `git status`, and the saved copy after each way the rebase can end.
- Corroborated by: testing review

### PR-029: No case rewrites an older run's finding record (TR-019)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C45: holds the fix
  - `testing-review.md` TR-019, about O2, O33, C2, C41
  - test-plan.md § Cases C2 checks that each file built from a report is written to the private folder. plan.md § Edited reports says this includes "when `wfctl review findings` rewrites an older run's record. It never edits the copy in the state dir." `_withhold_elsewhere` in `wfctl/evidence/_findings.py` writes back to the path it read.
- Finding: TR-019: No case rewrites an older run's finding record.
- Why it matters: C2 can pass with a new record while the older run's `findings.json` is still edited in the state dir, which is how wfctl itself causes the edited report PR-002 describes.
- Suggested response: Fixed. C45 rewrites an older run's record and checks the private copy, the state dir's copy, and the readers.
- Corroborated by: testing review

### PR-030: C42 doesn't say whether the older private copy was ever sent (TR-020)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends`: holds the fix
  - `testing-review.md` TR-020, about O34, C42
  - test-plan.md § Obligations O34 says "an older private copy doesn't replace a newer report". plan.md § What the copy does copies a file if the history "has never held that content at that path". An older copy that was never sent, such as one written while GitHub didn't confirm the remote, is content the history has never held.
- Finding: TR-020: C42 doesn't say whether the older private copy was ever sent.
- Why it matters: C42 passes with an older copy that was sent before. With one that wasn't, and a newer report already fetched from another machine, the rule copies the older file over the newer one, which O34 says can't happen.
- Suggested response: Fixed. Whether the older copy was sent no longer matters, and C42 covers both.
- Corroborated by: testing review

### PR-031: C43 checks run numbers in one direction (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C43: holds the fix
  - `testing-review.md` TR-021, about O35, C43
  - test-plan.md § Obligations O35 says a new run never uses a number "that either folder holds". C43 deletes only the state dir. plan.md § Run numbers also says another branch's run in a pinned state dir reads as incomplete.
- Finding: TR-021: C43 checks run numbers in one direction.
- Why it matters: After an upgrade, the state dir holds runs and the private folder is empty. Code that counts only private folders would pass C43.
- Suggested response: Fixed. C43 has a run where only the state dir holds earlier numbers, and one with a second branch in a pinned state dir.
- Corroborated by: testing review

### PR-032: C40 has no near miss of a file name that can sync (TR-022)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C40: holds the fix
  - `testing-review.md` TR-022, about O32, C40, P1
  - test-plan.md § Cases C40 uses `probe.py`, `x`, and `r1.md`. plan.md § Which files are sensitive allows `run.json` only at `reviews/<group>/runs/<number>/run.json`, and "matches the whole rest of the path".
- Finding: TR-022: C40 has no near miss of a file name that can sync.
- Why it matters: A rule that allows any file named `run.json` or `sign-off.json` under `reviews/` would pass.
- Suggested response: Fixed. C40 has `run.json` in a scratch folder and `sign-off.json` in a run folder, and both stay local.
- Corroborated by: testing review

### PR-033: C20's command run would fail on the test guard (TR-023)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C20: holds the fix
  - `testing-review.md` TR-023, about O9, O18, C20
  - test-plan.md § Cases C20 runs `wfctl store state` with a non-GitHub address that has credentials. plan.md § The GitHub lookup says `tests/conftest.py` "refuses any other remote" than one under `tmp_path`. C20 is also the only case that names the command running with the real lookup.
- Finding: TR-023: C20's command run would fail on the test guard.
- Why it matters: As written, the test stops in the guard before it checks the output. No other case shows that the command passes the real lookup to `store_state`.
- Suggested response: Fixed. C20 uses the `real_remote` marker with an address that fails locally, and checks the line about GitHub.
- Corroborated by: testing review

### PR-034: No case checks what the store prints for a setting that's off, or the wording for sync (TR-024)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C7 and C10: hold the fix
  - `testing-review.md` TR-024, about O6, O7, C7, C10
  - test-plan.md § Cases C7 checks the push and the lookup, and C10 only that reports stay local. plan.md § Which remote says the store "prints nothing for off" and "never prints a line about filing findings". The current refusals in `wfctl/_review.py` say "file security findings from another branch".
- Finding: TR-024: No case checks what the store prints for a setting that's off, or the wording for sync.
- Why it matters: A user who never turned sync on could see a line on every store, or one about filing findings.
- Suggested response: Fixed. C7 checks that no line about reports prints, and C10 that no line mentions filing a finding.
- Corroborated by: testing review

### PR-035: No case sends a held finding with sync on (TR-025)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`: holds the fix
  - `testing-review.md` TR-025, about O15, O31, C39
  - test-plan.md § Cases C39 runs only with sync off. review-report-sync-opt-in.md § Decision says wfctl sends "Review reports and held security findings" if both checks pass.
- Finding: TR-025: No case sends a held finding with sync on.
- Why it matters: A copy step that skips `held-findings/` would pass every case, and the finding would never reach the user's other machines.
- Suggested response: Fixed. C54 sends a held finding from each of two machines with sync on, and checks that both reach the upstream.
- Corroborated by: testing review

### PR-036: Three cases name an obligation that doesn't list them (TR-026)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O17 and `§Cases` C44: hold the fix
  - `testing-review.md` TR-026, about O11, O17, C38, C44
  - test-plan.md § Cases says C38 shows O17, and O17's `Cases` cell leaves it out. O11's cell lists C44, and C44 shows only O36
- Finding: TR-026: Two references between obligations and cases go one way. The gaps for C17 and C40 are fixed.
- Why it matters: A reader who follows an obligation to its cases, or a case to its obligations, misses one.
- Suggested response: Fixed. O17 lists C38, and C44 shows O11.
- Corroborated by: testing review

### PR-037: Undoing a stopped rebase deletes the edit to a report

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`: holds the fix
  - `plan.md §Edited reports that are already tracked`: the store marks the report with `git update-index --assume-unchanged` before a rebase, and "The file's content isn't touched"
  - `plan.md §Technical Context`: the store never deletes a report
  - `wfctl/session/_state_store.py` `_rebase`: runs `git rebase --abort` when a rebase stops partway
  - A throwaway repository with git 2.43.0: a report was edited and marked, and both sides had changed another file. The rebase stopped on that file. After `git rebase --abort`, the report held its committed text and the edit was gone
- Finding: The plan's check covered a rebase that works. If the rebase stops on a conflict in any other file, the store undoes it, and git resets the marked report to the committed version. Today git refuses that rebase before it starts, so the edit survives.
- Why it matters: The store deletes report text with no copy left and no message. Two machines changing the same file, such as one branch's handoff, is enough to cause it.
- Suggested response: Fixed. The store saves the edit, undoes the rebase, and then restores the edit. A throwaway repository confirmed that this order keeps it. PR-049 covers a rebase that can't be undone.
- Corroborated by: risk and recovery, adversarial implementation

### PR-038: A store that is killed leaves its mark on a report

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`: holds the fix
  - `plan.md §Edited reports that are already tracked`: the store clears the mark on every way out
  - `wfctl/cli.py` `_store_state_at_removal`: the store runs while a worktree is being removed
  - A throwaway repository: with the mark still set, `git add -A` and `git status` no longer list the edited report
- Finding: A killed process can't clear the mark. The next store doesn't see the edit, so it doesn't mark or clear that report.
- Why it matters: Git hides the user's edit from then on, with no line that says so. Nothing is sent.
- Suggested response: Fixed. The store sets no mark. After a store is killed, the next one restores the saved copy, and C47 covers that. PR-049 covers the order of that restore.
- Corroborated by: adversarial implementation

### PR-039: The history check doesn't name the git options it needs

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends`: holds the fix
  - `plan.md §What the copy does when the state repository already has the file`: reads the history from `git log --raw`
  - `research.md §R3`: sets `log.showRoot=true`, `-m`, `--no-renames`, and `-z` for the other history check
  - A throwaway repository: `git log --raw` shortens object ids, quotes a path with `é`, lists nothing for a merge commit, and exits 128 in a repository with no commits
- Finding: With the plain command, a comparison with a full object id never matches, so every report is copied on every run. With `log.showRoot=false`, a deleted report from the first commit is copied again. The first store in a new repository has no history to read.
- Why it matters: Each gap brings back part of PR-003.
- Suggested response: Fixed. The plan gives the full command and treats a repository with no commits as an empty history. The command found a deleted file in a throwaway repository.
- Corroborated by: dependency and feasibility

### PR-040: Two new messages have no wording, and replaced rules remain

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §Sensitive path` and `§One store run`, `research.md §R2` to `§R4`, and `contracts/cli.md`: hold the fix
  - `plan.md §Rules that replace the planning files`: holds the current rules and says it wins over the three files below
  - `data-model.md §Sensitive path`: still limits the rule to numbered run folders
  - `data-model.md §One store run`, `research.md §R2` to `§R4`: still copy the reports before the commit, and use `-m` for unpushed commits
  - `contracts/cli.md §wfctl store state`: still sends the user to another project, and has none of the lines the plan adds
- Finding: The two messages now have wording, and `design.md §Recommended Direction` gives the new order. The three planning files still state the old rules. The invoking session said this stays open on purpose, and that the files are updated before tasks.
- Why it matters: An implementer who opens only `data-model.md` builds the path rule PR-001 described.
- Suggested response: Fixed. The three files follow the plan's rules and point to it for the detail. The old path rule, the copy before the commit, the `-m` command, and the line that sent the user to another project are gone. PR-068 covers one result they leave out.
- Corroborated by: requirements and traceability

### PR-041: A moved checkout stops its branches from syncing

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Two checkouts with the same folder name`: holds the fix
  - `plan.md §Two checkouts with the same folder name`: the file has to name the current checkout and no other
- Finding: If the user moves `~/api` to `~/work/api`, the project's name stays the same, but the file holds the old path and then both. Those branches never sync again, and every store exits 1 while sync is on.
- Why it matters: The line names a checkout that no longer exists, and the plan gives the user no way to clear it.
- Suggested response: Fixed. The ID moves with the checkout, and the line names the `.checkouts` file and what to delete.
- Corroborated by: adversarial implementation

### PR-042: The case left for the maintainer is wider than the plan says

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §One store run`: holds the fix
  - `plan.md §Two checkouts with the same folder name`: the case needs "a commit made before the upgrade"
  - `data-model.md §One store run` step 5: the check before the push matches a report to a project by name
- Finding: A commit made after the upgrade can do the same. Suppose one checkout allows sync and commits its reports, and the push fails. Its project then turns sync off. A store from the other checkout with that name, where sync is on, pushes the commit.
- Why it matters: The maintainer would decide PR-026 from a description that leaves out this form.
- Suggested response: Fixed. The store stops on every unpushed commit that holds a report, whichever checkout made it.
- Corroborated by: security and reliability

### PR-043: Reports that were already sent still cause a GitHub check

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends`: holds the fix
  - `spec.md §FR-014`: no call when there are no reports to send or check
  - `data-model.md §One store run` step 1: any file in the private folder gets a `Release`
  - `plan.md §What the copy does when the state repository already has the file`: skips content that was already sent
- Finding: The plan doesn't put the history check before the release check. With sync on, a store with nothing new to send still asks GitHub. If GitHub doesn't confirm the remote, the store says reports stayed local and exits 1, although every one was sent earlier.
- Why it matters: The private copies are never deleted, so this repeats on every run.
- Suggested response: Fixed. The store looks for reports to send before it asks for a release, and C49 covers it.
- Corroborated by: requirements and traceability

### PR-044: No case stops an earlier commit because of the setting or GitHub's answer alone (TR-027)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §One store run`: holds the fix
  - `testing-review.md` TR-027, about O10, O13, C13, C16, C46
  - test-plan.md § Cases C16 stops on "an unpushed commit holding a report" and doesn't say whether the commit has a trailer. C46 pushes a commit with the current ID, but only with sync on and a private answer
  - `plan.md §Two checkouts with the same folder name` 3: a commit with no trailer always stops the push
  - `spec.md §FR-012`: a commit whose report fails a check stops the push
  - `data-model.md §One store run` step 5: "If step 1 got none, get one now"
  - The trailer exists because the branch can keep an unpushed commit with reports in it. The store commits reports before it knows the push will work, so a failed push leaves one behind, and each later run has to work out who made it and whether it can still leave
  - A throwaway repository: a report commit built on top of the branch tip with a temporary index, and pushed by its ID, left the branch and the working tree unchanged when the push failed. When the push worked, `git merge --ff-only` moved the branch to it, with another file still edited
- Finding: TR-027: No case stops an earlier commit because of the setting or GitHub's answer alone. C16 can pass because its commit has no trailer.
- Why it matters: Suppose a push fails, and then the trunk turns sync off or the remote becomes public. The next run has nothing to copy. Code that asks again only when it copied something would push that commit, and every planned case would pass.
- Suggested response: Fixed. The store stops on every unpushed commit that adds or changes a report, whatever the setting or GitHub answers. C16 checks that in three runs and fails if the lookup is called.
- Corroborated by: testing review, security and reliability, scope and simplicity

### PR-045: C30 passes only when project B has no reports of its own (TR-028)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §One store run`: holds the fix
  - `testing-review.md` TR-028, about O26, C30
  - test-plan.md § Cases C30 has B's store stop on A's commit, "and A's store then pushes it"
  - `data-model.md §One store run`: commits in step 4 and checks in step 5, where every report "has to belong to this project"
  - `plan.md §Two checkouts with the same folder name` 3: every unpushed commit with a sensitive file has to carry the current checkout's ID
  - `state-commit-needs-own-repo.md §Considered`: every branch's folder shares one state repository, so two projects in it is the normal case
- Finding: TR-028: C30 passes only when project B has no reports of its own. If B also allows sync and has a report, B's store commits it before it stops on A's commit. A's store then stops on B's commit, and B's stops on A's.
- Why it matters: One failed push, such as while offline, can start this. Neither project can push again, so the rest of the state isn't backed up either, and the message sends the user from one project to the other. The project check alone causes it, so dropping only the trailer wouldn't fix it.
- Suggested response: Fixed. A failed push leaves no report commit on the branch, so neither project can stop the other. C50 covers two projects that both have reports.
- Corroborated by: testing review, risk and recovery

### PR-046: No case has a merge that brings in reports the upstream already holds (TR-029)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Unpushed commits`: holds the fix
  - `testing-review.md` TR-029, about O13, O14, C37
  - test-plan.md § Cases C37 has "a merge commit that adds a report" stop the push, and no case has a merge that shouldn't
  - `research.md §R3`: lists unpushed files with `git log -m`
  - `spec.md §FR-013`: the store pushes the rest of the state if no unpushed commit holds reports
  - A throwaway repository with git 2.43.0: after `git merge origin/main`, `-m` listed the upstream's report under the merge commit, and `-c` didn't. `-c` still listed a report the merge itself added, with the status `AA`, and one that came from an unpushed side branch
- Finding: TR-029: No case has a merge that brings in reports the upstream already holds. R3's command counts those reports as unpushed. The merge has no trailer, so the store stops on it.
- Why it matters: After one `git pull` that merges, every later store pushes nothing. With sync off this happens without the trailer too, since the check before the push finds a report that isn't allowed to leave.
- Suggested response: Fixed. The check uses `-c` in place of `-m`, and C48 merges an upstream that holds a report. A throwaway repository gave the same result in the third review.
- Corroborated by: testing review, dependency and feasibility

### PR-047: No case runs the store after every report was sent (TR-030)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §One store run`: holds the fix
  - `testing-review.md` TR-030, about O16, C18, C42
  - test-plan.md § Cases C18 calls the store "with no reports"
  - `plan.md §What the copy does when the state repository already has the file`: if nothing is left to copy and no unpushed commit holds a report, the store doesn't ask GitHub and exits 0
- Finding: TR-030: No case runs the store after every report was sent.
- Why it matters: Code that asks GitHub whenever the private folder has a report would pass. With sync on, every store would then call GitHub, and exit 1 while offline.
- Suggested response: Fixed. Step 3 stops before any network call when there is nothing to send, and C49 covers it.
- Corroborated by: testing review

### PR-048: The P5 row leaves out the trailer and the checkout file (TR-031)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families`: holds the fix
  - `testing-review.md` TR-031, about P5, O36, C46
  - test-plan.md § Failure families P5 lists only C10, E3, and S1
  - `plan.md §Two checkouts with the same folder name`: "An agent could write the trailer by hand"
  - `review-report-sync-opt-in.md §Accepts`: doesn't name it
- Finding: TR-031: The P5 row leaves out the trailer and the checkout file.
- Why it matters: A reader of P5 doesn't learn that the agent can change both inputs, or which checks still apply when it does.
- Suggested response: Fixed. The plan no longer uses a trailer. The P5 row names the `.checkouts` file and says the trunk and GitHub still decide.
- Corroborated by: testing review

### PR-049: Restoring an edit while a rebase is stopped lets the undo delete it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`: holds the fix
  - `plan.md §Edited reports that are already tracked` 2: the store restores the edit "on every way out" and then deletes the saved copy
  - `plan.md §Edited reports that are already tracked`: after a killed store, the next one restores the edit "before it stages anything"
  - `wfctl/session/_state_store.py` `_rebase` and `report_line`: if the undo fails, the store tells the user to run `git rebase --abort`
  - A throwaway repository: a rebase stopped, and a lock file made `git rebase --abort` fail. The edit was restored and the undo was run again. The report then held its committed text
  - test-plan.md § Cases C41 and C47: neither has a rebase that's still in progress when the edit is restored
- Finding: The plan covers a rebase the store can undo. It doesn't cover one that's still stopped when the edit is restored, which can happen when the undo fails or the store is killed partway through the rebase. In both cases, the saved copy is deleted after the restore, and the undo then resets the report.
- Why it matters: The user loses the edit by following the line wfctl prints. This is what PR-037 described, in a less common case.
- Suggested response: Fixed. The store restores the edit only when no rebase is in progress, and the next store checks for unfinished work first. C51 covers a failed undo and a killed store. PR-058 covers a second edit to the same report.
- Corroborated by: risk and recovery, adversarial implementation

### PR-050: Held findings from two machines can get the same number

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Held finding names`: holds the fix
  - `contracts/cli.md §wfctl review hold`: saves the details "as the next number under `held-findings/`"
  - `plan.md §Run numbers`: checks both folders for a run's number, and says nothing about a held finding's
  - `plan.md §What the copy does when the state repository already has the file`: never copies to a path the history has held, and reads that history before the store fetches
  - `review-report-sync-opt-in.md §Decision`: held findings are sent if both checks pass
  - A throwaway repository: two machines each committed a different `held-findings/001.md`, and the second one's rebase stopped on that file
- Finding: Each machine counts from its own private folder, so a laptop and a codespace on one branch both save a held finding as 001. If the second machine has already fetched the first one's, its finding is never sent, and the store says it "changed after" it was sent. If it hasn't fetched, the store commits the file and the rebase stops on a conflict.
- Why it matters: In the first case, deleting the codespace loses a finding the user was told had been sent. In the second, every later store stops on the same conflict until the user fixes it, so the rest of the state isn't backed up.
- Suggested response: Fixed. Each name has a random part, so two machines can't choose the same one. Step 7 also checks the history again after the fetch, and C54 covers two machines. PR-053 covers the missing test of step 7.
- Corroborated by: adversarial implementation, risk and recovery

### PR-051: The spec and the stopped push message still say the owning project can push an older commit

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Unpushed commits`: holds the fix
  - `spec.md §Clarifications`: if that project's checks pass, "its store pushes the commit"
  - `contracts/cli.md §wfctl store state`: for another project's reports, the reason says to run the store from that project
  - `plan.md §Two checkouts with the same folder name`: the store never pushes an older wfctl's commit that holds reports, even with sync on
  - `testing-review.md §Disagreements` 1: reads the plan's rule as a stricter check under FR-012
- Finding: The plan's rule is the safer one, and it's stated clearly. However, for a commit with no trailer, project B's store sends the user to project A, whose store stops on the same commit.
- Why it matters: The user follows the message and is stopped again, with a different reason.
- Suggested response: Fixed. The clarification in `spec.md` and the new message both say the user decides what to do with the commit. Neither one sends the user to another project.
- Corroborated by: requirements and traceability

### PR-052: The line about changed reports can be wrong, and it never clears

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends`: holds the fix
  - `plan.md §What the copy does when the state repository already has the file` 3: the store prints that reports "changed after they were sent, so the state repository has older versions"
  - test-plan.md § Cases C42: checks the line only for a report that was changed after it was sent
- Finding: The plan doesn't say how the store finds these reports. If it compares the private copy with the state repository's, the line also counts an older copy that was never sent, where the state repository has the newer version. A report the user deleted could count too.
- Why it matters: The user is told the opposite of what happened. The private copy stays, so the line prints on every store.
- Suggested response: Fixed. The store compares the two copies and skips deleted reports, and the line no longer says which version is newer. C42 checks all three.
- Corroborated by: adversarial implementation

### PR-053: No case has the fetch bring in a report at a path the store is about to send (TR-032)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C42: holds the fix
  - `testing-review.md` TR-032, about O34, C42
  - test-plan.md § Cases C42 starts with the newer report already "in the state repository". plan.md § One store run step 7 checks the list again after the rebase, "since the fetch can bring in a report another machine sent". C54 has two machines, but their files have different names.
- Finding: TR-032: No case has the fetch bring in a report at a path the store is about to send.
- Why it matters: Code that skips step 7 passes every case. In a throwaway repository, the path had no history before the fetch. The report commit was then built on the rebased branch, and the push replaced the other machine's newer report with the older private copy, with no message.
- Suggested response: Fixed. C42 has a newer report that is only on the remote when the store starts, and checks that the upstream keeps it.
- Corroborated by: testing review

### PR-054: No case has two push addresses where only one accepts the report commit (TR-033)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Push addresses` and `§One store run` step 8; `test-plan.md §Cases` C60: hold the fix
  - `testing-review.md` TR-033, about O37, C53
  - test-plan.md § Cases C53 has one remote that refuses the push. spec.md § Edge Cases says "The remote has several push addresses", and FR-013 says the store pushes the rest of the state. design/1175-reports-join-after-push.md assumes that a push the remote refuses leaves nothing there.
- Finding: TR-033: No case has two push addresses where only one accepts the report commit.
- Why it matters: That assumption fails with two addresses. In a throwaway repository, the fetch address refused the report commit and the second address accepted it. The push still exited 1, so the store would print that the reports stayed on this machine. The second address then refused the push without the reports, and the next store's new report commit, as a non-fast-forward. It would refuse every later store too, so that copy of the state stops being backed up.
- Suggested response: Fixed. The maintainer limited report sync to one push address, so a report commit never goes to two. C60 checks that two private addresses get the rest of the state and no report.
- Corroborated by: testing review, risk and recovery

### PR-055: No case checks the user's index after a report commit that wasn't pushed (TR-034)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C13 and C53: hold the fix
  - `testing-review.md` TR-034, about O39, O37, C13, C53, C55
  - test-plan.md § Obligations O39 says sending reports "leaves the user's staged changes and branch usable". C13, C17, C53, and C55 check the branch, and none checks what's staged. plan.md § One store run step 9 uses a temporary index "so the user's index, files, and branch don't change".
- Finding: TR-034: No case checks the user's index after a report commit that wasn't pushed.
- Why it matters: Code that builds the commit in the user's own index passes every case. After a refused push, the reports stay staged. If the user then runs `git commit`, the reports join the branch, and every later store stops on that commit.
- Suggested response: Fixed. Both check that nothing is staged after the store and that an edited report keeps its edit.
- Corroborated by: testing review

### PR-056: No case puts a file in the private folder that the store has to leave out (TR-035)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends` rule 1; `test-plan.md §Cases` C14: hold the fix
  - `testing-review.md` TR-035, about O11, O34, C14, C52
  - test-plan.md § Cases has no link and no file outside the sensitive paths in the private folder. plan.md § Which reports the store sends, rule 1, says "It's a regular file, its path is sensitive". It also says wfctl never sends `.checkouts`, which holds each checkout's path.
- Finding: TR-035: No case puts a file in the private folder that the store has to leave out.
- Why it matters: plan.md builds the commit with `git hash-object -w`, which read through a link in a throwaway repository and stored the target's content. A link to another project's report, or a linked run folder, would send that project's report (I7). Code that sends everything in the folder would also pass.
- Suggested response: Fixed. C14 has a linked report, a linked run folder, and the `.checkouts` file, and none of them reaches the upstream. The plan's rule now leaves out links.
- Corroborated by: testing review

### PR-057: No case has an unpushed report in a pinned state dir (TR-036)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C16: holds the fix
  - `testing-review.md` TR-036, about O13, O26, C16, C30, C31
  - test-plan.md § Cases C31 is the only store case with a pinned state dir, and it checks only new reports. plan.md § Unpushed commits says that there, "where the path names no project, the line gives the commit instead". The paths also start at `reviews/`, with no project or branch before it.
- Finding: TR-036: No case has an unpushed report in a pinned state dir.
- Why it matters: A path rule that expects a folder before `reviews/` passes every case. After an upgrade, a user with a pinned state dir would then publish the old reports in an unpushed commit. Code that reads the project from the path could also crash instead of printing the line.
- Suggested response: Fixed. C16 has a run in a pinned state dir, and checks that the push stops and the line names the commit.
- Corroborated by: testing review

### PR-058: C47 doesn't say whether the store with a new edit also has to rebase (TR-037)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Edited reports that are already tracked`; `test-plan.md §Cases` C47: hold the fix
  - `testing-review.md` TR-037, about O33, C47
  - test-plan.md § Cases C47 says that with a new edit, the next store "changes neither and prints the saved copy's path". plan.md § Edited reports saves an edit under one folder for each state repository before a rebase. It doesn't say what happens if that folder already holds a saved copy of the same report.
- Finding: TR-037: C47 doesn't say whether the store with a new edit also has to rebase.
- Why it matters: The first store was interrupted because the remote had moved, so the next one usually has to rebase too. If it saves the new edit to the same place, it overwrites the first one. O33 says the edit is kept.
- Suggested response: Fixed. Each save gets its own folder, and C47 moves the remote as well and checks that both edits still exist.
- Corroborated by: testing review

### PR-059: Signing the report commit has no obligation or case (TR-038)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §One store run` step 9; `test-plan.md §Cases` C58 and O41: hold the fix
  - `testing-review.md` TR-038, about O39, C17
  - test-plan.md § Obligations doesn't mention signing. plan.md § One store run step 9 says the store "signs the commit if `commit.gpgSign` is on", and doesn't say what happens if signing fails.
- Finding: TR-038: Signing the report commit has no obligation or case.
- Why it matters: `git commit-tree` ignores `commit.gpgSign`. In a throwaway repository with the setting on, it exited 0 and made an unsigned commit. A remote that requires signatures would then refuse every report.
- Suggested response: Fixed. The plan passes `-S` and says what happens if signing fails, and C58 covers both.
- Corroborated by: testing review

### PR-060: C52 doesn't say whether the line with the count prints (TR-039)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C52: holds the fix
  - `testing-review.md` TR-039, about O34, C52
  - test-plan.md § Cases C52 checks only that the report stays out. plan.md § Which reports the store sends counts a file that "rule 2 or 3 left out" if its content differs, and C42 covers only rule 2.
- Finding: TR-039: C52 doesn't say whether the line with the count prints.
- Why it matters: A reader of C52 can't tell that an untracked report is counted and an ignored path isn't.
- Suggested response: Fixed. C52 says the line counts the untracked report if it differs, and never the ignored path.
- Corroborated by: testing review

### PR-061: A push address that differs from the fetch address can receive old reports

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Push addresses` and `§One store run` steps 5 and 6; `test-plan.md §Cases` C56, C57, and C63: hold the fix
  - `plan.md §Unpushed commits`: lists files in `<upstream>..<commit>`, and the upstream is the branch at the fetch address
  - `plan.md §One store run` step 8: if the release check refuses, the store pushes the branch without the new reports
  - `wfctl/session/_state_store.py` `_call_remote`: git pushes to every push address the remote lists
  - `review-report-sync-opt-in.md §Must keep catching` I4: GitHub doesn't confirm one of several push addresses, such as after `git remote set-url --add --push origin https://github.com/o/public.git`
  - `spec.md` SC-001 and SC-002: no report reaches the remote by default, and all 10 forms keep the reports off it
  - `test-plan.md §Cases` C11, C12, C16, and C37: none has a push address that lacks reports the upstream already holds
  - A throwaway repository with git 2.43.0: the fetch address held an old report, and an empty second push address was added. The plan's command listed no report, the push exited 0, and the second address then held the old report
- Finding: The check finds what the fetch address lacks, but a push sends each address everything that address lacks. If the state repository's history holds old reports, a new push address receives all of them. This happens with sync off, and also when GitHub says the new address is public, since step 8 then pushes the branch anyway.
- Why it matters: Old reports in the history are the normal case after an upgrade, so adding the address I4 names publishes them. The store prints that it succeeded, or that the reports stayed on this machine.
- Suggested response: Fixed. The store checks what each push address lacks, before the rebase and again on the rebased commit. It pushes nothing if an address lacks an old report or wfctl can't tell. One repository under two addresses still works. PR-064 covers an address that changes after this check.
- Corroborated by: security and reliability, adversarial implementation

### PR-062: A user's git settings can hide a report from the two history commands

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Unpushed commits` and `§Which reports the store sends`; `test-plan.md §Cases` C37, C42, and C61: hold the fix
  - `plan.md §Unpushed commits` and `§Which reports the store sends`: both commands set `log.showRoot`, and neither one sets `log.showSignature` or turns off replace refs
  - `plan.md §One store run` step 9: the store signs its commits if the user does
  - A throwaway repository with signed commits and `log.showSignature=true`: git printed a `Good "git" signature` line before the first entry of each commit, inside the same `-z` field. In the history command, the first path no longer matched
  - A throwaway repository with a replace ref over the commit that added a report, which a later commit deleted: the plan's command didn't list the report, and the same command with `--no-replace-objects` did
- Finding: With signatures shown, the first file of each signed commit can't be read as a plain status or path. A replace ref hides a report that the push still sends.
- Why it matters: The history check can miss a report the user deleted, and the store could then send it again. The check on unpushed commits can miss one it should stop on. Both need an uncommon setup.
- Suggested response: Fixed. Both commands set the two options, and the store pushes nothing if the command fails or prints a status it doesn't know.
- Corroborated by: dependency and feasibility

### PR-063: A store during a review can send a half-written report for good

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Which reports the store sends` rule 5; `test-plan.md §Cases` C59: hold the fix
  - `plan.md §One store run` step 2: sends this project's private files, from every branch
  - `plan.md §Which reports the store sends` rule 2: never sends a path again once the history has held it
  - `plan.md §Which reports the store sends`: accepts this limit for a report wfctl writes again, and doesn't mention a reviewer that is still writing
  - `spec.md` introduction: removing any worktree runs the store
- Finding: If the user removes one worktree while another is in review, the store can send a report or `findings.json` before it's finished. The finished version is then never sent.
- Why it matters: The user's other machines keep the incomplete report. The finished one stays on this machine, and the line about differing reports counts it.
- Suggested response: Fixed. The store sends a run's files only once `run.json` has `completed_at`, which `wfctl/_review.py` already writes.
- Corroborated by: adversarial implementation

### PR-064: A push address that changes after the check can receive old reports

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §One store run`, the paragraph after step 12; `test-plan.md §Obligations` O10 and `§Cases` C65: hold the fix
  - `plan.md §One store run` step 5: works out what each push address lacks, and no later step before the pushes in steps 7 and 8 compares the list of addresses with the one it checked
  - `plan.md §One store run` step 8: refuses the reports if there's more than one push address, and then pushes the branch
  - `plan.md §One store run` step 10: reads the addresses again and pushes nothing if they changed, but only a run that has built a report commit gets there
  - `plan.md §Push addresses`: the push is `git push <remote> <commit>:<branch>`, which reads the addresses from the config when it runs
  - `spec.md §FR-012`: wfctl checks what each push address lacks
  - `test-plan.md §Cases` C65: adds an address after the first GitHub answer, with a private answer. No case changes the addresses before the push in step 7 or 8, or before the second push in step 11
  - A throwaway repository with git 2.43.0: the fetch address held an old report, so step 5 found nothing to stop. An empty second address was then added, and step 8's push by remote name sent the old report to it
- Finding: Step 5 checks one list of addresses, and the push can use another. If the user or another process adds or replaces a push address while the store reads an address or waits for GitHub, step 8 sees two addresses, refuses the new reports, and pushes the branch to both. The new address was never checked, so it receives every old report in the history. Step 7's push and the second push in step 11 have the same gap.
- Why it matters: The time between the check and the push includes network calls, so it can last several seconds or more. The change has to happen in that time, which is uncommon, but a report that reaches a public address can't be taken back. The plan already guards step 10 against the same change.
- Suggested response: Fixed. Right before each push in steps 7, 8, and 11, the store reads the addresses again and pushes nothing if they differ from the ones step 5 checked. C65 has a run with an old report in the history and a public first answer.
- Corroborated by: security and reliability, adversarial implementation

### PR-065: Step 11 has no answer when the address holds a commit this machine doesn't have

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §One store run` step 11 and `§Push addresses` rule 3; `test-plan.md §Cases` C57: hold the fix
  - `plan.md §One store run` step 11 and `test-plan.md §Cases` C53: now cover a commit this machine doesn't have, and a second push that fails
  - `plan.md §Push addresses` rule 4: before the push, an address git would rewrite again counts as "can't tell". Step 11 still doesn't say the same, and C53 has no case for it
  - A throwaway repository with git 2.43.0: `pushInsteadOf` sent the push to one address, and `insteadOf` rewrote that address to another. The push address held the new commit, and `git ls-remote <push address>` printed the other repository's older commit, which this machine had
- Finding: The part the title names is fixed. One case from the earlier finding is left. If git rewrites the push address again, step 11 reads a different repository. It then finds that the address doesn't hold the report commit, even if the push arrived before the timeout.
- Why it matters: The store would say the push failed after the reports reached the remote. They only reach the address GitHub confirmed, so nothing leaks. It needs two rewrite rules that chain and a push that times out, which is rare.
- Suggested response: Fixed. Step 11 reads the address by a random name, as the push does, so git can't rewrite it to another repository. The prototype read the recorded address with a rewrite rule for it in the config.
- Corroborated by: adversarial implementation

### PR-066: The delivery order doesn't wait for the new threat model

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Constitution Check` and `§Delivery order` 1: hold the fix
  - `plan.md §Constitution Check`: the gate "A security control has an accepted threat model" reads "Pass" and names `review-report-single-destination.md`, whose status is `proposed`
  - `plan.md §Delivery order` 1: asks the maintainer about `finding-records-beside-reports.md` and `1175-reports-join-after-push.md` only
  - `design.md §Boundaries and Ownership`: the new record is proposed, and the two amended records wait for the maintainer to accept them again
- Finding: The plan doesn't say when the maintainer accepts the new record and the two amended ones. That they're still proposed now is expected, and isn't the finding.
- Why it matters: An agent that follows the delivery order could write the release check against a threat model nobody has accepted, and find out only when the guard refuses the PR.
- Suggested response: Fixed. The gate reads "Open", and the maintainer accepts the new record and the two amended ones before any code.
- Corroborated by: architecture and boundaries

### PR-067: SC-003 doesn't name the new case where a user without sync sees a failure

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §SC-003`: holds the fix
  - `spec.md §SC-003`: a user who never turns sync on sees no new failure, "unless an unpushed commit already holds reports"
  - `spec.md §Edge Cases` and `§FR-012`: nothing is pushed if a push address lacks old reports the fetch address has, or can't be read while the history holds one
  - `plan.md §One store run` step 5: stops with exit 1 in both cases, whatever the setting, and never asks GitHub
- Finding: With sync off, a user whose second push address is empty or can't be read now gets exit 1, although the fetch address has every commit. SC-003's exception doesn't cover that. It also allows a GitHub call that the plan never makes.
- Why it matters: A test written from SC-003 alone would fail correct code. The maintainer's decision and FR-012 are clear, so nobody has to guess the behavior.
- Suggested response: Fixed. The exception is now a push that would send reports already in the history, or that wfctl can't check. The exception for GitHub is gone.
- Corroborated by: requirements and traceability

### PR-068: The planning files leave out a release check that changes its answer

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §One store run`, `contracts/cli.md §wfctl store state`, and `plan.md §One store run` step 10: hold the fix
  - `plan.md §One store run` step 10: if the setting or GitHub's answer changed, the store pushes nothing, prints why, and exits 1. It gives no wording for that line
  - `data-model.md §One store run`: lists "Reports stayed, the rest pushed" for a run where "a check or the report push failed", and has no row for step 10's result. It also has no row for a report push the store can't tell about
  - `contracts/cli.md §wfctl store state`: says the usual line prints first, followed by `⚠ review reports stayed on this machine: <reason>` if GitHub doesn't confirm the address. It has no line for a run that pushes nothing because the answer changed
  - `spec.md §User Story 2` scenario 4: the store pushes nothing and says why
- Finding: The rewritten files describe a failed release check as one result, where the rest is pushed. The second check has a different result, where nothing is pushed. Only the change to the push addresses got its own row and its own line.
- Why it matters: An implementer who reads only the table could push the rest of the state after the second check fails. That sends no report, and the plan wins where the files differ, so C13 would catch it. The wording is still left to the implementer.
- Suggested response: Fixed. `data-model.md` has rows for a release that's withdrawn and for an unknown arrival. The plan and the contract give the line `⚠ nothing was pushed: <reason>`.
- Corroborated by: requirements and traceability

### PR-069: With several push addresses, the store can say nothing was pushed after one push worked

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §One store run`, "Every push goes only to an address": reads the list again "right before each push in steps 7, 8, and 11", and pushes to several addresses "in turn"
  - The same section: if the list differs, "the store pushes nothing" and prints `⚠ nothing was pushed: the state repository's push addresses changed while the store was running`
  - `test-plan.md §Cases` C65: changes the list before any push, and no case changes it between two pushes
- Finding: One `git push` is now several. The plan doesn't say whether the store reads the list once before the first address or before each one. If it reads before each one and the list changes after the first push, the first address already has the commit when the line says nothing was pushed.
- Why it matters: The line would be false. Only ordinary state is sent to several addresses, and each one was checked, so no report leaks.
- Suggested response: Say that the store reads the list once, before the first address, and then pushes to every recorded address. The random name already keeps each push on the checked address.
- Corroborated by: adversarial implementation

### PR-070: Moving the tracking branch by hand can drop a local commit in one uncommon setup

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §One store run` step 4: updates the tracking branch from the random-name fetch. The paragraph on several addresses moves it after a push with `git update-ref`
  - `wfctl/session/_state_store.py` `store_state`: takes the tracking branch from `git for-each-ref --format=%(upstream)`, and its comment says it can be outside `refs/remotes/`
  - `wfctl/session/_state_store.py` `_fetch_upstream`: today, `git fetch <remote>` moves the tracking branch, and git applies its own checks
  - `test-plan.md §Cases` C67: checks only the usual tracking branch
  - A throwaway repository with git 2.43.0 and the fetch refspec `+refs/heads/*:refs/heads/*`: the tracking branch was the checked-out branch itself. `git fetch origin refs/heads/main` refused and kept the local commit. A random-name fetch followed by `git update-ref` worked, and the branch no longer held the local commit
- Finding: `git update-ref` skips the check that stops a fetch from moving the checked-out branch. In this setup, step 4 moves the user's branch to the upstream's commit and leaves the state the store just committed outside it.
- Why it matters: The session state is then only in the reflog. The setup is rare, and today's store stops there with a failed push.
- Suggested response: Move the tracking branch only if it's under `refs/remotes/`, and otherwise stop as today or leave it alone. Add that run to C67.
- Corroborated by: risk and recovery, dependency and feasibility

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Which files are sensitive | covered |
| FR-002 | plan.md §Skill changes | covered |
| FR-003 | plan.md §Delivery order 3 | covered |
| FR-004 | plan.md §Delivery order 3 | covered |
| FR-005 | plan.md §Risks 2 | covered |
| FR-006 | plan.md §Which remote the first check asks about | covered |
| FR-007 | plan.md §Delivery order 4 | covered |
| FR-008 | plan.md §One store run step 8, §Push addresses | covered |
| FR-009 | plan.md §One store run steps 4, 8, 10, and 11 | covered |
| FR-010 | plan.md §Two checkouts with the same folder name | covered |
| FR-011 | plan.md §Which reports the store sends | covered |
| FR-012 | plan.md §Push addresses, §Unpushed commits | covered |
| FR-013 | plan.md §One store run | PR-070 |
| FR-014 | plan.md §One store run | covered |
| FR-015 | plan.md §Push addresses | covered |
| FR-016 | plan.md §Push addresses | covered |
| FR-017 | plan.md §Delivery order 6 | covered |
| FR-018 | plan.md §Which remote the first check asks about | covered |
| FR-019 | plan.md §Delivery order 4 | covered |
| FR-020 | plan.md §Held finding names | covered |
| FR-021 | plan.md §Skill changes | covered |
| SC-001 | plan.md §One store run | covered |
| SC-002 | plan.md §Push addresses | covered |
| SC-003 | plan.md §One store run | covered |
| SC-004 | plan.md §Delivery order 2 | covered |
| SC-005 | plan.md §One store run | PR-069 |

## Assumptions challenged

- `plan.md §One store run` assumes git can't redirect a name it has never seen.
  The prototype and the testing review both tried to redirect it, and neither one
  could. A change after the store's last read no longer moves the push.
- The test guard still works if the store passes `check_remote` the recorded
  address before each call. The random name would fail the guard, since it isn't a
  path under `tmp_path`, so a mistake there shows up in the first test.
- `test-plan.md §Cases` C68 and C69 need a local commit to push in their runs with
  sync off. Without one, step 3 ends the store before it fetches. The testing
  review reads the commit as part of the setup, and this review agrees.
- Ordinary state still syncs in the common setups. With one address for fetch and
  push, the fetch answers the question with no extra call. With HTTPS for fetch
  and SSH for push, both report the same commit. With two addresses that hold the
  same commits, each one is read only if the history holds a report.
- A new, empty push address stops every store while the history holds an old
  report. The spec asks for that, and the user clears it by pushing to the address
  themselves or removing it.

## Reviewer disagreement

- None identified. The maintainer's decision settled the earlier disagreement
  about syncing reports to several addresses.

## Strengths worth preserving

- The check runs on the rebased commit too, so a report another machine sent can't
  reach a push address that lacks it.
- The branch never holds a report this version of wfctl hasn't sent, so a failed
  push can't block another project.
- Each fetch, read, and push reaches the recorded address, even if the config
  changes while the store runs.
- GitHub is asked about the push address, never the fetch address.
- If the store can't read an address, the list of files, or a status, it pushes
  nothing.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

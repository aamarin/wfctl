# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 80d2e46e5a576747667a6ed03e86054c00becca1 | technical strategy |
| spec.md | 6891c4653401d80e9fa5d5c68095893767899b91 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2f67fa2c4bfe0552b5859f28ae0061caf01e1201 | design-record index |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a | design record, accepted |
| docs/architecture/removal-preserves-measurement.md | 9e6a24a0e4241cd17f579e518c47ee61d72d7d35 | design record, accepted |
| docs/architecture/design/1384-private-sync-reuses-spec-store.md | aaa5fcfc2cb1e98de34ec47c0ca509bd352adf65 | design record, proposed |
| docs/architecture/domain/wfctl.md | 1ed924dd4bc439e37e8917e028cf69462dfd0733 | Context Map |
| docs/architecture/review-reports-stay-local.md | 3de8225db6d88daed1e80c71efad8320231aa659 | design record, the state store's rule for files it leaves out |
| research.md | 9476c206e7d67c125b5594030ab2f0a0b33ee9a6 | planning evidence |
| data-model.md | 25c396964e398513820309d0d74365eea500eae2 | planning evidence |
| quickstart.md | 01405949d3b47996fd286e35d3784a4207a9a93e | planning evidence |
| contracts/cli.md | 6814caf5dffc35b845bad5e1787aa59dbbaa56f5 | contract |
| agreed-scope.md | 9d70d1e669d6c8d7b92dff550e3488abec909a8e | agreed scope and acceptance criteria |
| test-plan.md (planned part) | 356d4b56479f88c79c9d394924273909f45d2270 | test plan |
| testing-review.md | 966aaacff29813177fc57fd70f02d5324ea9b61a | testing review |
| plan-review.plan.md | 90c5672f3c2a35e8ac85472b184b4acc70b1c2dd | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability, risk and recovery, and dependency and feasibility all applied, since the plan decides what is pushed to a remote and what a removal deletes
- Changed since the earlier report: `plan.md` design 3, 3a, 4, and 5, its file list, and its new Reassessment section, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and `testing-review.md`. Each changed input was read in full, and the whole plan was reviewed against it
- Existing code inspected: `wfctl/session/_protected.py`, `wfctl/session/_edits.py`, `wfctl/session/_state_store.py`, `wfctl/session/_archive.py`, `wfctl/session/_cleanup.py`, `wfctl/_spec_store.py`, `wfctl/core/_paths.py` (`resolve_branch`, `resolve_spec_dir`), and `wfctl/cli.py` (`_print_manual_route`, `_save_unsaved`, `_cleanup_remove`, `archive_unsaved_cmd`, `worktree_remove_cmd`, `store_specs_cmd`)
- Checks run: none of the code was run. `wfctl scope check` was refused by a permission rule in this session, so its `acceptance-coverage` lines weren't read. By reading, AC1 to AC9 each appear in the test plan's Obligations table
- Reviewers: the lenses above, run in sequence by one agent in a fresh context, plus the testing review's open finding, carried as PR-032 at the priority it gave it

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 3

No BLOCKER findings identified in this review. All 31 earlier findings are fixed. The three open findings are about recovery commands: one that no case checks, one that works only from inside the worktree, and one that's missing from the state store's message.

## Findings

### PR-001: The remote check has no case with a second spelling of an address (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C16, C17, O14, and family P1: a shared remote, with no second spelling named
  - `plan.md` design 4: two remotes match "whatever the host or protocol"
  - `measurements-stay-private.md` I4
  - `wfctl/_spec_store.py`, `check_remote`: a remote can push somewhere other than where it fetches from
  - `test-plan.md` C16 and `plan.md` design 4, step 2: now cover both spellings, an SSH alias, letter case, `.git`, and push addresses
- Finding: TR-001. Code that compares addresses as text passes C16 and C17.
- Why it matters: It would accept the SSH spelling of the public spec store, and the next removal would push the user's prompt times there.
- Suggested response: Fixed by C16 and design 4.
- Corroborated by: testing review

### PR-002: No case has a tracked measurement with a local edit (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C5, C25, O4, O22
  - `spec.md` Edge Cases: a local edit to a tracked measurement isn't stored
  - `measurements-stay-private.md` I1: "tracked or not"
  - `wfctl/_spec_store.py`, `_store`: `git commit -- <folder>` takes in edits to tracked files, staged or not
  - `test-plan.md` C5 and C25, and `plan.md` design 3: now cover a tracked measurement with a local edit
- Finding: TR-002. An untracked file satisfies C5, so an exclusion missing from the commit call goes unseen.
- Why it matters: The edit would be committed, and the check before the push would then stop every branch's store.
- Suggested response: Fixed by C5, C25, and design 3.
- Corroborated by: testing review

### PR-003: Older measurements can reach the state repository through copies the plan doesn't name (TR-003)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C27, C33, O24, O30: only the plain spec folder
  - `plan.md` design 3: only "the removal hook's copy of a plain spec folder"
  - `design.md` Recommended Direction: "The spec store and the state store both leave measurements out"
  - `wfctl/session/_spec_copy.py`, `copy_out`: returns `to_unsaved` for an in-worktree folder with no main checkout, and the hook passes it to `_save_unsaved`
  - `wfctl/session/_archive.py`, `_listed_paths`: a `save_on_remove` folder is copied whole
  - `plan.md` design 3a and `test-plan.md` C33: now cover every measurement under the state folder, and C33 covers all three ways into `unsaved/`
- Finding: TR-003. The plan filters one copy into `unsaved/`, while two others can carry the same files, and the hook's last step pushes the state repository.
- Why it matters: The older measurement reaches the state remote, against FR-001 and the first agreed criterion.
- Suggested response: Fixed by design 3a, where the state store leaves the three names out of every commit, whichever copy put them in `unsaved/`.
- Corroborated by: testing review, architecture and boundaries

### PR-004: No case shows that the label still turns measuring on (TR-004)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O7, C8, C9
  - `spec.md` FR-004
  - `wfctl/evidence/_measure/_collect.py`, `collect_if_enrolled`
  - `test-plan.md` O7, C8, C9, C42: now check the labelled and the unlabelled branch
- Finding: TR-004. C8 runs `wfctl measure` by hand, so FR-004's first half has no case. The existing unlabelled test looks in the spec folder, which is empty on every run after the move.
- Why it matters: Measuring every unlabelled branch during the work would go unnoticed.
- Suggested response: Fixed by C8 and C42.
- Corroborated by: testing review

### PR-005: No failure case starts with an earlier valid measurement (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C10, C11, C12, O9, O10, P3
  - `data-model.md`: a folder is saved when the digest matches the records file
  - `plan.md` design 2: the records must be from this run. `test-plan.md` C10 to C12 start with an earlier valid measurement, and C11 has a digest mismatch
- Finding: TR-005. No case has an older readable copy or a digest mismatch when the save fails.
- Why it matters: Code that catches the failure and then finds the older copy readable passes, and the removal loses the final measurement.
- Suggested response: Fixed by design 2 and C10 to C12.
- Corroborated by: testing review

### PR-006: No case shows the cleanup sending a measurement (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C13, C18, C19, O15, O17
  - `spec.md` FR-010
  - `plan.md` design 5: the cleanup passes the save and sync separately from the hook
  - `test-plan.md` C18 and C19: now run through the cleanup too
- Finding: TR-006. C13 passes when the cleanup never calls the sync.
- Why it matters: Cleanup users could believe they have a lasting copy and have none.
- Suggested response: Fixed by C13, C18, and C19.
- Corroborated by: testing review

### PR-007: The only sync failure tested at a removal is a failed push (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C19, C32, O17, P10
  - `plan.md` design 5: the sync runs before the hook copies anything
  - `wfctl/cli.py`, the hook's catch-all: it never calls `_save_unsaved`
  - `plan.md` design 4: the sync never raises. Design 5: it runs after the unsaved files are saved. `test-plan.md` C41 covers a sync that raises
- Finding: TR-007. A sync that raises would reach the catch-all, which exits 0 without saving untracked files.
- Why it matters: workmux would then delete the only copy of those files.
- Suggested response: Fixed by design 4, design 5, and C41.
- Corroborated by: testing review, risk and recovery

### PR-008: Setting the path has no case for a tracked manifest or a linked worktree (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C14, C15, O12
  - `contracts/cli.md`: it refuses to save when Git tracks the manifest
  - `research.md` R5
  - `test-plan.md` C14 and C38: now cover a tracked manifest and a linked worktree
- Finding: TR-008. C14 checks neither the refusal nor which manifest is written.
- Why it matters: The private path could be committed, or saved to a manifest no sync reads.
- Suggested response: Fixed by C14 and C38.
- Corroborated by: testing review

### PR-009: No case sends more than one measurement (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C20, O18
  - `spec.md` FR-011
  - `design.md` Key Assumptions: verified by a test with two branches
  - `test-plan.md` C20: now sends two branches, one with a slash in its name
- Finding: TR-009. Code that sends one branch, or misses a branch with a slash in its name, passes C20.
- Why it matters: Those measurements would stay on the machine while the output says everything was sent.
- Suggested response: Fixed by C20.
- Corroborated by: testing review

### PR-010: No case covers a path that isn't a checkout's top or has no upstream (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C16, C17, O14, P2
  - `contracts/cli.md`: refusal reasons 4 and 5
  - `wfctl/_spec_store.py`: `committed_not_backed_up` exits 0
  - `test-plan.md` C16 and C17: now cover both refusals and a lost upstream
- Finding: TR-010. Two of the five refusals have no case.
- Why it matters: A sync that trusts the store's exit code would report a measurement as sent when nothing left the machine.
- Suggested response: Fixed by C16 and C17.
- Corroborated by: testing review

### PR-011: The check on unpushed commits has no alternate forms and no near miss (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C5, C6, P1
  - `research.md` R3: `git log --name-only` without `-z`
  - `measurements-stay-private.md` L1
  - `test-plan.md` C6, `plan.md` design 3, and `research.md` R3: now cover the alternate forms and the near miss, and read with `-z`
- Finding: TR-011. Git quotes a path with a non-ASCII character unless `-z` is given, and no case has one.
- Why it matters: A measurement could be pushed, or a file such as `measurement-notes.md` held back.
- Suggested response: Fixed by C6, design 3, and R3.
- Corroborated by: testing review

### PR-012: The cleanup skill is read but never run (TR-012)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C37, O35, P11
  - `docs/architecture/testing-policy.md`: a change under `wfctl/agents/` is installed and exercised
  - `test-plan.md` C37: now installs the skill and follows it through three runs
- Finding: TR-012. The walkthrough compares text only.
- Why it matters: The steps for a failed save and an unsent copy, which this change adds, stay unproven.
- Suggested response: Fixed by C37.
- Corroborated by: testing review

### PR-013: The redaction case has only one form of login (TR-013)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C35, O32
  - `test-plan.md` C35: now includes the token-only form
- Finding: TR-013. A token written alone, as `https://token@host/x`, isn't tried.
- Why it matters: A pattern that expects a colon would print the token.
- Suggested response: Fixed by C35.
- Corroborated by: testing review

### PR-014: No obligation states the exit codes of `wfctl store measurements` (TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` Obligations
  - `data-model.md` Sync result
  - `test-plan.md` O36: now states the exit codes
- Finding: TR-014. The five states and their exit codes have no row.
- Why it matters: A failed sync that exits 0 looks like success to a script.
- Suggested response: Fixed by O36. O36 now cites C17 for a refused sync.
- Corroborated by: testing review

### PR-015: "Remove anyway" also deletes files the hook hasn't saved yet

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` design 5: the hook measures "before it copies or stores anything", and a failure prints the manual route and exits 1
  - `contracts/cli.md`: the message names only the measurement
  - `wfctl/cli.py`, `_print_manual_route`: `git worktree remove --force … && git branch -D …`
  - `wfctl/cli.py`, `worktree_remove_cmd`: `copy_out`, the spec store, and `_save_unsaved` all run after that point
  - `plan.md` design 5, steps 2 and 3: the hook now saves the other files before it stops
- Finding: When the measurement fails, nothing else has been saved. The printed command skips the hook, so it deletes untracked files, `save_on_remove` folders, and a spec folder inside the worktree. The message mentions only the measurement.
- Why it matters: A user who accepts losing the measurement loses their untracked work as well. Before this change, a failed measurement still let those files be saved.
- Suggested response: Fixed for the hook's normal path. The two stops the new order doesn't reach were PR-027, now fixed.
- Corroborated by: risk and recovery, adversarial implementation

### PR-016: A measurement the private repository ignores reads as sent

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` design 4: the sync takes its result from `_spec_store.store`
  - `wfctl/_spec_store.py`, `store`: `git add -A` skips ignored files with exit 0, and `unstored` reads `git status`, which hides them, so the result is `already_stored`
  - `wfctl/cli.py`, `_cleanup_remove`: `left_out` exists today because "an ignored measurement is left out of a push that succeeds"
  - `plan.md` design 5: removes that check, and nothing replaces it in the sync
  - `contracts/cli.md`: `✓ every measurement is already in the private repository`
  - `plan.md` design 4, step 5, and `test-plan.md` C39: `left_out` now decides whether the copied files are tracked
- Finding: With `*.jsonl` or `measurement*` in the private checkout's `.gitignore` or the user's global excludes, the sync copies the files, commits nothing, and reports that everything is there. With only the records file ignored, it sends the summary without the records and reports success.
- Why it matters: The user relies on a lasting copy that doesn't exist, against FR-010 and FR-011.
- Suggested response: Fixed by design 4 and C39. `left_out` reads the index and matches the `measurement` prefix, so it finds each ignored file.
- Corroborated by: adversarial implementation, risk and recovery

### PR-017: Two checkouts with the same folder name mix their measurements

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` design 1: the measurement goes in `private_dir(repo, branch) / "measurement"`, and only the first collection reads the spec folder
  - `research.md` R4: `~/work/api` and `~/oss/api` share one private folder
  - `wfctl/evidence/_measure/_collect.py`, `collect`: it merges new records into the ones already at the path, and never drops one
  - `wfctl/core/_private.py`, `record_checkout`: each checkout adds its own mark
  - `spec.md` FR-011, FR-014
  - `plan.md` design 1 and `research.md` R4: now state the merge, the two marks, and why the limit stays. `test-plan.md` C34 covers it
- Finding: The marks decide only what a sync sends. If both checkouts have a branch with the same name, the second collection starts from the other project's records, so its first run no longer reads its own spec folder. The merged files then hold both projects' prompt times and carry two marks, so neither checkout's sync can send them. Today each checkout writes to its own spec folder, so this is new.
- Why it matters: Both measurements and the review cost estimate are wrong, and records from the two can't be separated afterward.
- Suggested response: Fixed by stating the behavior. See Assumptions challenged for what the limit costs.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-018: The setting accepts the state repository

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `measurements-stay-private.md` Decision: "No label, setting, or fallback sends a measurement to the spec store, the state repository, or the code repository"
  - `spec.md` SC-001 lists the state remote, while FR-009 names only the spec store and the code repository
  - `plan.md` design 4, step 2, and `contracts/cli.md`: neither compares the path with the state repository
  - `spec.md` FR-009, `plan.md` design 4, step 2, `contracts/cli.md` reasons 3 and 4, and `test-plan.md` C16: now refuse the state repository
- Finding: The plan follows FR-009 and I4, which leave the state repository out, so `wfctl measurement-repo ~/.local/state/wfctl` would be accepted when that folder is a repository with an upstream.
- Why it matters: The result contradicts a sentence in the accepted record, and an implementer has to choose which text wins.
- Suggested response: Fixed in all four files. `cli.py` passes that repository in.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-019: A copied measurement can pass the check on unpushed commits

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R3: `git log -c --name-only --diff-filter=AMR`
  - `wfctl/_spec_store.py`, `_store`: its own `git diff` calls pass `--no-renames`
  - `plan.md` design 3 and `research.md` R3: now pass `--no-renames`, and `test-plan.md` C6 covers it
- Finding: With `diff.renames=copies` in the user's Git config, a measurement added as a copy of a file changed in the same commit has status `C`, which the filter drops. A scratch repository confirmed it: the default config lists the file, and that setting doesn't.
- Why it matters: A commit that holds a measurement would be pushed. It needs an uncommon setting and a similar file, so it's unlikely.
- Suggested response: Fixed by design 3, R3, and C6.
- Corroborated by: security and reliability

### PR-020: The refusal for an unpushed commit doesn't say how to clear it or whom it stops

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md`: "take the measurement out of that commit, then run `wfctl store specs` again"
  - `plan.md` design 3: a measurement anywhere in the store stops the push
  - `wfctl/_spec_store.py`, `_outcome_lines`: the conflict and unfinished-merge messages say that every branch's store fails and give the git commands
  - `contracts/cli.md`, `wfctl store specs`: now says every branch's store fails, and gives the folder and the commands
- Finding: One such commit stops every branch's store, and so keeps every worktree `wfctl cleanup` would remove. The message says neither, and gives no command or folder.
- Why it matters: A person on another branch sees a commit they didn't make and has no steps to follow.
- Suggested response: Fixed by the new lines. They now cover a removed branch too.
- Corroborated by: adversarial implementation

### PR-021: The plan doesn't say whether the hook syncs again after a cleanup

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` design 5: the cleanup runs the save and the sync, and `WFCTL_MEASURED` stops the hook only from measuring
  - `wfctl/session/_cleanup.py`, `_hook_notices`: repeats the hook's `⚠` lines
  - `plan.md` design 5: `WFCTL_MEASURED` now skips both the save and the sync. `test-plan.md` C43 covers it
- Finding: Read literally, the hook runs the sync a second time for each worktree.
- Why it matters: An unreachable repository costs a second wait of up to 60 seconds, and the same warning prints twice.
- Suggested response: Fixed by design 5 and C43.
- Corroborated by: adversarial implementation

### PR-022: The measurement file names would be listed in three places

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` design 3: "`_spec_store` gains one list of the three file names"
  - `wfctl/evidence/_measure/_collect.py`: `RECORDS_FILE`, `SUMMARY_FILE`, `REPORT_FILE`
  - `wfctl/_verify.py`: `_MEASUREMENT_FILES`, which the plan doesn't mention
  - `plan.md` design 3: `_spec_store` now holds the one list, and `_collect.py` and `_verify.py` read it
- Finding: The new list decides what is never published, and nothing ties it to the names `collect` writes or to the list `_verify` already has.
- Why it matters: A file renamed or added in `collect` later would be published with no failing check.
- Suggested response: Fixed by design 3. All three modules are in the evidence context, so the import check allows it.
- Corroborated by: architecture and boundaries

### PR-023: The hook's catch-all can run before the branch is known

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` design 5: the catch-all "saves the measurement there under the same rule"
  - `wfctl/cli.py`, `worktree_remove_cmd`: the worktree path and branch are resolved inside the `try`
  - `spec.md` FR-006, and the Edge Cases line on a failing hook step
  - `plan.md` design 5 and `contracts/cli.md`: now warn and let the removal go ahead. `test-plan.md` C32 covers it
- Finding: If the failure is in finding the worktree or its branch, there is nothing to pass to the save. The plan doesn't say whether that stops the removal.
- Why it matters: The hook would either let a removal go ahead unmeasured without saying so, or stop one with no branch to name in the recovery commands.
- Suggested response: Fixed by design 5 and C32.
- Corroborated by: adversarial implementation

### PR-024: No case runs a sync after a failed push (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O18, C19, C20: C20 can leave two branches unsent by never running a sync, and C19 stops at the warning
  - `spec.md` US3 scenario 4 and SC-003: both start from a failed push
  - `test-plan.md` C44 and O18: now run a sync after a failed push
- Finding: TR-015. After a failed push, the copy is already committed in the private checkout. No case then runs a sync.
- Why it matters: Code that compares the private folder with the checkout's files would find them equal and report that everything is there, and the measurement would never leave the machine.
- Suggested response: Fixed by C44.
- Corroborated by: testing review

### PR-025: The exit code of a refused sync cites a case that doesn't run one (TR-016)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O36, C16, C17: C16 runs the setting command, and C17, which runs a sync, states no exit code
  - `test-plan.md` C17 and O36: C17 now checks exit 1, and O36 cites it
- Finding: TR-016. No case checks that `wfctl store measurements` exits 1 when it refuses the path.
- Why it matters: A script would read an exit of 0 as sent.
- Suggested response: Fixed by C17 and O36.
- Corroborated by: testing review

### PR-026: A measurement already in `unsaved/` can still reach the state remote

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `design.md` Recommended Direction: "The spec store and the state store both leave measurements out"
  - `measurements-stay-private.md` Decision: nothing sends a measurement to the state repository
  - `plan.md` the earlier design 3a filtered only `save`, so it covered only copies made after the upgrade
  - `wfctl/session/_state_store.py`: the store runs `git add -A` on the whole state repository
  - `test-plan.md` C27: the measurement it starts from is in the private folder
  - `plan.md` design 3a and `test-plan.md` C46: `is_protected` now covers the three names
  - `wfctl/session/_state_store.py`, `_commit` and `_protected_files`, and `wfctl/session/_edits.py`, `set_edits_aside`: every caller reads `is_protected`
- Finding: An older wfctl copied measurements from a plain spec folder into `unsaved/`. If that state was never pushed, or the user makes the state folder a repository later, the next `wfctl store state` pushes them. The plan doesn't say whether that's covered or accepted.
- Why it matters: Prompt times would reach a remote that the record rules out. It needs a plain spec folder and a state push that hadn't happened yet, so few users can meet it.
- Suggested response: Fixed by design 3a and C46. The commit, the check on outgoing commits, and the edits set aside for a rebase all follow the one rule.
- Corroborated by: security and reliability, requirements and traceability
- Repeats: PR-003 (older measurements in the state folder)

### PR-027: Two stops still print "Remove anyway" before the other files are saved

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/cli.md`, the "Not saved" row covers the hook and `wfctl cleanup`, and the text below it says the lines come "after the other files are saved"
  - `wfctl/session/_cleanup.py`, `_remove_one`: it measures first and returns on a failure, before `workmux remove` runs the hook that saves files
  - `wfctl/cli.py`, `_print_manual_route`: `git worktree remove --force … && git branch -D …`, which skips the hook
  - the earlier `plan.md` design 5: in the catch-all, "step 3's rule still decides", and step 3 says everything else is saved by then
  - `wfctl/cli.py`, the catch-all: it never calls `_save_unsaved`
  - `plan.md` design 5, `contracts/cli.md`, and `test-plan.md` C12 and C32: the commands that save the other files now come first
- Finding: The new order protects the hook's normal path only. When `wfctl cleanup` can't save the measurement, it prints the same command with nothing else saved, so a `save_on_remove` folder that Git ignores is deleted. When an error reaches the hook's catch-all before `_save_unsaved` and the measurement also fails, the hook prints it with untracked files unsaved.
- Why it matters: A user who accepts losing the measurement loses other files, and the contract tells them those files are safe.
- Suggested response: Fixed by design 5, C12, and C32. The form of one of those commands is PR-033.
- Corroborated by: risk and recovery, adversarial implementation
- Repeats: PR-015 (the manual route deletes files nobody saved)

### PR-028: A stop in the hook's second step hides that the measurement failed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-006: a failed measurement prints its reason and the recovery commands
  - `plan.md` design 5: the failure is found in step 1 and printed in step 3
  - `wfctl/cli.py`, `worktree_remove_cmd` and `_save_unsaved`: step 2 can print the manual route and exit 1 itself, the second with "removal stopped, nothing lost"
  - `plan.md` design 5, step 1, and `test-plan.md` C45: the reason now prints as soon as the save fails
- Finding: When both steps fail, the hook exits in step 2 and never mentions the measurement. One cause can fail both, such as a full disk, since the private folder and `unsaved/` are both under `$XDG_STATE_HOME`.
- Why it matters: A user who then takes the printed manual route isn't told that the measurement is lost as well.
- Suggested response: Fixed by design 5 and C45.
- Corroborated by: adversarial implementation

### PR-029: The recovery for an unpushed measurement can't be followed for a removed branch

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md`: run `git -C <root> reset @{u}`, "then `wfctl store specs` on each branch it held"
  - `wfctl/cli.py`, `worktree_remove_cmd`: a failed store outside the worktree only warns, so the worktree goes while its commit stays unpushed
  - `wfctl/core/_paths.py`, `resolve_branch`: `WFCTL_BRANCH` names a branch that isn't checked out
  - `plan.md` design 3, `contracts/cli.md`, and `test-plan.md` C6: now list each folder with its command
  - `wfctl/core/_paths.py`, `resolve_spec_dir`: an exact folder name matches first, so a folder's name works as `WFCTL_BRANCH`
- Finding: The reset keeps every file, but it also undoes every other unpushed commit. While the store is blocked, each `workmux remove` adds one from a branch whose worktree is then gone. The message doesn't list those branches or say how to store one with no worktree.
- Why it matters: Their specs stay uncommitted on disk, and `wfctl check specs` keeps failing with no step that clears it.
- Suggested response: Fixed by design 3, the contract, and C6.
- Corroborated by: risk and recovery
- Repeats: PR-020 (recovery steps for an unpushed measurement)

### PR-030: The plan doesn't say how the sync learns which repository holds the state

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md` design 4, step 2: `evidence/_measure/_sync.py` compares the path with the state repository
  - `wfctl/session/_state_store.py`, `state_repo` and `_start_folder`: session continuity owns that answer, and it differs by branch and by `WFCTL_STATE_DIR`
  - `docs/architecture/domain/wfctl.md`, Context Map: no arrow lets evidence import session continuity
  - `plan.md` Constitution Check: "No baseline line is added"
  - `plan.md` design 4, step 2: `cli.py` now passes in the shared state repository and the branch's own
- Finding: Evidence can't call `state_repo`. An implementer has to pass it in from `cli.py` or work it out a second time in evidence, and the plan names neither.
- Why it matters: A second version could miss a pinned state folder or a branch with its own repository, and accept the one the check is there to refuse.
- Suggested response: Fixed by design 4. `_cleanup_remove` in `cli.py` already calls `state_repo` for both.
- Corroborated by: architecture and boundaries

### PR-031: Moving measurements into `left-out-measurements/` has no rule for a file already there

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - the earlier `plan.md` design 3a and `data-model.md`: each file goes to its path in that copy
  - `wfctl/session/_archive.py`, `save`: an earlier `unsaved/` moves aside, "so a second removal never destroys the first"
  - the earlier `plan.md` design 3a: it checks the "finished copy", which could mean before or after `unsaved.staging` is renamed to `unsaved/`
  - `plan.md` design 3a: nothing is moved any more, and `data-model.md` no longer names the folder
- Finding: A second removal with the same branch name writes to the same paths, and a plain move replaces the first file. The plan also leaves open whether the move happens in staging. After the rename, an interrupted run leaves the measurement in `unsaved/`, where the next state push sends it.
- Why it matters: The first file was the only copy left, which is the reason the plan gives for moving it. It takes a reused branch name, so it's uncommon.
- Suggested response: Fixed by dropping the move.
- Corroborated by: risk and recovery

### PR-032: No case has a spec folder inside the worktree when both the hook and the save fail (TR-017)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` O29, C26, C32: C32 has only an untracked file, and C26's removal succeeds
  - `plan.md` design 5: names `wfctl store specs --overwrite` for this case
- Finding: TR-017. No case checks that the command that saves the spec folder is printed ahead of the one that removes the worktree.
- Why it matters: Code that prints only `wfctl archive unsaved` passes C32. That command leaves the spec folder out, so a user who follows the output deletes the latest spec files. It takes an early error in the hook and a failed save in one removal, so it's rare.
- Suggested response: Run the exit 1 half of C32 with the spec folder inside the worktree too, and check the order of the commands.
- Corroborated by: testing review

### PR-033: The command that saves the spec folder works only from inside the worktree

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md` design 5: prints `wfctl store specs --overwrite` with no folder, beside `wfctl archive unsaved <worktree>`, which names one
  - `contracts/cli.md`: "`Save the other files first:` and its command", with no form given
  - `wfctl/cli.py`, `store_specs_cmd`: it has no worktree argument, and takes the branch and the repository from the current folder
  - `wfctl/_spec_store.py`, `_FAILED`: `no_spec_dir` and `not_applicable` aren't in it, so both exit 0
  - `wfctl/cli.py`, `worktree_remove_cmd`: its existing line for the same command starts with `cd <worktree> &&`
- Finding: A user usually runs a removal from the `main` checkout. If they run the printed command there, it looks for the spec folder of `main`, copies nothing from the worktree, and exits 0.
- Why it matters: The next printed command deletes the worktree with the only copy of its latest spec files. It takes the same rare pair of failures as PR-032, and C32 wouldn't catch it by checking the order alone.
- Suggested response: Print it as the hook already does, with `cd <worktree> &&` in front, and have the case for PR-032 run the printed command from the `main` checkout.
- Corroborated by: risk and recovery, adversarial implementation
- Repeats: PR-027 (following the printed commands deletes files nobody saved)

### PR-034: The state store gives no way to clear an unpushed commit that holds a measurement

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md` design 3a: an unpushed commit that holds a measurement stops the push, and only the words "review reports" change
  - `contracts/cli.md`, `wfctl store state`: gives no recovery step, while `wfctl store specs` gives the commands
  - `wfctl/session/_state_store.py`, `_outcome_lines`: `reports_held` ends with "wfctl doesn't rewrite commits, and pushing them without wfctl would send the reports"
  - `wfctl/session/_state_store.py`, `_named`: counts each file as a "report", and names the project rather than the commit in the shared state repository
- Finding: An older wfctl could commit a measurement from `unsaved/` and then fail to push, or commit it before the state repository had an upstream. After the upgrade, that commit stops every state push for every branch, and the message has no step that clears it.
- Why it matters: Those pushes went through before this change. The user's handoffs and event logs stop being backed up until they work out the fix themselves. It needs an unpushed commit from before the upgrade, so few users can meet it.
- Suggested response: When the held files are measurements, print a command that undoes the unpushed commits and keeps every file, then `wfctl store state`. The spec store's `reset @{u}` isn't safe here. This check runs before the rebase, so the checkout can lack files the upstream has, and the next store would commit them as deleted. Reset to the merge base of `HEAD` and `@{u}` instead. Call the files measurements in the count too, and extend C46 to run the printed commands with an upstream that has moved.
- Corroborated by: risk and recovery
- Repeats: PR-029 (recovery steps for an unpushed measurement)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md design 1, 3a | covered. PR-034 is about recovery |
| FR-002 | plan.md design 3 | covered |
| FR-003 | plan.md design 3, research R3 | covered |
| FR-004 | plan.md design 1 | covered |
| FR-005 | plan.md design 2, 5 | covered |
| FR-006 | plan.md design 2, 5 | PR-032, PR-033 |
| FR-007 | plan.md design 5 | covered |
| FR-008 | plan.md design 4, 7 | covered |
| FR-009 | plan.md design 4 | covered |
| FR-010 | plan.md design 4, 5 | covered |
| FR-011 | plan.md design 4 | covered |
| FR-012 | plan.md design 4 | covered |
| FR-013 | plan.md design 6 | covered |
| FR-014 | plan.md design 1 | covered, apart from the shared folder limit below |
| FR-015 | plan.md design 3 | covered |
| SC-001 | plan.md design 1, 3, 3a | covered |
| SC-002 | plan.md design 2, 5 | covered |
| SC-003 | plan.md design 4 | covered |
| SC-004 | plan.md design 4 | covered |

## Assumptions challenged

- Two checkouts with the same folder name and the same branch name merge their records. The plan now states this and keeps it, since the accepted record names the path. The cost is that both measurements and the review cost estimate are wrong for that branch, and the second checkout's spec folder records aren't read. The plan doesn't reserve the choice for the maintainer, so it isn't a finding, but nothing records that the maintainer accepted it.
- `git reset @{u}` keeps every file. It holds here because the check runs after the merge, so the checkout already has the upstream's files.
- One `measurements/` folder causes no merge conflicts. The level-3 record labels this as assumed.
- The manual route costs only the measurement. It also skips `_keep_review_heads`, so Git later deletes review commits the branch dropped. Every other stop's manual route does the same today, so it isn't a finding.
- A state repository whose upstream already holds a measurement keeps working. The check compares each push with what the remote has, a later edit stays on the machine, and a deletion is still pushed. If the user adds a second push address that lacks the file, nothing is pushed, which is the rule review reports already follow.
- An older measurement left in `unsaved/` stays on this machine, and the state store can still print that the remote has everything. The line for files it leaves out covers only what `is_sensitive` matches, and a measurement doesn't match. Review commit bundles are left out with no line today, and no source asks for one, so this isn't a finding.

## Reviewer disagreement

- The testing review notes that FR-007 could be read as letting `wfctl cleanup` remove a worktree whose spec folder can't be stored because of a commit that holds a measurement. It reads FR-007 as covering only the measurement, and this review reads it the same way.

## Strengths worth preserving

- `is_protected` covers every way a measurement can enter the state repository, whichever step copied it there, and nothing is moved or replaced.
- The hook now runs the network step after the unsaved files are saved, so a slow or failing sync can't cost the user's work.
- One list of the file names, held where the store reads it, means a renamed file can't be published without anyone noticing.
- The check before the push reads every unpushed commit after the merge, so a file added in one commit and deleted in the next is still found.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

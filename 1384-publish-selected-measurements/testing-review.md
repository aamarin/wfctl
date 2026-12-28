# Testing review: Measurements stay private by default

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 356d4b56479f88c79c9d394924273909f45d2270 | test plan |
| design.md | 2f67fa2c4bfe0552b5859f28ae0061caf01e1201 | design |
| spec.md | 6891c4653401d80e9fa5d5c68095893767899b91 | requirements |
| plan.md | 80d2e46e5a576747667a6ed03e86054c00becca1 | plan |
| research.md | 9476c206e7d67c125b5594030ab2f0a0b33ee9a6 | research |
| data-model.md | 25c396964e398513820309d0d74365eea500eae2 | data model |
| quickstart.md | 01405949d3b47996fd286e35d3784a4207a9a93e | validation steps |
| contracts/cli.md | 6814caf5dffc35b845bad5e1787aa59dbbaa56f5 | contract |
| agreed-scope.md | 9d70d1e669d6c8d7b92dff550e3488abec909a8e | agreed scope and acceptance criteria |
| docs/architecture/measurements-stay-private.md | 0fd242f3eab562c655e4611eadc634a5cb0e2c3a | record |
| docs/architecture/removal-preserves-measurement.md | 9e6a24a0e4241cd17f579e518c47ee61d72d7d35 | record |
| docs/architecture/design/1384-private-sync-reuses-spec-store.md | aaa5fcfc2cb1e98de34ec47c0ca509bd352adf65 | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of e98532e141282be1fc3e8401989bcf48335b231b
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O14, C16, C17, P1
- Evidence: test-plan.md § Cases C16 says "a checkout sharing a remote with either", and § Failure families cites C16 for P1 without naming a second spelling. plan.md design 4 says two remotes match "whatever the host or protocol", and it names SSH aliases as the reason, and measurements-stay-private.md I4 lists this as a case the control must keep catching. `wfctl/_spec_store.py` notes that a remote "can push somewhere other than where it fetches from".
- Why it matters: code that compares addresses as text passes C16 and C17, then accepts `git@github.com:me/repo.git` when the spec store uses `https://github.com/me/repo`. The next removal pushes the user's prompt times to the public repository.
- Response: Fixed by C16, which now refuses a matching remote across HTTPS and SSH, through an SSH alias, with and without `.git`, in another letter case, and as a push address alone, and accepts a different repository name under the same owner.

### TR-002 · BLOCKER · fixed

- About: O4, O22, C5, C25
- Evidence: test-plan.md § Cases C5 says only "a folder with a measurement", which an untracked file satisfies. spec.md § Edge Cases says "A measurement file the spec store already tracks stays as it is, and a local edit to it isn't stored", and measurements-stay-private.md I1 says "tracked or not". `_store` runs `git add`, two `git diff` calls, and `git commit -- <folder>`, and that commit takes in edits to tracked files whether or not they were staged.
- Why it matters: an exclusion missing from the commit passes C5 with an untracked file. For a folder that already has a tracked measurement, it commits the edit, and the check before the push then refuses every branch's store until a person rewrites the commit.
- Response: Fixed by C5, which stores a folder with a tracked, locally edited measurement and checks that no commit holds the edit and it is still on disk, and by C25, which reads the same state as stored.

### TR-003 · BLOCKER · fixed

- About: O24, O30, C27, C33
- Evidence: test-plan.md § Cases C33 covers "a plain spec folder" and C26 checks only that an in-worktree folder is measured. US1 scenario 1 and AC1 say the state repository receives no measurement file. `copy_out` returns `to_unsaved` for a spec folder inside the worktree when there is no main checkout, or when the destination is inside the worktree too, and the hook then passes that folder to `_save_unsaved`. A `save_on_remove` entry such as `specs/` also copies the other spec folders under it. plan.md design 3 names only the plain folder.
- Why it matters: code that filters only the plain folder's copy passes C33. In a bare repository with worktrees, the removal then copies the older measurement into the state folder, and the hook's last step pushes it.
- Response: Fixed by C33, which covers the plain folder, a spec folder inside a worktree with no main checkout, and a `save_on_remove` folder. It checks that the older measurement is in `unsaved/` and that the state remote doesn't hold it. C46 shows the rule that plan.md design 3a now uses, where the state store leaves the three names out of every commit and doesn't push a commit that holds one.

### TR-004 · BLOCKER · fixed

- About: O7, C8, C9
- Evidence: test-plan.md § Obligations O7 says "The label still turns on measuring during the work and limits the time measured" and reuses C8 and C9. C8, `test_a_run_by_hand_measures_without_the_label_history`, runs `wfctl measure` by hand with an unreadable label history. C9 shows the time limit. `test_each_command_collects_for_a_labelled_issue_and_says_nothing` and `test_nothing_is_collected_for_an_issue_that_never_had_the_label` in the same file show the first half, and the plan names neither.
- Why it matters: FR-004's first half has no case. The unlabelled test asserts that the spec folder holds no measurement, which is true of every run once measurements go to the private folder, so measuring every unlabelled branch during the work would go unnoticed.
- Response: Fixed by O7, which now cites the labelled test as C8 and the unlabelled one as C42. Both exist in `tests/test_measure_collect.py`, and both are changed to read the private folder, so C42 no longer passes without checking anything.

### TR-005 · MAJOR · fixed

- About: O9, O10, C10, C11, C12, P3
- Evidence: test-plan.md § Cases C10 and C11 cover measuring that raises, a folder that can't be written, and an empty file. FR-006 stops the removal when "the measurement can't be made or saved". data-model.md says a folder is saved only when the summary's digest matches the records file, and no case has a mismatch.
- Why it matters: a labelled branch always has an earlier private measurement. Code that catches the failure and then finds that older copy readable passes all three cases, removes the worktree, and loses the final measurement.
- Response: Fixed by C10 and C12, which also start with an earlier valid measurement, and by C11, which adds a summary that doesn't match its records.

### TR-006 · MAJOR · fixed

- About: O15, O17, C13, C18, C19
- Evidence: test-plan.md § Cases C18 and C19 say "a removal" without naming the path, and C13 asserts only that the worktree is removed when the push fails. FR-010 and AC4 cover every removal. plan.md design 5 wires the save and the sync into the cleanup separately from the hook.
- Why it matters: C13 passes when the cleanup never calls the sync at all, so cleanup users would believe they have a lasting copy and have none.
- Response: Fixed by C18 and C19, which run through the hook and the cleanup, and by C13, which checks the warning and the command to run later.

### TR-007 · MAJOR · fixed

- About: O17, C19, C32, P10
- Evidence: test-plan.md § Cases C19 covers "a removal whose private push fails", and § Failure families cites C11 and C16 for P10, neither of which gives the setting a wrong type. FR-010 says a failure "MUST be reported and MUST NOT stop the removal". plan.md design 5 runs the sync before the hook copies anything, and the hook's catch-all in `wfctl/cli.py` doesn't call `_save_unsaved`.
- Why it matters: a sync that raises, such as on `"measurement_repo": 5` or a private checkout that can't be written, would reach the catch-all. The hook would exit 0 without saving the untracked files, and workmux would delete them.
- Response: Fixed by C41, which covers a sync that raises, a setting that isn't text, and a refused path, and checks exit 0, the reason, and the saved untracked file. P10 cites it.

### TR-008 · MAJOR · fixed

- About: O12, C14, C15
- Evidence: test-plan.md § Cases C14 checks that `git status` is unchanged, and C15 covers only reading a tracked manifest. FR-008 and AC7 keep the setting out of every tracked file, and contracts/cli.md says the command "refuses to save when Git tracks the manifest". research.md R5 says a worktree's manifest is deleted with the worktree, so it isn't read.
- Why it matters: code that saves without checking writes the private repository's path into a committed file. Code that saves to the worktree's manifest reports success for a setting no sync reads.
- Response: Fixed by C14, which checks exit 1 and an unchanged file for a tracked manifest, and by C38, which sets the path from a linked worktree and reads it from the main checkout.

### TR-009 · MAJOR · fixed

- About: O18, C20
- Evidence: test-plan.md § Cases C20 says "one sync sends the measurement". FR-011 says the command sends "every measurement of this project that the private repository doesn't have", and design.md § Key Assumptions says the shared `measurements/` folder is "Verified by a test with two branches", which no case is.
- Why it matters: code that sends only one branch, or that lists only the first folder level and misses a branch named `fix/41-x`, passes C20. Those measurements would exist only on the machine, with a message saying everything was sent.
- Response: Fixed by C20, which leaves two branches unsent, one named `fix/41-x`, and sends both in one sync.

### TR-010 · MAJOR · fixed

- About: O14, C16, P2
- Evidence: test-plan.md § Obligations O14 and § Cases C16 list only the spec store, the code repository, and shared remotes. contracts/cli.md also refuses "it isn't the top of a Git checkout" and "its branch has no upstream to push to". `_spec_store.store` returns `committed_not_backed_up` with exit 0 when there is no upstream.
- Why it matters: a sync that trusts the store's exit code would report a measurement as sent when nothing left the machine, and a folder inside another repository would be accepted as a private repository.
- Response: Fixed by C16, which refuses a folder that isn't a checkout's top and a branch with no upstream, and by C17, which covers an upstream lost after the path was set and checks that it doesn't read as sent.

### TR-011 · MAJOR · fixed

- About: O4, O5, C5, C6, P1
- Evidence: test-plan.md § Failure families cites C5 and C16 for P1, and leaves out C6, whose check also matches file names in text. C5 tries letter case and subfolders, and C6 doesn't. research.md R3 reads `git log --name-only`, which quotes a path holding a non-ASCII character unless `-z` is given. measurements-stay-private.md L1 requires that the rest of the folder gets through, and the existing `left_out` check matches the bare prefix `measurement`.
- Why it matters: a commit under a folder such as `41-café/` could be pushed because its quoted name ends in `"`. A pattern that is too broad would leave a user's `measurement-notes.md` out of the store or refuse to push it.
- Response: Fixed by C6, which adds another letter case, a non-ASCII folder, a copied file, and a commit that only deletes a measurement, and by `measurement-notes.md` in C5 and C6. P1 cites C6.

### TR-012 · MAJOR · fixed

- About: O35, C37, P11
- Evidence: test-plan.md § Cases C37 says "read the installed cleanup skill beside `wfctl cleanup --help` and the contract". testing-policy.md says a change under `wfctl/agents/` "also runs `uv run wfctl install-skills` and exercises what changed".
- Why it matters: reading doesn't show that the skill's steps work when the save fails or the private push fails, which are the two outcomes this change adds to the skill.
- Response: Fixed by C37, which installs the skills and follows the cleanup skill through a saved, an unsent, and a failed measurement.

### TR-013 · MINOR · fixed

- About: O32, C35
- Evidence: test-plan.md § Cases C35 uses `https://user:token@host/x`, while O32 says a reason holds "no user name or token from a URL". A token is also written alone, as `https://token@host/x`.
- Why it matters: a pattern that expects a colon passes C35 and prints the token.
- Response: Fixed by C35, which adds `https://token@host/x`.

### TR-014 · MINOR · fixed

- About: contracts/cli.md, `wfctl store measurements`
- Evidence: test-plan.md § Obligations has no row for the exit column in data-model.md § Sync result. O16 covers a removal with no path set, not the command.
- Why it matters: a failed sync that exits 0 would look like success to a script.
- Response: Fixed by O36, which states the exit code of each of the five states, and by C17, C20, C39, and C40.

### TR-015 · MAJOR · fixed

- About: O18, AC5, C19, C20
- Evidence: test-plan.md § Cases C20 says "with two branches unsent", which a test can set up by never running a sync. C19 has the failed push, and it checks only that the removal finishes and names the command. AC5 says "When the private push fails, the removal goes ahead and wfctl reports the failure. A later sync sends the measurement once", and US3 scenario 4 and SC-003 start from a failed push too. That push leaves the copy already committed in the private checkout.
- Why it matters: code that compares the private folder with the checkout's files finds them equal after a failed push and prints that every measurement is already in the private repository. It passes C19 and C20, and the measurement never leaves the machine.
- Response: Fixed by C44, which restores the remote after a failed push, runs `wfctl store measurements`, and checks that the measurement is on the remote in one commit and that a second run adds none. O18 cites it.

### TR-016 · MINOR · fixed

- About: O36, C16, C17
- Evidence: test-plan.md § Obligations O36 says `wfctl store measurements` exits 1 for `refused` and cites C16. C16 tests the setting command, `wfctl measurement-repo`. C17 is the case where a sync refuses a path, and it gives no exit code and isn't listed for O36.
- Why it matters: `store measurements` could exit 0 on a refused path, and a script would read that as sent.
- Response: Fixed by C17, which now checks that a refused sync exits 1 and doesn't read as sent, and by O36, which cites C17 in place of C16.

### TR-017 · MINOR · open

- About: O29, C32
- Evidence: test-plan.md § Cases C32 says that when the save fails too, the hook "prints the command that saves an untracked file ahead of the one that removes the worktree". plan.md design 5 names two commands for that stop: "`wfctl archive unsaved <worktree>`, and `wfctl store specs --overwrite` when the spec folder is inside the worktree". No case has a spec folder inside the worktree when this stop happens. C26 has one, but its removal succeeds. `wfctl archive unsaved` doesn't cover the folder, since `archive_unsaved_cmd` saves with no extra folders and `_archive.py` leaves the spec folder out of a listed folder's copy.
- Why it matters: code that prints only `wfctl archive unsaved` passes C32. A user who then follows the printed commands deletes the worktree with the only copy of its latest spec files. It takes an early error in the hook and a failed measurement in the same removal, so it's rare.
- Response: have C32 also run the exit 1 half with the spec folder inside the worktree, and check that `wfctl store specs --overwrite` is printed ahead of the command that removes it.

## Disagreements

- When the spec store holds a commit with a measurement, `wfctl cleanup` can't back up the spec folder. FR-007 could be read as letting that removal go ahead. The reviewer reads it as covering only the measurement, so the worktree is still kept for its unsaved specs, as today. The plan has no case either way.
- C46 keeps an older measurement out of the state store's commit, and doesn't check that the output says so. For a review file it leaves out, `_state_store.py` prints a line, but it picks those files with `is_sensitive`, which a measurement won't match. No source asks for a line about measurements, so this isn't a finding.

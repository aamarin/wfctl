# Test plan: Review reports stay local unless the project allows sync

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | ed651ffe515b051db835fca0187626ea2786430a |
| spec.md | 55c002c342d4b222ed05b62ae08bea1b96ad07fb |
| plan.md | 0dd59e1fba32608fb43730733e89864f341ec140 |
| research.md | 3ec6edce24b22e929941273e4fdd2e889d1be73f |
| data-model.md | 4c749365f741e957d0ef106538380d0fdce56aa6 |
| quickstart.md | e33e0d3d3025c77c1cf5b7a80675757d7246d4d2 |
| contracts/cli.md | 3049fe341a38c660158b61558f4d9c1ea648277f |
| docs/architecture/review-report-single-destination.md | 50c66ac9630b9dcca241f9da5e622530018ed104 |
| docs/architecture/security-findings-filing-opt-in.md | 6fad4e03319b51eca739bb3afd21b7af4bbbf4dc |
| docs/architecture/state-commit-needs-own-repo.md | 5c6d2264778826173465786ac24cde8a8f4be20d |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e |
| docs/architecture/design/1175-one-release-check.md | 68a9a79128bf1f2938dc28c3356b3aa7ed91c889 |
| docs/architecture/design/1175-reports-join-after-push.md | 8c09b1e9549483bac554ca3ea73683802a84adfd |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| issue #1175 | 4d959977e654a5508a4c5a5bbd2f02497a4e608b |

## Policy

`docs/architecture/testing-policy.md` applies, and no exemption is claimed. Each case marked `yes` below has its test committed failing before the code. The change edits files under `wfctl/agents/`, so the author also runs `uv run wfctl install-skills` and exercises the skills.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002 | A review run tells each reviewer a path in the private folder, and `run.json` is in the state dir | integration, walkthrough | planned | C1, C27 |
| O2 | FR-001 | `findings.json`, the brief, and the copy kept before a format fix are written to the private folder, including when an older run's record is rewritten | integration | planned | C2, C45 |
| O3 | FR-003 | The private folder has mode 0700, and a Git repository above it sees no untracked files in it | integration | planned | C3 |
| O4 | FR-001, FR-003, FR-004, spec.md Edge Cases, review-report-single-destination I8 | If a pinned state dir or a link would put a report inside the state repository, or inside any repository that doesn't ignore it, wfctl refuses to write it and says why. This holds for the folder the file goes in, as well as the branch's private folder. A refusal saves nothing, and creates nothing in the state repository | integration | planned | C4, C36, C70 |
| O5 | FR-005, SC-004 | Each reading command finds a report in the private folder and one in the state dir, and prefers the private one | integration | planned | C5, C6 |
| O6 | FR-006, FR-011, SC-001, review-report-single-destination I1 | With the setting missing from the trunk, neither the command nor the removal hook commits or pushes a report, and the store exits 0 | integration | planned | C7, C8 |
| O7 | FR-006, review-report-single-destination I2 | An invalid or unreadable setting, or no default branch on `origin`, keeps the reports local. With reports to send, the store prints the `ℹ` line from contracts/cli.md with the reason, and exits 0 | integration | planned | C9 |
| O8 | FR-007, review-report-single-destination E1, E2 | A setting turned on in the branch, or through `set-head` onto the branch, keeps the reports local | integration | planned | C10 |
| O9 | FR-008, review-report-single-destination I3, I4 | Every answer other than private keeps the reports local, and so does more than one push address, whatever GitHub says about each one | unit, integration | planned | C11, C12, C35, C38, C60, C64, C65 |
| O10 | FR-009, spec.md User Story 2 scenario 4, plan.md One store run | If the setting or GitHub's answer changes after the report commit is built, or the push addresses change after the store checked them, nothing is pushed, the store says why and exits 1, and the state repository's branch holds no report | integration | planned | C13, C65 |
| O11 | FR-010, review-report-single-destination I7 | A store from one project leaves another project's reports out | integration | planned | C14, C44 |
| O12 | FR-011, review-report-single-destination I6 | A report in the state repository that wfctl didn't copy, staged or not, isn't committed | integration | planned | C15 |
| O13 | FR-012, review-report-single-destination I5, plan.md One store run and Unpushed commits | An unpushed commit that adds or changes a report stops the push, whatever the setting or GitHub's answer, including when a later commit deleted the report. The commit is unchanged, and GitHub isn't called. The store names the reports, says the user decides what to do with the commit, and exits 1. If the list of files can't be read, nothing is pushed either | integration | planned | C16, C37, C61, C63, C69 |
| O14 | FR-013, review-report-single-destination L1 | If no unpushed commit holds a report, the rest of the state is pushed whatever the setting or the remote, including after a merge that brought in reports the upstream already has | integration | planned | C7, C11, C40, C48 |
| O15 | FR-008, review-report-single-destination L2 | With sync on and one push address that GitHub confirms is private, this project's reports reach that address | integration | planned | C17, C60, C64 |
| O16 | FR-014, SC-003, plan.md Push addresses | The store never calls GitHub if there are no reports to send, if sync is off, if there's more than one push address, or if it stops because a push would send old reports or because it can't tell | integration | planned | C7, C8, C17, C18, C49, C56, C57, C59, C60, C63, C69 |
| O17 | FR-015, SC-005 | With sync on and an unconfirmed remote, the store names the reason and exits 1, and the worktree removal goes ahead | integration | planned | C11, C19, C38 |
| O18 | FR-016 | No line wfctl prints holds a username or token from an address, including in a reason git gives | unit, integration | planned | C20, C62 |
| O19 | FR-017 | A state repository that already holds reports gets one line with the count while sync is off, saying the setting doesn't take them back, and the files are unchanged | integration | planned | C21 |
| O20 | FR-018, review-report-single-destination L3 | Either setting alone allows only its own destination | integration | planned | C22, C23 |
| O21 | FR-019 | `wfctl check config` reports a `sync_security_findings` that isn't `true` or `false` | unit | planned | C24 |
| O22 | FR-020 | `wfctl review hold` saves the details from standard input in the private folder and prints the path. With an empty title or empty details, it saves nothing and exits 1 | integration | planned | C25, C36 |
| O23 | FR-021 | The skills hand findings to wfctl and name no destination | unit, walkthrough | planned | C26, C27 |
| O24 | FR-011, FR-012 | A deleted report is committed, the push goes through after the remote has moved, and a commit that only deletes reports doesn't stop it | integration | planned | C28 |
| O25 | FR-006, Edge Cases | A store run outside any project keeps reports local | integration | planned | C29 |
| O26 | FR-012, spec.md Clarifications, plan.md One store run | A push stopped by another project's report names that project. After a failed push, neither of two projects that both have reports stops the other's store | integration | planned | C30, C50 |
| O27 | FR-010, plan.md How it works 3 | With `WFCTL_STATE_DIR` set and sync on, reports stay local and the store says why and exits 1 | integration | planned | C31 |
| O28 | design/1175-review-folders-value.md Verification | Only the module that holds `ReviewFolders` builds a path under `reviews/`, or joins a report, `findings.json`, or `brief.md` onto a run's folder | unit | planned | C32 |
| O29 | FR-012, plan.md How it works 1 | If the remote has moved and an unpushed commit holds a report that fails a check, the store stops before the rebase, and the commit ids don't change | integration | planned | C33 |
| O30 | plan.md How it works 4 | A command that only reads, including the worktree guard, doesn't create the private folder | integration | planned | C34 |
| O31 | spec.md User Story 4 scenario 2, FR-001 | With sync off, the store leaves a held finding on the machine, and treats one in the state repository or in an unpushed commit as it treats a report | integration | planned | C39 |
| O32 | FR-001, FR-011, plan.md Which files are sensitive | A reviewer's scratch file beside the numbered runs, and a report directly under `reviews/`, stay local and stop a push as a report does | integration | planned | C40 |
| O33 | FR-013, plan.md Edited reports | With an edited tracked report and a remote that has moved, the rest of the state is pushed and the edit is kept, in every way the rebase can end. While a rebase is still in progress, the saved copy stays and the store prints its path | integration | planned | C41, C47, C51 |
| O34 | Clarifications 1, plan.md Which reports the store sends | With sync on, the store never sends a report to a path that the state repository's history has held, that a file in its working tree already uses, or that it ignores. Reports that differ from the state repository's versions get the line with the count, and deleted ones aren't counted | integration | planned | C14, C42, C52 |
| O35 | FR-001, plan.md Run numbers | A new run never uses a number that either folder holds, and never counts an earlier run's report | integration | planned | C43 |
| O36 | FR-010, review-report-single-destination I7, plan.md Two checkouts | With two checkouts of the same folder name and sync on in one, a branch folder both wrote to stays local, the line names the other checkout, and the store exits 1. A folder only the current checkout wrote to is sent, from any of its worktrees | integration | planned | C44 |
| O37 | FR-011, FR-013, plan.md One store run | If the push of the report commit fails, the state repository's branch holds no report. If the remote rejected it, the rest of the state is pushed, and the store says why the reports stayed and exits 1. If the reports arrived although git reported a failure, the push counts as one that worked. A later store sends reports that stayed | integration | planned | C53 |
| O38 | FR-020, plan.md Held finding names | Held findings saved on two machines for one branch both reach the upstream | integration | planned | C54 |
| O39 | plan.md One store run | Whether or not the reports are sent, the user's index holds nothing new and an edited report keeps its edit. After a push that worked, the branch moves to the pushed commit, or the next store brings it up to date | integration | planned | C13, C17, C53, C55 |
| O40 | review-report-single-destination I13, L1, SC-001, FR-012, FR-013, plan.md Push addresses | If a push address lacks commits that hold reports, or the store can't tell while the history holds one, nothing is pushed to any address, whatever the setting, and the store exits 1. This holds for a single push address too. The check covers what the rebase brings in. If the history holds no report, the store tries the push, and the rest of the state reaches each address that accepts it. One repository under two addresses doesn't stop the push | integration | planned | C56, C57, C60, C61, C63, C68, C69, C71 |
| O41 | plan.md One store run | With `commit.gpgSign` on, the report commit is signed. If signing fails, the rest is pushed and the store says why the reports stayed and exits 1 | integration | planned | C58 |
| O42 | plan.md Which reports the store sends | A run's reports are sent only once the run is complete | integration | planned | C59 |
| O43 | FR-009, review-report-single-destination I14, plan.md One store run | Every fetch, every push, and every read of a push address reaches the exact address the store recorded at the start and checked, whatever the config says by then. The user's config is unchanged. The store never says nothing was pushed after a push that worked | integration | planned | C57, C65, C66, C67, C68, C71 |
| O44 | FR-013, plan-review.md PR-070 | The store never moves a branch in a way that drops a local commit, including when the upstream's tracking branch is the checked-out branch | integration | planned | C67 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `review start` prints report paths in the private folder and writes `run.json` to the state dir | O1 | yes |
| C2 | new: each file built from a report is written to the private folder | O2 | yes |
| C3 | new: the private folder is readable only by the user and ignored by a repository at `$HOME` | O3 | yes |
| C4 | new: with a pinned state dir, and with a symlink, that put the private folder in the state repository, `review start`, `relay`, `review findings`, and `review hold` each refuse and write nothing | O4 | yes |
| C5 | new: a report in the private folder is found by `review check`, `review findings`, `relay`, the brief, `measure`, `review agent-sign-off`, and `review start` at the round cap | O5 | yes |
| C6 | new: a report only in the state dir is found by the same commands, and the private copy is preferred when both exist | O5 | yes |
| C7 | new: with no setting on the trunk and reports in the private folder, the store pushes the handoff and no report, prints no line about reports, and fails the test if the lookup is called | O6, O14, O16 | yes |
| C8 | new: the worktree removal hook does the same, with the same check on the lookup | O6, O16 | yes |
| C9 | new: with a private answer from the lookup, `"yes"`, `1`, `null`, broken JSON, and no default branch each keep the reports local, print the reason, and exit 0. The control is `true`, which sends them | O7 | yes |
| C10 | new: with a private answer from the lookup, reports stay local for the branch's own setting, `set-head` onto the branch, the main branch's own checkout, a detached HEAD, a narrow fetch, and a branch whose `trunk` key names a local branch with sync on. No line mentions filing a finding. The control sets it on the real trunk, which sends them | O8 | yes |
| C11 | new: with sync on, public, internal, a timeout, and a failed lookup each push the rest, name the reason, and exit 1 | O9, O14, O17 | yes |
| C12 | new: a GitLab address, an SSH alias, and a look-alike host are each not confirmed. HTTPS and SSH forms of a private GitHub address are | O9 | yes |
| C13 | new: the lookup passed to `store_state` answers private before the report commit is built and public after. Nothing is pushed, the store exits 1, and the branch holds no report. A second run turns the setting off on the trunk instead, with the same result. In both, nothing is staged afterwards and an edited tracked report keeps its edit. The next store, with a public answer, pushes the rest of the state | O10, O39 | yes |
| C14 | new: with sync on and a private answer, a second project's reports don't reach the upstream or enter any commit, and the current project's reach the upstream. A linked report, a linked run folder, the `.checkouts` file, and `kept-review-heads/heads.bundle` in the current project's private folder don't | O11, O34 | yes |
| C15 | new: with sync on and a private answer, a staged and an unstaged report that wfctl didn't send stay out of every commit, and one from the private folder reaches the upstream | O12 | yes |
| C16 | new: an unpushed commit from the current project that holds a report stops the push in three runs: sync off with a private answer, sync on with a public answer, and sync on with a private answer. Nothing is left to send in any of them, and the test fails if the lookup is called. A commit whose report a later one deleted, and one from another project, also stop it. So does one in a pinned state dir, where the line names the commit instead of a project. Each run keeps the commit ids, prints the reports and the line about the commit, and exits 1. The control is the same commit with no report, which is pushed | O13 | yes |
| C17 | new: with sync on and a lookup that answers private for a local remote, the upstream holds the report and the rest of the state, the local branch is at the pushed commit, the line gives the count, and the lookup ran twice for one push address | O15, O16, O39 | yes |
| C18 | new: with no reports, the lookup is never called | O16 |  |
| C19 | new: a removal goes ahead after the store exits 1 | O17 | yes |
| C20 | new: a username with a token, a token alone, `ssh://user@host`, and a non-GitHub address with credentials are each cleaned. The whole output of `wfctl store state` with the last one, which fails locally, holds no credential and says GitHub didn't confirm the address. It uses the `real_remote` marker and the real lookup | O18 | yes |
| C21 | new: with sync off, old reports from two projects in the state repository stay there, and the line counts only the current project's. With sync on, the line doesn't print | O19 | yes |
| C22 | new: sync on and filing off refuses `issue create --security`. Filing on and sync off keeps the reports local, with a private answer from the lookup | O20 | yes |
| C23 | reused: tests/test_issue_security.py::test_a_security_finding_is_refused_unless_the_trunk_allows_it, tests/test_issue_security.py::test_a_security_finding_is_filed_where_the_trunk_turns_it_on, tests/test_issue_security.py::test_a_trunk_git_cannot_read_refuses_the_finding | O20 |  |
| C24 | new: `check config` reports a string and a number, and accepts both booleans and a missing key | O21 | yes |
| C25 | new: `review hold` saves the details with mode 0600, and a second one doesn't replace the first | O22 | yes |
| C26 | new: each installed skill in plan.md Skill changes names `wfctl review hold` or the `run:` path where it should, and none names a folder for a finding | O23 | yes |
| C27 | walkthrough: after `uv run wfctl install-skills`, one review run with a Claude and a Codex reviewer. Then follow the finding skill with a refused security finding, once with plain details and once with details that quote a command the worktree guard blocks. Both are under `held-findings/`, and the scratch file is gone | O1, O23 |  |
| C28 | new: an old report is deleted, the upstream moves, and the store commits the deletion, rebases, and pushes | O24 | yes |
| C29 | new: with a private answer from the lookup, `wfctl store state` from a folder outside any project leaves reports out, and an unpushed commit that holds one stops the push. The control runs from a project that allows sync, with no such commit, and sends its private reports | O25 | yes |
| C30 | new: project B's store stops on an unpushed commit from an older wfctl that holds A's report. It names A and doesn't say to run the store from A | O26 | yes |
| C31 | new: with a pinned state dir, sync on, and a private remote, no report is committed and the line names `WFCTL_STATE_DIR` | O27 | yes |
| C32 | new: no other module under `wfctl/` joins a path under `reviews/`, globs there, or joins a report, `findings.json`, or `brief.md` onto a run's folder | O28 | yes |
| C33 | new: the upstream moves while an unpushed commit holds a refused report, and the commit ids are the same after the store | O29 | yes |
| C34 | new: `review check`, `status`, and the guard's PR check leave no private folder behind on a branch that never ran a review | O30 |  |
| C35 | new: the real lookup with a fake `gh` on `PATH` allows only `private`. `public`, `internal`, empty output, a nonzero exit, a timeout, and no `gh` each mean not confirmed, and the call has `--hostname github.com` and the store's timeout | O9 | yes |
| C36 | new: `review hold` with an empty title, and with empty standard input, saves nothing and exits 1 | O4, O22 | yes |
| C37 | new: a first push whose root commit holds a report, with `log.showRoot=false` set, a merge commit that adds a report neither parent has, a merge of an unpushed side branch that holds one, and a report that arrives by a rename each stop the push. So do a report behind a replace ref and one in a signed commit with `log.showSignature=true` | O13 | yes |
| C38 | new: sync on with no upstream copies no report, names the reason, and exits 1 | O9, O17 | yes |
| C39 | new: with sync off, a held finding stays out of the commit. One staged in the state repository stays out too, and one in an unpushed commit stops the push | O31 | yes |
| C40 | new: `reviews/security/runs/s1-scratch/probe.py`, `reviews/security/scratch-s1/x`, `reviews/security/runs/s1-scratch/run.json`, `reviews/security/runs/001/sign-off.json`, and `reviews/r1.md` stay out of the commit and stop a push. `run.json`, `sign-off.json`, and `last-reviewed.json` reach the upstream | O14, O32 | yes |
| C41 | new: an edited tracked report, with a remote that moved, with a remote that changed the same report, and with a conflict in another file that stops the rebase, which the store undoes. After each one, the report holds the edit, `git status` lists it, and no saved copy is left | O33 | yes |
| C42 | new: with sync on, a newer report is in the state repository, and the private folder holds an older one. It isn't sent, and the line counts it without saying which is newer. The same holds when the newer one is only on the remote as the store starts, and the upstream keeps it. A deleted report isn't sent or counted, also with `log.showRoot=false`, with `log.showSignature=true`, and after a merge that dropped it. A report changed after it was sent isn't sent, and is counted. One that matches isn't counted | O34 | yes |
| C43 | new: `review start` after the state dir is deleted takes the next number, and `review check` doesn't count the old report at the same head. In a second run, only the state dir holds earlier numbers, and the new run takes the next one. In a third, a second branch in a pinned state dir does the same | O35 | yes |
| C44 | new: two checkouts named `api` write to one branch folder, and a store from the one that allows sync sends nothing from it. Controls: a report written from one worktree is sent by a store from another worktree of the same checkout, and after the checkout moves. A folder with no `.checkouts` file stays local | O11, O36 | yes |
| C45 | new: an older run's `findings.json` is only in the state dir, and a later table marks its finding as security. The private copy has no details, the state dir's copy is unchanged, and readers use the private one | O2 | yes |
| C46 | withdrawn: the commit trailer it checked is no longer in the plan. C16 shows that every unpushed commit with a report stops the push | — | |
| C47 | new: a store killed after it saves an edit and before the rebase starts leaves the saved copy, and the next store restores it. With a new edit in the state repository and a remote that moved, the next store rebases, the report keeps the new edit, and the older saved copy is unchanged and its path printed | O33 | yes |
| C48 | new: the user merges an upstream that holds a report, with a local commit that holds none, and the store pushes. A merge that only deletes a report doesn't stop it either. C37's merge is the control | O14 | yes |
| C49 | new: with sync on, a second store after every report was sent has nothing to send, doesn't call the lookup or the network, and exits 0 | O16 | yes |
| C50 | new: projects A and B both allow sync and have reports, and A's push fails while the remote is unreachable, then B's. Once the remote is back, B's store and then A's each send their own reports and exit 0 | O26 | yes |
| C51 | new: `git rebase --abort` fails, and, in a second run, the store is killed partway through the rebase. In both, the saved copy stays. A store during the unfinished rebase stops and prints its path. After the user runs `git rebase --abort`, the next store restores the edit | O33 | yes |
| C52 | new: with sync on, an untracked report in the state repository and a path its `.gitignore` covers each keep the private report at that path out, and the rest is pushed. The line counts the untracked report if it differs, and never the ignored path. A report at another path is sent | O34 | yes |
| C53 | new, with one push address: the remote refuses a push that holds a report and accepts the rest. The rest of the state reaches the upstream, the branch holds no report, the line gives git's reason, and the store exits 1. With a timeout instead, the store reads the address again. If the reports didn't arrive, it says they stayed and exits 1. If they did, it says they were sent, moves the branch to the pushed commit, and exits 0. If the address can't be read, or another machine has pushed on top so it holds a commit this machine doesn't have, it says it couldn't tell, pushes nothing more, and exits 1. After each run where they stayed, the branch holds no report, nothing is staged, and an edited tracked report keeps its edit. If the remote refuses the second push too, the store prints today's failure line and exits 1. The next store sends the report once the remote takes it | O37, O39 | yes |
| C54 | new: two clones of one state repository each save their first held finding for the same branch, one before and one after it fetches the other's. Both findings reach the upstream | O38 | yes |
| C55 | new: the push works but git refuses to move the branch. The store exits 0, and the next one brings the branch to the upstream and sends nothing twice | O39 | yes |
| C56 | new: the history holds an old report the fetch address already has, and an empty push address is added with `git remote set-url --add --push origin <new>`. It runs once, so the new address is the only push address, and then with the fetch address added back, so there are two. Each one runs with sync off, and with sync on, a report to send, and a lookup that would answer private. In all four runs nothing reaches any address, the line names the new address, the lookup is never called, and the store exits 1. Controls, with sync off: the only push address reaches the same repository as the fetch address under another form, two addresses reach one repository, and the history holds no report. Each control pushes the rest of the state and exits 0 | O16, O40 | yes |
| C57 | new: with the history holding an old report, one of two push addresses can't be read, then is at a commit this machine doesn't have. Each run has sync off. In each one nothing reaches either address, and the store names the address and the reason and exits 1. A third run has the unreadable address as the only one, with sync on, a report to send, and a lookup that would answer private. It gives the same result, and the lookup is never called. Control: both addresses hold the old report, and an `insteadOf` rule matches one address as `git remote get-url --push --all` prints it, so git would rewrite it a second time, to a third repository. Both addresses get the rest of the state, the third repository gets nothing, and the store exits 0 | O16, O40, O43 | yes |
| C58 | new: with `commit.gpgSign` on and a fake signing program, the report commit is signed. With the rest already committed and a program that then fails, the rest is pushed, no report is, and the store names the reason and exits 1 | O41 | yes |
| C59 | new: with sync on and only a run whose `run.json` has no `completed_at`, the store sends no report, never calls the lookup, and exits 0. With a completed run beside it, only the completed run's reports are sent. Once the first run completes, the next store sends its reports | O16, O42 | yes |
| C60 | new: with sync on, a report to send, no report in the history, and two push addresses that the lookup would call private, both addresses get the rest of the state and no report. The line says wfctl sends reports to only one address, the lookup is never called, and the store exits 1. Control: one address is removed, and the next store sends the report to the other and exits 0 | O9, O15, O16, O40 | yes |
| C61 | new: an unpushed commit holds a report, and `git log` fails while the store lists unpushed files. In a second run, the list has a status the store doesn't know. In a third, with C56's setup, the list over the whole history fails. Each run pushes nothing, says why, and exits 1. Control: the same setup with a working `git log` stops, names the report, and gives the commit that added it, for an ordinary commit and for a merge | O13, O40 | yes |
| C62 | new: a unit test builds each line that prints an address or git's reason, with a username and token in both, and finds neither in the output. One `wfctl store state` run shows the same, with a report in the history and a push address that holds credentials and fails locally. Like C20, it uses the `real_remote` marker | O18 | yes |
| C63 | new: another machine has pushed a report to the fetch address, and the local history holds none. The store has a local commit to push, and an empty address is the only push address, then one of two. Each runs with sync off, and with sync on, a report to send, and a lookup that would answer private. Nothing reaches any push address, the store names the report and exits 1, and the lookup is never called. Control: the push address is the fetch address, and the rest of the state is pushed | O13, O16, O40 | yes |
| C64 | new: with sync on, a report to send, no report in the history, and one push address that differs from the fetch address, the lookup answers by address. With fetch private and push public, the reports stay local, the rest is pushed, and the store exits 1. With the answers swapped, the push address gets the report and the store exits 0. The lookup is only ever asked about the push address | O9, O15 | yes |
| C65 | new: with sync on and one private push address, the lookup adds a second push address after its first answer. Nothing is pushed to either address, the store says the addresses changed, and it exits 1. A second run has an old report in the history that the first address already has, and the first answer is public. The added address is empty, and it gets nothing, and neither does the first. Control: the lookup changes nothing, and the report is sent | O9, O10, O43 | yes |
| C66 | new: with sync on, a report to send, and one private push address, a `git` wrapper on `PATH` changes the config just as the push starts, after the store's last read of the addresses. It adds a second push address in the first run. In the second, it adds `insteadOf` and `pushInsteadOf` rules that send the exact checked address to another repository. In both runs the checked address gets the report, the other repository stays empty, and the store exits 0. The same two runs with sync off and only ordinary state give the same result. Control: the test runs the plain `git push <remote>` with each change, and the other repository does get the commit | O43 | yes |
| C67 | new: after a store that pushes, the tracking branch is at the pushed commit, and a second store with nothing new makes no network call. With `GIT_CONFIG_COUNT` already set in the environment, the user's entries still apply. In another run, the fetch refspec is `+refs/heads/*:refs/heads/*`, so the tracking branch is the checked-out branch, and the remote has moved. The store doesn't move that branch, the local commit is still on it, and the store prints today's failure line and exits 1 | O43, O44 | yes |
| C68 | new: with sync off and a local commit to push, the history holds an old report the fetch address already has, and the only address is used for both fetching and pushing. A `git` wrapper on `PATH` changes the remote's address to an empty repository as the fetch starts in one run, and right after it ends in another. Nothing reaches either address, the store says the push addresses changed, and it exits 1. Control: the wrapper changes nothing, and the rest of the state is pushed | O40, O43 | yes |
| C69 | new: the local history and a leftover tracking branch hold an old report, and the upstream has been recreated empty. In a second run, the user has rewritten the upstream's branch to leave the report out. Each runs with a local commit to push, once with sync off, and once with sync on, a report to send, and a lookup that would answer private. Nothing is pushed, the store names the report and exits 1, and the lookup is never called. Control: the upstream is recreated empty and the history holds no report, and the rest of the state is pushed | O13, O16, O40 | yes |
| C70 | new: `review start`, `relay`, `review findings`, and `review hold` each refuse, exit 1, and write no report or finding when the exact folder is in a repository that doesn't ignore it. With the state dir in the state repository, there are three setups: the state repository is a folder below the branch's private folder, a link below the branch's private folder leads into it (at `reviews/` for the first three commands and at `held-findings/` for `review hold`), and `wfctl-private` is a link into it. In each one, the state repository gets no new folder and no `.gitignore`. With the shell's state dir somewhere else, there are three more: `wfctl-private/<project>` is itself a repository, the file the command writes is already tracked in a repository above the private folder, and the repository above is broken. `wfctl-private/.gitignore` is already there in these three, and no new folder is created. Controls: a repository at `$HOME` with no `wfctl-private` yet, and no repository at all, each take the file | O4 | yes |
| C71 | new: with sync off, a local commit, and two push addresses, a `git` wrapper on `PATH` adds a third address after the first push works. Both recorded addresses get the commit, the third gets nothing, the store doesn't print that nothing was pushed, and it exits 0. In two more runs, no address is added, and one address refuses the push: the first one, and then the second. The other address gets the commit each time, the store names the address that refused and doesn't print that nothing was pushed, and it exits 1 | O40, O43 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12: address forms and a look-alike host. C37, C40: reports found by path in unpushed commits, whatever folder or commit shape holds them |
| P2 silence reads as success | C11, C35: a lookup that doesn't answer keeps the reports local and exits 1. C36: empty details aren't saved as a finding. C38: no push address isn't read as a private one. C57: an address that can't be read stops the push if the history holds a report. C61: a failed `git log` isn't read as no reports |
| P3 presence stands in for the condition | C69: a leftover tracking branch isn't read as what the upstream holds. C56: one push address isn't read as the fetch address. C9: a key that is present but isn't `true` doesn't allow sync |
| P4 two components disagree | C64: the address GitHub is asked about is the one the push goes to. C5, C6: every reading command finds the same report. C32: no other module builds a path under `reviews/` |
| P5 gate trusts an input the actor can change | C66: the config changes after the last check. C70: a pinned state dir or a link moves the folder a report goes in. C10. C16: the check on unpushed commits trusts nothing a commit says about itself. C44: the agent can write the `.checkouts` file, and the trunk and GitHub still decide. The threat model accepts E3 and S1 |
| P6 fallback inherits another's state | C6, C14, C43, C44: the state dir fallback reads only the current branch, and another project's, checkout's, or run's reports stay out |
| P7 shipped step can't be invoked | C27: the reviewers write where the installed skill sends them |
| P8 second host behaves like the first | C27: one Claude and one Codex reviewer |
| P9 install leaves state behind | C16, C21, C30, C52: commits and reports left by an older wfctl |
| P10 hand-edited value crashes | C9, C24 |
| P11 instructions contradict the code | C26, C27 |

## Escalations

None.

## Assumptions

- `docs/architecture/finding-records-beside-reports.md` has no row under `Inputs`, because this change edits it, and the plan contract gives such a file no row.
- Store tests supply the answer through `store_state`'s lookup parameter, so address parsing doesn't run in them. C12 and C35 run the real function, C35 with a fake `gh`. No automated test shows that GitHub's live answer has the form the code expects, so the completion criteria ask for one live check.
- A Claude reviewer can write to the private folder in auto mode, as `research.md` R1 found. C27 checks it again with the installed skills.
- #1121 keeps its review commit bundles in the same private folder and adds nothing to the store. Both branches agreed that whichever merges second adds `kept-review-heads/heads.bundle*` to the protected paths. If that's this branch, it adds the line with a supplemental case: a bundle that's staged stays out of the commit, and one in an unpushed commit stops the push.
- Whichever of the two branches merges first adds the functions in `core/_private.py`. If that's #1121, C3, C4, and C70 run against its functions.

## Completion criteria

- Every planned case passes in `uv run wfctl verify`.
- C27 has been run on the installed skills, and its result is in the PR body.
- The real lookup has been run once against a live private repository and once against a public one, and the result is in the PR body.
- No test reads or writes the developer's real state repository or private folder.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) fdea045d89eed0d340887d4a7f7a0e91922d1419 on 2026-12-15T18:17Z

## Open clarifications

None.

## Implementation

Coverage: branch coverage of the lines this branch changed in `wfctl/`, measured on 2026-12-15 over 15 test files with 1147 tests. The uncovered lines are listed under Gaps. This run came before c9f57c05, which added tests for the ones that decide whether a report leaves the machine.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C3 | tests/test_private_folder.py::test_the_folder_is_the_users_alone_and_a_repository_above_sees_nothing | failed at d8acf305: `assert 509 == 448`; passes at 3f8d0117 |
| C1 | tests/test_review_folders.py::test_start_prints_both_places_and_keeps_only_the_record_in_the_state_dir | failed at 042abcd3: `At index 0 diff: 'reports: ...' != 'run: ...'`; passes at 5da2a794 |
| C2 | tests/test_review_folders.py::test_every_file_built_from_a_report_is_private | failed at 042abcd3: `assert 1 == 0`, no report found; passes at 5da2a794 |
| C4 | tests/test_private_folder.py::test_a_private_folder_inside_the_state_repository_is_refused and ::test_the_exact_folder_is_checked_and_not_only_the_branchs | failed at d8acf305: `assert 0 == 1`; passes at 5da2a794 for `start`, `relay`, and `findings`. The `review hold` run comes with T039 |
| C5 | tests/test_review_folders.py::test_each_command_finds_a_report_in_either_place[private] | failed at 042abcd3: `assert 's1 already has a report in run 001' in ...`; passes at 5da2a794 |
| C6 | tests/test_review_folders.py::test_the_private_copy_wins_when_both_places_have_one and ::test_each_command_finds_a_report_in_either_place[state] | the first failed at 042abcd3: `assert Blocker(...) is None`, the second passes before the change since it shows behavior it keeps; both pass at 5da2a794 |
| C7 | tests/test_report_sync.py::test_a_store_pushes_the_handoff_and_no_report | failed at 042abcd3: `assert {...s1.md...} == set()`; passes at 5da2a794 |
| C8 | tests/test_report_sync.py::test_a_worktree_removal_pushes_the_state_and_no_report | failed at 042abcd3: `assert {...s1.md...} == set()`; passes at 5da2a794 |
| C18 | tests/test_report_sync.py::test_a_store_with_no_reports_never_asks_github | passes at 042abcd3 and 76525b4b |
| C24 | tests/test_config_review_cli.py::test_check_config_reports_a_sync_setting_that_isnt_a_boolean | failed at 042abcd3: `assert (... in ...) is True`; passes at 76525b4b |
| C32 | tests/test_review_folders.py::test_only_the_folders_module_builds_a_path_under_reviews | failed at 488d98d9: `assert ['_review.py:...py:1153', ...] == []`; passes at 1723b10e |
| C34 | tests/test_review_folders.py::test_a_command_that_only_reads_creates_no_private_folder | passes at 042abcd3 and 5da2a794 |
| C43 | tests/test_review_folders.py::test_a_new_run_never_takes_a_number_that_has_reports, ::test_a_new_run_follows_one_only_the_state_dir_holds, and ::test_a_second_branch_in_a_pinned_state_dir_starts_its_own_run | the first and third failed at 042abcd3: `assert False` on `startswith('security run 002 ')` and on the new folder; all pass at 5da2a794 |
| C45 | tests/test_review_folders.py::test_an_older_record_is_rewritten_in_the_private_folder_only | failed at 042abcd3: `assert 1 == 0`, reports only in the private folder; passes at 5da2a794 |
| C70 | tests/test_private_folder.py::test_a_repository_that_wouldnt_ignore_the_report_is_refused and ::test_the_report_is_written_where_nothing_would_commit_it | failed at d8acf305: `assert 0 == 1`; passes at 5da2a794. The `review hold` run comes with T039 |
| C16 | tests/test_unpushed_reports.py::test_an_unpushed_commit_with_a_report_stops_the_push, ::test_a_report_a_later_commit_deleted_still_stops_the_push, ::test_another_projects_report_stops_the_push_and_is_named, ::test_a_pinned_state_dir_names_the_commit, and the control ::test_an_unpushed_commit_with_no_report_is_pushed | failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`; passes at 83f6170a |
| C21 | tests/test_unpushed_reports.py::test_reports_already_pushed_are_counted_while_sync_is_off | failed at b515a7eb with sync off: `assert (... in ...) is not False`; passes at 83f6170a |
| C28 | tests/test_unpushed_reports.py::test_deleting_an_old_report_is_committed_and_pushed | passes at b515a7eb, since the store already committed a deletion; passes at 83f6170a |
| C30 | tests/test_unpushed_reports.py::test_another_projects_report_stops_the_push_and_is_named | failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`; passes at 83f6170a |
| C33 | tests/test_unpushed_reports.py::test_the_commits_keep_their_ids_when_the_remote_moved | failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`; passes at 83f6170a |
| C37 | tests/test_unpushed_reports.py::test_a_report_git_log_leaves_out_by_default_stops_the_push | failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`. Removing any one of the five options from the command fails it or C48; passes at 83f6170a |
| C39 | tests/test_unpushed_reports.py::test_a_sensitive_file_stays_out_of_the_commit and ::test_a_sensitive_file_in_an_unpushed_commit_stops_the_push, with the `held-findings/` path | the second failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`; the first passes from 76525b4b; passes at 83f6170a |
| C40 | the same two tests, and ::test_commits_counts_and_sign_offs_still_sync. Supplemental: ::test_a_state_repository_with_no_commits_leaves_a_report_out | the second failed at b515a7eb: `'✓ pushed ...' != '⚠ nothing was pushed, ...'`; the rest pass from 76525b4b; passes at 83f6170a |
| C41 | tests/test_edited_reports.py::test_an_edited_report_survives_a_rebase and ::test_an_edited_report_survives_a_rebase_the_store_undoes | failed at 4bdfc394: `assert 1 == 0`, cannot rebase: You have unstaged changes; passes at 83f6170a |
| C47 | tests/test_edited_reports.py::test_a_store_killed_before_the_rebase_leaves_the_edit_for_the_next_one and ::test_a_new_edit_isnt_replaced_by_an_older_saved_one | failed at 4bdfc394: `assert 0 == 1`, no saved copy; passes at 83f6170a |
| C48 | tests/test_unpushed_reports.py::test_merging_an_upstream_that_holds_a_report_is_pushed | passes at b515a7eb, since it shows behavior the check has to keep; passes at 83f6170a |
| C51 | tests/test_edited_reports.py::test_an_edit_waits_until_an_unfinished_rebase_is_over | failed at 4bdfc394: `assert 0 == 1`, no saved copy; passes at 83f6170a |
| C56 | tests/test_push_addresses.py::test_an_old_report_doesnt_reach_an_address_that_lacks_it, with the controls ::test_another_form_of_the_fetch_address_already_has_the_report and ::test_every_address_gets_the_state_when_no_report_goes_with_it | failed at 4bdfc394: `assert False` on `startswith('⚠ nothing was pushed')`; passes at 83f6170a |
| C57 | tests/test_push_addresses.py::test_an_address_wfctl_cant_judge_stops_the_push, ::test_an_unreadable_address_alone_stops_the_push, and the control ::test_an_address_git_would_rewrite_twice_is_reached_as_it_was_checked | failed at 4bdfc394: `assert False` on `startswith('⚠ nothing was pushed')`; passes at 83f6170a |
| C61 | tests/test_unpushed_reports.py::test_a_list_of_unpushed_files_wfctl_cant_read_stops_the_push and ::test_the_list_gives_the_commit_that_changed_each_file | failed at b515a7eb: `assert 0 == 1`, and `assert {...} <= set()`; passes at 83f6170a |
| C62 | tests/test_push_addresses.py::test_no_line_prints_a_credential and ::test_a_store_that_cant_reach_an_address_prints_no_credential | the first failed at 4bdfc394: `assert 'ghp_secret' not in ...`. The second passes there, since git 2.43.0 leaves the token out of that error; passes at 83f6170a |
| C63 | tests/test_push_addresses.py::test_a_report_the_fetch_brings_in_doesnt_reach_an_address_that_lacks_it, with the control ::test_a_report_the_fetch_brings_in_is_already_at_the_fetch_address | failed at 4bdfc394: `assert False` on `startswith('⚠ nothing was pushed')`; passes at 83f6170a |
| C67 | tests/test_push_addresses.py::test_a_second_store_with_nothing_new_reaches_no_remote, ::test_settings_the_user_passes_in_the_environment_still_apply, and ::test_a_tracking_branch_that_is_the_checked_out_branch_isnt_moved | passes at 4bdfc394, where git still pushed by the remote's name; passes at 83f6170a |
| C68 | tests/test_push_addresses.py::test_an_address_changed_around_the_fetch_gets_nothing, with the control ::test_an_address_that_stays_the_same_gets_the_state | failed at 4bdfc394: `(['✓ committed ...'], 0) == (['⚠ nothing was pushed: ...'], 1)`; passes at 83f6170a |
| C69 | tests/test_push_addresses.py::test_a_report_the_user_removed_from_the_remote_isnt_sent_again, with the control ::test_a_recreated_remote_gets_the_whole_state | failed at 4bdfc394: `assert False` on `startswith('⚠ nothing was pushed')`; passes at 83f6170a |
| C71 | tests/test_push_addresses.py::test_an_address_added_after_the_first_push_gets_nothing and ::test_one_address_that_refuses_doesnt_stop_the_other | the second failed at 4bdfc394: `assert 'the push failed' in ... and <address> in ...`. The first passes there, since git reads the addresses once per push; passes at 83f6170a |
| C9 | tests/test_report_sync.py::test_a_setting_wfctl_cant_use_keeps_the_reports_and_says_why, with the control ::test_true_on_the_trunk_sends_the_reports | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C10 | tests/test_report_sync.py::test_only_the_real_trunk_can_turn_sync_on, with the control ::test_true_on_the_trunk_sends_the_reports. Supplemental: ::test_an_inherited_git_dir_cant_lend_another_projects_setting | passes at 0ff6f5cf, where the store sent no report at all. The control failed there; passes at fb823829 |
| C11 | tests/test_release.py::test_an_address_github_doesnt_confirm_gets_the_rest | failed at 0af43c81 on an assertion; passes at fb823829 |
| C12 | tests/test_release.py::test_a_private_github_repository_is_confirmed and ::test_any_other_address_isnt_confirmed | the first failed at 0af43c81 on an assertion. The second passes there, where the stub confirmed nothing; passes at fb823829 |
| C13 | tests/test_report_commit.py::test_an_answer_that_changes_before_the_push_stops_it | failed at 0af43c81 on an assertion; passes at fb823829 |
| C14 | tests/test_report_sync.py::test_only_this_projects_own_reports_are_sent. Supplemental: ::test_a_removal_sends_the_reports_and_never_the_bundle | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C15 | tests/test_report_sync.py::test_a_report_wfctl_didnt_put_there_stays_out | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C17 | tests/test_report_commit.py::test_a_private_remote_gets_the_reports_and_the_rest | failed at 0af43c81 on an assertion; passes at fb823829 |
| C19 | tests/test_release.py::test_a_removal_goes_ahead_when_the_reports_stay | failed at 0af43c81 on an assertion; passes at fb823829 |
| C20 | tests/test_release.py::test_every_address_form_is_printed_without_its_user and ::test_the_command_prints_no_credential_when_github_cant_confirm | the second failed at 0af43c81 on an assertion. The first passes there, from 83f6170a; passes at fb823829 |
| C22 | tests/test_report_sync.py::test_each_setting_decides_only_its_own | passes at 0ff6f5cf, where the store sent no report at all; passes at fb823829 |
| C29 | tests/test_report_sync.py::test_a_store_outside_any_project_sends_no_report, with the control ::test_true_on_the_trunk_sends_the_reports | passes at 0ff6f5cf, where the store sent no report at all. The control failed there; passes at fb823829 |
| C31 | tests/test_report_sync.py::test_a_pinned_state_dir_keeps_the_reports | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C35 | tests/test_release.py::test_only_the_word_private_confirms_it and ::test_no_answer_isnt_a_yes | the second failed at 0af43c81 on an assertion. The first passes there, where the stub confirmed nothing; passes at fb823829 |
| C38 | tests/test_release.py::test_with_no_upstream_the_reports_stay | failed at 0af43c81 on an assertion; passes at fb823829 |
| C42 | tests/test_report_sync.py::test_a_report_the_repository_has_is_never_replaced, ::test_a_report_the_user_deleted_isnt_sent_again, and ::test_a_report_changed_after_it_was_sent_is_counted | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C44 | tests/test_report_sync.py::test_a_folder_two_checkouts_wrote_to_is_never_sent, ::test_every_worktree_of_one_checkout_is_the_same_checkout, and ::test_a_folder_that_names_no_checkout_stays_local | the first two failed at 0ff6f5cf on an assertion. The third passes there, where the store sent no report at all; passes at fb823829 |
| C49 | tests/test_report_commit.py::test_a_second_store_has_nothing_to_do | failed at 0af43c81 on an assertion; passes at fb823829 |
| C50 | tests/test_report_commit.py::test_one_projects_failed_push_doesnt_stop_another | failed at 0af43c81 on an assertion; passes at fb823829 |
| C52 | tests/test_report_sync.py::test_a_path_the_repository_wouldnt_take_keeps_its_report | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C53 | tests/test_report_commit.py::test_a_remote_that_refuses_the_reports_still_gets_the_rest, ::test_a_remote_that_refuses_both_pushes_prints_the_usual_failure, ::test_a_push_that_timed_out_before_it_arrived_leaves_the_reports, ::test_a_push_that_arrived_before_it_timed_out_counts_as_sent, and ::test_a_push_nobody_can_check_says_so | failed at 0af43c81 on an assertion; passes at fb823829 |
| C55 | tests/test_report_commit.py::test_a_branch_git_wont_move_catches_up_next_time | failed at 0af43c81 on an assertion; passes at fb823829 |
| C58 | tests/test_report_commit.py::test_the_report_commit_is_signed_when_the_user_signs | failed at 0af43c81 on an assertion; passes at fb823829 |
| C59 | tests/test_report_sync.py::test_a_run_still_going_keeps_its_reports_until_it_completes | failed at 0ff6f5cf on an assertion; passes at fb823829 |
| C60 | tests/test_report_commit.py::test_reports_go_to_a_remote_with_one_push_address_only | failed at 0af43c81 on an assertion; passes at fb823829 |
| C64 | tests/test_release.py::test_github_is_asked_about_the_address_git_pushes_to | failed at 0af43c81 on an assertion; passes at fb823829 |
| C65 | tests/test_report_commit.py::test_an_address_added_while_github_answers_gets_nothing, with the control ::test_addresses_that_stay_the_same_get_the_reports | failed at 0af43c81 on an assertion; passes at fb823829 |
| C66 | tests/test_report_commit.py::test_a_config_change_as_the_push_starts_cant_redirect_it, with the control ::test_a_plain_push_would_be_redirected | the runs with sync on failed at 0af43c81 on an assertion. The runs with sync off pass there, from 83f6170a; passes at fb823829 |
| C25 | tests/test_review_hold.py::test_a_held_finding_is_saved_where_only_the_user_can_read_it and ::test_a_second_finding_doesnt_replace_the_first | failed at 84eb31df: `assert 2 == ...`, no such command; passes at 5e197310 |
| C36 | tests/test_review_hold.py::test_a_finding_with_nothing_in_it_isnt_saved | failed at 84eb31df: `assert 2 == ...`, no such command; passes at 5e197310 |
| C54 | tests/test_review_hold.py::test_two_machines_first_findings_both_reach_the_remote | failed at 84eb31df: `assert 2 == ...`, no such command; passes at 5e197310 |
| C4 | the `review hold` runs: tests/test_private_folder.py::test_a_private_folder_inside_the_state_repository_is_refused[pinned-hold] and [link-hold] | failed at 84eb31df: `assert 2 == ...`, no such command; passes at 5e197310 |
| C70 | the `review hold` runs: tests/test_private_folder.py::test_the_exact_folder_is_checked_and_not_only_the_branchs, ::test_a_repository_that_wouldnt_ignore_the_report_is_refused, and ::test_the_report_is_written_where_nothing_would_commit_it, each with `hold` | failed at 84eb31df: `assert 2 == ...`, no such command; passes at 5e197310 |
| C26 | tests/test_review_fanout_skill.py::test_the_skill_launches_one_reviewer_per_id_with_only_three_values and ::test_each_reviewer_skill_reads_the_run_record_from_its_own_path; tests/test_resolving_findings_skill.py::test_a_private_case_is_filed_where_allowed_and_otherwise_held_for_the_maintainer and ::test_filing_an_issue_hands_a_refused_security_finding_to_review_hold | failed at a34612c0 on an assertion; passes at 1968f2ba |
| C23 | the three reused tests in tests/test_issue_security.py | pass at c9f57c05 |
| C73 | supplemental, from the gap analysis: tests/test_report_sync.py::test_a_git_failure_while_finding_or_committing_reports_keeps_them, ::test_a_report_git_wont_unstage_stops_the_commit, ::test_a_linked_project_folder_sends_nothing, ::test_a_run_with_no_readable_record_isnt_taken_for_finished, and ::test_a_branch_state_dir_that_is_its_own_repository_keeps_the_reports; tests/test_edited_reports.py::test_an_edit_that_cant_be_set_aside_stops_before_the_rebase | written after the code; pass at c9f57c05 |
| C74 | supplemental, for #1121: tests/test_unpushed_reports.py::test_a_review_commit_bundle_stays_out_of_the_commit, ::test_a_bundle_in_an_unpushed_commit_stops_the_push, and the control ::test_other_files_near_a_bundle_still_sync | the first two failed on an assertion before fb823829, not in a separate commit; pass at fb823829 |
| C72 | supplemental: tests/test_private_folder.py::test_a_folder_a_repository_tracks_is_refused_whatever_git_inherits and ::test_a_check_that_runs_out_of_time_is_a_refusal, for O4 | failed at d8acf305: `DID NOT RAISE PrivateFolderRefused`; passes at 3f8d0117 |

### Gaps

1. **C27 hasn't run.** It needs a review run with a Claude and a Codex reviewer, which waits for the orchestrator's review slot. T044 stays open until then. The live GitHub lookup in T044 did run on 2026-12-15: a private repository was confirmed and a public one wasn't, each over HTTPS and SSH, and a missing repository answered 404 and wasn't confirmed.
2. **The full `wfctl verify` (T046) hasn't run.** The pipeline runs it once, after the reviews.
3. **Uncovered git failures.** These branches return git's error as it is: a failed `git diff`, `git checkout`, `git log`, `git ls-files`, or `git update-ref` in the store, outside the calls C61 and C73 cover. Each one stops the store or leaves out a line, and none of them sends a report.
4. **Uncovered, no test planned.** A state repository with no commit at all that also has reports to send, two first writes racing to create `wfctl-checkout-id`, and `gh` or git failing to start for a reason other than being missing.

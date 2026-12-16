# Implementation Plan: Review reports stay local unless the project allows sync

**Branch**: `1175-security-findings-policy` | **Date**: 2026-12-15 | **Spec**: `spec.md`
**Input**: `spec.md`, `design.md`, and the records `design.md` lists

## Summary

Review reports move out of the state repository and into a private folder that only the user can read. `wfctl store state` sends them only if the trunk sets `sync_security_findings` to `true`, the remote has one push address, and GitHub confirms that address is private. A new command, `wfctl review hold`, saves a security finding wfctl refused to file.

The work has two parts. One value, `ReviewFolders`, finds every report, so the move changes one place. One function decides whether reports can leave, and the store asks it before it builds a commit that holds reports and again before it pushes that commit. The commit joins the state repository's branch only after the push works.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, as today. The store calls `git` and `gh`. No new dependency.
**Storage**: Files under `$XDG_STATE_HOME/wfctl-private`, and the user's state repository
**Testing**: `pytest` with throwaway repositories and a supplied answer in place of GitHub's, plus `ruff`, `mypy`, and `wfctl check config`
**Target Platform**: Linux and macOS, locally and in a codespace
**Project Type**: CLI
**Performance Goals**: No GitHub call when there are no reports to send, or when sync is off. Otherwise, at most two calls in one store run
**Constraints**: The store never prints a credential and never deletes a report. It doesn't rebase while an unpushed commit holds a report. `wfctl/core/_paths.py` stays unchanged. Favor the smallest change that meets the spec.
**Scale/Scope**: One PR. Three new modules, and changes to the review, findings, measure, and store modules, `cli.py`, the skills, and the docs.

## Constitution Check

This repository has no constitution, so these gates come from `AGENTS.md` and the accepted records.

| Gate | Source | Before research | After design |
| --- | --- | --- | --- |
| A validation plan exists | template | Pass: `test-plan.md` and `uv run wfctl verify` | Pass |
| Added complexity is justified | template | Pass: both level 3 records name the simpler option they beat | Pass |
| Ownership is stated for each new value | template | Pass: see Ownership | Pass |
| Each failing test is committed before its code | `testing-policy` | Pass: the delivery order below does this | Pass |
| A security control has an accepted threat model | `security-change-needs-threat-model` | Open: `review-report-single-destination.md` is written, and the maintainer accepts it before any code | Same |
| Imports follow the Context Map | `contexts-are-packages` | Pass: `session` already reads from `evidence` (R6) | Pass: no new baseline line or arrow |
| The change adds a release note | `change-carries-release-note` | Pass: `changes/1175.change.md` | Pass |
| State is derived on each read | `session-state-is-re-derived` | Pass: no "already told you" mark is saved | Pass |

## Ownership

| Value | Who decides it | Why nothing else does |
| --- | --- | --- |
| Whether reports can leave | The maintainer, by merging the setting into the trunk | The agent writes the branch, so it could turn the setting on for itself |
| Whether a remote is private | GitHub, asked on each run | A saved answer goes stale when the repository becomes public |
| Which paths are sensitive | `wfctl/evidence/_folders.py` | The store and the readers would otherwise keep two lists that can differ |
| Where the private folder is | `wfctl/core/_private.py` | Both `evidence` and `session` need it, and only `core` can be imported by both without a new arrow |

## Project Structure

### Documentation

```text
1175-security-findings-policy/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
└── test-plan.md
```

### Source code

```text
wfctl/
├── core/_private.py             new: the private folder, its refusal, and the setting's key and check
├── core/__init__.py             re-exports them
├── evidence/_folders.py         new: ReviewFolders, every path under reviews/, and the sensitive path rule
├── evidence/__init__.py         re-exports what session needs
├── evidence/_findings.py        reads and writes through ReviewFolders
├── evidence/_measure/           _sources.py and _collect.py read through ReviewFolders
├── _review.py                   runs, relay, and the blocker check use ReviewFolders; trunk_allows
├── session/_release.py          new: the release check, the GitHub lookup, and address cleaning
├── session/_state_store.py      unstages, checks unpushed commits, builds and pushes the report commit
├── cli.py                       review start, review hold, store state, check config, issue
└── agents/                      the skills and commands that name a destination for a finding
docs/reference.md                the setting, the folder, and the new command
docs/architecture/finding-records-beside-reports.md    amended for the new location
docs/architecture/design/1175-reports-join-after-push.md    replaces 1175-one-release-check.md
changes/1175.change.md
tests/conftest.py                keeps every test out of the real private folder
```

**Structure Decision**: New code goes in the package of the context that owns it, as `contexts-are-packages` requires. `_review.py` hasn't moved into `evidence` yet, and this change doesn't move it.

## Rules that replace the planning files

These rules came out of the plan reviews. `data-model.md`, `research.md`, and `contracts/cli.md` follow them and point here for the detail. Where one of them differs from this section, this section wins.

### One store run (PR-040, PR-044, PR-045)

The state repository's branch never holds a report that this version of wfctl hasn't sent. The store commits and rebases the rest of the state first. It then builds the commit that holds reports beside the branch, pushes it, and moves the branch to it only after the push works. A failed push leaves the reports in the private folder, and the next store tries again.

This list replaces `data-model.md` § One store run and `research.md` R4:

1. **Commit the rest.** Stage everything, unstage each sensitive path that isn't a deletion, and commit.
2. **Find reports to send.** If the setting is `true`, list this project's private files that the rules below let the store send, using the local branch's history. If the setting is anything else, send none.
3. **Stop early if there's nothing to do.** With no unpushed commit and no report to send, the store exits as it does today, with no network call.
4. **Record the addresses, then fetch.** Read the fetch address and the push addresses once, and use those for the rest of the run. Fetch the upstream branch from the recorded fetch address, by a random name as described below, and update the tracking branch from it. What an address holds comes only from what it answered in this run, never from a tracking branch left by an earlier one. If the fetch finds no such branch, the address holds nothing, and the range in step 5 is the branch's whole history. `_fetch_upstream` already works this way, and this change keeps it. A user who recreates the repository to remove published reports is in that state. If the fetch fails for any other reason, the store stops as it does today.
    If the store fetched by the remote's name, an address that changed after the fetch could look like one whose contents it had already read.
5. **Check what the push would send** to each push address (see "Push addresses"). If a commit an address lacks adds or changes a sensitive file, or the store can't tell, stop with `reports_held`. The store pushes nothing, doesn't rebase, and doesn't ask GitHub.
6. **Rebase** if the upstream moved, then run step 5's check again on the commit the rebase made. The fetch can bring in a report another machine sent, and a push address that isn't the fetch address may not have it. If the check stops here, the store pushes nothing.
7. **Check the list from step 2 again**, using the rebased branch's history, since the fetch can bring in a report another machine sent. If no report is left, push the branch as today and finish.
8. **Ask for a release.** GitHub is asked about the push address, never the fetch address. The store refuses if the setting isn't `true`, if there's more than one push address, or if GitHub doesn't confirm the one there is, in that order. If it refuses, push the branch without the reports and print why they stayed.
9. **Build the report commit.** Its parent is the branch's commit from step 6. The store uses a temporary index (`git read-tree`, `git hash-object -w`, `git update-index --cacheinfo`, `git write-tree`, and `git commit-tree`), so the user's index, files, and branch don't change. `git commit-tree` ignores `commit.gpgSign`, so the store passes `-S` if it's on. If signing fails, push the branch without the reports, and print why they stayed.
10. **Ask for a release again.** Read the setting and the push addresses again, and ask GitHub again. If the setting, the list of addresses, or GitHub's answer changed, push nothing, print `⚠ nothing was pushed: <reason>`, and exit 1, as User Story 2 scenario 4 says. The branch holds no report, so the next store pushes the rest of the state.
11. **Push the report commit by its ID**, to the one address GitHub confirmed. It carries the rest of the state with it. If the push fails or times out, read that address again, by the same kind of random name, before printing where the reports are:
    - It holds the report commit: the push worked, so go on to step 12 and exit 0.
    - It doesn't, and it rejected the push: push the branch's own commit once without the reports, and print why they stayed. If that push fails too, the usual line is today's `push_failed` line, and the store exits 1.
    - It doesn't, and the push timed out: stop with `push_failed` as today.
    - It can't be read, or it holds a commit this machine doesn't have, since another machine may have pushed on top of the reports: print `⚠ couldn't tell whether the review reports were sent: <reason>`, push nothing more, and exit 1.
12. **Move the branch** (using `git merge --ff-only --no-autostash`) if the state repository is still on it and has no unfinished work. If git refuses, the reports are already sent, and the next store's rebase brings them in.

**Every push goes only to an address recorded in step 4 and checked in step 5.** `git push <remote>` reads the addresses from the config when it runs, and git can rewrite even an address given on the command line. The store prevents both:

1. Right before each push in steps 7, 8, and 11, it reads the list again. If it differs from the one step 4 recorded, the store pushes nothing, the reports stay on the machine, and it exits 1 with `⚠ nothing was pushed: the state repository's push addresses changed while the store was running`. `_call_remote` already reads the list at that point, so it makes the comparison.
2. It never pushes by the remote's name. It makes up a random name for that one command, such as `wfctl-1d127cdfd9bb047e:`, and maps it to the checked address with `url.<address>.insteadOf` and `url.<address>.pushInsteadOf`. It sets both in the command's environment (`GIT_CONFIG_COUNT`, after any entries already there), so the user's config doesn't change and the address isn't in the argument list. No rule in the user's config can match a name it has never seen, and git rewrites an address only once. If the config changes after the last read, the push still reaches only the checked address.

In a throwaway repository, an added push address and rewrite rules for the exact address, a prefix of it, and `wfctl-` all failed to redirect this push. Naming the address directly wasn't enough, since a `pushInsteadOf` rule for that exact address redirected it.

With two or more addresses, the store pushes the rest of the state to each one in turn. If one fails, it still tries the others, as git does today, and exits 1. Pushing this way doesn't move the remote's tracking branch, so after a push that worked, the store moves it (using `git update-ref`), as `git push <remote>` does. A `pre-push` hook gets the random name instead of the remote's name, and the same address as today. Settings under `remote.<name>`, such as a proxy, don't apply to the push, and settings under `http.<address>` do.

Any unpushed commit that holds a report comes from an older wfctl, or from the user. The store always stops on it, whatever the setting or GitHub's answer, and the user decides what to do with it. That meets FR-012 without working out who made the commit, so the `Wfctl-Reports-From` trailer from the earlier version of this plan is gone. One project's failed push can't stop another project either, since it leaves no commit behind.

A throwaway repository confirmed steps 9, 11, and 12. A rejected push left the branch, the index, and an edited report unchanged, and the branch moved after a push that worked.

The report commit skips the state repository's `pre-commit` hook, because `git commit-tree` runs no hooks. A `pre-push` hook still runs.

When reports are sent, the store prints its usual line for the rest of the state and then:

```text
✓ pushed <n> review reports to <upstream> (<sha>)
```

When the remote rejects the report commit, the second line is `⚠ review reports stayed on this machine: the push failed (<reason>)`, and the command exits 1.

### Push addresses (PR-054, PR-061)

The maintainer limited report sync to one push address on 2026-12-15. If `git remote get-url --push --all` prints more than one distinct address, the reports stay on the machine, the store doesn't ask GitHub, and it exits 1 with:

```text
⚠ review reports stayed on this machine: the state repository pushes to <n> addresses, and wfctl sends reports to only one
```

The rest of the state can still go to every address, but only if the store can establish that no report goes with it. A push sends each address everything that address lacks. If the history holds old reports, a new, empty address would receive all of them, even with sync off. So step 5 works out what each push address lacks:

1. **The address is the fetch address recorded in step 4.** The fetch came from that exact address, so it already shows what it holds.
2. **The whole history of the commit being checked holds no report.** No address can receive one, so nothing else is read.
3. **Otherwise, the store reads the branch at that address** with `git ls-remote`, by a random name as "One store run" describes, so it reads the address the push will reach. It lacks every commit its branch doesn't hold, or the whole history if it has no such branch. If you fetch over HTTPS and push over SSH to one repository, both addresses report the same commit, so old reports there don't stop the push.
4. **The store can't tell** if the address can't be read, or if its branch is at a commit this machine doesn't have. It then pushes nothing.

The first two rules mean that an address that can't be read stops the push only when the history holds a report. Running `git remote set-url --add --push` once replaces the fetch address for pushes, so a single push address goes through the same rules.

When the store can't tell, the first line of `reports_held` is:

```text
⚠ nothing was pushed, because the history holds review reports and wfctl couldn't tell what <address> already has: <reason>
```

Every address, and every reason git gives, has its username and token removed before it's printed (FR-016).

### Unpushed commits (PR-046, PR-051, PR-062)

Step 5 lists files with `git --no-replace-objects -c log.showRoot=true -c log.showSignature=false log --diff-merges=combined --no-renames --format=/%H --name-status -z <range>`. Each commit's entry starts with `/` and the full commit ID. No status starts with `/`, so a field that starts with one where a status is expected is the commit. Git puts a newline before the first status of an ordinary commit and an empty field before a merge's, so the helper removes at most one leading newline from a field where it expects a status, and skips an empty one. The range leaves out what the push address already holds, or is every commit on the branch if the address has no such branch. The same command over every commit answers rule 2 above. This replaces the command in `research.md` R3, which used `-m`. If the command fails, or prints a status the store doesn't know, the store can't tell what the push would send, so it pushes nothing, says why, and exits 1. A failed `git log` prints nothing, so the store reads the exit code before the list.

A replace ref, or a setting that prints signatures, hid a report from the command without the first and third options.

This protection is shared with #1121, which keeps discarded review commits on the machine as Git bundles. The branch that merges first adds these four parts, and the other adds only its own paths:

1. One list of protected paths, which says what may never be in a commit on the state repository's branch. The store unstages them in step 1 and checks for them in step 5. Reports and bundles are both on it, and the report commit in step 9 is the only exception.
2. One helper, `_outgoing_files(run, upstream, commit)`. It leaves out deletions and returns each path with the commit that changed it, which the line for a pinned state dir needs. It reads a file name that isn't UTF-8 without an error. The caller passes what the push address holds as `upstream`, or nothing to read the whole history.
3. One function that pushes to, fetches from, or reads one recorded address, by a random name.
4. One function that works out what each push address holds, by the four rules above. The store runs it on the local commit before the rebase and on the rebased commit after it.

With `-m`, a merge that brought in the upstream's reports counted as unpushed, and every later store pushed nothing. With `--diff-merges=combined`, git lists a file under a merge only if it differs from every parent. A merge's status has one letter for each parent, such as `AA` or `DD`, and only a status made entirely of `D` is a deletion. A report from an unpushed side branch is listed under its own commit.

`reports_held` replaces the usual line, exits 1, and never tells the user to run the store from another project:

```text
⚠ nothing was pushed, because unpushed commits hold review reports
  <project>: <n> reports, such as <path>
  wfctl doesn't rewrite commits, so what to do with them is up to you
```

If the commits are missing only from some push addresses, the first line ends with `that <address> doesn't have`. There's one project line for each project. In a pinned state dir, where the path names no project, the line gives the commit instead: `<sha>: <n> reports, such as <path>`.

### Which files are sensitive (PR-001)

Every path under a `reviews/` folder is sensitive unless it's on this list, and so is every path under `held-findings/`:

1. `reviews/sign-off.json`, `reviews/first-sign-off.json`, and `reviews/agent-sign-off.json`
2. `reviews/<group>/last-reviewed.json` and `reviews/<group>/start.lock`
3. `reviews/<group>/runs/<number>/run.json`

The rule reads the path from the first `reviews` folder in it and matches the whole rest of the path. Reviewers leave probe scripts in folders such as `reviews/security/runs/s1-scratch/`, and older runs left reports directly under `reviews/`. Both are sensitive under this rule. A branch whose own name contains a `reviews/` part keeps its whole state dir local, which is the safe side.

The store uses the same function for what it sends, what it unstages, and what it looks for in unpushed commits. It sends nothing from the private folder that the function doesn't call sensitive, so it can't send a file that the check on unpushed commits would miss.

### Edited reports that are already tracked (PR-002, PR-037, PR-049)

A report that's tracked and then edited is left out of the commit, and git refuses to rebase over it. Two rules keep that from stopping the rest of the state:

1. wfctl writes every new version of a report or `findings.json` to the private folder, including when `wfctl review findings` rewrites an older run's record. It never edits the copy in the state dir, and readers find the private one first.
2. If a rebase is needed, the store first saves each edited tracked report under `wfctl-private/.edits/<hash of the state repository's path>/`. Each save gets its own new folder there, so a second edit to the same report never overwrites the first. The store then puts the committed version back in the state repository and rebases. Once no rebase is in progress, including after the store undoes one that stopped on another file, it restores the edit and then deletes the saved copy.

If a rebase is still in progress, because git couldn't undo it or the store was killed, the edit isn't restored yet. Undoing the rebase later would reset the report and lose the edit, so the saved copy stays.

The next store first checks for unfinished work, as it does today, and stops if it finds any. After that, it restores the saved copy before it stages anything, as long as the report in the state repository has no new edit. If it has one, the store keeps the older saved copy where it is, and saves and restores the new edit as usual if it has to rebase. Every store that leaves a saved copy in place prints where it is:

```text
ℹ an edit to <report> from an interrupted run is saved at <path>
```

This replaces the `update-index` step in the earlier version of this plan. Undoing a stopped rebase deleted the edit there. In a throwaway repository, saving and restoring kept the edit, and the report then showed as edited in `git status`, as it did before.

If the remote changed the same report, the rebase still goes through, and the restored edit shows as a change to the remote's version.

### Which reports the store sends (PR-003, PR-052)

The store sends a private file only if all of these are true:

1. It's a regular file that no link leads to or through, its path is sensitive, and its branch folder belongs to this checkout (see "Two checkouts with the same folder name").
2. The state repository's history has never held a file at that path. A report that's there, or was there and got deleted, is never sent again.
3. No file is at that path in the state repository's working tree. An older wfctl can leave an untracked report there. In a throwaway repository, git then refused to move the branch, and refused every later rebase.
4. The state repository doesn't ignore the path (using `git check-ignore --no-index`), since `git add` would leave it out too.
5. If it's in a numbered run folder, that run's `run.json` has `completed_at`. A reviewer can still be writing while another worktree's removal runs the store, and a half-written report would never be replaced. A run that's never completed keeps its reports on the machine.

As a result, the store can't replace a newer report from another machine, and a report the user deleted stays deleted. If wfctl writes a report again after it was sent, the state repository keeps the version that was sent. That's a limit we chose. Sending the new version would need a rule for which machine's version wins, and a wrong one loses a record with no message. Readers still check the private folder first, as FR-005 says.

If the setting is `true`, the store compares each private file that rule 2 or 3 left out, and no other, with the state repository's file at the same path. It counts the ones whose content differs, and skips a report that was deleted there. The line doesn't say which version is newer, and it doesn't change the exit code:

```text
ℹ <n> review reports differ from the versions in the state repository
```

The store asks the history with `git --no-replace-objects --literal-pathspecs -c log.showRoot=true -c log.showSignature=false log --full-history -m --no-renames --format= --name-only -z <commit> -- <paths>`. Without `--full-history`, git left out a report that a merge had dropped. This check needs `-m`, unlike the one on unpushed commits. A repository with no commits has an empty history.

### Held finding names (PR-050)

`wfctl review hold` saves each finding as `held-findings/<NNN>-<6 random hex digits>.md`. The number is the next one in this machine's folder, and the random part keeps two machines on one branch from choosing the same name. Without it, the second machine's finding would never be sent. The command creates the file with a call that fails if it exists, and prints the name:

```text
✓ held finding 001-3fa9c2: <path>
```

### Run numbers (PR-004)

`wfctl review start` picks the next number after the highest one in either folder, and creates the run's private folder with a call that fails if it exists. A new run can't pick up reports from an earlier one, even after the state dir is deleted or a pinned state dir is removed.

A pinned state dir serves every branch, while each branch has its own private folder. If one branch looks at a run another branch started, it finds no report there, so the run reads as incomplete. That's the safe answer, and the branch starts its own run.

### Two checkouts with the same folder name (PR-005, PR-026)

wfctl names a project after its main checkout's folder, so `~/work/api` and `~/oss/api` share one private folder and one state dir. The path alone can't show which one wrote a report, so wfctl gives each checkout an ID.

1. **The ID.** It's a random value in a `wfctl-checkout-id` file in the repository's shared Git folder (the one `git rev-parse --git-common-dir` prints). Every worktree of one checkout has the same ID, and it stays the same when the checkout moves. Only a command that writes creates it.
2. **Before sending.** Each time wfctl writes to a branch's private folder, it adds its checkout's ID and path to a `.checkouts` file there. The store sends a branch's reports only if that file holds the current ID and no other. A missing file means no. wfctl never sends the file itself.

The store builds a report commit only from folders that pass this check, so it never sends another checkout's reports by mistake. It doesn't need to know who made an unpushed commit, since it stops on every one that holds a report.

When a branch folder holds another ID, the reports stay local, and the store exits 1 if sync is on:

```text
⚠ review reports stayed on this machine: another checkout, <path>, also wrote to <branch>'s private folder
  If that was an earlier copy of this project, delete its line from <path to .checkouts>
```

### Which remote the first check asks about (PR-006)

The store works out the remote and its upstream branch first, with the rules it uses today before a push, and gives the push addresses to the release check. No addresses means not confirmed. If sync is on and there's no upstream, the reports aren't sent, the line reads `⚠ review reports stayed on this machine: the state dir's branch has no upstream`, and the command exits 1.

The release check reads the setting before it asks GitHub, so a project with sync off never makes a call. `trunk_allows` returns one of four answers: on, off, invalid, or unreadable. The store prints nothing for off, and the reason for the last two. On a detached HEAD or in the trunk's own checkout, the answer is off unless the trunk's copy sets the key to `true`, and unreadable if it does, so a user who never turned sync on sees no line. Each setting has its own wording, so the store never prints a line about filing findings.

### The GitHub lookup (PR-011)

One function takes a push address, parses it, runs `gh`, and returns whether GitHub said `private`. A missing `gh`, a nonzero exit, a timeout, and empty or unexpected output all mean not confirmed. `store_state` takes this function as a parameter.

Store tests use a local remote under `tmp_path` and supply the answer through that parameter, since `tests/conftest.py` refuses any other remote. Parsing and the `gh` call are tested on the real function, with a fake `gh` on `PATH`.

## How it works

"One store run" above lists the steps, and `contracts/cli.md` gives the lines a user sees, except where this plan gives a new one. Four points aren't obvious from the spec:

1. **The check on unpushed commits runs before the rebase, and again after it.** A rebase gives commits new ids, and FR-012 says the store never rewrites a commit it stops on. The check needs no answer from GitHub, so the only two checks with GitHub are the ones before and after the report commit is built.
2. **Unstaging replaces excluding.** A report can already be staged when the store starts, and an exclude pattern wouldn't remove it (R2).
3. **A pinned state dir keeps reports local.** Its paths don't name a project, so the store can't show that a report belongs to the current one (R6). #1212 can relax this.
4. **Reading never creates the folder.** The worktree guard reads the last run on every `gh pr create`, including in repositories that never ran a review.

## Delivery order

Each step commits its failing tests first, then the code.

1. Before any code, the maintainer accepts `review-report-single-destination.md` and the amended `state-commit-needs-own-repo.md` and `security-findings-filing-opt-in.md`. Amend `finding-records-beside-reports.md` for the new location, and ask the maintainer to accept it too. The agent accepts none of them. The maintainer also approves `1175-reports-join-after-push.md` before step 6.
2. Add `ReviewFolders` with both folders set to the state dir, and pass it wherever a report is read or written. Nothing changes for the user.
3. Add the private folder, its refusal, and the test fixture that isolates it. Point `ReviewFolders` at it.
4. Add the setting: `trunk_allows`, and the `check config` problem.
5. Add the release check and its GitHub lookup.
6. Change the store: unstage, check the unpushed commits, build and push the report commit, move the branch, and print the new lines.
7. Add `wfctl review hold`.
8. Update the skills, `docs/reference.md`, and the release note.
9. Run `uv run wfctl install-skills` and one review with a Claude and a Codex reviewer (C27).

Steps 3 to 6 ship together. If step 3 shipped alone, sync would stop for everyone with no way to turn it back on.

## Skill changes

Every skill that names the reports folder, `run.json`, or a held finding changes (PR-007):

| Skill | Change |
| --- | --- |
| `fanning-out-code-review` | Gives each reviewer three values: its id, the `run:` path, and the reports folder |
| `reviewing-security` | Reads the commits and the head from the `run:` path |
| `testing-review`, with `references/post-code-report.md` | Reads the run record from the `run:` path |
| `resolving-engineering-findings` | Hands a refused security finding to `wfctl review hold` |
| `writing-an-issue` | Says a refused security finding goes to `wfctl review hold`, in both places that report one as held |

`resolving-engineering-findings` step 6 currently tells the agent to give the details to the maintainer in the conversation and write them nowhere else. It now hands them to `wfctl review hold`, tells the maintainer where they are, and keeps the pointer in the handoff. The rule that keeps details out of commits, PRs, and pushed files stays.

`fanning-out-code-review` tells reviewers to read `run.json` and `brief.md`, which are now in two folders. `review start` prints a `run:` line for the first and a `reports:` line for the second, and the skill names each one.

The worktree guard reads a command's text. If it refuses a `review hold` command because the details quote a command it blocks, the skill has the agent write the details to its scratch folder, pass that file as standard input, and delete it.

## Risks

1. **#1121 also edits `_commit` and `_send` in `_state_store.py`, and #1182 also edits `_findings.py`.** Whichever merges second merges `main` and resolves the conflict. After reviews start, this branch merges `main` instead of rebasing, since review notes are tied to commits.
2. **A reader that's missed reports "no report" for a finished review.** `last_run_blocker` is one, and agent sign-off and `review start` at the round cap both depend on it. A test fails if any other module builds a path under `reviews/` or joins a report's name onto a run's folder (C32).
3. **In a mode that asks about writes outside listed folders, a Claude reviewer may be denied.** The agent saves its report with `wfctl relay`.

## Complexity Tracking

No gate fails.

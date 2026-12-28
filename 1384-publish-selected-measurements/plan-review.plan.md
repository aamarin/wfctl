# Implementation Plan: Measurements stay private by default

**Branch**: `1384-publish-selected-measurements` | **Date**: 2026-12-28 | **Spec**: spec.md
**Input**: `spec.md`, `design.md`, and the two accepted records it lists

## Summary

wfctl writes every measurement to its private folder on the machine, and no longer to the spec folder. A removal saves the measurement there first and stops if it can't. If the user has named a private repository, wfctl then sends a copy there with the spec store's own commit and push. The spec store leaves measurement files out and refuses to push a commit that holds one.

## Technical Context

**Language/Version**: Python 3.11 and 3.13
**Primary Dependencies**: typer and rich, with none added
**Storage**: files in `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/measurement/`, and optionally a Git repository the user names
**Testing**: pytest with scratch repositories and bare remotes, ruff, mypy
**Target Platform**: Linux and macOS
**Project Type**: CLI
**Performance Goals**: a removal takes no longer than today when no private repository is set
**Constraints**: no prompt may wait on a person, each network call stops after 60 seconds, and the worktree guard's imports stay light
**Scale/Scope**: one new module, one new command, one new setting, and changes to two removal paths

## Constitution Check

The repository has no constitution, so the first three gates come from the template and the rest from `AGENTS.md`.

- [x] Validation plan exists: `test-plan.md` names the cases, and `wfctl verify` runs the suite, ruff, and mypy.
- [x] Complexity is justified: the sync reuses `_spec_store.store`, and the setting reuses the manifest.
- [x] Ownership is stated: see "Who decides what" below.
- [x] Imports follow the Context Map: the new module sits in `evidence`, and session continuity still receives its steps from `cli.py`. No baseline line is added.
- [x] A failing test is committed before the code that makes it pass.

## Who decides what

1. `evidence` decides where a measurement is written, whether the saved copy can be read back, and what a sync sends.
2. `_spec_store` decides what a store may commit and push.
3. The removal hook and `wfctl cleanup` decide only whether the worktree goes, from the answer `evidence` gives.
4. The user decides which repository is private.

## Design

### 1. Write to the private folder

`measurement_folder` in `_collect.py` returns `private_dir(repo, branch) / "measurement"`. `collect` opens it with `core.open_private_folder` before it writes, so a folder that a repository could commit is refused. It then marks the folder with `core.record_checkout`, as review reports do.

The first collection starts from the records in the branch's spec folder. A new function, `spec_measurement_folder`, keeps today's rule for finding that folder, including an epic's `measurements/<branch>/`.

Two checkouts whose folders have the same name, such as `~/work/api` and `~/oss/api`, share one private folder, as they already share a state folder. If both also have a branch with the same name, their records are merged and the folder carries both marks. The sync then sends neither, and it names the folder so the user can move it. We keep this limit because the accepted record names the path, and because it needs both names to match.

The refusal messages in `core/_private.py` say "the private folder for review reports". They change to "wfctl's private folder", since it now holds more than reports.

### 2. Confirm the saved copy

`save_measurement(repo_root, branch)` in the new module `evidence/_measure/_saved.py` runs `collect` and reads the files back. The save counts only when `measurement.json` parses and its records digest matches `measurement-records.jsonl`. The records must also be from this run, so an older valid copy never counts as the new save. Any other result raises `NotSaved` with the reason. `NotSaved` covers every failure, a bug in measuring included.

### 3. Keep measurements out of the spec store

`_spec_store` holds the one list of the three file names, since it has to stay light to import. `_collect.py` and `_verify.py` read their names from it. `store` passes Git a pathspec that leaves those names out at any depth, whatever their case, in `git add`, `git diff`, and `git commit`. `unstored` leaves them out of its count of changed files. It still counts an unpushed commit that touches the folder, since that one does need a push.

The exclusion covers tracked files too, so a local edit to a measurement the store already tracks stays on disk and out of the commit. Only the three exact names are left out, so `measurement-notes.md` is stored.

Just before the push, `store` lists the commits the upstream doesn't have. If one adds or changes a measurement file anywhere in the store, it returns a new outcome, `holds_measurement`, with the commits. That outcome exits 1 and pushes nothing. The message gives the command that undoes the unpushed commits and keeps every file. It then lists each spec folder those commits hold, with `WFCTL_BRANCH=<branch> wfctl store specs` to store it again, since a branch may no longer have a worktree. A commit that only deletes a measurement passes. The list is read with `-z` and `--no-renames`, so a quoted name or a copied file can't hide one.

`report_lines` adds the line that counts the files left out.

### 3a. Keep measurements out of the state repository

A removal can copy an older measurement into `unsaved/`, and an older wfctl may have left one there already. The state store commits `unsaved/`.

That store already leaves review reports out of every commit, and pushes nothing while an unpushed commit holds one. `is_protected` in `session/_protected.py` decides which files that covers. It now covers the three measurement names too, at any depth and in any letter case. The file stays in `unsaved/` on this machine. Nothing is moved, so no earlier copy can be replaced. The store's messages say "review reports or measurements" where they said "review reports".

A measurement the state remote already holds stays there, since past exposure is outside this issue.

### 4. Send to the private repository

`evidence/_measure/_sync.py` holds the setting's checks and the sync:

1. Read `measurement_repo` from the main checkout's manifest. Ignore it, with a message, if Git tracks that manifest or can't say.
2. Refuse the path unless `layout` calls it a store with an upstream, it's a different repository from the code, the spec store, and the state repository, and none of its remotes matches one of theirs. Both the fetch and the push address of every remote count. `cli.py` passes the state repositories in, the shared one and the branch's own, since `session` owns that answer and `evidence` can't import it.
3. Copy each of the project's measurements to `measurements/<project>/<branch>/`. Skip one that another checkout of the same project name made, and say how many were skipped.
4. Call `_spec_store.store` on `measurements` with `measurements=True`. That commits only the three file names under that folder, and uses its own commit subject.
5. Check with `left_out` that Git tracks every file it copied. If the repository ignores one, the sync failed and names it.
6. Return one result with a reason, and take any user name or token out of a URL in it.

The sync never raises. Any error, such as a setting that isn't text or a checkout that can't be written, comes back as a failed result.

Two remotes match when they lead to the same owner and repository name, whatever the host or protocol. An SSH alias hides the host, so comparing hosts would miss one. This also refuses a private copy with the same owner and name on another host, and the message says why.

### 5. The two removal paths

The hook takes these steps, in order, once its refusals pass:

1. Measure the branch and save the measurement. If that fails, print the reason right away, so a stop in step 2 can't hide it.
2. Copy or store the spec folder, and save the unsaved files, as today.
3. If the measurement wasn't saved, print the command to try again and the manual route, then exit 1. Everything else is saved by then, so removing the worktree by hand costs only the measurement.
4. Run the sync, and print one line for the measurement. No result of the sync changes the exit code.
5. Record the worktree's span, keep the review commits, and push the state, as today.

If an error sends the hook to its catch-all, it measures there unless step 1 already ran. If the measurement isn't saved, it exits 1 as step 3 does. If the hook fails before it knows the worktree or its branch, there's nothing to measure. It warns that the branch wasn't measured, and the removal goes ahead as today. A worktree with no branch checked out prints one line and goes on.

`wfctl cleanup` passes the same two steps to `session`. Its check on whether the spec store held the measurement is removed. A missing spec folder is no longer a failure, since measuring doesn't create one. A spec folder inside the worktree still keeps the worktree, because nothing backs that folder up.

The catch-all and `wfctl cleanup` can both stop before the other files are saved. In that case they print the commands that save them ahead of the manual route: `wfctl archive unsaved <worktree>`, and `wfctl store specs --overwrite` when the spec folder is inside the worktree.

When `WFCTL_MEASURED` names the branch, the hook skips both the save and the sync, since the cleanup has just done them.

### 6. Read

`measured_folder` returns the private folder when it holds a summary, and the spec folder's otherwise. `_cost_at_cap` reads through it.

### 7. Commands and docs

`wfctl store measurements` and `wfctl measurement-repo` are in `contracts/cli.md`. `docs/reference.md`, the cleanup skill, and the comments that cite the two superseded records are updated.

## Project Structure

### Documentation (this feature)

```text
1384-publish-selected-measurements/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md
```

### Source Code (repository root)

```text
wfctl/
├── _spec_store.py                     # leave measurements out, refuse a commit that holds one
├── _review.py                         # read the cost through measured_folder
├── _verify.py                         # read the file names from _spec_store
├── cli.py                             # two commands, the hook, the cleanup's steps
├── core/_private.py                   # message wording
├── evidence/
│   ├── __init__.py                    # exports
│   ├── _cap_facts.py                  # record name in a docstring
│   └── _measure/
│       ├── _collect.py                # private folder, first records
│       ├── _saved.py                  # new: save and confirm
│       └── _sync.py                   # new: setting checks and sync
├── session/
│   ├── _cleanup.py                    # no spec folder, sync lines
│   ├── _protected.py                  # measurements never reach the state repository
│   └── _state_store.py                # message wording
└── agents/skills/wfctl-workspace-cleanup/SKILL.md
tests/
├── test_measure_private.py            # new: C1, C2, C22, C24, C28
├── test_measure_sync.py               # new: C14 to C17, C20, C21, C34 to C36, C38 to C40, C44
├── test_spec_store.py                 # C5, C6, C25
├── test_worktree_remove.py            # C3, C7, C10, C11, C18, C19, C26, C27, C31 to C33, C41, C43, C45
├── test_state_store.py                # C46
└── test_cleanup.py                    # C4, C12, C13, C18, C19, C30
docs/reference.md
changes/1384.change.md
```

**Structure Decision**: the new code sits beside `_collect.py`, since evidence owns measurements. `cli.py` only wires and prints.

## Complexity Tracking

No gate is violated.

## Reassessment

### Delivery

The second review found five defects that came from the first round's fixes, so we looked at the approach before fixing more.

1. The design is still right. Both accepted records hold, and no finding questions the private folder or the sync.
2. Two defects came from giving the wrong component a rule. The first round had `save` move older measurements out of `unsaved/`. The state store already keeps protected files out of its commits and pushes, so it should own this rule too.
3. The evaluation isn't larger than the outcome needs. Each case checks an agreed criterion or a file a removal could delete.
4. The scope is right. No single setup causes most of the findings.
5. No better owner was passed over because of another branch.

We chose to simplify: the move is dropped, and `is_protected` covers measurements. The other three are gaps in one message, so they get one rule: a command that deletes a worktree is printed only after the commands that save what it would delete.
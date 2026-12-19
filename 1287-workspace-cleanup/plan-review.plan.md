# Implementation Plan: Workspace cleanup

**Branch**: `1287-workspace-cleanup` | **Date**: 2026-12-18 | **Spec**: spec.md
**Input**: Feature specification from `spec.md` in the spec folder

## Summary

A new `wfctl cleanup` command lists every worktree as "remove" or "keep" with its reason, and with `--remove <handle>...` it measures and stores each confirmed branch, removes the worktree with `workmux remove -k`, deletes the local branch at the commit it checked, and retries the state push once at the end. The removal hook (`wfctl hook worktree-remove`) measures the branch before its spec push, so a plain `workmux remove` keeps the final measurement too. A new `wfctl-workspace-cleanup` skill and slash command run the command, ask once, and report.

Design records read before this plan (reading-design-records):

```
Design records: 3 listed in design.md
  docs/architecture/merged-worktree-read-from-git.md (level 2, accepted)
  docs/architecture/removal-hook-measures-branch.md (level 2, accepted)
  docs/architecture/design/1287-cleanup-saves-before-removal.md (level 3, proposed)
```

The first two are listed in the section but are level 2. They bind this plan through `wfctl arch context`, not as level-3 records.

## Technical Context

**Language/Version**: Python 3.11+ (CI runs 3.11 and 3.13)  
**Primary Dependencies**: `typer`, `rich`; no new dependency. Shells out to `git` and `workmux`, as the hook and the restart hook already do.  
**Storage**: The spec store and the state store, both existing Git repositories outside the worktree. Nothing new is stored.  
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, through `wfctl verify`. New tests use a throwaway repository with an `origin` and a fake `workmux` script on `PATH`. The walkthroughs use real workmux after `uv tool install --force .` from this branch.  
**Target Platform**: Linux and macOS, wherever workmux runs  
**Project Type**: CLI  
**Performance Goals**: The hook's added measurement costs about 5 seconds per removal (research R4). The dry run makes one fetch and one `workmux list --json`.  
**Constraints**: Removal only through `workmux remove -k <handle>` followed by the cleanup's own branch deletion, never `--force` or `git worktree remove`. The skill holds no rule. No new import arrow between contexts. Minimal-complexity bias.  
**Scale/Scope**: About 10 worktrees per cleanup.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: `wfctl verify` (pytest, ruff, mypy, release note, import check), new tests in `tests/test_cleanup.py` and `tests/test_worktree_remove.py`, the skill-shipping tests, and the three walkthroughs in `quickstart.md`.
- [x] Complexity is justified: one new module, `wfctl/session/_cleanup.py`, and one new command. The design record `1287-cleanup-saves-before-removal` gives why a rule in skill text isn't enough.
- [x] Ownership is stated: git decides merged, workmux reports in-use, the hook decides what every removal saves, `wfctl cleanup` decides what a failed save means during a cleanup, and the user runs any reinstall (`data-model.md`).
- [x] Contexts are packages (`contexts-are-packages`): `_cleanup.py` imports nothing outside `wfctl.session` and `wfctl.core`. `cli.py`, which is wiring, passes in the measure, spec store, and state store functions, so no new arrow or baseline line is needed.
- [x] No hard-coded agent (`no-hardcoded-agent`): the skill and command name no agent.
- [x] Review reports stay local (`review-reports-stay-local`): the cleanup calls the existing state push unchanged.
- [x] Every change commits a release note (`change-carries-release-note`): `changes/1287.addition.md`.
- [x] A failing test is committed before the code that makes it pass (`testing-policy`).

## Project Structure

### Documentation (this feature)

```text
1287-workspace-cleanup/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── cleanup-cli.md
│   └── worktree-remove-hook.md
├── test-plan.md
├── scans/clarify.md
└── tasks.md             # /speckit.tasks writes it
```

### Source Code (repository root)

```text
wfctl/
├── session/
│   ├── _cleanup.py          # new: verdicts, the removal loop, the report lines
│   └── __init__.py          # lazy re-exports for the new names
├── install/
│   ├── _currency.py         # new: whether the installed wfctl matches the trunk or the latest release
│   └── __init__.py          # re-export
├── cli.py                   # new `cleanup` command; the hook gains `_measure_at_removal`
└── agents/
    ├── skills/wfctl-workspace-cleanup/SKILL.md   # new
    └── commands/wfctl-workspace-cleanup.md       # new

tests/
├── test_cleanup.py          # new
├── test_worktree_remove.py  # hook measurement cases added
└── test_install_skills.py   # or the existing shipping test, extended

changes/1287.addition.md
```

**Structure Decision**: The verdict rule and the removal loop live in `wfctl/session/_cleanup.py`, since saving work before a worktree is removed already belongs to session continuity (`wfctl/session/__init__.py` docstring). The installed-wfctl check lives in `wfctl/install/` beside `_provenance.py`, which already reads where the running wfctl came from. `cli.py` wires both, since it may import any context, and it passes the evidence functions into the loop rather than letting `_cleanup.py` import them.

## Phase 0 and Phase 1 outputs

- `research.md`: R1 - R7.
- `data-model.md`: `WorktreeVerdict`, `RemovalOutcome`, `CleanupReport`, `Currency`.
- `contracts/cleanup-cli.md`: the `wfctl cleanup` command, its output, and its exit codes.
- `contracts/worktree-remove-hook.md`: what the hook adds, and where.
- `quickstart.md`: the walkthroughs.

Constitution Check after Phase 1: unchanged, all gates pass.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` and accepted records instead of a constitution | The repository has no constitution file | A gate with no source is decorative, as the template says |

## Revisions after plan review round 1

These override the named parts of `research.md`, `data-model.md`, and `contracts/` where they disagree. The implementing agent reads this section first.

### PR-001: finding the merge from git alone

This replaces `research.md` R1's rule for the keep reasons. The "remove" rule in `merged-worktree-read-from-git.md` is unchanged.

1. Fetch `origin/<trunk>`, then take `B = git merge-base <tip> origin/<trunk>`.
2. If `B` is on the trunk's first-parent line (`git rev-list --first-parent origin/<trunk>` lists it), the branch never merged: "not merged into <trunk>", with "(no commits of its own yet)" when `B` equals the tip.
3. Otherwise `B` reached the trunk through a merge commit's second parent, so the branch merged at `B`. Count `N = git rev-list --count B..<tip>`. `N = 0` is "remove" (the tip is `B`), and `N > 0` is "keep: N commits after the merge".

Examples: a new branch has `B` = tip on the first-parent line, so "not merged". A merged branch with 2 later commits has `B` = the merged tip, off the first-parent line, so "2 commits after the merge". A branch that merged `main` into itself and never merged back has `B` on the first-parent line, so "not merged".

### PR-002: which spec folders the cleanup stores

`wfctl cleanup --remove` stores only a spec folder outside every worktree, which is the layout this repository uses. It calls `_spec_store.store(spec_dir, branch, <worktree path>)` with the worktree being removed as `repo_root`, the call the hook makes, so the store reads the layout the same way.

A spec folder inside the worktree is kept with "spec folder is inside the worktree — store it from that worktree, then run the cleanup again". This replaces `research.md` R4b, so the cleanup never writes a measurement the hook would then read as a differing file.

### PR-003: which branches the hook measures

The hook measures every branch, the same way `wfctl measure <branch>` does, because the accepted record `removal-hook-measures-branch.md` decides that. It calls `evidence.collect` and turns any exception into the warning from `contracts/worktree-remove-hook.md`, so a failed measurement never stops the removal. The cleanup's measure step calls the same function. The hook doesn't use `collect_if_enrolled`, since that skips a branch whose issue has no `measure` label.

### PR-004: the removal's time bound

`workmux remove` runs with a 600-second timeout, not 120, since the hook it runs measures, pushes the spec store, and pushes the state store. The cleanup measured and stored the branch just before, so the hook's own work is usually short. On a timeout the cleanup stops waiting, reports "`workmux remove` still running after 600 s — check `workmux list`", counts the worktree as not removed, and goes on. It never kills the process, so the hook isn't cut off partway.

### PR-005: installed-wfctl rule for a directory install

This replaces `research.md` R5 items 1 and 3 for these cases:

1. In wfctl's own repository, which `pyproject.toml`'s `name = "wfctl"` identifies, any `DIRECTORY` install compares the installed package's files with `origin/<trunk>`'s `wfctl/` tree, whichever path it was installed from. The remedy is `uv tool install --force <the main checkout>`.
2. In any other repository, the check compares the installed version with the latest release tag, whatever the install kind, since that repository's trunk isn't wfctl's source. The walkthroughs run in a throwaway repository, so they take this path, and a build from this branch carries the current version.

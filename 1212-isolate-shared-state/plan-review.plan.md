# Implementation Plan: Isolate shared state

**Branch**: `1212-isolate-shared-state` | **Date**: 2026-12-15 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `spec.md`, and the design records `design.md` lists

## Summary

An approval counts only for the branch it was given to. To reach this, wfctl
changes two things:

1. If `WFCTL_STATE_DIR` is set, each branch gets its own folder under it, in the
   same layout wfctl uses by default. Only the new `project_state_dir` lookup and
   the lookup for old state read the variable.
2. Auto-approve and a sign-off's extra rounds are saved with a branch ID, which
   git keeps in the branch's settings and deletes with the branch. Each function
   that reads one of these approvals takes the ID as a required argument.

State an older wfctl left at the top of a shared folder grants nothing and is
never changed, but its review rounds still count.

## Technical Context

**Language/Version**: Python 3.11+, tested on 3.11 and 3.13  
**Primary Dependencies**: `typer` and `rich`, both already used. No new dependency  
**Storage**: JSON files and an event log in the state folder, and git's local settings for the branch ID  
**Testing**: `pytest` against real git repositories, `mypy`, `ruff`, and the live check in two worktrees  
**Target Platform**: Linux and macOS, wherever wfctl runs today  
**Project Type**: CLI  
**Performance Goals**: The Stop hook's median time rises by 20 ms or less over 20 runs. It takes about 150 ms today, and reading the ID takes about 1 ms  
**Constraints**: `wfctl status` stays read-only, old state is never changed, and the default layout doesn't change. Minimal complexity  
**Scale/Scope**: About 20 call sites in 9 modules, 3 skill files, and the fixtures behind 388 tests

## Constitution Check

This repository has no constitution, so the gates below come from `AGENTS.md` and
the accepted records. Each one was checked before the research and again after the
design.

- [x] Validation plan exists: `test-plan.md` lists each case. `uv run wfctl verify`
      runs the test suite, ruff, mypy, the release note check, and the import check.
- [x] Complexity is justified: the change adds one module and no dependency. The
      two level-3 records say why the simpler option wasn't enough.
- [x] Ownership is stated: git decides whether two branches with one name are the
      same branch. wfctl decides which branch state belongs to, from its folder.
      The user decides who gets an approval and what happens to old state.
- [x] Failing tests come first, as `testing-policy.md` requires.
- [x] Imports follow the Context Map: the new functions are in `core`, which any
      context may import, so the import check needs no new baseline line.
- [x] A skill change is exercised after `uv run wfctl install-skills`, since three
      skill files describe the old shared handoff.
- [x] The branch commits a release note.

## Project Structure

### Documentation (this feature)

```text
1212-isolate-shared-state/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── cli-output.md
│   └── functions.md
├── test-plan.md
└── tasks.md          # created by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── core/
│   ├── _paths.py             # the folder lookups
│   ├── _branch_id.py         # new: read and create a branch's ID
│   └── __init__.py           # exports
├── evidence/
│   ├── _mode.py              # auto-approve readers and writer take the ID
│   ├── _timings.py           # branch folders, plus the old log
│   └── _measure/             # old events, and the uncertain marking
├── session/
│   ├── _issue_check.py       # a branch with no issue is refused in both setups
│   └── _auto_continue.py     # the Stop hook reads the ID
├── _review.py                # round count, sign-off, agent's sign-off
├── _review_gate.py           # the PR guard judges another branch when the variable is set
├── _pipeline.py              # the status payload says why an approval doesn't count
├── _evidence.py, _contract.py
├── contracts/status-payload.json
├── cli.py                    # commands, start and doctor lines
└── agents/                   # plan-review, end-session, resolving-engineering-findings
docs/reference.md
changes/1212.change.md
tests/
```

**Structure Decision**: The change stays in the existing modules. The branch ID
gets its own module in `core` because evidence, session, and the CLI all read it.

## Order of work

Step 3 is one commit, since changing the branch folders without the round lookup
resets a renamed branch's count from 4 to 0.

1. Rebase on `main`. It has #1199, which this branch doesn't, along with changes
   to the session report and the three skill files. Save the list of default-layout
   tests in `test-plan.md` C22 before any fixture changes.
2. Commit the failing tests for the folders.
3. Change the folder lookups, the round count, and every caller that treats the
   variable as one shared folder. Change the shared fixtures, then sort the
   remaining failures into fixture changes and regressions, and keep both counts.
   This step also removes `state_dir_pinned`, so `wfctl measure` starts reading the
   branch's own folder and the old events that name the branch here.
4. Add the lines that name old state in `wfctl start`, `wfctl doctor`, and the cap
   message.
5. Commit the failing tests for the branch ID, then add the ID and pass it to
   each reader and writer. mypy lists any caller that was missed.
6. Add the reason a saved approval doesn't count to the status payload, then print
   it in `wfctl status` and `wfctl auto-approve`. Run `wfctl contract regenerate`,
   since the payload gains a field.
7. Change the three skill files, `docs/reference.md`, and the release note.
8. Add the uncertain marking to `wfctl measure`, written against the code on
   `main`. It doesn't wait for #1182.
9. Time the Stop hook.
10. Once #1207 merges, rebase on it and run both sets of round tests, including
    `test-plan.md` C57.
11. Run the live check and the full verify on the combined code before merging.

## Risks

1. **A fixture change hides a regression.** The 388 failures are too many to judge
   by eye. A test whose assertion has to change is treated as a regression until
   the spec says otherwise.
2. **A rename could reset used rounds if this PR merged first.** Today, every
   branch in a shared folder reads one count, so a rename never lowers it. After
   this change, a rename to another issue's number starts that issue's count.
   #1207 closes that gap by reading the branch's earlier names. That's why #1207
   has to merge first, and this PR doesn't merge until C57 passes on top of it. The
   maintainer made this a merge prerequisite on 2026-12-15. Until then, steps 1 to 9
   can go ahead, since #1207 agreed to the folder lookups they change.
3. **#1207 changes the same review code.** The split in `design.md` still holds:
   its latest design leaves `_rounds_used` and the folder lookups alone.
4. **#1182 changes the same measurement files.** It records review findings and
   what was decided about them. This change only marks a measurement as uncertain,
   and leaves those records to #1182. Whichever PR merges second adapts.
   If #1182 merges first, step 10's rebase also reruns C20, C21, and C24.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| The gates come from `AGENTS.md`, not a constitution | The repository has no constitution | A gate with no source checks nothing |

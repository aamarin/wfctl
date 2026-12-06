# Implementation Plan: Store the state dir when a worktree is removed

**Branch**: `982-store-state` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

`wfctl store state` commits everything that changed in the state dir's
repository, fetches, rebases onto the upstream when both sides moved, and
pushes. The worktree removal hook runs the same code after its last write to
the state dir, so every repository already wired to the hook gets it with no
change to `.workmux.yaml`. wfctl commits only when the repository's top folder
is the state dir or `$XDG_STATE_HOME/wfctl`, and every outcome prints one line
from the spec's FR-004 table.

The new module `wfctl/session/_state_store.py` holds the policy. It reuses four
git helpers from `wfctl/_spec_store.py`, which this change makes public, as the
accepted design record `982-state-store-shares-git-basics.md` decided.

## Technical Context

**Language/Version**: Python 3.11+ (CI runs 3.11 and 3.13)
**Primary Dependencies**: `typer` and `rich`, already used; git, run as a
subprocess. No new dependency.
**Storage**: the user's Git repository at the state dir. wfctl adds no state of
its own.
**Testing**: `uv run pytest -q`, with real git repositories and bare remotes
under `tmp_path`; `uv run ruff check wfctl/ tests/`; `uv run mypy`;
`.github/scripts/check_imports.py`; the release note check.
**Target Platform**: Linux and macOS, wherever the removal hook runs.
**Project Type**: CLI.
**Performance Goals**: with an unreachable remote, each fetch or push ends
within the 60-second `NETWORK_TIMEOUT` the spec store already uses (SC-004).
**Constraints**: no prompt for a password or a host key, ever; no commit in a
repository wfctl doesn't own; the removal never stops over a store outcome; and
a minimal-complexity bias.
**Scale/Scope**: one state repository per machine, with a handful of branches'
folders, each holding a few small text files.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`, so the gates below
come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: the project's type or build check plus the
      specific automated tests and checks needed for the changed surface are
      named. `test-plan.md` lists each obligation and the case that shows it, and the
      definition of done in `AGENTS.md` (pytest, ruff, mypy, release note)
      runs through `wfctl verify`.
- [x] Complexity is justified: any added abstraction, infrastructure, or
      dependency has a measured or explicit reason the simpler path is
      insufficient. One new module and one new no-op hook (`check_repo`, the
      test guard); no lock, no setting, no dependency. The module exists
      because the spec store's policy differs (one folder, merge) from the
      state store's (whole repository, rebase), as the design record argues.
- [x] Ownership is stated: for every piece of state or derived value this
      feature introduces, the plan names which side computes it and why the
      other side cannot. The user decides whether the state is synced and
      where, by creating the repository and its upstream, since only the user
      knows which remote is private enough. wfctl computes whether it may
      commit there on every run, from where the top folder sits, so the user
      declares nothing (`state-commit-needs-own-repo.md`).
- [x] Every change commits a failing test before the code that makes it pass
      (`testing-policy.md`). Each `Fails before` case in `test-plan.md` is
      written and seen failing first.
- [x] Imports follow the Context Map (`contexts-are-packages`). The new module
      sits in `wfctl/session/`, which already imports from `wfctl._spec_store`
      (`session/_spec_copy.py`), so no new arrow or baseline line is added.
      `check_imports.py` confirms it.
- [x] Every change carries a release note (`change-carries-release-note`):
      `changes/982.addition.md`.

Re-checked after Phase 1: the data model adds no persistent state, the contract
adds one command and one hook step, and research R2 records that the store
reuses four helpers rather than the record's five. All gates still pass.

## Design records

Design records: 1 listed in design.md
  docs/architecture/design/982-state-store-shares-git-basics.md

The plan follows its Decision with one difference, recorded in research R2:
clarify replaced the failure classification with one push-failed line, so the
state store doesn't reuse `_UNREACHABLE`, `_REFUSED_ACCESS`, or
`_network_failure`. The record's argument for sharing the rest is unchanged, so
the plan doesn't amend it.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/982-store-state/
├── design.md            # brainstorm output
├── spec.md              # /speckit.specify, refined by /speckit.clarify
├── test-plan.md         # /test-planning
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/cli.md     # Phase 1
├── scans/clarify.md     # /speckit.clarify
└── tasks.md             # /speckit.tasks, not created here
```

### Source Code (repository root)

```text
wfctl/
├── _spec_store.py              # quiet_env, NETWORK_TIMEOUT, Git, check_remote made public
├── cli.py                      # `store state` command; `_store_state_at_removal` called after each `_record_span`
└── session/
    ├── __init__.py             # re-exports store_state and report_line
    └── _state_store.py         # new: StateStoreResult, Outcome, store_state, report_line, check_repo

tests/
├── conftest.py                 # check_remote target renamed; new `_no_real_state_repo` autouse fixture
├── test_state_store.py         # new: the store's outcomes, C1 - C18, C22 - C23, C26 - C29
├── test_worktree_remove.py     # C19, C20: the hook stores and never stops a removal over it
└── test_spec_store.py          # five references to the renamed helpers (research R2)

pyproject.toml                  # `real_state_repo` marker
changes/982.addition.md         # release note
```

**Structure Decision**: one new module in the `session` package, beside
`_spec_copy.py`, since storing the state at removal belongs to session
continuity. The command joins the existing `store` group in `cli.py`, which
the group's comment reserves for "a later `store` of something other than
specs".

## Implementation notes

1. The rename in `_spec_store.py` lands first, in its own commit, with the
   conftest target and `tests/test_spec_store.py` updated. The full spec store
   suite passing then shows the rename changed nothing.
2. `store_state(repo_root: Path | None, branch: str | None) -> StateStoreResult`
   follows research R3. It catches `subprocess.TimeoutExpired` on the fetch
   and push, and returns `push_failed` with the reason `timed out after 60s`.
3. `wfctl store state` calls `get_repo_root()` and treats its `SystemExit` as
   "no checkout" rather than exiting through `_get_repo_root_or_exit`, since
   the command runs outside a checkout too (research R1, R6). It prints
   `report_line(result)` with `_print_plain` and exits with
   `result.exit_code`.
4. `_store_state_at_removal` never raises. The catch-all's `_record_span` call
   gets the same helper after it, so a hook that failed for another reason
   still stores (research R5).
5. `refuse_unless_local`'s message changes from "a spec store" to "a store".

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from `AGENTS.md` and accepted records | The plan template asks for gates from a constitution, and this repository has none | Leaving the gates empty would make the check decorative |
| A second no-op hook for tests (`check_repo`) beside `check_remote` | The remote patch covers a fetch or push, not a commit, so a test could commit in the developer's real state repository | Production code can't tell a test from a user, so a refusal there would refuse real users |

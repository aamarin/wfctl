# Implementation Plan: Isolated fault and probe runs

**Branch**: `880-isolated-mutation-design` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/880-isolated-mutation-design/spec.md`

## Summary

wfctl gains a `fault` command group that runs agent-written patches against a
throwaway `git clone --shared` of `HEAD` in the branch's state directory. A
fault changes source files only, and a probe changes test files only. wfctl
runs the selected tests once without the patch and once with it, reads the
runner's JUnit report, and records one of four outcomes per patch, with the
commit, the patch's hash, and the command. The command comes from the
`faults` key in the trunk's `wfctl.json`. No step or gate reads the outcomes.
The post-code testing reviewer (#879) does.

The design records are `docs/architecture/fault-outcome-from-test-report.md`
(level 2: wfctl classifies, agents choose faults and judge survivors) and
`docs/architecture/design/880-fault-copy-is-shared-clone.md` (level 3: the copy
is a shared clone, not a git worktree). This plan is written against both.

## Technical Context

**Language/Version**: Python 3.11+, the same as the rest of wfctl
**Primary Dependencies**: `typer` and `rich`, already wfctl's only runtime
dependencies, plus the standard library's `subprocess`, `xml.etree.ElementTree`,
`fnmatch`, `hashlib`, `os`, and `signal`. Nothing new.
**Storage**: JSON files under `faults/` in the branch's state directory, written
with `core.write_atomic`. See `data-model.md`.
**Testing**: pytest. Integration tests build a fixture repository with an
`origin` remote whose `main` carries the `faults` key, and whose test command
is a short Python script that writes JUnit XML from the source it reads. That
keeps each batch under a second without running pytest inside the copy.
**Target Platform**: POSIX hosts, Linux and macOS. Stopping a run uses
`os.killpg`.
**Project Type**: CLI
**Performance Goals**: A batch of 5 faults on wfctl, copy and venv included,
under 2 minutes (SC-004). The probe measured 25.6s for the copy's first venv
and under a second per targeted test run after that.
**Constraints**: No write to the production worktree or its `.git`, no new
runtime dependency, no gate, and minimal-complexity bias.
**Scale/Scope**: A handful of faults per risk per review. No exhaustive run.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records, which is recorded under Complexity
Tracking as the substitution the template asks for.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`,
      and `uv run mypy`, plus the new integration tests listed in
      `test-plan.md`, `uv run wfctl check config` after adding the key to this
      repository's `wfctl.json`, the acceptance walkthrough (C21), and one full
      `wfctl verify` before the PR.
- [x] Complexity is justified: four new modules in the existing `evidence`
      package and no new dependency. Each module exists because it can be
      tested alone: the JUnit parse and the classification are pure, so the
      outcome table is unit-tested without a subprocess, the way `_verify` is
      kept apart from `_pipeline` for the same reason.
- [x] Ownership is stated: wfctl computes each outcome from the report, since
      the agent would be grading its own tests. The agent chooses the patches
      and the selection, since wfctl can't read risk. The reviewer judges
      survivors, and the maintainer decides accepted risk. The trunk's
      `wfctl.json` declares the command, since the agent can edit the branch.
      All four are in `fault-outcome-from-test-report.md`.
- [x] Contexts are packages (`contexts-are-packages.md`): the new modules sit
      in `wfctl/evidence/`, the context that owns verdicts. The CLI wiring in
      `cli.py` imports them through the package. The trunk config read reuses
      the flat `_review` module, which the import baseline already places in
      `evidence`, the same as `evidence/_pre_open.py` does.
- [x] A rule is a check (`a-rule-is-expressed-as-a-check.md`): "a fault leaves
      the tests unchanged" and "a probe leaves the source unchanged" are checked
      against the patch, not stated as advice.
- [x] Release note: `changes/880.addition.md`, since this is a new command
      group a user can notice.

## Project Structure

### Documentation (this feature)

```text
specs/880-isolated-mutation-design/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── scans/clarify.md
└── tasks.md             # /speckit.tasks output
```

### Source Code (repository root)

```text
wfctl/evidence/
├── __init__.py          # lazy re-exports: run_faults, run_probe, list_faults, faults_config_problems
├── _junit.py            # new: parse a JUnit XML report into per-test results (pure)
├── _fault_outcome.py    # new: the test-path rule and the classification table (pure)
├── _fault_copy.py       # new: make, reset, and delete the shared clone; the mtime clock; the run lock and leftover cleanup; stopping a process group
└── _faults.py           # new: read the faults key, run a batch, write and list records

wfctl/_review.py         # add a public trunk_config() wrapper over _trunk_config
wfctl/cli.py             # new `fault` typer group; check config adds faults_config_problems

tests/
├── fault_fixture.py     # new: builds the fixture repository with origin/main and the JUnit-writing command
├── test_junit.py        # new: C3, C23, C40
├── test_fault_outcome.py  # new: C4, C5, C6, C26, C38, C41, C43
├── test_fault_run.py    # new: integration cases C1 - C19, C26 - C39, C42
└── test_fault_config.py # new: C22, and the check config wiring

docs/reference.md        # new section for `wfctl fault` and the `faults` key
wfctl.json               # this repository's `faults` key
changes/880.addition.md
```

**Structure Decision**: the feature is one context's work, so it goes into the
existing `wfctl/evidence/` package as four underscore modules, following
`python-package-layout`: the package's `__init__.py` is the public surface,
re-exports load lazily because the guard imports evidence on every shell
command, and nothing outside the package imports a module inside it.

The modules split by reason to change:

1. `_junit.py` changes when a runner's report format needs handling.
2. `_fault_outcome.py` changes when the outcome rules change, and it is what a
   reviewer reads to check them.
3. `_fault_copy.py` changes when the isolation mechanism changes, which the
   level-3 record names as the change to absorb.
4. `_faults.py` wires them together and owns the records.

## Phases

### Phase 0: research

Done. `research.md` settles R1 - R12, including the time limit's default (600
seconds, optional), which clarify deferred here.

### Plan review findings and where each is settled

The review of 2026-12-06T19:22Z found no BLOCKER. Its 13 findings changed the
plan as follows:

| Finding | Settled in | Change |
| --- | --- | --- |
| PR-001 | research R10; level-3 record | The copy is reset by deleting the patch's new files, `git checkout -- .`, and `git clean -fd` without `-x`, so the baseline's environment serves the whole batch |
| PR-002 | research R2 | Each run writes its report to its own path outside the copy, deleted before the run |
| PR-003 | research R1, R5 | The lock records the test command's process group; signals and the next run kill it; each run gets its own copy directory |
| PR-004 | research R1; data-model.md | The copy is `faults/work/<run>/` everywhere |
| PR-005 | research R8; quickstart step 7 | Mutants replay through `mutmut apply` and `git diff`, not `mutmut show` |
| PR-006 | research R11; data-model.md | The patch's bytes are kept as `faults/<id>.patch` |
| PR-007 | research R12; contracts/cli.md | A probe's failed line lists every failing test, and its selection names only its own tests |
| PR-008 | research R6 | The lock records the process start time, and a stale lock is taken over by rename |
| PR-009 | research R9 | The walkthrough's scratch clone points `origin` at a bare repo whose `main` has the key |
| PR-010 | research R7; contracts/cli.md | Refusal lines for a missing trunk and an unreadable trunk `wfctl.json` |
| PR-011 | test-plan.md | Cases for the branch-differs warning, a probe's run outcomes, a missing report with exit 0, and an unreadable patch |
| PR-012 | research R3; contracts/cli.md | A test's ID is `<classname>::<name>` as the report gives it |
| PR-013 | research R4; data-model.md | The test patterns include test configuration files |

The re-review of 2026-12-06T19:30Z confirmed 12 of those and found 7 more,
none a BLOCKER:

| Finding | Settled in | Change |
| --- | --- | --- |
| PR-008, PR-017 | research R6; data-model.md | The lock is an `fcntl.flock`, which the OS drops when the holder exits, so there's no PID check, rename race, or locale-dependent comparison |
| PR-014 | research R10 | Each write to a touched path gets a new, increasing whole-second mtime, so no cached build of an earlier version is reused |
| PR-015 | research R5, R6; contracts/cli.md | A signal writes `inconclusive` for every reserved ID before exit, and IDs are never reused |
| PR-016 | research R5 | A leftover child group is killed only if its leader's start time matches |
| PR-018 | research R12; data-model.md | Probes have their own rules, and a probe where no test passed is `inconclusive` |
| PR-019 | this plan; test-plan.md | The order of work and the test file list place C29 - C42, and the level notes cover them |
| PR-020 | contracts/cli.md | Refusal 7 uses the reason `_read_config_at` returns |

### Phase 1: design

Done. `data-model.md` gives the key, the record, the lock, and the outcome
states. `contracts/cli.md` gives every line the three commands print.
`quickstart.md` walks one fault from patch to list.

### Order of work, for `/speckit.tasks`

1. The pure parts first, test-first: `_junit.py`, then `_fault_outcome.py`. The
   whole outcome table, probe rules included, is unit-tested here (C3, C4, C5,
   C6, C23, C26, C38, C40, C41, C43).
2. The `faults` key: parse, `check config` findings, and the trunk read
   (C14, C15, C22, C35, C36).
3. The copy and the lock: the flock, leftover cleanup, the reset, and the mtime
   clock (C10, C11, C16, C29, C32, C34, C42), against the fixture repository.
4. The batch: baseline, faults, records, output, and signal handling (C1, C2,
   C7, C8, C9, C12, C13, C27, C28, C30, C31, C33, C37).
5. Probes and `fault list` (C17, C18, C19, C25, C39).
6. The no-gate check (C20), `docs/reference.md`, this repository's `faults`
   key, and the release note.
7. The acceptance walkthrough on wfctl in a scratch clone (C21, research R9),
   and the comment on #879 describing the record.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records, not a constitution | This repository has no `.specify/memory/constitution.md` | A gate with no source is decorative, as the template says |
| Four new modules rather than one | The classification has to be unit-testable without a subprocess, and the copy is the part the level-3 record expects to change | One module would mix pure rules with git and process handling, which is the split `_verify` and `_pipeline` already keep apart |

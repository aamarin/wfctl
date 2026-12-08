# Implementation Plan: The GitHub tracker backend is built into wfctl

**Branch**: `266-tracker-file-refresh` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this spec folder

## Summary

wfctl stops copying its GitHub backend into `.agents/trackers/` and reads it from the `tracker` package on every call. Verbs name their scripts through a reserved `{backend_dir}` placeholder. The first install after the upgrade removes the copies older installs recorded, backs up an edited one, and keeps a record of that backup so `uninstall-skills` can restore it. `doctor` reports an unrecorded `github.json` as unused, and the board script tells a board missing the column apart from an issue on no board.

## Technical Context

**Language/Version**: Python 3.11+, plus bash for the five backend scripts  
**Primary Dependencies**: `typer`, `rich`, `importlib.resources` from the standard library; no new dependency  
**Storage**: `.wf-skills-manifest.json` items gain one optional field, `retired` (see `data-model.md`)  
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`; `.github/scripts/check_wheel_contents.py` against a built wheel  
**Target Platform**: Linux and macOS shells that run wfctl today  
**Project Type**: CLI  
**Performance Goals**: none beyond today's; reading a JSON file from the package costs the same as reading it from `.agents/trackers/`  
**Constraints**: `tracker` stays a shared package importing no context (`contexts-are-packages`); lazy re-exports in `wfctl/tracker/__init__.py` stay lazy, since the worktree guard imports the core on every shell command; minimal-complexity bias  
**Scale/Scope**: one backend, six files, five verbs that run scripts

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` (definition of done, testing conventions) and the accepted records `wfctl arch context` prints. That substitution is recorded under Complexity Tracking.

- [x] Validation plan exists: the three definition-of-done commands, the wheel check extended to the new folder, and the cases in `test-plan.md`, each committed failing first per `docs/architecture/testing-policy.md`.
- [x] Complexity is justified: the change removes more than it adds. The copy loop, the #260 fill branch, the carry-forward, and the GitHub half of doctor's dropped-tracker scan go away. It adds one placeholder, one install step, and one manifest field, each argued in a design record.
- [x] Ownership is stated: wfctl owns the GitHub backend's commands and fills `{backend_dir}`; the repository owns its choice of backend and every file of a custom one. `github-backend-is-built-in` carries why the other side can't.
- [x] `contexts-are-packages`: the new folder lives under `wfctl/tracker/`, and `tracker` reads it through `importlib.resources.files("wfctl.tracker")`, importing no context. `check_imports.py` sees no new import.
- [x] `deletion-follows-recorded-files`: install deletes only paths the manifest records; an unrecorded `github.json` is reported, never removed.
- [x] `a-rule-is-expressed-as-a-check`: "a repository's `github.json` is never used" is visible in an artifact, so `doctor` checks it.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
├── scans/clarify.md
└── tasks.md             # /speckit.tasks writes it
```

### Source Code (repository root)

```text
wfctl/
├── tracker/
│   ├── __init__.py              # lazy re-export of builtin_backend_dir
│   ├── _tracker.py              # builtin_backend_dir(); _load_backend returns (config, folder);
│   │                            #   {backend_dir} filled last; every reader uses the loader
│   └── backends/github/         # moved from wfctl/agents/trackers/, all five scripts 100755
│       ├── github.json          # script tokens become {backend_dir}/<script>
│       └── github-*.sh          # github-board.sh gains the ⚠ line on stdout
├── cli.py                       # install: copy loop, fill branch, carry-forward removed;
│                                #   shipped-versions constant and retirement step added
│                                #   before the orphan diff; gitignore pass skips retired;
│                                #   prompt text changed; tracker-check uses the loader;
│                                #   uninstall: retired record never overwrites its path;
│                                #   doctor: GitHub half of dropped-tracker scan removed,
│                                #   unused-copy notice added
└── agents/skills/
    ├── scaffold-tracker/SKILL.md
    ├── opening-a-change/SKILL.md          # line 694
    └── start-session/SKILL.md, references/rationale.md
MANIFEST.in                      # graft wfctl/tracker/backends
.github/scripts/check_wheel_contents.py       # also checks wfctl/tracker/backends
.workmux.yaml                    # comment at line 89
AGENTS.md                        # "An in-place change to a tracker config travels by --tracker"
docs/reference.md
tests/conftest.py                # stub_github_backend fixture
tests/test_tracker.py, tests/test_install_skills.py, tests/test_github_tracker_scripts.py,
tests/test_bundle.py, tests/test_issue_check.py, tests/test_change_cli.py,
tests/test_review_rename.py, tests/test_pipeline_payload_snapshot.py, tests/test_spec_root.py
changes/266.change.md
```

**Structure Decision**: the single-project layout this repository already has. The backend moves under the `tracker` package as `backends/github/`, leaving room beside it for nothing else today; the folder level exists so `{backend_dir}` names a folder that holds one backend's files only.

## Phase 0 and Phase 1

`research.md` settles the six open technical choices, including the test seam for fixtures that name a `github` backend. `data-model.md` defines the `retired` manifest field and the backend folder. `contracts/cli.md` lists every line a user sees change. `quickstart.md` is the walkthrough.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and accepted records, not a constitution | This repository has no `.specify/memory/constitution.md` | Leaving the section with the two generic gates would skip the records this change is bound by |
| A constant of past blob ids for six files | Telling a past release's copy from an edit (plan review PR-002) needs the bytes wfctl shipped, and the manifest kept no hash | Comparing with the current copy backs up wfctl's own stale files on every upgrade; the set is frozen since nothing copies these files again |
| A new manifest field, `retired` | `uninstall-skills` must restore an edited copy's backup (spec FR-009, clarified), and a later install must not treat that record as an orphan | Keeping the item as an ordinary record makes the next install's orphan diff delete or re-mark it; dropping it leaves a backup no command restores |

# Implementation Plan: A Stop hook keeps an autonomous run moving

**Branch**: `1009-stop-hook-next-step` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` in this folder, and the design records `design.md` lists

## Summary

When auto-approve is on, a new managed Stop hook, `wfctl hook auto-continue`, blocks the agent's stop and sends it back with `next_command` from `wfctl status --json`, unless one of the reasons in `contracts/hook-auto-continue.md` lets it through. Status gains a fourth `attention` kind, `approval`, for three holds only a person clears: a review past its round cap whose sign-off the agent can't give, a proposed record the branch adds or edits that the agent can't accept, and a clarify question the repository can't answer. A record the branch edits always counts as one the agent can't accept, since it was on the trunk. The existing `UserPromptSubmit` hook records whether each prompt was a pipeline command, so the Stop hook leaves a turn the user started with an ordinary message alone. The orchestrate skill stops on `attention` and invokes an automatic next command in the same turn, so the hook fires only when the agent drifts.

## Technical Context

**Language/Version**: Python 3.11+, tested on 3.11 and 3.13 in CI
**Primary Dependencies**: `typer` and `rich` in `wfctl.cli`. The hook's fast path in `wfctl/_entry.py` loads neither.
**Storage**: the branch's `events.jsonl` in the state dir, and the managed hook entries in `.claude/settings.json`
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `wfctl verify`, which also runs the release note and import checks. The skill change is exercised on a tree installed with `uv run wfctl install-skills --agent claude`.
**Target Platform**: Linux and macOS, under Claude Code for the hook, and every agent layer for the skill change
**Project Type**: CLI, with skills shipped as package data
**Performance Goals**: with auto-approve off, the hook returns without running status. With it on, one `wfctl status --json` per stop, under 1 second on a branch with a full spec folder (research R3).
**Constraints**: the hook never exits non-zero and never blocks on its own failure. No new runtime dependency. Imports follow the Context Map, checked by `.github/scripts/check_imports.py`.
**Scale/Scope**: one hook command, one prompt-hook addition, one attention kind from three sources, one payload field set by three steps, one skill edit, and one install entry

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md` and the accepted records `wfctl arch context` prints, which is the substitution the template asks to record.

- [x] Validation plan exists: the three commands in the definition of done, `wfctl verify`, `uv run wfctl doctor` after `install-skills`, and the cases in `test-plan.md`, with a walkthrough on an installed tree for the skill change (`testing-policy.md`).
- [x] Complexity is justified: one new module in `wfctl/session/`, one public function each in `wfctl.arch` and `_pipeline.py`, one field on `Assessment`, and one field on each payload step. Each replaces a copy that would drift (research R4 and R7) or a parse of text written for a person (`1009-hold-names-person-approval.md`).
- [x] Ownership is stated: see the table below.
- [x] A rule is a check where its violation shows in an artifact (`a-rule-is-expressed-as-a-check.md`): the stop list is enforced by the hook, not left to the skill's prose.
- [x] Session state is re-derived (`session-state-is-re-derived.md`): the hook reads status fresh on every stop, and keeps only the events that can't be derived, which are who started the turn and how many sends it made.
- [x] The agent doesn't certify its own completion (`wfctl-runs-the-verification.md`): wfctl decides whether the stop goes through, not the agent.
- [x] Managed hooks are owned by their subcommand (`a-managed-hook-is-owned-by-its-subcommand.md`, proposed): `auto-continue` is its own `Stop` entry with its own `_HOOK_GONE` text.
- [x] Committed hooks never name an agent (`no-hardcoded-agent.md`): the entry goes into `.claude/settings.json`, which only the `claude` layer writes, and no hook in `.workmux.yaml` changes.
- [x] Every change commits a release note (`change-carries-release-note.md`): `changes/1009.addition.md`.

| Value | Computed by | Why not the other side |
| --- | --- | --- |
| whether the stop goes through | the hook, from `wfctl status --json` and the event log | The agent is the one stopping, so its own call would be a self-reported result. |
| whether a person is needed, and for what | `build_report` in `_pipeline.py` | The hook would be a second judge with a list that drifts (`stop-hook-continues-autonomous-run.md`). |
| whether a record would be refused by `agent-accept` | `wfctl.arch.agent_accept_blocker` for the record-set checks; status adds the trunk check from `branch_records` and the grant check from `newest_is_grant` | `cli.py` and status would otherwise each keep a copy of the record-set checks. The trunk and grant checks read git and the event log, which status already reads. |
| who started the turn | the prompt hook, from Claude Code's `prompt` field | The transcript format is internal to Claude Code (`1009-turn-owner-from-prompt-hook.md`). |
| how many sends in a row | the event log, per session | A count the agent kept would reset when its conversation is compacted. A clear starts a new session, whose count starts at 0. |

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1009-stop-hook-next-step/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md              # this file
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── hook-auto-continue.md
│   ├── hook-user-prompt.md
│   └── orchestrate-skill.md
├── checklists/requirements.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── _entry.py                      # dispatch `hook auto-continue` without loading the CLI
├── session/
│   ├── __init__.py                # lazy export of the new hook's entry point
│   └── _auto_continue.py          # new: the Stop hook's decision (contracts/hook-auto-continue.md)
├── arch/__init__.py (+ module)    # new: agent_accept_blocker(record, records)
├── _evidence.py                   # Assessment.approval; review reader sets it; scan_outstanding()
├── _pipeline.py                   # approval kind and rank; pipeline_commands(); steps[].progress; payload version 1.5
├── contracts/status-payload.json  # version 1.5 and the `steps[].progress` path; no kind list, since the file lists paths and types
├── _contract.py                   # fixture for the approval kind
├── cli.py                         # prompt event in _hook_user_prompt; MANAGED_HOOKS and _HOOK_GONE
│                                  # entries, kept out of the bob targets; typer fallback command;
│                                  # _refuse_* call agent_accept_blocker
└── agents/skills/speckit-orchestrate/SKILL.md   # attention branch; invoke in the same turn

tests/
├── test_hook_auto_continue.py     # new: C1 - C11, C23, C24, C29, C31 - C33
├── test_hook_user_prompt.py       # C16 added beside the digest tests
├── test_status_attention.py       # C12 - C14, C25 - C27
├── test_arch_agent_accept.py      # C28 beside the existing agent-accept tests
├── test_status_contract.py        # C15: version and steps[].progress
├── test_install_hook_merge.py     # C17, C18
└── test_orchestrate_skill.py      # C19

docs/architecture/                  # the branch's records, already written
changes/1009.addition.md
```

**Structure Decision**: the hook goes in the `session` package beside `_restart.py`, since it decides when a session's turn ends and reuses `threshold()` and `occupancy()` from there. Everything about whether a person is needed stays in evidence and derivation, which the hook reads only through the status output.

## Order of work

Each item starts with its failing test, committed before the code (`testing-policy.md`).

1. `agent_accept_blocker` in `wfctl.arch`, and `cli.py`'s refusals moved onto it with their messages unchanged. Existing `agent-accept` tests must pass untouched.
2. `Assessment.approval`, set by the review reader; the `approval` kind and rank in `_derive_attention`; `scan_outstanding`; the record and clarify sources under auto-approve; payload version 1.5 in both places, with `steps[].progress` added to the payload and the contract file. `implement` sets it from `Evidence.tasks_done`, `review` from the count of `review-complete` events in the branch's event log, and `plan` from the count of `## Review` sections in `scans/plan-review.md` (data model). The record source reads every proposed record from `branch_records(...)` and counts one as refused when the added-only listing leaves it out, when the mode has no grant, or when `agent_accept_blocker` returns a reason. `wfctl/evidence/_pre_open.py` doesn't change: status reports `approval` at every step while the record is proposed, so the run stops when the record is written, and the worktree guard refuses a PR while a branch record is proposed.
3. `pipeline_commands` and the prompt event in `_hook_user_prompt`.
4. `wfctl/session/_auto_continue.py` and the `_entry.py` dispatch, with the live-input check from research R2 done before the first test. The send digest hashes each step's name, state, and `progress`, and leaves its reason text out, and the hook prints a message when it lets a stop through on its own failure under auto-approve (data model, `contracts/hook-auto-continue.md`, C31 - C33). The live-input check also records whether `background_tasks` lists a background shell command. If it doesn't, the `fanning-out-code-review` skill starts each command reviewer inside a subagent (data model, Step field `progress`).
5. The install entry, `_HOOK_GONE` text, the bob exclusion, and the typer fallback command.
6. The orchestrate skill, then `uv run wfctl install-skills --agent claude`, `uv tool install --force` from the worktree so Claude Code runs the branch's wfctl, and the quickstart walkthrough.
7. `AGENTS.md`'s Session state section names the new hook beside the restart hook, and the release note.

## Complexity Tracking

No gate is violated.

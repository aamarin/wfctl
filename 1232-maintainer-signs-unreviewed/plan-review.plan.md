# Implementation Plan: Only the maintainer signs off on unreviewed commits

**Branch**: `1232-maintainer-signs-unreviewed` | **Date**: 2026-12-18 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from the spec folder's `spec.md`

## Summary

wfctl stops counting the agent's sign-off anywhere. The `wfctl review agent-sign-off` command goes away, and every reader that counted the agent's sign-off file or its `signed off by auto-approve` note stops counting it in the same commit, so the worktree guard, `wfctl status`, `wfctl review start`, and the `review` check agree. Under auto-approve, a group with rounds left still runs its next round. Once every group that owes commits has used its rounds, the review step reports the same capped assessment an attended run gets, with an approval, so `attention` is set and the auto-continue Stop hook lets the stop through. The skills that told the agent to sign off at the cap tell it to stop and ask the maintainer.

The change is a removal. It adds no module, state, or abstraction.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: typer, rich, markdown-it-py (no change)  
**Storage**: the branch's state folder and `refs/notes/wfctl-review`; nothing new is written, and the agent sign-off file and note are no longer read  
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl install-skills` plus a live walkthrough (test plan C16)  
**Target Platform**: Linux and macOS developer machines, and GitHub Actions for the `review` check  
**Project Type**: CLI  
**Performance Goals**: no new git calls. The removal drops the notes recount that `pending_at_head` ran at the cap, so status gets faster there.  
**Constraints**: the guard and `wfctl check reviews` must change in one commit, or they disagree about the same PR (`627-unreviewed-takes-coverage`); minimal-complexity bias  
**Scale/Scope**: about 8 modules, 4 skills, and roughly 20 test files that touch the agent sign-off

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come from AGENTS.md's definition of done and the accepted records that bind every change (`testing-policy`, `change-carries-release-note`, `a-rule-is-expressed-as-a-check`, `contexts-are-packages`), as recorded under Complexity Tracking.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the new and inverted tests in `test-plan.md`, and the C16 walkthrough after `uv run wfctl install-skills`.
- [x] Complexity is justified: nothing is added. Every change removes a reader, a field, a command, or skill text.
- [x] Ownership is stated: the change introduces no state or derived value. It removes the agent's claim to accept commits, leaving the maintainer's sign-off note as the only acceptance (`maintainer-signs-unreviewed-commits` § Owns truth).
- [x] Failing test first (`testing-policy`): each case marked `yes` in `test-plan.md` is committed failing before the code that makes it pass.
- [x] Release note (`change-carries-release-note`): `changes/1232.change.md`, category `change`, since an unattended run now stops at the cap.
- [x] Rule as a check (`a-rule-is-expressed-as-a-check`): the rule is enforced by the guard and the `review` check, not by skill text alone.
- [x] Import map (`contexts-are-packages`): no new import between contexts. Removed imports may let a baseline line in `.github/scripts/check_imports.baseline` go unmatched, which fails the check, so implementation deletes any such line.

Post-design re-check: still passes. Phase 1 added no entity and no interface beyond removing one command.

## Design records

Design records: none. design.md's `## Software design decisions` section records no level-3 decision, since the change is a removal.

Accepted records read for this plan: `maintainer-signs-unreviewed-commits`, `delivery-rounds-limit-agent-sign-off` (amended), `review-round-window`, `review-covers-unreviewed-commits`, `review-record-in-git-notes`, `review-step-reads-guard-state`, `wfctl-owns-whether-a-worktree-wants-a-human`, `stop-hook-continues-autonomous-run`, `autonomous-run-stop-condition`, `prompt-approves-person-commands`.

## Approach

### 1. Coverage readers stop counting the agent

1. `wfctl/_review_notes.py`: `coverage_from_notes` loses its `agent` parameter and never adds agent sign-offs. Remove `AGENT_SIGN_OFF_LINE`, `AgentRecount`, `agent_sign_off_counts`, `counted_agent_sign_offs`, `_counted`, and `_recount`. Callers that passed `agent=False` drop the argument.
2. `wfctl/_review.py`: `coverage_from_state` loses its `agent` parameter and returns only the person's sign-off. Remove `agent_sign_off`, `agent_signed_off`, `agent_sign_off_unreadable`, `agent_tip`, `agent_may_sign`, `agent_sign_off_open`, and the `AgentSignOff` type. `_capped_blocker` stays, since `rounds_left_first` reads it. `start_run` (the first-group check and the cap tips) and `pending_at_head` stop adding `agent_tip`.
3. `HeadCoverage` loses `agent_may_sign`, `agent_sign_off_open`, and `agent_sign_off_unreadable`, and gains `rounds_left_first` (section 2). `pending_at_head` stops computing the three, which removes the `may_sign` and `unreadable` blocks. The `elsewhere` and `sign_off_open` blocks become the `rounds_left_first` computation without `agent_sign_off_open(agent_dir, own_id)`.
4. `wfctl/evidence/_folders.py`: remove `agent_sign_off_path` and its line in the module docstring's layout. The file on disk is left alone (clarification Q2).
5. Also remove what only the agent's note used: `_AGENT_LINE`, `_ISSUE_LINES`, and `agent_line` in `_review_notes.py`; `ledger.agent_lines` and `_AtCap.lines` in `_review.py`; and the sentences in the `_deliveries.py` and `_folders.py` docstrings that name the agent's file.
6. Before implementation ends, search `wfctl/` and `tests/` for every name removed above. A name with no remaining definition or caller is gone, and one that still has a caller outside the removed path stays, with the reason in its docstring.

### 2. Status at the cap

`wfctl/_evidence.py`'s review assessment keeps one auto-approve branch, for the groups with rounds left. It holds when all of these are true, and otherwise a capped group returns the attended assessment (`_capped_reason`, `_capped_remedy`, and `approval=_capped_sign_off(coverage)`), whose approval `_pipeline._derive_attention` turns into `attention` (research R1):

1. A group is capped, auto-approve is on, and `coverage.cap` is at least 1. A cap of 0 still needs a person.
2. The first group isn't capped, since only its own sign-off releases it.
3. Another group that owes commits has rounds left.
4. `coverage.rounds_left_first` holds. It replaces `agent_sign_off_open` and keeps that field's three conditions that don't depend on the agent's sign-off: no capped group's last completed run reports a blocker (`_capped_blocker`), no capped group reached the cap on rounds from an older wfctl (`old_rounds_reach_cap`), and every capped group's rounds ran on this branch under its current name (`past_a_rename`, `elsewhere`). It drops the grant check and the one-agent-sign-off check, which protected only the agent's sign-off.

While the branch holds, the step stays `in_progress` with no reason, and the note names the groups with rounds left. So the run still stops as soon as a capped group's last round has a blocker, as it does today (spec FR-009), and a group with rounds left runs first only when the capped groups' last rounds are clean.

Remove `_capped_by_auto_approve`'s sign-off clause, and the unreadable-file sentence in `_capped_reason`. `HeadCoverage` gains `rounds_left_first` in place of `agent_sign_off_open`, computed in `pending_at_head` from the four conditions above (research R2).

### 3. `wfctl review start` at the cap

`wfctl/cli.py`'s `_cap_line_under_auto_approve` keeps only two outcomes. Under auto-approve with a group that owes commits and has rounds left, it prints the line telling the agent to run that group first. Every other case prints `_ask_at_cap`, the attended message. The unreadable-file branch and the line naming `wfctl review agent-sign-off` go. The function keeps reading the same coverage status reads, so the two still agree.

### 4. The command and `check-body`

1. Remove `review_agent_sign_off_cmd` (`@review_app.command("agent-sign-off")`). Typer then gives its ordinary unknown-command error (clarification Q1).
2. Remove `_agent_sign_off_findings` and its call in `check-body`.
3. `wfctl check reviews` drops the `by_agent` read and its "covered by auto-approve's sign-off" line. A commit only an agent note covers is then listed as unreviewed, since `coverage_from_notes` no longer counts it.
4. Remove the agent sign-off from any person-command and guard tables that name it, such as the `_refuse_unprotected` list, after a search for `agent-sign-off` across `wfctl/`.

### 5. Kept on purpose

1. `wfctl/evidence/_measure/` keeps `review-agent-sign-off` in `_AGENT_SIGN_OFFS` and `SIGN_OFFS`, so earlier event logs still report agent sign-offs as history (spec Edge Cases 4, test plan O15).
2. `wfctl/session/_session.py`'s `_LOGGED_WORK` keeps `review-agent-sign-off`, so a handoff check still reads an old event as logged work.
3. The worktree guard's refusal of `wfctl review sign-off` in auto mode doesn't change (O13).

### 6. Skills

Edit the shipped skills under `wfctl/agents/skills/`, not the installed copies:

1. `fanning-out-code-review/SKILL.md`: the round-cap section tells the agent to stop, show the cap message, and ask the maintainer to choose among the three options, using `wfctl ask`. The question lists the nonmaterial findings the agent didn't fix, and the agent files them only once the maintainer signs off, since added rounds or a new delivery may fix them first. A blocker, a security finding, or a material finding still goes to the maintainer unfiled, as today.
2. `opening-a-change/SKILL.md`: remove the agent sign-off steps and the PR body line asking to name it.
3. `testing-review/SKILL.md`: remove the paragraph about the agent's sign-off at the cap.
4. `resolving-engineering-findings/SKILL.md`: remove "covered by an agent sign-off".

Also update AGENTS.md's "Declaring reviewers" paragraph on the agent signing off at the cap, and `docs/reference.md` wherever it names the command. AGENTS.md is prose, so the `writing-style` skill applies.

### 7. Tests

`tests/test_review_agent_sign_off.py` holds the removed command's tests and shared helpers (`fix`, `sign`, `rounds`, `round_of`, `note`, `terminal`) that `tests/test_review_interrupted_start.py`, `tests/test_review_notes_delivery.py`, and `tests/test_review_rename.py` import. First move the helpers those files still use into a helper module beside them, such as `tests/_review_rounds.py`, and repoint the imports. Then delete the file. In the other files that reference the removed path, delete each test of it, or edit it where the test plan says so.

The cases to write, and which of them must fail first, are the test plan's `Cases` table. This plan doesn't repeat the list.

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
├── checklists/requirements.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── _review.py               # coverage, HeadCoverage, pending_at_head, start_run
├── _review_notes.py         # coverage_from_notes, recount removal
├── _evidence.py             # review assessment at the cap
├── cli.py                   # agent-sign-off command, cap line, check reviews, check-body
├── evidence/_folders.py     # agent_sign_off_path
└── agents/skills/           # fanning-out-code-review, opening-a-change, testing-review,
                             # resolving-engineering-findings

tests/                       # test_review_agent_sign_off.py deleted; others edited
changes/1232.change.md
AGENTS.md, docs/reference.md
```

**Structure Decision**: the existing single-package layout. No file moves between contexts.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates substituted from AGENTS.md and accepted records | The repo has no constitution file | No other source of gates applies to this repo |

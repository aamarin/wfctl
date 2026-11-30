# Implementation Plan: The agent accepts its own records under auto-approve

**Branch**: `814-agent-accepts-records` | **Date**: 2026-11-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/814-agent-accepts-records/spec.md`

## Summary

While auto-approve is on, the agent accepts a record its own branch adds by running a new command, `wfctl arch agent-accept <slug>`. The command shares the person's accept code, so it runs every check `wfctl arch accept` runs. It adds three checks of its own: auto-approve is on with a grant behind it, the trunk didn't have the record where the branch started, and the record has no threat model. Its `Log` line says the agent accepted the record, and `wfctl check-body` reports a PR body that leaves one out.

The person's accept, the worktree guard, and the `ask` rules don't change. The skills that write records say when to run the new command, and `THREAT_MODEL.md` T6 and T8 say the agent can now accept records with a grant it made itself or forged.

The level-2 decision is `docs/architecture/agent-accepts-own-records.md`. It has a threat model, so the user accepts it before the PR opens.

Design records: none — design.md records no level-3 decision

## Technical Context

**Language/Version**: Python 3.11+.
**Primary Dependencies**: None new. `typer` and `rich`, as today.
**Storage**: Record files under the arch root, which the command already writes. It reads `mode.json` and `events.jsonl` in the branch's state dir and writes neither.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. Then `uv run wfctl install-skills --agent claude` and `uv run wfctl doctor`. The exercise in `quickstart.md` covers what a test can't: Claude Code's auto mode running the command with no prompt, and its prompt for the person's accept.
**Target Platform**: Any repository using wfctl, under Claude Code, Codex, or Bob Shell.
**Project Type**: CLI with shipped agent skills.
**Performance Goals**: None. The command makes at most three git calls.
**Constraints**: The guard, `prompted_match`, and the `ask` rules don't change (FR-011, FR-012). The trunk check refuses when it can't tell (FR-005). No new line in `.github/scripts/check_imports.baseline`. Minimal-complexity bias.
**Scale/Scope**: One command, one `check-body` finding, four helpers and one constant, three skills and one command wrapper, one Codex rule line, `AGENTS.md`, `THREAT_MODEL.md`, and a release note.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records, as Complexity Tracking records.

- [x] Validation plan exists: the three repository commands, `install-skills` plus `doctor`, a test for each item in the record's "Must keep catching" and "Must let through" lists, the guard tests in R-007, and the exercise in `quickstart.md`.
- [x] Complexity is justified: no new abstraction, dependency, or file format. `on_trunk_at_base` is a new function because `records_on_this_branch` lets a git failure through (R-003). `_accept_record` is the existing accept body, moved so three commands share it (R-001).
- [x] Ownership is stated: wfctl decides whether the agent may accept a record, from the mode, the trunk's tree, and the record's text. The `Log` line in git records each agent accept. The user decides at the PR whether each decision holds. The record's Owns truth section has the argument.
- [x] `change-carries-release-note`: `changes/814.addition.md`.
- [x] `security-change-needs-threat-model`: the change adds a second way to accept a record, which loosens a control. The record carries the threat model, and the user accepts it before the PR opens.
- [x] `prompt-approves-person-commands`: `wfctl arch accept` keeps its prompt and every guard rule. Tests already pin them, and they run unchanged.
- [x] `a-human-accepts-a-decision` (proposed): the new record narrows it to records the agent's own branch adds, and says so in Consequences.
- [x] `contexts-are-packages`: the threat-model check moves into `arch`, which `_evidence.py` already imports. The trunk check goes in `core`, and `cli.py` wires them together (R-003, R-004).
- [x] `layer-model`: every skill change is under `wfctl/agents/`. Nothing under a dotted directory is edited by hand.
- [x] `vendor-upstream-skills`: `speckit-brainstorm`, `architecture-decisions`, and `opening-a-change` are wfctl's own and carry no "Derived from" line.
- [x] `a-rule-is-expressed-as-a-check`: each refusal is a check in the command with a test. The `check-body` finding turns "the body names each agent-accepted record" into a check. When the agent runs the command is skill prose, and the exercise checks it.

Re-checked after Phase 1: all gates still pass. The data model adds no field, and the contract adds one command and one finding.

## Project Structure

### Documentation (this feature)

```text
specs/814-agent-accepts-records/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── agent-accept.md
├── checklists/
│   └── requirements.md
├── exceptions/          # the three brainstorm.software-design answers
├── scans/
│   ├── clarify.md
│   ├── plan-review.md
│   └── analyze.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                       # _accept_record, agent-accept, _agent_accept_findings
├── core/
│   ├── __init__.py              # exports on_trunk_at_base
│   └── _paths.py                # on_trunk_at_base
├── arch/
│   ├── __init__.py              # exports AGENT_ACCEPT, agent_accepted, has_threat_model
│   └── _records.py              # the three, beside accepted_on
├── _evidence.py                 # imports has_threat_model from wfctl.arch
└── agents/
    ├── skills/speckit-brainstorm/SKILL.md
    ├── skills/architecture-decisions/SKILL.md
    ├── skills/opening-a-change/SKILL.md
    ├── commands/speckit.brainstorm.md
    └── codex/rules/wfctl.rules  # one not_match example

tests/
├── test_arch_agent_accept.py    # the command and the check-body finding, in temp repos with a trunk
├── test_arch_records.py         # agent_accepted, has_threat_model
├── test_review_gate.py          # the guard lets agent-accept through
└── test_prompted.py             # prompted_match doesn't match it

AGENTS.md                        # Safety paragraph
THREAT_MODEL.md                  # T8
changes/814.addition.md
```

**Structure Decision**: The command lives beside `arch accept` in `cli.py`, since it shares that body. The rule about a record's text goes in `arch` and the rule about git goes in `core`, so neither package learns about the other, and `cli.py` gathers the inputs, as the import map requires.

### Changes from the plan review

The first plan review found one BLOCKER, two MAJOR, and nine MINOR findings. Where this section and `research.md`, `data-model.md`, `contracts/agent-accept.md`, or `quickstart.md` disagree, this section wins, and the implementation follows it.

1. The trunk comes from the default branch's `wfctl.json` (PR-001). `cli.py` finds it with `_review.review_trunk(repo_root, branch=branch)`, the reader reviews already use, since the agent can edit the branch's own `trunk`. `NoTrunk` and `ReviewError` print the "couldn't find the trunk branch" refusal. `on_trunk_at_base` takes the trunk as a third argument, `on_trunk_at_base(repo_root, path, trunk)`, and calls neither `trunk_branch` nor `declared_trunk`. A new Must keep catching test makes the working tree's `wfctl.json` name an older trunk and checks that a trunk record still refuses.
2. `on_trunk_at_base` returns None for a failed `merge-base`, a failed `ls-tree`, or a record outside the repository, and all three print the "couldn't read <trunk>" refusal with the trunk's name (PR-004).
3. The agent's accept keeps `_refuse_unprotected` (PR-002). It checks only that the guard hook and the `ask` rules are installed, so it doesn't make the command need a prompt (FR-008), and it keeps a repository missing the `ask` rule for `wfctl auto-approve on` from letting the agent grant itself the mode in default mode.
4. The record's threat model gains three Accepts items before the user accepts it (PR-002, PR-006, PR-009). The user decides these by accepting the record:
   1. A grant the agent makes itself with `wfctl auto-approve on` where nothing asks first, which is Claude Code's auto mode and Bob Shell. That's also how an unattended run is meant to start, when the user tells the agent to turn the mode on, and the grant event records the session that made it.
   2. A trunk record that reaches the branch without moving the merge base: a cherry-pick, a stacked base branch, or a merge of a stale local trunk. The PR diff shows each one as an added file.
   3. `WFCTL_BRANCH` or `WFCTL_STATE_DIR` pointing the mode check at another branch's grant. The agent can do the same by writing the files, which is T8.

   T6 in `THREAT_MODEL.md` gains the self-grant, beside T8's forged grant (FR-015).
5. `has_threat_model(body, *, any_case=False)` stays case-sensitive by default, so it keeps matching `reviewing-security`'s `git grep -l '^## Threat model'`, which two tests pin. The agent's accept calls it with `any_case=True`, so a record headed `## Threat Model` still refuses there (PR-007).
6. `check-body` reads `redrawn` lines as well as `accepted` ones (PR-008). This goes past FR-010's wording on purpose, so that an agent's redraw of a record a person accepted is listed. Tests follow the contract.
7. When git fails, the `check-body` finding can miss a committed record, which corrects R-006 (PR-005). We accept that, since the agent's accept refuses whenever it can't find or read the trunk, so a branch where git fails can't get an agent accept in the first place.
8. The no-slug listing stays the same as `wfctl arch accept`'s (PR-010). Each refusal names the user's command, so a listed record the agent can't accept ends in an instruction to ask the user, not a retry.
9. `architecture-decisions` gains `Bash(wfctl arch agent-accept *)` in its `allowed-tools`, if its frontmatter has the key, so a record written after brainstorm doesn't ask in default mode (PR-011). SC-001 is checked by reading the installed brainstorm skill and by quickstart step 2. No end-to-end unattended run is part of this branch, since this branch's own record has a threat model and waits for the user.
10. The exercise runs on this branch, not a scratch branch (PR-003). wfctl keys the state dir by the full branch name, so a scratch branch has no grant. Quickstart steps 2 to 4 use an uncommitted record, `scratch-decision.md`, which the trunk doesn't have, and delete it after. Turning auto-approve off still comes last, because it turns the mode off for this branch, and only the user can turn it back on.
11. The exercise reinstalls the global `wfctl` from the branch for steps 2 to 5 and from `main` afterwards, with `uv tool install --force` (PR-012).

### Order of work

0. Amend `agent-accepts-own-records.md` with the three Accepts items in change 4, then pause for the user. The handoff for #814 says the user accepts this record before any code is written, and the record has a threat model, so the agent can't accept it. The user accepts it in Claude Code's default mode or in their own terminal, since the guard refuses the person's accept in auto mode.
1. Move `_has_threat_model` into `arch` as `has_threat_model` (with `any_case`, per change 5), and add `AGENT_ACCEPT` and `agent_accepted`, writing their tests first. `_evidence.py` imports the moved function, and its tests run unchanged.
2. Add `on_trunk_at_base` to `core`, with tests for its three answers: a record on the trunk, a new one, and each of the three "can't tell" cases in change 2.
3. Move the accept body into `_accept_record` with no change in behavior. `test_arch_accept*.py` runs unchanged and stays green.
4. Write `tests/test_arch_agent_accept.py`, failing, with one test per item:
   - Must keep catching 1 to 10 each refuse, exit 1, and leave the file unchanged. Item 11 is the existing guard test for `wfctl arch accept` under auto-approve, plus a new `prompted_match` assertion.
   - Must let through 1 and 2 each write the agent's `Log` line. Items 3 and 4 are guard tests. Item 5 tests that `check-accept` still writes nothing under auto-approve.
   - The listing names `wfctl arch agent-accept`, and the command needs no terminal.
5. Add `wfctl arch agent-accept`. Every test from step 4 passes.
6. Add the `check-body` finding, with tests for spec User Story 3's three scenarios and for a person's later accept clearing it.
7. Add the guard and Codex tests in R-007. They pass with no guard change.
8. Update the three skills, the brainstorm wrapper, the Codex rule, `AGENTS.md`, and `THREAT_MODEL.md` T6 and T8. Run `uv run wfctl install-skills --agent claude` and read each installed skill.
9. Write the release note and run the definition of done.
10. Run quickstart steps 1 to 4.
11. Run the review groups, as `opening-a-change` Step 1 says.
12. Run quickstart steps 5 and 6. Turning auto-approve off comes last, since only the user can turn it back on.
13. Open the PR. The worktree guard blocks it while `agent-accepts-own-records` is proposed, which step 0 already settled.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from `AGENTS.md` and accepted records | The plan template asks for a gate source | Leaving the gates empty would make the check decorative |
| A second trunk reader beside `records_on_this_branch` | That listing counts every touched record as new when git fails, and it reads the branch's own `trunk`. Either would let the agent accept a trunk record (R-003, PR-001) | Changing the listing changes what its callers print, and its docstring says the behavior is on purpose |

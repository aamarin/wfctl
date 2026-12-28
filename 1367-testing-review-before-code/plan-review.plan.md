# Implementation Plan: Implementation waits for a testing review

**Branch**: `1367-testing-review-before-code` | **Date**: 2026-12-28 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` and `design.md` in this folder

## Summary

If the plan review has an exception, wfctl holds the implement step until a testing review names the current test plan and leaves no BLOCKER open. If the review is missing or out of date, the next command becomes `/testing-review`, so an unattended agent runs the review instead of starting code. If the review left a BLOCKER open, the hold waits for a person. The rule decides only whether implementation may start, and the existing workflows settle the findings. The hold uses the readiness check and the report parser that already exist, and a new command file makes the skill's pre-code mode runnable by name.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: `typer` and `rich`, with nothing added  
**Storage**: Files in the spec folder that already exist. Nothing new is stored.  
**Testing**: `pytest` through `uv run`, `ruff`, `mypy`, and three walkthroughs on an installed tree  
**Target Platform**: Linux and macOS terminals  
**Project Type**: CLI that ships skills and commands  
**Performance Goals**: `status` reads at most three more small files, and only when the exception exists and a task is incomplete  
**Constraints**: Small edits to `cli.py`, one row in the `test-planning` skill, and none to `live_scenarios/`, `opening-a-change`, or `pre-open`  
**Scale/Scope**: Four Python files, one new command file, four edited skill or command files, and one amended record

## Constitution Check

_GATE: Passed before Phase 0 and checked again after Phase 1._

This repository has no constitution, so the gates below come from `AGENTS.md` and the accepted records. Complexity Tracking notes the substitution.

- [x] Validation plan exists: `test-plan.md` names each test, and `wfctl verify` runs the suite, `ruff`, `mypy`, the release note check, and the import check.
- [x] Complexity is justified: the change adds one named tuple and one field each on three existing types. The baseline in `1367-implement-reader-holds-unreviewed-plan.md` says why wording alone isn't enough.
- [x] Ownership is stated: wfctl decides whether implementation may start, since the agent would be grading its own plan. The testing reviewer writes the `Reviewed` line and closes each BLOCKER.
- [x] `a-rule-is-expressed-as-a-check`: the rule is visible in `test-plan.md`, `testing-review.md`, and `exceptions/`, so wfctl checks it.
- [x] `pipeline-state-is-one-payload`: every view takes the command from one inference.
- [x] `session-state-is-re-derived`: the hold is worked out on each read and never saved.
- [x] `testing-policy`: failing tests are committed before the code.
- [x] `contexts-are-packages`: the Python changes stay in modules that belong to evidence and derivation, so no import crosses a context.
- [x] `change-carries-release-note`: `changes/1367.change.md`.

## Project Structure

### Documentation (this feature)

```text
1367-testing-review-before-code/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
├── contracts/
│   ├── status-hold.md
│   └── testing-review-command.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── _evidence.py                 # TestingHold, the implement reader, the reasons
├── _pipeline.py                 # hold_command, routing, _HOLD_COMMANDS
├── _stall.py                    # the digest sees the hold
├── cli.py                       # wfctl next passes hold_command
└── agents/
    ├── commands/
    │   ├── testing-review.md    # new
    │   ├── speckit.implement.md # the Assessment check
    │   └── plan-review.md       # what an exception leaves owed
    └── skills/
        ├── testing-review/SKILL.md                    # Who runs it
        └── test-planning/references/plan-contract.md  # the implement row only
tests/
├── test_testing_review_hold.py  # new: C1 to C7, C11, C16, C18, C21 to C23
├── test_testing_review_skill.py # C8 to C10, C14, C15, C19
├── test_status_checks.py        # the reworded reason
└── asking_inventory.toml        # an entry for the new command
docs/reference.md                # /testing-review and the hold
changes/1367.change.md
```

**Structure Decision**: The hold stays in the modules that already infer the pipeline. The tests for it get their own file, so `wfctl verify --light` picks them up by name along with the edited ones.

## Design

### The reader

`build_evidence` sets `testing_hold` by the rules in `data-model.md`. It calls `_testing_review_check` first. If that reads `current`, it parses `testing-review.md` with `read_findings`, which already returns each finding's priority and status, and looks for an open BLOCKER. If the parser refuses the report, or the file is missing, wfctl can't tell whether a BLOCKER is open, so it asks for the review again.

The `implement` reader checks the hold inside the branch for incomplete tasks, after the `uncopied_record` case. It returns `in_progress` with the reason, the task count and reason as the display, the command, and `approval` when a person has to act.

### Routing

`_infer_steps` copies the command to `hold_command` on the step. `next_step_content` takes a `hold` argument, which is the command and whether the run stays automatic, and returns it before it looks at `blocked`. The run stays automatic unless `approval` is set. `_apply_block_hold` clears `hold_command`, so a host block routes as it does today. `build_report` and `wfctl next` both pass the hold. `resume` and `speckit-orchestrate` read the result from the report, so they need no change.

For an open BLOCKER, `approval` makes `_derive_attention` report kind `approval`, as it does for the review round cap. The auto-continue hook already lets a stop through on that, attended or not, so a run doesn't go on until a person has answered.

The prompt hook does need a change. It records whether a pipeline command started the turn, and the auto-continue hook lets every stop through when none did. `pipeline_commands` doesn't know `/testing-review` or `/test-planning`, so a run started with either one would stop without a message. Both go in a new `_HOLD_COMMANDS` tuple in `_pipeline.py`, which `pipeline_commands` and the check that each command ships both read. This replaces the `_LOOSE_COMMANDS` choice in `research.md` R7, since that tuple also holds `/end-session`, which must not count as a pipeline command.

### The stall digest

While `testing_hold` is set, the digest includes all four of its fields. The digest changes when the plan is written, refined, or reviewed, and when a BLOCKER closes.

### Text

`contracts/testing-review-command.md` gives the skill's new entry and the table for `speckit.implement.md`. The entry starts the reviewer and says what happens next. For an open BLOCKER, it points to the paragraph in step 4 of `design-passes` that starts "A person lifts the stop by answering it". That paragraph already covers who can answer, where the answer is recorded, the refinement, the exemption that needs an accepted record, and the new review. This path adds two things: the agent asks right away instead of refining the plan once first, and it starts no reviewer on a plan whose review already left the BLOCKER.

`speckit.implement.md` checks for an open BLOCKER before it checks `Inputs`, because the `Inputs` check passes every open BLOCKER to `/test-planning`. Its three `Assessment` states name `/testing-review` with the exception and `/plan-review` without it. The same holds for the check after the last task, the paragraph about a reviewer that couldn't start, and the paragraph about the run that comes back from a review. #1065 covers changing the rule in the paragraph about a reviewer that couldn't start.

`plan-review.md` says that running it is still the way to record a testing review under the exception. It names `/testing-review` instead.

## Order of work

1. Commit the failing tests for the hold, then the reader, routing, and digest.
2. Commit the failing tests for the text, then the command file, the skill, `speckit.implement.md`, and the contract row.
3. Update `docs/reference.md`, add the release note, and install the skills.
4. Run the three walkthroughs (C12, C13, and C17) on the final code, as `quickstart.md` says.

This is one PR, since the hold without the command would refuse the agent with no way forward.

## Risks

- An agent can write a `Reviewed` line or change a finding's status itself. The record already lists the first as relying on the agent.
- A session interrupted between the person's answer and the new review may ask the question again. The maintainer accepts this.
- `design-passes` passes every open BLOCKER to `/test-planning` after any answer, and `/test-planning` changes the plan for each one it's given. An agent could then fix what the person deferred. These instructions are already on `main`, and they affect the no-spec route too, so they need their own issue. No code can start from the changed plan until a reviewer reads it.
- `speckit.tasks.md` still names `/plan-review` when an answered outcome has no obligation. That runs more review than this path needs, and it never lets code start early.
- `986-test-helper-blind-spot` may conflict on the contract row. The edit stays on that one line.
- `1384-publish-selected-measurements` may also edit `cli.py`. This branch adds one argument there.

## Complexity Tracking

| Item | Why | Simpler option set aside |
| --- | --- | --- |
| No constitution in this repository | The gates come from `AGENTS.md` and the accepted records | An empty gate list would check nothing |

## Open for the maintainer

- PR-026 and PR-023: choose what the agent does when a testing review run on its own finds a BLOCKER. It either stops and asks the person right away, or keeps the one refinement FR-009 allows and gets another correction.
  - Answered by the maintainer on 2026-12-28, in this session: stop and escalate immediately. Remove the one-fix allowance and its restart tracking, and keep the normal review workflow. Implementation can't begin with an unresolved testing BLOCKER.
- PR-033: choose between the steps the last plan added for each kind of answer, a four-step rule that replaces them, and a rule limited to whether implementation may start.
  - Answered by the maintainer on 2026-12-28, in this session: use the rule limited to implementation readiness, and reuse the existing workflows for resolving findings and recording decisions. A repeated question after a session is interrupted is acceptable. The four-step rule isn't authorized.

## Reassessment

### Delivery

The fixes for the open BLOCKER rule caused four material MAJOR findings in round 2 (PR-016, PR-020, PR-021, and PR-022), two in round 3 (PR-023 and PR-026), two in round 4 (PR-028 and PR-030), and one in round 5 (PR-033). None of them is about the hold, its routing, or the standalone review.

1. **Design.** The hold is right for the agreed outcome. The steps this plan added for a person's answer weren't, because no acceptance criterion asks for them.
2. **Owner.** `design-passes` and the `testing-review` skill already own how a finding is answered and closed. The earlier plans repeated their rules, and each copy left something out. wfctl now owns the one question this issue asks, which is whether implementation may start.
3. **Evaluation.** It gets smaller. Tests check an open BLOCKER in the status payload, so one walkthrough replaces two.
4. **Scope.** All three acceptance criteria stay as they are.
5. **Other branches.** No owner was set aside because another branch is changing it.

The choice is to redesign. The steps for each kind of answer are removed, and wfctl holds on an open BLOCKER instead of relying on the agent's reading.

### PR-009

This reassessment and the next one were written in round 4, before the redesign under Delivery. The steps they describe are gone.

- Round: 004

1. **Outcome.** An agent writes no code from a test plan with an open BLOCKER. A person decides what happens to it, and their answer lets the run go on. FR-009, FR-015, and `pre-code-testing-review` require this.
2. **Failure.** The round 3 text decided whether to run a reviewer from the plan alone. An answer that leaves the plan unchanged gave the same result as no answer, so the agent asked again.
3. **Earlier fixes.** The fixes through round 2 assumed the one refinement was worth tracking. The round 3 fix removed it, and assumed every answer changes the plan. The amended record already gives a deferral to an issue as an answer that changes nothing in the plan, which shows the assumption was false.
4. **Alternatives.** Changing the plan for every answer would put a deferral into the part the reviewer reads, for no reason. Asking wfctl to track answers would add state the issue doesn't ask for. The `answered:` line already shows which BLOCKERs a person decided, so the steps read it.
5. **Verification.** C9 reads each step and each kind of reply. C17 shows a reply that decides nothing and a deferral that leaves the plan unchanged. C20 shows an answer that changes the plan, with a restart before the refinement.

The choice is to continue without the refinement and read the `answered:` line. The steps now cover each combination of an open BLOCKER, an answer, and a changed plan, instead of the one case a finding named.

### PR-016

- Round: 004

1. **Outcome.** Each part of the open BLOCKER rule has a case that fails when the part is missing. `testing-policy` requires this for a change to agent-facing text.
2. **Failure.** The cases were written from the sentence that had just changed, and not from the rule as a whole. Each round changed the rule, and the parts nobody listed went without a case.
3. **Earlier fixes.** The fixes for PR-016, PR-023, and PR-024 each added the part a finding named. They assumed the rest of the rule was covered. Comparing O14 with the round 4 contract shows that it wasn't, since O14 says nothing about an answer that leaves the plan unchanged.
4. **Alternatives.** Adding only the missing answer would repeat the pattern. Writing one walkthrough for each reply would cost an agent run for each. Instead, the contract now lists every step and every kind of reply, and C9 reads each row of both.
5. **Verification.** O14 and C9 name the contract's steps and its table of replies. O25 and C17, and O26 and C20, show the two kinds of answer that let the run go on.

The choice is to redesign how these cases are written, so they follow the contract's lists.
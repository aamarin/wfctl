# Implementation Plan: Plan review converges on a sufficient plan

**Branch**: `1039-plan-review-convergence` | **Date**: 2026-12-14 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

Plan review gives every open BLOCKER and MAJOR finding a disposition before the plan goes to tasks, questions the approach when a defect family reaches its third instance, and makes the plan justify what it adds beyond the simplest approach. A decision only the maintainer can make, and a material unresolved security weakness, become BLOCKERs, so wfctl's existing hold covers them. The change is prose in six shipped files: the `/plan-review` command, the `/speckit.tasks` command, the `plan-review` skill, and three of its references (`report-format.md`, `review-rubric.md`, and `open-source-notes.md`). The tests that hold them together change with them. No wfctl code changes. wfctl still reads two lines from the report, the plan identity and the open BLOCKER count.

The work builds on the #1174 version of `wfctl/agents/commands/plan-review.md`, which adds the shared method's checking, materiality, and disposition steps to BLOCKERs and the `rejected` and `stands` handoff lines. Implementation starts only after three things: the maintainer accepts the design, #1174 merges, and the #696 split is settled.

## Technical Context

**Language/Version**: Markdown skills and commands shipped as package data, and Python 3.11+ for the tests  
**Primary Dependencies**: none added  
**Storage**: none added. Dispositions are lines under `## In Flight` in the handoff, `$(wfctl state-dir)/session-summary.md`, in #1174's form plus one new `deferred` form. The reassessment is a `## Reassessment` section in `plan.md`.  
**Testing**: `uv run pytest -q`, with new text-contract tests in `tests/test_plan_review_skill.py`, plus a walkthrough on an installed tree  
**Target Platform**: any agent host wfctl installs skills into  
**Project Type**: CLI with shipped agent skills  
**Performance Goals**: no target. #1038 compares review rounds per feature before and after, from `wfctl measure`.  
**Constraints**: the skill stays read-only and the command holds every `plan.md` edit (`plan-review-boundaries`). wfctl's reader stays at two lines (`plan-edit-requires-new-review`). No new gate (#100). Minimal-complexity bias.  
**Scale/Scope**: six shipped files edited, one reference read unchanged, one test file extended

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`, so the gates below come from `AGENTS.md` and the accepted records, as Complexity Tracking records.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl install-skills` followed by the walkthrough C12 in `test-plan.md`.
- [x] Complexity is justified: the change adds no code, no file, and no stored state. The one new report field, `Repeats`, is optional, and the one new handoff form, `deferred`, follows #1174's existing form.
- [x] Ownership is stated: the reviewer writes `Repeats` links, since it reads the earlier report and the planning agent shouldn't shape its own count. The planning agent writes dispositions and the reassessment, since the command holds every `plan.md` edit. wfctl computes nothing new.
- [x] `vendor-upstream-skills`: no edit lands in a Spec Kit-derived skill. `plan-review` is wfctl's own.
- [x] `change-carries-release-note`: the branch commits `changes/1039.change.md`, since a plan review run now resolves MAJORs, which an existing user notices.
- [x] `testing-policy`: every new case marked `Fails before` in `test-plan.md` is committed failing before the text that makes it pass.
- [x] `a-rule-is-expressed-as-a-check`: the reassessment rule is visible in artifacts (the report's `Repeats` family and `plan.md`), so its check is the reviewer's MAJOR `Assumption Challenge` finding. The MAJOR disposition rule stays prose until #1159's finding record gives wfctl a place to read dispositions, as the record `1039-plan-majors-resolved-in-review-run` says under Consequences.

Re-checked after Phase 1. Nothing changed.

## Design

The edits are listed by file, in the order the tasks should take them, since the report format is the contract the other three read.

### 1. `wfctl/agents/skills/plan-review/references/report-format.md`

1. Under `## A finding`, add `Repeats` as an optional ninth field after `Corroborated by`, written `- Repeats: PR-NNN` like the other fields, with an optional #871 family name in parentheses. It names the most recent earlier finding of the same family in the report. The family is every finding reachable through `Repeats` links in either direction, and its count is the number of `fixed` findings in it. Counting the whole family, rather than one chain, means a reviewer who links each new instance to the first finding still reaches the count (PR-014). A link to an ID that isn't in the report adds nothing to the count. This text, once in `report-format.md`, is the one definition of the field and the count. `spec.md`, `design.md`, `data-model.md`, the contract, and `test-plan.md` point to it rather than restating it (`§Reassessment` PR-021).
2. Add one `Repeats` line to the example's `PR-002` so the example carries the field. Leave the `## Summary` lines and the plan identity row as they are, since `wfctl/_plan_review.py` reads them (FR-014).

### 2. `wfctl/agents/skills/plan-review/SKILL.md`

1. Step 5: lens 8 joins the three lenses every review uses, as item 4, **Scope and simplicity**.
2. Step 6: add item 10 to the finding fields. When a new finding is the same kind of defect as an earlier finding that a revision fixed, the finding carries `Repeats` with the most recent such ID.
3. Step 6, after the fields: whenever findings from an earlier report are carried forward, in a re-review or a full review, a family with three `fixed` findings needs a `## Reassessment` subsection in `plan.md` headed by the family's first ID. The subsection must give all five answers and a choice of continue, redesign, or escalate. If it's missing, or its heading has no answers under it, the reviewer files a MAJOR `Assumption Challenge` finding. This sits in step 6, which this branch owns, rather than step 3, which #696 owns (PR-026).

### 3. `wfctl/agents/skills/plan-review/references/review-rubric.md`

1. Lens 8 says it runs on every review. It first asks for the simplest approach that meets the requirements, and then asks of each addition beyond it whether it cites a requirement, a future need the repository has written down, or a cost that grows later.
2. An addition that cites none of the three is a MAJOR `Scope Expansion` finding. The sentence "File a speculative improvement as an `Enhancement Suggestion`" changes to apply only to a suggestion that adds nothing to the plan.
3. The MAJOR priority test gains the bullet "the plan adds a component, extension point, or mechanism that cites no requirement, written future need, or growing cost".
4. Lens 8 reads the plan's own table of justified complexity first, where the plan has one. A row whose rejected-alternative cell is empty or restates the need is an addition with no justification. This is technique 25 of the #1040 evaluation (PR-025).
5. The BLOCKER priority test gains two bullets (FR-017, FR-018):
   1. "a material security weakness the plan leaves unresolved", where material follows the materiality test the invoking command names. A security finding that isn't material keeps the priority the other tests give it.
   2. "an item the plan reserves for a named decision-maker has no recorded answer naming who gave it and where". This is a case of the existing test "required behavior cannot be implemented without making a consequential product/architecture decision not present in the artifacts", written out so the reviewer applies it to every such item. An answer that doesn't name who and where counts as no answer.
   The rubric names no section, skill, or template heading of this pipeline. The command supplies those names, as `§Design 4.10` says, so the skill stays pipeline-neutral (`plan-review-boundaries`, PR-054).
   Both reuse wfctl's existing hold on an open BLOCKER. wfctl reads the count from `plan-review.md` on disk at every `wfctl status`, so the hold outlasts compaction, a restart, and an interrupted run. `tests/test_plan_review_continuation.py::test_no_run_of_resume_reaches_tasks_while_a_blocker_is_open` pins it.

### 4. `wfctl/agents/commands/plan-review.md`

1. **Section 1, the mode table.** In the `revise` row, the clause "an open BLOCKER has no `rejected` entry at the current `plan.md` identity" becomes "an open BLOCKER has no `rejected` entry at the current `plan.md` identity, or an undecided MAJOR is open". The row's other two clauses stay BLOCKER-only, so a test-plan-only MAJOR doesn't keep a report from revising, and item 3 sends it to `/test-planning` (PR-041). Add the `deferred` entry beside `rejected` and `stands` in the paragraph about the handoff. A `rejected` MAJOR entry counts only at the `plan.md` identity it names. A `deferred` entry counts at any identity (FR-006a). The stop row gains two clauses. It matches only when no undecided MAJOR is open, so it and the revise row never match one report (PR-016, PR-056). And it also matches a report whose open BLOCKERs are each either rejected or an unanswered "Open for the maintainer" item, and then it names the items that wait on the maintainer (PR-055). The `none` row, which today matches a `done` pass whose inputs all match, gains "and no undecided MAJOR is open". A new row follows it: `done` with no annotation, every checked input row matches its file now, no testing review is owed, and an undecided MAJOR is open, selects revise. The input check runs on it as on the other two `done` rows, and its paragraph's "the two `done` rows" becomes three, so a changed input or an owed testing review still selects the `done` review row instead. A `done` pass with an undecided MAJOR then selects revise, so a later `/plan-review` in a fresh session resolves what an earlier run left (PR-053). When every open BLOCKER has a counting `rejected` entry and an undecided MAJOR is open, the revise row matches and the run revises for the MAJORs. If that edited `plan.md`, it hands back as section 3 says for a run that edited, and the next review reads the edit. If the MAJOR dispositions left `plan.md` unchanged, it stops for the rejected BLOCKERs (PR-041).
   An *undecided* MAJOR is an open MAJOR with no counting `deferred` or `rejected` entry. Every later step that acts on MAJORs, the revise row, the continuation, and the table, reads only undecided MAJORs, so a deferred MAJOR that stays open in later reports isn't filed again (PR-015).
2. **Section 1, reading the mode.** Read `auto_approve` from the same `wfctl status --json` payload the section already reads. Anything other than `true`, including an absent key or a failed command, is off (FR-004).
3. **Section 3, the revise mode.** Step 1 takes every open BLOCKER and every undecided MAJOR. Step 2 applies the shared method to both. A nonmaterial MAJOR is deferred, filed through `writing-an-issue`, with a `deferred: plan review <feature> <ID> "<title>" to #<n>` line, or rejected with #1174's `rejected` line. A security MAJOR is fixed or put to the user as item 6 says, never deferred or rejected alone. A rejected MAJOR doesn't make the run stop instead of handing back. Only rejected BLOCKERs do that, as #1174 says.
   Step 3's list of what a run may write grows to `plan.md`, the handoff's `## In Flight` for `rejected` and `deferred` lines, and the follow-up issues a deferral files. The command's frontmatter `allowed-tools` gains `Bash(wfctl issue create*)`, and the opening list item 2, the frontmatter `description`, "Only the `revise` row revises", "Reached only when section 1 chose it", and section 8's "in the revise mode, once `plan.md` is edited" each name the continuation as the second way in (PR-023).
   An undecided MAJOR that cites `test-plan.md` and not `plan.md` goes to `/test-planning` with its ID, the way #1174's step 3 sends a BLOCKER's test-plan half, and the run edits `plan.md` for none of it (FR-019, E1 answered).
4. **Section 3, a new step for the repeat rule.** Before editing for a finding, count the `fixed` findings in its `Repeats` family in the report, as `report-format.md` defines it. A link to an ID that isn't in the report adds nothing, and the run tells the user which link dangles. At two, write `## Reassessment` at the end of `plan.md`, as one `### <first ID in the family>` subsection with the five answers from `.agents/skills/resolving-engineering-findings/references/reassessment.md` and the choice. Item 3 of those answers reads the earlier findings in the family and the `plan.md` identities in the report's `## Reviewed inputs` rows, since plan edits are not commits. A redesign that moves a boundary or changes an accepted record goes to `design-levels` before any edit.
5. **Section 3, the approval split.** If auto-approve is off, show the user one table before acting: each undecided MAJOR, the proposed disposition, its reason or check, and any reassessment's choice. BLOCKERs stay out of the table, since #1174's revise edits for them without asking (PR-020). The user answers each row in one of three ways. Accept means the agent acts on the row as proposed. A different disposition means the agent acts on that one instead. "Stands" means the agent treats the finding as material and fixes it or asks how. The agent acts on no row until the user answers. If auto-approve is on, the agent acts without asking, except on what item 6 reserves for the maintainer. The PR body doesn't list dispositions until #1159's finding record exists. Until then, each one stays traceable in an artifact that outlasts the session: the finding stays in `plan-review.md` under its ID, a deferral is a filed issue, and a reassessment is a section of `plan.md`, both kept on `specs-trunk` by `wfctl store specs` (PR-040). A rejected MAJOR's check is the exception. It stays only in the handoff line, which `wfctl store specs` doesn't push, until #1159 (`§Limitations` item 5, PR-058).
6. **Section 3, a decision only the maintainer makes.** wfctl holds the pass only on an open BLOCKER, so this step turns each such decision into one, in any approval mode (FR-017, PR-039):
   1. When the agent puts a finding to the maintainer, or a reassessment chooses `escalate`, and no answer is in the conversation, it adds an item to `plan.md`'s "Open for the maintainer" section. The item names the finding ID or the reassessment's heading and what the maintainer decides. For a security finding it names only the ID, since `plan.md` is pushed to `specs-trunk`.
   2. That edit makes the pass stale, so the next review reads the item, and the rubric's new BLOCKER test grades it. The pipeline then holds on wfctl's existing BLOCKER reading.
   3. The agent never answers an item, edits `plan.md` to make one moot, or runs `wfctl step sign-off` to clear the BLOCKER. Auto-approve doesn't change this. Section 1's stop row matches once such items are the only open BLOCKERs and no undecided MAJOR is open, so the run stops and tells the user which items wait on the maintainer, instead of repeating an empty revise run until the stall count stops it (PR-055).
   4. When the maintainer answers, whichever session hears it records the answer under the item, with who gave it and where, such as the conversation or an issue comment. The next review reads the answer.
7. **Section 8, hand back, the continuation.** After the scan file is written in the review mode, if the report has no open BLOCKER and an undecided MAJOR, run section 3 for the MAJORs in this session before handing back. If the report has an open BLOCKER, hand back as today, and the revise row takes the BLOCKERs and MAJORs together (FR-002, FR-003).
8. **Section 8, the disposition table at every hand-back.** Every review-mode or revise-mode hand-back that leaves an open BLOCKER or MAJOR lists each one with its disposition. The cap needs no trigger of its own: wfctl counts plan reviews under the grant and turns auto-approve off at `REVIEW_CAP = 3` while the pass is outstanding (`wfctl/cli.py` `_apply_review_cap`), so the hand-back of the third review is the table the user reads at the cap. The hold is wfctl's and stays as it is, and it covers an open BLOCKER. Item 6 and the rubric's BLOCKER tests in `§Design 3.5` turn a material security finding and a maintainer decision into one (FR-013, PR-018).
9. **Section 6, after an in-place review.** When no subagent could start and this session ran the plan review itself, the run loaded the skill, so the continuation doesn't run (`plan-review-boundaries`). Section 6 gains one sentence: the run hands back with the disposition table from item 8, and the next `/plan-review` resolves the undecided MAJORs, since item 1 selects the revise row for a `done` pass with an undecided MAJOR. `§Design 7` sends the pipeline to that run before tasks (PR-019, PR-053, O28).
10. **Section 4, what this pipeline names.** The list of names the command supplies to the method gains three items: the plan's "Open for the maintainer" section is where the plan reserves a decision for the maintainer, `## Complexity Tracking` is the plan's table of justified complexity, and the materiality test is step 2 of `resolving-engineering-findings` (PR-054).

### 5. `wfctl/agents/skills/plan-review/references/open-source-notes.md`

Add one paragraph for each technique of the #1040 evaluation tied to findings 7, 8, and 10, which are its rows 16, 17, 19, 21, 22, 23, 25, and 27. Each paragraph says whether this change adopts, adapts, or rejects the technique, and why. They go in a new `## Convergence (#1039)` section at the end, matching the file's existing section style (FR-016, PR-024).

### 6. `tests/test_plan_review_skill.py`

New text-contract tests, as `test-plan.md` lists them under `Cases` with `new:`. Each reads the shipped file and asserts the sentence or table row the obligation names. The reused cases named there run unchanged. `test-plan.md` is the list, so this section doesn't repeat case IDs that would drift from it (PR-022).

### 7. `wfctl/agents/commands/speckit.tasks.md`

Before generating tasks, the command reads `FEATURE_DIR/plan-review.md` and the handoff's `## In Flight` lines. If an open MAJOR there has no counting `deferred` or `rejected` line, the command runs `/plan-review` first and generates no tasks. Everything it reads is on disk, so the step works the same after a restart or a context compaction. It's prose, not a wfctl check, which is the interim gap the maintainer accepted for E2 until #1159 (PR-053).

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1039-plan-review-convergence/
├── design.md
├── spec.md
├── plan.md              # this file
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── report-and-handoff.md
├── test-plan.md
├── checklists/requirements.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/agents/commands/plan-review.md
wfctl/agents/commands/speckit.tasks.md
wfctl/agents/skills/plan-review/SKILL.md
wfctl/agents/skills/plan-review/references/report-format.md
wfctl/agents/skills/plan-review/references/review-rubric.md
wfctl/agents/skills/plan-review/references/open-source-notes.md
tests/test_plan_review_skill.py
changes/1039.change.md
```

**Structure Decision**: Everything sits in the existing plan-review command and skill. No new module, skill, or reference file.

## Complexity Tracking

| Item | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records | The repository has no constitution | Borrowing another project's constitution would give false gates |
| The `deferred` handoff form | #1174 has only `rejected` and `stands`, and a deferral is neither | Reusing `rejected` would hide whether a finding holds |
| The review run continues into the revise steps | The pipeline sends a plan with no open BLOCKER straight to tasks | Widening only the revise row never reaches a MAJOR with no BLOCKER beside it (record `1039-plan-majors-resolved-in-review-run`) |

## Open for the maintainer

1. **The in-place fallback (PR-019, E3).** When the host can't start a subagent, the continuation doesn't run after an in-place review, and `plan-review-boundaries` stays as it is (`§Design 4.9`). Settled as an engineering decision, not a maintainer answer. The maintainer said in the conversation on 2026-12-14 that the agent decides this if it's consistent with the accepted requirements and records. It is, since it keeps the reviewer and the fixer in separate contexts, as `plan-review-boundaries` requires. The undecided MAJORs it leaves behind are PR-053.
2. **E1 in `test-plan.md`.** An open MAJOR that cites only `test-plan.md` goes to `/test-planning` with its ID (`§Design 4.3`). Settled as an engineering decision, not a maintainer answer, on the same grant as item 1. It reuses the rule #1174 already applies to a BLOCKER's test-plan half, so it changes no accepted decision.
3. **E2 in `test-plan.md`.** The risk that a run skips the continuation and leaves a `done` pass with an undecided MAJOR that nothing deterministic reports until #1159's finding record exists. The finding stays in `plan-review.md` either way. Answered: the maintainer, in the conversation on 2026-12-14, accepted the risk until #1159 delivers the finding record. The acceptance doesn't allow leaving a MAJOR unresolved. Every MAJOR is resolved or escalated from the persisted report before tasks, existing approval requirements stay, and the behavior has to survive a restart and a context compaction. `§Design 4.1` and `§Design 7` carry that out. O23 records the accepted risk.
4. **The #1039 work package asking for a disposition at every priority (TR-033).** The maintainer edited the #1039 body at 2026-12-14T16:04:52Z to add it, after the test plan's `Inputs` row for the issue was recorded. Answered: the maintainer, in the conversation on 2026-12-14, kept this branch to BLOCKER and MAJOR findings and moved MINOR dispositions to #1184, pending #1038 ([#1039 comment](https://github.com/aamarin/wfctl/issues/1039#issuecomment-7706987439)). MINOR findings are still recorded in each report, with no new resolution or review obligation, so FR-015 and O24 stay as written. #1184 extends #1159's finding record without changing its format. The #1039 body now splits the work package the same way. The test plan's `Inputs` row still names the earlier body, since refreshing it would change the planned part and repeat the testing review, which the maintainer ruled out for this round.

## Limitations

1. **The agent can still run `wfctl step sign-off`.** No `ask` rule covers it, so the rule in `§Design 4.6` against clearing a maintainer decision is prose. Making the command wait for a person is #100's waiver-authority question.
2. **A recorded answer is text the agent writes.** The next review checks that an answer names who gave it and where, the same trust #1174 gives a `stands` line. An answer pointing at an issue comment can be checked, and one pointing at the conversation can't.
3. **Session continuity.** The hold relies on the report and `plan.md` on disk, and the handoff only points to them. Restart and resume behavior beyond that, and merge enforcement, are #682, #434, and #684.
4. **Measurement.** `wfctl measure` attributes all work after the first review to review or correction, so it can't separate the reassessment and redesign from ordinary fixes (#1180).
5. **A rejected MAJOR's check isn't pushed.** It stays in the handoff line in the state dir. Someone reading `plan-review.md` on `specs-trunk` later sees an open MAJOR with no reason beside it. #1159's finding record closes this.
6. **Nothing deterministic stops tasks on an undecided MAJOR.** `§Design 7` is an instruction the agent follows, and wfctl still reads the pass `done`. The maintainer accepted this gap until #1159 ("Open for the maintainer" item 3).

## Ownership with #696

Both branches edit `report-format.md` and the command. This branch adds only the `Repeats` field and the revise, continuation, and cap rules, and leaves the skill's step 3 re-review scope to #696, apart from the one `Assumption Challenge` sentence. The branch that merges second rebases. If the #696 split gives that sentence to #696, O9's half moves with it.

## Reassessment

The maintainer approved both redesigns in the conversation on 2026-12-14, with the refinements in `spec.md §Clarifications`. The review count doesn't restart, so the review after this one is round 4.

Round 3 left six MAJORs open, and four of them come from round 2's own fixes. No finding carries a `Repeats` link, since the reviewer uses that field only once this feature ships it, so the families below were grouped by hand from `plan-review.md`. Both families have more than two `fixed` findings, so this plan's own rule asks for a reassessment before a third fix.

### PR-021: A fix lands in one planning file, and the files that restate the rule drift

1. **Outcome and what binds it.** The spec, design, plan, data model, contract, and test plan agree on every rule an implementer builds from. Nothing binds where each rule is written down.
2. **Failure mechanism.** The repeat-counting rule is written in five files, and each fix edited one of them. `spec.md` still says "chain" 7 times, `design.md` 4, `research.md` 3, and `plan.md` 3, while `plan.md §Design 1.1` now defines a family instead. The command's revise mode edits only `plan.md` (section 3 step 3), so a revise run can't keep the others in line.
3. **Earlier corrections and their shared assumption.** PR-021, PR-022, PR-024, and the plan halves of PR-014 and PR-026 were fixed, and PR-038 and the spec half of PR-019 are open. Each fix assumed the rule lived in the file it edited. The grep counts above are the check, and they show the rule lives in five files.
4. **Alternatives.**
   1. Continue: edit `spec.md` and `design.md` to say family. This closes PR-038, and the next fix to that rule drifts the same way.
   2. Redesign: `spec.md` states only the outcome, which is that the third instance of one defect family triggers a reassessment. `report-format.md`, the shipped file, is the one definition of the `Repeats` field and how the family is counted. `plan.md`, `data-model.md`, and the contract point to that definition instead of restating it. We chose this because the next change to the counting rule then edits one file.
5. **Verification affected.** O8 to O10 cite `report-format.md` as their source. C10 is unchanged.

Choice: **redesign**. No boundary moves, and no accepted record changes.

### PR-001: The design promises to reach a person who isn't in the session, and nothing carries it there

1. **Outcome and what binds it.** Every open MAJOR gets a disposition before tasks, and a material or security finding never goes on unseen (FR-001, FR-013). The binding constraints are the shared method (a security finding is applied or taken to the maintainer), `plan-review-boundaries`, `plan-edit-requires-new-review`'s two report lines, no new gate (#100), and #1159 owning the durable finding record.
2. **Failure mechanism.** The design makes two promises that need a channel across sessions. The first is that under auto-approve the user reads each disposition in the PR body. The second is that a security MAJOR, or an `escalate` choice, holds the pipeline until a person answers. Neither channel exists until #1159's record does. Each fix borrowed the nearest mechanism, and the next review found that it didn't fit. `wfctl report-block` records a host refusal and the agent can lift it (PR-039). `opening-a-change` reads no handoff line (PR-040). E2 and the interim E1 rule were called settled before anyone ruled on them (PR-042, PR-032).
3. **Earlier corrections and their shared assumption.** PR-001, PR-003, PR-017, PR-027, and PR-031 were fixed. Each one assumed that session state, meaning the handoff and a stop, can stand in for a durable record and a hold. This session is the check. The pass reads `done` with six MAJORs open, and the auto-continue hook sent the agent back to `/speckit.tasks` three times. If a stop held the pipeline, the hook would have let it through.
4. **Alternatives.**
   1. Continue: replace `report-block` with a new hold, and add a step to `opening-a-change` that reads the handoff. Both add a dependency on session state, which is the job #1159's record exists for, and lens 8 run on this plan finds no requirement for either beyond what the spec added itself.
   2. Redesign, reusing what already holds:
      1. A security weakness the plan leaves open becomes a BLOCKER test in the rubric. wfctl's existing BLOCKER hold then covers it, and `report-block` leaves the plan.
      2. An `escalate` choice is written into `## Reassessment`, which edits `plan.md`. The next review reads a decision the plan can't make on its own and grades it BLOCKER under the rubric's third BLOCKER test, so the existing hold applies again.
      3. The PR body stops being where the dispositions reach the user. A deferred MAJOR is a filed issue, a reassessment sits in `plan.md` on `specs-trunk`, and a rejected MAJOR stays a handoff line. Reaching the PR body waits for #1159.
      4. E1 reuses #1174's rule: an open MAJOR that cites only `test-plan.md` goes to `/test-planning` with its ID, the same as a BLOCKER's test-plan half.
   3. Escalate everything to the maintainer. We didn't choose this, since the redesign keeps every promise the spec has to keep and drops only the two channels this branch can't build.

   We chose the redesign because it closes PR-039, PR-040, and PR-032 with no new mechanism, and wfctl reads nothing new.
5. **Verification affected.**
   1. O12 and C13 drop `report-block` and test the new rubric BLOCKER test instead.
   2. O22 and C21 test the filed issue and `## Reassessment` instead of the PR body.
   3. O27 and C27 drop the `report-block` grant.
   4. A new obligation covers the escalate path: writing the reassessment makes the pass stale, and the next review grades the open decision BLOCKER.
   5. E1 is answered, with an obligation reusing `test_the_refinement_gets_the_ids_of_the_test_plan_blockers`.
   6. E2 stays with the maintainer, and its wording in "Open for the maintainer" changes per PR-042.

After round 4: PR-053 and PR-058 are two more findings in this family. The reassessment's item 3 didn't trace the in-place fallback or a rejected MAJOR's check, and both rely on session state the same way. The choice stays redesign. PR-053 reuses the revise row and the tasks command, which read the report on disk, and PR-058 is named under `§Limitations` until #1159. Neither adds a mechanism.

Choice: **redesign**. This changes what the user sees under auto-approve (spec US1 AS5, US2 AS4, `design.md §Design levels` 1, and item 1 of the `1039-plan-majors-resolved-in-review-run` Decision), and it adds two BLOCKER tests to the rubric. As approved, a security finding is a BLOCKER only when it's material and unresolved (`§Design 3.5`), and an escalation is recorded in "Open for the maintainer" rather than reaching the next review on its own (`§Design 4.6`).

### Findings outside both families

PR-033 (resolve skill paths against `wfctl/agents/skills/`) and PR-041 (name the revise-row clause, and stop only when `plan.md` is unchanged) are gaps in an approach that stays, so they're fixed as written. PR-019 takes the plan's proposal, where the continuation doesn't run after an in-place review, and `spec.md §Edge Cases` changes to match. The MINORs PR-034 to PR-037 are test-plan cross-references, and the redesign above removes or rewrites most of the rows they cite.

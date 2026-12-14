# Feature Specification: Plan review converges on a sufficient plan

**Feature Branch**: `1039-plan-review-convergence`  
**Created**: 2026-12-14  
**Status**: Draft  
**Input**: User description: "#1039 plan-review convergence, from the committed design.md and its two records"

Plan review stops once the plan is good enough for the current objective and no blocking finding is left. The planning agent decides what happens to every open BLOCKER and MAJOR finding, using the shared method in `resolving-engineering-findings`. When one kind of defect keeps coming back, the agent questions the approach before patching it a third time.

Today, three gaps keep that from happening:

1. An open MAJOR finding passes to tasks with no decision (gap 3 of the #1040 evaluation), because the verdict reads only open BLOCKERs and the revise mode fixes only BLOCKERs.
2. A repeated defect family gets patched one instance at a time. #622 ran 12 reviews, and runs 2 - 10 each patched one more way of writing a `gh` command that got past a text-matching check.
3. Nothing makes the plan justify its complexity, since rubric lens 8 is optional and files what it finds as an `Enhancement Suggestion`.

## Clarifications

### Session 2026-12-14

- Q: What handoff line does a deferred MAJOR get, since #1174 defines only `rejected` and `stands`? → A: `deferred: plan review <feature> <ID> "<title>" to #<n>`, mirroring #1174's form with the follow-up issue in place of the check.
- Q: At which `plan.md` identity does a MAJOR's handoff line count? → A: A `rejected` line counts only at the identity it names, as #1174 rules for a rejected BLOCKER, so the agent checks it again after any edit. A `deferred` line counts at any identity, since the follow-up issue tracks it.
- Q: With auto-approve off, does the user approve the reassessment's choice before the agent acts on it? → A: Yes. The agent shows the choice in the same table as the MAJOR dispositions and waits for the user's answer.

### Session 2026-12-14, after plan review round 3

The maintainer approved the redesign in `plan.md §Reassessment`, in the conversation, with these refinements:

- Q: Where is the repeat-counting rule written? → A: Once, in `references/report-format.md`. The spec states the outcome, and the plan, design, and test plan point to that definition.
- Q: What holds the pipeline on a finding only a person decides? → A: The existing BLOCKER mechanism, with no new hold. Not every security finding is a BLOCKER, but a material unresolved security concern and a decision reserved for the maintainer are. The hold has to outlast context compaction, a session restart, an interruption, and an unattended run, and auto-approve doesn't let the agent waive either.
- Q: Does the PR body list the dispositions? → A: Not until #1159's finding record exists. Until then, the dispositions stay traceable in existing artifacts.
- Q: Does the redesign reset the review count? → A: No. The fourth review counts as the fourth.

### Session 2026-12-14, after plan review round 4

- Q: Does the maintainer accept that nothing deterministic reports an undecided MAJOR until #1159 (E2)? → A: Yes, in the conversation, until #1159 delivers the finding record. This doesn't allow leaving a MAJOR unresolved. The agent reads the persisted report, resolves or escalates every MAJOR before tasks, keeps the existing approval requirements, and the behavior has to survive a restart and a context compaction.
- Q: Who decides an engineering choice that fits the accepted requirements and records? → A: The agent, by its own judgment, and the artifacts don't attribute it to the maintainer. Two such choices are recorded this way: an open MAJOR that cites only `test-plan.md` goes to `/test-planning` with its ID, as #1174 does for a BLOCKER's test-plan half (E1), and the continuation doesn't run after an in-place review (E3).

## User Scenarios & Testing _(mandatory)_

The actors are the planning agent, which runs `/plan-review` and owns every `plan.md` edit, the agent reviewer, a fresh-context subagent that writes the report and edits nothing, and the user, who approves dispositions when auto-approve is off, reads them in the report, the filed issues, and `plan.md` when it's on, and answers every decision reserved for the maintainer in either mode.

### User Story 1 - Every open MAJOR gets a disposition before tasks (Priority: P1)

After a review, the planning agent takes each open BLOCKER and MAJOR through `resolving-engineering-findings`. A material finding is fixed in `plan.md`, or the agent asks the user. A nonmaterial one is deferred to a follow-up issue or rejected with the check that settled it. If no BLOCKER is open, the `/plan-review` review run goes on into the revise steps for the MAJORs itself, since the pipeline would otherwise send the plan straight to tasks.

**Why this priority**: This closes the gap that lets a MAJOR nobody read look the same as a MAJOR the agent chose not to fix. It's finding 7 of the #1040 evaluation, and the other stories build on its disposition step.

**Independent Test**: Run `/plan-review` on a plan whose report holds one open MAJOR and no BLOCKER, and check that the run ends with that MAJOR fixed, deferred with an issue, rejected with a check, or put to the user.

**Acceptance Scenarios**:

1. **Given** a report with no open BLOCKER and one open MAJOR, **When** the review run finishes writing the scan file, **Then** the planning agent runs the revise steps for that MAJOR in the same run.
2. **Given** the agent fixed a MAJOR in `plan.md`, **When** `wfctl status` reads the pass, **Then** the pass reads stale, and the next review counts toward the cap of 3.
3. **Given** the agent deferred or rejected every open MAJOR, **When** `wfctl status` reads the pass, **Then** `plan.md` is unchanged, the pass reads done, and the plan goes to tasks with no extra round.
4. **Given** a report with an open BLOCKER and an open MAJOR, **When** the review run ends, **Then** it hands back as it does today, and the revise row resolves the BLOCKER and the MAJOR together.
5. **Given** a deferred or rejected MAJOR, **When** the agent writes the handoff, **Then** `## In Flight` carries one `deferred` or `rejected` line for it, and a deferred one is also a filed follow-up issue.
6. **Given** a `rejected` MAJOR line at an older `plan.md` identity, **When** the next run reads the handoff, **Then** the line doesn't count, and the agent checks the finding again.

---

### User Story 2 - The user approves MAJOR dispositions when auto-approve is off (Priority: P1)

If auto-approve is off, the agent shows the user a table with each open MAJOR, the disposition it proposes, and the reason or check behind it. It applies none of them until the user answers. The user can accept a row, change it, or say a finding stands. If auto-approve is on, the agent sets each disposition itself. The user reads them in places that outlast the session: a deferred MAJOR is a filed follow-up issue, every finding stays in `plan-review.md` under its ID, and a reassessment is a section of `plan.md`, both of which `wfctl store specs` keeps on `specs-trunk`. The PR body carries them once #1159's finding record exists.

**Why this priority**: The maintainer asked for this split on 2026-12-14. Without it, an attended run would make decisions the user expects to make.

**Independent Test**: With auto-approve off, run the review on a plan with one open MAJOR, and check that the agent shows the table and edits nothing before the user answers.

**Acceptance Scenarios**:

1. **Given** `auto_approve` is false in `wfctl status --json`, **When** a MAJOR is open after a review, **Then** the agent shows the table and waits before it edits `plan.md`, files an issue, or writes a handoff line.
2. **Given** the user changes a row from `defer` to `fix`, **When** the agent acts, **Then** it fixes that finding and leaves the other rows as accepted.
3. **Given** the `auto_approve` key is absent or the command fails, **When** the agent reads the mode, **Then** it treats auto-approve as off, the same way brainstorm does.
4. **Given** `auto_approve` is true, **When** a MAJOR is open, **Then** the agent sets the disposition without asking and records it as a handoff line, a filed issue, or a `## Reassessment` section.

---

### User Story 3 - A repeated defect family triggers a reassessment by its third instance (Priority: P2)

The agent reviewer marks a new finding `Repeats PR-NNN` when it's the same kind of defect as an earlier finding that a revision fixed. The links group findings into a defect family, and the family's count of `fixed` findings is the number of earlier corrections. `references/report-format.md` is the one definition of the field and of how a family is counted, and `plan.md §Design 1.1` gives its text. When the count reaches two, the agent writes the shared method's reassessment into a `## Reassessment` section of `plan.md` before the third fix, and chooses to continue, redesign, or escalate. A redesign that moves a boundary or changes an accepted record goes back through `design-levels`.

**Why this priority**: This targets the #622 pattern of 12 reviews. It depends on Story 1's disposition step, and the count comes from the report because plan edits are never commits, so `wfctl corrections` counts nothing for a plan.

**Independent Test**: Give the reviewer an earlier report holding two fixed findings of one family, and a plan with a third instance. Check that the new finding carries `Repeats`, and that the agent writes `## Reassessment` before it edits the plan for the fix.

**Acceptance Scenarios**:

1. **Given** an earlier report with `PR-002` fixed and a new instance of the same defect, **When** the reviewer writes the new finding, **Then** the finding carries `Repeats PR-002`.
2. **Given** a new finding whose family holds two fixed findings, **When** the agent would fix it, **Then** it first writes `## Reassessment` into `plan.md`, with the five answers from `resolving-engineering-findings/references/reassessment.md` and its choice.
3. **Given** a review that carries an earlier report's findings, with three fixed findings in one family and no `## Reassessment` subsection for it, **When** the reviewer reads the plan, **Then** it files a MAJOR `Assumption Challenge` finding.
4. **Given** the reassessment chooses a redesign that moves a boundary, **When** the agent acts, **Then** it returns to `design-levels` rather than patching `plan.md`.

---

### User Story 4 - Every plan justifies what it adds beyond the simplest approach (Priority: P2)

Lens 8 runs on every review. It asks for the simplest approach that meets the requirements first. An addition beyond that approach has to point to a requirement, a known future need the repository has written down, or a cost that grows later. An addition that points to none of those is a MAJOR `Scope Expansion` finding.

**Why this priority**: This is finding 8 of the #1040 evaluation. It stands alone, since it changes only the rubric.

**Independent Test**: Review a plan that adds an extension point with no caller and no written future need, and check that the report holds a MAJOR `Scope Expansion` finding naming it.

**Acceptance Scenarios**:

1. **Given** any plan, **When** the reviewer writes the report, **Then** lens 8 appears among the lenses applied.
2. **Given** a plan addition that cites a requirement in `spec.md`, **When** lens 8 reads it, **Then** no finding is filed for it.
3. **Given** a plan addition that cites nothing, **When** lens 8 reads it, **Then** the reviewer files a MAJOR `Scope Expansion` finding, not an `Enhancement Suggestion`.

---

### User Story 5 - At the cap, the user sees every open BLOCKER and MAJOR with its disposition (Priority: P3)

When the review reaches the cap of 3 runs, the agent reports a table of every open BLOCKER and MAJOR with its disposition. Reaching the cap means asking why the review didn't converge. It doesn't let the plan go on with an open BLOCKER or an unfixed security finding, and today's cap check already stops auto-approve there.

**Why this priority**: It's finding 10 of the #1040 evaluation, and it changes only what the cap reports.

**Independent Test**: Reach the cap with one open BLOCKER and one deferred MAJOR, and check that the agent shows both rows with their dispositions and doesn't advance the pipeline.

**Acceptance Scenarios**:

1. **Given** the third run leaves a BLOCKER open, **When** the agent reports, **Then** the table lists every open BLOCKER and MAJOR with its disposition, and the pipeline holds as it does today.
2. **Given** the third run leaves only deferred or rejected MAJORs, **When** the agent reports, **Then** the table lists each one with its reason.

---

### Edge Cases

- If the host can't start a subagent, the planning session reviews its own plan, as today. That run loaded the skill, so it doesn't go on into the revise steps (`plan-review-boundaries`). It hands back with the disposition table. The next `/plan-review` resolves the undecided MAJORs in a fresh session, and `/speckit.tasks` runs that review first when the report still has an undecided MAJOR.
- If a MAJOR is a security finding, the agent fixes it in the same round or puts it to the user, and never defers or rejects it alone. Not every security finding is a BLOCKER. A material security weakness the plan leaves unresolved is one, so wfctl's existing BLOCKER hold covers it.
- If a finding, a reassessment's `escalate` choice, or any other decision needs the maintainer, and the maintainer hasn't answered, the agent records it in the plan's "Open for the maintainer" section and doesn't answer it. The next review grades each unanswered item there a BLOCKER, so the pipeline holds until the plan records the maintainer's answer and where they gave it. Auto-approve doesn't change this.
- If the reviewer links `Repeats` to an ID that isn't in the earlier report, the link adds nothing to the family's count, and the agent says which link dangles in the report it gives the user.
- If a MAJOR fix also resolves a BLOCKER, the next review marks both `fixed`, and no handoff line is written for either.
- If the user answers the table with "the finding stands" for a MAJOR, the agent treats it as material and fixes it or asks how.
- MINOR findings get no disposition step, as the maintainer decided on #1039.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The planning agent MUST give every open BLOCKER and MAJOR finding a disposition through `resolving-engineering-findings` before the plan goes to tasks.
- **FR-002**: If no BLOCKER is open and a MAJOR is open, the `/plan-review` review run MUST continue into the revise steps for the MAJORs in the planning session, after the scan file is written.
- **FR-003**: If a BLOCKER is open, the review run MUST hand back as it does today, and the revise row MUST resolve the BLOCKERs and MAJORs together.
- **FR-004**: The agent MUST read the approval mode from `auto_approve` in `wfctl status --json`, and treat an absent key or a failed command as off.
- **FR-005**: If auto-approve is off, the agent MUST show the user a table of each open MAJOR, its proposed disposition, and the reason or check behind it, and MUST take no action on any row until the user answers.
- **FR-006**: The agent MUST write each deferred or rejected MAJOR as one `## In Flight` handoff line. A rejected one uses #1174's `rejected` form, and a deferred one reads `deferred: plan review <feature> <ID> "<title>" to #<n>`. A rejected MAJOR MUST NOT hold the pass.
- **FR-006a**: A `rejected` MAJOR line MUST count only at the `plan.md` identity it names, so the agent checks the finding again after any edit. A `deferred` line MUST count at any identity.
- **FR-007**: A deferred MAJOR MUST be filed as a follow-up issue through `writing-an-issue`, and a rejected MAJOR MUST name the check that settled it.
- **FR-008**: The report format MUST add an optional `Repeats` field to a finding, naming one earlier finding ID of the same defect family.
- **FR-009**: The reviewer MUST mark a new finding `Repeats PR-NNN` when it's the same kind of defect as an earlier finding that a revision fixed.
- **FR-010**: Before fixing a finding whose `Repeats` family holds two `fixed` findings, counted as `references/report-format.md` defines it, the agent MUST write a `## Reassessment` section into `plan.md`, with the five answers from `references/reassessment.md` and a choice of continue, redesign, or escalate. If auto-approve is off, the agent MUST show the choice in the table FR-005 describes and wait for the user's answer before acting on it.
- **FR-011**: In any review that carries an earlier report's findings, the reviewer MUST file a MAJOR `Assumption Challenge` finding for a family with three `fixed` findings and no `## Reassessment` subsection for it in `plan.md`.
- **FR-012**: Lens 8 MUST run on every review. It MUST file an addition that cites no requirement, written future need, or growing cost as a MAJOR `Scope Expansion` finding.
- **FR-013**: Every review or revise hand-back that leaves an open BLOCKER or MAJOR MUST list each one with its disposition, so the third review's hand-back is the report at the cap. The agent MUST NOT let the plan advance with an open BLOCKER, a material unresolved security finding, or an unanswered maintainer decision, and FR-017 and FR-018 make each of those an open BLOCKER.
- **FR-017**: A decision put to the maintainer MUST be recorded in the plan's "Open for the maintainer" section until the maintainer answers. The reviewer MUST grade each unanswered item there a BLOCKER. The agent MUST NOT answer such an item, edit the plan to make it moot, or sign off the plan to clear it, whatever the approval mode. An answer MUST name who gave it and where.
- **FR-018**: The rubric MUST grade a material security weakness the plan leaves unresolved as a BLOCKER. A security finding that isn't material keeps the priority the rubric's other tests give it.
- **FR-019**: An open MAJOR that cites `test-plan.md` and not `plan.md` MUST go to `/test-planning` with its ID, as #1174 does for a BLOCKER's test-plan half.
- **FR-014**: The two exact report lines wfctl reads, the plan identity and the BLOCKER count, MUST NOT change.
- **FR-015**: MINOR findings, the cap of 3, reviewer counts, models, and sign-off MUST stay as they are.
- **FR-016**: The source notes MUST record which #1040 techniques this change adopts, adapts, or rejects, and why.

## Key Entities _(include if feature involves data)_

- **Finding**: One issue a reviewer raises, with an ID such as `PR-004` that stays the same across re-reviews. It carries a priority, a category, a status of `open` or `fixed`, and now an optional `Repeats` link.
- **Repeats family**: The findings `Repeats` links group together. `references/report-format.md` defines which findings belong and how its `fixed` findings are counted.
- **Maintainer decision**: An item in the plan's "Open for the maintainer" section. It stays a BLOCKER until the plan records the maintainer's answer and where they gave it.
- **Disposition**: What the agent decides for a finding: fix, ask, defer with an issue, or reject with a check. Until #1159's finding record exists, a deferred or rejected one is a handoff line, a deferred one is also a filed issue, and the finding itself stays in `plan-review.md` under its ID.
- **Reassessment**: A `## Reassessment` section in `plan.md` with the shared method's five answers and a choice. The next reviewer reads it.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: No plan reaches tasks with an open MAJOR that has no recorded disposition. In every plan review run after this change, each open MAJOR is fixed by the next report, has a `deferred` or `rejected` handoff line, or was put to the user.
- **SC-002**: In a replay of #622, the agent writes a reassessment by the third instance of the `gh` command family, not the tenth.
- **SC-003**: Every review report lists lens 8 as applied, and an unjustified addition is filed as MAJOR in 100% of the cases #1038 samples.
- **SC-004**: With auto-approve off, the agent takes no action on a MAJOR before the user answers in 100% of attended runs.
- **SC-005**: `wfctl measure` records the review count per branch, so #1038 can compare rounds before and after this change.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, including the tests that hold the report format and the plan-review command together, updated for the `Repeats` field, the MAJOR disposition steps, and the cap table.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl install-skills`, then run `/plan-review` on a fixture plan with an open MAJOR, once with auto-approve on and once off, to exercise the changed command and skill.
- `uv run wfctl doctor` and `uv run wfctl check config`.
- `towncrier` release note for #1039, checked by the `release-note` job.

## Assumptions

- Pre-specify design context loaded from `specs/1039-plan-review-convergence/design.md`, and its two level-3 records, `1039-plan-majors-resolved-in-review-run` and `1039-plan-repeats-counted-from-report`.
- The planning session can run the revise steps after the fresh-context reviewer in the same `/plan-review` run, since section 6 of the command starts the reviewer as a subagent and writes the scan file afterwards.
- Fixing MAJORs can add rounds. Whether the repeat rule saves more rounds than MAJOR fixes cost is unknown, and #1038 owns that comparison.
- The reviewer can tell when a finding repeats an earlier one's family, since it reads the earlier report on every re-review.
- Implementation waits on three things: the maintainer accepting the design, #1174 merging, and the #696 split being settled. Auto-approve doesn't replace the maintainer's acceptance.

## Out of scope

- The `inconclusive` verdict, the `Context` line, and `Claims not verified` (#100).
- A per-finding acceptance record and the durable finding record (#1159).
- What a later round reads and the context it reuses (#696).
- Review depth by risk (#873), the adversarial question slot (#1041), and the second model (#1038).
- MINOR dispositions, and a fourth round.
- Listing dispositions in the PR body, until #1159's finding record exists.
- Making `wfctl step sign-off` wait for a person's approval. FR-017 forbids the agent from using it on a maintainer decision, and enforcing that is #100's waiver-authority question.
- Session continuity and merge enforcement beyond what the spec folder already keeps (#682, #434, #684).
- The existing conflict where the pushed plan-review report names security findings. It predates this branch and needs an owner.

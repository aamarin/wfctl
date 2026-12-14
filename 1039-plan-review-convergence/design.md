# Plan review converges on a sufficient plan

Contexts: design-method

## Status

This is a proposal, and the maintainer accepts or changes it before any implementation starts. #1039 says the maintainer accepts the consolidated approach before implementation changes are authorized, and auto-approve doesn't replace that. Auto-approve is on, so the brainstorm answered its own questions from the tracker and the code. Each answer below names its basis.

After plan review round 3, the maintainer approved the redesign in `plan.md §Reassessment`, with the refinements in `spec.md §Clarifications`. That approval covers the redesign, and the design as a whole still waits on acceptance before implementation.

## Problem statement

Plan review stops once the plan is good enough for the current objective and no blocking issue is left. The planning agent decides what happens to each material finding, using the shared method in `resolving-engineering-findings`. When one kind of defect keeps coming back, the agent questions the approach before patching it again.

Today, three things keep this from happening:

1. **An open MAJOR finding passes to tasks with no decision.** The verdict reads only open BLOCKER findings, and the revise mode fixes only BLOCKERs. A MAJOR the agent chose not to fix and a MAJOR nobody read look the same in the report (gap 3 of the #1040 evaluation, which its finding 7 addresses).
2. **A repeated defect family gets patched one instance at a time.** #622 ran 12 reviews. Runs 2 - 10 each found another way of writing a `gh` command that got past a text-matching check, and each revision patched that one instance. The first run had already found the right problem, and the method gave the agent no way to question the approach (the #1040 evaluation's second cause of later-round findings).
3. **Nothing makes the plan justify its complexity.** Rubric lens 8 asks whether a smaller design would do, but it isn't a required lens. It files what it finds as an `Enhancement Suggestion`, so the plan never has to answer it (finding 8).

The shared method doesn't close these gaps on its own. #1174 applies its checking, materiality, and disposition steps to open BLOCKER findings in the revise mode, but says its commit trailers don't apply. That means the rule "reassess after the second correction of one rule" has nothing to count for a plan, since plan edits are never commits. `wfctl corrections` would count zero, and the shared method says an absent count must not be read as zero.

## Recommended direction

Plan review keeps one fresh-context reviewer, the BLOCKER, MAJOR, and MINOR scale, the cap of 3, and today's sign-off. The change sits in five places, and none of them is a new step, a new gate, or new stored state:

1. **Every open MAJOR gets a disposition before the plan goes to tasks.** The planning agent takes each open BLOCKER and MAJOR through `resolving-engineering-findings`, as #1174 already does for BLOCKERs. A material finding is applied, or the agent asks the maintainer. A nonmaterial one is deferred to a follow-up issue or rejected with the check that settled it. With auto-approve off, the agent proposes each disposition and waits for the user's answer before acting.
2. **The reviewer links a repeat to its family, and the agent reassesses at the third instance.** The reviewer marks a new finding `Repeats PR-004` when it's the same kind of defect as an earlier finding that a revision fixed. Before the agent fixes a finding whose family already holds two fixed findings, it writes the shared method's reassessment into `plan.md`. It chooses to continue, redesign, or escalate. `references/report-format.md` defines the family and its count.
3. **Lens 8 runs on every review and asks for the simplest approach first.** An addition beyond that approach has to point to a requirement, a known future need the repository has written down, or a cost that grows later. One that points to none of those is a MAJOR `Scope Expansion` finding.
4. **At the cap, every open BLOCKER and MAJOR is listed with its disposition.** The agent reports the table to the person. Reaching the cap means asking why the review didn't converge. It doesn't let the plan go on with an open BLOCKER or an unfixed security finding, and today's cap check already stops auto-approve there.
5. **A decision only a person can make holds the pipeline as a BLOCKER.** A material unresolved security weakness is a BLOCKER in the rubric. A decision put to the maintainer, such as an `escalate` choice, goes in the plan's "Open for the maintainer" section, and the reviewer grades each unanswered item there a BLOCKER. Both reuse wfctl's existing hold, which reads the report on disk, so the hold outlasts compaction, a restart, and an unattended run.

MINOR findings don't change. The maintainer decided on #1039 that nothing changes for MINOR findings until #1038 samples whether their dispositions are worth the cost.

### How the MAJOR resolution runs

Today the pipeline sends a plan with no open BLOCKER straight to tasks, so a revise mode that waited for the pipeline would never see a MAJOR. Instead, the `/plan-review` review run does the resolution itself, after its reviewer has written the report and the scan file:

1. If a BLOCKER is open, the run hands back as it does today. The revise row then resolves the BLOCKERs and the MAJORs together.
2. If no BLOCKER is open and a MAJOR is open, the run goes on into the revise steps for the MAJORs, in the planning session, not the reviewer's.
3. If the agent applied any fix, `plan.md` changed, so the pass reads stale and the next run reviews it. That run counts toward the cap.
4. If the agent deferred or rejected every MAJOR, `plan.md` is unchanged, the pass reads done, and the plan goes to tasks with no extra round.

Who approves each disposition depends on the approval mode:

1. If auto-approve is on, the agent sets each disposition itself. The user reads them in the filed follow-up issues, in `plan-review.md`, and in `plan.md`'s `## Reassessment`, which `wfctl store specs` keeps on `specs-trunk`. The PR body lists them once #1159's finding record exists.
2. If auto-approve is off, the agent shows the user a table with each open MAJOR, the disposition it proposes, and the reason or check behind it. It applies none of them until the user answers, and the user can accept a row, change it, or say a finding stands.

Auto-approve never lets the agent waive a material finding or make a decision reserved for the maintainer. Those go to "Open for the maintainer" and hold as BLOCKERs.

The agent reads the mode from `auto_approve` in `wfctl status --json`, and treats an absent key or a failed command as off, the same way brainstorm does. Basis: the maintainer asked for this split on 2026-12-14.

A deferred or rejected MAJOR is written as a line under `## In Flight` in the handoff, in the same form #1174 uses for a rejected BLOCKER. A rejected MAJOR doesn't hold the pass, unlike a rejected BLOCKER, since a MAJOR never held it. The finding stays in `plan-review.md` under its ID, and a deferred one is also a filed issue, so neither depends on the handoff alone. An applied fix needs no line, since the next review marks it `fixed` or `open`.

The level-3 record `docs/architecture/design/1039-plan-majors-resolved-in-review-run.md` compares this with three alternatives: a wfctl hold on undispositioned MAJORs, a status warning, and waiting for the revise row.

### How the repeat count works

The count of earlier corrections comes from the reviewer's `Repeats` links in the report. A plan finding's history is already in the report, since every finding carries forward under its ID as `open` or `fixed`. `references/report-format.md` defines how the links group findings into a family and how the family's `fixed` findings are counted, and nothing else restates it. When the count reaches two, the agent reassesses before the third fix, using `resolving-engineering-findings/references/reassessment.md` unchanged. It writes the five answers and its choice into a `## Reassessment` section of `plan.md`, so the next reviewer reads them.

The reviewer is also what checks the rule. In any review that carries an earlier report's findings, a family with three fixed findings and no reassessment in `plan.md` is a MAJOR `Assumption Challenge` finding. A redesign that moves a boundary or changes an accepted record goes back through `design-levels`, as the shared method already says. This is how plan review returns to design when new evidence changes the problem, as the maintainer asked on #1040.

The level-3 record `docs/architecture/design/1039-plan-repeats-counted-from-report.md` compares this with `wfctl corrections` over commits, a rule name the agent writes, and a new dispositions file.

## Design levels

1. **Behavior.** Open MAJOR findings stop passing silently to tasks. A defect family that keeps returning gets a decision about the approach by its third instance, not its tenth. Every plan explains what it adds beyond the simplest approach. What the person sees changes in three places: with auto-approve off, the user approves a table of proposed MAJOR dispositions before the agent acts; a decision only they can make holds the pipeline as a BLOCKER until they answer; and the cap table lists every open BLOCKER and MAJOR. The PR body doesn't list dispositions until #1159's finding record exists. Basis: the maintainer's convergence direction on #1040 (2026-12-07), and findings 7, 8, and 10 of the #1040 evaluation.
2. **Architecture.** No boundary moves. The skill stays read-only, the command still holds every edit (`plan-review-boundaries`), and wfctl still reads only the plan identity and the BLOCKER count from the report (`plan-edit-requires-new-review`). The only contract that changes is the one between the skill and the command: the report gains a `Repeats` field. The handoff lines reuse #1174's form. That's why the boundary answer is a "no" for `design-method`, recorded with its reason, and why `evidence-and-derivation` isn't in the `Contexts` line, since no wfctl code changes.
3. **Design.** There are two structural choices, each with a level-3 record: where the MAJOR resolution runs, and where the repeat count comes from.
4. **Implementation.** The change lands in five files: the command `wfctl/agents/commands/plan-review.md`, the skill `wfctl/agents/skills/plan-review/SKILL.md`, and its references `review-rubric.md`, `report-format.md`, and `open-source-notes.md`. The tests that hold the report format and the command together change with them.

## Scope

In:

1. MAJOR dispositions through the shared method, in the review run and the revise run.
2. The `Repeats` field, the repeat count, and the reassessment section in `plan.md`.
3. Lens 8 as a required lens, with the addition test and the reading of the plan's complexity table.
4. The disposition table at the cap.
5. The source notes, taking the adopt, adapt, and reject rows for these techniques from the #1040 evaluation.
6. The two BLOCKER rules for a decision only a person can make: a material unresolved security weakness, and an unanswered item in "Open for the maintainer".

Out, and why:

1. **The `inconclusive` verdict, the `Context` line, and the `Claims not verified` section** (finding 6). Holding the pipeline on an inconclusive result is #100's decision, and recording a person's ruling so that an agent can't produce it is also #100's.
2. **A per-finding acceptance record, and the durable finding record.** #1159 owns the finding record. Until it exists, dispositions live in the handoff in #1174's form.
3. **What a later round reads, and the context it reuses.** #696 owns this.
4. **Review depth by risk** (finding 9). #873 has no accepted policy yet.
5. **The adversarial question slot** (finding 11). #1041's standard isn't accepted yet.
6. **The independence line and the optional second model** (finding 5). Neither is about convergence, and the second model is a #1038 variant.
7. **MINOR dispositions.** These wait for the #1038 sample, as the maintainer decided.
8. **A fourth round.** #1038 evaluates it, and the cap stays at 3.
9. **Dispositions in the PR body.** No step that writes the PR body reads the handoff, and teaching one to would tie it to session state. #1159's finding record is the durable source, so the PR body waits for it.
10. **A person's approval for `wfctl step sign-off`.** The agent can run it today, and the command text forbids that on a maintainer decision. Enforcing it is #100's waiver-authority question.
11. **Session continuity and merge enforcement** (#682, #434, #684). This branch relies on what the spec folder already keeps on disk and changes none of them.

## Ownership with other streams

1. **#1167 and #1174, the shared method.** This branch consumes the method and doesn't restate its rules. It extends #1174's revise step from BLOCKERs to MAJORs, and reuses its `rejected` handoff line. It reports one gap back: the method's correction count can't count plan revisions, which this design covers from the report.
2. **#696, re-review scope.** The proposed split is that #696 owns the skill's step 3 (what a re-review reads) and the context a later reviewer gets. This branch owns what happens to findings between rounds and when rounds stop: step 6's finding fields, the rubric's lens 8, and the command's revise and cap rules. Both branches add fields to `report-format.md`. This branch adds only `Repeats`, so the two edits shouldn't collide, and the branch that merges second rebases.
3. **#1159, the finding record.** This branch produces the evidence #1159 needs and changes no reader of it: a finding identity (feature, `PR-NNN`, and title, as #1174 keys it), a duplicate link (`Repeats`), a disposition with its reason (the handoff lines), the correcting change (the `plan.md` identity before and after the fix, since plan edits are not commits), and the verification (the next report's `fixed`). When #1159's record exists, the dispositions move there.
4. **#467 and #951.** A deferred MAJOR is filed through `writing-an-issue`, which is what #467 calls `filed`. A rejected MAJOR names the check that settled it, as #951 asks.
5. **#502 and #873.** Neither changes. Freshness still covers `plan.md` alone, and no risk tiers are defined here.

## Decisions for the maintainer

1. **Accept or change the five changes above.** Implementation waits on this.
2. **Accept that the review run continues into the MAJOR revision**, rather than waiting for a wfctl hold under #100. We recommend it because it needs no gate change. The cost is that the check is prose until #1159's record lets wfctl read dispositions.
3. **Accept the reviewer as the check on the reassessment rule.** `a-rule-is-expressed-as-a-check` asks for a deterministic check when a violation shows in an artifact, and here it does: the `Repeats` family is in the report and the reassessment is in `plan.md`. We recommend the reviewer's finding for now, since a wfctl reader of `Repeats` would add a third line to the report contract that `plan-edit-requires-new-review` fixes at two.
4. **A conflict to settle outside this branch.** The shared method says an unfixed security case stays out of every pushed file, the spec folder included. The plan review report sits in the spec folder and names every finding, security ones too, and `wfctl store specs` pushes it. This was already true before this branch. This design doesn't fix it, and it needs an owner.

## Assumptions

1. The planning session can run the revise steps after a fresh-context reviewer in the same `/plan-review` run. That is true today, since section 6 of the command starts the reviewer as a subagent and writes the scan file from its report afterwards. If the host can't start a subagent, the planning session reviews its own plan, which is today's fallback and unchanged.
2. Applying fixes to MAJORs can add rounds. In the history, 219 MAJOR findings were raised across 185 runs, and 82 of the 244 BLOCKER and MAJOR findings came after the first run. Whether stop-on-sufficiency and the repeat rule save more rounds than MAJOR fixes cost is unknown. `wfctl measure` records the review count per branch, and #1038 owns the comparison.
3. The reviewer can tell when a finding repeats an earlier one's family. It reads the earlier report on every re-review, and the #871 families give it names where one fits. #1038's #622 case tests this.

## Software design decisions

- docs/architecture/design/1039-plan-majors-resolved-in-review-run.md — the review run resolves open MAJORs itself when no BLOCKER is open
- docs/architecture/design/1039-plan-repeats-counted-from-report.md — the repeat count comes from the reviewer's `Repeats` links in the report

## Not doing

1. A new pipeline step, gate, or waiver authority.
2. A second dispositions file in the spec folder. The handoff holds dispositions until #1159's record exists.
3. Any change to reviewer counts, models, the cap, or verification requirements.

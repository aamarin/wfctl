# Implementation Plan: A test plan refinement fixes only what its caller asked for

**Branch**: `1065-refinement-scope` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from the spec folder's `spec.md`

## Summary

`/test-planning` step 2 fixes every open finding that cites the test plan, while its callers mean it to fix only their BLOCKERs. The change moves the choice of findings to the callers: each caller names the findings it wants fixed by ID, and `/test-planning` fixes only those. The edit is skill text in five files, pinned by tests that read the text, and checked by two walkthroughs in fresh agents. The design record is `docs/architecture/design/refinement-fixes-named-findings.md`.

## Technical Context

**Language/Version**: Markdown skill text; tests in Python 3.11+  
**Primary Dependencies**: none added  
**Storage**: N/A  
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`; text tests in `tests/test_test_planning_skill.py`, `tests/test_plan_review_skill.py`, `tests/test_testing_review_skill.py`; two walkthroughs after `uv run wfctl install-skills`  
**Target Platform**: any agent host that runs wfctl's installed skills  
**Project Type**: CLI with shipped agent skills  
**Performance Goals**: N/A  
**Constraints**: edit only wfctl's own skills and commands, never a Spec Kit-derived skill (`vendor-upstream-skills`); and minimal-complexity bias  
**Scale/Scope**: five skill or command files, with nine places that run `/test-planning` to fix findings, three test files, one release note

## Design records

One record, read before this plan was written:

- `docs/architecture/design/refinement-fixes-named-findings.md`: found, proposed. A refinement fixes only the findings its caller names, and each caller states which ones it names. This plan follows it. The edits below apply the record's rule at all nine places that run a refinement, including plan review's revise mode and the restarted sessions, which the record's Decision doesn't list.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md`'s definition of done and the accepted testing policy (`docs/architecture/testing-policy.md`), as recorded under Complexity Tracking.

- [x] Validation plan exists: the three commands above, the text tests named in `test-plan.md`, `wfctl verify --light` after each review fix, one full `wfctl verify` before the PR, and two walkthroughs on installed skills.
- [x] Complexity is justified: no abstraction, infrastructure, or dependency is added. The change edits sentences.
- [x] Ownership is stated: the change adds no state. The caller chooses which findings a refinement fixes, since the caller ran the review and knows why it is refining. `/test-planning` shouldn't choose them, because it would have to repeat each caller's rule.
- [x] Testing policy: each case marked `yes` under `Fails before` in `test-plan.md` is committed failing before the text change.
- [x] No Spec Kit-derived skill is edited. `test-planning`, `design-passes`, and the `plan-review` and `speckit.implement` command wrappers are wfctl's own.

Post-design re-check: unchanged. Phase 1 adds no state and no file outside the spec folder.

## Edits

Each edit lists the file, the current text, and what replaces it.

1. `wfctl/agents/skills/test-planning/SKILL.md`, step 2. Replace the two sentences that read every open finding: "When step 4 or step 5 of the design passes runs this skill with the testing review's findings, read each open finding in `FEATURE_DIR/testing-review.md`." and "When `/plan-review` runs this skill to fix its findings, also read each open finding in `FEATURE_DIR/plan-review.md` that cites `test-plan.md`, and change the plan so its evidence no longer holds." The new text says:
   1. A caller that runs this skill to fix review findings names them by ID. A `PR` ID is a finding in `FEATURE_DIR/plan-review.md`, and a `TR` ID is a finding in `FEATURE_DIR/testing-review.md`. The skill finds the report from the ID's prefix and doesn't name the callers, so no caller's rule is repeated here.
   2. Read each named finding, check its evidence against the source it quotes, and change the plan so that evidence no longer holds.
   3. Read the rest of the report for context only. Don't change the plan for a finding the caller didn't name, whatever its priority.
   4. A fix may change text that an unnamed finding also cites, as far as the named finding needs.
   5. When the caller names no finding, fix none, and still refine the plan for any input that changed.
   6. When a named ID isn't open in the report, say so in the output and fix nothing in its place.
   The existing sentence "Check each finding's evidence against the source it quotes before you act on it" folds into item 2. The escalated post-code sentence ("and change nothing else") stays as it is.
2. `wfctl/agents/commands/plan-review.md`, two places:
   1. Section 4 item 6: "pass `/test-planning` the open BLOCKERs that cite `test-plan.md`, so it fixes them" becomes "pass `/test-planning` the IDs of the open BLOCKERs that cite `test-plan.md`, so it fixes those and no other finding".
   2. Section 3 item 3, the revise mode: "run `/test-planning` with the finding for the test plan's half" becomes "run `/test-planning` with that finding's ID for the test plan's half".
3. `wfctl/agents/skills/design-passes/SKILL.md`:
   1. Line 174, step 4 intro: "that refinement gets each open BLOCKER in `testing-review.md`" becomes "that refinement gets the ID of each open BLOCKER in `testing-review.md`".
   2. Line 208, step 4 item 2: "run `/test-planning` once with the findings" becomes "run `/test-planning` once with the IDs of the open BLOCKERs".
   3. Line 227: "with the person's answer and each open BLOCKER in `testing-review.md`" becomes "with the person's answer and the ID of each open BLOCKER in `testing-review.md`".
   4. Line 280, step 5: "run `/test-planning` once with the findings" becomes "run `/test-planning` once with the IDs of the open BLOCKERs".
   5. Lines 244-245, step 4's restarted session: "so run `/test-planning` once and then the reassessment, as item 2 says" becomes "so run `/test-planning` once with the IDs of the open BLOCKERs and then the reassessment, as item 2 says".
   6. Lines 290-291, step 5's restarted session: "no marker means run `/test-planning` once first" becomes "no marker means run `/test-planning` once first, with the IDs of the open BLOCKERs".
4. `wfctl/agents/commands/speckit.implement.md`, line 40: "pass it each open BLOCKER in `testing-review.md`, so the refinement fixes them too" becomes "pass it the ID of each open BLOCKER in `testing-review.md`, so the refinement fixes them too and no other finding".
5. `wfctl/agents/skills/test-planning/references/plan-contract.md`, lines 59-61: "The open findings they hold reach the plan when `/plan-review` or step 4 or step 5 of the design passes runs this skill to fix them." becomes "The findings they hold reach the plan only when a step that runs this skill names them by ID, and the skill fixes only those."
6. Three existing tests assert the old wording and change with it:
   1. `tests/test_testing_review_skill.py::test_a_refinement_for_a_changed_input_carries_the_open_blockers` asserts the line 174 phrase and plan review's "pass `/test-planning` the open BLOCKERs". Both assertions change to the new wording.
   2. `tests/test_testing_review_skill.py::test_every_refinement_gets_the_open_blockers` asserts the line 227 phrase and implement's "pass it each open BLOCKER". Both change to the new wording.
   3. `tests/test_test_planning_skill.py::test_the_skill_reads_the_review_findings_it_is_sent_to_fix` asserts only that step 2 names `plan-review.md`, and still passes unchanged.
7. `changes/1065.fix.md`: a release note saying a test plan refinement now fixes only the findings the review step names.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/1065-refinement-scope/
├── design.md
├── spec.md
├── plan.md              # this file
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── refinement-call.md
├── test-plan.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/agents/skills/test-planning/SKILL.md
wfctl/agents/skills/test-planning/references/plan-contract.md
wfctl/agents/skills/design-passes/SKILL.md
wfctl/agents/commands/plan-review.md
wfctl/agents/commands/speckit.implement.md
tests/test_test_planning_skill.py
tests/test_plan_review_skill.py
tests/test_testing_review_skill.py
changes/1065.fix.md
```

**Structure Decision**: no new file in the package. Every edit is to a skill or command wfctl already ships, and every test goes in the test file that already covers that skill.

## Complexity Tracking

| Item | Why |
| --- | --- |
| Constitution gates taken from `AGENTS.md` and `testing-policy.md` | The repo has no constitution. Those two files state the definition of done and the testing rule this change is held to. |

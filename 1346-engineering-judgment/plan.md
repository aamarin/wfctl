# Implementation Plan: Judge review findings together before fixing them

**Branch**: `1346-engineering-judgment` | **Date**: 2026-12-23 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `./spec.md`

## Summary

Before an agent fixes a set of findings about code, it reads them together with the branch's earlier fixes and the code they touch, and decides what they need: separate fixes, one rework, or a redesign or a question for the maintainer. The existing rules still decide when to count, reassess, and ask. When a correction to code fails after a reassessment, the agent tells the maintainer before it corrects anything else, and it can recommend stopping. Neither rule covers a plan.

The change is guidance text in one skill, two more allowed commands for two of its callers, an amended record, tests, and a release note. It changes no wfctl code.

## Technical Context

**Language/Version**: Markdown guidance, with tests in Python 3.11+
**Primary Dependencies**: none added
**Storage**: N/A. The agent writes to the handoff's existing `## In Flight` section and to commit bodies
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. `uv run wfctl verify --light` runs after each fix, and one full `wfctl verify` runs before the PR
**Target Platform**: every host wfctl installs skills into
**Project Type**: CLI with bundled skills
**Performance Goals**: N/A
**Constraints**: no edit to `asking-the-user.md` (#1181), `end-session`, `full-verify`, or `wfctl/_verify.py` (#1370). No paid run, push, or merge without separate approval
**Scale/Scope**: four files of the findings skill, two callers, one accepted record, two test files, and one release note

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`, so the gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `test-plan.md` names the tests, the walkthroughs, and the three commands.
- [x] Complexity is justified: no new skill, command, field, gate, or dependency.
- [x] Ownership is stated: the agent judges what a set of findings needs. wfctl can't compute it, since the reason isn't in any file it reads.
- [x] `shared-communication-standard`: the text links to the guide and repeats none of its rules.
- [x] `findings-resolved-by-shared-method`: both rules stay in the findings skill, and its callers still reach it by path. The record lists five things the skill covers, and this change adds a sixth. We amend the list, and the maintainer has to accept the amendment.
- [x] `a-rule-is-expressed-as-a-check`: whether an agent judged a set correctly isn't visible in a file, so the rule stays prose. A finding ID used as a rule name is visible in a commit, so a check is possible there. `design.md` says why it waits.
- [x] `testing-policy`: the failing tests are committed before the guidance.
- [x] `change-carries-release-note`: `changes/1346.change.md`.

Post-design re-check: still passes. The contract adds text to existing files and moves no gate.

## Project Structure

### Documentation (this feature)

```text
./
├── design.md
├── spec.md
├── plan.md
├── research.md          # what exists, open source sources, and the gaps
├── contracts/
│   └── failed-correction-section.md   # the proposed wording for both parts
├── quickstart.md        # the free walkthroughs
├── test-plan.md
├── decision-map.md
├── cases.md             # keep away from an agent under test
├── expected.md          # keep away from an agent under test
├── evaluation.md        # the grades, baselines, and existing evidence
├── cost-proposal.md     # a separate decision, not approved
└── tasks.md             # /speckit.tasks writes it
```

There's no `data-model.md`, since the change adds no data.

### Source Code (repository root)

```text
wfctl/agents/skills/resolving-engineering-findings/
├── SKILL.md                          # the new section, step 1's situation 6, and step 4's naming sentence
└── references/
    ├── delivery-convergence.md       # the failed-correction section, stopping as a sixth option, and the sentence that introduces the options
    ├── reassessment.md               # a pointer at the end of "Choose one" and of reason 2
    └── sources.md                    # the sources research.md names

wfctl/agents/commands/pre-open.md          # allows `git log` and `wfctl corrections`
wfctl/agents/skills/design-passes/SKILL.md # allows `git log` and `wfctl corrections`
docs/architecture/findings-resolved-by-shared-method.md  # the sixth item, and its Log line

tests/test_resolving_findings_skill.py   # the new section, the naming sentence, and what each caller allows
tests/test_delivery_convergence.py       # the failed-correction section, the options, and the pointers
changes/1346.change.md
```

**Structure Decision**: the first rule goes in `SKILL.md`, because it applies to every set of code findings. `SKILL.md` is 366 lines, and `1167-correction-method-layout.md` expects a cost on every finding past about 150. A separate page wouldn't save it, since an agent would open that page for each set anyway. The second stays on the page the skill already opens for that situation.

## Order of work

1. Write the failing tests, and compare them with the contract one instruction at a time, as C37 says. Then commit them, and record that each one fails for the missing text.
2. Add the text in `contracts/failed-correction-section.md` to the skill's files, allow `git log` and `wfctl corrections` in the two callers, and add the sources.
3. Amend `findings-resolved-by-shared-method.md` with the sixth item and an `amended` line in its `Log`. Then delete the saved answer that no boundary moved, since `wfctl pre-open` asks for that once the branch changes a record.
4. Add the release note.
5. Run `uv run wfctl install-skills`, then the walkthroughs in `quickstart.md`.
6. Run the full checks and the required reviews.
7. Ask the maintainer to accept the amended record. A PR can't open until they do. The push and the PR each need their own approval too. The PR refers to #1346 without closing it.

The paid replays aren't a step here. `cost-proposal.md` goes to the maintainer once the guidance is written.

## Risks

| Risk | What we do about it |
| --- | --- |
| The text makes no difference. In SWE-Skills-Bench, 92 of 98 skills had no significant effect | The section adds one step agents skip today, and stays short. The first paid stage tests only whether it changes the answer |
| Agents rework code that needs a small fix, and the rework breaks something | A rework stays in scope, keeps the existing tests passing, and adds a test for each finding. N17a and N18a check for it |
| Agents give a shallow reason to move on | The agent has to say what showed it. Reviewers can read it in the commit body |
| Agents ship the facts and the maintainer still can't decide, as in #1267 | Grade 3 measures understanding on its own |
| #1181 edits the guide first | The section links by path and copies nothing |
| #1298's five pending reruns would test new text | `cases.md` says so. Each result names its revision |

## Open for the maintainer

- **E1:** The maintainer decides whether to run the paid replays, and with what cap. See E1 under `Escalations` in `test-plan.md`.
  The maintainer decided on 2026-12-23 to answer this once the guidance is written. Nothing is approved to spend, and AC2 to AC5 stay open.
- **E2:** The maintainer decides whether #1346 can close before normal deliveries show whether they improved. See E2 under `Escalations` in `test-plan.md`.
  Answered by the same message on 2026-12-23. This was the fourth point, the one they disagreed with. #1346 stays open until its acceptance criteria are delivered, so the PR doesn't close it. The sixth criterion allows that validation to be left explicitly open, so it doesn't by itself decide when the issue closes.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` instead of a constitution | The repository has no constitution | Leaving the gates empty would check nothing |

## Reassessment

### Delivery

Written 2026-12-23, after plan review round 2. Fixes from round 1 caused at least three material findings (PR-021, PR-025, and PR-027).

1. **Is the design right for the outcome?** No. The plan limited how many extra fixes an agent gets after a failure. The maintainer said the problem is that agents don't see what a pattern of findings means.
2. **Which component should own the rule?** The findings skill, as before. No other component can judge what explains a set.
3. **Is the evaluation larger than needed?** Partly. The case lists were copied into several files, so a fix to one left another wrong. `cases.md` is now the only list, and the other files point to it.
4. **Is the scope right?** Yes. #1346's scope items 2 and 3 already ask for the same failure to be looked for on related paths, and for alternatives to be compared.
5. **Was a better owner rejected because another branch is changing it?** No. The reviewers' report format has another owner, and it's left out for that reason.

What explains the findings: the allowance of one further correction in total. An agent would have to remember it for the whole branch, across restarts and decisions, and each fix covered one more place where it could be lost.

Choice: redesign. The allowance is gone, and the existing counts decide when the agent reassesses and when it asks.

The count reached two again on 2026-12-24, when plan review round 3 found that the redesign had caused more material defects. The rule then is to ask the maintainer instead of reassessing again. They decided on 2026-12-24 to replace it with one step that reads the findings together, and to review the plan again.

The proposal they agreed to makes the new section smaller. The agent reads a set of code findings together and chooses separate fixes, one rework, or a redesign or a question. The existing rules still decide when to count, reassess, and ask. The section no longer covers plan findings, no longer lists growing scope as an explanation, and no longer sends the agent to the five reassessment questions. The answer also allows a fourth plan review, and nothing after it.

### PR-007

The rule is that C17 reads every situation the spec describes. It was fixed three times (PR-007, PR-022, and PR-024), and PR-036 found three more situations missing.

1. **Outcome.** C17 is the only free check of what the installed text means, so it has to read every scenario and edge case in `spec.md`, as O23 says.
2. **Why it kept failing.** C17 named its situations one by one. Each review compared that list with `spec.md` and found some missing.
3. **Earlier fixes.** Each one added the missing situations and assumed the list was then complete. We checked the current list against every scenario and edge case in `spec.md`, and three are still missing. The assumption is false.
4. **Alternatives.** Adding the three by hand keeps the same weakness. Having C17 read the scenarios and edge cases from `spec.md` removes the list.
5. **What changes.** C17 reads its sources whole and compares each answer with the expected one. Step 3 of `quickstart.md` points to C17.

Choice: redesign. C17 no longer has a list of its own.

- Round: 003

### PR-011

The rule is that the new text doesn't repeat the communication guide. It was fixed twice (PR-011 and PR-021), and PR-030 found that the check now fails on text the spec requires.

1. **Outcome.** The new text and the guide can't drift apart, as FR-022 asks, and every instruction the spec requires still ships.
2. **Why it kept failing.** The spec requires some facts and instructions that the guide also has, and the check listed the exceptions by requirement number.
3. **Earlier fixes.** Both assumed that only FR-019 and FR-021 overlap with the guide. We read every requirement beside the guide. FR-020 and FR-023 overlap too, and so do conditions 4 and 5 of FR-013. The assumption is false, and the exception PR-030 suggests would still miss FR-013.
4. **Alternatives.** A longer list of exceptions could miss the next one. One rule covers them all: an instruction a requirement asks for doesn't count as repeated.
5. **What changes.** C10 and step 2 of `quickstart.md` use that rule.

Choice: redesign. The exception follows from the spec instead of a list.

- Round: 003

### PR-017

The rule is that the new text and the existing rules give one answer. It was fixed twice (PR-017 and PR-026), and PR-031, PR-039, and PR-042 found three more conflicts.

1. **Outcome.** An agent that follows the new section never has to break an existing rule to do it.
2. **Why it kept failing.** The new section made decisions that existing rules already make. It called for a reassessment below a count of two, and it applied to plan findings, which `/plan-review` handles in another way.
3. **Earlier fixes.** Each one settled one pair of rules and assumed the others agreed. We followed the section's link to the reassessment page with a count below two. The page tells the agent not to write the answers it was sent for, so the assumption is false.
4. **Alternatives.** We could add an exception to each existing rule. We didn't choose that because it edits more pages, and each exception is another place to disagree. Leaving those decisions to the existing rules removes the conflicts.
5. **What changes.** The section covers code findings only, starts no reassessment, and says that steps 1 and 4 come first. C10 reads each new section beside every step and page it names, and every one that names it.

Choice: redesign. The section decides only what a set of code findings needs.

- Round: 003

The count reached two again in round 004. PR-050 found that the section on a failed correction doesn't say whether it covers fixes to a plan.

1. **Outcome.** An agent that follows any of the new text never has to break an existing rule to do it.
2. **Why it kept failing.** `/plan-review` reads the same findings skill, so it reaches every new passage. It has its own count, its own list of files it can write, and its own way to ask the maintainer.
3. **Earlier fixes.** The last reassessment limited one section to code and assumed that covered the change. We compared every new passage with `/plan-review`. The failed-correction section, situation 6 in step 1, and the pointers on the reassessment page also reach a plan revision, so the assumption is false. The sixth option and the sentence on naming a rule don't conflict with it.
4. **Alternatives.** The section could cover plans if `/plan-review` changed its write list and its count. We didn't choose that because the maintainer agreed on 2026-12-24 to limit these rules to code.
5. **What changes.** All three passages say they cover corrections to code. `spec.md` has a new requirement and a new scenario, and C38 checks each passage.

Choice: redesign. The new judgment rules cover code only, and plan findings keep the rules `/plan-review` has.

- Round: 004

### PR-020

The rule is that a case checks every part of what its obligation says. It was fixed twice (PR-020 and PR-035), and PR-048 found that C29 leaves out two parts of FR-027.

1. **Outcome.** Every instruction in `contracts/failed-correction-section.md` has a test that fails if the instruction is removed.
2. **Why it kept failing.** Each case is a summary written by hand, and nothing compares it with the contract. When the wording changes, we rewrite the summary and can lose a part. The last fixes dropped these two that way.
3. **Earlier fixes.** Both added the missing parts and assumed the other rows were complete. We compared the contract's instructions with the cases. Besides the two in PR-048, no case names "The choice the reassessment made doesn't matter". The assumption is false.
4. **Alternatives.** Adding only the missing parts keeps the same weakness. Comparing the contract with the tests, one instruction at a time, finds whatever a summary leaves out.
5. **What changes.** O38, C25, and C29 name the missing parts. A new walkthrough, C37, lists every instruction in the contract with the test that checks it, before the failing tests are committed.

Choice: redesign. The contract decides what the tests cover, and the rows in the test plan only summarize it.

- Round: 004

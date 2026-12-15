# Implementation Plan: Acceptance-driven scope

**Branch**: `1183-acceptance-driven-scope` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)

## Summary

wfctl keeps a copy of the issue text a branch agreed to deliver, and reports when the live issue differs. The agent records a typo fix itself and asks the maintainer about anything else. The shared findings skill then judges each finding against that agreed text, and says when the work is enough.

The code is one new module and a `wfctl scope` command with three verbs. The session report, `wfctl resume`, `wfctl pre-open`, and `wfctl check-body` read what it records. The rest is text in skills and commands that already exist.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, already present. The difference uses the standard library's `difflib`
**Storage**: three markdown files in the branch's spec folder ([data-model.md](data-model.md))
**Testing**: pytest with a fake tracker backend, and walkthroughs on installed skills
**Target Platform**: wherever wfctl runs
**Project Type**: CLI, with the skills it ships
**Performance Goals**: the session report stays inside its one 15-second tracker bound
**Constraints**: `_scope.py` loads only the standard library at its top level, since the worktree guard loads it before each shell command
**Scale/Scope**: one module, three verbs, four readers, and the skill and command files in `contracts/readers-and-callers.md`

## Design records read

- `docs/architecture/design/1183-agreed-text-apart-from-changes.md`, listed in design.md, proposed
- `docs/architecture/agreed-scope-kept-with-specs.md`, proposed. On 2026-12-15 the orchestrator's message, pasted into this session, quoted the maintainer as saying "accepted all three proposals, tell the agents to continue", and said to plan on the text as written. That's a relay, so the maintainer's own confirmation is `wfctl arch accept`, which hasn't run. The worktree guard refuses the PR until it has. If the maintainer changes the text first, this plan is revised before any more code

`wfctl arch context` printed 78 accepted records. These shape the plan:

| Record | What it means here |
| --- | --- |
| `contexts-are-packages` | The module goes in `wfctl/evidence/`, and session code imports it from the package |
| `a-rule-is-expressed-as-a-check` | `check-body` checks that each editorial edit is in the PR body |
| `findings-resolved-by-shared-method` | The judgment goes in `resolving-engineering-findings`, and callers point to it |
| `test-plan-in-spec-folder` | The saved scope sits beside the plan that lists it |
| `testing-policy` | A failing test is committed before each behavior change |
| `vendor-upstream-skills` | No Spec Kit-derived `SKILL.md` is edited |
| `change-carries-release-note` | The branch adds `changes/1183.addition.md` |

## Constitution Check

This repository has no constitution. These gates come from `AGENTS.md` and the plan template.

- [x] Validation plan exists: `uv run pytest`, `ruff`, `mypy`, the import check, `wfctl doctor`, and the cases in test-plan.md.
- [x] Complexity is justified: no dependency, pipeline step, skill, or review is added. The new reference file keeps the settling rules in one place for its callers.
- [x] Ownership is stated in the table below.
- [x] No import breaks the Context Map, and no baseline line is added (research R4).
- [x] Nothing under `.agents/` is edited by hand.

| Value | Who decides it | Why not the other side |
| --- | --- | --- |
| Whether the issue still matches | wfctl | The agent's memory can be cleared, and the issue can change while it works |
| Whether an edit is editorial | The agent | wfctl can't judge what text means |
| Whether a requirement joins the branch | The maintainer | The agent would widen its own assignment |
| Whether the criteria are met | The agent, shown in the PR body | Issues have no fixed format wfctl could read |

The gates still hold now that the contracts are written.

## Project Structure

### Documentation (this feature)

```text
1183-acceptance-driven-scope/
├── design.md, spec.md, test-plan.md
├── plan.md, research.md, data-model.md, quickstart.md
└── contracts/
    ├── scope-command.md
    └── readers-and-callers.md
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                          # the scope commands, the lines `resume` prints, and one check-body source
├── evidence/
│   ├── _scope.py                   # new: state, difference, save, record, pre-open check
│   ├── _pre_open.py                # one CHECKS entry
│   └── __init__.py                 # lazy exports
├── session/_session_report.py      # the fourth read and its notice
└── agents/                         # the files contracts/readers-and-callers.md lists
tests/
├── test_scope.py                   # new: module and command
├── test_scope_callers.py           # new: skill and command wiring
└── test_pre_open.py, test_session_report.py, and the check-body tests
docs/reference.md                   # the command's reference entry
changes/1183.addition.md
```

**Structure Decision**: `_scope.py` holds the rules and returns a result. `cli.py` only parses options and prints.

## How it works

1. **State.** `scope_state(repo_root, branch)` applies the seven rules in data-model.md. It returns the state, the issue key, the live id, the row that applies, and the changed lines. The command, the session report, `resume`, and pre-open all call it, so they give the same answer.
2. **Writes.** `save` and `record` follow `contracts/scope-command.md`. Each one reads the issue itself, so the agent never passes in the text that gets saved. `save` also compares the live id with the issue row of an older test plan (research R9).
3. **Readers.** They follow `contracts/readers-and-callers.md`. `check-body` reads only the saved rows. `resume` is what covers `/plan-review`, `/speckit.tasks`, `/speckit.decompose`, and the review panel. `speckit-orchestrate` runs it before each step and gains one line that has the agent settle the change first, so none of those files is edited (research R8).
4. **Skills.** The settling rules are in one reference file. The other callers name the check and link to it. It also says what to do in each state, so a tracker timeout doesn't stop a run. When the maintainer wants only part of an edit, it has the agent ask them to take the rest out of the issue, so the saved scope is always exactly what the branch delivers (research R10). Under FR-014's table, the findings skill limits a fix the agent makes itself to the accepted requirements, the accepted architecture decisions, and the authorization the agent already has. Anything else goes to the maintainer.

5. **Convergence.** `resolving-engineering-findings` gains one short step that says when to look at the delivery as a whole, and a new `references/delivery-convergence.md` with the three parts of a recommendation, the comparison of options, and the reassessment. `references/reassessment.md` keeps its rule count and gains two questions: which component should own the rule, and whether the evaluation is larger than the outcome needs. It points to the convergence reference for the rest. The reassessment also covers repeated rules, a supported setup that causes most of the findings, coordination cost, and the options reviewers gave outside their findings. The same reference says how to judge a check that still misses cases, and what to do when correction history is missing. `test-planning/references/implementing-the-plan.md` gains the demonstration an agent gives before it asks for a test-order exception (research R12). The trigger goes in the findings skill's checking step, which `/plan-review` already follows by name, so neither it nor the review panel is edited (research R11). A delivery reassessment is recorded in `plan.md` before code and in the commit body afterward, so a restarted session can tell it already happened. `/speckit.implement` and `design-passes` gain a grant for `wfctl fault run`. The checking step also says to settle every known finding before another review. `/plan-review` has one line that says the opposite for a blocker in the test plan, and #1190 changes it, since it owns that file. The rest is skill text.

## Order of work

Each slice starts with its failing tests and leaves the suite green.

| Slice | Delivers | Needs |
| --- | --- | --- |
| A | `_scope.py` and the three commands (US1, US2) | — |
| B | The session notice, the lines `resume` prints, the pre-open check, and the `check-body` source (US1, US4, US5) | A |
| C | The findings method, the settling reference, and the line in `speckit-orchestrate` (US1, US3, US4) | A, B |
| D | The callers, the test plan's input, and the reference docs (US1, US2, US4) | A, C |
| F | The convergence step, its reference, the two reassessment questions, and the test-order demonstration in `implementing-the-plan.md` (US6) | C, D |
| E | Install, walkthroughs, and the release note | B, C, D, F |

## Risks

| Risk | What we do |
| --- | --- |
| The worktree guard slows down, since it loads `_pre_open` | A test checks what that import loads |
| Auto-continue pushes the agent past a scope question | #1104 fixes this and hasn't merged. The walkthrough notes whether it was present |
| Existing `pre-open` tests see a new problem, since their branches have no saved scope | A fixture with no tracker reads as `not-applicable`. Any that configures one gets a saved scope |
| #1182 and #1190 edit files this change must leave alone | This change doesn't edit them, and the branch merges `main` before its first review |
| An agent records an amendment nobody made | The record accepts this limit. The PR body lists each amendment with who decided and where, and `check-body` reports one it leaves out |
| The agent reads the line `resume` prints and starts the next step anyway | `speckit-orchestrate` step 3 tells it to settle the change first. The walkthrough for the #1039 edit runs at the end of slice D, not E, so a failure is found while those files are still open |
| #1181 edits `speckit-orchestrate` too | Its session said on 2026-12-15 that its edit is in step 5 and this one, in step 3, doesn't clash. Whichever merges second resolves any overlap. The PR tells the maintainer about the line and the grants |
| The agent records an amendment while the issue still holds something declined | The check prints everything an amendment would take in, and the settling reference has the agent ask first. The walkthrough covers this |
| An edit arrives while a review is running | It's noticed when that step ends. Catching it sooner means editing `/plan-review`, which #1182 and #1190 hold |
| `resume` waits on a slow tracker | One read, with the tracker's own timeout, and only when a scope is saved |

| The convergence step becomes a reason to skip a required review | FR-032 says it never does, and a walkthrough gives the agent a commit no group has reviewed |
| #1190 hasn't merged when this ships, so no command counts plan corrections | The text tells the agent to use the command where it exists, and otherwise to count from the saved rounds or read the count as unknown |
| The agent narrows a setup that a user needs | It asks the maintainer before narrowing anything a requirement names. C74 covers a setup an agreed criterion needs |
| The replays use cases the method was written from | The result shows that the text leads to the intended decision on known cases, and nothing about new ones. #1038 and #1062 evaluate later deliveries |

## Complexity Tracking

| Item | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A second reference file in the findings skill | It's read only when a delivery isn't converging | Adding it to `SKILL.md` makes every finding load it |
| Gates from `AGENTS.md` instead of a constitution | The repository has no `.specify/memory/constitution.md` | A gate with no source checks nothing |

## Reassessment

### PR-003

This family is about what happens to a requirement the maintainer kept out. PR-003, PR-026, PR-027, and PR-028 were fixed, and round 3 found four more problems in the same place.

1. **Intended outcome.** The branch delivers what the maintainer agreed to and nothing else, and an edit they already declined isn't raised again. It has to satisfy FR-005, FR-011, FR-013, US1 scenario 5, and the `agreed-scope-kept-with-specs` record.
2. **Why cases kept turning up.** `record amended` saved the whole issue, including what was declined. The saved scope was then wrong unless a reader also subtracted a separate list. Each command, state, and reader that met the scope needed its own rule for the list, and each missing rule was a finding.
3. **What the earlier fixes assumed.** Both assumed that wfctl has to remember what was left out. The check: follow one mixed edit through each design and count what a testing reviewer must read to know the scope. With a list, it's the agreed text and the list. With the unwanted part taken out of the issue first, it's the agreed text alone, so the list isn't needed.
4. **Alternatives.** Keep the list and add the missing rules, which leaves PR-034, PR-037, PR-038, PR-041, and PR-043 to fix one by one. Save an edited copy without the declined lines, which makes the agent the author of the agreed text. Have the maintainer take the unwanted part out of the issue, which costs them an edit and removes the list. We chose the last one.
5. **What it changes in verification.** C48 checks that everything an amendment takes in is printed. C53 checks that an editorial outcome can't replace a declined one. C54 walks through a mixed edit. The cases for the list are gone.

**Choice: redesign.** It moves no boundary and changes no accepted record.

### PR-016

This family is about a refusal that no test case covers. PR-016, PR-033, and PR-036 were fixed, and TR-026 found one more.

1. **Intended outcome.** `save` and `record` write nothing when they refuse, and a test shows it for each refusal. This has to satisfy FR-011, FR-012, and FR-025.
2. **Why cases kept turning up.** The test plan listed refusals by hand, apart from the contract. A refusal added to the contract, or one the contract left out, changed nothing in the plan.
3. **What the earlier fixes assumed.** Each one assumed its own case was the last one missing. The check: match every refusal and every failed read in the contract to a case. It found two gaps. `record` had no case for an issue it can't read, and the contract didn't say what `save` does when only some of the files exist.
4. **Alternatives.** Keep adding cases as they're found, which is how the family reached three fixes. Or write the contract's refusals out in the test, with a case for each, and compare that list with the names in `_scope.py`. We chose the second one, since the test then fails when the code lacks a refusal the contract has, and when the code gains one with no case.
5. **What it changes in verification.** C14 covers both commands and fails when its list and the names in `_scope.py` differ. C36 and C55 cover the two gaps.

**Choice: continue.** The commands stay as designed, and the comparison closes the class.

### PR-004

This family is about a state that gives the agent nothing to do. PR-004, PR-029, and PR-046 were fixed.

1. **Intended outcome.** In every state, the agent knows whether to continue, record, or ask. This has to satisfy FR-009 and FR-026.
2. **Why cases kept turning up.** The action table listed the states `check` prints. It didn't list a `save` or `record` that fails while the agent is settling one.
3. **What the earlier fixes assumed.** Each one assumed the states were the whole list. The check: go through each state in data-model.md, each caller, and each command that can fail. It found two gaps. Nothing said what to do when `record` can't read the issue, and the line in `speckit-orchestrate` covered a changed issue but not an unknown state.
4. **Alternatives.** Write the actions into each caller, which leaves a copy in each one to keep the same. Or keep one table in the settling reference and have every caller follow it for any state. We chose the second one.
5. **What it changes in verification.** C47 also has the tracker time out while the agent records an outcome. C12 checks that each caller points to the reference.

**Choice: continue.** One table stays the source, and it now covers failed commands as well as states.

### PR-015

This family is about a scope decision the PR body doesn't show. PR-015, PR-047, and PR-050 were fixed, and PR-052 is in the same place.

1. **Intended outcome.** wfctl can't verify who decided, so the maintainer sees each decision in the PR body with a true reason. This has to satisfy FR-018 and the `agreed-scope-kept-with-specs` record.
2. **Why cases kept turning up.** `record` takes a name, a place, and a reason. `save` took only the first two, so wfctl had to write the reason itself.
3. **What the earlier fixes assumed.** Each one assumed wfctl could tell why a person saved a scope. The check: go through each way a row gets written and ask what the body then shows. An unnamed `save` shows nothing, since nobody decided anything. `editorial`, `amended`, and `declined` show the reason they were given. A restored file brings its rows back. A named `save` showed a fixed text, which was false after a recovery. An unnamed `save` was also allowed after a lost record, so an amendment could drop out of the body.
4. **Alternatives.** Give each situation its own fixed text, which needs a new one for each situation. Or have a named `save` take `--reason`, as `record` does. We chose the second one, since the person who decided knows why.
5. **What it changes in verification.** C46 checks that `save` needs all three and writes them, and that any row for `agreed-scope.md` makes it ask. C50 checks that a lost or unreadable file is replaced only by a save that names who decided.

**Choice: continue.** Every decision a person makes now carries the same three fields.

### PR-021

This family is about a case that covers only part of its requirement. PR-021 was fixed, and PR-056 to PR-059 are the same kind.

1. **Intended outcome.** Every clause of a requirement has a case that fails when the skill text leaves the clause out. This has to satisfy FR-014, FR-027 to FR-037, and the `testing-policy` record.
2. **Why cases kept turning up.** Each case was written from the situation that prompted the requirement, and then listed beside the whole requirement.
3. **What the earlier fixes assumed.** They assumed the gap was in the one case a reviewer named. The check: go through FR-014's limit and FR-027 to FR-037 clause by clause, and name the case that shows each one. It found four more gaps. C68 had no fix that changes a requirement, nothing checked that the count for one rule stays as it is, nothing covered a late test whose failure can't be shown, and C72 didn't use the counts wfctl saves.
4. **Alternatives.** Fix the four cases the reviewers named and wait for the next round, which is how the family came back. Or add a case for each clause, which makes more walkthroughs to run. We chose to extend the existing cases, so the number stays the same.
5. **What it changes in verification.** C58, C60, C64, C65, C68, and C70 to C72 gain the missing parts.

**Choice: continue.** The requirements stay as they are, and every clause now has a case.

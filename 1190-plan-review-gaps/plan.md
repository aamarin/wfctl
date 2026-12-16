# Implementation Plan: Close the gaps #1195 left in plan review

**Branch**: `1190-plan-review-gaps` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

Plan review gets two commands and a set of text fixes. `wfctl corrections --plan PR-003` counts how many times a rule has already been corrected, so the agent reassesses before a third fix. `wfctl check security-findings` tells the agent whether the trunk allows security details in the plan files. The text fixes make `/plan-review`, `/speckit.tasks`, the test plan contract, and the review formats agree with each other.

The work has two parts, and neither starts until the maintainer accepts the records below. Part A is done. Part B builds on #1182, which is merged into this branch at 855d903a. Both ship in one PR.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: `typer` and `rich`, both already used. Hypothesis is added for development only  
**Storage**: None. Both commands only read  
**Testing**: `pytest`, `ruff`, `mypy`, the release note check, and the import check, all run by `uv run wfctl verify`  
**Target Platform**: Linux and macOS, wherever wfctl runs  
**Project Type**: CLI, with shipped agent commands and skills  
**Performance Goals**: None. The agent runs each command a few times per review  
**Constraints**: The plan identity and `BLOCKER` count lines in the report don't change, the `plan-review` skill names no pipeline, and the change keeps to minimal complexity  
**Scale/Scope**: One new module, one new option, one new command, and 7 shipped text files

## Constitution Check

This repository has no constitution. These gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `uv run wfctl verify`, the cases in `test-plan.md`, and its live runs.
- [x] Complexity is justified: the new module exists because the count reads files, while `_corrections.py` reads commits (research R5).
- [x] Ownership is stated: see Ownership below.
- [x] A failing test is committed before the code or text that makes it pass (`testing-policy`).
- [x] The new module is in the evidence context and imports only `core` and its own context (`contexts-are-packages`).
- [x] No security control changes what it refuses, so no threat model is needed (`1190-plan-files-security-exception`, Consequences).

## Ownership

| Value | Who computes it | Why the other side doesn't |
| --- | --- | --- |
| The correction count, and the `Round` line to copy | wfctl | The agent would be counting its own fixes |
| Whether two findings are the same kind of defect | The reviewer | wfctl can't read the plan, and the agent wrote the fix |
| Whether security details are allowed | wfctl, from the trunk | The agent can edit the branch's copy |
| Who a finding waits on | The reviewer, in the report | The revising agent would be guessing from the evidence |

## Records the maintainer accepts first

No code or shipped text is written until all three are accepted. The maintainer accepted all three on 2026-12-15. The first was amended again after that, and its amendment was accepted on 2026-12-16:

1. The amendment to `plan-corrections-from-round-records`: a reassessment sets a baseline that also names the corrections already made in its round, and a lost round keeps the count unknown after the maintainer answers.
2. `design/1190-plan-files-security-exception.md`: one rule keeps security details out of the plan files, and wfctl reads its setting from the trunk.
3. The amendment to `design/1039-plan-repeats-counted-from-report.md`: wfctl counts before each fix, the reviewer's count stays as a check afterward, and the security exception moved to its own record.

## Part A: before #1182 merges

1. **The security command.** Add `wfctl check security-findings` to `cli.py`, calling `_review.trunk_security_findings` with the same timeout `wfctl issue` uses. The output and exit codes are in `contracts/check-security-findings.md`.
2. **`/speckit.tasks`.** Grant `Edit`, and record the maintainer's answer in both places, as `contracts/command-text.md` says. The `git show` grant stays until Part B, since the rule it serves still names that command.
3. **The test plan contract.** Point `Escalations` and `Open clarifications` to the security rule in `/plan-review`.

## Part B: after #1182 merges

`main` is merged, and the round record's fields match `data-model.md`. #1182 changed what `/plan-review` says around them, and the maintainer approved four changes to this part on 2026-12-16:

1. Every open BLOCKER and undecided MAJOR is settled before another review's reviewers start (FR-025). Previously, only the BLOCKERs that cite `test-plan.md` were. `/speckit.implement` still passes only BLOCKERs when it refines a stale test plan. The `/plan-review` run that follows settles the rest, so that command doesn't change.
2. A run may record the maintainer's answer and a reassessment. #1182's text says the round record is the only other thing a revise run writes, which rules both out.
3. Each fix is recorded as soon as it's made. #1182 records once before a report is overwritten, so several fixes in one run would all be counted too late.
4. Two wording fixes: the recorder keeps a round's earlier decisions, so the agent lists them again only for a lost round, and PR-049's three places.

1. **The count.** Add `wfctl/evidence/_plan_corrections.py` with the rules in `data-model.md`, and `--plan` to `wfctl corrections`. The counting is one function that takes parsed values and reads no files, so the property tests can call it with generated histories. The regression tests and the property tests are written first. Add `hypothesis>=6.173,<7` to the `dev` extra and relock, with the settings research R8 gives. It reads rounds through `_rounds.py`'s own reader, so one function decides whether a round file is valid. A file that reader refuses makes the count unknown.
2. **The report format.** Add `Waits on`. The family's count stays as the reviewer's check after the fixes. It can miss a reopened finding, but wfctl's count has already run before each fix, and the skill still names no tool.
3. **`/plan-review`.** Make the edits in `contracts/command-text.md`, including the settling step, the recording after each fix, and the four wording fixes. The instruction to count `fixed` findings by hand is removed, so wfctl's count is the only one the agent uses before a fix. In the same commit, replace the `git show` grant in both commands with the new one.
4. **The testing rubric.** Accept the short `answered:` line where the security rule is on.
5. **Docs.** Add both commands to `docs/reference.md`, correct the line in `docs/architecture/domain/testing-strategy.md` that says there are no property-based tests, and commit `changes/1190.change.md`.

Once the count works, run each wrong implementation in C57 with `wfctl fault run`, and fix any test that lets one through.

Then tell the #1183 session which `/plan-review` sections changed, since it edits that command next.

## Live runs

Install the edited text and run C33 to C39, C47, and C48 in live sessions. Scenarios 1 to 3 have results from 406ccb22, and each one whose text this change edits is run again. Every result goes on #1190 with its commit. C36 is run again once #912's fix ships. By default this branch waits for that second run. Before the live runs start, ask the maintainer whether the PR can go ahead without it.

## Failure behavior

- A finding that can't be settled before a review, because it needs a person, is named with who it waits on. The run never drops it or marks it fixed.
- A fix that wfctl refuses to record stops the next related fix, since the count would be too low.
- A count that can't be established exits 1 and never prints zero. The agent then makes no fix.
- A security check that fails for any reason leaves the rule on.
- A missing scan file, or a malformed round, scan, or `Round` line, makes the count unknown and gives a message that names the file, with no traceback.
- A lost round file, or a link that may be lost, makes every count in the plan unknown, even after a reassessment. The agent reuses an answer it already has for the same reasons, so this costs one question and not one for each fix.
- A correction the `Round` line leaves out still counts. The mistake costs an extra reassessment and never skips one.

## Project Structure

### Documentation (this feature)

```text
1190-plan-review-gaps/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
├── evidence/property-model/   # throwaway model of the rules, with its results
├── contracts/
│   ├── check-security-findings.md
│   ├── command-text.md
│   └── corrections-plan.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                                  # corrections --plan, check security-findings
├── evidence/
│   ├── __init__.py                         # re-exports
│   └── _plan_corrections.py                # new
└── agents/
    ├── commands/
    │   ├── plan-review.md
    │   └── speckit.tasks.md
    └── skills/
        ├── plan-review/SKILL.md
        ├── plan-review/references/report-format.md
        ├── plan-review/references/review-rubric.md
        ├── test-planning/references/plan-contract.md
        └── testing-review/references/pre-code-rubric.md

tests/
├── test_plan_corrections.py                # new, regression tests
├── test_plan_corrections_properties.py     # new, generated histories
├── test_check_security_findings.py         # new
├── test_plan_review_skill.py
├── test_test_planning_skill.py
└── test_testing_review_skill.py

pyproject.toml                              # hypothesis, dev only
uv.lock
docs/reference.md
docs/architecture/domain/testing-strategy.md
docs/architecture/design/1039-plan-repeats-counted-from-report.md
changes/1190.change.md
```

**Structure Decision**: The count gets its own module in `wfctl/evidence/`, beside the round reader it calls. Every other change edits a file that already holds the rule.

## Complexity Tracking

No violations.

## Reassessment

### PR-004

This family is about what a reassessment does to the count. PR-004, PR-025, and PR-026 are fixed. PR-035, PR-038, and PR-043 are the next ones. An earlier version of this section chose to continue with one table and said it covered every reason. Round 3 showed that it didn't.

1. **Outcome.** Once a reassessment sets a baseline, the count is known again and only later corrections count. `plan-corrections-from-round-records` and FR-007 require both.
2. **What went wrong.** `data-model.md` gave the baseline's exception separately for each reason, and the cases followed that list. Each review found a reason or a position the list left out.
3. **The shared assumption.** Every earlier fix assumed that someone could list all the histories that matter. To check that, we wrote a model of the rules and ran it on generated histories. It found a state that no review had named, which is an unreadable heading for the starting round's own review. Round 4 then found three histories the generator couldn't produce, a run of 20,000 histories found one more, and the next testing review found two more. The "Lost rounds" section below covers the ones that come from a lost file.
4. **Alternatives.** A longer table still depends on someone thinking of each row. Changing the accepted design isn't needed, since the model shows that its rules agree with each other. We chose to state once which history matters, and to test the rules that always hold on generated histories.
5. **Verification.** C52 to C55 are the property tests, and C57 shows that they fail on wrong code. The earlier cases stay as regression tests.

**Choice: redesign,** of how the rule is stated and tested. No boundary moves. `plan-corrections-from-round-records` said the count is known from the baseline once the maintainer answers, and a lost round is now an exception to that. The maintainer approved amending the record on 2026-12-15, and accepts the amended text before any code is written.

### PR-003

This family is about the `Round` line. PR-003 and PR-024 are fixed, and PR-037 is the third.

1. **Outcome.** The line wfctl prints works when it's copied, so the maintainer is never asked the same question twice.
2. **What went wrong.** The cases checked that the line is written, then that it's printed, then that it can be parsed. None of them checked what the line is for.
3. **The shared assumption.** Each fix assumed that a line in the right form is the right line. In the model, a line that names an earlier round has the right form and leaves the count unknown.
4. **Alternatives.** We could check the line's round and IDs in one more example. We chose to copy the printed line back into every generated history and to keep the example as a regression test. The count becomes a known 0, unless a round or a link may be lost, and then it stays unknown for that reason only.
5. **Verification.** C55 checks this for generated histories, and C45 for one unknown count.

**Choice: continue.** The design of the line is right. C55 tests its purpose, so it covers every history and not one form.

### Lost rounds

TR-033, TR-037, and TR-038 are the same kind of defect, and so is the history the 20,000-history run found. These findings came from the testing review, so they're headed by what they share and not by a `PR` ID.

1. **Outcome.** A known count is never too low because a round file was lost.
2. **What went wrong.** The rules listed the signs that a lost round took a link between findings with it. Each check found a sign the list missed, and one of them came from the step that moves a damaged file out.
3. **The shared assumption.** Each fix assumed that wfctl can tell a harmless lost round from a harmful one. It can't, since the lost file is the only place that says what it held.
4. **Alternatives.** We could add the two new signs to the list, rebuild the links, or treat every lost round as harmful. The first had already failed, and the maintainer ruled out the second.
5. **Verification.** C54 loses rounds in generated histories, C61 keeps both of the last review's histories as fixed cases, and C57 shows that the tests fail on code that ignores a lost round or its `Lost round` line.

**Choice: redesign.** Any lost round makes every count in the plan unknown, and the agent reuses the maintainer's earlier answer while it applies. The maintainer approved this on 2026-12-15.

### PR-022

This family is about planning files that disagree with each other. PR-022 and PR-033 are fixed, and PR-049 is the third.

- Round: 001, after PR-022, PR-033

1. **Outcome.** Every planning file gives the same answer for the same case, so someone following any of them tests for the right behavior.
2. **What went wrong.** A rule changed in `spec.md` and `data-model.md`, and files that describe its effect in other words kept the old one.
3. **The shared assumption.** Each fix assumed that the files a finding names are the only ones affected. We checked that by searching every planning file for what a lost round does and for what waits on #1182. The search found PR-049's three places and four more that were out of date after #1182 merged and the record was accepted: three in this file, and one assumption in `test-plan.md`.
4. **Alternatives.** We could state each rule only in `data-model.md` and have the other files point to it. The quickstart and the cases have to give outcomes, so they would still repeat it. We chose to keep the files and search all of them whenever a rule changes.
5. **Verification.** The targeted review compares the changed rules across every planning file. C40, C45, C54, and C55 give the outcomes for a lost round, and C63 to C66 give the ones for the four changes above.

**Choice: continue.** The defined behavior was right each time, and only its descriptions were stale. The search covers the kind of mistake and not just these places.

### PR-029

This family is about a rule in `contracts/command-text.md` that no case checks. PR-029, PR-040, PR-050, PR-051, and PR-052 are fixed.

- Round: 002, after PR-050, PR-051, PR-052

1. **Outcome.** Every rule the contract adds or changes has a case that fails if the shipped text leaves it out.
2. **What went wrong.** When we added a rule to the contract, its case checked only part of it. Each fix added the part a reviewer named.
3. **The shared assumption.** Each fix assumed that the other rules already had a case. Nobody had compared the full contract with the cases.
4. **Alternatives.** We could rely on the live runs to show a missing rule, but they cover only a few routes and come last. We chose to compare every row of the contract with the cases once, and to compare a row again whenever it changes.
5. **Verification.** The comparison on 2026-12-16 found rules that C56, C63, C64, and C66 didn't check, and those cases now check them. Before each text edit in Part B, the agent compares that row with its cases again.

**Choice: continue.** The contract and the cases keep their structure. The comparison covers every rule and not only the ones a reviewer names.

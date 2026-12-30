# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 9e9c852cd7810d80724c997cd2c367541806add9 | technical strategy |
| spec.md | 73c97a9287fd71b5752739df85b9bb5c2c151562 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2a49cf721f5c0ca7b6c774d937cb0ecef5c2aa6e | design-record index |
| docs/architecture/design/1488-minimum-before-overrides.md | 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | aede9eff1270ba4cb9c77072cfacf04712dce165 | design record |
| docs/architecture/review-panel-from-trunk.md | 597445f8dd1af58216a214ff88ed0e603a9ab49d | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | accepted record, testing policy |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | proposed design record |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e | accepted design record |
| research.md | f2572e6493307bf4d7eee89ce323d8c6bb882667 | planning evidence |
| data-model.md | d78c8c79e185217c7252db508476c59dfb299098 | data model |
| contracts/cli.md | 801a9d89c530c42323e84783dd2a292ad3101540 | command output contract |
| quickstart.md | fb2ca0afc215b6085b15c4d21a8b08f2214d6b7a | walkthroughs |
| agreed-scope.md | 2f74e728975a81c2b279f5948078f334a07ae44b | agreed issue text |
| test-plan.md (planned part) | e91008db6c399ca77e8df4871be0c468de9ac7ce | test plan |
| testing-review.md | 136a5ae3c0fdd14a440cc6888e5cbfce05787b57 | testing review |
| plan-review.plan.md | fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability ran, since the change is a security control with a threat model. Dependency and feasibility ran for the git commands and the functions the plan reuses
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, the planned part of `test-plan.md`, `testing-review.md`, and both 1488 design records. Each was read in full, and the whole of `plan.md` was reviewed against it. The other inputs match the earlier report
- Existing code inspected: `wfctl/_review_config.py`, `wfctl/_review.py` (trunk lookup, `trunk_rounds`, `commit_range`, `start`, `_availability`), `wfctl/cli.py` (the four panel commands, and `store reviews`), `wfctl/evidence/_overrides.py`, `wfctl/evidence/_folders.py`, `wfctl/session/_reports.py`, `tests/test_review_cli.py`, `tests/test_review_fanout_skill.py`, and the shipped `fanning-out-code-review` and `reviewing-security` skills
- Code run: existing functions, called from scripts in throwaway repositories. PR-012, PR-037, PR-038, and PR-043 give the results. A script also applied the link rule in `data-model.md` to the 50 shipped skills, and PR-014 gives that result
- `wfctl scope check`: the issue matches the agreed scope, and 16 of 16 agreed criteria have an obligation in the test plan
- Reviewers: one agent ran every lens in sequence. It didn't write the plan

## Summary

BLOCKER: 0
MAJOR: 5
MINOR: 16

No BLOCKER findings identified in this review. All 22 earlier findings are fixed. The five MAJOR findings carry gaps the testing review found in the test plan: no automated check of the path on the `rubric:` line, a case that can't be written as described, and three behaviors with no case. Four MINOR findings are about a refusal whose message is missing or gives the wrong fix.

No `Repeats` family has three fixed findings, so `plan.md` needs no `## Reassessment` section.

## Findings

### PR-001: TR-001, no case covers a trusted rubric that links to a skill with no trusted copy

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001, now fixed
  - `test-plan.md` § Obligations O38, and § Cases C52 and C53
  - `contracts/cli.md`: the message names the rubric, the skill, and the file that holds the link
- Finding: The earlier test plan had no case for this refusal.
- Why it matters: Code that skipped a missing linked skill would have passed every case.
- Suggested response: Fixed. C52 covers both link forms with an untracked copy in the worktree, and C53 covers a second link.
- Corroborated by: testing review, security and reliability

### PR-002: TR-002, only one refusal is checked for writing no run and using no round

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002, now fixed
  - `test-plan.md` § Obligations O37, and the "Refuses cleanly" rule in § Cases
- Finding: The earlier test plan checked this rule for one refusal.
- Why it matters: A refusal placed after the round is counted would have used up the branch's rounds.
- Suggested response: Fixed. One shared helper checks the exit code, the runs folder, and the round count, and each refusal in the contract has a case that uses it.
- Corroborated by: testing review

### PR-003: TR-003, the link check stops at the rubric's own files

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003, now fixed
  - `test-plan.md` § Cases C15, C33, C34, and C54
- Finding: The earlier cases didn't check links in the other copied skills, or the reports of a group named `rubric`.
- Why it matters: A second link could have led to the worktree.
- Suggested response: Fixed. C33 checks every file in the copy, and C34 includes a group named `rubric`. The commands C34 names are a separate finding, PR-024.
- Corroborated by: testing review, adversarial implementation and verification

### PR-004: TR-004, no case shows the trunk's version of a shipped skill replacing the package's

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-004, now fixed
  - `test-plan.md` § Obligations O40, and § Cases C14, C55, and C60
- Finding: No earlier case had a trunk skill whose text differs from the package's.
- Why it matters: Code that prefers the package would have passed every case.
- Suggested response: Fixed. C55 checks that the copy holds exactly the trunk's regular files, and C14 gives the package, the trunk, and the branch different text.
- Corroborated by: testing review

### PR-005: TR-005, the list of existing tests keeps a result that contradicts FR-020 and is incomplete

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-005, now fixed
  - `test-plan.md` § Cases, the list of existing tests, items 1, 6, and 7, and the paragraph after it
  - `tests/test_review_cli.py`, which holds the three tests those items name
- Finding: The earlier list kept an outdated result and left out two tests.
- Why it matters: An agent following the list would have changed the code to fit an outdated test.
- Suggested response: Fixed. Item 1 expects one reviewer, both tests are listed, and the plan says how to judge a failing test that isn't on the list. Two tests in another file are PR-032.
- Corroborated by: testing review. This review read the three tests again, and the list describes them correctly

### PR-006: TR-006, no case covers a trunk that doesn't list the group while the branch asks for less

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006, now fixed
  - `test-plan.md` § Cases C26, with three kinds of trunk
  - `data-model.md` § Applying the minimum: the minimum always includes `security` and `code`. § Removed groups says what "lists" means there
- Finding: The earlier C26 covered only a trunk with no `wfctl.json`, and `data-model.md` used "lists" with two meanings.
- Why it matters: A branch in a repository with no `review` key could have run one reviewer.
- Suggested response: Fixed.
- Corroborated by: testing review, requirements and traceability

### PR-007: TR-007, the edit to `threat-model.md` isn't under Policy and has no walkthrough

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-007, now fixed
  - `test-plan.md` § Policy names the same three files as `plan.md` § Source Code
  - `quickstart.md` § A branch that asks for less, steps 5 and 6
- Finding: The earlier test plan didn't say how the second agent-facing file is exercised.
- Why it matters: `testing-policy` requires the author to exercise each one.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-008: TR-008, C23 and C34 can't fail first as written

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-008, now fixed
  - `test-plan.md` § Cases C23, C34, and C51
- Finding: Part of each earlier case already passed before the change.
- Why it matters: The completion criteria ask for each case marked `yes` to be seen failing first.
- Suggested response: Fixed. C23 covers only `review.rounds`, C51 holds the list, and C34 first checks that both runs have a `rubric/` folder.
- Corroborated by: testing review

### PR-009: TR-009, six cases leave out part of the outcome their sources state

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009, now fixed
  - `test-plan.md` § Cases C1, C2, C3, C10, C31, and C37
- Finding: Each earlier case left out a message or a rule its source states.
- Why it matters: A test written from the case would have missed the message the user acts on.
- Suggested response: Fixed. Each of the six now names the missing check.
- Corroborated by: testing review

### PR-010: TR-010, two obligations don't list C38, and none names SC-001 or SC-002

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010, now fixed
  - `test-plan.md` § Obligations O1, O2, O8, O9, O15, and O17
- Finding: The earlier obligations left out these references.
- Why it matters: A reader who starts from a success criterion couldn't find what shows it.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-011: The trunk check misses two clones where `review start` still reads a local branch

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `research.md` R8, cases 4 and 5: refuse when the first trunk ref isn't under `refs/remotes/origin/`, and when origin's default branch is the branch under review
  - `spec.md` FR-014, and `plan.md` § How `review start` changes, step 1
  - `contracts/cli.md`, the last two trunk messages
  - `test-plan.md` § Cases C56 and C57
- Finding: The earlier plan refused only when `review_trunk` returned no `source`, which missed both clones.
- Why it matters: The panel, the rubric, and the commands could have come from a branch the agent can commit to.
- Suggested response: Fixed. Both clones are refused now. The order of the two new checks is a separate finding, PR-037.
- Corroborated by: architecture and boundaries, security and reliability

### PR-012: The reused trunk reader returns no groups when `review.rounds` is invalid

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R2: `trunk_groups` calls `_parse_at` with `rounds=False`
  - `plan.md` § How `review start` changes, step 3 and the last paragraph
  - `test-plan.md` § Cases C58
- Finding: The earlier plan called `required_at`, which checks `review.rounds` for its second argument.
- Why it matters: Three commands would have stopped or shown the branch's smaller panel.
- Suggested response: Fixed. This review ran the new call on a trunk whose `review.rounds` is text, and it returned the trunk's groups with no problem.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-013: A link past the first one can still lead back to the worktree with no warning

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md` FR-010, `data-model.md` § Which text is a link to a skill, `research.md` R13, and `1488-run-saves-trusted-skills` § Decision all say wfctl follows links to the end and refuses
  - `test-plan.md` § Cases C53
- Finding: The earlier documents checked only the rubric's own links, and disagreed about the rest.
- Why it matters: The reviewer could have read text the agent can edit.
- Suggested response: Fixed. The four documents now agree.
- Corroborated by: security and reliability, adversarial implementation and verification

### PR-014: The plan doesn't define which text counts as a link to another skill

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Which text is a link to a skill, with its table
  - `test-plan.md` § Cases C54
  - A script that applied the rule to the 50 shipped skills
- Finding: The earlier documents gave two link forms and no rule for any other `../` path.
- Why it matters: A wrong match refuses the whole review.
- Suggested response: Fixed. The script found the same results as `research.md` R13: each of the three rubrics reaches 21 skills, all shipped, and the four mentions of a `drawings` folder are ignored. An absolute path is a separate finding, PR-036, and a missing file is PR-041.
- Corroborated by: adversarial implementation and verification

### PR-015: `run.json` would hold the report folder's path, which an accepted design record decided against

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `data-model.md` § Run record: `rubric.path` is relative to the run's report folder
  - `plan.md` § Source Code and `research.md` R5: `_folders.py` builds the `rubric/` path
  - `test-plan.md` § Cases C28
- Finding: The earlier field stored the full path.
- Why it matters: That path doesn't exist on another machine.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-016: The plan doesn't say when the trunk counts as tracking a skill

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Trusted copy, items 1 and 4
  - `contracts/cli.md`, the messages for a symbolic link and a missing `SKILL.md`
  - `test-plan.md` § Cases C59 and C60
- Finding: The earlier documents didn't give the order of the two folders, or say what a symbolic link does.
- Why it matters: wfctl could have used the package's text in place of the trunk's.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-017: Extra files in the worktree's copy of a skill have no rule

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md` FR-011, and `data-model.md` § Comparing with the worktree
  - `test-plan.md` § Cases C61
- Finding: The earlier documents didn't say whether an extra file counts as a difference.
- Why it matters: A file left behind by an old install could have caused a warning that never clears.
- Suggested response: Fixed. Only the files in the trusted copy count.
- Corroborated by: adversarial implementation and verification

### PR-018: The plan leaves out some skill text that the change makes wrong or incomplete

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Order of work, step 4, items 1 to 7
  - `test-plan.md` § Policy, and § Cases C37 and C66
- Finding: The earlier plan didn't list the edits for a refusal, for asking a reviewer again, or for `reviewing-security`.
- Why it matters: A reviewer asked a second time could have been sent to text the agent can edit.
- Suggested response: Fixed. Each place the earlier finding cited has an item. A plugin's rubric is a separate finding, PR-040.
- Corroborated by: requirements and traceability

### PR-019: A repository with no `origin` gets a fix that can't work

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R8, case 1, which is checked first
  - `contracts/cli.md`: "this clone has no remote named origin", with commands that add one
  - `test-plan.md` § Cases C62
- Finding: The earlier plan reused a message whose commands need a remote.
- Why it matters: The user would have had no working fix.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-020: No rule covers a merge-base `wfctl.json` that can't be read

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md` FR-020, `data-model.md` § Removed groups, and `research.md` R12
  - `contracts/cli.md`, the warning that says wfctl can't tell
  - `test-plan.md` § Cases C63
- Finding: The earlier plan had no rule for this file.
- Why it matters: Printing nothing could have hidden a removed group.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-021: The plan doesn't list the file that sets a count's source

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Source Code lists `_overrides.py`, and § How `review start` changes, step 4, takes the source from step 3
  - `data-model.md` § Applying the minimum, last paragraph
- Finding: The earlier plan didn't say where `apply_overrides` gets the sources.
- Why it matters: Working the source out twice is what the design record avoids.
- Suggested response: Fixed. The source for a group the branch doesn't list is a separate finding, PR-039.
- Corroborated by: architecture and boundaries

### PR-022: Two rules apply to a plugin's rubric in a group only the branch lists

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md` FR-012 and FR-013, `data-model.md` § Run record, and `contracts/cli.md`: the plugin rule applies in every group
  - `test-plan.md` § Cases C64
- Finding: The earlier documents gave such a group two sources.
- Why it matters: The run would have had no `unverified` mark.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-023: TR-011, no automated case checks the path on the `rubric:` line

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-011
  - `test-plan.md` § Cases C5, C13, C21, C28, and C64
  - `spec.md` FR-009 and FR-019, and the table of `rubric:` lines in `contracts/cli.md`
- Finding: The cases check the text of the saved copy and the path in `run.json`. None checks the path `review start` prints. Only the walkthrough C38 follows that line.
- Why it matters: The agent passes this line to each reviewer. Code that saves the right copy but prints `.agents/skills/code-review/SKILL.md` passes every automated case, and the reviewers read text the branch can edit.
- Suggested response: Check the line in C13 or C28 for the saved copy, in C5 for the worktree's file, and in C21 and C64 for a plugin.
- Corroborated by: testing review, security and reliability
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-024: TR-012, C34 relies on a command that doesn't list reports

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-012
  - `test-plan.md` § Cases C34
  - `1488-run-saves-trusted-skills` § Verification, item 5
  - `wfctl/cli.py` `store_reviews_cmd` sends review notes and reads no report
  - `wfctl/evidence/_folders.py` `_has_reports` and `wfctl/session/_reports.py` `_private_reports`, the two callers of `is_private_report`
- Finding: C34 says `wfctl store reviews` lists both reports. That command never lists a report. The design record names the same wrong command.
- Why it matters: The case can't be written as described. If the author keeps only the half that can pass, the test passes whether or not `rubric/` is skipped.
- Suggested response: Check the count `wfctl store state` prints with `sync_security_findings` on, or call the two functions. Correct the record too.
- Corroborated by: testing review. This review read the command and both callers
- Repeats: PR-003 (link and report check)

### PR-025: TR-013, no case runs the other commands in a clone whose trunk can't be trusted

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-013
  - `test-plan.md` § Cases C24, C25, C56, C57, C58, and C62
  - `design.md` § MVP Scope item 4, and the last paragraph of `plan.md` § How `review start` changes
- Finding: C58 shows that the other three commands work when `review.rounds` is invalid. No case runs them in a clone with no `origin` or no `origin/HEAD`.
- Why it matters: All four commands share `_declared_groups_or_exit`. Code that puts the new check there passes every case, and the user can no longer read the panel in such a clone.
- Suggested response: Run `review groups` and `config review` in the clones from C24 and C62.
- Corroborated by: testing review
- Repeats: PR-012 (other panel commands stop working)

### PR-026: TR-014, nothing covers a start that stops while writing `rubric/`

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-014
  - `plan.md` § How `review start` changes, step 8
  - `test-plan.md` § Obligations, where O37 covers only refusals
- Finding: Step 8 says a start that stops partway leaves no run. No obligation or case covers that.
- Why it matters: Code that writes `run.json` first passes every case. If writing `rubric/` then fails, the run exists with no rubric or part of one, and `review check` can still complete it.
- Suggested response: Add an obligation, and a case that makes the write fail. There's no `run.json`, and the next `review start` works.
- Corroborated by: testing review

### PR-027: TR-015, no case checks the rubric of a group the branch doesn't list

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-015
  - `test-plan.md` § Obligations O35 and O36, and § Cases C48, C49, and C50
  - `spec.md` FR-020
- Finding: Both obligations promise the trunk's panel and rubric. The three cases check only the panel and the warning.
- Why it matters: If the trunk gives `security` its own rubric, a branch that deletes the entry gets wfctl's default rubric today. Code that restores the reviewers and not the rubric passes every case.
- Suggested response: Have the trunk in C48 and C49 name a rubric other than the default for a built-in group, and check that the run uses it.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-028: TR-016, two combinations of who asks for a missing model have no case

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-016
  - `test-plan.md` § Cases C7, C10, C31, and C65
  - `data-model.md` § Required models, and `review-commands-from-trunk` § Decision
  - `wfctl/_review.py` `_availability`: a model with no command is unavailable for its own reason
- Finding: No case covers a stored override for a model the trunk has no command for, which is required. None covers an override in a group only the branch lists, where the model is optional. `contracts/cli.md` also has a refusal only for a program that isn't on `PATH`, so the first combination has no message.
- Why it matters: Code that checks only `PATH` would run a smaller panel in the first case. Code that ignores who lists the group would refuse the second.
- Suggested response: Add both cases, and the message for a model with no command.
- Corroborated by: testing review

### PR-029: TR-017, C6 already passes, and the "as committed" line has no case

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-017
  - `test-plan.md` § Cases C6
  - `1488-minimum-before-overrides` § Consequences
  - `wfctl/evidence/_overrides.py` `_count_line`
- Finding: C6 is marked `yes`, but one reviewer already runs today with the override's warning last. No case checks that the override's line compares against the trunk's count.
- Why it matters: The author can't see C6 fail first. The user could read "as committed" beside a count that's half of what the trunk asks for.
- Suggested response: Have C6 check that the warning about the replaced count comes first, and that the override's line says "1 claude reviewer instead of 2".
- Corroborated by: testing review
- Repeats: PR-008 (case can't fail first)

### PR-030: TR-018, C30 can pass on today's check, and skips the other three commands

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-018
  - `test-plan.md` § Cases C30
  - `contracts/cli.md`: this refusal also stops `review groups`, `relay`, and `config review`
- Finding: If the branch's file lists all 21 reviewers, `_reviewers` in `wfctl/_review_config.py` already refuses it. No case covers the other three commands.
- Why it matters: A test built that way never reaches the new check.
- Suggested response: Say that the branch's file lists only the 9, and run one of the other commands too.
- Corroborated by: testing review
- Repeats: PR-008 (case can't fail first)

### PR-031: TR-019, C28 doesn't tell a trunk rubric from a package rubric

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-019
  - `test-plan.md` § Cases C28
  - `data-model.md` § Run record, `rubric.source`
- Finding: C5 checks the source `branch` and C64 checks `plugin`. No case names `trunk` or `package`.
- Why it matters: Code that records every saved copy as `package` passes, and the maintainer reads the wrong source.
- Suggested response: Have C28 use one run from each source and check both values.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-032: TR-020, the list of existing tests leaves out two panel skill tests

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-020
  - `test-plan.md` § Cases C37, and the list of existing tests
  - `tests/test_review_fanout_skill.py`, `test_the_panel_sends_its_reviewers_to_the_rubric_by_path` and `test_the_skill_launches_one_reviewer_per_id_with_only_three_values`
- Finding: The first test requires a `.agents/skills/code-review` reference in the two places C37 removes it from. The second allows each reviewer only three values, with no rubric path.
- Why it matters: The first test also keeps reviewers away from a Skill named `code-review`. An author who deletes it to make C37 pass loses that check.
- Suggested response: List both tests with their new expectations, and say that the check on the Skill line stays.
- Corroborated by: testing review. This review read both tests
- Repeats: PR-005 (list of existing tests is incomplete)

### PR-033: TR-021, the completion criteria name one of the five commands the policy requires

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-021
  - `test-plan.md` § Completion criteria, `testing-policy`, and `spec.md` § Validation Strategy
- Finding: The criteria name the test suite and `wfctl doctor`. They leave out `ruff`, `mypy`, the import check, and the release note check.
- Why it matters: The criteria can all be met while a required check still fails.
- Suggested response: Add a criterion that `uv run wfctl verify` passes.
- Corroborated by: testing review

### PR-034: TR-022, no case checks which skill the warning names

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-022
  - `test-plan.md` § Cases C15 and C16
  - `spec.md` FR-011, and § Assumptions item 3
- Finding: C15 and C16 say only that there's a warning. No case edits a skill the rubric reaches only through another one, where the trusted text is saved and nothing prints.
- Why it matters: A warning that always names the rubric passes, and the user looks in the wrong file.
- Suggested response: Check the linked skill's name in both cases, and add the edit further away.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-035: TR-023, a wfctl package inside the worktree has no refusal message

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-023
  - `test-plan.md` § Cases C29
  - `contracts/cli.md` § `wfctl review start <group>`, the refusals for a missing trusted copy
  - `review-panel-from-trunk` § Decision: each message says how to fix the problem
- Finding: C29 checks only that `review start` refuses cleanly. The closest message in the contract says "wfctl doesn't ship it", which is false here.
- Why it matters: The user could be told that wfctl doesn't ship `code-review`, with nothing about the package that caused the refusal.
- Suggested response: Add the message to `contracts/cli.md`, and have C29 check that it names the cause and a fix.
- Corroborated by: testing review
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-036: TR-024, no case has an absolute path that contains `.agents/skills/<name>`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-024
  - `test-plan.md` § Failure families, P1
  - `1488-run-saves-trusted-skills` § Consequences: an absolute path "isn't checked or rewritten"
  - `data-model.md` § Which text is a link to a skill, form 1, which says nothing about what comes before `.agents/`
- Finding: An absolute path such as `/home/user/app/.agents/skills/clean-code/` contains form 1. The record says to ignore it, and the rule in `data-model.md` matches it. No case covers it.
- Why it matters: Code that searches for that text anywhere turns the path into one that leads nowhere, or refuses the review.
- Suggested response: Say in `data-model.md` that form 1 can't follow another path part, and add an absolute path to C54.
- Corroborated by: testing review, adversarial implementation and verification
- Repeats: PR-014 (link rule is incomplete)

### PR-037: The order of the trunk checks gives C57's clone the wrong message

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md` R8: the five cases are "checked in this order", with the local trunk ref as case 4 and origin's default branch as case 5
  - `test-plan.md` § Cases C57 expects the `git remote set-head` command, which is case 5's message
  - `contracts/cli.md`, the last two trunk messages
- Finding: C57's clone matches both cases. In a throwaway repository with that setup, `trunk_refs` returned only `refs/heads/weak`, so case 4 applies first. Its message says to run `git fetch origin`, or to fix `trunk` on the branch `origin/HEAD` names, which is the branch under review. Code that follows R8 fails C57.
- Why it matters: The review is refused either way, but the user is sent to edit the branch's own `trunk` setting instead of fixing `origin/HEAD`.
- Suggested response: Check origin's default branch before the trunk ref, and change the order in R8.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-038: The check for `review.rounds` also catches a trunk file wfctl can't read

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md` R7: `review_start_cmd` refuses when `trunk_rounds` returns a warning, and `trunk_rounds` doesn't change
  - `plan.md` § How `review start` changes: this is part of step 1, before the groups are read
  - `contracts/cli.md` has one message for it, about `review.rounds`
  - `test-plan.md` § Cases C22 and C51, which expect today's message naming the file
- Finding: `trunk_rounds` returns a warning for three problems, not one. In a throwaway repository, it returned one for an invalid `review.rounds`, for a `wfctl.json` that isn't valid JSON, and for a `review` key that's a list. Step 1 would refuse the last two before the group check gives today's message. The warning's own text also ends with "wfctl uses the default of 4", which is false once the command refuses.
- Why it matters: The user could be told to fix `review.rounds` when the file doesn't parse. C22 would fail with either text.
- Suggested response: Check `review.rounds` after the groups are read, or refuse only for that problem, and use the contract's text.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-039: `config review --show-origin` names the wrong source for a group the branch doesn't list

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-007: the command must name the trunk when a count comes from it
  - `contracts/cli.md` § `wfctl config review --show-origin`: the source is `origin/main` only "when the trunk's count replaced the branch's", and otherwise `wfctl.json`
  - `spec.md` FR-020, and `data-model.md` § Applying the minimum, item 1
  - `test-plan.md` § Cases C32, which covers only a lowered count
- Finding: When the branch doesn't list a group, its count comes from the trunk, but nothing was replaced. FR-007 asks for the trunk, and the contract says `wfctl.json`.
- Why it matters: The user would look for the count in a file that doesn't have it.
- Suggested response: Say that the source is `origin/main` whenever the trunk supplies the count, and add this group to C32.
- Corroborated by: requirements and traceability
- Repeats: PR-021 (source of a count is unclear)

### PR-040: The panel skill doesn't say how a reviewer opens a plugin's rubric

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/cli.md`: a plugin's line is `rubric: <plugin>:<skill>`, which isn't a path
  - `plan.md` § Order of work, step 4, item 4: both places "give the path on the `rubric:` line"
  - `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, the first dispatch instruction: don't invoke "a Skill with any group's skill name"
  - `spec.md` FR-012
- Finding: A reviewer given `agent-skills:review` has no file to open, and the skill tells it not to load the rubric by name. None of the seven listed edits covers this.
- Why it matters: The review starts, and the reviewer has to guess how to read its rubric. This is already true today, but the change adds a line and a warning for this rubric without saying how to use it.
- Suggested response: Add an edit that says a `<plugin>:<skill>` value is loaded as that plugin's skill, and check it in C37.
- Corroborated by: requirements and traceability
- Repeats: PR-018 (skill text is incomplete)

### PR-041: A link to a file the trusted skill doesn't have goes unreported

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md` § Which text is a link to a skill: if the copy has the skill's folder, "wfctl follows it". It says nothing about a linked file that's missing
  - `data-model.md` § Comparing with the worktree: a file only the worktree has doesn't count as a difference
  - `test-plan.md` § Cases C33, which checks linked files only for the shipped skills
- Finding: Suppose the trunk's rubric links to `../house-rules/references/limits.md`. The trunk tracks `house-rules` without that file, and the worktree has it untracked. The skill has a trusted copy, so the review starts. The link is broken in the copy, and nothing warns.
- Why it matters: The reviewer misses part of the rubric. The only file with that name is the one the agent can edit. The trunk has to hold the broken link already, so a branch can't create it.
- Suggested response: Say what happens. The smallest choice is to refuse and name the file, as for a missing skill, or to warn and record it.
- Corroborated by: adversarial implementation and verification, security and reliability
- Repeats: PR-013 (linked text with no trusted copy)

### PR-042: The effect on a repository with wfctl in its own virtual environment isn't stated

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `README.md` gives `pip install` as a way to install wfctl
  - `review-panel-from-trunk` § Decision: a package inside the worktree under review doesn't count
  - `design.md` § Effect on existing repositories, which lists seven effects and not this one
  - `spec.md` User Story 4 and SC-004
- Finding: If wfctl is installed in a `.venv` inside the checkout under review, its skills never count. Most projects ignore `.agents/`, so `security` and `code` then have no trusted copy, and every review is refused. The accepted record leads to this, but User Story 4 says a repository with default settings sees no change.
- Why it matters: Reviews in such a repository stop on the next upgrade, and no document or release note warns the user.
- Suggested response: Add it to the list in `design.md` and to the release note, with the fix, which is to install wfctl outside the project. PR-035 covers the message itself.
- Corroborated by: requirements and traceability

### PR-043: The suggested override can't work in a group with one model

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md`, the refusal for a missing required model: `wfctl config review security -a codex -c 0 -b`
  - `wfctl/evidence/_overrides.py` `_check_sizes`
  - `spec.md` FR-004
- Finding: If the trunk's group lists only the missing model, dropping it leaves no reviewers. A run of `change_overrides` for such a group refused with "that leaves 'rabbit' with 0 reviewers; a group has 1 to 20".
- Why it matters: `AGENTS.md` gives a CodeRabbit group as its example of a first group, and such a group can easily have one model. The user follows the printed command and gets a second refusal.
- Suggested response: Print the drop command only when another model is left in the group. Otherwise, show a command that adds a replacement first.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md § Order of work, step 1 | covered |
| FR-003 | plan.md § Order of work, step 1 | covered, with PR-029 |
| FR-004, FR-005 | plan.md § Order of work, step 2 | covered, with PR-028 and PR-043 |
| FR-006 | plan.md § Order of work, step 1 | covered, with PR-030 |
| FR-007 | plan.md § Order of work, step 1 | PR-025, PR-039 |
| FR-008 | plan.md § Order of work, step 1 | covered |
| FR-009, FR-010, FR-011 | plan.md § Order of work, step 3 | PR-023, PR-024, PR-026, PR-034, PR-035, PR-036, PR-041 |
| FR-012, FR-013 | plan.md § Order of work, step 3 | PR-040 |
| FR-014 | plan.md § Order of work, step 2 | PR-037, PR-038 |
| FR-015 | plan.md § Order of work, step 1 | covered |
| FR-016 | plan.md § Order of work, step 3 | PR-031 |
| FR-017 | plan.md § Order of work, step 4 | covered |
| FR-018 | plan.md § Order of work, step 2 | covered |
| FR-019 | plan.md § Order of work, step 4 | PR-023, PR-032, PR-040 |
| FR-020 | plan.md § Order of work, step 1 | PR-027 |
| SC-001, SC-002 | plan.md § Order of work, steps 1 and 3 | covered, with PR-027 |
| SC-003 | plan.md § How `review start` changes, step 7 | covered |
| SC-004 | research.md R9 | PR-042 |
| SC-005 | plan.md § Performance Goals | covered by C38 |

## Assumptions challenged

- A reviewer follows a `../` link from the file that holds it. The spec and the design record both state this, and only a live scenario can check it. That run needs the maintainer's agreement first.
- `git cat-file --batch` returns a file as committed. The record says a test repository showed this, and this review didn't repeat it. `git replace` could change what it returns, but `commit_range` already refuses a repository with replace refs before a run is written.
- The worktree's file has the same bytes as the trunk's when nobody edited it. That's false in a repository that tracks its skills and checks them out with other line endings, such as with `* text eol=crlf`. There, the warning would print on every review. No document mentions it, and wfctl's own defaults don't cause it.
- `origin/HEAD` names origin's default branch. Someone can point it at another pushed branch, and wfctl would read the trunk's settings there. `642-origin-head-trusted-on-full-fetch` already describes this limit, and the threat model doesn't cover an agent that sets out to deceive the review.
- A skill's name holds only lowercase letters, digits, and hyphens. A link to a skill named another way isn't checked. wfctl already refuses such a name for a group's `skill`.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The minimum applies in one function before the overrides, so all four commands show the same panel and a smaller panel the maintainer agreed to still works.
- `untrusted_trunk` is one function that names each reason, and `review_trunk` doesn't change, so `wfctl status` and the worktree guard keep working in those clones.
- The link rule comes with evidence from the shipped skills, and this review got the same numbers with its own script.
- The refusals come before the round is counted, and `run.json` is written last.
- The spec, the design records, and the contract all say that the saved copy doesn't show what a reviewer read.
- Every addition traces to a requirement or an accepted record. The simplicity lens found nothing to remove, and the empty Complexity Tracking table is consistent with that.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

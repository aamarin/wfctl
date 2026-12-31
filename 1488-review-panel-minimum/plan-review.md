# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 055a036b720c83c69ad1dac1b5a9365496ad5cd0 | technical strategy |
| spec.md | 5e8fc47ac6a9365ca0b568d051b7687c4aae7a5b | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20 | design-record index |
| docs/architecture/design/1488-minimum-before-overrides.md | 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | e2a244422ebeaa5242d615dad269d56c5bbad7fd | design record |
| docs/architecture/review-panel-from-trunk.md | 4ca47b08b9e3d18d378a5169b926bc7a90159a40 | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | accepted record, testing policy |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | proposed design record |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e | accepted design record |
| docs/architecture/design/install-origin-parsed-once.md | 5f765c1dbbd4cb6be04f31a98d3b7cd825438f27 | proposed design record |
| research.md | 458640c02cd8034ba49214ee575a525cd4211924 | planning evidence |
| data-model.md | 0dc7cb7c221436b5774fdafbae2be5d859c3e33b | data model |
| contracts/cli.md | 7e0abfc6499f60dbafb2020cd73d4100b1bd3e2e | command output contract |
| quickstart.md | 58cb963b47866d4a2002057fc15c2e404d6b06e4 | walkthroughs |
| agreed-scope.md | f7a5e3b53677ee180a2f5ca64f69363929309f00 | agreed issue text |
| test-plan.md (planned part) | 331c1c9efb5ec112417839e034cfd0b78419fee9 | test plan |
| testing-review.md | 047200b585fb4b621feb2b6ebb3a02895d266af9 | testing review |
| plan-review.plan.md | 9e9c852cd7810d80724c997cd2c367541806add9 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability ran, since the change is a security control with a threat model. Dependency and feasibility ran for pip, uv, and git, which the new package rule depends on
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, `agreed-scope.md`, the planned part of `test-plan.md`, `testing-review.md`, `review-panel-from-trunk`, and `1488-run-saves-trusted-skills`. Each was read in full, and the whole of `plan.md` was reviewed against it. `install-origin-parsed-once` is a new input, since the plan extends the module it describes
- Existing code inspected: `wfctl/install/_provenance.py`, `wfctl/install/_bundle.py`, `wfctl/_review.py` (trunk lookup, `trunk_rounds`, `is_commit`, `_availability`, `start`, `method`), `wfctl/_review_config.py`, `wfctl/evidence/_overrides.py`, `wfctl/evidence/_folders.py`, `wfctl/session/_reports.py`, `offline_git` in `wfctl/core/_paths.py`, and `_declared_groups_or_exit` and `review_start_cmd` in `wfctl/cli.py`
- Code run: wfctl was installed from this branch with pip 26.3.1 and uv 0.13.12 in throwaway environments. Each install was then broken and repaired with the commands in `contracts/cli.md`. PR-051 to PR-053 give the results. The two override commands for a group with one model were also run through `change_overrides`, and they work
- `wfctl scope check`: the issue matches the agreed scope, and 16 of 16 agreed criteria have an obligation in the test plan
- Reviewers: one agent ran every lens in sequence. It didn't write the plan
- Not filed: in `spec.md`, FR-011 starts on the same line as the end of FR-010, so it doesn't show as its own item. A line break fixes it

## Summary

BLOCKER: 0
MAJOR: 5
MINOR: 6

No BLOCKER findings identified in this review. All 43 earlier findings are fixed. Seven of the 11 open findings carry gaps the testing review found in the test plan (PR-044 to PR-050). The other four are about the new rule for the installed package (PR-051 to PR-054). In PR-051, the reinstall command `review start` prints fails for two kinds of broken install.

Earlier fixes led to all 11. PR-049 comes from the fix for PR-025, which added C71. The other ten come from the maintainer's new package rule, which followed from PR-042.

Three `Repeats` families have three or more fixed findings: PR-008, PR-009, and PR-019. `plan.md` § Reassessment has a subsection for each, with the five answers and a choice. It also says that a new finding of the PR-009 or PR-019 kind in this round goes to the maintainer. PR-045, PR-047, PR-048, and PR-050 repeat the first kind, and PR-051 repeats the second.

## Findings

### PR-001: TR-001, no case covers a trusted rubric that links to a skill with no trusted copy

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001, now fixed
  - `test-plan.md` § Obligations O38, and § Cases C52 and C53
- Finding: The earlier test plan had no case for this refusal.
- Why it matters: Code that skipped a missing linked skill would have passed every case.
- Suggested response: Fixed. A linked skill that the package ships and can't supply is a separate finding, PR-044.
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
- Suggested response: Fixed. Each refusal from R1 to R14 in `contracts/cli.md` names a case that uses the shared helper.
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
- Suggested response: Fixed. C33 checks every file in the copy, and C34 includes a group named `rubric`.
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
- Suggested response: Fixed. C14 gives the package, the trunk, and the branch different text, and C55 checks that the copy holds exactly the trunk's regular files.
- Corroborated by: testing review

### PR-005: TR-005, the list of existing tests keeps a result that contradicts FR-020 and is incomplete

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-005, now fixed
  - `test-plan.md` § Cases, the list of existing tests, items 1, 6, and 7
  - `tests/test_review_cli.py`, which holds every test the list names
- Finding: The earlier list kept an outdated result and left out two tests.
- Why it matters: An agent following the list would have changed the code to fit an outdated test.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-006: TR-006, no case covers a trunk that doesn't list the group while the branch asks for less

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006, now fixed
  - `test-plan.md` § Cases C26, with three kinds of trunk
  - `data-model.md` § Applying the minimum
- Finding: The earlier C26 covered only a trunk with no `wfctl.json`.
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
- Suggested response: Fixed.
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
- Suggested response: Fixed. Each of the six names the missing check.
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
  - `research.md` R8, cases 4 and 5
  - `spec.md` FR-014, and `plan.md` § How `review start` changes, step 1
  - `contracts/cli.md` R4 and R5
  - `test-plan.md` § Cases C56 and C57
- Finding: The earlier plan refused only when `review_trunk` returned no `source`, which missed both clones.
- Why it matters: The panel, the rubric, and the commands could have come from a branch the agent can commit to.
- Suggested response: Fixed.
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
- Suggested response: Fixed.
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
- Suggested response: Fixed.
- Corroborated by: security and reliability, adversarial implementation and verification

### PR-014: The plan doesn't define which text counts as a link to another skill

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Which text is a link to a skill, with its table
  - `test-plan.md` § Cases C54
- Finding: The earlier documents gave two link forms and no rule for any other `../` path.
- Why it matters: A wrong match refuses the whole review.
- Suggested response: Fixed.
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
  - `contracts/cli.md` R9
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
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-018: The plan leaves out some skill text that the change makes wrong or incomplete

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Order of work, step 4, items 1 to 8
  - `test-plan.md` § Policy, and § Cases C37 and C66
- Finding: The earlier plan didn't list the edits for a refusal, for asking a reviewer again, or for `reviewing-security`.
- Why it matters: A reviewer asked a second time could have been sent to text the agent can edit.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-019: A repository with no `origin` gets a fix that can't work

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R8, case 1, and `contracts/cli.md` R1, with commands that add a remote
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
  - `data-model.md` § Applying the minimum
- Finding: The earlier plan didn't say where `apply_overrides` gets the sources.
- Why it matters: Working the source out twice is what the design record avoids.
- Suggested response: Fixed.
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
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011, now fixed
  - `test-plan.md` § Obligations O49, and § Cases C5, C13, C21, and C64
- Finding: No earlier case checked the path `review start` prints.
- Why it matters: Code that saved the right copy and printed the worktree's path would have passed.
- Suggested response: Fixed. C13 follows the line to the saved copy, and the other three check the worktree's file and the plugin's name.
- Corroborated by: testing review, security and reliability
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-024: TR-012, C34 relies on a command that doesn't list reports

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-012, now fixed
  - `test-plan.md` § Cases C34, and `1488-run-saves-trusted-skills` § Verification, item 5
  - `wfctl/evidence/_folders.py` `_has_reports` and `wfctl/session/_reports.py` `_private_reports`, which both call `is_private_report`
- Finding: The earlier case and the design record named `wfctl store reviews`, which never lists a report.
- Why it matters: The case couldn't be written as described.
- Suggested response: Fixed. Both now name the function and the count `wfctl store state` prints.
- Corroborated by: testing review
- Repeats: PR-003 (link and report check)

### PR-025: TR-013, no case runs the other commands in a clone whose trunk can't be trusted

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-013, now fixed
  - `test-plan.md` § Obligations O53, and § Cases C71
- Finding: No earlier case ran the other three commands in such a clone.
- Why it matters: Code that puts the new check in `_declared_groups_or_exit` would have passed.
- Suggested response: Fixed by C71. How C24 sets up its clone is a separate finding, PR-049.
- Corroborated by: testing review
- Repeats: PR-012 (other panel commands stop working)

### PR-026: TR-014, nothing covers a start that stops while writing `rubric/`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-014, now fixed
  - `test-plan.md` § Obligations O50, and § Cases C67
- Finding: No earlier obligation or case covered step 8 of `plan.md` § How `review start` changes.
- Why it matters: A run could have existed with no rubric or part of one.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-027: TR-015, no case checks the rubric of a group the branch doesn't list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-015, now fixed
  - `test-plan.md` § Cases C48 and C49, where the trunk names a rubric in place of `reviewing-security`
- Finding: The earlier cases checked only the panel and the warning.
- Why it matters: Code that restores the reviewers and not the rubric would have passed.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-028: TR-016, two combinations of who asks for a missing model have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-016, now fixed
  - `test-plan.md` § Obligations O52, and § Cases C69 and C70
  - `contracts/cli.md` R13, the message for a model with no command
- Finding: The earlier plan had no case for either combination, and no message for the first.
- Why it matters: Code could have run a smaller panel in the first case and refused the second.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-029: TR-017, C6 already passes, and the "as committed" line has no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-017, now fixed
  - `test-plan.md` § Cases C6
- Finding: The earlier C6 could pass before the change.
- Why it matters: The author couldn't have seen it fail first.
- Suggested response: Fixed. C6 checks the order of the two warnings, and that the override's line says "1 claude reviewer instead of 2".
- Corroborated by: testing review
- Repeats: PR-008 (case can't fail first)

### PR-030: TR-018, C30 can pass on today's check, and skips the other three commands

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-018, now fixed
  - `test-plan.md` § Cases C30: the branch's file "lists only 9 on another model", and all four commands run
- Finding: The earlier case could be built so that today's check refuses it.
- Why it matters: Such a test would never reach the new check.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-008 (case can't fail first)

### PR-031: TR-019, C28 doesn't tell a trunk rubric from a package rubric

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-019, now fixed
  - `test-plan.md` § Cases C28, with one run from each source
- Finding: No earlier case checked the source `trunk` or `package`.
- Why it matters: Code that records every copy as `package` would have passed.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-032: TR-020, the list of existing tests leaves out two panel skill tests

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-020, now fixed
  - `test-plan.md` § Cases, the two tests in `tests/test_review_fanout_skill.py`. Both exist
- Finding: The earlier list left out two tests that C37 contradicts.
- Why it matters: Deleting the first would have lost its check on a Skill named `code-review`.
- Suggested response: Fixed. The plan says that check stays.
- Corroborated by: testing review
- Repeats: PR-005 (list of existing tests is incomplete)

### PR-033: TR-021, the completion criteria name one of the five commands the policy requires

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-021, now fixed
  - `test-plan.md` § Completion criteria: "`uv run wfctl verify` passes"
- Finding: The earlier criteria left out four required checks.
- Why it matters: They could all have been met while a required check failed.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-034: TR-022, no case checks which skill the warning names

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-022, now fixed
  - `test-plan.md` § Cases C15 and C16
- Finding: The earlier cases said only that there's a warning.
- Why it matters: A warning that always names the rubric would have passed.
- Suggested response: Fixed. C15 also edits a skill the rubric reaches only through another one.
- Corroborated by: testing review
- Repeats: PR-009 (case leaves out part of the outcome)

### PR-035: TR-023, a wfctl package inside the worktree has no refusal message

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-023, now fixed
  - `contracts/cli.md` R10, with five reasons and a fix
  - `test-plan.md` § Cases C29, C75, and C76
- Finding: The closest earlier message said wfctl doesn't ship the skill, which was false.
- Why it matters: The user would have been told nothing about the package that caused the refusal.
- Suggested response: Fixed. Whether R10's command works is a separate finding, PR-051.
- Corroborated by: testing review
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-036: TR-024, no case has an absolute path that contains `.agents/skills/<name>`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-024, now fixed
  - `data-model.md` § Which text is a link to a skill, form 1: "Nothing but `./` can come before it as part of the same path"
  - `test-plan.md` § Cases C54
- Finding: The earlier rule matched an absolute path that the design record says to ignore.
- Why it matters: wfctl could have refused a review over such a path.
- Suggested response: Fixed.
- Corroborated by: testing review, adversarial implementation and verification
- Repeats: PR-014 (link rule is incomplete)

### PR-037: The order of the trunk checks gives C57's clone the wrong message

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R8 and `contracts/cli.md` R4 and R5: origin's default branch is checked before the trunk ref
  - `test-plan.md` § Cases C57
- Finding: The earlier order printed a fix that doesn't help in that clone.
- Why it matters: The user would have been sent to edit the branch's own `trunk` setting.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-038: The check for `review.rounds` also catches a trunk file wfctl can't read

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R7: the check runs "once the groups are read", with its own text
  - `plan.md` § How `review start` changes, step 2, and `contracts/cli.md` R6 and R7
  - `wfctl/_review.py` `trunk_rounds`, which warns for the three problems R7 names
- Finding: The earlier order could have told the user to fix `review.rounds` when the file doesn't parse.
- Why it matters: The fix would have been for the wrong problem.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-039: `config review --show-origin` names the wrong source for a group the branch doesn't list

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/cli.md` § `wfctl config review --show-origin`: the source is `origin/main` "whenever `origin/main` supplied it, including for a group the branch doesn't list"
  - `data-model.md` § Applying the minimum, last paragraph
  - `test-plan.md` § Cases C32
- Finding: The earlier contract named `wfctl.json` for such a group.
- Why it matters: The user would have looked for the count in a file that doesn't have it.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability
- Repeats: PR-021 (source of a count is unclear)

### PR-040: The panel skill doesn't say how a reviewer opens a plugin's rubric

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` § Order of work, step 4, item 8
  - `test-plan.md` § Cases C37
- Finding: None of the earlier edits covered a `<plugin>:<skill>` value.
- Why it matters: The reviewer would have had to guess how to read its rubric.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability
- Repeats: PR-018 (skill text is incomplete)

### PR-041: A link to a file the trusted skill doesn't have goes unreported

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Which text is a link to a skill, the second and third rows of the table
  - `contracts/cli.md` R12, and `test-plan.md` § Cases C68
- Finding: The earlier rule followed the link and said nothing about the missing file.
- Why it matters: The only file with that name was one the agent can edit.
- Suggested response: Fixed. `review start` refuses when only the worktree has the file.
- Corroborated by: adversarial implementation and verification, security and reliability
- Repeats: PR-013 (linked text with no trusted copy)

### PR-042: The effect on a repository with wfctl in its own virtual environment isn't stated

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `review-panel-from-trunk` § Decision: the package "can be installed anywhere, including in the project's own `.venv`"
  - `spec.md` FR-022 and User Story 4, scenario 4
  - `design.md` § Effect on existing repositories, item 8
  - `test-plan.md` § Cases C74 and C72
- Finding: Under the earlier rule, reviews stopped in any project with wfctl in its own `.venv`, and no document said so.
- Why it matters: The user would have learned it only after an upgrade.
- Suggested response: Fixed. The maintainer changed the rule, so a normal install there now works, and the installs that still fail are listed.
- Corroborated by: requirements and traceability

### PR-043: The suggested override can't work in a group with one model

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/cli.md` § R13 and R14: "The message then gives two commands, and the first adds a replacement"
  - `test-plan.md` § Cases C7
  - A run of `change_overrides` with both commands, which left two Claude reviewers
- Finding: The earlier message gave only the drop command, which wfctl refuses in such a group.
- Why it matters: The user would have followed it and got a second refusal.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-019 (refusal gives a fix that can't work)

### PR-044: TR-025, no case breaks a skill the rubric links to

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-025
  - `test-plan.md` § Obligations O38 and O57, and § Cases C52 and C76
  - `spec.md` FR-010
  - `data-model.md` § Which text is a link to a skill: "If the package ships the skill and can't supply it, and the trunk doesn't track it, any path to it is a link with no trusted copy"
- Finding: C76 breaks a file of the rubric, or of "a skill the rubric doesn't lead to". C52 and C53 cover a linked skill that nobody ships. No case covers a linked skill that the package ships and can't supply. The fix for PR-042 added this rule.
- Why it matters: Code that leaves the changed skill out of the copy and applies only the table's rows passes every case. If the worktree has no copy, it ignores a `../` link to that skill, and the review starts with instructions missing. Otherwise, it prints R11's message and tells the user to commit the skill instead of reinstalling wfctl.
- Suggested response: Add a setup to C76 that changes a file of a linked skill. The link is a `../` path that doesn't end in `SKILL.md`, and the worktree has no copy. Check R10's reason, and that the message names the rubric, the skill, and the file with the link.
- Corroborated by: testing review, security and reliability
- Repeats: PR-001 (linked skill with no trusted copy has no case)

### PR-045: TR-026, C76 leaves out two metadata failures

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-026
  - `test-plan.md` § Obligations O57, and § Cases C76
  - `data-model.md` § When the installed package can supply a skill: "There's no metadata for the wfctl that's running", and "`direct_url.json` doesn't match its own hash there"
  - `wfctl/install/_provenance.py` `read`, which calls `distribution("wfctl")`
- Finding: No case has a running wfctl with no metadata of its own, or a valid `direct_url.json` that was changed after the install. The fix for PR-042 added both rules.
- Why it matters: `read` finds the metadata by name and doesn't check that it belongs to the running code. Code that keeps that lookup can judge one copy of wfctl by another copy's metadata. Code that never compares the hash of `direct_url.json` passes too, and the check for a package built from the branch depends on that file.
- Suggested response: Add both to C76. Use a package folder with no metadata, once alone and once beside the metadata of a wfctl installed somewhere else. Then change the URL in a valid `direct_url.json` and leave `RECORD` as it is.
- Corroborated by: testing review. This review read `read`
- Repeats: PR-034 (case leaves out part of the outcome)

### PR-046: TR-027, no case records the source through a symbolic link

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-027
  - `test-plan.md` § Cases C29 and C75, and § Failure families, P1
  - `data-model.md` § When the installed package can supply a skill: "Paths are compared after symbolic links are followed"
- Finding: C29 and C75 test a folder inside the checkout and one outside it, and never a path that goes through a symbolic link. The fix for PR-042 added this rule.
- Why it matters: Git returns the checkout's real path, and `direct_url.json` can hold the path the user typed. If wfctl compares the two as text, a wfctl built from the checkout looks as if it came from somewhere else. It then supplies the branch's rubric with no warning (T18).
- Suggested response: Record the source through a symbolic link to the checkout in one setup of C75, and the editable folder in one setup of C29. Both refuse. Name both cases in the P1 row.
- Corroborated by: testing review, security and reliability

### PR-047: TR-028, no case checks which reinstall command is printed

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-028
  - `test-plan.md` § Obligations O56 and O57, § Cases C72, C75, and C76, and the sentence after the "Refuses cleanly" list: "item 5 restores the package's files and metadata as the printed command would"
  - `contracts/cli.md` § R9 to R12, items 2 and 3 under the reinstall command
  - `quickstart.md` § wfctl installed inside the checkout, steps 1 and 2
- Finding: The contract gives the command a pip form and a uv form, and sometimes a commit. C75 and C76 don't say which installer or source the package has, and their helper restores the files itself. C72 doesn't say which form it runs. The fix for PR-042 added these commands.
- Why it matters: Code that always prints the uv command with the default address passes. A user who installed wfctl with pip may not have uv. A project that pins a commit would be moved to another version.
- Suggested response: Have C76 change a file in an install made by pip and in one made by uv, each with a commit in its metadata, and check the exact command. In C72, run the printed command for a pip install too.
- Corroborated by: testing review, dependency and feasibility. PR-051 shows two printed commands that fail
- Repeats: PR-034 (case leaves out part of the outcome)

### PR-048: TR-029, nothing checks what the release note says

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-029
  - `spec.md` FR-021: "`docs/reference.md` and the release note MUST say when an installed wfctl can't supply the rubrics, and MUST give the command that reinstalls it"
  - `test-plan.md` § Obligations O55, § Cases C73, and § Completion criteria
- Finding: O55 and C73 cover only `docs/reference.md`. `uv run wfctl verify` checks that the branch adds a note, not what it says. The fix for PR-042 added FR-021.
- Why it matters: The release note is where a user learns, before upgrading, that a review can now refuse to start. Every case and criterion passes with a note that leaves this out.
- Suggested response: Have C47 also read `changes/1488.change.md` and check both points. A permanent test wouldn't work, since the release removes the note.
- Corroborated by: testing review, requirements and traceability
- Repeats: PR-034 (case leaves out part of the outcome)

### PR-049: TR-030, C24's clone can be read as one where C71 can't pass

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-030
  - `test-plan.md` § Cases C24 and C71
  - `wfctl/_review.py` `trunk_refs`, which refuses with "the trunk branch is {local}, the branch under review"
- Finding: C24 says "the branch's `trunk` names its own local branch", which can mean the branch under review. `review groups` and `relay` already refuse in that clone, and C71 expects them to work. The fix for PR-025 added C71.
- Why it matters: The author could remove a refusal that has to stay so that C71 passes.
- Suggested response: Have C24 say that `trunk` names another local branch, not the one under review.
- Corroborated by: testing review. This review read `trunk_refs`

### PR-050: TR-031, C77 doesn't check the copy's text and leaves `Fails before` blank

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-031
  - `test-plan.md` § Obligations O58, and § Cases C77
  - `wfctl/_review.py` `method`, which already records the version
- Finding: O58 says the older wfctl supplies the rubric. C77 doesn't say that the saved copy is checked, and isn't marked `yes`. The fix for PR-042 added this case.
- Why it matters: A test that checks only the start and the version passes today. It doesn't show that the older package supplied the rubric.
- Suggested response: Say that the copy holds the older package's text, and mark C77 `yes`.
- Corroborated by: testing review
- Repeats: PR-034 (case leaves out part of the outcome)

### PR-051: The reinstall command R10 prints can't repair three kinds of broken install

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md` § Refusals of `wfctl review start`, rule 3: "wfctl prints a fix only if it works in that situation"
  - `contracts/cli.md` § R9 to R12, the reinstall command and items 2 and 3 under it
  - `spec.md` User Story 4, scenario 5: "Once the user runs it, the review starts"
  - `research.md` R14, "The fix", which tested the command only after an edit to a file
  - `plan.md` § Reassessment, PR-019: "The table and the helper cover every refusal"
  - pip 26.3.1 and uv 0.13.12, run in throwaway environments with the contract's flags
- Finding: The command works after a file is changed, but not for these three installs. The fix for PR-042 added it:
  1. **pip, with no `RECORD`.** `pip install --force-reinstall --no-deps --no-cache-dir` exits 1 with "Cannot uninstall wfctl 0.38.0", because "no RECORD file was found". `--ignore-installed`, the flag pip suggests, worked.
  2. **uv, with a `direct_url.json` that isn't valid.** `uv pip install --reinstall-package wfctl --no-cache` exits 2 with "Failed to read metadata from", and leaves the file as it is.
  3. **No `RECORD`, and the source is a commit on the branch.** The metadata check comes first, and item 3 then puts "the commit wfctl was installed from" in the address. That reinstalls the branch's own build, so the next start refuses with the reason about the commit.
- Why it matters: The user runs the printed command and still can't start a review. The planned tests don't show it, because their helper restores the files itself, and C72 breaks only a file.
- Suggested response: Print a command that works for each reason. For a pip install with no `RECORD`, use `--ignore-installed`. For a `direct_url.json` that isn't valid, have the user delete that file first, and test that the uv command then works. Name the original commit only if it passes the source check. Run each form once before the contract is final.
- Corroborated by: dependency and feasibility, adversarial implementation and verification
- Repeats: PR-043 (refusal gives a fix that can't work)

### PR-052: The source rule doesn't say what a local Git address inside the checkout counts as

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md` § When the installed package can supply a skill: "The source is a folder or file inside the checkout, or a commit that this repository has and the trunk doesn't"
  - `test-plan.md` § Cases C75: the review starts when the source is "a commit on the trunk, a commit this repository doesn't have"
  - `research.md` R14, first table: for `git+file://<checkout>@<branch>`, the source is "The branch's commit"
  - `wfctl/install/_provenance.py` `checkout`, which returns None for a Git source
  - An install from a Git repository at `vendor/wfctl` in a throwaway checkout. Its `direct_url.json` had a `file://` address inside the checkout and a commit the outer repository doesn't have
- Finding: A package installed from a local Git address has both a folder and a commit in its metadata. The first half of the rule refuses the `vendor/wfctl` install, since its folder is inside the checkout. C75 accepts it, since this repository doesn't have the commit. The two also disagree about `git+file://<checkout>` at a commit on the trunk. The fix for PR-042 added this rule.
- Why it matters: Code that follows C75 accepts a rubric from a repository the agent can commit to, inside the checkout. This isn't one of the four accepted limits. It takes a nested repository, a commit in it, and an install from its full local path, so an ordinary install doesn't reach it. That's why this is MINOR.
- Suggested response: Say that a local Git address counts as inside the checkout when its repository is a nested one there. For the checkout's own repository, only the commit decides. Add the nested repository to C75.
- Corroborated by: security and reliability, adversarial implementation and verification

### PR-053: The commit check can use the network in a partial clone

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-022: the package can supply the copy "without network access"
  - `data-model.md` § When the installed package can supply a skill: "neither needs the network"
  - `wfctl/_review.py` `is_commit`, which runs `git cat-file -e` and is the natural function to reuse
  - `offline_git` in `wfctl/core/_paths.py`: "In a partial clone, any call that reads an object can download it"
  - A throwaway clone made with `--filter=blob:none`, where `git cat-file -e` on a commit it doesn't have ran `git fetch origin` twice
- Finding: To check the source, wfctl asks whether this repository has the commit wfctl was installed from. In most projects it doesn't. In a partial clone, Git then tries to download the commit from `origin`. The fix for PR-042 added this check.
- Why it matters: Every `review start` in such a clone contacts `origin`, and can wait or ask for a login. C74 wouldn't show it, since its repository isn't a partial clone, and an error raised for Python's network calls doesn't stop Git.
- Suggested response: Say that this check runs with Git's downloads off, as `offline_git` does, and add a partial clone to C74.
- Corroborated by: dependency and feasibility

### PR-054: The plan doesn't say how wfctl knows which installer was used

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/cli.md` § R9 to R12: "If pip installed this wfctl, the command is `<python> -m pip install …`"
  - `data-model.md` § When the installed package can supply a skill: "wfctl reads two files that pip and uv write at install", which are `direct_url.json` and `RECORD`
  - `plan.md` § Source Code: `_provenance.py` "also returns the package's folder, its files' saved hashes, and the source's path"
- Finding: Neither file names the installer. pip and uv write it to a third file, `INSTALLER`, which no planning document mentions. The documents also don't say which command prints when the metadata is gone, or when another tool installed wfctl. The fix for PR-042 added the two forms.
- Why it matters: The implementer has to work out the source of this value. If it's guessed wrong, a user who has only pip gets a uv command.
- Suggested response: Name `INSTALLER` in `data-model.md` and in the `_provenance.py` line of `plan.md`. Say which command prints when wfctl can't tell.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md § Order of work, step 1 | covered |
| FR-004, FR-005 | plan.md § Order of work, step 2 | covered |
| FR-006, FR-008, FR-015, FR-020 | plan.md § Order of work, step 1 | covered |
| FR-007 | plan.md § Order of work, step 1 | covered, with PR-049 |
| FR-009, FR-011, FR-012, FR-013, FR-016 | plan.md § Order of work, step 3 | covered |
| FR-010 | plan.md § Order of work, step 3 | PR-044 |
| FR-014, FR-018 | plan.md § Order of work, step 2 | covered |
| FR-017, FR-019 | plan.md § Order of work, step 4 | covered |
| FR-021 | plan.md § Order of work, step 4 | PR-048, PR-050 |
| FR-022 | plan.md § Order of work, step 3 | PR-044, PR-045, PR-046, PR-047, PR-051, PR-052, PR-053, PR-054 |
| SC-001, SC-003 | plan.md § Order of work, steps 1 and 2 | covered |
| SC-002 | plan.md § Order of work, step 3 | PR-044, PR-045, PR-046 |
| SC-004 | research.md R9 and R14 | covered by C40 and C74 |
| SC-005 | plan.md § Performance Goals | covered by C38 |

## Assumptions challenged

- pip and uv save a hash for `direct_url.json` and for every skill file. Installs with both confirmed it. pip also lists compiled files with no hash, as `research.md` R14 says, and uv lists none.
- An editable install saves no hashes for the skills. The `.venv` of this worktree confirmed it. Its `RECORD` lists only the metadata and the import hook.
- wfctl can tell that metadata belongs to the running code. Today it looks the metadata up by name. PR-045 covers this.
- A reviewer follows a `../` link from the file that holds it. The spec and the design record both state this, and only a live scenario can check it. That run needs the maintainer's agreement first.
- The worktree's file has the same bytes as the trunk's when nobody edited it. That's false in a repository that tracks its skills and checks them out with other line endings. There, the warning would print on every review. wfctl's own defaults don't cause it.
- The four limits the maintainer accepted are an older wfctl (T21), a package built into a folder outside the checkout (T22), a file changed together with its hash (T23), and an editable install outside the checkout. The plan agrees with all four, and nothing in it depends on #658's isolated mode.

## Reviewer disagreement

- Between two inputs, not two reviewers: `data-model.md` refuses any folder inside the checkout, and also says a package built from another worktree "isn't built from this branch". They conflict when a worktree sits inside the `main` checkout and the review runs in that checkout. The testing review noted this and didn't count it as a gap, since refusing is the safe result. This review agrees.

## Strengths worth preserving

- The source check finds a package built from the branch, which hashes alone can't. The installs this review made matched `research.md` R14.
- `_provenance.py` only reports facts, and `_rubric.py` decides. This keeps the import rule intact and the decision in one place.
- wfctl hashes the same bytes it copies, so a file can't change between the check and the copy.
- The checks run for each skill, so one changed file doesn't stop a review that never reads it.
- The refusals are in one ordered table, and each row names its case.
- The spec, the records, and the contract all say that the saved copy doesn't show what a reviewer read.
- Every addition traces to a requirement or an accepted record. The simplicity lens found nothing to remove.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

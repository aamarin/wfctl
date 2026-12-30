# Testing review: Reviews run at least the panel and rubric main asks for

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | e91008db6c399ca77e8df4871be0c468de9ac7ce | test plan |
| design.md | 2a49cf721f5c0ca7b6c774d937cb0ecef5c2aa6e | design |
| spec.md | 73c97a9287fd71b5752739df85b9bb5c2c151562 | requirements |
| plan.md | 9e9c852cd7810d80724c997cd2c367541806add9 | implementation plan |
| research.md | f2572e6493307bf4d7eee89ce323d8c6bb882667 | research |
| data-model.md | d78c8c79e185217c7252db508476c59dfb299098 | data model |
| quickstart.md | fb2ca0afc215b6085b15c4d21a8b08f2214d6b7a | walkthroughs |
| contracts/cli.md | 801a9d89c530c42323e84783dd2a292ad3101540 | command output contract |
| agreed-scope.md | 2f74e728975a81c2b279f5948078f334a07ae44b | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/review-panel-from-trunk.md | 597445f8dd1af58216a214ff88ed0e603a9ab49d | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/design/1488-minimum-before-overrides.md | 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | aede9eff1270ba4cb9c77072cfacf04712dce165 | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 61bcbee8a9a82c1d241a213ae7ee22d00c732e32
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O12, C20
- Evidence: test-plan.md § Obligations and § Cases had nothing for a trusted
  rubric that links to a skill with no trusted copy, which spec.md FR-010 and
  `review-panel-from-trunk` refuse.
- Why it matters: code that skips a missing linked skill would pass every case,
  and the reviewer would read the worktree's copy.
- Response: fixed by O38 with C52 and C53. C52 tests both link forms with an
  untracked copy in the worktree, and checks that the message names the rubric,
  the skill, and the file with the link. C53 tests a second link.

### TR-002 · MAJOR · fixed

- About: O5, O12, O14, O17, O19, O20, C8
- Evidence: test-plan.md § Cases checked only the refusal in C7 for writing no
  run and using no round. contracts/cli.md states that rule for every refusal.
- Why it matters: a refusal placed after the round is counted would use up the
  branch's rounds.
- Response: fixed by O37 and the "Refuses cleanly" helper, which checks the exit
  code, the runs folder, and the round count. Every refusal in contracts/cli.md
  now has a case that uses it.

### TR-003 · MAJOR · fixed

- About: O22, C15, C33, C34, P1
- Evidence: test-plan.md § Cases C33 checked only the rubrics' own links, and C34
  didn't check that reports are still counted.
- Why it matters: a second link could still lead to the worktree, and a group
  named `rubric` could lose its reports.
- Response: fixed. C33 checks every file in the copy, including `references/`,
  and the two forms that stay unchanged. C34 includes a group named `rubric`.
  This review ran a script over the 50 shipped skills. Every link to another
  skill leads to a file or folder that exists, so C33 can pass as written. The
  commands C34 names are a separate gap, TR-012.

### TR-004 · MAJOR · fixed

- About: O9, O12, C14, C19
- Evidence: test-plan.md § Cases had no trunk skill whose text differs from the
  package's, and nothing for replacing a skill as a whole.
- Why it matters: code that prefers the package, or mixes files from both, would
  pass every case.
- Response: fixed by O40 with C55 and C60, and by C14, where the package, the
  trunk, and the branch each have different text. C55 also covers a symbolic
  link beside `SKILL.md`.

### TR-005 · MAJOR · fixed

- About: O35, and the list of existing tests under Cases
- Evidence: test-plan.md § Cases kept a result that contradicts spec.md FR-020,
  and left out tests this change affects.
- Why it matters: an agent that follows the list would change the code to fit an
  outdated test.
- Response: fixed. This review read the tests in the list, and each description
  matches its test. Item 1 now expects one reviewer, items 6 and 7 are the two
  missing tests, C65 keeps the warning that no reviewer can run, and the plan
  says how to judge a failing test that isn't listed. Two tests in another file
  are a separate gap, TR-020.

### TR-006 · MAJOR · fixed

- About: O14, C26
- Evidence: test-plan.md § Cases C26 tested the default minimum only when the
  trunk has no `wfctl.json`.
- Why it matters: a branch in a repository with no `review` key could ask for one
  reviewer.
- Response: fixed. C26 now has all three kinds of trunk, and data-model.md says
  the minimum always includes `security` and `code`.

### TR-007 · MAJOR · fixed

- About: Policy, O26, C38, Completion criteria
- Evidence: test-plan.md § Policy named one of the files edited under
  `wfctl/agents/`.
- Why it matters: `testing-policy` requires the author to exercise each one.
- Response: fixed. Policy names the same three files as plan.md, C38 exercises
  them, and quickstart.md steps 5 and 6 give the steps.

### TR-008 · MINOR · fixed

- About: C23, C34
- Evidence: test-plan.md § Cases marked both `yes`, and part of each already
  passed before the change.
- Why it matters: the completion criteria ask for each `yes` case to be seen
  failing.
- Response: fixed. C23 covers only `review.rounds`, C51 holds the list and isn't
  marked, and C34 first checks that both runs have a `rubric/` folder.

### TR-009 · MINOR · fixed

- About: C1, C2, C3, C10, C31, C37
- Evidence: test-plan.md § Cases left out part of what the sources state in these
  six cases.
- Why it matters: a test written from the case would miss the message the user
  acts on.
- Response: fixed. C1 to C3 check the warning, C10 checks today's warning, C31
  checks that the message names the override, and C37 checks required and
  optional reviewers.

### TR-010 · MINOR · fixed

- About: O9, O15, C38, SC-001, SC-002
- Evidence: test-plan.md § Obligations didn't list C38 under O9 and O15, and no
  obligation named SC-001 or SC-002.
- Why it matters: a reader couldn't find what shows a success criterion.
- Response: fixed. A script compared every obligation with every case, and each
  reference goes both ways. All 20 requirements, 16 criteria, and 5 success
  criteria appear in `Source`.

### TR-011 · MAJOR · open

- About: O9, O12, O13, O26, C5, C13, C21, C28, C64
- Evidence: test-plan.md § Cases checks the text of the saved copy (C13 to C17)
  and the path in `run.json` (C28). No automated case checks the path `review
  start` prints. spec.md FR-009 says each run "MUST print its path", and
  contracts/cli.md gives the `rubric:` line three forms: the saved copy, the
  worktree's file for a group only the branch lists, and `<plugin>:<skill>`.
  Only the walkthrough C38 follows the line, and only for the saved copy. The
  note under Cases mentions the line because it moves the roster.
- Why it matters: FR-019 has the agent pass this line to each reviewer. Code that
  saves the right copy but prints `.agents/skills/code-review/SKILL.md` passes
  C13 to C17 and C28, and the reviewers read the text the branch can edit.
- Response: have C13 or C28 check that the `rubric:` line names the saved file.
  Have C5 check the worktree path, and C21 and C64 the plugin form.

### TR-012 · MAJOR · open

- About: O23, C34
- Evidence: test-plan.md § Cases C34 says "`wfctl store reviews` and the check for
  unsaved reports list both reports and nothing under either `rubric/` folder".
  `wfctl store reviews` lists no reports. `store_reviews_cmd` in `wfctl/cli.py`
  sends review notes to `origin` and reads no report. The function research.md R5
  changes, `is_private_report`, has two callers. `_has_reports` returns true or
  false. `_private_reports` feeds the message from `wfctl store state`, which
  prints a count and one example path, and prints nothing while
  `sync_security_findings` is off. The Verification section of
  `1488-run-saves-trusted-skills` names the same wrong command.
- Why it matters: the case can't be written as described. If the author keeps
  only the half that can pass, `store reviews` never mentions `rubric/`, so the
  test passes whether or not the folder is skipped.
- Response: have C34 check the count `wfctl store state` prints with
  `sync_security_findings` on, or call `_private_reports` and `_has_reports`. For
  `_has_reports`, use a run with a `rubric/` folder and no report, and expect
  false.

### TR-013 · MAJOR · open

- About: O42, O43, C24, C25, C56, C57, C58, C62
- Evidence: test-plan.md § Cases C58 shows that `review groups`, `relay`, and
  `config review` still work when `review.rounds` on the trunk is invalid. No
  case runs them in a clone whose trunk can't be trusted. design.md § MVP Scope
  item 4 says the refusals when `main`'s settings can't be trusted are "only in
  `review start`. `review groups` and `config review` still work". plan.md § How
  `review start` changes says those commands run steps 2 to 4 only, which leaves
  out the check in step 1. The existing tests for these commands don't use such a
  clone either.
- Why it matters: `review start` and the other three commands share
  `_declared_groups_or_exit`. Code that puts the new check there passes every
  case, and the user can no longer read the panel in a clone with no `origin` or
  no `origin/HEAD`.
- Response: run `review groups` and `config review` in the clones from C24 and
  C62, and check that both still print the panel.

### TR-014 · MAJOR · open

- About: O37, Obligations
- Evidence: test-plan.md § Obligations has no row for a start that stops partway.
  plan.md § How `review start` changes, step 8, says to "Use the round, write
  `rubric/`, then write `run.json`, so a start that stops partway leaves no run".
  O37 covers only refusals. `tests/test_review_interrupted_start.py` stops a start
  at other writes and checks how its round is counted.
- Why it matters: code that writes `run.json` first passes every case. If writing
  `rubric/` then fails, such as on a full disk, a run exists whose reviewers have
  no rubric or part of one, and `review check` can still complete it.
- Response: add an obligation, and a case that makes writing `rubric/` fail.
  There's no `run.json`, `review check` finds no new run, and the next `review
  start` works.

### TR-015 · MAJOR · open

- About: O35, O36, C48, C49, C50
- Evidence: test-plan.md § Obligations O35 and O36 say the branch runs "`main`'s
  panel and rubric". § Cases C48 checks only that "The trunk's four run", and C49
  and C50 check the panel or the warning. None checks the rubric. C11 and C12
  cover only a branch that names another rubric. spec.md FR-020 says the group
  MUST run with the trunk's settings.
- Why it matters: if `main` gives `security` its own rubric, a branch that deletes
  the entry gets wfctl's default rubric today. Code that restores the reviewers
  and not the rubric passes C48 to C50, and the branch has changed its rubric
  without naming another one (T4).
- Response: have the trunk in C48 and C49 name a rubric other than the default for
  a built-in group, and check that the run uses it.

### TR-016 · MINOR · open

- About: O6, O20, O46, C31, C65
- Evidence: test-plan.md § Cases tests a missing model when the trunk asks for it
  (C7), when an override does (C31), and when only the branch does (C10, C65).
  Two combinations the sources settle have no case:
  1. A stored override asks for a model the trunk no longer has a command for.
     `review-commands-from-trunk` says those reviewers are required, so `review
     start` refuses. C31 covers only a program that isn't on `PATH`.
  2. An override sets the count in a group only the branch lists. data-model.md §
     Required models limits required models to "a group the trunk has", so the
     reviewer is optional.
- Why it matters: code that checks only `PATH` would run a smaller panel in the
  first case, and code that ignores who lists the group would refuse the second.
- Response: add both to C31, or give each its own case.

### TR-017 · MINOR · open

- About: O4, C6
- Evidence: test-plan.md § Cases marks C6 as failing before the change. As
  written, it already passes. With a branch count of 1 and an override of 1, one
  reviewer runs today, and the override's warning is the only one, so it's also
  the last. `1488-minimum-before-overrides` § Consequences adds that the
  override's "as committed" line has to compare against the trunk's count, and no
  case checks that.
- Why it matters: the completion criteria ask for C6 to be seen failing. The user
  could also read "as committed" beside a count that's half of what the trunk
  asks for.
- Response: have C6 check that the warning about the replaced count comes first,
  and that the override's line says "1 claude reviewer instead of 2".

### TR-018 · MINOR · open

- About: O19, C30
- Evidence: test-plan.md § Cases C30 says "the trunk asks for 12 Claude reviewers
  and the branch adds 9 on another model". If the branch's `wfctl.json` lists all
  21, `review start` already refuses today, in `_reviewers`. The new refusal needs
  a branch file that lists 20 or fewer. contracts/cli.md also says this refusal
  "stops `review groups`, `relay`, and `config review`", and no case checks that.
- Why it matters: a test built the first way passes before the change and never
  reaches the new check.
- Response: say that the branch's file lists only the 9, and run one of the other
  three commands too.

### TR-019 · MINOR · open

- About: O16, C28
- Evidence: test-plan.md § Cases C28 says `run.json` holds "the source", without
  saying which. data-model.md § Run record has four values. C5 checks `branch` and
  C64 checks `plugin`, but no case names `trunk` or `package`.
- Why it matters: code that records every saved copy as `package` passes, and the
  maintainer reads the wrong source for a rubric that came from the trunk.
- Response: have C28 use one run from each source and check both values.

### TR-020 · MINOR · open

- About: O26, C37, and the list of existing tests under Cases
- Evidence: test-plan.md § Cases lists only tests in `tests/test_review_cli.py`.
  C37 says the panel skill no longer names
  `.agents/skills/code-review/SKILL.md` in the dispatch step or the step that asks
  again. In `tests/test_review_fanout_skill.py`,
  `test_the_panel_sends_its_reviewers_to_the_rubric_by_path` requires a
  `.agents/skills/code-review` reference in both places, and
  `test_the_skill_launches_one_reviewer_per_id_with_only_three_values` allows
  each reviewer only three values, with no rubric path.
- Why it matters: the first test also requires the line that tells reviewers not
  to use a Skill named `code-review`. An author who deletes the test to make C37
  pass loses that check.
- Response: list both tests with their new expectations, and say that the check on
  the Skill line stays.

### TR-021 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names the test suite and `wfctl
  doctor`. `testing-policy` requires all five commands `wfctl verify` runs, and
  spec.md § Validation Strategy lists `ruff`, `mypy`, the import check, and the
  release note too.
- Why it matters: the criteria can all be met while a check the policy requires
  still fails.
- Response: add a criterion that `uv run wfctl verify` passes.

### TR-022 · MINOR · open

- About: O9, C15, C16
- Evidence: test-plan.md § Cases C15 says only "with a warning", and C16 has "the
  same result". spec.md FR-011 says the warning names the skill that differs, and
  contracts/cli.md names the linked skill, not the rubric. spec.md § Assumptions
  item 3 also says that a change to a skill further away prints no warning, and
  that the reviewers still get its trusted text. No case covers that.
- Why it matters: a warning that always names the rubric passes, and the user
  looks in the wrong file. Code that warns about every skill the links reach
  passes too.
- Response: have C15 and C16 check the linked skill's name. Add an edit to a skill
  reached only through another one, with the trusted text saved and no warning.

### TR-023 · MINOR · open

- About: O17, C29
- Evidence: test-plan.md § Cases C29 checks only that `review start` refuses
  cleanly. `review-panel-from-trunk` § Decision says "each message says how to fix
  the problem". contracts/cli.md has no message for a package inside the worktree.
  Its closest one says "wfctl doesn't ship it", which is false here.
- Why it matters: the user could be told that wfctl doesn't ship `code-review`,
  with nothing about the package that caused the refusal.
- Response: add the message to contracts/cli.md, and have C29 check that it names
  the cause and a fix.

### TR-024 · MINOR · open

- About: O39, C33, C54, P1
- Evidence: test-plan.md § Failure families P1 says "An absolute path isn't
  checked, as the design record says". The record says it "isn't checked or
  rewritten". An absolute path such as `/home/user/app/.agents/skills/clean-code/`
  contains the first form data-model.md looks for, and no case has one.
- Why it matters: code that searches for that text anywhere turns the path into
  one that leads nowhere, or refuses a review over a path the record says to
  ignore.
- Response: add an absolute path to C54, and check that the review starts and the
  copy keeps the path unchanged.

## Disagreements

None.

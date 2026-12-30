# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae | technical strategy |
| spec.md | 7124c44410666c151a5d73d76d4a2b6e6b8ad961 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 4826c6cb03d1ba8ce766bdf65a074fda5023d725 | design-record index |
| docs/architecture/design/1488-minimum-before-overrides.md | 43be294647983d4589ac2f6e51482766e295e69a | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | 04c44a218808c86231df1517cc1cb77b9013a726 | design record |
| docs/architecture/review-panel-from-trunk.md | 597445f8dd1af58216a214ff88ed0e603a9ab49d | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | accepted record, testing policy |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | accepted design record |
| docs/architecture/design/1175-review-folders-value.md | 13441f8a7da21535a355cefefaee3d9080a18e0e | accepted design record |
| research.md | 33c5e12d05e07a01ca0b6fdacaf794b03dfc641a | planning evidence |
| data-model.md | e35489e056f3bbed89fe5692559dfa79ac345f85 | data model |
| contracts/cli.md | 9adccce054b23332e54e436391aa669b31003418 | command output contract |
| quickstart.md | c7ee44582031d53513f783785ca602ab88aebc67 | walkthroughs |
| agreed-scope.md | 2f74e728975a81c2b279f5948078f334a07ae44b | agreed issue text |
| test-plan.md (planned part) | 61bcbee8a9a82c1d241a213ae7ee22d00c732e32 | test plan |
| testing-review.md | 2821ee5c140c2d9a51c30ce50371e3f20fc303a1 | testing review |

## Review scope

- Full review: no earlier report
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability ran, since the change is a security control with a threat model. Dependency and feasibility ran for the git commands and the functions the plan reuses
- Existing code inspected: `wfctl/_review_config.py`, `wfctl/_review.py` (trunk lookup, `start`, `_availability`, `commit_range`), `wfctl/cli.py` (the four panel commands, and the copy step of `install-skills`), `wfctl/evidence/_overrides.py`, `wfctl/evidence/_folders.py`, `wfctl/session/_reports.py`, `tests/test_review_folders.py`, `tests/test_review_cli.py`, and the shipped `fanning-out-code-review`, `code-review`, `reviewing-security`, and `testing-review` skills
- Code run: the existing trunk functions, called from a script in throwaway repositories. PR-011, PR-012, and PR-019 give the results
- `wfctl scope check`: the issue matches the agreed scope, and 16 of 16 agreed criteria have an obligation in the test plan
- Reviewers: one agent ran every lens in sequence. It didn't write the plan

## Summary

BLOCKER: 2
MAJOR: 9
MINOR: 11

One BLOCKER and six MAJOR findings carry gaps the testing review found in the test plan. The other BLOCKER is that the plan checks less than an accepted record requires before it trusts the trunk. The remaining MAJOR findings are about a reused function that returns no groups in a case the design covers, and about which links in the saved copy count.

## Findings

### PR-001: TR-001, no case covers a trusted rubric that links to a skill with no trusted copy

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-001
  - `test-plan.md` § Obligations O12 and § Cases C20 cover only a rubric the trunk doesn't track
  - `review-panel-from-trunk` § Decision, refusal 3: "or a skill it points to, has no trusted copy"
  - `contracts/cli.md` § `wfctl review start <group>`: "the rubric code-review points to house-rules, which has no trusted copy"
- Finding: No obligation or case covers this refusal, although the record requires it and the contract gives it its own message.
- Why it matters: Code that skips a missing linked skill passes every case. The reviewer then finds a broken link in the saved copy, and the only file with that name is the one in the worktree, which the agent can edit.
- Suggested response: Add a case where the trunk tracks a rubric that links to a skill neither source has, while the worktree holds an untracked copy. `review start` refuses and names both skills.
- Corroborated by: testing review, security and reliability

### PR-002: TR-002, only one refusal is checked for writing no run and using no round

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-002
  - `test-plan.md` § Cases C8 checks this only after C7. C20, C23, C24, C25, C29, C30, and C31 check only the refusal
  - `contracts/cli.md`: "Every refusal exits 1, writes no run, and uses no round"
- Finding: The rule covers every refusal, and the test plan checks it for one.
- Why it matters: The refusals happen at steps 1, 3, 5, and 7 of `plan.md` § How `review start` changes. A refusal placed after the round is counted would use up the branch's rounds, and no case would fail.
- Suggested response: Have each refusal case also check the runs folder and the round count, and give the rule an obligation.
- Corroborated by: testing review

### PR-003: TR-003, the link check stops at the rubric's own files

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-003
  - `test-plan.md` § Obligations O22, and § Cases C15, C33, and C34
  - `data-model.md` § Trusted copy, item 3, lists forms that stay unchanged
  - `wfctl/agents/skills/clean-code/references/tests.md:58` uses the `.agents/skills/` form from inside `references/`
- Finding: No case checks the rewritten links in the other copied skills, the forms that must stay unchanged, or that a review group named `rubric` still has its reports counted.
- Why it matters: Code that rewrites only the rubric's own files, or gets the depth wrong inside `references/`, passes C33 and still sends a reviewer to the worktree at the second link.
- Suggested response: Have C33 check every file in the copy, add the unchanged forms, and have C34 check that reports are still listed.
- Corroborated by: testing review, adversarial implementation and verification

### PR-004: TR-004, no case shows the trunk's version of a shipped skill replacing the package's

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-004
  - `test-plan.md` § Cases C14 and C19
  - `spec.md` FR-010, and `data-model.md` § Trusted copy, items 1 and 2
- Finding: No case has a trunk skill whose text differs from the package's. None covers replacing a skill as a whole, or leaving out a symbolic link.
- Why it matters: Code that prefers the package, or that writes the trunk's files over the package's and keeps the extras, passes every case. Reviewers would then follow a rubric the trunk never held.
- Suggested response: Add a case where the trunk tracks `code-review` with different text and one file fewer, and check that the copy holds exactly the trunk's files.
- Corroborated by: testing review

### PR-005: TR-005, the list of existing tests keeps a result that contradicts FR-020 and is incomplete

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-005
  - `test-plan.md` § Cases, the list of existing tests, item 1
  - `tests/test_review_cli.py:541-554`: the trunk asks for one Claude reviewer, and the test expects three
  - `spec.md` FR-020, and `research.md` R10
  - `plan.md` § Risks item 1 says six tests change and that `test-plan.md` lists them
- Finding: The plan says the result of `test_start_keeps_the_working_trees_roster_whatever_the_trunk_sets` still holds, but FR-020 gives that branch one reviewer. The list also leaves out `test_groups_lists_a_custom_group_after_the_built_in_ones` and `test_start_runs_a_group_the_branch_removed_with_the_trunks_reviewers`.
- Why it matters: An agent that follows the list keeps a test that contradicts FR-020 and changes the code to fit it. For an unlisted failure, it can't tell an expected change from a regression.
- Suggested response: Correct item 1, add the two tests, keep a case for the warning that no reviewer can run, and say how an unlisted failure is handled.
- Corroborated by: testing review. This review read the three tests and found the same facts

### PR-006: TR-006, no case covers a trunk that doesn't list the group while the branch asks for less

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-006
  - `test-plan.md` § Cases C26
  - `data-model.md` § Applying the minimum says "each group the trunk lists", and § Removed groups says a default wfctl fills in doesn't count as listed
  - `spec.md` edge case 2
- Finding: C26 covers only a trunk with no `wfctl.json`. No case has a trunk whose file has no `review` key, or lists only another group. `data-model.md` also uses "lists" with two meanings.
- Why it matters: This is the usual setup in a consuming repository. Code that uses the narrower meaning for the minimum would let a branch there run one reviewer.
- Suggested response: Extend C26 with both trunk files, and say in `data-model.md` that a built-in group always counts as listed when the minimum applies.
- Corroborated by: testing review, requirements and traceability

### PR-007: TR-007, the edit to `threat-model.md` isn't under Policy and has no walkthrough

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-007
  - `test-plan.md` § Policy names only `fanning-out-code-review`
  - `plan.md` § Source Code also edits `architecture-decisions/references/threat-model.md`
  - `testing-policy` § Rules, on changes under `wfctl/agents/`
- Finding: The test plan doesn't say how the second agent-facing file is exercised.
- Why it matters: The security reviewer reads that file to decide what counts as a security control, and the policy doesn't allow shipping the edit without exercising it.
- Suggested response: Name the file under `Policy`, and add a walkthrough step that reads the installed copy.
- Corroborated by: testing review

### PR-008: TR-008, C23 and C34 can't fail first as written

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-008
  - `test-plan.md` § Cases C23 and C34, both marked `yes` under "Fails before"
- Finding: `review start` already refuses when the trunk's `review` key is a list, and no `rubric/` folder exists today for C34 to find.
- Why it matters: The completion criteria ask for each case marked `yes` to be seen failing first.
- Suggested response: Split C23 by input, and have C34 first check that the run has a `rubric/` folder.
- Corroborated by: testing review

### PR-009: TR-009, six cases leave out part of the outcome their sources state

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-009
  - `test-plan.md` § Cases C1, C2, C3, C10, C31, and C37
- Finding: C1 to C3 don't mention the warning, C10 leaves out today's warning, C31 doesn't say the message names the override, and C37 leaves out required and optional reviewers.
- Why it matters: A test written from the case alone would leave out the message the user acts on.
- Suggested response: Add each missing check to its case.
- Corroborated by: testing review

### PR-010: TR-010, two obligations don't list C38, and none names SC-001 or SC-002

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-010
  - `test-plan.md` § Obligations O9 and O15, and § Cases C38
- Finding: C38 names O9 and O15, and neither obligation lists it. SC-001 and SC-002 have no obligation that names them.
- Why it matters: A reader who starts from a success criterion can't find what shows it.
- Suggested response: Add the missing references.
- Corroborated by: testing review

### PR-011: The trunk check misses two clones where `review start` still reads a local branch

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `review-commands-from-trunk` § Consequences: "`review start` refuses when that ref is missing", where the ref is `refs/remotes/origin/<trunk>`
  - `review-panel-from-trunk` § Decision, refusal 1: wfctl can't read the trunk's `wfctl.json` from `origin`, or can't tell which branch on `origin` is the trunk. T10 is a clone where the branch's own `trunk` key would choose the trunk
  - `plan.md` § How `review start` changes, step 1, and `research.md` R8: refuse only when `review_trunk` returns no `source`
  - `wfctl/_review.py` `trunk_refs` returns `refs/heads/<trunk>` when the remote ref is missing
  - `wfctl/_review.py` `_trunk_allows` has a further check, for origin's default branch being the branch checked out
- Finding: `review_trunk` returns a `source` in two cases where the trunk is a local branch. In a throwaway repository, each one passed R8's check with no warning:
  1. The default branch declares `"trunk": "develop"`, and the clone has no `origin/develop`. The trunk ref is `refs/heads/develop`.
  2. `git remote set-head origin <branch>` names the pushed branch under review, and that branch's `wfctl.json` sets `trunk` to a local branch. The trunk ref is that local branch.

  R8 says `trunk_allows` "already refuses this way", but `trunk_allows` also refuses the second case, and the plan doesn't carry that over. The test plan covers only a missing `origin/HEAD` (C24) and a narrow fetch (C25).
- Why it matters: In both cases, the minimum panel, the rubric's text, the commands, and the round limit come from a branch the agent can commit to. The first contradicts an accepted record. T12 accepts only a moved copy of the trunk's own ref, so neither case is on the accepted list.
- Suggested response: Refuse unless the trunk ref starts with `refs/remotes/origin/`, and refuse when origin's default branch is the branch under review. Add a contract message and a case for each.
- Corroborated by: architecture and boundaries, security and reliability

### PR-012: The reused trunk reader returns no groups when `review.rounds` is invalid

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md` R2: call `required_at(repo_root, trunk_ref, trunk_ref)`, so "there's no new reader"
  - `wfctl/_review_config.py` `required_at` skips the rounds check only for its trunk argument. It checks the head argument in full
  - `design.md` § MVP Scope item 4, and `plan.md` § How `review start` changes: the other commands still work, so the user can read the panel while fixing `main`
  - `wfctl/cli.py` `_write_review_override` makes the same call and ignores the problems it returns
- Finding: With an invalid `review.rounds` on the trunk, R2's call returns an empty list and a problem. A run of the function confirmed it. Today's call, with a valid branch head, returns no problem. If the new code stops on the problem, `review groups`, `relay`, and `config review` stop working. If it ignores the problem, as the existing caller does, those commands apply no minimum and show the branch's smaller panel.
- Why it matters: Either choice breaks FR-007 or the design's scope, and no case runs those three commands with an invalid trunk setting. C23 covers only `review start`.
- Suggested response: Get the trunk's groups from a call that skips the rounds check, and add a case that runs `review groups` and `config review` with an invalid `review.rounds` on the trunk.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-013: A link past the first one can still lead back to the worktree with no warning

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `1488-run-saves-trusted-skills` § Decision: links are rewritten "so no link leads back to the worktree", and only the links in the rubric's own folder are checked
  - `data-model.md` § Trusted copy, item 3: a link is rewritten only when the copy holds that skill
  - `spec.md` § Assumptions item 3: for a skill further away, "the reviewers still get its trusted text"
  - `review-panel-from-trunk` § Decision: wfctl looks up each skill the rubric points to the same way
- Finding: Suppose the trunk's rubric links to a tracked skill, and that skill links to `.agents/skills/<other>`, which the trunk doesn't track and wfctl doesn't ship. The first link passes the check. The second one isn't checked or rewritten, so it points at the worktree's file, and nothing warns.
- Why it matters: The reviewer reads text the agent can edit, which is what T7 and T11 are meant to catch. The data model, the design record, and the spec disagree about this case. It's MAJOR rather than BLOCKER because the untracked link has to be on the trunk already, so a branch can't create it.
- Suggested response: Choose one behavior and state it in all three documents. Following the links to the end and refusing matches the record most closely. A limit or a warning would need a line in the threat model.
- Corroborated by: security and reliability, adversarial implementation and verification

### PR-014: The plan doesn't define which text counts as a link to another skill

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `1488-run-saves-trusted-skills` § Context gives two forms, `../<skill>/…` and `.agents/skills/<skill>/…`
  - `wfctl/agents/skills/reviewing-security/SKILL.md:114-115` quotes `../../references/security-checklist.md` and `../../../references/security-checklist.md`, which aren't links to skills
  - `contracts/cli.md`: a link to a skill with no trusted copy refuses the review
- Finding: No document says how wfctl tells a skill link from any other `../` path. Examples are `../../docs/rules.md`, a `../scripts/` path from inside a rubric's own `references/` folder, and a path quoted as an example.
- Why it matters: The check refuses the whole review. A simple text match would read `../references/` in the shipped security rubric as a missing skill and refuse every security review. C40 would catch that one, but no case covers a project's own rubric with other relative paths, where the message would tell the user to commit a skill that doesn't exist.
- Suggested response: State the rule in `data-model.md`. For example, resolve each path from the file that holds it, and count it only when it lands in a skill's folder directly under the skills folder. Say what happens to a name that isn't a skill anywhere, and add a case with the forms above.
- Corroborated by: adversarial implementation and verification

### PR-015: `run.json` would hold the report folder's path, which an accepted design record decided against

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `data-model.md` § Run record: `"path": "<reports folder>/rubric/code-review/SKILL.md"`
  - `1175-review-folders-value` § Considered: saving the report folder's path in `run.json` wasn't chosen, "because the path breaks when `XDG_STATE_HOME` changes or the run is read on another machine"
  - `1175-review-folders-value` § Verification: no module other than the one holding `ReviewFolders` joins a path under `reviews/`
  - `plan.md` § Source Code gives `_folders.py` only the change to `is_private_report`
- Finding: The new field stores the path that record avoided. The plan also doesn't say which module builds the `rubric/` path.
- Why it matters: `run.json` can sync to another machine, where the stored path doesn't exist.
- Suggested response: Store the path relative to the run's report folder, such as `rubric/code-review/SKILL.md`, which still satisfies `review-panel-from-trunk`. Build the folder's path in `_folders.py`.
- Corroborated by: architecture and boundaries

### PR-016: The plan doesn't say when the trunk counts as tracking a skill

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `1488-run-saves-trusted-skills` § Decision, step 2: from `.agents/skills/` "or, in wfctl's own repository, `wfctl/agents/skills/`"
  - `data-model.md` § Trusted copy, item 2: a symbolic link on the trunk is left out
- Finding: Two cases have no answer. The first is which folder wins when the trunk has both, and how wfctl recognizes its own repository. The second is a skill whose folder or `SKILL.md` is itself a symbolic link on the trunk.
- Why it matters: For a symbolic link, wfctl could use the package's text in place of the trunk's, or refuse with a message that the trunk doesn't track a skill it does track.
- Suggested response: Give the order of the two folders, and say that a skill with no regular `SKILL.md` on the trunk is refused with its own reason.
- Corroborated by: adversarial implementation and verification

### PR-017: Extra files in the worktree's copy of a skill have no rule

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md` FR-011 and SC-004
  - `wfctl/cli.py`, the copy step of `install-skills`: `shutil.copytree(item, dest, dirs_exist_ok=True)` leaves a file that a newer release dropped
- Finding: The plan doesn't say whether a file only the worktree's copy has counts as a difference.
- Why it matters: If it does, the first release that drops a file from a rubric's folder causes a warning on every review, and running `wfctl install-skills` again doesn't clear it. SC-004 promises no new warning with up-to-date skills.
- Suggested response: Compare only the files the trusted copy has, or have the plan state the other choice and how the user clears the warning.
- Corroborated by: adversarial implementation and verification

### PR-018: The plan leaves out some skill text that the change makes wrong or incomplete

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md` § Source Code describes the panel skill's edit only as "reviewers get the `rubric:` path"
  - `review-panel-from-trunk` § Consequences: an unattended run "stops there and asks"
  - `wfctl/agents/skills/fanning-out-code-review/SKILL.md:180-184`, `:426-433`, and `:442-449` describe a missing reviewer, asking a reviewer again, and a run where no reviewer could run
  - `wfctl/agents/skills/reviewing-security/SKILL.md:160-162` says `review start` "falls back to the branch's own `wfctl.json`"
- Finding: No step tells an unattended agent to hold the run with `wfctl ask` when `review start` refuses. The step that asks a reviewer again still names the worktree's rubric. The line in `reviewing-security` becomes false, and that file isn't in the plan.
- Why it matters: A reviewer asked a second time could be sent to the text the agent can edit. An unattended agent could end its turn without a recorded question.
- Suggested response: List these edits under step 4 of the order of work, and name `reviewing-security` under the test plan's `Policy`.
- Corroborated by: requirements and traceability

### PR-019: A repository with no `origin` gets a fix that can't work

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-014: say how to fix it
  - `research.md` R8 reuses `NO_DEFAULT_BRANCH` and `NARROW_FETCH`
  - `design.md` § Effect on existing repositories, item 4, includes a clone with no `origin`
- Finding: In a throwaway repository with no `origin`, the reused logic picked the `NARROW_FETCH` message, which tells the user to change `remote.origin.fetch` and run `git fetch`.
- Why it matters: Those commands can't work without a remote, and these repositories can run reviews today.
- Suggested response: Add a message for a missing `origin`, and a case beside C24 and C25.
- Corroborated by: adversarial implementation and verification

### PR-020: No rule covers a merge-base `wfctl.json` that can't be read

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md` R12, and `data-model.md` § Removed groups
- Finding: The plan covers a missing merge base, but not a `wfctl.json` there that isn't valid JSON or doesn't pass today's checks.
- Why it matters: The branch can't change an old commit, so a refusal would have no fix, and silence could hide a removed group.
- Suggested response: Read only the group names from that file. If it can't be parsed, run the trunk's group and say that wfctl couldn't tell whether the branch removed it.
- Corroborated by: adversarial implementation and verification

### PR-021: The plan doesn't list the file that sets a count's source

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md` § Source Code lists no change to `wfctl/evidence/_overrides.py`
  - `_apply_group` in that file sets the source to `count_scope or COMMITTED`, and `COMMITTED` is `wfctl.json`
  - `spec.md` FR-007, and `1488-minimum-before-overrides` § Consequences
- Finding: `config review --show-origin` prints the source `apply_overrides` returns. The plan doesn't say whether that function takes the sources from `with_minimum` or `cli.py` replaces them afterwards.
- Why it matters: Replacing them in `cli.py` puts the second working-out of the source back, which the design record's baseline was turned down for.
- Suggested response: List `_overrides.py`, and say that `apply_overrides` takes the sources from `with_minimum`.
- Corroborated by: architecture and boundaries

### PR-022: Two rules apply to a plugin's rubric in a group only the branch lists

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md` FR-012 and FR-013
  - `data-model.md` § Run record: `rubric.source` is one of `trunk`, `package`, `plugin`, or `branch`
  - `contracts/cli.md`, the table of `rubric:` lines
- Finding: Such a group matches both the plugin row and the branch row, and `source` holds one value.
- Why it matters: Recorded as `branch`, the run has no `unverified` mark and prints no warning, though FR-012 asks for both.
- Suggested response: Say that `plugin` wins in every group.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md § Order of work, step 1 | covered, with PR-006 on the meaning of "lists" |
| FR-004, FR-005 | plan.md § Order of work, step 2 | covered, with PR-002 |
| FR-006 | plan.md § Order of work, step 1 | covered |
| FR-007 | plan.md § Order of work, step 1 | PR-012, PR-021 |
| FR-008 | plan.md § Order of work, step 1 | covered |
| FR-009, FR-010, FR-011 | plan.md § Order of work, step 3 | PR-001, PR-003, PR-004, PR-013, PR-014, PR-016, PR-017 |
| FR-012, FR-013 | plan.md § Order of work, step 3 | PR-022 |
| FR-014 | plan.md § Order of work, step 2 | PR-011, PR-019 |
| FR-015 | plan.md § Order of work, step 1 | covered |
| FR-016 | plan.md § Order of work, step 3 | PR-015 |
| FR-017, FR-019 | plan.md § Order of work, step 4 | PR-018 |
| FR-018 | plan.md § Order of work, step 2 | PR-011, since the commands come from the same trunk ref |
| FR-020 | plan.md § Order of work, step 1 | PR-020 |
| SC-001, SC-002 | plan.md § Order of work, steps 1 and 3 | PR-010, PR-011 |
| SC-003 | plan.md § How `review start` changes, step 7 | covered |
| SC-004 | research.md R9 | PR-017 |
| SC-005 | plan.md § Performance Goals | covered by C38 |

## Assumptions challenged

- A reviewer follows a `../` link from the file that holds it. The spec and the design record both state this, and only a live scenario can check it. That run needs the maintainer's agreement first.
- `trunk_allows` refuses the same clones as R8. It refuses more, as PR-011 says.
- Reusing `required_at` needs no change to the reader. PR-012 shows a case where it does.
- `git cat-file --batch` returns a file as committed. The record says a test repository showed this, and this review didn't repeat it.
- Building the copy takes under 0.05 seconds. The measurement covers reading and writing the files, and doesn't say it includes the git calls. C38 times the whole command.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The minimum applies in one function before the overrides, so all four commands show the same panel and a smaller panel the maintainer agreed to still works.
- The refusals come before the round is counted, and `run.json` is written last, so a start that stops partway leaves no run.
- `git cat-file` avoids the worktree's `.gitattributes`, which `git checkout-index` applies.
- The spec, the design records, and the contract all say that the saved copy doesn't show what a reviewer read.
- Every addition traces to a requirement or an accepted record. The simplicity lens found nothing to remove, and the empty Complexity Tracking table is consistent with that.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

# Testing review: Reviews run at least the panel and rubric main asks for

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 61bcbee8a9a82c1d241a213ae7ee22d00c732e32 | test plan |
| design.md | 4826c6cb03d1ba8ce766bdf65a074fda5023d725 | design |
| spec.md | 7124c44410666c151a5d73d76d4a2b6e6b8ad961 | requirements |
| plan.md | fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae | implementation plan |
| research.md | 33c5e12d05e07a01ca0b6fdacaf794b03dfc641a | research |
| data-model.md | e35489e056f3bbed89fe5692559dfa79ac345f85 | data model |
| quickstart.md | c7ee44582031d53513f783785ca602ab88aebc67 | walkthroughs |
| contracts/cli.md | 9adccce054b23332e54e436391aa669b31003418 | command output contract |
| agreed-scope.md | 2f74e728975a81c2b279f5948078f334a07ae44b | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/review-panel-from-trunk.md | 597445f8dd1af58216a214ff88ed0e603a9ab49d | accepted record, threat model |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 | accepted record |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 | accepted record |
| docs/architecture/design/1488-minimum-before-overrides.md | 43be294647983d4589ac2f6e51482766e295e69a | design record |
| docs/architecture/design/1488-run-saves-trusted-skills.md | 04c44a218808c86231df1517cc1cb77b9013a726 | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: first
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · open

- About: O12, C20
- Evidence: test-plan.md § Obligations O12 covers a custom skill the trunk
  doesn't track, and § Cases C20 tests it with "a group whose skill is only an
  untracked file". No obligation or case covers a trusted rubric that links to
  a skill with no trusted copy. `review-panel-from-trunk` refuses when "The
  rubric of a group the trunk lists, or a skill it points to, has no trusted
  copy". spec.md FR-009 and FR-010 say the same, and contracts/cli.md gives
  that refusal its own message: "the rubric code-review points to house-rules,
  which has no trusted copy".
- Why it matters: code that checks only the rubric and skips a missing linked
  skill passes every case. The reviewer then finds a broken link in the saved
  copy, and the only file with that name is the untracked one in the worktree,
  which the agent can edit.
- Response: add a case where the trunk tracks a rubric that links to a skill
  neither the trunk nor the package has, while the worktree holds an untracked
  copy. `review start` refuses and names both skills. Name it in O12, or in an
  obligation of its own.

### TR-002 · MAJOR · open

- About: O5, O12, O14, O17, O19, O20, C8
- Evidence: test-plan.md § Cases C8 checks that "the runs folder is empty and
  the next start is round 1" only after C7's refusal. C20, C23, C24, C25, C29,
  C30, and C31 check only that `review start` refuses.
  `review-panel-from-trunk` says of all five refusals "It writes no run and
  uses no round", and contracts/cli.md says "Every refusal exits 1, writes no
  run, and uses no round".
- Why it matters: the refusals happen at different steps in plan.md. If the
  rubric were resolved after the round is counted, a fixable problem on the
  trunk would use up the branch's rounds, and no case would fail.
- Response: have each refusal case also check that no run was written and no
  round was used, such as with one shared check, and give the rule an
  obligation.

### TR-003 · MAJOR · open

- About: O22, C15, C33, C34, P1
- Evidence: test-plan.md § Obligations O22 and § Cases C33 resolve links only
  "in each shipped rubric", and § Failure families P1 names C33 and C15.
  `1488-run-saves-trusted-skills` rewrites every `.agents/skills/<skill>` link
  in the copy "so no link leads back to the worktree". Skills that
  `code-review` links to also use that form, some from a `references/` folder,
  such as `resolving-engineering-findings/references/finding-judgment.md` and
  `clean-code/references/tests.md`. data-model.md also says what must stay
  unchanged: a bare `.agents/skills/`, which `code-review` contains, and a link
  to a skill the copy doesn't hold. No case tests either. C34 has the same gap,
  since it shows only that `rubric/` is skipped. research.md R5 limits the skip
  to "a run's `rubric/` folder", and `rubric` is also a valid review group name.
- Why it matters: code that rewrites only the rubric's own files, or gets the
  depth wrong for a file in `references/`, passes C33 and still sends a reviewer
  to the worktree at the second link. A skip that matches any folder called
  `rubric` would stop wfctl from saving the reports of a group with that name.
- Response: have C33 check every file in the copy, and fail on any
  `.agents/skills/<skill>` link to a skill the copy holds. Add the two forms
  that stay unchanged, and have C34 check that the run's own reports are still
  listed, including those of a group named `rubric`.

### TR-004 · MAJOR · open

- About: O9, O12, C14, C19
- Evidence: test-plan.md § Cases has two cases for a skill the trunk tracks.
  C19 uses a custom skill, and C14 uses `wfctl/agents/skills/code-review/`.
  Neither says the trunk's text differs from the package's. spec.md FR-010 says
  the copy "MUST come from the trunk when it tracks the skill, and otherwise
  from the installed wfctl". data-model.md adds "A skill is replaced as a whole.
  Files from two sources never mix inside one skill" and "A symbolic link on the
  trunk is left out". No obligation or case covers those two rules.
- Why it matters: in a repository that commits its own version of `code-review`
  under `.agents/skills/`, code that prefers the package, or that writes the
  trunk's files over the package's and leaves the extra ones, passes every case.
  The reviewers would then follow a rubric the trunk never held.
- Response: add a case where the trunk tracks `.agents/skills/code-review/` with
  different text and one file fewer than the package. The copy holds exactly the
  trunk's files. Add a symbolic link to the same skill on the trunk, and check
  that it's left out. Say in C14 that the package's text differs.

### TR-005 · MAJOR · open

- About: O35, and the list of existing tests under Cases
- Evidence: test-plan.md § Cases says of
  `test_start_keeps_the_working_trees_roster_whatever_the_trunk_sets` that "The
  result still holds". It doesn't. In that test the trunk asks for one Claude
  reviewer, the branch has no `wfctl.json`, and the test expects three. spec.md
  FR-020 and O35 give that branch the trunk's panel, which is one reviewer, and
  research.md R10 says so: "which can be smaller than three". The list is also
  incomplete:
  1. `test_groups_lists_a_custom_group_after_the_built_in_ones` expects one
     Claude and one Codex reviewer in `security`, but its trunk has no
     `wfctl.json`, so the minimum adds two Claude reviewers.
  2. `test_start_runs_a_group_the_branch_removed_with_the_trunks_reviewers` uses
     a skill the trunk doesn't track, so `review start` now refuses.
  3. `test_start_where_no_reviewer_can_run_warns_and_still_exits_0` becomes a
     refusal. It's the only test the plan names for the warning that no reviewer
     can run, which a group only the branch lists can still reach.
- Why it matters: an agent that follows the first item keeps a test that
  contradicts FR-020, and changes the code or C48 to fit it. An agent that finds
  an unlisted failing test can't tell an expected change from a regression.
- Response: correct the first item to expect the trunk's one reviewer, and add
  the first two tests above. Keep a case for the warning, using a group only the
  branch lists. Say how a failing test that isn't on the list is handled.

### TR-006 · MAJOR · open

- About: O14, C26
- Evidence: test-plan.md § Cases C26 tests the default minimum only when "the
  trunk has no `wfctl.json`". No case covers a trunk whose `wfctl.json` has no
  `review` key, or doesn't list the group, while the branch asks for fewer
  reviewers. C40 has such a trunk, but its branch asks for nothing. design.md
  says "A repository with no `review` key keeps wfctl's default of three Claude
  reviewers per group". data-model.md applies the minimum to "each group the
  trunk lists", and its definition of "lists", written for removed groups,
  leaves out a default that wfctl fills in.
- Why it matters: this is the usual setup for a consuming repository. Code that
  uses the narrower meaning of "lists" for the minimum would let a branch there
  ask for one reviewer, and C26 alone could still pass.
- Response: extend C26, or add a case, with a trunk `wfctl.json` that has no
  `review` key and one that lists only another group. The branch asks for one
  reviewer, and three run with the warning.

### TR-007 · MAJOR · open

- About: Policy, O26, C38, Completion criteria
- Evidence: test-plan.md § Policy names only `fanning-out-code-review` as the
  file edited under `wfctl/agents/`. plan.md also edits
  `architecture-decisions/references/threat-model.md`, and design.md lists the
  same edit. `testing-policy` says the author "runs `uv run wfctl
  install-skills` and exercises what changed" for a change to anything under
  `wfctl/agents/`. C38 and C44 don't use that file.
- Why it matters: the security reviewer reads that list to decide what counts as
  a security control. The edit could ship without anyone exercising it, which the
  policy doesn't allow for an agent-facing file.
- Response: name the file under `Policy`, and add a walkthrough step that reads
  the installed copy and checks that its list names the reviewer minimum and the
  rubric.

### TR-008 · MINOR · open

- About: C23, C34
- Evidence: test-plan.md § Cases marks C23 as failing before the change. Half of
  it already passes, since `review start` refuses today when the trunk's `review`
  key is a list. Only an invalid `review.rounds` fails first. C34 is marked the
  same way, but today no `rubric/` folder exists, so "Neither lists `rubric/`" is
  already true.
- Why it matters: the completion criteria ask for each case marked `yes` to be
  seen failing, and these two can't be as written.
- Response: split C23 into the two inputs and mark only the rounds one `yes`.
  Have C34 first check that the run has a `rubric/` folder.

### TR-009 · MINOR · open

- About: C1, C2, C3, C10, C31, C37
- Evidence: test-plan.md § Cases leaves out part of what its obligations or
  sources state:
  1. C1, C2, and C3 list the reviewers and don't mention the warning. spec.md
     User Story 1 wants one that "names the group and both counts". Only C27
     checks it, without saying whether the edit is committed.
  2. C10 leaves out O7's "today's warning".
  3. C31 doesn't say that the message names the override instead of
     `origin/main`, as contracts/cli.md does.
  4. C37 checks only the path, while O26 also wants the panel skill to describe
     required and optional reviewers.
- Why it matters: a test written from the case alone would leave out the message
  the user acts on.
- Response: add each missing check to its case.

### TR-010 · MINOR · open

- About: O9, O15, C38, SC-001, SC-002
- Evidence: test-plan.md § Cases C38 names O9 and O15, and neither obligation
  lists C38. No obligation names spec.md SC-001 or SC-002, though the obligations
  for T1 to T8 cover both.
- Why it matters: a reader who starts from O9 or from a success criterion can't
  find what shows it.
- Response: add C38 to O9 and O15. Add SC-001 to O1, O2, and O8, and SC-002 to O9
  and O17.

## Disagreements

None.

# Test plan: Reviews run at least the panel and rubric main asks for

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 4826c6cb03d1ba8ce766bdf65a074fda5023d725 |
| spec.md | 7124c44410666c151a5d73d76d4a2b6e6b8ad961 |
| plan.md | fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae |
| research.md | 33c5e12d05e07a01ca0b6fdacaf794b03dfc641a |
| data-model.md | e35489e056f3bbed89fe5692559dfa79ac345f85 |
| quickstart.md | c7ee44582031d53513f783785ca602ab88aebc67 |
| contracts/cli.md | 9adccce054b23332e54e436391aa669b31003418 |
| agreed-scope.md | 2f74e728975a81c2b279f5948078f334a07ae44b |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/review-panel-from-trunk.md | 597445f8dd1af58216a214ff88ed0e603a9ab49d |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 |
| docs/architecture/design/1488-minimum-before-overrides.md | 43be294647983d4589ac2f6e51482766e295e69a |
| docs/architecture/design/1488-run-saves-trusted-skills.md | 04c44a218808c86231df1517cc1cb77b9013a726 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so it claims no exemption, and each new test is committed failing before its code. The change also edits `fanning-out-code-review` under `wfctl/agents/`, so the author runs `uv run wfctl install-skills` and exercises the skill.

## Obligations

Each code in `Source`, such as T5, is a threat or an allowed form in `review-panel-from-trunk`.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC1, T1, T2 | A branch that asks for fewer reviewers, committed or not, still gets the trunk's count | integration | planned | C1, C2 |
| O2 | FR-001, AC2, T3 | A branch that replaces a model still runs the trunk's reviewers for the original model | integration | planned | C3 |
| O3 | FR-002, AC3, L1, L2 | A reviewer or a group the branch adds runs | integration | planned | C4, C5 |
| O4 | FR-003, AC4, L3 | An approved override runs the smaller panel and prints its current warning | integration | planned | C6 |
| O5 | FR-004, AC5, T17 | A missing required reviewer makes `review start` exit 1. It writes no run, uses no round, and names the program and the three choices | integration | planned | C7, C8 |
| O6 | FR-004, AC6, L7 | An approved override that drops the missing model lets the review start and complete | integration | planned | C9 |
| O7 | FR-005, AC7, L6 | A missing optional reviewer is left out with today's warning, and the review completes | integration | planned | C10 |
| O8 | FR-008, AC8, T4 | A branch that names another rubric, committed or not, gets the trunk's | integration | planned | C11, C12 |
| O9 | FR-009, FR-011, AC9, T5, T6, T7 | The saved copy holds the trusted text when the rubric or a linked skill is edited, committed or not, and `review start` warns | integration | planned | C13, C14, C15, C16, C17 |
| O10 | FR-011, AC10 | A rubric that matches its trusted copy adds no warning | integration | planned | C18 |
| O11 | FR-009, AC11, L4 | A branch that changes a rubric on purpose and installs it can start a review, under the trusted copy | integration | planned | C14 |
| O12 | FR-010, FR-013, AC12, T11 | A custom skill comes from the trunk when it tracks the skill. An untracked one that wfctl doesn't ship is refused. A group only the branch lists uses the branch's skill | integration | planned | C5, C19, C20 |
| O13 | FR-012, AC13, T16 | A plugin's rubric starts with a warning, and the run record marks it unverified | integration | planned | C21 |
| O14 | FR-014, AC14, T9, T10 | Trunk settings that can't be read, aren't valid, or can't be trusted stop `review start` with a fix. A trunk with no `wfctl.json` gives the default minimum | integration | planned | C22, C23, C24, C25, C26 |
| O15 | FR-015, AC15 | Each replaced setting has a warning naming the group and the setting, in the output and in the run record | integration | planned | C27 |
| O16 | FR-016, AC16 | The run record holds the rubric's source, path, hash, and whether the worktree's copy matched | integration | planned | C28 |
| O17 | FR-010, T8 | Skills from a wfctl package inside the worktree are never used as the trusted copy | integration | planned | C29 |
| O18 | FR-010, L5 | A trunk that ignores `.agents/` gets the installed package's rubric | integration | planned | C13, C40 |
| O19 | FR-006 | A panel over 20 after the branch's additions is refused, and the message names the group | integration | planned | C30 |
| O20 | FR-004; review-panel-from-trunk, Decision | If an override asks for a model the trunk doesn't, that model's reviewers are required too | integration | planned | C31 |
| O21 | FR-007; 1488-minimum-before-overrides, Verification | `review start`, `review groups`, `relay`, and `config review` use the same panel, and `config review` names the trunk as the source of a count it set | integration | planned | C32 |
| O22 | FR-009; 1488-run-saves-trusted-skills, Verification | Every link to another skill in the shipped rubrics leads to a file inside the saved copy | unit | planned | C33 |
| O23 | 1488-run-saves-trusted-skills, Consequences | The saved copy isn't counted as a review report | integration | planned | C34 |
| O24 | FR-004; review-panel-from-trunk, Consequences | If the first group's program is missing, the message names a sign-off of that group alone | integration | planned | C35 |
| O25 | SC-003; review-panel-from-trunk, Consequences | A run an older wfctl started without a required reviewer still completes | integration | reused | C36 |
| O26 | FR-019 | The panel skill gives each reviewer the path on the `rubric:` line, and describes required and optional reviewers | unit, walkthrough | planned | C37, C38 |
| O27 | FR-018 | Reviewer commands still come only from the trunk | integration | reused | C39 |
| O28 | User Story 4, SC-004 | In a consuming repository with default settings and up-to-date skills, three Claude reviewers run in each built-in group with no new warning | integration, walkthrough | planned | C40, C44 |
| O29 | User Story 4 | In that repository, skills from an older wfctl cause a warning and don't stop the review | integration, walkthrough | planned | C41, C44 |
| O30 | User Story 4, FR-003 | In that repository, a branch override approved before the upgrade still sets the panel | integration, walkthrough | planned | C42, C44 |
| O31 | FR-009; 1488-run-saves-trusted-skills, Decision | No file in the worktree changes the saved copy's text, including an uncommitted `.gitattributes` | integration | planned | C43 |
| O32 | Edge case 11 | A missing required reviewer doesn't change the message when the group is up to date or at its round limit | integration | planned | C45 |
| O33 | FR-017 | The documentation and the panel skill say the saved copy and hash show the instructions a run was given, and don't show that a reviewer followed them | unit, walkthrough | planned | C46, C47 |
| O35 | FR-020, edge case 12 | A branch that never listed a group `main` lists runs `main`'s panel and rubric, with no warning | integration | planned | C48 |
| O36 | FR-020, AC15 | A branch that removed a group `main` lists runs `main`'s panel and rubric. `review start` warns that the branch removed it, and the run record keeps the warning | integration | planned | C49, C50 |
| O34 | SC-005 | Saving the copy adds under half a second to `review start` | walkthrough | planned | C38 |

## Cases

Unless a row says otherwise, the trunk asks for two Claude reviewers, and the test runs in a temporary repository with an `origin`.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the branch commits a count of 1, and two reviewers are listed | O1 | yes |
| C2 | new: the working tree has an uncommitted count of 1, and two reviewers are listed | O1 | yes |
| C3 | new: the branch replaces Claude with a model the trunk has no command for, and both Claude reviewers run | O2 | yes |
| C4 | new: the branch asks for three Claude reviewers, and three run with no warning | O3 | |
| C5 | new: a group only the branch lists runs with the branch's skill, and the run record names the branch as the source | O3, O12 | yes |
| C6 | new: the branch asks for 1 and an approved override asks for 1, and one runs with the override's warning last | O4 | yes |
| C7 | new: the trunk asks for two Codex reviewers and `codex` isn't on `PATH`. `review start` exits 1 and names `codex` and the three choices | O5 | yes |
| C8 | new: after C7's refusal, the runs folder is empty and the next start is round 1 | O5 | yes |
| C9 | new: C7's setup with an approved override that drops Codex. The review starts and `review check` completes it | O6 | |
| C10 | new: only the branch asks for Codex and it isn't on `PATH`. The run starts without it, and `review check` completes it | O7 | |
| C11 | new: the branch commits another `skill`, and the trunk's is used with a warning | O8 | yes |
| C12 | new: the working tree has an uncommitted change to `skill`, with the same result | O8 | yes |
| C13 | new: the trunk ignores `.agents/` and the installed rubric is edited. The copy holds the package's text, with a warning | O9, O18 | yes |
| C14 | new: the branch commits an edit to `wfctl/agents/skills/code-review/` and installs it. The review starts, and the copy holds the trunk's text, with a warning | O9, O11 | yes |
| C15 | new: an uncommitted edit to a linked skill, once for each link form. The copy holds the trusted text, with a warning | O9 | yes |
| C16 | new: a committed edit to a linked skill, with the same result | O9 | yes |
| C17 | new: the branch deletes the rubric. The copy still holds it, and the warning says the worktree has none | O9 | yes |
| C18 | new: the rubric matches, and the output has no warning | O10 | |
| C19 | new: the trunk tracks a custom skill, and the branch edits it, once committed and once not. The copy holds the trunk's text | O12 | yes |
| C20 | new: the trunk lists a group whose skill is only an untracked file. `review start` refuses and says to commit it to the trunk | O12 | yes |
| C21 | new: the trunk names `agent-skills:review`. The run starts with a warning, and `run.json` marks the rubric unverified | O13 | yes |
| C22 | tests/test_review_cli.py::test_start_refuses_when_the_trunks_file_cannot_be_read | O14 | |
| C23 | new: the trunk's `review` key is a list, or `review.rounds` is text. `review start` refuses and names the file | O14 | yes |
| C24 | new: the clone has no `origin/HEAD`, and the branch's `trunk` names its own local branch. `review start` refuses and prints the `git remote set-head` command | O14 | yes |
| C25 | new: `origin` fetches only some branches. `review start` refuses and prints the `git config` command | O14 | yes |
| C26 | new: the trunk has no `wfctl.json` and the branch asks for 1. Three Claude reviewers run | O14 | yes |
| C27 | new: the branch lowers the count and changes the skill. Both warnings print, and `run.json` holds the same two in `replaced`, apart from `overrides` | O15 | yes |
| C28 | new: one run with a matching rubric and one with an edited rubric. `run.json` holds the source, path, hash, and what differs for each, and the hash matches the saved folder | O16 | yes |
| C29 | new: the wfctl package is inside the worktree and the trunk doesn't track the skill. `review start` refuses | O17 | yes |
| C30 | new: the trunk asks for 12 Claude reviewers and the branch adds 9 on another model. `review start` refuses and names the group. With 8, it starts | O19 | yes |
| C31 | new: an approved override adds Codex and it isn't on `PATH`. `review start` refuses | O20 | yes |
| C32 | new: the branch asks for 1, and all four commands use two reviewers. `config review --show-origin` names the trunk | O21 | yes |
| C33 | new: build the copy from the shipped skills and resolve each link to another skill in each shipped rubric | O22 | yes |
| C34 | new: start a run, then run `wfctl store reviews` and the check for unsaved reports. Neither lists `rubric/` | O23 | yes |
| C35 | new: the trunk's first group uses a program that isn't installed. The refusal names a sign-off of that group alone | O24 | yes |
| C36 | tests/test_review_cli.py::test_check_shows_the_unavailable_reason_and_completes_on_the_rest, changed to start from a saved `run.json` | O25 | |
| C37 | new: the panel skill names the `rubric:` line for each reviewer, and no longer says to read `.agents/skills/code-review/SKILL.md` | O26 | yes |
| C38 | walkthrough: the first one in `quickstart.md`, with a committed edit, an uncommitted one, and the timing | O26, O9, O15, O34 | |
| C39 | tests/test_review_cli.py::test_start_runs_the_trunks_command_when_the_branch_sets_another | O27 | |
| C40 | new: a consuming repository whose default branch is `dev`, with no `review` key, `.agents/` ignored, and one tracked skill of its own. Three Claude reviewers run in `security` and in `code`, on the package's rubric, with no warning | O18, O28 | yes |
| C41 | new: C40's repository with an older installed `code-review`. The review starts, and the warning names it | O29 | yes |
| C42 | new: C40's repository with a stored branch override for two Claude reviewers on `opus`. Two run, with today's override warning and no other | O30 | |
| C43 | new: an uncommitted `.gitattributes` sets `*.md text eol=crlf`. The copy's bytes match the trunk's | O31 | yes |
| C44 | walkthrough: the second one in `quickstart.md` | O28, O29, O30 | |
| C45 | new: C7's setup, once with nothing to review and once at the round limit. Each prints today's message | O32 | |
| C46 | new: `docs/reference.md` and the panel skill each say the saved copy doesn't show that a reviewer followed it | O33 | yes |
| C47 | review: read each new line `review start` prints, `run.json`, and the documentation. None of them says the rubric was followed or verified | O33 | |
| C48 | new: the trunk adds a group's entry, with two Claude and two Codex reviewers, after the branch was cut. The branch has no `wfctl.json`, and then one that lists only another group. The trunk's four run, with no warning, and `run.json` has no `replaced` | O35 | yes |
| C49 | new: the trunk and the merge base list a group. The branch removes it three ways: a committed edit, an uncommitted one, and deleting `wfctl.json`. Each time the trunk's panel runs, the warning prints, and `run.json` holds it in `replaced` | O36 | yes |
| C50 | new: C48's branch merges the trunk and then removes the group. The warning prints | O36 | yes |

The new `rubric:` line moves the roster down by one, so tests that read the roster by its position change for that alone, C39 included.

These existing tests describe behavior this change replaces, so their expectations change with it:

1. `tests/test_review_cli.py::test_start_keeps_the_working_trees_roster_whatever_the_trunk_sets`. The result still holds, but the name and docstring don't.
2. `tests/test_review_cli.py::test_start_marks_a_missing_model_and_says_which_reviewers_it_left_out` and `::test_start_where_no_reviewer_can_run_warns_and_still_exits_0`. In both, the trunk asks for the missing model, so `review start` now refuses.
3. `tests/test_review_cli.py::test_check_where_no_reviewer_could_run_says_so`. It starts from a saved `run.json`, as C36 does.
4. `tests/test_review_cli.py::test_start_warns_when_the_trunks_cap_cannot_be_used`. It now refuses.
5. `tests/test_review_cli.py::test_start_leaves_out_a_model_the_trunk_has_no_command_for`. The branch asks for one Claude reviewer where the trunk asks for two and two Codex, so the trunk's four now run beside the model that's left out.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C33, and C15 for both link forms: `../<skill>` and `.agents/skills/<skill>`. An absolute path isn't rewritten, as the design record says |
| P2 silence reads as success | C7, C20, C22, C25 |
| P3 presence stands in for the condition | C28: the hash is checked against the saved files, not only for being there. C47: a saved copy isn't presented as proof |
| P4 two components disagree | C32 |
| P5 gate trusts an input the actor can change | C1, C2, C11 to C17, C19, C24, C29, C43, C49 |
| P6 fallback inherits another's state | C24, C29 |
| P7 shipped step can't be invoked | C38 |
| P8 second host behaves like the first | no: the change is in `review start`, which runs the same under each host. The panel skill's text names a path, not a host command |
| P9 install leaves state behind | C41: a worktree with out-of-date skills reads as different, and the copy still comes from the package |
| P10 hand-edited value crashes | C23 |
| P11 instructions contradict the code | C37, C38 |

## Escalations

None.

## Assumptions

- A reviewer follows `../` links relative to the file that holds them. No test here shows what a real reviewer opens. A live scenario would, and it uses the maintainer's subscription, so it needs their approval first.
- Other tests that build a review repository without an `origin` may need one, since `review start` refuses without it. The full suite shows which.
- C40 to C42 and C44 use a repository shaped like a consuming one. No case runs in a real consuming repository.

## Completion criteria

- Every planned case passes in `uv run pytest -q -n 4`, and each case marked `yes` was seen failing first.
- C38, C44, and C47 are done on this branch's code, and their results are in the PR body's Validation section.
- `uv run wfctl install-skills` has run, and `uv run wfctl doctor` reports no drift.
- `wfctl status` shows both `review-panel-from-trunk` and `review-commands-from-trunk` as accepted.

## Assessment

Verdict: gaps

- TR-001 (BLOCKER) No case covers the refusal when a trusted rubric links to a skill with no trusted copy.
- TR-002 (MAJOR) Only the missing-program refusal is checked for writing no run and using no round.
- TR-003 (MAJOR) The link check stops at the rubric's own files, and no case covers the forms that must stay unchanged.
- TR-004 (MAJOR) No case shows the trunk's version of a shipped skill replacing the package's as a whole.
- TR-005 (MAJOR) The list of existing tests keeps one result that contradicts FR-020, and misses tests that change.
- TR-006 (MAJOR) No case covers a trunk whose `wfctl.json` doesn't list the group while the branch asks for less.
- TR-007 (MAJOR) The edit to `threat-model.md` under `wfctl/agents/` isn't under Policy and has no walkthrough.
- TR-008 (MINOR) C23 and C34 can't fail first as written.
- TR-009 (MINOR) Six cases leave out part of the outcome their obligations or sources state.
- TR-010 (MINOR) O9 and O15 don't list C38, and no obligation names SC-001 or SC-002.

Reviewed: test-plan.md (planned part) 61bcbee8a9a82c1d241a213ae7ee22d00c732e32 on 2026-12-30T22:45Z

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.

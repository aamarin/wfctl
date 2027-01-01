# Test plan: Reviews run at least the panel and rubric main asks for

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20 |
| spec.md | 65cda9afbcbfc6cdec12283caa6d3e555f6fa04c |
| plan.md | 349642a487aee04a824bf16a2dc2795202d47058 |
| research.md | 54cceff80b9cf37593c7a24ee56bee81e38adab8 |
| data-model.md | 62a0c3ab9312dce5e4a660008a7ccbbd491b351b |
| quickstart.md | 3bcae1ba16f35d590aace5c4b25539a60ddcbf1e |
| contracts/cli.md | 0cb322e7c29a53a483009bc532acf6758cffa14a |
| agreed-scope.md | f7a5e3b53677ee180a2f5ca64f69363929309f00 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/review-panel-from-trunk.md | 4ca47b08b9e3d18d378a5169b926bc7a90159a40 |
| docs/architecture/review-commands-from-trunk.md | 943c104e9b83e3870bf595b1ed3d9906331a88d5 |
| docs/architecture/local-review-overrides.md | 16309318b1c290e733d6abbf33aec7b6af7c99e1 |
| docs/architecture/design/1488-minimum-before-overrides.md | 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee |
| docs/architecture/design/1488-run-saves-trusted-skills.md | e2a244422ebeaa5242d615dad269d56c5bbad7fd |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so it claims no exemption, and each new test is committed failing before its code.

The change edits three files under `wfctl/agents/`, so the author runs `uv run wfctl install-skills` and exercises each one in C38:

1. `fanning-out-code-review/SKILL.md`
2. `reviewing-security/SKILL.md`
3. `architecture-decisions/references/threat-model.md`

## Obligations

Each code in `Source`, such as T5, is a threat or an allowed form in `review-panel-from-trunk`.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-015, SC-001, AC1, T1, T2 | A branch that asks for fewer reviewers, committed or not, still gets the trunk's count, with a warning that names the group and both counts | integration | planned | C1, C2 |
| O2 | FR-001, SC-001, AC2, T3 | A branch that replaces a model still runs the trunk's reviewers for the original model, with a warning | integration | planned | C3 |
| O3 | FR-002, AC3, L1, L2 | A reviewer or a group the branch adds runs | integration | planned | C4, C5 |
| O4 | FR-003, AC4, L3 | An approved override runs the smaller panel and prints its current warning | integration | planned | C6 |
| O5 | FR-004, AC5, T17 | A missing required reviewer makes `review start` exit 1. It writes no run, uses no round, and names the program and the three choices | integration | planned | C7, C8 |
| O6 | FR-004, AC6, L7 | An approved override that drops the missing model lets the review start and complete | integration | planned | C9 |
| O7 | FR-005, AC7, L6 | A missing optional reviewer is left out with today's warning, and the review completes | integration | planned | C10, C70 |
| O8 | FR-008, SC-001, AC8, T4 | A branch that names another rubric, committed or not, gets the trunk's | integration | planned | C11, C12 |
| O9 | FR-009, FR-011, SC-002, AC9, T5, T6, T7 | The saved copy holds the trusted text when the rubric or a linked skill is edited, committed or not, and `review start` warns | integration, walkthrough | planned | C13, C14, C15, C16, C17, C38 |
| O10 | FR-011, AC10 | A rubric that matches its trusted copy adds no warning | integration | planned | C18 |
| O11 | FR-009, AC11, L4 | A branch that changes a rubric on purpose and installs it can start a review, under the trusted copy | integration | planned | C14 |
| O12 | FR-010, FR-013, AC12, T11 | A custom skill comes from the trunk when it tracks the skill. An untracked one that wfctl doesn't ship is refused. A group only the branch lists uses the branch's skill | integration | planned | C5, C19, C20 |
| O13 | FR-012, AC13, T16 | A plugin's rubric starts with a warning, and the run record marks it unverified, in a group the trunk lists and in one only the branch lists. The panel skill says how a reviewer loads it | integration, unit | planned | C21, C37, C64 |
| O14 | FR-014, AC14, T9, T10 | Trunk settings that can't be read, aren't valid, or can't be trusted stop `review start` with a fix. A trunk with no `wfctl.json`, no `review` key, or no entry for a built-in group gives that group the default minimum | integration | planned | C22, C23, C24, C25, C26, C51 |
| O15 | FR-015, AC15 | Each replaced setting has a warning naming the group and the setting, in the output and in the run record | integration, walkthrough | planned | C27, C38 |
| O16 | FR-016, AC16 | The run record holds the rubric's source, path, hash, and whether the worktree's copy matched | integration | planned | C28 |
| O17 | FR-022, SC-002, T8 | Skills from an editable wfctl inside the checkout under review are never used as the trusted copy | integration | planned | C29 |
| O18 | FR-010, L5 | A trunk that ignores `.agents/` gets the installed package's rubric | integration | planned | C13, C40 |
| O19 | FR-006 | A panel over 20 after the branch's additions is refused, and the message names the group | integration | planned | C30 |
| O20 | FR-004; review-panel-from-trunk, Decision | If an override asks for a model the trunk doesn't, that model's reviewers are required too, and the refusal names the override | integration | planned | C31 |
| O21 | FR-007; 1488-minimum-before-overrides, Verification | `review start`, `review groups`, `relay`, and `config review` use the same panel, and `config review` names the trunk as the source of a count it set | integration | planned | C32 |
| O22 | FR-009; 1488-run-saves-trusted-skills, Verification | Every link to another skill, in every file of the copy, leads to a file inside the copy. No shipped rubric is refused | unit | planned | C33 |
| O23 | 1488-run-saves-trusted-skills, Consequences | The saved copy isn't counted as a review report, and the run's own reports still are, including those of a group named `rubric` | integration | planned | C34 |
| O24 | FR-004; review-panel-from-trunk, Consequences | If the first group's program is missing, the message names a sign-off of that group alone | integration | planned | C35 |
| O25 | SC-003; review-panel-from-trunk, Consequences | A run an older wfctl started without a required reviewer still completes | integration | reused | C36 |
| O26 | FR-019 | The panel skill gives each reviewer the path on the `rubric:` line, including one it asks a second time, and describes required and optional reviewers | unit, walkthrough | planned | C37, C38 |
| O27 | FR-018 | Reviewer commands still come only from the trunk | integration | reused | C39 |
| O28 | User Story 4, SC-004 | In a consuming repository with default settings and up-to-date skills, three Claude reviewers run in each built-in group with no new warning | integration, walkthrough | planned | C40, C44 |
| O29 | User Story 4 | In that repository, skills from an older wfctl cause a warning and don't stop the review | integration, walkthrough | planned | C41, C44 |
| O30 | User Story 4, FR-003 | In that repository, a branch override approved before the upgrade still sets the panel | integration, walkthrough | planned | C42, C44 |
| O31 | FR-009; 1488-run-saves-trusted-skills, Decision | No file in the worktree changes the saved copy's text, including an uncommitted `.gitattributes` | integration | planned | C43 |
| O32 | Edge case 11 | A missing required reviewer doesn't change the message when the group is up to date or at its round limit | integration | planned | C45 |
| O33 | FR-017 | The documentation and the panel skill say the saved copy and hash show the instructions a run was given, and don't show that a reviewer followed them | unit, walkthrough | planned | C46, C47 |
| O34 | SC-005 | Saving the copy adds under half a second to `review start` | walkthrough | planned | C38 |
| O35 | FR-020, edge case 12 | A branch that never listed a group `main` lists runs `main`'s panel and rubric, with no warning | integration | planned | C48 |
| O36 | FR-020, AC15 | A branch that removed a group `main` lists runs `main`'s panel and rubric. `review start` warns that the branch removed it, and the run record keeps the warning | integration | planned | C49, C50 |
| O37 | review-panel-from-trunk, Decision; contracts/cli.md | Every refusal exits 1, writes no run, and uses no round | integration | planned | C8, C20, C22, C23, C24, C25, C29, C30, C31, C35, C51, C52, C53, C54, C56, C57, C59, C62, C68, C69, C75, C76 |
| O38 | FR-010; review-panel-from-trunk, Decision | If the rubric leads to a skill with no trusted copy, directly or through another skill, `review start` refuses. The message names the skill and the file that holds the link | integration | planned | C52, C53, C76 |
| O39 | data-model.md, "Which text is a link to a skill" | A path that isn't a link to a skill doesn't stop a review. A path into a skills folder only the worktree has does | integration | planned | C54 |
| O40 | FR-010; data-model.md, "Trusted copy" | A skill the trunk tracks replaces the package's as a whole. `.agents/skills/` is used before `wfctl/agents/skills/`, and a symbolic link among a skill's other files is left out | integration | planned | C55, C60 |
| O41 | data-model.md, "Trusted copy" | A skill the trunk tracks as a symbolic link, or a rubric it tracks with no `SKILL.md`, is refused, and the package's text isn't used | integration | planned | C59 |
| O42 | FR-014, T10; review-commands-from-trunk, Consequences | `review start` refuses when the trunk would be read from a local branch, or when origin's default branch is the branch under review. With no `origin` at all, the message gives commands that work | integration | planned | C56, C57, C62 |
| O43 | FR-007; 1488-minimum-before-overrides, Verification | With an invalid `review.rounds` on the trunk, `review groups`, `relay`, and `config review` still use the trunk's reviewers | integration | planned | C58 |
| O44 | FR-011, SC-004 | A file only the worktree's copy of a skill has causes no warning | integration | planned | C61 |
| O45 | FR-020; data-model.md, "Removed groups" | If wfctl can't read which groups the merge base's `wfctl.json` lists, the trunk's group runs, and the warning says wfctl can't tell whether the branch removed it | integration | planned | C63 |
| O46 | FR-005; contracts/cli.md, "Unchanged" | If every reviewer in the panel is optional and none can run, the run starts with today's warning | integration | planned | C65 |
| O47 | design.md, "MVP Scope" item 6; plan.md, "Order of work" step 4 | The list of security controls names the reviewer minimum and the trusted rubric, and `reviewing-security` no longer says `review start` falls back to the branch's `wfctl.json` | unit, walkthrough | planned | C66, C38 |
| O48 | FR-019; review-panel-from-trunk, Consequences | If `review start` refuses in an unattended run, the panel skill has the agent ask the user with `wfctl ask` | unit, walkthrough | planned | C37, C38 |
| O49 | FR-009, FR-019; contracts/cli.md, the table of `rubric:` lines | The `rubric:` line leads to the saved copy for a trusted rubric. It gives the worktree's file for a group only the branch lists, and the plugin's name for a plugin | integration | planned | C5, C13, C21, C64 |
| O50 | plan.md, "How `review start` changes" step 8 | A start that stops while it saves the copy leaves no run, and the next start works | integration | planned | C67 |
| O51 | FR-010; data-model.md, "Which text is a link to a skill" | A link to a file that the trusted skill lacks and the worktree has is refused, and the message names the file. If the worktree lacks it too, the review starts | integration | planned | C68 |
| O52 | FR-004; data-model.md, "Required models" | A required model with no command on the trunk stops the review, and the message says so | integration | planned | C69 |
| O53 | design.md, "MVP Scope" item 4; plan.md, "How `review start` changes" | `review groups`, `relay`, and `config review` still work in a clone whose trunk can't be trusted | integration | planned | C71 |
| O54 | FR-022; User Story 4, scenario 4; L8 | A normal uv or pip install supplies the rubric wherever it is, with no warning and no network access | integration, walkthrough | planned | C74, C72 |
| O55 | FR-021 | `docs/reference.md` and the release note say when an installed wfctl can't supply the rubrics and how to repair it. `docs/reference.md` also says a branch can choose an older wfctl | unit, walkthrough | planned | C73, C47 |
| O56 | FR-022, SC-002, T18; User Story 4, scenario 5 | A package whose metadata names the checkout, a folder, file, or Git repository inside it, or a commit of this repository that isn't on the trunk, never supplies the rubric. The message says which, and following it lets the review start | integration, walkthrough | planned | C75, C78, C72 |
| O57 | FR-022, SC-002, T19, T20; User Story 4, scenario 5 | A package with a changed or missing rubric file, or with missing or damaged metadata, never supplies that rubric. The message says which, and following it lets the review start | integration, walkthrough | planned | C76, C78, C72 |
| O58 | FR-021, T21 | An older wfctl whose files match their hashes supplies the rubric, and the run record holds its version | integration | planned | C77 |

## Cases

Unless a row says otherwise, the trunk asks for two Claude reviewers, and the test runs in a temporary repository with an `origin`.

"Refuses cleanly" in a case means five things, which one shared helper checks:

1. `review start` exits 1.
2. The runs folder is unchanged.
3. No round is counted.
4. The output is the message `contracts/cli.md` gives for that refusal.
5. Once the test follows the printed fix, the same command starts the run as round 1.

For the refusals about the installed wfctl, item 5 restores the package's files and metadata as the printed commands would, since a test can't use the network. C78 checks the text of the commands, and C72 runs them as printed.

A sign-off counts as a fix only where a case says so. If a message gives more than one fix, the test follows the first one it can run in a temporary repository.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the branch commits a count of 1. Two reviewers are listed, and the warning names the group and both counts | O1 | yes |
| C2 | new: the working tree has an uncommitted count of 1, with the same result as C1 | O1 | yes |
| C3 | new: the branch replaces Claude with a model the trunk has no command for. Both Claude reviewers run, and the warning names the group and the counts | O2 | yes |
| C4 | new: the branch asks for three Claude reviewers, and three run with no warning | O3 | |
| C5 | new: a group only the branch lists runs with the branch's skill, and the run record names the branch as the source. The `rubric:` line gives the worktree's `.agents/skills/<skill>/SKILL.md` | O3, O12, O49 | yes |
| C6 | new: the branch asks for 1 and an approved override asks for 1, and one runs. The warning that the trunk's count replaces the branch's prints first. The override's warning prints last and says "1 claude reviewer instead of 2" | O4 | yes |
| C7 | new: the trunk asks for two Codex reviewers and `codex` isn't on `PATH`. `review start` exits 1 and names `codex` and the three choices. The override commands it prints let the review start, once in a group that also has Claude reviewers, and once in a group where Codex is the only model | O5 | yes |
| C8 | new: C7 refuses cleanly, and once `codex` is on `PATH`, the next start is round 1 | O5, O37 | yes |
| C9 | new: C7's setup with an approved override that drops Codex. The review starts and `review check` completes it | O6 | |
| C10 | new: only the branch asks for Codex and it isn't on `PATH`. The run starts without it and prints today's warning, and `review check` completes it | O7 | |
| C11 | new: the branch commits another `skill`, and the trunk's is used with a warning | O8 | yes |
| C12 | new: the working tree has an uncommitted change to `skill`, with the same result | O8 | yes |
| C13 | new: the trunk ignores `.agents/` and the installed rubric is edited. The copy holds the package's text, with a warning. The path on the `rubric:` line leads to the copy, and the file there holds the package's text | O9, O18, O49 | yes |
| C14 | new: the branch commits an edit to `wfctl/agents/skills/code-review/` and installs it. The package, the trunk, and the branch each have different text. The review starts, and the copy holds the trunk's text, with a warning | O9, O11 | yes |
| C15 | new: an uncommitted edit to a linked skill, once for each link form. One of the edits is to a file other than `SKILL.md`, reached only by a `../` path to that file. The copy holds the trusted text, and the warning names the linked skill and not the rubric. A last edit is to a skill the rubric reaches only through another one. The copy holds the trusted text, and no warning prints | O9 | yes |
| C16 | new: a committed edit to a linked skill, with the same result | O9 | yes |
| C17 | new: the branch deletes the rubric. The copy still holds it, and the warning says the worktree has none | O9 | yes |
| C18 | new: the rubric matches, and the output has no warning | O10 | |
| C19 | new: the trunk tracks a custom skill, and the branch edits it, once committed and once not. The copy holds the trunk's text | O12 | yes |
| C20 | new: the trunk lists a group whose skill is only an untracked file. `review start` refuses cleanly and says to commit it to the trunk | O12, O37 | yes |
| C21 | new: the trunk names `agent-skills:review`. The run starts with a warning, the `rubric:` line gives `agent-skills:review`, and `run.json` marks the rubric unverified | O13, O49 | yes |
| C22 | tests/test_review_cli.py::test_start_refuses_when_the_trunks_file_cannot_be_read, changed to use the shared helper | O14, O37 | |
| C23 | new: `review.rounds` on the trunk is text, then a negative number. `review start` refuses cleanly and names the setting and the trunk | O14, O37 | yes |
| C24 | new: the clone has no `origin/HEAD`, and the branch's `trunk` names another local branch, not the one under review. `review start` refuses cleanly and prints the `git remote set-head` command | O14, O37 | yes |
| C25 | new: `origin` fetches only some branches. `review start` refuses cleanly and prints the `git config` command | O14, O37 | yes |
| C26 | new: the branch asks for 1 with three kinds of trunk: no `wfctl.json`, one with no `review` key, and one that lists only another group. Each time three Claude reviewers run, with the warning | O14 | yes |
| C27 | new: the branch lowers the count and changes the skill. Both warnings print, and `run.json` holds the same two in `replaced`, apart from `overrides` | O15 | yes |
| C28 | new: one run whose rubric the trunk tracks and one whose rubric comes from the package. The first rubric matches the worktree's, and the second is edited there. `run.json` has the source `trunk` for the first and `package` for the second, and holds the path, hash, and what differs for each. The path is relative to the run's report folder and leads to the saved file, and the hash matches the saved folder | O16 | yes |
| C29 | new: an editable wfctl runs from a folder inside the checkout, and the trunk doesn't track the skill. `review start` refuses cleanly, and the message names that folder. It refuses the same way when the metadata names the folder through a symbolic link that's outside the checkout. The review starts in three setups: the editable folder is outside the checkout, the folder is in the `main` checkout and the review runs in a linked worktree, and the trunk tracks every skill the rubric leads to. If the package doesn't ship the skill either, the message is the one for a skill nobody has | O17, O37 | yes |
| C30 | new: the trunk asks for 12 Claude reviewers. The branch's `wfctl.json` lists only 9 on another model, which is a valid file today. `review start` refuses cleanly and names the group, and `review groups`, `relay`, and `config review` refuse with the same message. With 8, all four work | O19, O37 | yes |
| C31 | new: an approved override adds Codex and it isn't on `PATH`. `review start` refuses cleanly, and the message names the override and not `origin/main` | O20, O37 | yes |
| C32 | new: the branch asks for 1, and all four commands use two reviewers. `config review --show-origin` names the trunk. It also names the trunk for a group the branch doesn't list, and `wfctl.json` for a built-in group neither file lists | O21 | yes |
| C33 | new: build the copy from the shipped skills and check every file in it, including those in `references/`. No `.agents/skills/<name>` link is left to a skill the copy has. Every link leads to a file or folder in the copy. A bare `.agents/skills/` and a link to a skill the copy doesn't have are unchanged. Following links from each shipped rubric refuses none | O22 | yes |
| C34 | new: start a run in `code` and one in a group named `rubric`. Both runs have a `rubric/` folder. Before any report is written, `ReviewFolders._has_reports` returns false. After one report is written in each, it returns true, and `wfctl store state`, with `sync_security_findings` on, counts 2 files | O23 | yes |
| C35 | new: the trunk's first group uses a program that isn't installed. `review start` refuses cleanly, and names a sign-off of that group alone | O24, O37 | yes |
| C36 | tests/test_review_cli.py::test_check_shows_the_unavailable_reason_and_completes_on_the_rest, changed to start from a saved `run.json` | O25 | |
| C37 | new: the panel skill names the `rubric:` line where it dispatches a reviewer and where it asks one again. It no longer tells either to read `.agents/skills/code-review/SKILL.md`. It says a missing required reviewer is a refusal and an optional one is left out, and names `wfctl ask` for a refusal in an unattended run. It says a `<plugin>:<skill>` value is loaded as that plugin's skill, and keeps the ban on a Skill named `code-review` | O26, O48, O13 | yes |
| C38 | walkthrough: the first one in `quickstart.md`, with a committed edit, an uncommitted one, the three skill files, and the timing | O9, O15, O26, O34, O47, O48 | |
| C39 | tests/test_review_cli.py::test_start_runs_the_trunks_command_when_the_branch_sets_another | O27 | |
| C40 | new: a consuming repository whose default branch is `dev`, with no `review` key, `.agents/` ignored, and one tracked skill of its own. Three Claude reviewers run in `security` and in `code`, on the package's rubric, with no warning | O18, O28 | yes |
| C41 | new: C40's repository with an older installed `code-review`. The review starts, and the warning names it | O29 | yes |
| C42 | new: C40's repository with a stored branch override for two Claude reviewers on `opus`. Two run, with today's override warning and no other | O30 | |
| C43 | new: an uncommitted `.gitattributes` sets `*.md text eol=crlf`. The copy's bytes match the trunk's | O31 | yes |
| C44 | walkthrough: the second one in `quickstart.md` | O28, O29, O30 | |
| C45 | new: C7's setup, once with nothing to review and once at the round limit. Each prints today's message | O32 | |
| C46 | new: `docs/reference.md` and the panel skill each say the saved copy doesn't show that a reviewer followed it | O33 | yes |
| C47 | review: read each new line `review start` prints, `run.json`, and the documentation. None of them says the rubric was followed or verified. Then read `changes/1488.change.md`. It says when an installed wfctl can't supply the rubrics, and gives the commands that repair it. A test can't check this for good, since the release deletes the note | O33, O55 | |
| C48 | new: the trunk adds an entry for `security` after the branch was cut. It has two Claude and two Codex reviewers, and names a rubric the trunk tracks in place of `reviewing-security`. The branch has no `wfctl.json`, and then one that lists only another group. The trunk's four run on the trunk's rubric, with no warning, and `run.json` has no `replaced` | O35 | yes |
| C49 | new: the trunk and the merge base have C48's entry for `security`. The branch removes it three ways: a committed edit, an uncommitted one, and deleting `wfctl.json`. Each time the trunk's panel runs on the trunk's rubric, the warning prints, and `run.json` holds it in `replaced` | O36 | yes |
| C50 | new: C48's branch merges the trunk and then removes the group. The warning prints | O36 | yes |
| C51 | new: the trunk's `review` key is a list. `review start` refuses cleanly and names the file, as it does today | O14, O37 | |
| C52 | new: the trunk tracks a rubric that links to `house-rules`, once in each link form. Neither the trunk nor the package has `house-rules`, and the worktree has an untracked copy. `review start` refuses cleanly, and names the rubric, `house-rules`, and the file with the link | O38, O37 | yes |
| C53 | new: the trunk's rubric links to a tracked skill, and a file in that skill's `references/` folder links to C52's `house-rules`. `review start` refuses cleanly and names that file | O38, O37 | yes |
| C54 | new: the trunk's rubric mentions `../../docs/rules.md`, `../drawings/`, `.agents/skills/<skill>`, and, from its `references/` folder, `../scripts/check.sh` in its own folder. It also mentions `/home/me/app/.agents/skills/not-a-skill/SKILL.md`. The review starts, and the copy holds that path unchanged. It also mentions `../shared/rules.md`: with no `shared` folder in the worktree the review starts, and with an untracked `.agents/skills/shared/` it refuses cleanly | O39, O37 | yes |
| C55 | new: the trunk tracks `.agents/skills/code-review/` with different text and one file fewer than the package, and a symbolic link beside its `SKILL.md`. The copy holds exactly the trunk's regular files | O40 | yes |
| C56 | new: `main` declares `"trunk": "develop"`, the clone has a local `develop` and no `origin/develop`. `review start` refuses cleanly and prints `git fetch origin` | O42, O37 | yes |
| C57 | new: `origin/HEAD` names the pushed branch under review, whose `wfctl.json` sets `trunk` to a local branch that asks for one reviewer. `review start` refuses cleanly and prints the `git remote set-head` command. The result is the same with `WFCTL_BRANCH` set to another branch's name | O42, O37 | yes |
| C58 | new: `review.rounds` on the trunk is text and the branch asks for 1. `review groups`, `relay`, and `config review` each use two reviewers | O43 | yes |
| C59 | new: the trunk tracks the rubric three ways: its folder is a symbolic link, its `SKILL.md` is one, and it has no `SKILL.md`. The package ships the same skill. Each time `review start` refuses cleanly with that reason. The first two also refuse for a linked skill | O41, O37 | yes |
| C60 | new: the trunk tracks a skill under both `.agents/skills/` and `wfctl/agents/skills/` with different text. The copy holds the first | O40 | yes |
| C61 | new: the worktree's rubric folder has one extra file, and the rest matches. No warning prints, and the copy doesn't have the file | O44 | yes |
| C62 | new: the repository has no remote. `review start` refuses cleanly, and the message says to add `origin` and doesn't mention `remote.origin.fetch` | O42, O37 | yes |
| C63 | new: the trunk lists a group, the branch's file doesn't, and the merge base's `wfctl.json` isn't valid JSON. The trunk's panel runs, the warning says wfctl can't tell, and `run.json` holds it in `replaced`. With an unrelated mistake in that file, wfctl still reads the group names | O45 | yes |
| C64 | new: a group only the branch lists names `agent-skills:review`. The warning prints, the `rubric:` line gives `agent-skills:review`, and `run.json` has the source `plugin` and marks it unverified | O13, O49 | yes |
| C65 | new: a group only the branch lists asks for one Codex reviewer, the trunk has the command, and `codex` isn't on `PATH`. The run starts, with today's warning that no reviewer can run | O46 | |
| C66 | new: the shipped `threat-model.md` names the reviewer minimum and the trusted rubric in its list of security controls, and `reviewing-security` doesn't say `review start` falls back to the branch's `wfctl.json` | O47 | yes |
| C67 | new: writing the copy fails partway. There's no `run.json`, and `review check` finds no run. The next `review start` works, with a complete `rubric/` folder. The failed start still uses its round, as a start that fails partway does today | O50 | yes |
| C68 | new: the trunk's rubric links to `../house-rules/references/limits.md`, and the trunk tracks `house-rules` without that file. The worktree has it untracked. `review start` refuses cleanly and names the file. With no such file in the worktree, the review starts | O51, O37 | yes |
| C69 | new: a stored override asks for Codex, and then the trunk drops the `codex` command. `review start` refuses cleanly and says the trunk has no command for it | O52, O37 | yes |
| C70 | new: an override sets the Codex count in a group only the branch lists, and `codex` isn't on `PATH`. The run starts without it, with today's warning | O7 | |
| C71 | new: `review groups` and `config review` show the panel, and `relay` accepts a report, in C24's clone and in C62's repository | O53 | |
| C72 | walkthrough: the third one in `quickstart.md`, with a wfctl installed from this branch in the checkout's `.venv` | O54, O56, O57 | |
| C73 | new: `docs/reference.md` gives the reasons an installed wfctl can't supply the rubrics and the commands that repair it. It says a branch can choose an older wfctl, that this isn't a changed install, and that the PR diff and the run record show it | O55 | yes |
| C74 | new: a normal install in the checkout's `.venv`, and then one outside it. Each has metadata in uv's form, in pip's form with a compiled file that has no hash, and with no `direct_url.json`, as from a package index. Network calls raise an error. Each time the review starts on the package's text, with no warning. An extra file that `RECORD` doesn't list is left out of the copy. In one more setup, the repository is a partial clone without the commit wfctl was installed from. The review starts, and Git never contacts `origin` | O54 | yes |
| C75 | new: the package's files match their hashes, and its source is one of five: a folder inside the checkout, the same folder named through a symbolic link that's outside the checkout, a wheel inside it, a commit on the branch that the trunk doesn't have, and a separate Git repository in `vendor/wfctl`, at a commit the checkout's own repository doesn't have. Each time `review start` refuses cleanly and names the source. The review starts when the source is a commit on the trunk, even one named by the checkout's own `git+file` address, a commit this repository doesn't have, or a folder in another worktree | O56, O37 | yes |
| C76 | new: the install is broken nine ways: a rubric file is changed, one is deleted, `RECORD` is missing, `RECORD` has no hash for the file, `direct_url.json` isn't valid, it's valid and its URL was changed, `RECORD` lists a `direct_url.json` that's gone, the running package has no metadata, and it has none while another wfctl on Python's path does. Each time `review start` refuses cleanly and gives that reason, and the text of the package isn't used. It also refuses cleanly when the changed file is in a skill the rubric links to. The link is a `../` path that doesn't end in `SKILL.md`, and the worktree has no copy of the skill. The message gives the reason about the changed file, and names the rubric, the skill, and the file with the link. With a change only to a skill the rubric doesn't lead to, the review starts, and the copy leaves that skill out | O57, O38, O37 | yes |
| C77 | new: the installed wfctl is an older version whose files match their hashes. The review starts, the saved copy holds the older package's text, and `run.json` holds that version | O58 | yes |
| C78 | new: the exact commands `review start` prints for an installed wfctl it can't use. With a damaged record, the first command deletes the metadata folder and the second names no commit, even if the metadata gives one. With no metadata folder, only the second prints. With no `INSTALLER`, the pip command prints if that Python has pip, and the uv command if it doesn't. With a changed file, an install pip made gets the pip command and one uv made gets the uv command, and each names the address and commit in the metadata. For a source in the checkout, the address names no commit, and the line about the project's settings prints. A path with a space is quoted | O56, O57 | yes |

The new `rubric:` line moves the roster down by one, so tests that read the roster by its position change for that alone, C39 included.

These existing tests in `tests/test_review_cli.py` describe behavior this change replaces, so their expectations change with it:

1. `test_start_keeps_the_working_trees_roster_whatever_the_trunk_sets`. The trunk asks for one Claude reviewer and the branch has no `wfctl.json`, so one runs instead of three (FR-020). Its name and docstring change too.
2. `test_start_marks_a_missing_model_and_says_which_reviewers_it_left_out` and `test_start_where_no_reviewer_can_run_warns_and_still_exits_0`. In both, the trunk asks for the missing model, so `review start` now refuses. C10 and C65 keep the two warnings covered.
3. `test_check_where_no_reviewer_could_run_says_so`. It starts from a saved `run.json`, as C36 does.
4. `test_start_warns_when_the_trunks_cap_cannot_be_used`. It now refuses, as C23 does.
5. `test_start_leaves_out_a_model_the_trunk_has_no_command_for`. The branch asks for one Claude reviewer where the trunk asks for two and two Codex, so the trunk's four now run beside the model that's left out.
6. `test_groups_lists_a_custom_group_after_the_built_in_ones`. Its trunk has no `wfctl.json`, so the default minimum adds two Claude reviewers to `security`.
7. `test_start_runs_a_group_the_branch_removed_with_the_trunks_reviewers`. Its rubric isn't tracked on the trunk, so the setup commits it there. The panel stays the same.

Two tests in `tests/test_review_fanout_skill.py` change for FR-019:

1. `test_the_panel_sends_its_reviewers_to_the_rubric_by_path`. It requires a `.agents/skills/code-review` path in the two places C37 removes it from, so it looks for the `rubric:` line there instead. Its check that neither place tells a reviewer to use a Skill named `code-review` stays as it is.
2. `test_the_skill_launches_one_reviewer_per_id_with_only_three_values`. Each reviewer now gets four values, and the fourth is the one on the `rubric:` line.

If another existing test fails, compare what it expects with the obligations above. If one of them changes that behavior, update the test and name the obligation in its `Case evidence` row. Otherwise the failure is a regression, so fix the code and leave the test as it is.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C15, C33, C52, and C53 for both link forms, and C54 for paths that must not match. C29 and C75 for a folder named through a symbolic link. An absolute path isn't checked, as the design record says |
| P2 silence reads as success | C7, C20, C22, C25, C52, C53, C63, C76 |
| P3 presence stands in for the condition | C28: the hash is checked against the saved files, not only for being there. C47: a saved copy isn't presented as proof. C59: a rubric's folder with no usable `SKILL.md`. C75: a file that matches its hash can still be the branch's text |
| P4 two components disagree | C32, C58 |
| P5 gate trusts an input the actor can change | C1, C2, C11 to C17, C19, C24, C29, C43, C49, C52, C53, C56, C57, C75, C76 |
| P6 fallback inherits another's state | C24, C29, C55, C56, C59 |
| P7 shipped step can't be invoked | C38 |
| P8 second host behaves like the first | no: the change is in `review start`, which runs the same under each host. The panel skill's text names a path, not a host command |
| P9 install leaves state behind | C41: a worktree with out-of-date skills reads as different, and the copy still comes from the package. C61: a file an older install left behind causes no warning |
| P10 hand-edited value crashes | C23, C51, C63 |
| P11 instructions contradict the code | C37, C38, C66 |

## Escalations

None.

## Assumptions

- A reviewer follows `../` links relative to the file that holds them. No test here shows what a real reviewer opens. A live scenario would, and it uses the maintainer's subscription, so it needs their approval first.
- Other tests that build a review repository without an `origin` may need one, since `review start` refuses without it. The full suite shows which.
- C40 to C42 and C44 use a repository shaped like a consuming one. No case runs in a real consuming repository.

## Completion criteria

- Every planned case passes in `uv run pytest -q -n 4`, and each case marked `yes` was seen failing first.
- `uv run wfctl verify` passes. It runs the test suite, `ruff`, `mypy`, the import check, and the release note check.
- C38, C44, C47, and C72 are done on this branch's code, and their results are in the PR body's Validation section.
- `uv run wfctl install-skills` has run, and `uv run wfctl doctor` reports no drift.
- `wfctl status` shows both `review-panel-from-trunk` and `review-commands-from-trunk` as accepted.

## Assessment

Verdict: gaps

- TR-032 (MAJOR) C75 never uses the checkout itself as the source, as `uv tool install .` records it, so code that refuses only a folder inside the checkout would pass.
- TR-033 (MINOR) C78 doesn't clearly check the repair command for a wfctl built from the branch's commit, and naming that commit would install the same build again.

Reviewed: test-plan.md (planned part) 0661d6b766f31934b017704704299d2f976d4d7b on 2026-12-31T01:53Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov --cov-branch` on the tests below and on `tests/test_review.py`, `tests/test_review_cli.py`, `tests/test_config_review_cli.py`, `tests/test_overrides.py`, `tests/test_review_config.py`, and `tests/test_provenance.py`, read against the changed lines

Each failure line comes from a rerun of the failing commit in a separate copy of the repository. Two failures repeat, so the table shortens them:

1. "The review started" is `assert 0 == 1` on the exit code, where the case expects a refusal.
2. "No `rubric:` line" is `assert line is not None`, where the case reads the saved copy.

T029 is C29 and C75's source in the checkout itself, which closes PR-055 and TR-032. T030 is C78, which closes PR-056 and TR-033. With the code changed to refuse only a folder below the checkout, T029's test failed, so it does catch that mistake.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_review_minimum.py::test_a_branch_that_asks_for_fewer_reviewers_gets_the_trunks_count | failed at 5cf40603: `assert ['c1 claude'] == ['c1 claude', 'c2 claude']`; passes at 0a85eb52 |
| C2 | the same test, with the edit uncommitted | failed at 5cf40603: `assert ['c1 claude'] == ['c1 claude', 'c2 claude']`; passes at 0a85eb52 |
| C3 | tests/test_review_minimum.py::test_a_branch_cant_swap_the_trunks_reviewers_for_another_model | failed at 5cf40603: `assert [] == ['c3 claude', 'c4 claude']`; passes at 0a85eb52 |
| C4 | tests/test_review_minimum.py::test_a_branch_can_add_a_reviewer_and_hears_nothing | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C5 | tests/test_review_rubric_cli.py::test_a_group_only_the_branch_lists_uses_the_worktrees_rubric and ::test_the_record_names_the_branch_as_the_source_of_its_own_rubric | failed at bd0b6eda: `assert None == '.agents/skills/house-rules/SKILL.md'`; passes at 0a85eb52 |
| C6 | tests/test_review_minimum.py::test_an_approved_override_still_runs_the_smaller_panel | failed at 5cf40603: `assert ['⚠ code: 1 c... --unset -b'] == ['⚠ code: thi... --unset -b']`; passes at 0a85eb52 |
| C7 | tests/test_review_required_reviewers.py::test_a_missing_reviewer_main_asks_for_stops_the_review_until_an_override_drops_it | failed at e127630c: the review started; passes at 0a85eb52 |
| C8 | tests/test_review_required_reviewers.py::test_a_missing_reviewer_costs_no_round_and_runs_once_installed | failed at e127630c: the review started; passes at 0a85eb52 |
| C9 | tests/test_review_required_reviewers.py::test_an_approved_override_of_zero_lets_a_review_run_without_the_missing_reviewer | can't fail before: no review was refused for a missing model; passes at 0a85eb52 |
| C10 | tests/test_review_required_reviewers.py::test_a_missing_reviewer_only_the_branch_asks_for_is_left_out | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C11 | tests/test_review_minimum.py::test_a_branch_that_names_another_rubric_gets_the_trunks | failed at 5cf40603: `assert [] == ['⚠ code: thi... replaces it']`; passes at 0a85eb52 |
| C12 | the same test, with the edit uncommitted | failed at 5cf40603: `assert [] == ['⚠ code: thi... replaces it']`; passes at 0a85eb52 |
| C13 | tests/test_review_rubric_cli.py::test_an_edited_rubric_is_replaced_by_the_installed_one | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C14 | tests/test_review_rubric_cli.py::test_a_branch_that_changes_a_rubric_is_reviewed_under_mains | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C15 | tests/test_review_rubric_cli.py::test_an_edited_skill_the_rubric_leads_to_is_replaced_too | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C16 | tests/test_review_rubric_cli.py::test_a_committed_edit_to_a_linked_skill_is_replaced_too | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C17 | tests/test_review_rubric_cli.py::test_a_deleted_rubric_still_reaches_the_reviewers | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C18 | tests/test_review_rubric_cli.py::test_a_matching_rubric_adds_no_warning | can't fail before: the warning it rules out didn't exist; passes at 0a85eb52 |
| C19 | tests/test_review_rubric_cli.py::test_a_projects_own_rubric_comes_from_main | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C20 | tests/test_review_rubric_cli.py::test_a_rubric_only_the_worktree_has_is_refused | failed at bd0b6eda: the review started; passes at 0a85eb52 |
| C21 | tests/test_review_rubric_cli.py::test_a_plugins_rubric_starts_as_unverified | failed at bd0b6eda: `assert [] == ['⚠ audit: wf...s unverified']`; passes at 0a85eb52 |
| C22 | tests/test_review_cli.py::test_start_refuses_when_the_trunks_file_cannot_be_read | reused, changed to use the shared helper, with the same expected message; passes at 0a85eb52 |
| C23 | tests/test_review_untrusted_trunk.py::test_an_invalid_round_limit_on_main_stops_the_review | failed at e127630c: the review started, with `⚠ review.rounds on origin/main isn't a whole number of 0 or more; wfctl uses the default of 4`; passes at 0a85eb52 |
| C24 | tests/test_review_untrusted_trunk.py::test_a_clone_with_no_default_branch_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C25 | tests/test_review_untrusted_trunk.py::test_a_clone_that_fetches_only_some_branches_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C26 | tests/test_review_minimum.py::test_a_trunk_that_lists_no_code_group_still_sets_wfctls_default | failed at 5cf40603: `assert ['c1 claude'] == ['c1 claude',..., 'c3 claude']`; passes at 0a85eb52 |
| C27 | tests/test_review_minimum.py::test_the_run_record_keeps_each_replaced_setting_apart_from_the_overrides | failed at 5cf40603: `assert [] == ['⚠ code: thi... replaces it']`; passes at 0a85eb52 |
| C28 | tests/test_review_rubric_cli.py::test_the_record_says_where_the_rubric_came_from_and_what_differed | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C29 | tests/test_review_installed_rubric.py::test_a_wfctl_that_runs_from_the_checkouts_source_is_refused, ::test_a_wfctl_that_runs_from_source_outside_the_checkout_supplies_the_rubric, ::test_a_wfctl_that_runs_from_the_main_checkout_supplies_a_worktrees_rubric, ::test_source_in_the_checkout_is_fine_where_main_tracks_the_skills, and ::test_a_skill_the_unusable_wfctl_doesnt_ship_gets_the_other_message | failed at bd0b6eda: the review started, and no `rubric:` line in the setups that should start; passes at 0a85eb52 |
| C30 | tests/test_review_minimum.py::test_a_panel_past_the_limit_is_refused_by_every_command | failed at 5cf40603: `AssertionError: ('review', 'groups')`, the first command that didn't refuse; passes at 0a85eb52 |
| C31 | tests/test_review_required_reviewers.py::test_a_missing_reviewer_an_override_asks_for_stops_the_review_and_names_the_override | failed at e127630c: the review started; passes at 0a85eb52 |
| C32 | tests/test_review_minimum.py::test_the_commands_that_show_the_panel_use_the_trunks_reviewers and ::test_show_origin_names_the_file_each_count_came_from | failed at 5cf40603: `assert 'code      code-review         c1 c2 claude' in 'security  reviewing-security ...'`; passes at 0a85eb52 |
| C33 | tests/test_rubric.py::test_every_link_in_a_shipped_rubrics_copy_stays_in_the_copy | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C34 | tests/test_review_folders.py::test_the_saved_rubric_isnt_counted_as_a_report | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C35 | tests/test_review_required_reviewers.py::test_a_missing_program_in_the_first_group_names_the_sign_off_of_that_group_alone | failed at e127630c: the review started; passes at 0a85eb52 |
| C36 | tests/test_review_cli.py::test_check_shows_the_unavailable_reason_and_completes_on_the_rest | reused, changed to start from a saved `run.json`, with the same expected output; passes at 0a85eb52 |
| C37 | tests/test_review_fanout_skill.py::test_the_panel_sends_its_reviewers_to_the_saved_rubric, ::test_the_dispatch_list_says_how_to_load_a_plugins_rubric, ::test_the_skill_shows_the_rubric_line_review_start_prints, ::test_the_skill_treats_a_missing_required_reviewer_as_a_refusal, and ::test_the_skill_launches_one_reviewer_per_id_with_only_four_values | failed at 8cac83a0: ``assert '`rubric:` line' in 'A line with `model=`, such as ...'``; passes at 0a85eb52 |
| C38 | walkthrough | ran at 1dd27aac: a count of 1, committed and then uncommitted, ran two reviewers with the warning. An edited rubric was named in the warning, and the saved copy didn't hold the edit. `run.json` held `rubric` and `replaced`. An invalid `review.rounds` was refused. The three installed skill files say what the case asks. Over 9 starts each, the median was 0.697 s with the change and 0.372 s without it |
| C39 | tests/test_review_cli.py::test_start_runs_the_trunks_command_when_the_branch_sets_another | reused, changed only for the position of the roster below the `rubric:` line; passes at 0a85eb52 |
| C40 | tests/test_review_rubric_cli.py::test_a_project_with_default_settings_sees_no_new_warning | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C41 | tests/test_review_rubric_cli.py::test_skills_from_an_older_wfctl_cause_a_warning_and_no_refusal | failed at bd0b6eda: `assert [] == ['⚠ code: thi...trusted copy']`; passes at 0a85eb52 |
| C42 | tests/test_review_rubric_cli.py::test_an_override_approved_before_the_upgrade_still_sets_the_panel | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C43 | tests/test_review_rubric_cli.py::test_an_uncommitted_gitattributes_doesnt_change_the_copy | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C44 | walkthrough | steps 1 and 2 ran at 1dd27aac: three Claude reviewers started in each group with no warning, and an older installed `code-review` was named in a warning. The maintainer did step 3 at 0e05bd0f, and only `evidence/_rubric.py` has changed in `wfctl/` since, which doesn't read or apply overrides. They set a branch override for two Claude reviewers on `opus`. The panel had two, both on `opus`. wfctl printed one override warning for the count and one for the model, and `run.json` holds both. The override was set with this branch's wfctl, so C42 is the case that covers an override stored before the upgrade |
| C45 | tests/test_review_required_reviewers.py::test_a_missing_reviewer_doesnt_change_the_up_to_date_or_the_round_limit_message | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C46 | tests/test_review_fanout_skill.py::test_the_skill_says_the_saved_rubric_shows_no_reviewer_followed_it and tests/test_review_panel_docs.py::test_the_reference_says_the_saved_rubric_shows_no_reviewer_followed_it | failed at 8cac83a0: `assert "The saved copy shows which instructions the run was given. ..." in ...`; passes at 0a85eb52 |
| C47 | review | done at 48fc1588: no line of the output, `run.json`, the panel skill, or `docs/reference.md` says a rubric was followed or verified. The release note gives each reason an installed wfctl can't supply the rubric, and the repair commands |
| C48 | tests/test_review_minimum.py::test_a_group_the_trunk_added_later_runs_with_no_warning | failed at 5cf40603: `assert ['s1 claude',..., 's3 claude'] == ['s1 claude',...  codex exec']`; passes at 0a85eb52 |
| C49 | tests/test_review_minimum.py::test_a_group_the_branch_removed_runs_with_a_warning | failed at 5cf40603: `assert ['s1 claude',..., 's3 claude'] == ['s1 claude',...  codex exec']`; passes at 0a85eb52 |
| C50 | the same test, with the trunk merged first | failed at 5cf40603: `assert ['s1 claude',..., 's3 claude'] == ['s1 claude',...  codex exec']`; passes at 0a85eb52 |
| C51 | tests/test_review_cli.py::test_start_refuses_a_trunk_whose_review_key_is_a_list | can't fail before: `review start` already refused; passes at 0a85eb52 |
| C52 | tests/test_review_rubric_cli.py::test_a_link_to_a_skill_only_the_worktree_has_is_refused | failed at bd0b6eda: the review started; passes at 0a85eb52 |
| C53 | tests/test_review_rubric_cli.py::test_a_link_from_a_linked_skill_is_followed_too | failed at bd0b6eda: the review started; passes at 0a85eb52 |
| C54 | tests/test_review_rubric_cli.py::test_a_path_that_isnt_a_link_to_a_skill_is_left_alone and ::test_a_path_into_a_folder_only_the_worktree_has_is_refused | failed at bd0b6eda: no `rubric:` line, and the review started; passes at 0a85eb52 |
| C55 | tests/test_review_rubric_cli.py::test_a_skill_main_tracks_replaces_the_installed_one_as_a_whole | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C56 | tests/test_review_untrusted_trunk.py::test_a_trunk_only_this_clone_has_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C57 | tests/test_review_untrusted_trunk.py::test_a_clone_that_calls_the_branch_under_review_the_default_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C58 | tests/test_review_minimum.py::test_the_commands_that_show_the_panel_use_the_trunks_reviewers | failed at 5cf40603: `assert 'code      code-review         c1 c2 claude' in 'security  reviewing-security ...'`; passes at 0a85eb52 |
| C59 | tests/test_review_rubric_cli.py::test_a_rubric_main_tracks_as_a_symbolic_link_is_refused, ::test_a_linked_skill_main_tracks_as_a_symbolic_link_is_refused, and ::test_a_rubric_main_tracks_with_no_skill_file_is_refused | failed at bd0b6eda: the review started; passes at 0a85eb52 |
| C60 | tests/test_review_rubric_cli.py::test_the_agents_folder_on_main_is_used_before_wfctls_own | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C61 | tests/test_review_rubric_cli.py::test_a_file_only_the_worktree_has_isnt_a_difference | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C62 | tests/test_review_untrusted_trunk.py::test_a_repository_with_no_origin_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C63 | tests/test_review_minimum.py::test_an_old_file_wfctl_cant_read_leaves_the_removal_unknown | failed at 5cf40603: `assert ['s1 claude',..., 's3 claude'] == ['s1 claude',...  codex exec']`; passes at 0a85eb52 |
| C64 | tests/test_review_rubric_cli.py::test_a_plugins_rubric_starts_as_unverified | failed at bd0b6eda: `assert [] == ['⚠ audit: wf...s unverified']`; passes at 0a85eb52 |
| C65 | tests/test_review_required_reviewers.py::test_a_group_only_the_branch_lists_starts_with_every_reviewer_missing | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C66 | tests/test_reviewing_security_skill.py::test_the_reviewer_is_told_what_review_start_does_without_a_trunk and ::test_the_security_controls_include_the_minimum_panel_and_the_trusted_rubric | failed at 8cac83a0: ``assert "falls back to the branch's own `wfctl.json`" not in ...``; passes at 0a85eb52 |
| C67 | tests/test_review_rubric_cli.py::test_a_start_that_fails_while_saving_the_copy_leaves_no_run | failed at bd0b6eda: `assert 0 != 0`, since no copy was written and the start didn't fail; passes at 0a85eb52 |
| C68 | tests/test_review_rubric_cli.py::test_a_linked_file_only_the_worktree_has_is_refused and ::test_a_link_to_a_file_nobody_has_is_ignored | failed at bd0b6eda: the review started, and no `rubric:` line; passes at 0a85eb52 |
| C69 | tests/test_review_required_reviewers.py::test_an_override_whose_command_main_dropped_stops_the_review | failed at e127630c: the review started; passes at 0a85eb52 |
| C70 | tests/test_review_required_reviewers.py::test_a_group_only_the_branch_lists_starts_with_every_reviewer_missing | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C71 | tests/test_review_untrusted_trunk.py::test_the_other_commands_still_work_in_a_clone_wfctl_cant_trust | can't fail before: shows behavior the change keeps; passes at 0a85eb52 |
| C72 | walkthrough | ran at 1dd27aac, with installs made by pip and by uv: a normal install in `.venv` started with no warning. A changed skill file, a missing `RECORD`, an invalid `direct_url.json`, and a clone in `vendor/wfctl` were each refused with no run and no round used, and the review started after the printed commands ran. In the commands with the GitHub address, a local copy of this branch replaced the address. A real `uv tool install .` from a throwaway clone was refused, naming the checkout |
| C73 | tests/test_review_panel_docs.py::test_the_reference_says_when_an_installed_wfctl_cant_supply_the_rubric and ::test_the_reference_says_a_branch_can_choose_an_older_wfctl | failed at 8cac83a0: `assert "\n### When the installed wfctl can't supply the rubric\n" in "# wfctl reference..."`; passes at 0a85eb52 |
| C74 | tests/test_review_installed_rubric.py::test_a_normal_install_supplies_the_rubric_wherever_it_is and ::test_a_partial_clone_isnt_asked_to_download_the_installed_commit | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C75 | tests/test_review_installed_rubric.py::test_a_wfctl_installed_from_the_checkout_itself_is_refused, ::test_a_wfctl_built_from_a_path_inside_the_checkout_is_refused, and ::test_a_wfctl_the_branch_didnt_build_supplies_the_rubric | failed at bd0b6eda: the review started, and no `rubric:` line in the setups that should start; passes at 0a85eb52 |
| C76 | tests/test_review_installed_rubric.py::test_a_changed_rubric_file_is_refused, ::test_a_damaged_install_record_is_refused, ::test_a_running_wfctl_with_no_metadata_is_refused, ::test_a_changed_file_in_a_linked_skill_is_refused, and ::test_a_changed_file_the_rubric_doesnt_lead_to_stops_nothing | failed at bd0b6eda: the review started; passes at 0a85eb52. The gap analysis added four more kinds of damage to the second test |
| C77 | tests/test_review_installed_rubric.py::test_an_older_wfctl_supplies_its_own_rubric | failed at bd0b6eda: no `rubric:` line; passes at 0a85eb52 |
| C78 | tests/test_review_installed_rubric.py::test_a_wfctl_built_from_the_branchs_commit_is_repaired_from_a_release, ::test_the_command_uses_the_installer_that_can_repair_it, and ::test_a_path_with_a_space_is_quoted | failed at bd0b6eda: the review started; passes at 0a85eb52 |
| C79 | tests/test_review_installed_rubric.py::test_a_changed_file_from_a_package_index_is_repaired_from_the_newest_release, for O57 | can't fail before: the gap analysis added it after the code was committed; passes at 0a85eb52 |
| C80 | tests/test_review_rubric_cli.py::test_a_link_to_a_folder_inside_a_skill_is_followed, for O39 | can't fail before: the gap analysis added it after the code was committed; passes at 0a85eb52 |
| C81 | tests/test_review_rubric_cli.py::test_a_file_that_isnt_text_is_copied_as_it_is, for O9 | can't fail before: the gap analysis added it after the code was committed; passes at 0a85eb52 |
| C82 | tests/test_review_rubric_cli.py::test_a_rubric_git_cant_read_on_main_is_refused, for O37 | can't fail before: the gap analysis added it after the code was committed; passes at 0a85eb52 |
| C83 | tests/test_review_rubric_cli.py::test_a_path_with_a_placeholder_or_a_file_name_isnt_a_link, for O39 | can't fail before: the gap analysis added it after the code was committed; passes at 0a85eb52 |
| C84 | tests/test_review_untrusted_trunk.py::test_the_recovery_from_mains_broken_settings_is_the_documented_one, for O14 | can't fail before: it checks the recovery steps in `AGENTS.md` against the code, for a PR comment; passes at 0a85eb52 |
| C85 | tests/test_review_rubric_cli.py::test_a_linked_folder_is_trusted_whatever_its_name_is and ::test_a_linked_folder_only_the_worktree_has_is_refused_whatever_its_name_is, for O9 and O39 | failed at ca7ac48f: `assert 'Follow .agen...d/rules.md.\n' == 'Follow ../_s...d/rules.md.\n'`, and the review started; passes at 673cac00 |
| C86 | tests/test_review_rubric_cli.py::test_a_linked_file_beside_the_skills_is_trusted and ::test_a_linked_file_beside_the_skills_only_the_worktree_has_is_refused, for O9 and O39 | failed at ca7ac48f: `assert 'Follow .agen...s/rules.md.\n' == 'Follow ../rules.md.\n'`, and the review started; passes at 673cac00 |
| C87 | tests/test_review_rubric_cli.py::test_a_file_missing_from_the_rubrics_own_folder_is_refused, ::test_a_named_file_main_tracks_as_a_symbolic_link_is_refused, ::test_a_folder_missing_from_the_rubrics_own_folder_is_refused, and ::test_a_file_the_rubric_doesnt_name_stops_nothing, for O39 | failed at ca7ac48f, and at b49d5619 for the folder: the review started; passes at 673cac00. The last test can't fail before: it shows behavior the change keeps |
| C88 | tests/test_rubric.py::test_the_code_rubric_sends_no_reviewer_to_the_worktrees_skills, for O9 | failed at ca7ac48f: `assert 'skim the other skills' in ...`; passes at c2134f19 |
| C89 | tests/test_review_installed_rubric.py::test_a_damaged_install_record_is_refused, with a source changed to an editable one, for O57 | failed at ca7ac48f: the review started; passes at 3e6a3018 |
| C90 | tests/test_review_rubric_cli.py::test_links_in_text_that_isnt_utf_8_are_rewritten and ::test_a_link_in_text_that_isnt_utf_8_can_stop_the_review, and two more links in C52's test, for O9 and O39 | failed at 19752264: `assert b'R\xe9sum\xe...s/SKILL.md.\n' == b'R\xe9sum\xe...s/SKILL.md.\n'`, with the link not rewritten, and the review started; passes at 95d0f0cc |
| C91 | tests/test_review_rubric_cli.py::test_a_file_whose_name_isnt_utf_8_doesnt_stop_a_review, for O9 and O37 | failed at 19752264: `assert 1 == 0`, since the start crashed; passes at d880794a |
| C92 | tests/test_review_rubric_cli.py::test_an_image_written_into_the_text_isnt_a_path, for O39 | failed at 19752264: `assert 1 == 0`, since the start crashed; passes at 95d0f0cc |
| C93 | tests/test_review_rubric_cli.py::test_a_skills_folder_main_tracks_as_something_else_is_refused, for O41 and O37 | failed at 19752264: the review started; passes at 63d7c48f |
| C94 | tests/test_review_required_reviewers.py::test_the_printed_override_fits_the_limit_of_a_group and ::test_a_full_group_with_nobody_left_offers_no_override, for O5 | failed at 19752264: the printed commands didn't match; passes at 2c9719b5 |
| C95 | tests/test_reviewing_security_skill.py::test_the_reviewer_is_sent_to_the_copy_of_the_hardening_skill, for O9 | failed at 19752264: ``assert 'Read `../security-and-hardening/SKILL.md` as a reviewer' in ...``; passes at 6cb07837 |
| C96 | tests/test_review_rubric_cli.py::test_a_path_to_untrusted_text_is_refused_however_its_written and ::test_a_link_in_markup_is_rewritten, for O9 and O39 | failed at 9a2ae0bd: `assert [('_{}_', '_p...art.md'), ...] == []`, and `assert 'Follow _.age...ing_ first.\n' == 'Follow _../naming_ first.\n'`; passes at 4e9e1046 |
| C97 | tests/test_review_rubric_cli.py::test_a_file_beside_the_skills_is_followed_to_the_end, for O39 | failed at 9a2ae0bd: the review started; passes at 4e9e1046 |
| C98 | tests/test_review_rubric_cli.py::test_a_named_folder_that_holds_a_link_on_main_is_refused, for O39 and O37 | failed at 9a2ae0bd: the review started; passes at 4e9e1046 |
| C99 | tests/test_review_rubric_cli.py::test_a_name_with_a_wildcard_isnt_a_link, for O39 | failed at 8a7d9c90: the review was refused, for two wildcards in bold; passes at fc3f499d |
| C100 | tests/test_review_rubric_cli.py::test_an_unusual_file_name_in_the_rubrics_own_folder_is_a_link, for O39 | failed at 8a7d9c90: the review started; passes at fc3f499d |
| C101 | tests/test_review_fanout_skill.py::test_the_dispatch_list_keeps_reviewers_out_of_the_worktrees_skills, for O9 | failed at 8a7d9c90: `assert "Open every skill the rubric names from ..." in ...`; passes at 3ea62c59. 9a2c7dc4 added `.claude/skills`, which failed there and passes at ceb4be3b |
| C102 | tests/test_review_rubric_cli.py::test_no_spelling_of_the_folder_leads_out_of_the_copy, ::test_a_longer_way_to_write_the_folder_is_rewritten_too, and ::test_the_folders_name_alone_is_left_as_it_is, for O9 and O39 | failed at 441dafa8: a rubric that links to `résumé` was refused, and `.agents/./skills/` wasn't rewritten. Paths that start with a dot failed at e09bce99 with the new code. All pass at 6704b7b0. The third one can't fail before, since it holds what already worked |
| C103 | tests/test_review_rubric_cli.py::test_a_link_target_that_isnt_utf_8_doesnt_stop_a_review and ::test_a_link_with_a_name_too_long_for_a_file_is_refused, for O37 and O39 | failed at 441dafa8: the start crashed; passes at 6704b7b0 |
| C104 | tests/test_review_fanout_skill.py::test_a_group_only_the_branch_lists_reads_its_skills_in_the_worktree and ::test_no_other_instruction_sends_a_reviewer_to_the_worktrees_skills, for O9 | failed at 3e236f28: the text wasn't there, and `.agents/skills/` was; passes at a01a26a8 |
| C105 | tests/test_review_required_reviewers.py::test_a_full_group_with_two_missing_models_can_drop_one, for O5 | failed at 3e236f28: no override was offered; passes at a9c58cc4 |
| C106 | tests/test_review_rubric_cli.py::test_a_link_to_a_skill_nobody_has_is_refused_however_its_written, for O38 and O39 | failed at ccd88d8b: some forms in italics, bold, or after `@` started a review; passes at b53c3d67 |
| C107 | tests/test_review_rubric_cli.py::test_a_link_to_what_main_has_starts_however_its_written, for O22 and O39 | failed at ccd88d8b: a `../` link in a nested file was refused, and `../../skills/naming` wasn't rewritten; passes at b53c3d67 |
| C108 | tests/test_review_rubric_cli.py::test_a_placeholder_in_a_markdown_link_isnt_a_link and ::test_a_linked_file_with_brackets_in_its_name_is_still_checked, for O39 | the first failed at 80241f36: the review was refused; passes at b42de6ea. The second can't fail before, since it holds what already worked |
| C109 | tests/test_rubric.py::test_words_that_cant_be_paths_cost_almost_nothing, for the plan's limit of 0.5 seconds added | failed at 80241f36: it took over 1 second of CPU time; passes at b42de6ea |
| C110 | tests/test_review_rubric_cli.py::test_a_word_that_ends_a_sentence_in_italics_isnt_a_link, for O39 | can't fail before, since it holds what already worked; fails with the check in `_link` removed; passes at 2a7f8a89 |
| C111 | tests/test_review_installed_rubric.py::test_source_outside_the_checkout_whose_skills_lead_back_into_it_is_refused and ::test_source_outside_the_checkout_can_link_its_skills_to_another_folder, for O9 and O17 | the first failed at 27c739ba, with one skill linked and with the whole folder: the review started on the branch's text with no warning; passes at 63602f75. The second can't fail before, since it holds what already worked |
| C112 | tests/test_review_rubric_cli.py::test_a_skills_folder_main_tracks_as_something_else_is_refused, with `wfctl/agents/skills` and `wfctl/agents`, for O41 | failed at 27c739ba: the review started on the package's text; passes at 63602f75 |
| C113 | tests/test_review_rubric_cli.py::test_a_skill_only_the_second_folder_could_have_is_refused and ::test_a_skill_main_tracks_in_the_first_folder_doesnt_depend_on_the_second, for O40 and O41 | the first failed at 27c739ba: the review started; passes at 63602f75. The second can't fail before, since it holds what already worked |
| C114 | tests/test_review_rubric_cli.py::test_a_link_that_isnt_above_the_skills_stops_nothing, for O18 | with `.agents/commands`, failed at 27c739ba: the review was refused; passes at 63602f75. The other paths can't fail before |

At 80241f36, two more cases failed and pass at b42de6ea: C103 with a tracked skill whose name isn't UTF-8, and C107 with `../..//skills/` and `.././../skills//`.

At 6704b7b0, wfctl replaces the skills folder's name wherever it appears, and reads only plain paths to decide whether to refuse. C54, C83, and C99 now expect the name replaced in an example path too. C96 no longer expects a refusal for a path with no space around it, and C100 stopped expecting one for a name with a space, an escaped character, or no extension until b53c3d67 brought it back for a Markdown link. C102 checks that such a path stays in the copy instead. A separate script found no text still naming the worktree's folder, out of 9,000, and the skills wfctl ships are saved the same as at 3ea62c59.

C96 tries each kind of path in the forms Markdown can write it. 8a7d9c90 added forms with words inside the markup, which failed there and pass at fc3f499d. A separate script tried all 1,932 combinations of 69 forms and 28 paths at fc3f499d, and none started a review.

C23's test also covers a branch that merged the invalid limit. That case failed at 19752264, since the message named the branch's commit and not `origin/main`, and it passes at ac197e44.

C85 to C114 came from reviews and the walkthroughs of the finished code. C85 to C89 follow FR-010 and FR-022. `data-model.md` limits a skill's name to lowercase letters, digits, and hyphens, skips a link to the rubric's own folder, and skips the source file's hash for an editable install. The code is now stricter than `data-model.md` in those three places. It also differs from "Rewriting the links" there: the folder's name is replaced whether or not the copy has the skill, and in absolute paths and web links too. The design record has the current rule. `data-model.md` isn't edited, since it's an input this plan was reviewed against.

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/install/_provenance.py, `_parsed`, `_hashes`, and `_hex`, on a record that isn't text or a hash that can't be read | four more kinds of damage in C76's test |
| G2 | wfctl/cli.py, `_wfctl_repair`, a changed file with no recorded commit | supplemental case C79 |
| G3 | wfctl/evidence/_rubric.py, `_no_file`, a link to a folder | supplemental case C80 |
| G4 | wfctl/evidence/_rubric.py, `_texts` and `_rewritten`, a file that isn't UTF-8 | supplemental case C81 |
| G5 | wfctl/evidence/_rubric.py, `_blobs`, a file git can't read | supplemental case C82 |
| G6 | wfctl/evidence/_rubric.py, `_link_at`, a placeholder or a name no skill can have | supplemental case C83 |
| G7 | wfctl/evidence/_rubric.py, `_git`, a git command that fails | no test: the refs were resolved by the same start, and the error takes the same path as C82's |
| G8 | wfctl/evidence/_rubric.py, `_tracked_skills`, a submodule in a skill's folder | supplemental case C98 |
| G9 | wfctl/_review_config.py, `_names_in` and `listed_at`, a `review` that isn't valid or a file git can't read at the merge base | no test: both give the same answer as C63's file that isn't valid JSON |
| G10 | wfctl/_review_config.py, `removed_groups`, a branch with no commit in common with the trunk | no test: `commit_range` refuses the review next, since it has no commit to start from |
| G11 | wfctl/_review_config.py, `_text_at`, the two `git` failures | no test: the lines moved out of `_parse_at` unchanged |
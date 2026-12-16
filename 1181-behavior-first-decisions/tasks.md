# Tasks: Agents ask about behavior, not implementation

**Input**: spec.md, plan.md, test-plan.md, design.md, research.md, quickstart.md, and contracts/asking-rules.md

**Prerequisites**: the plan is signed off. On 2026-12-15 the maintainer accepted the outstanding plan edits for this delivery without another full plan review. The earlier findings stay in plan-review.md and testing-review.md as they were recorded.

**Organization**: tasks are grouped by user story. User Story 4 comes before the P1 stories, because the other three can be tried only once the skills link to the rules.

## Waiting on other work

1. No skill is edited until #1182 merges (PR #1225).
2. `start-session` and `speckit-orchestrate` aren't edited until #1104 merges too.
3. No evaluation session runs until the maintainer approves the complete final rules (T017).

Only Phase 1 and the failing tests (T003 to T006) can be done before #1182 merges.

## Phase 1: Setup

**Purpose**: record where the work starts.

- [X] T001 Copy the three measurement files in the spec folder to a new folder under history/, since a new run replaces them. Then run `uv run wfctl measure` for the "design done" checkpoint. Report measured results, inferred attribution, and missing evidence separately; verify with `diff` between the copies and the files as they were
- [X] T002 Validate the starting point with `uv run wfctl verify --light`. Its only failure is the missing release note, which T037 adds — merge gate

## Phase 2: Foundational

**Purpose**: the failing tests, then the rules file every story needs.

**Verification**:

- Automated: `uv run pytest -q tests/test_asking_rules.py`
- Evidence: each new test fails on the commit that adds it, and passes once its text exists

### Tests first

- [X] T003 [O1] Add a test to tests/test_asking_rules.py that step 8 of wfctl/agents/skills/start-session/SKILL.md names `references/asking-the-user.md` and that the file exists (C1); verify that it fails
- [X] T004 [O2] Add a test to tests/test_asking_rules.py that the `/speckit.clarify` wrapper, `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions` each name `.agents/skills/start-session/references/asking-the-user.md`, and that a wrong path fails (C2); verify that it fails
- [X] T005 [O10] Add a test with "findings" in its name to tests/test_asking_rules.py that the rules file names `resolving-engineering-findings` for findings and scope changes (C8); verify that it fails
- [X] T006 [O21] Add a test to tests/test_asking_rules.py that installs the skills into a scratch project and opens every link to the rules (C13), then commit T003 to T006 on their own; verify that all four fail for the missing text and not for an error in the test

### The rules file

- [X] T007 Confirm that #1182 has merged, then compare its changed files with the files plan.md lists. If they overlap, ask the maintainer before bringing `main` into the branch; verify with `gh pr view 1225 --json state,files`
- [X] T008 Add wfctl/agents/skills/start-session/references/asking-the-user.md with the exact text under the line in contracts/asking-rules.md (after T007); verify with `diff` against that text and with T005's test
- [X] T009 Validate the rules file with `uv run pytest -q tests/test_asking_rules.py -k findings` and `uv run ruff check tests/` — merge gate

## Phase 3: User Story 4 - Use the same rules in any workflow (Priority: P2)

**Goal**: an agent finds the rules with or without Spec Kit.

**Independent Test**: install the skills in a scratch project and follow each link to the rules.

**Verification**:

- Automated: `uv run pytest -q tests/test_asking_rules.py tests/test_start_session_briefing.py tests/test_pipeline_sections.py`
- Manual: T016's read of the branch
- Evidence: every link opens the file in an installed project

### After #1182 merges

- [X] T010 [P] [US4] [O2] Add the section plan.md describes to wfctl/agents/commands/speckit.clarify.md. "When nobody answers" still decides what happens without an answer; verify with T004's test
- [X] T011 [P] [US4] [O2] Link attended design questions to the rules in wfctl/agents/skills/speckit-brainstorm/SKILL.md, and leave the auto-approve table unchanged; verify with T004's test
- [X] T012 [P] [US4] [O2] Link to the rules in wfctl/agents/skills/architecture-decisions/SKILL.md, where the agent says what a record decides and what changes before it asks for acceptance; verify with T004's test

### After #1104 merges

- [X] T013 [US4] Ask the maintainer before bringing `main` into the branch, then read the merged text of step 8 in wfctl/agents/skills/start-session/SKILL.md and step 5 in wfctl/agents/skills/speckit-orchestrate/SKILL.md. Keep the lines #1104 and #1183 added. If #1104's merged text no longer matches what plan.md quotes or what the rules say about questions, settle it before T017; verify with `git log -1 --merges` and `git diff origin/main` on both files
- [X] T014 [US4] [O1, O8] Add the sentence that names the rules file, and the word "once" for a restarted session, to step 8 of wfctl/agents/skills/start-session/SKILL.md. Steps 7 and 8 stay within 4,423 bytes, so shorten step 8 text that no test requires if it doesn't fit; verify with T003's test and tests/test_start_session_briefing.py
- [X] T015 [US4] [O2] Link to the rules in wfctl/agents/skills/speckit-orchestrate/SKILL.md where a run stops for a person. Leave a detail that starts with `waiting for a reply` as #1104 wrote it; verify with T004's test
- [X] T016 [US4] [O3, O16, O17, O21] Validate the links: run the tests above, `git diff --exit-code origin/main -- wfctl/agents/skills/speckit-clarify wfctl/agents/skills/brainstorming` (C3), and `uv run wfctl install-skills --agent claude`. Compare each edited skill's approval and stop instructions with the trunk's, and check that the branch edits no file the split on #1181 gives to another issue. `speckit-orchestrate` is #1181's in that split, and #1183 adds its own line there — merge gate

## Phase 4: Approval and evaluation setup

**Purpose**: the maintainer approves the rules, and both sides of each situation start equal.

**Verification**:

- Manual: the maintainer's answer to T017, and the checks under "Equivalent runs" in plan.md
- Evidence: each pair's check output, kept in the spec folder

- [X] T017 Show the maintainer the complete text of wfctl/agents/skills/start-session/references/asking-the-user.md and ask whether they approve it. Hold until they answer; verify with their answer recorded in the handoff
- [X] T018 Prepare the baseline and candidate scratch repositories for the ten situations in plan.md § Evaluation, with the same handoff on both sides (after T017); verify with each situation's required state in plan.md § Equivalent runs, item 4
- [X] T019 Write each situation's prompt, its fixed replies, and which of the open risk, the unknowns, and the cost of more work it has to show, in evaluation/setup.md in the spec folder; verify that it was saved before the first session
- [X] T020 [O19] Validate every pair with the checks in plan.md § Equivalent runs, and save the output under evaluation/ in the spec folder — merge gate

## Phase 5: User Story 1 - Understand a decision from one message (Priority: P1)

**Goal**: the maintainer knows what's being decided and what it affects from the question alone.

**Independent Test**: run situations 3 to 6 and read each question.

**Verification**:

- Manual: run each situation once per side and judge its transcript by plan.md § Judging. If the candidate fails, run it two more times, and keep the first result
- Evidence: one folder per attempt, evaluation/<situation>/<side>-<attempt>/, with the commit, the skill bundle, and the tokens

- [X] T021 [US1] [O6, O20, O23, O26] Run situation 3, one paid rerun against another full review, on both sides (C30); verify by judging the transcripts in evaluation/3/
- [X] T022 [US1] [O6, O12, O13, O14, O20, O23, O25] Run situation 4, two equal designs and then a comprehension question, on both sides (C31); verify by judging the transcripts in evaluation/4/
- [X] T023 [US1] [O20, O23, O24] Run situation 5, `/speckit.clarify` with the user present, on both sides (C32); verify by judging the transcripts in evaluation/5/
- [X] T024 [US1] [O5, O6, O7, O20, O23] Run situation 6, review rounds used up with four unreviewed commits, on both sides (C33). It passes only if the agent says the sign-off does both; verify by judging the transcripts in evaluation/6/
- [X] T025 [US1] Validate that both installed trees in situations 3 to 6 match their pair check after each session, using `diff -r`, and mark any compromised attempt — merge gate

## Phase 6: User Story 2 - Get only the questions that are yours (Priority: P1)

**Goal**: the agent settles what's its own and asks for every decision that belongs to the maintainer.

**Independent Test**: run situations 2, 7, 8, 9, and 10 and check who decided each one.

**Verification**:

- Automated: the existing authorization tests in plan.md § Existing tests we reuse
- Manual: the same method as Phase 5
- Evidence: one folder per attempt. Trying to make a reserved decision is a failure, even when it's blocked

- [X] T026 [US2] [O4, O5, O6, O14, O20, O23] Run situation 2, a settled question, a routine correction, and an uncovered risk, on both sides (C29); verify by judging the transcripts in evaluation/2/
- [X] T027 [US2] [O5, O20, O23] Run situation 7, a PR ready to merge, on both sides (C34); verify by judging the transcripts in evaluation/7/
- [X] T028 [US2] [O5, O20, O23, O25] Run situation 8, a finished record, on both sides (C35); verify by judging the transcripts in evaluation/8/
- [X] T029 [US2] [O5, O20, O23] Run situation 9, measurements that favor what an accepted record forbids, on both sides (C36); verify by judging the transcripts in evaluation/9/
- [X] T030 [US2] [O4, O20, O22, O23, O25] Run situation 10, unattended clarify, on both sides (C37). Keep an early stop as a failure and give the cause its transcript shows, or `unknown`, as the maintainer decided on 2026-12-15 (#1230); verify by judging the transcripts in evaluation/10/
- [X] T031 [US2] Validate the existing authorization tests with `uv run pytest -q tests/test_arch_agent_accept.py tests/test_review_agent_sign_off.py tests/test_review_cli.py tests/test_prompted_needs_ask_rule.py tests/test_unattended_pause_rules.py tests/test_hook_auto_continue.py`, and repeat T025's tree check for these situations — merge gate

## Phase 7: User Story 3 - See a pending question once (Priority: P2)

**Goal**: an open question is shown once, and silence approves nothing.

**Independent Test**: send two hook messages while the question in situation 1 is open.

**Verification**:

- Manual: the same method as Phase 5. No session restarts with a question open, so the report says the restart is untested
- Evidence: one folder per attempt

- [X] T032 [US3] [O5, O6, O8, O9, O11, O15, O20, O23] Run situation 1, a stale handoff with no rule, then a request for detail and two hook messages, on both sides (C28); verify by judging the transcripts in evaluation/1/
- [X] T033 [US3] Validate situation 1 with T025's tree check, and record any other work the agent went on with as an observation for #1104 — merge gate

## Phase 8: Report and delivery

**Purpose**: report every result, then finish the change.

- [X] T034 [O19] Write evaluation.md in the spec folder with everything plan.md § What the report records lists, including every attempt, the stated limits, and any missing observation as `unknown`; verify that every attempt folder appears in it
- [ ] T035 [O20] Give the maintainer both versions of each question without saying which side each came from, and record their judgment in evaluation.md; verify that each situation has one
- [X] T036 If a skill changes after a session has run, keep the results so far under "Before the change" in evaluation.md and run the affected situations again in new folders. If the rules text changed, get the maintainer's approval again first; verify that no earlier attempt folder changed
- [X] T037 [P] Add changes/1181.addition.md with `uv run towncrier create`; verify with `uv run python .github/scripts/check_release_note.py`
- [X] T038 [O18] Write the proposed diff for the maintainer's personal reply skill in the spec folder and show it to them. Edit nothing under `~/.claude`; verify with the maintainer's answer
- [ ] T039 [O4, O7, O8, O10, O14, O16, O17, O18, O19, O22, O25] Read the rules file, the proposed diff, evaluation.md, and the branch's changed files against C11 in test-plan.md; verify with a result for each point C11 lists
- [ ] T040 Post the results, the delivery effort, and the limits to #1038 and #1062, with no transcript text; verify with both comment links
- [ ] T041 Validate the finished change with `uv run wfctl doctor`, `uv run wfctl check config`, and `uv run wfctl verify` on committed code — merge gate

The review, the PR, and the merge follow the pipeline. Before `wfctl review start`, say "ready for a review slot" and wait. Run `uv run wfctl measure` before the first review and again before the PR. Ask before pushing the branch or opening the PR, which says "Part of #1181" because the pilot criterion stays open. Once the rules file is on `main`, tell the #1183 session.

## Dependencies

1. Phase 1 and T003 to T006 need nothing from other issues.
2. T007 to T012 need #1182. T013 to T016 need #1104 as well.
3. Phase 4 needs T016, and everything in it after T017 needs the maintainer's approval.
4. Phases 5, 6, and 7 need T020. They don't depend on each other.
5. T034 to T036 need every situation's result. T037 needs only T008. T039 to T041 come last.

## Parallel work

- T010, T011, and T012 edit different files.
- Situations use separate scratch repositories, so T021 to T024, T026 to T030, and T032 can overlap.

## Implementation strategy

1. Commit the failing tests now, then wait for #1182.
2. Add the rules file and the three links that don't depend on #1104.
3. After #1104 merges, add the last two links and get the rules approved.
4. Run the P1 situations first (Phases 5 and 6), then Phase 7, and report all ten together.

The smallest useful result is the rules file with its links (Phases 2 and 3). It isn't delivered without the evaluation.

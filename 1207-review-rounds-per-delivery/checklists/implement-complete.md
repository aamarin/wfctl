Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
# Tasks: Review rounds per delivery

**Input**: `plan.md`, `spec.md`, `data-model.md`, `research.md`, `contracts/`, `quickstart.md`, and `test-plan.md`
**Design records**: `1207-delivery-records-start-counts.md`, `1207-note-lines-name-issue.md`, and `1207-earlier-names-from-reflog.md`, in `docs/architecture/design/`

Each delivery of an issue gets its own review rounds, and the maintainer can open the
next delivery or add rounds to the current one. The phases follow the delivery order in
`plan.md`, so the guard covers `wfctl review authorize` before the command exists.

## Format

`[ID] [P?] [Story] [Obligations] Description`

- `[P]` marks a task that edits different files from the tasks beside it and depends on
  none of them.
- `[O1, O4]` names the obligations in `test-plan.md` that a test task carries, and `C1`
  names a case there. The case's row says what the test does.
- Commit each new test before its code. Where `test-plan.md` says `yes` under "Fails
  before", run the test and see it fail first. The other cases pass today and have to
  keep passing.
- When a case needs commands from two phases, each phase adds its own part, and both
  tasks name the case.

## Before the first task

Both checks are done. The last plan review and testing review ran on 2026-12-15 and found no
BLOCKER, and the maintainer authorized the code.

They left 6 findings, PR-041 to PR-046 in `plan-review.md`. The tasks that fix them name
them: T017, T018, T020, T022, T025, T047, T049, and T052. `test-plan.md` and the files it
lists as inputs stay as they were reviewed, since an edit there needs another review. Where a
task and `data-model.md` or `research.md` disagree, follow the task.

---

## Phase 1: Setup

**Purpose**: Know what passes before anything changes.

- [X] T001 Run `uv run pytest -q tests/test_review.py tests/test_review_cli.py tests/test_review_rename.py tests/test_review_notes.py tests/test_review_gate.py tests/test_review_agent_sign_off.py tests/test_prompted_rules.py tests/test_worktree_guard.py tests/test_measure_summary.py`, and note any test that already fails. Validate setup with that command — merge gate

---

## Phase 2: Foundational

**Purpose**: The delivery record and the one function that counts a group's rounds. Every
story uses both.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_deliveries.py tests/test_review.py tests/test_review_agent_sign_off.py`
- Evidence: after 8 rounds in delivery 1, the first round of delivery 2 is round 1 of 4

### Tests first

- [X] T002 [O1, O3] Write C1, the #1079 sequence, in `tests/test_review_deliveries.py`. Open delivery 2 with the module's own function, since the command comes in Phase 5
- [X] T003 [O2, O16, O35, O42, O43] Write C3, C19, C42, C51, and C52 in `tests/test_review_deliveries.py`
- [X] T004 [O17, O52] Write C20 for `review start`, `wfctl status`, and the agent's sign-off, and the `round.json` half of C64, in `tests/test_review_deliveries.py`
- [X] T005 [O44] Write C53 in `tests/test_review_agent_sign_off.py`
- [X] T006 [O46] Write the start and status parts of C56 in `tests/test_review_deliveries.py`. They pass today
- [X] T007 [O28] Write C35 in `tests/test_review_deliveries.py`, before the locks exist

### Implementation

- [X] T008 Create `wfctl/evidence/_deliveries.py` with the `deliveries.json` reader and writer, every rule in `data-model.md` § Delivery record, and the `deliveries.lock` file lock. A broken rule raises an error naming the file. Export the public names from `wfctl/evidence/__init__.py`; verify with `tests/test_review_deliveries.py` and `uv run python .github/scripts/check_imports.py`
- [X] T009 Add the function that returns a group's `count`, `start`, `used`, and `limit` to `wfctl/evidence/_deliveries.py`, as `data-model.md` § A group's standing defines them. It takes the count that `_rounds_used` returns and doesn't change that function, since #1212 owns it; verify with C19 and C42 in `tests/test_review_deliveries.py`
- [X] T010 Add the function that opens a delivery to `wfctl/evidence/_deliveries.py`. It takes the issue's lock and brings the tally up to the count before recording it; verify with C1 in `tests/test_review_deliveries.py`
- [X] T011 Change `start` in `wfctl/_review.py` to take the group's lock and then the issue's lock, write `deliveries.json` before the round, write `round.json` in the tally folder, and write `delivery.json` before `run.json`. Don't change `run.json`. Check for an issue and for `WFCTL_STATE_DIR` before touching a delivery record; verify with C1, C3, C35, C51, C52, and C56 in `tests/test_review_deliveries.py`
- [X] T012 Make `_capped`, `agent_may_sign`, and `rounds_in_window` in `wfctl/_review.py`, and the agent's sign-off in `wfctl/cli.py`, read the standing. Keep the window of `last_run_blocker` starting at the person's sign-off alone; verify with C53 in `tests/test_review_agent_sign_off.py` and C20 in `tests/test_review_deliveries.py`
- [X] T013 Record `authorization` in `sign-off.json` from `sign_off` in `wfctl/_review.py`, read with the round counts before the prompt. A missing field reads as 0; verify with C42 in `tests/test_review_deliveries.py`
- [X] T014 Print the delivery in the first line of `wfctl review start`, and print the refusals for a lost or unreadable record and a lowered tally, in `wfctl/cli.py`. Show the same error on the review row through `wfctl/_evidence.py`. The wording is in `contracts/cli.md`; verify with C20 in `tests/test_review_deliveries.py`
- [X] T015 Validate Phase 2 with `uv run pytest -q tests/test_review_deliveries.py tests/test_review.py tests/test_review_cli.py tests/test_review_agent_sign_off.py`, `uv run mypy`, and `uv run ruff check wfctl/ tests/` — merge gate

**Checkpoint**: wfctl counts by delivery. Nobody can open a second one yet.

---

## Phase 3: User Story 2 - Keep the count within a delivery (P1)

**Goal**: A restart, a rebase, a rename, or a second branch never gives rounds back,
including a rename or a copy to another issue's number.

**Independent Test**: Reach the cap, then do each of those and start a review. Every start
is refused at 4 of 4.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_rename.py tests/test_review_deliveries.py`
- Evidence: the refusal after a rename gives the earlier branch name

### Tests first

- [X] T016 [US2] [O4, O5] Write C4, C5, C8, and C61 in `tests/test_review_rename.py`, and keep C6 and C7 passing. C6 and C7 check the new cap message in Phase 6
- [X] T017 [US2] [O55, O60] Write C67, C68, and C72 in `tests/test_review_rename.py`. Use real `git branch -m` and `git branch -c` commands, so a change in git's wording fails the test. The branch count in C67's message comes in Phase 6. In C72, also rename `scratch` to `scratch-2` at 4 of 4, and the next start is refused (PR-041)
- [X] T018 [US2] [O56, O57] Write C69, C70, and C71 in `tests/test_review_rename.py`. Add two sequences to C71. A branch that opened delivery 2 is renamed again within the issue and stays at 0 of 4 (PR-042). `626-old` at 4 of 4 is renamed to `983-a` and copied to `983-b`, and when `983-a` opens delivery 2, `983-b` stays at 4 of 4 (PR-043)
- [X] T019 [US2] [O58, O59] Write C73 and C74 in `tests/test_review_rename.py`
- [X] T020 [US2] [O61, O62] Keep C75 passing, and write C76 for `review start`, status, the agent's sign-off, and a person's sign-off, in `tests/test_review_rename.py`. Check that each refusal gives git's error, and that the sign-off warning says the earlier rounds still count (PR-046)

### Implementation

- [X] T021 [US2] Add `earlier_name_runs` to `wfctl/evidence/_deliveries.py`. The design record calls it `earlier_runs`, but `wfctl/_review.py` already has a function with that name. It reads the branch's reflog, follows the renamed and copied entries, and returns each group's runs under each earlier name. Skip the current name and any name that shares the current branch's state folder; verify with C69, C70, and C74 in `tests/test_review_rename.py`
- [X] T022 [US2] Add `earlier` to the standing in `wfctl/evidence/_deliveries.py`, less the numbers recorded by a person's sign-off and by every delivery this branch opened. Count every earlier name with a different issue or none, as `1207-earlier-names-from-reflog.md` says. `data-model.md` says "whose issue differs", which would skip a rename from `scratch` to `scratch-2` (PR-041). Read the reflog once for each command, as `plan.md` § Technical Context says; verify with C67, C68, C71, and C72 in `tests/test_review_rename.py`
- [X] T023 [US2] Record `earlier` in `sign-off.json` from `wfctl/_review.py`, and `branch` and `earlier` in the delivery record when a delivery opens. A malformed field in `sign-off.json` reads as none; verify with C71 in `tests/test_review_rename.py`
- [X] T024 [US2] Refuse the agent's sign-off in `agent_may_sign` and `wfctl/cli.py` while an earlier name has runs that the person's latest sign-off didn't record, and make status ask for the user; verify with C73 in `tests/test_review_rename.py`
- [X] T025 [US2] Refuse `review start` and the agent's sign-off, and show the error in status, when git can't read the reflog. Let a person's sign-off cover the commits with a warning. Each refusal gives git's error, and the warning says the earlier rounds still count (PR-046); verify with C76 in `tests/test_review_rename.py`
- [X] T026 [US2] Add the line naming the earlier branch to the cap refusal in `wfctl/cli.py`; verify with C67 in `tests/test_review_rename.py`
- [X] T027 [US2] Validate US2 with `uv run pytest -q tests/test_review_rename.py tests/test_review_deliveries.py tests/test_review_agent_sign_off.py` and `uv run mypy` — merge gate

**Checkpoint**: No change to a branch's name or history gives a used round back, apart
from the gaps `delivery-rounds-follow-branch.md` accepts.

---

## Phase 4: User Story 4 - Only a person authorizes (P1)

**Goal**: The guard and the `ask` rules cover `wfctl review authorize` before the command
ships.

**Independent Test**: Run each form in the threat model through the guard.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_gate.py tests/test_prompted_rules.py tests/test_worktree_guard.py`
- Evidence: every form under "Must keep catching" is refused, and L1 and L4 pass

### Tests first

- [X] T028 [US4] [O11, O12, O30] Write C14, C15, and C37 in `tests/test_review_gate.py`
- [X] T029 [P] [US4] [O13] Write C16 in `tests/test_prompted_rules.py`
- [X] T030 [P] [US4] [O36] Write C43 in `tests/test_worktree_guard.py`, running each form through the hook

### Implementation

- [X] T031 [US4] Add `review authorize` to `PROMPTED` in `wfctl/evidence/_prompted.py`, and a `prompt` rule for it in `wfctl/agents/codex/rules/wfctl.rules`. Update the comments that count three commands; verify with `tests/test_prompted_rules.py`
- [X] T032 [US4] Add `review authorize` to `_PERSON_COMMANDS` in `wfctl/_review_gate.py` with its own refusal text; verify with C14 and C15 in `tests/test_review_gate.py`
- [X] T033 [US4] Make the hook's early check in `wfctl/guard/_hook.py` look for `authorize` with quotes and backslashes removed; verify with C43 in `tests/test_worktree_guard.py`
- [X] T034 [US4] Validate US4 with `uv run pytest -q tests/test_review_gate.py tests/test_prompted.py tests/test_prompted_rules.py tests/test_prompted_needs_ask_rule.py tests/test_worktree_guard.py` and `uv run mypy` — merge gate

**Checkpoint**: The guard refuses every wrapped form of a command that doesn't exist yet.

---

## Phase 5: User Story 1 - Open the next delivery (P1) 🎯 MVP

**Goal**: The maintainer opens delivery 2, and every group starts again at round 1.

**Independent Test**: Use 8 rounds on one issue, run `wfctl review authorize delivery 2`,
and start a review on a new branch. It's round 1 of 4.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_authorize_cli.py tests/test_review_deliveries.py`
- Manual: step 2 of `quickstart.md`
- Evidence: `delivery 2 · round 1 of 4` in the first line of the run

### Tests first

- [X] T035 [US1] [O1, O37] Write C2 and C45 in `tests/test_review_authorize_cli.py`, and run C1 through the command too
- [X] T036 [US1] [O10, O40] Write the opening halves of C13 and C49 in `tests/test_review_authorize_cli.py`
- [X] T037 [US1] [O14, O17, O62] Write C17 for an opening, and the `authorize delivery` parts of C20 and C76, in `tests/test_review_authorize_cli.py`
- [X] T038 [P] [US1] [O15] Write the opening half of C18 in `tests/test_review_gate.py`
- [X] T039 [US1] [O25, O49] Write the opening half of C32, and the part of C59 where a delivery opens while another authorization waits, in `tests/test_review_authorize_cli.py`

### Implementation

- [X] T040 [US1] Add the refusals both authorize commands share to `wfctl/cli.py`, worded as in `contracts/cli.md` § Refusals. Run them before the prompt and again under the issue's lock; verify with C17, C20, C59, and C76 in `tests/test_review_authorize_cli.py`
- [X] T041 [US1] Call the approval check `wfctl review sign-off` uses, and at a terminal ask for the delivery number, in `wfctl/cli.py`; verify with C13 and C49 in `tests/test_review_authorize_cli.py`
- [X] T042 [US1] Add `wfctl review authorize delivery <number> --reason <text>` to `wfctl/cli.py`, with the output in `contracts/cli.md`; verify with C1, C2, and C45 in `tests/test_review_authorize_cli.py`, and C18 in `tests/test_review_gate.py`
- [X] T043 [US1] Log the `review-authorize` event with every field in `data-model.md` § Event, from `wfctl/cli.py`; verify with C32 in `tests/test_review_authorize_cli.py`
- [X] T044 [US1] Validate US1 with `uv run pytest -q tests/test_review_authorize_cli.py tests/test_review_deliveries.py tests/test_review_gate.py`, `uv run mypy`, and step 2 of `quickstart.md` — merge gate

**Checkpoint**: The #1079 problem is fixed on the local machine.

---

## Phase 6: User Story 3 - Add rounds to the current delivery (P1)

**Goal**: The maintainer adds a chosen number of rounds without approving any commit.

**Independent Test**: Reach 4 of 4, add 2 rounds, run both, and the next start is refused
at 6 of 6.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_authorize_cli.py tests/test_review_cli.py tests/test_review.py`
- Manual: step 3 of `quickstart.md`
- Evidence: `round 5 of 6` in the first line of the run, with earlier run folders unchanged

### Tests first

- [X] T045 [US3] [O6, O7, O8] Write C9, C10, and C11 in `tests/test_review_authorize_cli.py`
- [X] T046 [US3] [O9, O31, O32] Write C12, C38, and C39 in `tests/test_review_authorize_cli.py`
- [X] T047 [US3] [O10, O14, O17, O25, O40, O49, O62] Add the `authorize rounds` halves of C13, C17, C20, C32, C49, C59, and C76 in `tests/test_review_authorize_cli.py`. C76 runs `authorize rounds` as well as `authorize delivery` (PR-044)
- [X] T048 [P] [US3] [O15] Write the added-rounds half of C18 in `tests/test_review_gate.py`
- [X] T049 [US3] [O19, O39, O60] Write C22 and C48 in `tests/test_review_cli.py`, and check the new cap message in C6, C7, and C67 in `tests/test_review_rename.py`. Add a row to C22 where #983 has 2 rounds from before this change, all run by another branch, and `626-old` with 2 runs is renamed to `983-b`. The message says 2 of the 4 rounds ran on this branch (PR-045)
- [X] T050 [US3] [O24, O47, O50, O51] Keep C30 and C31 passing, and write C44 and the local halves of C57, C60, and C63, in `tests/test_review_cli.py`

### Implementation

- [X] T051 [US3] Add `wfctl review authorize rounds <count> --delivery <number> --reason <text>` to `wfctl/cli.py`, and the function that appends to `added` in `wfctl/evidence/_deliveries.py`; verify with C9, C10, C11, C12, C38, and C39 in `tests/test_review_authorize_cli.py`, C18 in `tests/test_review_gate.py`, and C57 in `tests/test_review_cli.py`
- [X] T052 [US3] Reword the cap refusal in `wfctl/cli.py` and the capped reason and remedy in `wfctl/_evidence.py` to name the delivery, the limit, this branch's rounds, and both choices. Count this branch's rounds as `research.md` R-004 says, but for rounds with no `round.json`, use the run records under the current name and under earlier names for the same issue only, so no run counts twice (PR-045). A group marked to run first keeps only its own sign-off; verify with C22 and C48 in `tests/test_review_cli.py`
- [X] T053 [US3] Let a person's sign-off in `wfctl/cli.py` cover the commits when the delivery record is missing or unreadable, leave `authorization` out, and warn; verify with C63 in `tests/test_review_cli.py`
- [X] T054 [US3] Make the agent's sign-off in `wfctl/cli.py` take the issue's lock after the branch's mode lock, and read the used rounds and limit again before it writes; verify with C60 in `tests/test_review_cli.py`
- [X] T055 [US3] Validate US3 with `uv run pytest -q tests/test_review_authorize_cli.py tests/test_review_cli.py tests/test_review.py tests/test_review_rename.py tests/test_review_agent_sign_off.py`, `uv run mypy`, and step 3 of `quickstart.md` — merge gate

**Checkpoint**: The maintainer has three separate decisions on the local machine.

---

## Phase 7: User Story 5 - Every check agrees (P2)

**Goal**: The `review` check on GitHub finds the same delivery and limit as the local
checks, using only the review notes.

**Independent Test**: Compare `review start`, status, the agent's sign-off, and the
`review` check at every count from 0 to 6 on an issue with two deliveries.

**Verification**:

- Automated: `uv run pytest -q tests/test_review_notes.py tests/test_review_agent_sign_off.py tests/test_review_store.py`
- Evidence: the agent's sign-off is refused at 4 of 6 in both places, and counted at 6 of 6

### Tests first

- [X] T056 [US5] [O20, O45, O52] Write C23, C24, C54, C55, and the `delivery.json` half of C64 in `tests/test_review_notes.py`
- [X] T057 [US5] [O21, O22, O23, O33] Write C25, C26, C28, C29, and C40 in `tests/test_review_notes.py`
- [X] T058 [US5] [O15, O34, O46, O48] Write C27, C41, C58, and the note part of C56 in `tests/test_review_notes.py`
- [X] T059 [US5] [O29, O38, O53] Write C36, C47, C62, and C65 in `tests/test_review_notes.py`
- [X] T060 [US5] [O9, O24, O38, O47, O50, O51] Write C46, and the note halves of C44, C57, C60, and C63, in `tests/test_review_notes.py`
- [X] T061 [US5] [O18, O41, O54] Write C21, C50, and C66 in `tests/test_review_agent_sign_off.py`

### Implementation

- [X] T062 [US5] Add the builders and parsers for the four new lines to `wfctl/_review_notes.py`, as `contracts/review-notes.md` gives them. Ignore any other form; verify with C40 in `tests/test_review_notes.py`
- [X] T063 [US5] Change `_recount` and its callers in `wfctl/_review_notes.py` to follow `contracts/review-notes.md` § Reading. Read only the lines of the issue the agent's sign-off names; verify with C24, C25, C26, C28, C29, C41, and C58 in `tests/test_review_notes.py`, and C21, C50, and C66 in `tests/test_review_agent_sign_off.py`
- [X] T064 [US5] Make `wfctl review check` in `wfctl/cli.py` write the round's line from `delivery.json` and every authorization that still applies; verify with C23, C47, C54, C55, C56, and C64 in `tests/test_review_notes.py`
- [X] T065 [US5] Make both authorize commands in `wfctl/cli.py` write and send their note line, with the two failure messages in `contracts/cli.md`; verify with C27 and C36 in `tests/test_review_notes.py`
- [X] T066 [US5] Write the `sign-off follows` line after a person's sign-off, and the agent's lines in the order `contracts/review-notes.md` § Writing gives, in `wfctl/cli.py`. Stop at the first failed write; verify with C44, C46, C57, C60, C62, C63, and C65 in `tests/test_review_notes.py`
- [X] T067 [US5] Validate US5 with `uv run pytest -q tests/test_review_notes.py tests/test_review_agent_sign_off.py tests/test_review_store.py tests/test_review_workflow.py tests/test_review_cli.py` and `uv run mypy` — merge gate

**Checkpoint**: All four checks give the same rounds and limit.

---

## Phase 8: User Story 6 - See how often more review was needed (P3)

**Goal**: The branch's measurement lists each authorization.

**Independent Test**: Open a delivery, add rounds, and read the measurement.

**Verification**:

- Automated: `uv run pytest -q tests/test_measure_summary.py tests/test_measure_records.py tests/test_measure_collect.py`
- Evidence: each authorization appears once with its reason, and no other event's reason does

### Tests first

- [X] T068 [US6] [O26] Write C33 in `tests/test_measure_summary.py`

### Implementation

- [X] T069 [US6] Read `review-authorize` events in `wfctl/evidence/_measure/_sources.py`, keep `reason` for that event only, and update the comment that says no typed reason is published; verify with C33 in `tests/test_measure_summary.py`
- [X] T070 [US6] Summarize and print each authorization in `wfctl/evidence/_measure/_summary.py` and `wfctl/evidence/_measure/_render.py`; verify with C33 in `tests/test_measure_summary.py`
- [X] T071 [US6] Validate US6 with `uv run pytest -q tests/test_measure_summary.py tests/test_measure_records.py tests/test_measure_collect.py tests/test_measure_reviews.py tests/test_findings_measure.py` and `uv run mypy` — merge gate

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: The documents and skills describe the commands as they work, and the whole
change passes once on committed code.

- [X] T072 [P] Update T21, and the lists of person-only commands, in `THREAT_MODEL.md`; verify by comparing them with `docs/architecture/delivery-rounds-follow-branch.md`
- [X] T073 [P] Describe deliveries and both authorize commands in `docs/reference.md`, `README.md`, and `AGENTS.md`, including the sections that say only a sign-off gives more rounds and that three commands wait on a person; verify by running each command as written in a scratch repository
- [X] T074 [P] Update the round cap steps in `wfctl/agents/skills/fanning-out-code-review/SKILL.md` and `wfctl/agents/skills/opening-a-change/SKILL.md` to offer more rounds, a new delivery, and a sign-off as separate choices; verify with `uv run pytest -q tests/test_review_fanout_skill.py tests/test_skill_commands.py tests/test_skill_cross_references.py`
- [X] T075 [P] Create `changes/1207.change.md`, with one line saying that nobody should run an older wfctl on an issue after its first authorization; verify with the release note check in `wfctl.json`
- [X] T076 [O27] Run `uv run wfctl install-skills`, do the C34 walkthrough in a scratch repository with its own `XDG_STATE_HOME`, and record it under `Implementation` in `test-plan.md`
- [X] T077 Reread the diff for duplicate counting code and unclear names in `wfctl/_review.py`, `wfctl/cli.py`, and `wfctl/evidence/_deliveries.py`, and clean up without changing behavior; verify with the test command in `quickstart.md`
- [X] T078 Run the branch coverage in `AGENTS.md` § Testing conventions over the changed tests, and add a test for any changed line that a behavior needs and no test runs; verify by running the coverage again
- [X] T079 Check whether #1212 or #1182 merged first. If either did, rebase; verify with the Phase 3 test command for #1212 and the Phase 8 one for #1182
- [X] T080 Validate the branch on committed code with one `uv run wfctl verify`, then `uv run wfctl doctor` — merge gate

The review and the PR aren't tasks, since the pipeline runs them after `implement`. Before
any `wfctl review start`, say "ready for a review slot" and wait for the main session. The
PR body gives the `wfctl measure` figures and the worktree-guard exception, and says that
Claude Code's prompt for `wfctl review authorize` hasn't been tried.

---

## Dependencies & Execution Order

| Phase | Needs | Why |
|---|---|---|
| 2 Foundational | 1 | Every story reads the delivery record |
| 3 US2 | 2 | The earlier names add to the standing |
| 4 US4 | 1 | It edits only the guard and the rules, so it can run beside Phases 2 and 3 |
| 5 US1 | 2, 3, 4 | The guard has to cover the command before it ships, and an opening records the earlier runs |
| 6 US3 | 5 | Both commands share the refusals and the approval |
| 7 US5 | 6 | The notes carry openings and added rounds |
| 8 US6 | 6 | It reads the events both commands log |
| 9 Polish | All | The documents describe the finished commands |

Within a phase, the tests come first. T008 comes before T009, and T009 before T011 and T012.

## Parallel Opportunities

Most tasks edit `wfctl/_review.py`, `wfctl/cli.py`, or one shared test file, so few can run
side by side:

- Phase 4 can run beside Phases 2 and 3.
- T029 and T030 can run beside T028.
- Phase 8 can run beside Phase 7.
- T072, T073, T074, and T075 edit different files.

## Implementation Strategy

Phases 1 - 5 fix the problem #1079 hit on the local machine, so they're the smallest useful
version. They aren't ready to ship alone. Until Phase 7, GitHub counts every delivery's
rounds together, so it could accept the agent's sign-off before the new delivery used its
own. `/speckit.decompose` decides the PR boundaries.
~~~~

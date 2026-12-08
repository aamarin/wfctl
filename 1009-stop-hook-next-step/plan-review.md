# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 962eedadd986d067b5aa9347d8cd18da6ea15048 | technical strategy |
| spec.md | 572b81d3e44605c3fca5036012fb2f2cb348df02 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 5ac33b71945605cf63c19f4e16145a50edc92b57 | design-record index |
| docs/architecture/design/1009-hold-names-person-approval.md | a9e5ba0516e93b73cfb28489ff44d44cdb531a7a | design record |
| docs/architecture/design/1009-hook-reads-status-output.md | 5dded5b8094e8aaac4dc4a850072a2338afcf929 | design record |
| docs/architecture/design/1009-turn-owner-from-prompt-hook.md | 3110309a56b67e09c48755fe3351420d1ad35709 | design record |
| docs/architecture/stop-hook-continues-autonomous-run.md | b6ff511b61723b5e4815639b69b19ec54b244e9b | level-2 record (branch adds) |
| docs/architecture/autonomous-run-stop-condition.md | 31ccdb1683512f3f496af8bb8fd177883f8c1fd9 | level-2 record (branch edits) |
| docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md | 1a00a1f5e05ba6438d8088c0b1192cb581095d3e | level-2 record (branch edits) |
| research.md | cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8 | planning evidence |
| data-model.md | 005bfc95ed09399c21a75262f1a8fc96f3197a43 | planning evidence |
| quickstart.md | e74ecf4874b2e89cd1e4de794ce2fa581b6b240e | planning evidence |
| contracts/hook-auto-continue.md | d2d2cb8cd8482edef9a582ee49d21e5179eef46b | contract |
| contracts/hook-user-prompt.md | 4d80b9d888eddd6a921131196c317c690f614150 | contract |
| contracts/orchestrate-skill.md | f897d409685b362a664ac2eb64a570da82fdd435 | contract |
| test-plan.md | 49749d8846aa3ed10a7828beb86e84d8ab91e657 | test plan |
| scans/clarify.md | 434a1aa4a6517ee424bd4e4a0f38b956887abc96 | clarify scan |
| AGENTS.md | 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14 | substituted gates |
| plan-review.plan.md | 45c3f7b4a28e11ea4f41f076da35d9fb38c2d3a6 | base of this re-review |

The `test-plan.md` identity is the file as read, before this review replaced its `## Assessment` section.

## Review scope

- Re-review: the earlier report exists, and the plan copy `plan-review.plan.md` exists with the identity the earlier report recorded for `plan.md` (45c3f7b4…).
- Changed since the earlier report: `plan.md §Project Structure` (the `test_hook_auto_continue.py` placement now reads C31 - C33) and `§Order of work` item 4 (cites C31 - C33, and adds the `background_tasks` shell-command check and the subagent fallback for command reviewers); `data-model.md §Step field progress` (the reviewer-wait paragraph); `test-plan.md` C6 (a background-shell-command row) and C33 (last sentence). Judged against PR-020, PR-022 and PR-023, and against every artifact that names them.
- Inputs whose identity changed and were re-read: `plan.md`, `data-model.md`, `test-plan.md`. Every other row matched its earlier identity.
- Lenses: deterministic checks; requirements and traceability; architecture and boundaries; adversarial implementation and verification.
- Conditional lenses: security and reliability applied. The hook runs on every reply end under auto-approve and can block it, and this revision changes what counts as progress for the cap that keeps it from looping.
- Test plan read with the verification lens against the spec.
- Existing code inspected to verify plan claims: `wfctl/_review.py` (`check`, which appends `review-complete` once per run, only on the call that sets `completed_at`); `wfctl/core/_io.py` (`append_event`); `wfctl/core/_paths.py` (`resolve_agent_dir`); `wfctl/_evidence.py` (`_branch_agent_dir`, which status uses); `wfctl/cli.py` (`review_check_cmd`); `wfctl/_plan_review.py` (`_events`, `review_count`, `REVIEW_CAP`, `append_sign_off`); `wfctl/_pipeline.py` (`plan-review` and `full-verify` as sub-steps); `wfctl/session/_restart.py` (`outstanding_children`); `wfctl/agents/skills/fanning-out-code-review/SKILL.md` (how command reviewers run); this repository's `wfctl.json` `review` key.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 7

No BLOCKER findings identified in this review. Three earlier findings are fixed by these edits: PR-020, PR-022 and PR-023. PR-020: `plan.md` now places C31 - C33 in `test_hook_auto_continue.py` and item 4 cites C31 - C33. PR-022: the data model no longer says reviewers are all subagents. It names the Codex shell-command case, item 4 makes the live-input check record whether `background_tasks` lists a background shell command, with command reviewers run inside a subagent if it doesn't, and C6 has the row. The fix leaves a gap that is new finding PR-025: the conditional skill change has no place in Project Structure and no case. PR-023: C33 now says 3 more unchanged stops block and the next goes through, which matches the cap rule. New MINOR PR-024: the test plan's `Inputs` table still records the earlier `plan.md` and `data-model.md` identities. No MAJOR finding is open.

## Findings

### PR-001: The record source skips proposed records the branch edits, which agent-accept always refuses

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-021` and `plan.md §Order of work` item 2: the record source reads every proposed record from `branch_records(...)`.
- Finding: Unchanged since the last review.
- Why it matters: The contradiction between FR-021 and the plan no longer holds. PR-014 carries the narrower trunk case.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-002: Nothing in the plan keeps the run from reaching pre-open, and C26 tests a pre-open change the plan doesn't make

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Order of work` item 2 names the worktree guard as the backstop, and `test-plan.md` C26 checks status at `implement`, `review`, and `pre-open`.
- Finding: Unchanged since the last review.
- Why it matters: C26 tests what the plan builds.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: The count can't survive a cleared conversation the way US4 says

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §User Story 4` scenario 3, `data-model.md §Auto-continue event`, and C29 agree.
- Finding: Unchanged since the last review.
- Why it matters: The scenario and the data model agree.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-004: The payload contract file has no place to list an attention kind

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-018`, `plan.md §Project Structure` ("version 1.5 and the `steps[].progress` path; no kind list"), and `data-model.md §Step field progress` (type `number | null` in the same bump).
- Finding: The renamed path fits the mechanism the earlier fix chose.
- Why it matters: C15 can be written as stated.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-005: An outranked `approval` from a record or the clarify scan has nowhere to stay readable

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-015` and `data-model.md §Attention kind approval` name where each source stays readable.
- Finding: Unchanged since the last review.
- Why it matters: FR-015 is testable for every source.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-006: In this repository, the walkthrough runs the released wfctl, not the branch's

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `quickstart.md` step 3 and `plan.md §Order of work` item 6 install the branch's wfctl with `uv tool install --force`.
- Finding: Unchanged since the last review.
- Why it matters: C20 sees the branch's hooks.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-007: The hyphen form of a command is stated backwards in the contract and untested

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/hook-user-prompt.md §Classification` step 2 and `test-plan.md` C16.
- Finding: Unchanged since the last review.
- Why it matters: A turn started with a skill spelling reads as `pipeline`.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-008: Holds that need a person outside the three sources go to the cap or stop silently

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `1009-hold-names-person-approval.md §Assumed`: "three holds need a person".
  - `wfctl/_evidence.py` `review`: `coverage.error` returns `in_progress` with a reason, and AGENTS.md §Safety says that error means "Stop and tell the person".
  - `contracts/hook-auto-continue.md` step 3: when the plan-review cap turns auto-approve off, the stop goes through with no message.
- Finding: Not touched by this revision. A review error's reason text is left out of the digest and raises no `progress`, so the error still costs three sends and ends with "didn't move".
- Why it matters: SC-002's "no wasted sends" holds only for the three sources.
- Suggested response: List the known holds that need a person and say, for each, that it degrades by decision. Or give the review-error reading `approval`.
- Corroborated by: adversarial implementation, security and reliability

### PR-009: The clarify source's detail names a file, not the command FR-012 asks for

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §Attention kind approval`, clarify row, and `test-plan.md` O21 and C27 name `/speckit.clarify`.
- Finding: Unchanged since the last review.
- Why it matters: The stop message tells the person what to run.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-010: Status can hit the network, and the plan gives no rule for a slow or timed-out status

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - Fixed half: `spec.md §FR-011` and `contracts/hook-auto-continue.md` step 7 print a `systemMessage` for a timeout, a non-zero exit, or non-JSON output, and C32 tests each.
  - Still standing: `research.md §R3` decides to "time it at implement", and C30 records the time, but nothing says what happens if it is over 1 second. This revision adds a read of the event log and of `scans/plan-review.md` to every status call.
- Finding: The plan still names no decision for a status that runs over the 1-second assumption.
- Why it matters: A slow status costs latency on every stop under auto-approve, and C30 would record a failure with no planned response.
- Suggested response: State what implement does if C30's time is over 1 second.
- Corroborated by: security and reliability

### PR-011: The test plan leaves two success criteria and one case unplaced, and C7's boundary reads two ways

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C31 runs the cap against payloads `build_report` produces.
- Finding: Unchanged since the last review.
- Why it matters: A digest that moved on every read would fail C31.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-012: The spec's check-config validation line has nothing to check

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §Validation Strategy` names no `check config`, and `research.md §R8` agrees.
- Finding: Unchanged since the last review.
- Why it matters: Analyze has no mismatch to flag.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-013: The skill and the hook disagree at an agent-clearable hold

- Priority: MINOR
- Category: Enhancement Suggestion
- Status: open
- Evidence:
  - `contracts/orchestrate-skill.md`: the `auto` is `false` branch is unchanged and still stops.
  - `contracts/hook-auto-continue.md` step 11 sends the agent back into it.
- Finding: Not touched by this revision.
- Why it matters: The skill is "the only fix the layers without hooks get" (`spec.md §User Story 5`).
- Suggested response: Say whether, under auto-approve, the `auto: false` branch with no `attention` goes on to `next_command`.
- Corroborated by: single lens

### PR-014: Status's trunk check answers differently from agent-accept's in some clones

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `plan.md` ownership table and `research.md §R4`: status counts "a record the added-only listing leaves out as refused".
  - `wfctl/core/_paths.py` `records_on_this_branch(added_only=True)` and `wfctl/cli.py` `_refuse_trunk_record` resolve the trunk and the base differently.
  - `test-plan.md` P4 still says C25 and C28 cover "the trunk and grant refusals included", and C25 has no row for a clone with no `origin/HEAD`.
- Finding: Not touched by this revision.
- Why it matters: In those clones FR-021's MUST fails, and the run ends at the guard or the cap with a less helpful message.
- Suggested response: Have status use the base `_agent_trunk_base` reads, or state the divergence as accepted in R4. Add a C25 row and correct P4 either way.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-015: On this branch, the walkthrough meets its own approval stop

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md` step 3 now runs `uv run wfctl status` first, says status reports `approval` naming `wfctl arch accept <slug>` while a branch record is proposed, and has steps 4 to 6 run after the user accepts the branch's records, or on a scratch branch with no proposed records.
  - `test-plan.md` C20 states the same precondition and checks the `approval` stop on this branch first.
- Finding: The walkthrough now shows the approval stop and then the send-back, under a stated precondition.
- Why it matters: C20 can show the hook working inside the host.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, requirements and traceability

### PR-016: Quickstart step 2 runs before the branch's wfctl is on PATH

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `quickstart.md` step 2 still runs before step 3 installs the branch's wfctl, and step 8 installs the default branch's tip while saying "the released wfctl".
- Finding: Not touched by this revision.
- Why it matters: Step 2 passes whether or not the branch's hook works, and step 8 restores something other than what it names.
- Suggested response: Move step 2 after step 3, and install the release tag in step 8 or say it installs the default branch's tip.
- Corroborated by: adversarial implementation, security and reliability

### PR-017: A level-2 record still says outranked conditions stay in the payload

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `wfctl-owns-whether-a-worktree-wants-a-human.md §Decision` now adds that two `approval` sources are read from outside the payload, and that an outranked record stays in the `architecture accepted` fact and an outranked clarify question in the clarify scan file.
- Finding: The record now matches `spec.md §FR-015` and the data model.
- Why it matters: The record this branch edits describes what the design does.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-018: A review that runs its groups and rounds reads as not moving under the new digest

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-009` and `§FR-023`, `data-model.md §Step field progress`, `contracts/hook-auto-continue.md` (the paragraph after step 11), `plan.md §Order of work` items 2 and 4, and `test-plan.md` O7, O14, C15, C33: each step carries `progress`, set to done tasks on `implement`, `review-complete` events on `review`, and `## Review` sections in `scans/plan-review.md` on `plan`, and the digest hashes it.
  - `wfctl/_review.py` `check`: appends `review-complete` through `append_event(agent_dir, ...)` with `agent_dir` from `resolve_agent_dir(repo_root, branch)` (`cli.py` `review_check_cmd`). Status reads `resolve_agent_dir(repo_root, resolve_branch(repo_root), create=False)` (`_evidence.py` `_branch_agent_dir`). Same file.
  - `check` returns early when the run already has `completed_at`, so the event is written once per run. It is the only writer of the event, and `fanning-out-code-review` completes every run through `wfctl review check`.
  - The plan-review cap (`_plan_review.REVIEW_CAP`, 3 reviews under one grant, then auto-approve turns off) and the review round cap (default 4 per group per sign-off) bound how often either count can rise, so neither can keep the hook sending the agent back without end.
- Finding: Review and plan-review progress now changes the digest. Two narrower spots stay flat by design, the same way FR-009 accepts the verify loop: fixing findings between review runs, and a plan revision before its next review. Each lasts until the next run or review completes, and each is the stretch FR-009 means to cap. PR-022 covers the one wait the data model says costs no sends and may.
- Why it matters: An unattended run that finishes review runs keeps going.
- Suggested response: Fixed. The event carries no `branch` key, so a reader that filters events by branch has to keep the log's convention that a missing branch matches every branch, as `_plan_review._events` does.
- Corroborated by: adversarial implementation and verification, requirements and traceability

### PR-019: A design record and design.md still describe the digest as covering all of steps

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `1009-hook-reads-status-output.md §Decision` now names `current`, `next_command`, each step's and sub-step's name and state, and each step's `progress`, and says why reason, remedy and annotation are left out. `§Consequences` names `progress` as what shows a many-turn step moving.
  - `design.md §MVP Scope` item 3 names the same fields.
- Finding: The record and `design.md` match the data model.
- Why it matters: A person accepting the record accepts the mechanism the code will have.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-020: The plan and data model still give the old counts and test placements

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Project Structure` lists `test_hook_auto_continue.py` as "C1 - C11, C23, C24, C29, C31 - C33", and `§Order of work` item 4 cites "C31 - C33". The data model and the Technical Context counts were already fixed.
- Finding: Every placement now names C33.
- Why it matters: An implementer splitting work by the test file list or by item 4 finds C33.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-021: The contract doesn't say whether a missing field prints the input message

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/hook-auto-continue.md` step 2 now treats a missing `session_id` or `cwd` as malformed and sends a missing `transcript_path` or `background_tasks` to its fallback. `test-plan.md` C11 and C32 say the same, and C6 still treats a missing `background_tasks` as valid.
- Finding: The contract and the cases agree.
- Why it matters: C11 and C32 have one reading.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-022: A command reviewer the agent runs in the background may not count as outstanding work

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `data-model.md §Step field progress` now says the no-send claim holds only if `background_tasks` lists every kind of reviewer, names the Codex shell-command case and the fallback's subagent-only count, and says that if the live-input check finds shell commands unlisted, `fanning-out-code-review` starts each command reviewer inside a subagent.
  - `plan.md §Order of work` item 4 makes the live-input check record whether `background_tasks` lists a background shell command, with the same fallback.
  - `test-plan.md` C6 has a row whose entry is a background shell command in the shape the check records, and it lets the stop through.
- Finding: The unverified claim is now a stated condition with a decision for each answer, and the subagent route also holds when the field is missing and the transcript fallback runs, since that counts subagents. PR-025 carries what the fix doesn't place.
- Why it matters: The false "didn't move" stop at review has a planned answer for command reviewers.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-023: C33's last stop contradicts the cap rule

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C33: "After the last finished run, 3 more stops with nothing changed block, and the next one goes through."
  - `data-model.md §Auto-continue event` and `contracts/hook-auto-continue.md` step 10: the stop goes through when the 3 newest sends for the session carry the digest just computed.
- Finding: The sentence matches the cap rule: after the last digest change, 3 sends carry the same digest, and the next stop goes through.
- Why it matters: A test written to C33's words passes against a correct hook.
- Suggested response: Fixed.
- Corroborated by: single lens

### PR-024: The test plan's Inputs table records the earlier plan and data model

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` `## Inputs`: `plan.md` 45c3f7b4… and `data-model.md` dd2f51e0…. The files now hash to 962eedad… and 005bfc95….
- Finding: The test plan was edited for C6 and C33 without refreshing its `Inputs` rows, so it claims to be graded against plan and data-model text that has since changed. The two changes it records answering (PR-022, PR-023) are the ones that moved those hashes.
- Why it matters: The command treats a mismatched row as a reason to re-run `/test-planning` before the next review, and a stale row hides whether the plan's new text was read.
- Suggested response: Update the two rows to the current identities when the test plan is next touched, for example when PR-025 is fixed.
- Corroborated by: single lens

### PR-025: The conditional skill change has no place in the plan's file list and no case

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Order of work` item 4: "If it doesn't, the `fanning-out-code-review` skill starts each command reviewer inside a subagent." `§Project Structure` lists no `fanning-out-code-review/SKILL.md`, and `research.md §R2` doesn't mention the check's second question.
  - `test-plan.md`: no obligation or case covers that skill, and the testing policy requires a change under `wfctl/agents/` to be exercised on an installed tree (`AGENTS.md`, Definition of done).
- Finding: PR-022's fix puts a possible edit to a shipped skill inside the hook's item, with nowhere to see it coming and nothing that shows it works. Whether the edit happens depends on a result the plan doesn't say where to record.
- Why it matters: If the check finds shell commands unlisted, an implementer edits the skill with no failing test first and no walkthrough step, and the review skill's behavior for Codex reviewers changes unverified.
- Suggested response: List the skill file in Project Structure as conditional, name where the check's answer is recorded (R2 or `Implementation`), and add an obligation and case for the skill text, exercised on an installed tree, that applies only if the check requires the change.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | contracts/hook-auto-continue.md §Decision 11 | covered |
| FR-002 | contracts/hook-auto-continue.md §Decision 3 | covered; PR-016 |
| FR-003 | contracts/hook-auto-continue.md §Decision 8 | covered |
| FR-004 | contracts/hook-auto-continue.md §Decision 9 | covered; PR-008 |
| FR-005 | contracts/hook-auto-continue.md §Decision 6 | covered |
| FR-006 | contracts/hook-user-prompt.md; research R7 | covered |
| FR-007 | contracts/hook-auto-continue.md §Decision 5 | covered |
| FR-008 | contracts/hook-auto-continue.md §Decision 4; research R2 | covered; PR-025 |
| FR-009 | data-model.md §Auto-continue event; contract §Decision 10; plan.md §Order of work 4 | covered |
| FR-010 | data-model.md §Auto-continue event | covered |
| FR-011 | contracts/hook-auto-continue.md §Decision 2, 7 and the exception paragraph; C32 | covered; PR-010 |
| FR-012 | data-model.md §Attention kind approval | covered |
| FR-013 | data-model.md §Assessment.approval | covered |
| FR-014 | 1009-hold-names-person-approval.md §Decision | covered; PR-013 |
| FR-015 | data-model.md §Attention kind approval; wfctl-owns-whether-a-worktree-wants-a-human.md | covered |
| FR-016 | plan.md §Order of work 2 | covered |
| FR-017 | research R8 | covered |
| FR-018 | plan.md §Project Structure; research R9 | covered |
| FR-019 | plan.md §Order of work 5; research R6 | covered |
| FR-020 | contracts/orchestrate-skill.md | covered; PR-013 |
| FR-021 | plan.md §Order of work 2; data-model.md; research R4 | covered; PR-014 |
| FR-022 | research R5; data-model.md | covered |
| FR-023 | data-model.md §Step field progress; plan.md §Project Structure and §Order of work 2; C15, C33 | covered |
| US4 scenario 3 | data-model.md §Auto-continue event; C29 | covered |
| SC-001 | quickstart.md; C20 | covered |
| SC-002 | data-model.md | PR-008 |
| SC-003 | contracts/hook-auto-continue.md §Decision 6 | covered |
| SC-004 | data-model.md; C7, C31, C33 | covered |
| SC-005 | research R3; C1, C30 | covered; PR-010 |

## Assumptions challenged

- A compacted conversation keeps its `session_id`. `data-model.md §Auto-continue event` and the level-2 record state it as fact, and no artifact lists it as verified. R2's live-input check at implement can log it.
- `background_tasks` is in Claude Code's Stop input, and lists every kind of background work. `1009-turn-owner-from-prompt-hook.md §Verified` lists the field as verified, `research.md §R2` says the design records list it as assumed, and no artifact says what it lists. The plan now has the implement-time check record whether it lists a background shell command, and PR-025 carries what the answer would change.
- The two Stop hooks never both act. That holds because auto-continue lets every stop through at or above the threshold, and the restart hook decides nothing below it.
- Bob Shell passes the prompt hook a closed stdin. The prompt hook now reads stdin and still ships to `.bob/settings.json`, and nobody has checked that for `UserPromptSubmit`.
- A forged `prompt`, `auto-continue`, or `review-complete` event, or a `## Review` section the agent types into the scan file, only changes how often the agent is sent back, never what a gate allows. The 3-send cap and the two round caps bound it.
- `agent_accept_blocker` keeps every `agent-accept` message the same, which depends on `_accept_record` keeping its current refusal order.
- The `## Review` count matches only the scan file's review headings, such as `## Review 2026-12-08T19:36Z`, and not `## Sign-off`. The data model names the heading and C15 tests a count of 2, so an implementer has what they need.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `progress` reads two signals wfctl already writes for its own reasons, the `review-complete` event and the plan-review scan sections, so the hook gains review progress without a new writer.
- The `review-complete` count can't double, since `check` appends only on the call that completes a run, and the plan-review and review round caps put a ceiling on both counts.
- The digest still leaves reason text out, so the verify loop FR-009 targets still stops, and C31 tests it on real payloads.
- The design record, `design.md`, the spec, the data model, the contract and the plan now name the same digest fields.
- The failure messages separate the causes FR-011 names, print only when auto-approve is known to be on, and never change the exit code.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

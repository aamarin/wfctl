# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | cfe2b0cb79689d474f337d2f8b67209ff0a97c41 | technical strategy |
| spec.md | 3a8c06d663d26c47e51682c452763bed79a6f4ee | requirements |
| design.md | 79e46b8dab090f6b35c5d4949663be9066f795f0 | design-record index |
| docs/architecture/one-verify-per-worktree.md | 26da4c727e1cf42591df1e57758878110430e0b9 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| research.md | 8c6d7e6df7623282e18f7e803f971e1e839e215f | planning evidence |
| data-model.md | 234c3b1bcdaab7030315a468dda3aa975f0a2361 | data model |
| contracts/messages.md | 9c883b2975664f0ffa6e0d55ce9a66f9c32a5c18 | message contract |
| quickstart.md | 2008a1a175db2b70012861281e624038abf4d1a8 | manual checks |
| agreed-scope.md | a2ff245819f452dae066629df0d92869ed735dba | agreed scope |
| test-plan.md (planned part) | 2252378a960a48ca5b0abf97f27907c6c520c73a | test plan |
| testing-review.md | 39321a5ea5fd9f3afe723f6a54a02f93301e7303 | testing review |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | ecfa5ffa0523084f741c82070ff7783500455999 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the change adds a lock shared between processes and reads text from a file on disk
- Changed since the earlier report: `plan.md §Taking the lock`, `§Order of work` step 5, and `§Risks` 1, plus `test-plan.md`, `quickstart.md`, and `testing-review.md`. The whole plan was reviewed against every input, not only the changes
- Design records: none. `design.md` records no level-3 decision, and names the accepted record `one-verify-per-worktree`
- Agreed criteria: `wfctl scope check` says the scope matches and lists no acceptance criteria, so there is nothing to cover
- Existing code inspected: `wfctl/_verify.py`, `wfctl/evidence/_fault_copy.py`, the lock's caller in `wfctl/evidence/_faults.py`, `wfctl/evidence/__init__.py`, the `verify` command in `wfctl/cli.py`, `wfctl.json`, the `end-session` skill, and the `full-verify` command
- Reviewers: the lenses above, run in sequence by one agent. The testing findings come from a separate testing reviewer
- Run: a throwaway script that uses the real `RunLock` with the plan's steps, and three `claude -p` starts to check the `PATH` step. The script is a model of the plan, not the implementation. No test suite and no `wfctl verify` ran

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 3

No BLOCKER findings identified in this review. PR-001 to PR-011 are fixed. PR-012 and PR-013 carry TR-009 and TR-010, and PR-014 is this review's own. Each open one is a sentence in `test-plan.md` or `quickstart.md`, and none was introduced by the corrections.

## Findings

### PR-001: TR-001: C2 does not check the kind and record path of a light run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C1: runs all four pairings and checks the first run's kind, commit, start time, and full record path
  - `test-plan.md §Obligations` O3: adds "whether that run is full or light"
  - `testing-review.md` TR-001: fixed
- Finding: No case checked the message when the first run was a light one.
- Why it matters: A message that always said "full" and `verify.json` would have passed every case.
- Suggested response: Fixed by the new C1 and O3.
- Corroborated by: testing review

### PR-002: TR-002: No case covers a reused process ID, a null start time, or a new holder on the second try

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O20: states the result for all three states
  - `test-plan.md §Cases` C20: one parameter for each, matching `data-model.md §States`
  - `testing-review.md` TR-002: fixed
- Finding: Three states the plan and data model define had no case.
- Why it matters: Code that checked only whether the process ID exists would have passed every case and printed the wrong message.
- Suggested response: Fixed by O20 and C20.
- Corroborated by: testing review

### PR-003: TR-003: O17 and C16 leave out other background commands

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O17: now gives the rule for any other background command
  - `test-plan.md §Cases` C16: checks both rules
  - `contracts/messages.md §Handoff wording`: the same rule
  - `testing-review.md` TR-003: fixed
- Finding: No case covered the handoff rule for a background command other than verify.
- Why it matters: Part of the agreed behavior could have been missing with every case passing.
- Suggested response: Fixed by O17 and C16.
- Corroborated by: testing review

### PR-004: TR-004: C18 and C19 do not show that a fault run refuses a held lock or frees its own

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C21 and C22: name the existing tests for the refusal and the release
  - `tests/test_fault_run.py`: both named tests exist
  - `testing-review.md` TR-004: fixed
- Finding: The reused tests did not exercise the two behaviors the plan changes in the shared lock.
- Why it matters: A regression in `wfctl fault run` would have left both named cases passing.
- Suggested response: Fixed by C21 and C22.
- Corroborated by: testing review

### PR-005: TR-005: C5 is marked as failing before the change, but its behavior already holds

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C5: `Fails before` is now blank
  - `test-plan.md §Cases`, the wrong-lock list: item 1 runs C5 and C6 against a check that treats leftover details as a held lock
  - `testing-review.md` TR-005: fixed
- Finding: C5 could not fail before the change, and it was not on the wrong-lock list.
- Why it matters: Nothing would have shown that the recovery case can fail.
- Suggested response: Fixed by the blank cell and the wrong-lock entry.
- Corroborated by: testing review

### PR-006: TR-006: No obligation covers escaping the text read from the lock file

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O21: states the outcome and cites `data-model.md`
  - `test-plan.md §Cases` C20: has a parameter with square brackets and a control character
  - `testing-review.md` TR-006: fixed
- Finding: The escaping rule had no obligation and no case.
- Why it matters: A record path with square brackets could have printed with a part missing.
- Suggested response: Fixed by O21 and C20.
- Corroborated by: testing review

### PR-007: TR-007: C3 does not say how it fails on an assertion

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`, the last paragraph: C3 calls the verify command and asserts that the message printed before it checks the wording
  - `testing-review.md` TR-007: fixed
- Finding: The test plan did not say how C3 gets messages that do not exist yet.
- Why it matters: A test that imports the messages would have failed on a missing name.
- Suggested response: Fixed by that paragraph.
- Corroborated by: testing review

### PR-008: TR-008: No obligation covers the warning text SC-004 names

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O4: cites SC-004 and includes the warning
  - `test-plan.md §Cases` C3: covers refusals and the warning
  - `testing-review.md` TR-008: fixed
- Finding: The warning was outside every obligation about promised results.
- Why it matters: A later wording could have promised a result with no case failing.
- Suggested response: Fixed by O4 and C3.
- Corroborated by: testing review

### PR-009: The restart exercise can run the installed wfctl, which has no lock

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `quickstart.md §A real restart (C17)` step 2: starts the agent with this worktree's `.venv/bin` first on `PATH`, checks `command -v wfctl`, and stops if it names another copy
  - `plan.md §Order of work` step 5 and `test-plan.md §Completion criteria`: require the same copy
  - Run in this review: `claude -p` started with that `PATH` found `.venv/bin/wfctl` first. In the running interactive session, Claude Code's shell snapshot holds the same `PATH` as the process that started it
- Finding: The first run used this branch's wfctl, while the shipped commands ran the installed copy, which ignores the lock.
- Why it matters: The only evidence for SC-003 could have failed for an unrelated reason, or passed without the lock in reach.
- Suggested response: Fixed by step 2. It leaves the shared install alone.
- Corroborated by: architecture and boundaries, adversarial implementation and verification

### PR-010: The restart exercise can pass without the agent meeting the refusal

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §A real restart (C17)` step 8: runs `/full-verify` in the new session while the first run is still going, and records what the agent does
  - `plan.md §Risks` 1 and `test-plan.md §Completion criteria`: an exercise without the refusal does not count
- Finding: A session that only checked `wfctl status` passed the exercise and left Risk 1 untested.
- Why it matters: A pass would have looked like evidence that the message is enough.
- Suggested response: Fixed by step 8.
- Corroborated by: single reviewer

### PR-011: A failed details write can leave an earlier run's details in place

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Taking the lock` step 3: empties the file before it writes the details
  - `wfctl/evidence/_fault_copy.py`, `RunLock.write`: `write(None)` truncates the file to nothing, so no new code is needed for it
  - `test-plan.md §Obligations` O8 and `§Cases` C7: cover the case
- Finding: A killed run's details could have stayed in the file when the next run's write failed.
- Why it matters: A second verify would have said the current run was stopped.
- Suggested response: Fixed by step 3.
- Corroborated by: single reviewer

### PR-012: TR-009: Five cases could hang before the change instead of failing on an assertion

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases`: each integration command "writes a file when it starts and waits for another file before it ends"
  - `test-plan.md §Completion criteria`: each case marked `yes` needs a commit where it failed on an assertion
  - `testing-review.md` TR-009: open
- Finding: The plan doesn't say how a second verify's command ends before the change, so C1, C2, C4, C9, and C13 could wait forever.
- Why it matters: The author would see it on the first run, so it can't hide a defect. It existed before the corrections and was overlooked in round 1.
- Suggested response: Say that a second start of the command records itself and ends at once.
- Corroborated by: testing review

### PR-013: TR-010: C13 needs a child of the command to survive

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C13: "a command it started survives"
  - `wfctl/_verify.py`, `run_verification`: `subprocess.run` kills the command it started when Ctrl-C interrupts it
  - `testing-review.md` TR-010: open
- Finding: Only a process the command started can survive the interruption, not the command itself.
- Why it matters: Written literally, C13 would fail against correct code, and the author would see that at once. It existed before the corrections and was overlooked in round 1.
- Suggested response: Have C13's command start a child that inherits the lock, and interrupt only `wfctl`. A throwaway script in this review did this with `sh -c 'sleep 3 & wait'`, and the lock stayed held until the child ended.
- Corroborated by: testing review

### PR-014: The killed-verify check by hand runs the installed wfctl

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `quickstart.md §A killed verify` steps 1 to 3: run bare `wfctl verify` in a temporary repository
  - `quickstart.md §A real restart (C17)` step 2: sets `PATH` for that exercise only
  - On this machine, bare `wfctl` is `~/.local/bin/wfctl`, which doesn't have the lock
- Finding: Followed as written, step 2 starts a second run instead of refusing it.
- Why it matters: The reader would think the lock is broken. C4 and C5 cover the same behavior automatically, so no evidence is lost. It existed before the corrections and was overlooked in round 1.
- Suggested response: Say at the top of `quickstart.md` that every bare `wfctl` means this worktree's `.venv/bin/wfctl`.
- Corroborated by: single reviewer
- Repeats: PR-009 (installed wfctl without the lock)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Taking the lock | covered |
| FR-002 | plan.md §Taking the lock | covered |
| FR-003 | plan.md §Taking the lock, contracts/messages.md | covered |
| FR-004 | contracts/messages.md | covered |
| FR-005 | plan.md §Keeping the lock while the commands run | PR-013, test wording only |
| FR-006 | plan.md §Choosing the message | covered |
| FR-007 | plan.md §Keeping the lock while the commands run | PR-014, manual check only |
| FR-008 | plan.md §Keeping the lock while the commands run | covered |
| FR-009 | plan.md §Telling "held" from "unusable" | covered |
| FR-010 | plan.md §Telling "held" from "unusable" | covered |
| FR-011 | plan.md §Technical Context, research.md R5 | covered |
| FR-012 | plan.md §Choosing the message | covered |
| FR-013 | plan.md §The handoff wording | covered |
| SC-001 | plan.md §Taking the lock | covered |
| SC-002 | plan.md §Keeping the lock while the commands run | covered |
| SC-003 | quickstart.md §A real restart (C17) | covered |
| SC-004 | contracts/messages.md | covered |

## Assumptions challenged

- Two verifies started together can't both run. In 60 rounds of six simultaneous starts, exactly one ran each time and none overlapped.
- The lock outlives a killed wfctl. After SIGTERM and SIGKILL, with `sleep` and with `uv run`, the second start was refused as stopped. Once the command ended, the next start ran with no cleanup.
- A normal end frees the lock with a background process still running, and an interruption doesn't. Both held in the script.
- A start that lands between the first run's lock and its details prints the message without a commit. This happened in 86 of 300 starts made at the same instant. The run is still refused and the message is still true, so it isn't a finding. A restarted session arrives minutes later.
- The lock behaves the same on macOS. The design and the test plan state this openly, and CI doesn't check it.

## Reviewer disagreement

- None identified. The testing review lists two optional case merges, C6 into C5 and C2 into C1, and this review has no objection to either.

## Strengths worth preserving

- The lock alone decides whether to refuse, and the details only choose the message, so damaged details can't let a second run start.
- Emptying the file first reuses `RunLock.write(None)`, so the correction adds no new mechanism.
- The restart exercise checks which wfctl it runs, and doesn't count unless the new session meets the refusal.
- The change adds no module, dependency, or setting.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

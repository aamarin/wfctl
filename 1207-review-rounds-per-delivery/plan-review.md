# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 4ed2e6f3eef00b119a8621b769b208cb13b18513 | technical strategy |
| spec.md | d4c84422b88e35c93d092e89f4aed81dc860913b | requirements |
| design.md | 0e312245b46e283081a3d7ff4a648d72f6baabaa | design-record index |
| docs/architecture/design/1207-delivery-records-start-counts.md | c0ce83633870d2660ed8b323d887b729250aaf0d | design record |
| docs/architecture/design/1207-note-lines-name-issue.md | 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459 | design record |
| docs/architecture/design/1207-earlier-names-from-reflog.md | 47be418cd9922edb196cf4bb10e4603137e7bc58 | design record |
| research.md | 5409aa139b0c40e4e5b1db034972ddba0af8b6f7 | planning evidence |
| data-model.md | d55051ec7e38ef17418903d5e3c9d9ae56e1670a | planning evidence |
| contracts/cli.md | ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8 | command contract |
| contracts/review-notes.md | 7dcc2105156ee4de8f765c322e012c6c865bcd50 | note contract |
| quickstart.md | 4de73160a6de64c4c751d92ba502fcad7245a4c6 | validation steps |
| test-plan.md | d4c141228519632e2d7d9e966a53f9e3f31d7328 | test plan |
| testing-review.md | e2fd679d93aa6bccd11d0b7c6c8598b3190e4e69 | testing review |
| checklists/requirements.md | efa04d0c2abe6d8f9c274e9446fc2efd7e505052 | requirements checklist |
| docs/architecture/delivery-rounds-follow-branch.md | 891dd625a8d8e10846e70896c404903cfdc5c8bc | architecture record |
| docs/architecture/review-rounds-per-delivery.md | 16b76051063135cd8dcbc7ff72e6eca550947a19 | superseded architecture record |
| docs/architecture/review-round-window.md | 467c830e281b97a95ac3269a7710961f964b97f1 | architecture record |
| AGENTS.md | b5a8ee7fb7ada35ebf592307a83437f637c6d036 | repository rules |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 4ed2e6f3eef00b119a8621b769b208cb13b18513 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility
- Conditional lenses: security and reliability applied, since the feature
  decides who may authorize more review, shares state between branches, and
  writes notes that a merge check trusts
- Changed since the earlier report: `spec.md`, `research.md`, `data-model.md`,
  `test-plan.md`, and `testing-review.md`. `plan.md` is the same file the last review
  read, so its diff is empty. Each changed input was read again in full, and the whole
  plan was checked against it
- The planned part of the test plan matches the identity `testing-review.md` names, and
  every row of its `Inputs` table that was compared still matches
- Also read: the body of issue #1207, whose content id is still
  fa91103721029d814b5b4ccbbd7ffd8c3d802610. It has no row above because it isn't a file
- Read as context and not reviewed: `tasks.md`, `scans/analyze.md`,
  `scans/clarify.md`, and `checklists/analysis-report.md`
- Existing code inspected: `_rounds_used`, `_tally_round`, `_in_window`,
  `rounds_in_window`, and `_git` in `wfctl/_review.py`, and `resolve_agent_dir` and
  `resolve_round_dir` in `wfctl/core/_paths.py`
- Tried in a scratch repository: the reflog of a branch renamed and then copied, of one
  renamed twice, and of a name with no branch
- Not checked: the code of #1182 and #1212, and the issue's comments. No test was run
- Reviewers: the lenses above, run in sequence by one agent. The testing review ran
  separately

## Summary

BLOCKER: 0
MAJOR: 3
MINOR: 3

No BLOCKER findings identified in this review. PR-034 to PR-040 are fixed, so all 40
earlier findings now are. The 6 open ones are new. Four come from the testing review, and
this review adds two MINOR ones.

All 6 are about renamed and copied branches. The three MAJOR ones are missing cases, and
PR-041 also needs a wording fix, since `data-model.md` disagrees with the design record.
None of them needs a change to `plan.md`.

The fixes to the last round's findings led to PR-042, PR-043, PR-045, and PR-046. The first
two test a rule those fixes added, PR-045 is an error in R-004's new wording, and PR-046 is
about results the data model now states.

## Findings

### PR-001: TR-001, the terminal confirmation has no obligation or case

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O40 and § Cases C49: both commands at a terminal, with the right number, a wrong one, and an empty answer
- Finding: (TR-001) One of the two ways a person confirms an authorization had no case.
- Why it matters: A command that accepted any typed answer would have passed every case.
- Suggested response: Fixed by O40 and C49.
- Corroborated by: testing review, and this review's verification lens

### PR-002: TR-002, the measurement cases leave out the delivery, the added rounds, and the time

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O26 and § Cases C33 name all four fields of `spec.md` § FR-025
- Finding: (TR-002) Three of the four fields FR-025 requires had no expected outcome.
- Why it matters: A measurement could have dropped a field and passed.
- Suggested response: Fixed by O26 and C33.
- Corroborated by: testing review, and this review's verification lens

### PR-003: TR-003, a stacked branch's sign-off line can hide added rounds, and C41 doesn't try it

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `docs/architecture/design/1207-note-lines-name-issue.md` § Decision: each new line starts with its issue
  - `contracts/review-notes.md` § Reading, rule 2: only "the issue's" additions and `sign-off follows` lines
  - `research.md` § R-006, `spec.md` § FR-020, and `test-plan.md` § Cases C41
- Finding: (TR-003) A lower branch's `sign-off follows` line could end rounds added to the upper issue.
- Why it matters: GitHub would have counted the agent's sign-off at 4 of 6.
- Suggested response: Fixed by the issue key on each new line, and by C41. PR-022 covers a different gap in the same rules: completed rounds, not sign-offs.
- Corroborated by: testing review, architecture and boundaries, security and reliability

### PR-004: TR-004, no source says whether a first group's own sign-off ends the added rounds

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` § Clarifications, § FR-009, and § FR-014: the added rounds stay (maintainer, 2026-12-15)
  - `data-model.md` § Sign-off, `contracts/review-notes.md`, and `test-plan.md` O47 and C57
- Finding: (TR-004) No artifact stated the answer.
- Why it matters: Either behavior would have passed every case.
- Suggested response: Fixed by the maintainer's answer, O47, and C57.
- Corroborated by: testing review, requirements and traceability

### PR-005: TR-005, nothing shows that an authorization doesn't allow a second agent sign-off

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` § FR-027, and `test-plan.md` O41 and C50
- Finding: (TR-005) No case had the agent sign off, the maintainer authorize more, and the agent try again.
- Why it matters: The agent could have signed off twice.
- Suggested response: Fixed by FR-027, O41, and C50.
- Corroborated by: testing review, and this review's verification lens

### PR-006: TR-006, counting with WFCTL_STATE_DIR set, or with no issue in the branch name, has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O46 and C56
  - `data-model.md` § When a review is refused: wfctl checks the variable first
- Finding: (TR-006) Nothing showed that start and status ignore a delivery record in those two cases.
- Why it matters: Another issue's record could have set the limit.
- Suggested response: Fixed by O46 and C56.
- Corroborated by: testing review, and this review's verification lens

### PR-007: TR-007, two authorizations at once have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` § R-003: the refusals run again under the lock
  - `contracts/cli.md` § Refusals, and `test-plan.md` O49 and C59
- Finding: (TR-007) The state can change while a person confirms.
- Why it matters: A delivery could have opened twice.
- Suggested response: Fixed by R-003, O49, and C59.
- Corroborated by: testing review, and this review's verification lens

### PR-008: TR-008, C20 tries wrong types but not values that break the record's rules

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C20 breaks each rule in the `data-model.md` table
- Finding: (TR-008) The rules on gaps and on rounds of 1 or more had no case.
- Why it matters: A record with 0 or negative rounds could have been counted.
- Suggested response: Fixed by C20.
- Corroborated by: testing review, and this review's verification lens

### PR-009: TR-009, the crash risk the plan names has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O42 and C51
- Finding: (TR-009) No case checked the write order the plan relies on.
- Why it matters: A crash could have blocked the issue with a lost-record error.
- Suggested response: Fixed by O42 and C51.
- Corroborated by: testing review, and this review's verification lens

### PR-010: TR-010, the constraint that an older wfctl can read every changed file has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O43 and C52
- Finding: (TR-010) The only compatibility case ran in the opposite direction.
- Why it matters: A changed field or folder name could have broken an older wfctl or #1182.
- Suggested response: Fixed by O43 and C52.
- Corroborated by: testing review, and this review's verification lens

### PR-011: TR-011, the test C7 names checks only the exit code

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C7: "changed to check the cap message too"
- Finding: (TR-011) The test asserted only the exit code.
- Why it matters: It could have passed for the wrong reason.
- Suggested response: Fixed by C7.
- Corroborated by: testing review, and this review's verification lens

### PR-012: TR-012, the completion criteria leave out checks the spec requires

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Completion criteria lists `uv run wfctl doctor` and the `wfctl measure` figures
- Finding: (TR-012) Two required checks were missing.
- Why it matters: The test plan could have read as complete without them.
- Suggested response: Fixed by the criteria.
- Corroborated by: testing review, and this review's verification lens

### PR-013: Nothing says how a completed run finds the delivery its note names

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § Run, `research.md` § R-009, and `plan.md` § Technical Context, Storage: `delivery.json` in each new run folder
  - `contracts/review-notes.md` § Writing, rule 2
  - `test-plan.md` O45, C54, and C55
- Finding: Neither the run number nor `run.json` named a delivery.
- Why it matters: A delivery 1 run could have been noted as delivery 2.
- Suggested response: Fixed by `delivery.json`, which `review start` writes before `run.json`. No delivery line is written when the file is missing.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: Opening a delivery hides an earlier blocker from the agent's sign-off

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md` § Summary, § Delivery Order 2, and § Risks
  - `research.md` § R-010, `data-model.md` § A group's standing, `spec.md` § FR-027, and `test-plan.md` O44 and C53
- Finding: `last_run_blocker` would have used a window that starts at the new delivery.
- Why it matters: The agent could have signed off over a blocker nobody accepted.
- Suggested response: Fixed. The blocker check keeps the window that starts at the person's sign-off.
- Corroborated by: architecture and boundaries, security and reliability

### PR-015: The fix named for a failed note write doesn't fix it

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` § Edge Cases, `contracts/cli.md` § Refusals, and `research.md` § R-011 treat a failed write and a failed send separately
  - `test-plan.md` O29 and C36
- Finding: `wfctl store reviews` sends only notes that already exist.
- Why it matters: The message would have named a command that changes nothing.
- Suggested response: Fixed. A failed write names the next completed round or the agent's sign-off.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-016: The plan doesn't answer #1212's request about the shared functions

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - Issue #1207, second comment: agrees to the split, including items 2 and 4
  - `plan.md` § Technical Context, Constraints, and § Risks, the #1212 row
- Finding: The request for a reply was open, and the plan named only two of the shared functions.
- Why it matters: Landing both changes without agreeing could have weakened the cap.
- Suggested response: Fixed. The plan and the reply describe the same split.
- Corroborated by: dependency and feasibility

### PR-017: The locks don't cover a sign-off that overlaps an authorization

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` § R-003, Sign-offs, and `data-model.md` § Sign-off
  - `test-plan.md` O50 and C60
- Finding: Nothing said when a sign-off reads the authorization number or the limit.
- Why it matters: A sign-off could have ended rounds it never saw.
- Suggested response: Fixed. PR-025 covers what C60 still leaves out.
- Corroborated by: adversarial implementation, security and reliability

### PR-018: "Equal to the limit" is stricter than the spec and today's recount

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/review-notes.md` § Reading, rule 5: "at least the limit's number of rounds"
  - `spec.md` § FR-020, and `test-plan.md` C28 at 7 of 6
- Finding: The contract would have refused a group above the limit.
- Why it matters: GitHub would have refused a sign-off it counts today.
- Suggested response: Fixed in the contract, FR-020, and C28.
- Corroborated by: adversarial implementation

### PR-019: FR-017 gives no exception for the first group

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` § FR-017 now names the exception
- Finding: The research made an exception the requirement lacked.
- Why it matters: A later check would have read the message as a violation.
- Suggested response: Fixed by FR-017.
- Corroborated by: requirements and traceability

### PR-020: An older wfctl is also a problem before delivery 2

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md` § Assumptions and `design.md` § Checked and Assumed: "after its first authorization"
  - `docs/architecture/design/1207-delivery-records-start-counts.md` § Assumed still says "after its second delivery opens"
- Finding: Rounds added in delivery 1 create authorizations too.
- Why it matters: An older sign-off would have left the added rounds in place.
- Suggested response: Fixed, since the wider assumption in the spec covers the design record's narrower one.
- Corroborated by: assumption review

### PR-021: R-005 doesn't say how the hook matches "authorize"

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` § R-005: matched "with quotes and backslashes removed"
  - `test-plan.md` O36 and C43, with `auth""orize`
- Finding: The hook has two ways to match a word.
- Why it matters: A quoted form could have skipped the check.
- Suggested response: Fixed by R-005 and C43.
- Corroborated by: security and reliability

### PR-022: TR-013, no case shows that the lower issue's rounds don't count on a stacked branch

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/review-notes.md` § Reading, rule 4: an old round counts only if its note "has no delivery line for that group from any issue"
  - `test-plan.md` § Obligations O34 and § Cases C41: 3 rounds on the lower branch, 1 on the upper, and the check refuses at 1 of 4
- Finding: (TR-013) The contract could be read as counting the lower issue's rounds for the upper one, against `1207-note-lines-name-issue.md`.
- Why it matters: GitHub could have counted the agent's sign-off at 1 of 4.
- Suggested response: Fixed by rule 4 and the last stack in C41.
- Corroborated by: testing review, architecture and boundaries, security and reliability

### PR-023: TR-014, no case shows that old rounds stay out of delivery 2 in the recount

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C24: 4 old rounds with delivery 2 open, and the check refuses
- Finding: (TR-014) No case had old rounds on a branch where delivery 2 is open.
- Why it matters: Code that counts old rounds in every delivery would have passed.
- Suggested response: Fixed by C24.
- Corroborated by: testing review, and this review's verification lens

### PR-024: TR-015, a failed write during the agent's sign-off has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O38 and § Cases C62
- Finding: (TR-015) No case failed one of the writes and checked that the later ones are skipped.
- Why it matters: GitHub could have used a limit that was too low.
- Suggested response: Fixed by O38 and C62.
- Corroborated by: testing review, and this review's verification lens

### PR-025: TR-016, C60 doesn't check the number a sign-off writes to the notes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O50 and § Cases C60, which recounts from the notes and compares the two limits
- Finding: (TR-016) C60 checked only the local result.
- Why it matters: The local limit and GitHub's could have differed.
- Suggested response: Fixed by O50 and C60.
- Corroborated by: testing review, and this review's verification lens

### PR-026: TR-017, a sign-off count above the current count has no case once a delivery is open

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C19: a start of 8, a sign-off at 12, a tally of 10, and 2 rounds used
- Finding: (TR-017) No case tried the exception to the formula for `start`.
- Why it matters: The used rounds could have gone negative.
- Suggested response: Fixed by C19.
- Corroborated by: testing review, and this review's verification lens

### PR-027: TR-018, a person's sign-off with a missing or broken delivery record has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md` § Sign-off: it covers the commits, leaves the field out, and warns
  - `test-plan.md` § Obligations O51 and § Cases C63
- Finding: (TR-018) No artifact said what the sign-off records when it can't read the record.
- Why it matters: A crash there would have left no way to accept the commits.
- Suggested response: Fixed by the data model, O51, and C63. PR-039 covers the same question for the reflog.
- Corroborated by: testing review, and this review's verification lens

### PR-028: TR-019, P10 covers only one of the three new files

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md` § Round and § Run say how a broken file is read
  - `test-plan.md` § Obligations O52, § Cases C64, and § Failure families P10
- Finding: (TR-019) A malformed `round.json` or `delivery.json` had no stated result.
- Why it matters: A broken file could have crashed a command or hidden a lost record.
- Suggested response: Fixed by the data model, O52, and C64.
- Corroborated by: testing review, and this review's verification lens

### PR-029: TR-020, the walkthrough leaves out parts of what O27 promises

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C34 follows both skills, runs each command as the three documents give it, and checks T21
- Finding: (TR-020) C34 was narrower than the plan's list of changed documents.
- Why it matters: A document could have named a wrong command.
- Suggested response: Fixed by C34.
- Corroborated by: testing review, and this review's verification lens

### PR-030: The new upgrade criterion has no requirement or obligation

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` § FR-005 and § SC-002 name an upgrade
  - `test-plan.md` § Obligations O4 and § Cases C61: refused at 4 of 4, and round 4 at 3 of 4
- Finding: No obligation said that an issue reviewed before the upgrade keeps its used rounds.
- Why it matters: The PR couldn't have pointed to a test for the criterion.
- Suggested response: Fixed by FR-005, O4, and C61.
- Corroborated by: requirements and traceability, verification

### PR-031: An authorization on a commit the agent signed off makes GitHub stop counting that sign-off

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/review-notes.md` § Reading, last paragraph: this is intended, and GitHub is the stricter of the two
  - `test-plan.md` § Obligations O54 and § Cases C66
- Finding: No artifact mentioned the effect.
- Why it matters: The `review` check can fail on commits the guard lets through.
- Suggested response: Fixed by stating it and by C66.
- Corroborated by: adversarial implementation, security and reliability

### PR-032: A person's sign-off writes two note lines, with no order or repair

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/review-notes.md` § Writing, rule 5
  - `test-plan.md` § Obligations O53 and § Cases C65
- Finding: Nothing gave the order of the two lines or said how to repair a missing one.
- Why it matters: The local limit and GitHub's could have differed for good.
- Suggested response: Fixed by rule 5, O53, and C65.
- Corroborated by: adversarial implementation

### PR-033: A refused delivery record has no stated way back

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § When a review is refused: restore the file from the `review-authorize` events
  - `contracts/cli.md` § `wfctl review start` prints the step
  - `test-plan.md` § Cases C20 checks it
- Finding: No artifact said how the maintainer recovers.
- Why it matters: The only way on would have been a sign-off with no review.
- Suggested response: Fixed by the data model, the contract, and C20.
- Corroborated by: risk and recovery, security and reliability

### PR-034: TR-021, no case shows that opening a delivery leaves the agent's sign-off refused after a rename

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O58 and § Cases C73: opens delivery 2 from the renamed branch and uses its rounds, and separately signs off on only the first group. The agent is refused after each
  - `data-model.md` § A group's standing: a delivery's numbers don't count in the agent's check
- Finding: (TR-021) The used rounds and the agent's check need different subtractions, and no case told them apart.
- Why it matters: Opening a delivery after a rename could have let the agent sign off over a blocker.
- Suggested response: Fixed by C73.
- Corroborated by: testing review, security and reliability

### PR-035: TR-022, no case renames a branch that ran its rounds under a name with no issue

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Cases C72: 4 of 4 as `scratch`, renamed to `983-new-name`, and the next start is refused
  - `spec.md` § Edge Cases: rounds run under a name with no issue still count
- Finding: (TR-022) A rename from a name with no issue to one with an issue had no case.
- Why it matters: Code that skips an earlier name with no issue would have passed.
- Suggested response: Fixed by C72 and the spec's edge case. PR-041 covers a rename between two names with no issue.
- Corroborated by: testing review, and this review's verification lens

### PR-036: TR-023, C76 doesn't run the agent's sign-off when the reflog read fails

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` § Obligations O62 and § Cases C76: `wfctl review agent-sign-off` refuses and writes nothing
  - `data-model.md` § A group's standing: names the agent's sign-off among the commands that refuse
- Finding: (TR-023) The reflog read is the only thing that stops the agent after a rename, and its failure wasn't tried there.
- Why it matters: A failed read could have been taken as no earlier names.
- Suggested response: Fixed by O62 and C76.
- Corroborated by: testing review, security and reliability

### PR-037: TR-024, no case opens a later delivery from another branch after a renamed branch opened its own

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md` § A group's standing: the recorded numbers are the sign-off's and "those of every delivery this branch opened"
  - `data-model.md` § Delivery record: the new `branch` field
  - `spec.md` § Edge Cases, and `test-plan.md` § Cases C71: delivery 3 opens from another branch, and the renamed branch is at 0 of 4
- Finding: (TR-024) The earlier formula read only the open delivery, so a delivery opened from another branch brought back rounds that FR-028 says have ended.
- Why it matters: The renamed branch couldn't have used the new delivery.
- Suggested response: Fixed by the data model, the spec, and C71. PR-042 covers a second rename after the opening.
- Corroborated by: testing review, architecture and boundaries, adversarial implementation

### PR-038: TR-025, no case checks the cap message's count for this branch after a rename

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` § R-004: counts the files "that name this branch or one of its earlier names"
  - `test-plan.md` § Cases C6 and C67: each expects all 4 rounds to have run on this branch
- Finding: (TR-025) R-004 gave a different number from FR-017 after a rename within one issue.
- Why it matters: The maintainer chooses between more rounds and a new delivery from that number.
- Suggested response: Fixed by R-004, C6, and C67. PR-045 covers an error in the new wording.
- Corroborated by: testing review, and this review's verification lens

### PR-039: Nothing separates a branch name with no ref from a failed reflog read, or says what a person's sign-off does then

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md` § A group's standing: a name with no local branch has no earlier names, and a person's sign-off covers the commits and warns when the read fails
  - `spec.md` § Edge Cases, and `test-plan.md` § Cases C74 and C76
- Finding: A detached HEAD looked like a failed read, and the result of a person's sign-off wasn't stated.
- Why it matters: A review that works today on a detached HEAD could have stopped working.
- Suggested response: Fixed by the data model, the spec, C74, and C76. PR-046 covers the messages the contract still lacks.
- Corroborated by: adversarial implementation, security and reliability

### PR-040: Opening a delivery also clears a second copy's earlier rounds

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` § A group's standing: a delivery counts for this branch only when its `branch` is the current name or one it was renamed from. A name it was copied from doesn't count
  - `spec.md` § Edge Cases, and `test-plan.md` § Cases C71: the other copy keeps its 4 rounds
- Finding: The record didn't say which branch opened a delivery, so a second copy's rounds were cleared too.
- Why it matters: A group would have got rounds back that FR-028 says still count.
- Suggested response: Fixed by the `branch` field, the spec, and C71. PR-043 covers a copy made from the branch that opens the delivery.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-041: TR-026, no case renames a branch from one name with no issue to another

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O55 and § Cases C72: each rename has an issue on at least one side
  - `data-model.md` § A group's standing, `earlier`: the runs under each earlier name "whose issue differs"
  - `docs/architecture/design/1207-earlier-names-from-reflog.md` § Decision, rule 1: each earlier name "that names a different issue or none"
  - `spec.md` § FR-005 and § FR-028
  - `wfctl/core/_paths.py`, `resolve_round_dir`: a branch that names no issue keeps its tally in its own state folder
- Finding: (TR-026) The data model and the design record give different rules. When neither name has an issue, the issues don't differ, so the data model skips runs that the design record counts. No issue tally holds them either.
- Why it matters: In the main checkout, `scratch` at 4 of 4 is renamed to `scratch-2` and starts at round 1. Every case passes.
- Suggested response: Use the design record's wording in `data-model.md`, and add that rename to C72 with the next start refused at 4 of 4.
- Corroborated by: testing review, architecture and boundaries

### PR-042: TR-027, no case renames a branch again after it opened a delivery

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O57 and § Cases C69 and C71: C71 never renames after an opening, and C69 opens no delivery
  - `data-model.md` § A group's standing: a delivery counts when its `branch` is "the current name, or a name this branch was renamed from"
  - `spec.md` § FR-028
- Finding: (TR-027) The second half of the data model's rule has no case.
- Why it matters: Code that compares only the current name passes. A branch at 0 of 4 after opening delivery 2 as `983-new-name` would be back at 4 of 4 once it's renamed to `983-newer-name`.
- Suggested response: Add that second rename to C71, with the branch still at 0 of 4.
- Corroborated by: testing review, and this review's verification lens

### PR-043: TR-028, the copy case doesn't show that a delivery opened by the branch it was copied from doesn't count

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Cases C71: copies one branch twice, so neither copy has the other's name in its reflog
  - `data-model.md` § A group's standing: "A name it was copied from doesn't count"
  - `spec.md` § Edge Cases: opening a delivery from one copy ends the earlier rounds only there
- Finding: (TR-028) Nothing shows that the code treats a copied name differently from a renamed one. In a scratch repository, the reflog of `983-b`, copied from `983-a`, held both the rename from `626-old` and the copy from `983-a`.
- Why it matters: Code that treats both alike passes C71. When `983-a` opens delivery 2, `983-b` would go from 4 of 4 to 0 of 4.
- Suggested response: Add that sequence to C71, with `983-b` still at 4 of 4.
- Corroborated by: testing review, and this review's verification lens

### PR-044: TR-029, C76 runs only one of the two authorize commands

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O62 says "the authorize commands", and § Cases C76 names only `wfctl review authorize delivery`
  - `data-model.md` § A group's standing: "both authorize commands" refuse
- Finding: (TR-029) `wfctl review authorize rounds` has no case for a failed reflog read.
- Why it matters: It could skip the refusal with no case failing. The harm is small, since a person approves the command and `review start` still refuses.
- Suggested response: Name both commands in C76.
- Corroborated by: testing review, and this review's verification lens

### PR-045: R-004 can count an earlier name's runs twice in the cap message

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md` § R-004: adds "the earlier rounds that count from another issue", and for rounds with no file uses the run records under "this branch's current and earlier names, up to the number of those rounds"
  - `spec.md` § FR-017: the message says how many of the rounds ran on this branch
  - `test-plan.md` § Cases C22, C67, and C70: none checks the message with both kinds of round
- Finding: The run records under an earlier name for another issue are used in both parts. Say #983 has 2 rounds from before this change, all run by another branch, and `626-old` has 2. Once `626-old` is renamed to `983-b`, it's at 4 of 4. R-004 counts its 2 runs as earlier rounds, and then again for the 2 rounds with no file, so the message says all 4 ran on this branch. Only 2 did.
- Why it matters: The maintainer reads that number to choose between more rounds and a new delivery. It's MINOR because the limit and the refusal stay right, and it takes old rounds on the new issue and a rename between issues.
- Suggested response: In R-004, limit the run records for rounds with no file to the current name and earlier names for the same issue. Add this example to C22 or C70.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-046: The command contract has no message for a reflog that can't be read

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md` § A group's standing: `review start`, both authorize commands, and the agent's sign-off refuse, status shows the error, and a person's sign-off warns
  - `contracts/cli.md` § Refusals and § `wfctl review start`: no row or text for it
  - `plan.md` § Delivery Order 2 and 4, and `test-plan.md` § Cases C76
- Finding: The data model now gives a result for every command, and the contract gives wording for none of them. It also doesn't say what the maintainer can do next, as it does for a lost delivery record.
- Why it matters: An implementer has to make up the text, and C76 has nothing to compare it with. It's MINOR because the results themselves are stated.
- Suggested response: Add one refusal and one sign-off warning to `contracts/cli.md`. Have the refusal give git's error, and the warning say that the earlier rounds still count.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 - FR-004 | plan.md §Delivery Order 1, 2, 4; data-model.md §Delivery record | covered |
| FR-005 | plan.md §Delivery Order 1, 2 | PR-041 |
| FR-006 - FR-008 | plan.md §Delivery Order 4, contracts/cli.md | covered |
| FR-009 | data-model.md §Sign-off | covered |
| FR-010 - FR-012 | plan.md §Delivery Order 3, 4; contracts/cli.md | covered |
| FR-013 | contracts/review-notes.md §Reading | covered |
| FR-014 | data-model.md §A group's standing | covered |
| FR-015 | data-model.md §When a review is refused | covered |
| FR-016 | plan.md §Delivery Order 2 | covered |
| FR-017 | contracts/cli.md, research.md R-004, R-008 | PR-045 |
| FR-018 - FR-022 | contracts/review-notes.md, data-model.md §Run | covered |
| FR-023 | data-model.md §Sign-off, §A group's standing | covered |
| FR-024 - FR-025 | data-model.md §Event, plan.md §Delivery Order 6 | covered |
| FR-026 | plan.md §Delivery Order 7 | covered |
| FR-027 | research.md R-010, plan.md §Delivery Order 2 | covered |
| FR-028 | plan.md §Delivery Order 2, research.md R-012 | PR-041, PR-042, PR-043 |
| FR-029 | plan.md §Delivery Order 2, research.md R-013 | covered |
| SC-001, SC-003 - SC-006 | plan.md §Delivery Order 1 - 6 | covered |
| SC-002 | plan.md §Delivery Order 1, 2 | PR-041, PR-043 |
| Issue criterion: accepted record | docs/architecture/delivery-rounds-follow-branch.md | met |
| Issue criterion: rename, restart, rebase, upgrade | test-plan.md C4 - C6, C61, C67 - C72 | PR-041 |
| Issue criteria: the rest | test-plan.md C1, C7 - C9, C13, C14, C18, C20 - C22, C44 | covered |

## Assumptions challenged

- `1207-earlier-names-from-reflog.md` says only runs above "the larger of the two
  recorded numbers" count. With several deliveries, that doesn't say which ones. The data
  model says every delivery this branch opened, and that a copied name doesn't count. The
  two agree, but only the data model holds the full rule.
- A branch copied after its delivery opened gets its earlier rounds back on the copy,
  since a name it was copied from doesn't count. FR-028 ends them only on the branch that
  opened the delivery, and this only gives fewer rounds, so it isn't a finding.
- A rename to another issue leaves the sign-off and the old issue's deliveries behind, so
  rounds they ended can count again. `review-round-window.md` accepts this for a
  sign-off, and it only gives fewer rounds.
- The reflog keeps a rename for 90 days. Git's default is 30 days for an entry whose
  commit the branch can no longer reach. The record already accepts an expired entry.
- `1207-earlier-names-from-reflog.md` names its function `earlier_runs`, which
  `wfctl/_review.py` already uses for the runs in the reviewers' brief. A different
  name avoids confusing the two.
- Nobody runs an older wfctl after an issue's first authorization. Explicit in
  `spec.md`, and not enforced.
- #1212 keeps each branch's folder reachable by its old name. Explicit in `plan.md`
  §Technical Context and covered by C72. The #1212 code wasn't checked.

## Reviewer disagreement

- None identified. This review read the sources behind each open TR finding and
  agrees with all four.

## Strengths worth preserving

- Nothing is written when a branch is renamed, so the count also works for a branch
  reviewed before this change (`research.md` R-012).
- The earlier runs count on the renamed branch only, so the issue's other branches
  aren't charged (`1207-earlier-names-from-reflog.md` §Considered).
- The delivery record names the branch that opened it, so ended rounds stay ended
  when another branch opens the next delivery (`data-model.md` §A group's standing).
- The agent's sign-off ignores what a delivery recorded, so opening one can't hide an
  earlier blocker (`data-model.md` §A group's standing).
- The guard and the `ask` rule land before the commands they cover
  (`plan.md` §Delivery Order 3 and 4).

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

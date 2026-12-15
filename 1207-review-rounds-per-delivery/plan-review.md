# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 4ed2e6f3eef00b119a8621b769b208cb13b18513 | technical strategy |
| spec.md | 5e800465fce27f02dc98562f324d6f712d22dd71 | requirements |
| design.md | 0e312245b46e283081a3d7ff4a648d72f6baabaa | design-record index |
| docs/architecture/design/1207-delivery-records-start-counts.md | c0ce83633870d2660ed8b323d887b729250aaf0d | design record |
| docs/architecture/design/1207-note-lines-name-issue.md | 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459 | design record |
| docs/architecture/design/1207-earlier-names-from-reflog.md | 47be418cd9922edb196cf4bb10e4603137e7bc58 | design record |
| research.md | d56e0999315c4ae37880af913d33b765a4bd14aa | planning evidence |
| data-model.md | c5fcd89a4f89c37eedad8cce5b359b26d2d33198 | planning evidence |
| contracts/cli.md | ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8 | command contract |
| contracts/review-notes.md | 7dcc2105156ee4de8f765c322e012c6c865bcd50 | note contract |
| quickstart.md | 4de73160a6de64c4c751d92ba502fcad7245a4c6 | validation steps |
| test-plan.md | a435c51020e095d30cfdc0a9d2c2b902d43cba1f | test plan |
| testing-review.md | 60a0bca94ba1670c6c735a04d42e936a89b5bad7 | testing review |
| checklists/requirements.md | efa04d0c2abe6d8f9c274e9446fc2efd7e505052 | requirements checklist |
| docs/architecture/delivery-rounds-follow-branch.md | 891dd625a8d8e10846e70896c404903cfdc5c8bc | architecture record |
| docs/architecture/review-rounds-per-delivery.md | 16b76051063135cd8dcbc7ff72e6eca550947a19 | superseded architecture record |
| docs/architecture/review-round-window.md | 467c830e281b97a95ac3269a7710961f964b97f1 | architecture record |
| AGENTS.md | b5a8ee7fb7ada35ebf592307a83437f637c6d036 | repository rules |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 25c0351970274fcb41ab1e28ff636e7b26505d5c | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility
- Conditional lenses: security and reliability applied, since the feature
  decides who may authorize more review, shares state between branches, and
  writes notes that a merge check trusts
- Changed since the earlier report: `plan.md` §Summary, §Technical Context,
  §Constitution Check, §Project Structure, §Delivery Order, and §Risks, and the
  spec, the design, the research, the data model, both contracts, the test plan,
  the testing review, and the issue. Each was read again in full, and the whole
  plan was checked against it
- `delivery-rounds-follow-branch.md` replaced `review-rounds-per-delivery.md`, and
  `1207-earlier-names-from-reflog.md` is new. Both were read in full
- The planned part of the test plan matches the identity `testing-review.md` names
- Also read: issue #1207, whose content id is fa91103721029d814b5b4ccbbd7ffd8c3d802610,
  and its five comments. It has no row above because it isn't a file
- Existing code inspected: the counting, sign-off, blocker, and status functions in
  `wfctl/_review.py`, `resolve_branch`, `resolve_agent_dir`, and `resolve_round_dir`
  in `wfctl/core/_paths.py`, the review commands in `wfctl/cli.py`, `names_no_issue`
  in `wfctl/session/_issue_check.py`, and `tests/test_review_rename.py`
- Tried in a scratch repository: the reflog of a renamed, copied, missing, and
  detached branch, and `wfctl review start security` on a detached HEAD
- Unchanged since the earlier report and not read again, so they have no row:
  `agent-signs-off-at-round-cap.md`, `first-review-group-sign-off.md`,
  `testing-policy.md`, `scans/clarify.md`, and the design exception
- Not checked: the code of #1182 and #1212. No test was run
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 5
MINOR: 2

No BLOCKER findings identified in this review. All 33 earlier findings are fixed.
The 7 open ones are new, and all of them are about the rename design. Five come from
the testing review, and this review adds two MINOR ones.

PR-037 and PR-038 need more than a test. The formula in `data-model.md` disagrees
with FR-028 once a third delivery opens, and `research.md` R-004 disagrees with FR-017
after a rename. The other three MAJOR findings are missing cases.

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
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O58 and § Cases C71 and C73; C53 opens a delivery after a blocker, with no rename
  - `spec.md` § FR-027 and § FR-029
  - `data-model.md` § A group's standing: the used rounds subtract what the delivery or the sign-off recorded, and the agent's check subtracts only what the sign-off recorded
- Finding: (TR-021) The two checks need different subtractions, and no case tells them apart.
- Why it matters: Code that shares one earlier-run count passes every case. After a rename that leaves a blocker behind, opening delivery 2 would let the agent sign off over it.
- Suggested response: Add a row to C73 that renames, opens delivery 2 from the branch, and uses its rounds. The agent's sign-off is still refused. Repeat it with a sign-off of only the first group.
- Corroborated by: testing review, security and reliability

### PR-035: TR-022, no case renames a branch that ran its rounds under a name with no issue

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O55 and O56, and § Cases C67 - C70 and C72: each one starts from a name with an issue
  - `docs/architecture/design/1207-earlier-names-from-reflog.md` § Decision, rule 1: an earlier name "that names a different issue or none"
  - `spec.md` § FR-005
- Finding: (TR-022) A rename to a name with no issue is covered, and a rename from one isn't.
- Why it matters: Code that skips an earlier name with no issue key passes. `scratch` at 4 of 4 in the main checkout, renamed to `983-new-name`, would start at round 1.
- Suggested response: Add that rename to C72, refused at 4 of 4.
- Corroborated by: testing review, and this review's verification lens

### PR-036: TR-023, C76 doesn't run the agent's sign-off when the reflog read fails

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O62 and § Cases C76: `review start` and status only
  - `docs/architecture/design/1207-earlier-names-from-reflog.md` § Decision
  - `spec.md` § FR-029
- Finding: (TR-023) The reflog read is the only thing that stops the agent after a rename, and its failure isn't tried there.
- Why it matters: Code that reads a failed read as no earlier names would let the agent sign off over an earlier blocker. After a rename within one issue, the tally already has the group at the cap, so nothing else in the state checks refuses.
- Suggested response: Have C76 run `wfctl review agent-sign-off` too, and check that it refuses and writes nothing.
- Corroborated by: testing review, security and reliability

### PR-037: TR-024, no case opens a later delivery from another branch after a renamed branch opened its own

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O57 and § Cases C71: the two openings are separate rows
  - `spec.md` § FR-028: the earlier rounds count "until a person signs off there for every group or opens a delivery from it"
  - `data-model.md` § A group's standing, `earlier`: subtracts only what "the open delivery and the sign-off recorded"
- Finding: (TR-024) A delivery 3 opened from another branch doesn't record the renamed branch's earlier names, so the formula brings back rounds that FR-028 says have ended. The gap is in the data model as well as the test plan.
- Why it matters: A renamed branch at 4 of 4 opens delivery 2 and is at 0 of 4. Once another branch opens delivery 3, it's at 4 of 4 again and can't use the new delivery.
- Suggested response: Have each opening carry the earlier record of the delivery before it, or have the formula use the largest number any delivery recorded. Say which in `data-model.md`, and add the sequence to C71 with the branch at 0 of 4 in delivery 3. Fix PR-040 in the same edit.
- Corroborated by: testing review, architecture and boundaries, adversarial implementation

### PR-038: TR-025, no case checks the cap message's count for this branch after a rename

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` § Obligations O19 and O60, and § Cases C6, C22, and C67
  - `spec.md` § FR-017: the rounds that "ran on this branch, including under an earlier name"
  - `research.md` § R-004: counts the `round.json` files "that name this branch"
- Finding: (TR-025) A rename leaves the old name in `round.json`, so R-004 gives a different number from FR-017 after a rename within one issue.
- Why it matters: The message would say 0 of the rounds ran on this branch when all 4 did, and the maintainer chooses between more rounds and a new delivery from that number.
- Suggested response: Have R-004 count files that name this branch or any of its earlier names. Have C6 and C67 each check for 4.
- Corroborated by: testing review, and this review's verification lens

### PR-039: Nothing separates a branch name with no ref from a failed reflog read, or says what a person's sign-off does then

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `docs/architecture/design/1207-earlier-names-from-reflog.md` § Verified covers an empty reflog only, and § Decision: "If git can't read the reflog, the review is refused"
  - `data-model.md` § A group's standing: `earlier` applies on every branch, including one that names no issue; § Sign-off gives no result for a failed read
  - `wfctl/core/_paths.py`, `resolve_branch`: returns the short commit hash on a detached HEAD, and whatever `WFCTL_BRANCH` says
  - `wfctl/session/_issue_check.py`, `names_no_issue`: refuses a detached HEAD only in a linked worktree with a tracker
  - `test-plan.md` § Cases C56, C74, and C76: none has a branch name with no ref
- Finding: `git reflog show refs/heads/<name>` exits 128 when no such branch exists (tried with git in a scratch repository), so it looks like a failed read. In the same repository, the installed `wfctl review start security` ran round 1 on a detached HEAD. Under the design's rule, that start would be refused. The design also doesn't say whether a person's sign-off or an opening refuses, or records no earlier runs, when the read fails.
- Why it matters: A review that works today in a main checkout on a detached HEAD, or with `WFCTL_BRANCH` set, could stop working. If a person's sign-off refused there too, the maintainer couldn't accept the commits, which FR-023 doesn't allow. It's MINOR because both setups are rare and nothing is let through.
- Suggested response: Say that a name with no local branch has no earlier names, and check that the ref exists before reading. Say that a person's sign-off still covers the commits when the read fails, leaves `earlier` out, and warns, as it does for a lost delivery record. Add a detached row to C74 and a sign-off to C76.
- Corroborated by: adversarial implementation, security and reliability

### PR-040: Opening a delivery also clears a second copy's earlier rounds

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `docs/architecture/design/1207-earlier-names-from-reflog.md` § Consequences: opening a delivery "clears the earlier runs only for the branch it ran on. Another renamed branch on the issue keeps its earlier runs"
  - `data-model.md` § Delivery record: `earlier` is keyed by the earlier name, with no field for the branch that opened the delivery
  - `spec.md` § FR-028
  - `test-plan.md` § Cases C71
- Finding: Say `626-a` is at 4 of 4 and is copied to `983-b` and `983-c`. Opening delivery 2 of #983 from `983-b` records 4 rounds for `626-a`. `983-c` has the same earlier name, so its 4 rounds are subtracted too, and it's at 0 of 4 where the record says 4 of 4. C71 doesn't say that the two branches share an earlier name, so it can pass.
- Why it matters: The group gets rounds back that FR-028 says still count. It's MINOR because it takes two copies of one branch and a delivery a person opened, and every commit still needs a review.
- Suggested response: Either record which branch the `earlier` counts belong to, in a way that survives that branch's next rename, or say in the data model and the design record that copies of one branch are cleared together. Add the matching row to C71.
- Corroborated by: architecture and boundaries, adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 - FR-004 | plan.md §Delivery Order 1, 2, 4; data-model.md §Delivery record | covered |
| FR-005 | plan.md §Delivery Order 1, 2 | PR-035 |
| FR-006 - FR-008 | plan.md §Delivery Order 4, contracts/cli.md | covered |
| FR-009 | data-model.md §Sign-off | covered |
| FR-010 - FR-012 | plan.md §Delivery Order 3, 4; contracts/cli.md | covered |
| FR-013 | contracts/review-notes.md §Reading | covered |
| FR-014 | data-model.md §A group's standing | covered |
| FR-015 | data-model.md §When a review is refused | covered |
| FR-016 | plan.md §Delivery Order 2 | covered |
| FR-017 | contracts/cli.md, research.md R-004, R-008 | PR-038 |
| FR-018 - FR-022 | contracts/review-notes.md, data-model.md §Run | covered |
| FR-023 | data-model.md §Sign-off | covered; PR-039 when the reflog can't be read |
| FR-024 - FR-025 | data-model.md §Event, plan.md §Delivery Order 6 | covered |
| FR-026 | plan.md §Delivery Order 7 | covered |
| FR-027 | research.md R-010, plan.md §Delivery Order 2 | covered; PR-034 after a rename |
| FR-028 | plan.md §Delivery Order 2, research.md R-012 | PR-035, PR-037, PR-040 |
| FR-029 | plan.md §Delivery Order 2, research.md R-013 | PR-034, PR-036 |
| SC-001, SC-003 - SC-006 | plan.md §Delivery Order 1 - 6 | covered |
| SC-002 | plan.md §Delivery Order 1, 2 | PR-035, PR-040 |
| Issue criterion: accepted record | docs/architecture/delivery-rounds-follow-branch.md | met |
| Issue criterion: rename, restart, rebase, upgrade | test-plan.md C4 - C6, C61, C67 - C72 | PR-035 |
| Issue criteria: the rest | test-plan.md C1, C7 - C9, C13, C14, C18, C20 - C22, C44 | covered |

## Assumptions challenged

- The reflog keeps a rename for 90 days. `delivery-rounds-follow-branch.md` says so.
  Git's default is 30 days for an entry whose commit the branch can no longer reach,
  so a rename followed by a rebase can be hidden sooner. The record already accepts
  an expired entry, so this isn't a finding.
- A rename also leaves the sign-off and the old issue's deliveries behind, so a branch
  at 1 of 4 after a sign-off can count more than 4 after it. `review-round-window.md`
  accepts this for a sign-off, and it only gives fewer rounds.
- `1207-earlier-names-from-reflog.md` names its function `earlier_runs`, which
  `wfctl/_review.py` already uses for the runs in the reviewers' brief. A different
  name avoids confusing the two.
- Nobody runs an older wfctl after an issue's first authorization. Explicit in
  `spec.md`, and not enforced.
- #1212 keeps each branch's folder reachable by its old name. Confirmed in the issue
  comments and covered by C72. The #1212 code wasn't checked.

## Reviewer disagreement

- None identified. This review read the sources behind each open TR finding and
  agrees with all five.

## Strengths worth preserving

- Nothing is written when a branch is renamed, so the count also works for a branch
  reviewed before this change (`research.md` R-012).
- The earlier runs count on the renamed branch only, so the issue's other branches
  aren't charged and a rename back can't count a run twice
  (`1207-earlier-names-from-reflog.md` §Considered).
- The agent's sign-off refuses after a rename instead of repeating the blocker checks
  under each old name (`research.md` R-013).
- The guard and the `ask` rule land before the commands they cover
  (`plan.md` §Delivery Order 3 and 4).

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

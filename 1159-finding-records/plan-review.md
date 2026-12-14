# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a | technical strategy |
| spec.md | b93f0fe848416beda8be676c939afc0a6406189f | requirements |
| .specify/memory/constitution.md | absent | constitution |
| research.md | 6f8bd2a0eccb4493d6295bc5d37b9db763c54c75 | planning evidence |
| data-model.md | 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b | planning evidence |
| quickstart.md | aeb2137839e3112f06bce477e5eabe07babc958b | planning evidence |
| contracts/review-findings.md | 1ef7999f0b11b70581492c2d1d1d56276c8d1115 | contract |
| contracts/measure-findings.md | 61832d1254f63a4011cda52c6a0246b491b4aafb | contract |
| design.md | 5033723074d82d580bc569ec591c3ab6fea14f18 | design-record index |
| docs/architecture/design/1159-finding-identity-from-report-position.md | a868efe0a6145a098e4b46accf203fb507a841c4 | design record |
| docs/architecture/finding-records-beside-reports.md | 25a531358a923a5779f9e3231c113802e4be0e18 | accepted level-2 record |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e | accepted level-2 record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | accepted record |
| test-plan.md | 1ffee73b22f66a66202e83de332d5c3cb13e7dd8 | test plan |
| testing-review.md | 602937810fc56f82423f9267b76beb77c1fe4fab | testing review |
| plan-review.plan.md | e354e73d7c91e3932d60c0453f17c4c3e0c9cb40 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md` row. The diff changes `plan.md §Constitution Check` (C1 to C60, ownership item 4's opt-in sentence, the threat model line, the closing sentence), `§Design records read` (both level-2 records accepted), `§Project Structure` (the `_records.py` and `_review.py` notes, the test file case lists), `§Order of work` (steps 0, 2 to 4, and 6), and `§Complexity Tracking` (eight rules beyond the spec). Reviewed together with `§Summary` and `§Technical Context`, which still describe security records without the opt-in.
- Changed inputs re-read in full and reviewed against the whole plan: `spec.md` (FR-008e, US3 scenario 5, US3a scenarios 4 and 5, the new clarification), `research.md` (R2, R5, R8, R10, R11, R12, R14, R15), `data-model.md`, both contracts, `design.md`, `test-plan.md` (O47 to O67, C38 to C60), `testing-review.md` (rewritten), the level-3 record, `finding-records-beside-reports` (accepted, threat model W1 to W10 and A1 to A5), and `install-history-in-event-log` (accepted). `quickstart.md` and `security-change-needs-threat-model` match the earlier report.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the feature withholds a security finding's details under a threat-modeled control that now depends on a trunk setting, decides which groups are security groups from two config files, and lets the coordinator rewrite a report the agent sign-off later reads
- Existing code inspected: `wfctl/_review.py` (`trunk_security_findings`, `trunk_config`, `_is_security`, `last_run_blocker`, the `required_at` call site), `wfctl/_review_config.py` (`required`, `required_at`), a completed run's `run.json` in the state directory (it records no group skill), and `wfctl.json` on `origin/main`, which sets `file_security_findings: true`.
- Testing review: TR-003 to TR-021 are fixed, so PR-017 to PR-035 are marked fixed. The three open `TR` findings are carried at the testing review's priority as PR-050 (TR-022), PR-051 (TR-023), and PR-052 (TR-024).
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 3
MINOR: 7

No BLOCKER findings identified in this review. All 35 findings the earlier report had open are fixed: PR-006 to PR-014, the carried PR-017 to PR-035 (including both carried BLOCKERs, PR-020 and PR-033), and PR-036 to PR-042. Of the ten new findings, four come from the round-2 fixes themselves (PR-043, PR-044, PR-046, PR-047), two from the opt-in decision and the accepts not reaching every artifact (PR-045, PR-049), one is a residual gap next to the PR-039 fix (PR-048), and three are carried from the testing review (PR-050 to PR-052). The two MAJOR findings of this review's own are about a check that runs only when the coordinator remembers to make its input (PR-043), and a security-group lookup that returns no groups when either `wfctl.json` has a problem (PR-044). No reviewed artifact was changed.

## Findings

### PR-001: A format correction has no defined path for writing the corrected report

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md §R14`
- Finding: Fixed in the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: Transcript and event installs for the same install are not matched

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md §R12` "One install, two records"
- Finding: Fixed in the earlier review. TR-020's edge cases are now C54.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-003: A confirmed vulnerability outside the security group keeps its summary and commits

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R5` item 3; `finding-records-beside-reports.md §Consequences`
- Finding: Fixed in the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-004: The withholding rule is a disclosure control with no threat-model answer

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence: `finding-records-beside-reports.md §Threat model` and its `Log` (accepted 2026-12-14); `plan.md §Order of work` step 0
- Finding: Fixed. The record is now accepted by the maintainer with W9, W10, and A5 for the opt-in.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: architecture and boundaries, security and reliability

### PR-005: An older wfctl reads the new record kinds as damaged lines

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `research.md §R10`; `plan.md §Project Structure` now says `_UNTIMED unchanged`
- Finding: Fixed, and the plan's structure note now agrees (PR-036).
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: deterministic checks

### PR-006: The plan adds more refusals than it says, and the spec doesn't carry them

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Complexity Tracking`: lists eight rules beyond the spec, each with its source, including the wider security definition and the FR-002 `ref` reading
  - `plan.md §Constitution Check` closing sentence now points at that list
- Finding: The plan-only rules are now labeled as scope beyond the spec, which is what the deterministic check asks. The spec still carries the narrower FR-008 and the unconditional FR-002 `ref`, and the plan says `/speckit.analyze` may ask for them to match.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: deterministic checks

### PR-007: Pass entries' `dispositions` value is unspecified

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md §R11`: pass entries read `unavailable` with `no-run-folder`; `test-plan.md` C46
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-008: Within-run duplicates have no count of their own

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `research.md §R11` `duplicates`; `test-plan.md` C44
- Finding: Fixed in research. The contract doesn't show the new count yet (PR-047).
- Why it matters: Fixed.
- Suggested response: None beyond PR-047.
- Corroborated by: requirements and traceability

### PR-009: The `rule` field is free text that reaches the published records

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R2` rule-name check; `data-model.md` rule 13; `test-plan.md` C58
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-010: Severity lines quoted in fences must be dispositioned and then count as dismissed findings

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence: `research.md §R2` Edge: the distortion is stated, and implementation counts it over the same reports for the PR body
- Finding: Fixed by stating the distortion as accepted and planning to measure it.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-011: Whether a light verify verifies a fix is unstated

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence: `research.md §R11`: only a full `verify` counts; `test-plan.md` C43
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-012: Design artifacts still name the review context and `_review.py`

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence: `design.md §Level 3` and `§Contract with other streams` name `wfctl/evidence/_findings.py`; the level-3 record's `§Verified`, `§Decision`, and `§Diagram` name it too; `plan.md §Order of work` step 6 no longer lists the amendment as work
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: deterministic checks, architecture and boundaries

### PR-013: The agent sign-off keeps a second severity reader

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence: `research.md §R2`; `plan.md §Project Structure` `_review.py` note; the level-3 record's `§Verified` last bullet
- Finding: Fixed. The plan and the record both say the sign-off keeps its case-blind reader, and why.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-014: A working-copy install records no source commit

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `research.md §R12` `source_commit`; `test-plan.md` C52
- Finding: Fixed in research and the test plan. `data-model.md` still says otherwise (PR-046).
- Why it matters: Fixed.
- Suggested response: None beyond PR-046.
- Corroborated by: requirements and traceability

### PR-015: TR-001, the walkthrough exercises only Step 5

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-001` (fixed)
- Finding: TR-001 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-016: TR-002, a format-corrected report recorded again has no automated case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-002` (fixed)
- Finding: TR-002 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-017: TR-003, no case for an unknown slot, two entries for one finding, or `n: 0`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-003` (fixed); `test-plan.md` O47, C38
- Finding: TR-003 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-018: TR-004, no case for a malformed table file

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-004` (fixed); `test-plan.md` O48, C39
- Finding: TR-004 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-019: TR-005, no case shows a refused re-record leaves the earlier file intact

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-005` (fixed); `test-plan.md` O49, C40
- Finding: TR-005 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-020: TR-006, C9 skips a marked entry and a custom security group

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-006` (fixed); `test-plan.md` O50, C41, C42
- Finding: TR-006 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review, security and reliability

### PR-021: TR-007, C10 has no re-raised, failed, or earlier verify fixture

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-007` (fixed); `test-plan.md` O52, C43
- Finding: TR-007 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-022: TR-008, no case accepts a within-run `same_as`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-008` (fixed); `test-plan.md` O53, C44
- Finding: TR-008 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-023: TR-009, no case records a security entry as `unverified` with kind `issue`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-009` (fixed); `test-plan.md` O54, C45
- Finding: TR-009 is fixed. C45's dependence on the setting is TR-024 (PR-052).
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-024: TR-010, no case names `by_disposition`, `by_evidence`, or group totals

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-010` (fixed); `test-plan.md` O55, C46
- Finding: TR-010 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-025: TR-011, C11 covers only the `base` layer

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-011` (fixed); `test-plan.md` O56, C47, which asserts the install's one shared hash, as the earlier disagreement asked
- Finding: TR-011 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-026: TR-012, the fallbacks are marked as absent

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-012` (fixed); `test-plan.md §Failure families P6`, C48
- Finding: TR-012 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-027: TR-013, SC-005 has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-013` (fixed); `test-plan.md` O58, C49; `plan.md §Order of work` step 6
- Finding: TR-013 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-028: TR-014, no obligation shows a run completes without a table

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-014` (fixed); `test-plan.md` O59, C50
- Finding: TR-014 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-029: TR-015, C4 and C5 skip `accepted`, abbreviations, and unknown SHAs

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-015` (fixed); `test-plan.md` C51
- Finding: TR-015 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-030: TR-016, E2 points at the withdrawn O8

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-016` (fixed)
- Finding: TR-016 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-031: TR-017, completion omits `doctor`, and two outcomes have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-017` (fixed)
- Finding: TR-017 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-032: TR-018, C17 has no seeded defect and doesn't check R14's copy and diff

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-018` (fixed); `test-plan.md` C17, C56
- Finding: TR-018 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-033: TR-019, no case asserts a security entry stores no commit SHA

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-019` (fixed); `test-plan.md` C41 (W4, W6)
- Finding: TR-019 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review, security and reliability

### PR-034: TR-020, C35 has no case past the 120-second edge or with another version

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-020` (fixed); `test-plan.md` C54
- Finding: TR-020 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-035: TR-021, C23 and C25 skip shape 1's numbered-list and `Nit:` forms

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-021` (fixed); `test-plan.md` C55
- Finding: TR-021 is fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review

### PR-036: The plan still puts the finding kinds in `_UNTIMED`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md §Project Structure`: `_records.py  # wholesale replacement of a run's finding records in merge; _UNTIMED unchanged`
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: deterministic checks, testing review

### PR-037: The format-only check lets a correction change a severity word, in a report the agent sign-off reads

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R14`: wfctl, not the coordinator, compares `<slot>.before-format.md` with `<slot>.md`; a recognized line, including a `BLOCKER` line, must be unchanged, and a shape-1 correction keeps the original's word; `data-model.md` rule 14; `test-plan.md` C56, which refuses `BLOCKER` turned `NIT`
- Finding: Fixed when the copy exists. The comparison still depends on the coordinator making the copy (PR-043).
- Why it matters: Fixed.
- Suggested response: None beyond PR-043.
- Corroborated by: security and reliability, adversarial implementation

### PR-038: A corrected relayed report's `Relayed:` header is unaddressed

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `research.md §R14` item 1 keeps `Relayed` and `Relayed-at` unchanged; `test-plan.md` C56 refuses a changed `Relayed` line
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-039: A duplicate of a security finding keeps its summary and commits

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R5` item 4; `data-model.md` paragraph after the refusal list; `test-plan.md` O51, C42
- Finding: Fixed for the case the finding named, a within-run duplicate, and for a later entry linking back to a marked one. The case where the security marking arrives in a later run than the unmarked root is PR-048.
- Why it matters: Fixed.
- Suggested response: None beyond PR-048.
- Corroborated by: security and reliability

### PR-040: A security group the branch adds is missed by the trunk-only lookup

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R5` item 1: security is decided from the trunk's and the branch's groups as `_review_config.required` joins them; `test-plan.md` C41 (W7)
- Finding: Fixed for a branch that adds a group. The finding's second request, what happens when a config can't be read, is not answered, and the join the fix chose makes that path fail open (PR-044).
- Why it matters: Fixed.
- Suggested response: None beyond PR-044.
- Corroborated by: security and reliability, architecture and boundaries

### PR-041: A table that stops parsing drops its stored finding records

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence: `research.md §R10`: wholesale replacement only from a `measured` or `partial` table; `test-plan.md` O64, C57
- Finding: Fixed.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-042: The order of work doesn't place eleven of the cases

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md §Order of work` steps 1 to 6 now place every case C1 to C60, and `§Project Structure` maps each automated case to one test file
- Finding: Fixed. Checked case by case: C17 is in step 5, C49 in step 6, and every other case is in steps 1 to 4 and in exactly one test file.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: deterministic checks

### PR-043: The format-only comparison runs only when the coordinator kept the original

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R14`: "When `<slot>.before-format.md` exists, `wfctl review findings` compares it with `<slot>.md`"; the coordinator makes the copy with its own file tools
  - `data-model.md` rule 14: refuses only when "A `<slot>.before-format.md` copy exists"
  - `quickstart.md` step 5: "ask that reviewer to rewrite the format only, check that no finding changed, and record again", with no copy
  - `research.md §R3`: the re-judge checks the `Reviewed` line and the verdict, not the finding lines
  - `wfctl/_review.py` `last_run_blocker`: reads the latest completed run's `<id>.md`
- Finding: R14 moved the check from the coordinator to wfctl, but the check still has no input unless the coordinator first copies the original. A coordinator that overwrites `c1.md` without the copy, or deletes the copy after a refused comparison, gets no comparison at all. The re-judge then passes, since the `Reviewed` line and verdict are unchanged, and the table records against whatever the rewritten report says. wfctl held the original's bytes at the format refusal, so it could have kept them itself.
- Why it matters: This is the path PR-037 closed, reopened by omission rather than intent. The threat model assumes an agent that isn't trying to leak but makes habitual mistakes, and skipping one file-copy step is that kind of mistake. A dropped or downgraded `BLOCKER` changes what `last_run_blocker` reads and what measure counts.
- Suggested response: Have the format refusal itself write `<slot>.before-format.md` from the bytes it refused, unless one already exists, and say so in the contract as the one write a refusal makes. Then add a case where the coordinator never makes the copy and the comparison still runs. Alternatively, store the refused report's SHA-256 somewhere wfctl reads on the next record, and refuse a changed report that has no copy. Update `quickstart.md` step 5 either way.
- Corroborated by: security and reliability, adversarial implementation

### PR-044: The security-group lookup fails open when either `wfctl.json` has a problem

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R5`: "whether a finding is a security finding is decided the other way, and fails closed", with item 1 reading the group "as `_review_config.required` joins them"
  - `wfctl/_review_config.py` `required_at`: "A problem returns no groups", for a problem in either the trunk's or the head's file
  - a completed run's `run.json` records `group` and reviewers but no skill, so the skill can come only from config
  - `research.md §R8`: the opt-in reader treats every read failure as not opted in, which is the fail-closed shape R5 claims
  - `finding-records-beside-reports.md §Threat model` W7 and W10
- Finding: When the branch's `wfctl.json` has a validation problem, or the trunk's can't be parsed at its ref, `required_at` returns an empty list. R5 doesn't say what `is_security_finding` does then. The natural implementation, looking the run's group up in that list, finds nothing and returns false, so an `audit` group running `reviewing-security` stores its summaries, refs, rules, and SHAs. R5 also doesn't say whether `escalated` is refused or allowed when `trunk_config` returns a reason. PR-040 asked for both, and the fix answered neither.
- Why it matters: The function is described as failing closed, and on this path it fails open, in exactly the W7 case. A branch whose `wfctl.json` has a typo is a likely state for a branch under development.
- Suggested response: State that a config problem in either file stops `wfctl review findings` with the problem named, as R4 does for a missing trunk. Or state that a group named `security` is always one and any other group counts as security when its skill can't be read. Say which answer `escalated` gets on the same path. Add a case with a branch `wfctl.json` that fails validation.
- Corroborated by: security and reliability, architecture and boundaries

### PR-045: The opt-in hasn't reached the plan's constraints or the data model's refusal rules

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Technical Context` Constraints: "No security finding's summary, evidence ref, rule, or commit SHA is written anywhere."
  - `plan.md §Summary` item 1: "a security block that discloses nothing about any vulnerability"
  - `data-model.md` rule 10: "A security finding gives `summary`, `evidence.ref`, or `rule`, or has disposition `deferred`", with no opt-in qualifier
  - `data-model.md` rule 9: requires a `ref` only on a non-security entry, while `research.md §R7` requires one on any entry unless its kind is `none` or `withheld_fields` withholds it, which under opt-in it doesn't
  - `design.md §Level 4` item 1 and `§What measurement gets` item 5: a security entry always stores `commit_count` and always reads `withheld`
  - against `spec.md §FR-008e`, `research.md §R8`, `data-model.md` rule 4, `plan.md §Constitution Check` ownership item 4, and `test-plan.md` C59
- Finding: The opt-in is stated in the spec, research, ownership item 4, rule 4, and the contracts, and contradicted in the plan's own constraint line and two data-model refusal rules. Rule 9 and R7 also disagree on whether an opted-in security entry needs a `ref`.
- Why it matters: A task generated from the constraint or from rule 10 refuses what C59 expects stored. C59 would catch that one, but nothing settles the rule 9 against R7 question, and C45 is the only case near it (PR-052).
- Suggested response: Qualify the constraint, the summary line, rule 10, and the two design.md lines with "unless the trunk opts in". Make rule 9 say what R7 says: an entry needs a `ref` unless its kind is `none` or wfctl withholds it.
- Corroborated by: deterministic checks

### PR-046: The data model still gives `source_commit` only for `vcs`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md §Install event` rule 3: "`source_commit` appears only for `vcs`"
  - `research.md §R12`: a `directory` source inside a git checkout records `git -C <checkout> rev-parse HEAD`
  - `test-plan.md` C52: expects the checkout's HEAD for `--from` a git checkout
- Finding: The PR-014 fix changed R12 and the test plan, and left the data model saying the opposite.
- Why it matters: Two planning artifacts give different shapes for the same event field. C52 decides it, but a task written from the data model starts red.
- Suggested response: Change rule 3 to R12's wording.
- Corroborated by: deterministic checks

### PR-047: The measure contract doesn't show `duplicates`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md §R11`: `duplicates` counted per run and per group beside `repeated`
  - `test-plan.md` C44: expects `duplicates: 1`
  - `contracts/measure-findings.md`: the per-run, per-slot, and group examples carry `repeated` and no `duplicates`
  - `data-model.md §Derived values`: lists `distinct` and `repeated` only
- Finding: The PR-008 fix added the count to research and the test plan, not to the contract #1038 reads.
- Why it matters: The contract is the shape a reader builds against. A reader built from it never looks for the count the issue names.
- Suggested response: Add `duplicates` to each example in the contract and to the derived values, and say whether a slot carries it.
- Corroborated by: deterministic checks

### PR-048: A security entry in a later run doesn't reach the earlier record it repeats

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R5` item 4: the chain is "followed in either direction within the run and back to earlier runs"
  - `research.md §R6`: `same_as` names an earlier run's finding, whose `findings.json` is already written
  - `research.md §R10`: measure copies `rule` and `commits` from each entry as stored
- Finding: Run 1 records `code/001/c1/1` with no marker, a `rule`, and a commit. Run 2 records `code/002/c3/1` marked `security: true` with `same_as: code/001/c1/1`. Run 2's entry is withheld, and run 1's file and its `finding` records keep the rule and the SHA of the same defect. "Either direction" reads as if this were covered, and only the within-run direction is.
- Why it matters: Run 1's entry was an A2 case when it was recorded, so this is inside what the threat model accepts. The gap is that R5's wording promises more than the design gives, and an implementer may try to rewrite the earlier file to meet it.
- Suggested response: Say in R5 that a later security link doesn't change an earlier run's record, and that A2 covers it. Or have measure apply the chain rule at read time and withhold `rule` and `commits` from any `finding` record whose chain reaches a security finding.
- Corroborated by: security and reliability

### PR-049: Text left behind by the accepts and the opt-in edit

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §Level 2`: "Two records, both proposed and waiting on the maintainer"; `§Contract with other streams`: "Needs from others: the maintainer's accept on the two proposed records"; both records are now `accepted`
  - `design.md §Contract with other streams`: "Step 5 alone is this branch's", while `research.md §R13` and `plan.md §Project Structure` also edit Step 4
  - `spec.md §US3a` acceptance scenarios are numbered 1, 2, 4, 5, 3
  - `spec.md §Validation Strategy`: names C1 to C17 only
- Finding: These are stale statements that a task generator or analyze reads as current.
- Why it matters: Small, but `design.md` still says a decision is pending that the maintainer has made, and the spec's scenario numbers are what cases cite.
- Suggested response: Update the four lines, and renumber US3a's scenarios in order.
- Corroborated by: deterministic checks

### PR-050: TR-022, C59 doesn't show an opted-in security entry is still a security finding

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence: `testing-review.md §TR-022`; `test-plan.md` C59; `data-model.md` rule 4; `research.md §R5`, `§R8`; `spec.md §FR-013a`
- Finding: TR-022.
- Why it matters: Code that short-circuits `is_security_finding` under opt-in passes C59, drops the entry from `findings.security`, and accepts a `deferred` security finding.
- Suggested response: As TR-022 says.
- Corroborated by: testing review

### PR-051: TR-023, the Obligations preamble leaves out O66 and O67

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `testing-review.md §TR-023`; `test-plan.md §Obligations` preamble
- Finding: TR-023.
- Why it matters: C49's split by issue relies on the preamble.
- Suggested response: As TR-023 says.
- Corroborated by: testing review

### PR-052: TR-024, C45 depends on the setting being off but isn't pinned off

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `testing-review.md §TR-024`; `test-plan.md` C45 and the note after `§Cases`; `research.md §R7`, `§R8`
- Finding: TR-024. PR-045's rule 9 question is the plan side of the same dependence.
- Why it matters: C45 then passes through whichever path the fixture's trunk defaults to.
- Suggested response: As TR-024 says.
- Corroborated by: testing review

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md §R3, contracts/review-findings.md | covered |
| FR-002 | data-model.md §Finding table, plan.md §Complexity Tracking item 2 | PR-045 |
| FR-003 | research.md §R2, data-model.md rule 1 | covered |
| FR-004 | research.md §R3, data-model.md refusals | covered |
| FR-005 | research.md §R5 | PR-044 |
| FR-006 | research.md §R4 | covered |
| FR-007 | research.md §R6 | covered |
| FR-008, FR-008a, FR-008b | research.md §R5, §R8 | PR-044, PR-045, PR-048 |
| FR-008c | data-model.md §Finding table | covered |
| FR-008d | research.md §R7 | PR-045 |
| FR-008e | research.md §R8, plan.md §Constitution Check ownership item 4 | PR-045, PR-050 |
| FR-009, FR-010 | research.md §R9, data-model.md §findings.json | covered |
| FR-011 | plan.md §Order of work 1, research.md §R1 | covered |
| FR-012, FR-012d, FR-012e | research.md §R13, plan.md §Order of work 5 | covered |
| FR-012a, FR-012b, FR-012c | research.md §R2 | covered |
| FR-012f | research.md §R14 | PR-043 |
| FR-013 | research.md §R10, data-model.md §finding | PR-048 |
| FR-013a, FR-013b | research.md §R11 | PR-050 |
| FR-014 | research.md §R11 | PR-047 |
| FR-015 | research.md §R10 | covered |
| FR-016 | research.md §R11 | covered |
| FR-017 to FR-020 | research.md §R12 | PR-046 |
| FR-021 | research.md §R12 | covered |
| SC-001 | research.md §R3, §R9 | covered |
| SC-002 | research.md §R11 | PR-047 |
| SC-003 | research.md §R10, §R11 | covered |
| SC-004 | research.md §R12 | covered |
| SC-005 | plan.md §Project Structure, §Order of work 6 | covered |

## Assumptions challenged

- #696's owner agrees to read `findings.json` and never write it. Still listed in `research.md §Not resolved here` as blocking implementation, not the plan, with no step in the order of work that holds on it.
- This repository's trunk sets `file_security_findings: true` (`spec.md §Assumptions`). Verified on `origin/main`'s `wfctl.json`. So on this branch's own runs every security entry keeps its full record, and the withholding path is exercised only by the fixtures that pin the setting off.
- The agent writing the table isn't trying to leak (threat model `§Defends against`). PR-043 and PR-044 are both cases where an honest mistake, a skipped copy or a typo in `wfctl.json`, turns a check off.
- The transcript install follows its event by one tool call. Unchanged and still verified in the earlier review.
- No new import baseline line is needed. Unchanged.

## Reviewer disagreement

- None identified. The testing review's earlier disagreements are resolved.

## Strengths worth preserving

- `research.md §R8` reuses `trunk_security_findings`, whose docstring already covers the ways a branch could turn the setting on for itself, rather than writing a second trunk read.
- `research.md §R14` makes the format comparison wfctl's, with a line-by-line rule precise enough that C56 can test both the refusals and the three accepted shapes.
- `plan.md §Complexity Tracking` lists every rule beyond the spec with its source, which is what lets analyze check them one by one.
- `plan.md §Order of work` step 2 orders validation by what it reads, so each case lands before the code it covers.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a | technical strategy |
| spec.md | b93f0fe848416beda8be676c939afc0a6406189f | requirements |
| .specify/memory/constitution.md | absent | constitution |
| research.md | 689fc86acfb07c1ed5c4e82891f3f5f71cd3e67d | planning evidence |
| data-model.md | 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b | planning evidence |
| quickstart.md | aeb2137839e3112f06bce477e5eabe07babc958b | planning evidence |
| contracts/review-findings.md | 1ef7999f0b11b70581492c2d1d1d56276c8d1115 | contract |
| contracts/measure-findings.md | 61832d1254f63a4011cda52c6a0246b491b4aafb | contract |
| design.md | 5033723074d82d580bc569ec591c3ab6fea14f18 | design-record index |
| docs/architecture/design/1159-finding-identity-from-report-position.md | a868efe0a6145a098e4b46accf203fb507a841c4 | design record |
| docs/architecture/finding-records-beside-reports.md | 6919bb2f4a355d686b31976c912b298fc53a927d | accepted level-2 record (amended and accepted again) |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e | accepted level-2 record |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d | accepted record |
| test-plan.md | f811ceacf215bf0680a06c10805f8f8ac2bee88b | test plan |
| testing-review.md | d33b82a04408b6115f2dc7ba714bd9bf19ac398c | testing review |
| tasks.md | f5ed70c88265cd184a3cd76bcb846fdffda2f080 | read for PR-043's placement only |
| scans/analyze.md | b2edc231dbae4ca9ea1fdb947a14d3c88ad1e1d5 | read for the user's decisions on PR-045 and PR-049 only |
| plan-review.plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a | base of this re-review |

## Review scope

- Re-review of the same plan: the plan copy's identity equals the earlier report's `plan.md` row, and `plan.md` is unchanged at that identity, so the plan diff is empty. The whole of `plan.md` is reviewed against each changed input below.
- Changed inputs re-read in full and reviewed against the whole plan: `test-plan.md` (its Inputs table now gives issue #1159 at `4be2ec10…` and adds issue #1182 at `6e83ae24…`, E3 quotes the keyed-by-ID and `wfctl status` criteria, and E3's `answered:` line places all three plan review criteria in #1182, on the maintainer's word about the fix for PR-053 and PR-054; nothing else changed) and `testing-review.md` (rewritten by a fresh testing reviewer). Every other input row matches the earlier report.
- The test plan's planned part, everything before `## Assessment`, hashes to `ac292b770ef9faa2a74e4df0cd27752f8fa0453e`, which is the `test-plan.md (planned part)` row of `testing-review.md`.
- Also read, outside the input set, to check the test plan's new claims: `wfctl issue content 1159`, which still hashes to `4be2ec103206d9bdf22c8b45890fb005cc7c295f`, and `wfctl issue content 1182`, which hashes to `6e83ae24399f34f21b48e073c6d76852c0251120`. #1182's Scope lists the per-round record keyed by the reviewer's ID, both report formats, an undecided finding carried unchanged, and the `wfctl status` report with holding left to #100. Its acceptance criteria give one test each for the keyed record, the two-round MAJOR, and `wfctl status`, and it says "#1159 closes with this issue's PR". Both were read as data.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the feature withholds a security finding's details under a threat-modeled control that depends on a trunk setting, decides which groups are security groups from two config files, and has a refusal that writes a copy of a report that may be a security report
- Existing code inspected: none beyond the earlier reviews. No claim this round depends on code they didn't read.
- Testing review: TR-001 to TR-021 stay fixed. TR-025 and TR-026 are now fixed, so PR-053 and PR-054 are marked fixed. TR-022, TR-023, TR-024, and TR-027 stay open, carried as PR-050, PR-051, PR-052, and PR-055 at the testing review's priority. The testing review reports no new finding.
- Plan copy: `plan.md` was copied to `plan-review.plan.md` with `cp` after this review read the earlier copy, and the copy hashes to `8807b6c03343780c7826eeee42213afbc4ea061a`, the `plan.md` row above.
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 10

No BLOCKER findings identified in this review. Of the fourteen findings the earlier report had open, two are fixed: PR-053 and PR-054, since TR-025 and TR-026 are fixed. The test plan now records issue #1159 at its current identity, quotes all three plan review criteria, and places them in #1182 on the maintainer's answer, and #1182's text carries each of them. The other twelve stay open, since `plan.md` and every input they cite are unchanged. The two MAJOR findings are PR-044, the security-group lookup failing open on a config problem, and PR-050 (TR-022), C59 not showing that an opted-in security entry is still a security finding. PR-057 is still open, and #1182 now gives the plan the issue number its fix needs. No finding is new. No reviewed artifact was changed.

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
- Finding: Fixed. The copy the comparison needs is now written by the refusal itself (PR-043, fixed).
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
- Status: fixed
- Evidence: `research.md §R14`: "when `wfctl review findings` refuses a report for its format, the refusal copies `<slot>.md` to `<slot>.before-format.md` ... only when none exists"; `test-plan.md` O68, C61; `tasks.md` T020
- Finding: Fixed. The comparison's input no longer depends on the coordinator, and a second refusal can't overwrite the original with a partly corrected report. A coordinator that deletes the copy after a refusal is still outside what wfctl can catch, but that's a deliberate act rather than the habitual omission the finding named. The contract and R9 still say a refusal writes nothing, which is PR-056.
- Why it matters: Fixed.
- Suggested response: None beyond PR-056.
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
- Finding: Re-checked this round: `research.md §R5` is unchanged by the R14 edit, and still says nothing about a config problem. When the branch's `wfctl.json` has a validation problem, or the trunk's can't be parsed at its ref, `required_at` returns an empty list. R5 doesn't say what `is_security_finding` does then. The natural implementation, looking the run's group up in that list, finds nothing and returns false, so an `audit` group running `reviewing-security` stores its summaries, refs, rules, and SHAs. R5 also doesn't say whether `escalated` is refused or allowed when `trunk_config` returns a reason. PR-040 asked for both, and the fix answered neither.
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
- Finding: The opt-in is stated in the spec, research, ownership item 4, rule 4, and the contracts, and contradicted in the plan's own constraint line and two data-model refusal rules. Rule 9 and R7 also disagree on whether an opted-in security entry needs a `ref`. Re-checked this round: `plan.md`, `data-model.md`, and `design.md` are unchanged. `scans/analyze.md` records the user's decision that the `plan.md` wording is fixed in the first implementation commit, so the finding stays open until then. That decision names the stale wording only, so the rule 9 against R7 question still needs its own answer, which C45's pinning (PR-052) partly gives.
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
- Finding: These are stale statements that a task generator or analyze reads as current. Re-checked this round: `design.md` and `spec.md` are unchanged. `scans/analyze.md` records the user's decision that the `spec.md` numbering and wording are fixed in the first implementation commit, so the finding stays open until then. That decision doesn't name the two `design.md` lines.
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

### PR-053: TR-025, the test plan's issue #1159 row predates the issue's two newer plan review criteria

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-025` (fixed); `test-plan.md §Inputs` now gives issue #1159 as `4be2ec10…`, which `wfctl issue content 1159` still hashes to, and `§Escalations` E3 quotes the keyed-by-ID and `wfctl status` criteria
- Finding: TR-025 is fixed. Checked against the issue body and the test plan.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review, requirements and traceability

### PR-054: TR-026, nothing places issue #1159's `wfctl status` criterion

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `testing-review.md §TR-026` (fixed); `test-plan.md §Escalations` E3 names the criterion, and the E3 `answered:` line under `§Open clarifications` places it in #1182 with no obligation in this branch, from the maintainer (conversation, 2026-12-14); issue #1182's Scope and its fifth acceptance criterion carry the `wfctl status` report, with holding left to #100
- Finding: TR-026 is fixed. The maintainer's answer is taken from the `answered:` line, since a conversation can't be read from a file, and #1182's text agrees with it.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: testing review, requirements and traceability

### PR-055: TR-027, P5 doesn't name C61

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `testing-review.md §TR-027`; `test-plan.md §Failure families` P5; `research.md §R14`
- Finding: TR-027.
- Why it matters: P5 shows the comparison and not that the coordinator can't skip it by keeping no copy.
- Suggested response: As TR-027 says.
- Corroborated by: testing review

### PR-056: R14's copy-on-refusal hasn't reached R9, the contract, or the plan's case lists

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md §R14`: "the refusal copies `<slot>.md` to `<slot>.before-format.md` in the same run folder"
  - `research.md §R9`: "A refusal writes nothing and leaves any earlier `findings.json` in place"
  - `contracts/review-findings.md` line 22: "Every refusal writes nothing. An earlier `findings.json` stays as it was."
  - `quickstart.md` step 5: "ask that reviewer to rewrite the format only, check that no finding changed, and record again", which still reads as the coordinator's check
  - `plan.md §Constitution Check` names C1 to C60, `§Order of work` step 2.3 lists the format-correction comparison as C37 and C56, `§Project Structure`'s `test_findings.py` list ends at C60, and `§Complexity Tracking` item 6 says only that wfctl compares
  - `test-plan.md` C61; `tasks.md` T020 places C61 in `tests/test_findings.py`
- Finding: R14 made a format refusal the one refusal that writes, and R9 and the contract still say no refusal writes anything. The plan's case lists and order of work don't place C61, though T020 does.
- Why it matters: The contract is what a reader of the command builds against. An implementer following it writes nothing on a format refusal, which C61 catches, so this costs a red test rather than a wrong release. The plan's lists stop being the complete map PR-042 made them.
- Suggested response: Say in R9 and the contract that a format refusal writes `<slot>.before-format.md` when none exists, and that it's the only write a refusal makes. Add C61 to the plan's case range, step 2.3, and the `test_findings.py` list. Reword quickstart step 5 so wfctl, not the coordinator, checks that no finding changed. These are wording edits of the kind the user's decision on PR-045 covers.
- Corroborated by: deterministic checks

### PR-057: The plan doesn't say which of #1159's criteria this branch leaves to the later PR

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Summary`: "This branch delivers two issues", with #1159 described as the code review table alone
  - `research.md §R13`: "Plan-review findings are out of scope"
  - `spec.md §Assumptions` line 227: "Plan-review findings ... are out of scope"
  - `finding-records-beside-reports.md §Consequences`: plan review and testing review findings "stay" under the same record and "ship in a later PR"
  - issue #1159's three plan review acceptance criteria
  - `test-plan.md §Open clarifications` E3 `answered:`: all three ship in #1182, and this branch adds no obligation for them
  - issue #1182: "#1159 closes with this issue's PR"
- Finding: The amended record moves plan review findings from out of scope to in #1159 and shipped later. The test plan now says where they go, and the plan and R13 still give the older reading. Re-checked this round: `plan.md`, `research.md`, and `spec.md` are unchanged, and none of them names #1182 or says this branch doesn't close #1159 on its own.
- Why it matters: Small for the code, since nothing in this branch's tasks changes. It matters at the PR, which by the plan's Summary delivers #1159, and would close an issue whose three criteria #1182 carries and says it closes. The maintainer's answer to TR-026 has settled the wording, so the fix no longer waits on anyone.
- Suggested response: Say in `plan.md §Summary` and R13 that #1159's three plan review criteria, including the `wfctl status` report, ship in #1182, and that this branch's PR doesn't close #1159. The same wording edit would bring `spec.md §Assumptions` line 227 in line.
- Corroborated by: requirements and traceability, architecture and boundaries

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
| FR-012f | research.md §R14 | PR-056 (PR-043 fixed) |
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
| Issue #1159's three plan review criteria (not in spec.md) | none in `plan.md`; `test-plan.md` E3 `answered:` and issue #1182 place all three in #1182 | PR-057 (PR-053, PR-054 fixed) |

## Assumptions challenged

- #696's owner agrees to read `findings.json` and never write it. Still listed in `research.md §Not resolved here` as blocking implementation, not the plan, with no step in the order of work that holds on it.
- This repository's trunk sets `file_security_findings: true` (`spec.md §Assumptions`). Verified on `origin/main`'s `wfctl.json`. So on this branch's own runs every security entry keeps its full record, and the withholding path is exercised only by the fixtures that pin the setting off.
- The agent writing the table isn't trying to leak (threat model `§Defends against`). R14's copy-on-refusal closes the skipped-copy case (PR-043). A typo in `wfctl.json` still turns the security-group check off (PR-044).
- The copy R14 writes adds no new place a security report's details can be published (threat model A4). Checked: R14 keeps it in the run folder beside the report it copies, and C61 asserts its text reaches neither `findings.json`, the spec folder, nor `wfctl measure`'s output.
- The amended record's "ship in a later PR" covers every plan review criterion the issue now carries. Now shown: #1182's Scope and acceptance criteria carry all three, the `wfctl status` report included, and the test plan's E3 answer records the maintainer placing them there. The plan itself doesn't say so yet (PR-057).
- The transcript install follows its event by one tool call. Unchanged and still verified in the earlier review.
- No new import baseline line is needed. Unchanged.

## Reviewer disagreement

- None identified. The testing review's earlier disagreements are resolved.

## Strengths worth preserving

- `research.md §R8` reuses `trunk_security_findings`, whose docstring already covers the ways a branch could turn the setting on for itself, rather than writing a second trunk read.
- `research.md §R14` makes the format comparison wfctl's, with a line-by-line rule precise enough that C56 can test both the refusals and the three accepted shapes, and now makes its input wfctl's too, with the write-once rule that keeps a second refusal from saving a partly corrected report as the original.
- `plan.md §Complexity Tracking` lists every rule beyond the spec with its source, which is what lets analyze check them one by one.
- `plan.md §Order of work` step 2 orders validation by what it reads, so each case lands before the code it covers.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
